// Operational accessibility over the historical relation topology.
import { assert, canonical } from './identity.mjs';
function tgcvDemoFixture(systemModel, currentScenarioId, effectiveMappings) {
  if (!systemModel) return null;
  var transitions = systemModel.transitions || [];
  var declared = systemModel.tgcv_mapping;

  // The built-in toy example has an illustrative implicit mapping. Arbitrary models
  // remain unmapped unless they declare a mapping or have reviewed-effective mappings.
  if (systemModel.model_id !== 'toy-diamond-001' && !declared && !effectiveMappings.length)
    return null;
  var mappings, transformations, relations, mappingRule, provenance;
  if (systemModel.model_id === 'toy-diamond-001' && !declared) {
    mappingRule = 'each-system-transition-to-one-transformation-v1';
    provenance = 'illustrative';
    mappings = transitions.map(function (t) {
      return {
        system_transition_id: t.id,
        tgcv_transformation_id: 'tau_' + t.id,
        provenance: provenance,
        mapping_rule: mappingRule,
      };
    });
    relations = [];
    transitions.forEach(function (a) {
      transitions.forEach(function (b) {
        if (a.target === b.source) relations.push(['tau_' + a.id, 'tau_' + b.id]);
      });
    });
  } else if (declared) {
    assert(
      declared.schema === 'tgcv-explicit-mapping-001' &&
        typeof declared.mapping_rule === 'string' &&
        declared.mapping_rule.trim() &&
        typeof declared.provenance === 'string' &&
        declared.provenance.trim() &&
        Array.isArray(declared.mappings) &&
        Array.isArray(declared.relations),
      'La correspondencia TGCV explícita debe declarar schema, mapping_rule, provenance, mappings y relations.',
    );
    mappingRule = declared.mapping_rule;
    provenance = declared.provenance;
    mappings = declared.mappings.map(function (m) {
      return {
        system_transition_id: m.system_transition_id,
        tgcv_transformation_id: m.tgcv_transformation_id,
        provenance: provenance,
        mapping_rule: mappingRule,
      };
    });
    var transitionIds = new Set(
      transitions.map(function (t) {
        return t.id;
      }),
    );
    mappings.forEach(function (m) {
      assert(
        transitionIds.has(m.system_transition_id),
        'La correspondencia TGCV referencia una transición inexistente: ' + m.system_transition_id,
      );
      assert(
        typeof m.tgcv_transformation_id === 'string' && m.tgcv_transformation_id.trim(),
        'Cada correspondencia debe declarar un identificador de transformación TGCV.',
      );
    });
    assert(
      new Set(
        mappings.map(function (m) {
          return m.system_transition_id;
        }),
      ).size === mappings.length,
      'Una transición no puede tener correspondencias duplicadas en este contrato.',
    );
    assert(
      new Set(
        mappings.map(function (m) {
          return m.tgcv_transformation_id;
        }),
      ).size === mappings.length,
      'Cada transición debe mapear a una transformación TGCV distinta en este contrato.',
    );
    transformations = mappings.map(function (m) {
      return m.tgcv_transformation_id;
    });
    relations = declared.relations.map(function (pair) {
      assert(
        Array.isArray(pair) && pair.length === 2,
        'Cada relación TGCV debe ser un par origen-destino.',
      );
      return pair.slice();
    });
  } else {
    // No user-declared mapping exists: start empty and add only mappings explicitly
    // accepted in the effective correspondence layer below.
    mappingRule = 'tgcv-correspondence-exact-boundary-001-v1';
    provenance = 'effective';
    mappings = [];
    transformations = [];
    relations = [];
  }
  effectiveMappings.forEach(function (m) {
    assert(
      !mappings.some(function (old) {
        return (
          old.system_transition_id === m.system_transition_id ||
          old.tgcv_transformation_id === m.tgcv_transformation_id
        );
      }),
      'Conflicto entre la capa efectiva y una correspondencia declarada.',
    );
    mappings.push({
      system_transition_id: m.system_transition_id,
      tgcv_transformation_id: m.tgcv_transformation_id,
      provenance: m.provenance,
      mapping_rule: 'tgcv-correspondence-exact-boundary-001-v1',
      effective_mapping_id: m.mapping_id,
    });
    if (transformations && transformations.indexOf(m.tgcv_transformation_id) < 0)
      transformations.push(m.tgcv_transformation_id);
  });
  if (!transformations)
    transformations = mappings.map(function (m) {
      return m.tgcv_transformation_id;
    });
  var scenarios = systemModel.scenarios || [];
  var currentScenario =
    scenarios.find(function (s) {
      return s.id === currentScenarioId;
    }) ||
    scenarios.find(function (s) {
      return s.id === 'baseline';
    }) ||
    scenarios[0];
  assert(currentScenario, 'El modelo necesita al menos un escenario para derivar el grafo TGCV.');
  var beforeScenario = scenarios.find(function (s) {
    return s.id === 'block_ac';
  });
  var afterScenario = scenarios.find(function (s) {
    return s.id === 'baseline';
  });
  var hasComparison = !!(beforeScenario && afterScenario);
  if (!hasComparison) {
    beforeScenario = currentScenario;
    afterScenario = currentScenario;
  }

  function transformationsAllowedByScenario(scenario) {
    // The current T_acc view is scenario-dependent: a disabled transition or a
    // condition not explicitly TRUE makes its mapped transformation unavailable
    // in this scenario. Keep declared TGCV topology separately when finding roots,
    // so blocked predecessors never promote descendants to artificial roots.
    var disabled = new Set(scenario.disabled_transitions || []),
      evaluations = scenario.condition_evaluations || {};
    return transformations.filter(function (id) {
      var matches = mappings.filter(function (m) {
        return m.tgcv_transformation_id === id;
      });
      if (matches.length !== 1) return false;
      var transition = transitions.find(function (t) {
        return t.id === matches[0].system_transition_id;
      });
      if (!transition || disabled.has(transition.id)) return false;
      if (transition.condition) {
        var evaluation = evaluations[transition.id];
        if (
          !evaluation ||
          evaluation.condition !== transition.condition ||
          evaluation.result !== 'TRUE'
        )
          return false;
      }
      return true;
    });
  }
  // The current TGCV graph represents scenario-accessible transformations.
  // Candidate trajectories are still enumerated from TGCV relations, not from
  // the system-state graph; execution conditions are checked during execution.
  function accessibleTransformations(scenario) {
    var allowed = new Set(transformationsAllowedByScenario(scenario));
    // Roots belong to the declared TGCV graph. A disabled predecessor must not
    // turn its downstream transformation into a new root for this scenario.
    var edges = relations.filter(function (pair) {
      return allowed.has(pair[0]) && allowed.has(pair[1]);
    });
    // Find source strongly connected components in the declared TGCV topology.
    // A source cycle has no zero-indegree node, so selecting roots by indegree
    // alone would incorrectly make every transformation in that cycle inaccessible.
    var topologySuccessors = new Map();
    transformations.forEach(function (id) {
      topologySuccessors.set(id, []);
    });
    relations.forEach(function (pair) {
      if (topologySuccessors.has(pair[0]) && topologySuccessors.has(pair[1]))
        topologySuccessors.get(pair[0]).push(pair[1]);
    });
    function topologyReachable(seed) {
      var reached = new Set([seed]),
        pending = [seed];
      while (pending.length) {
        var current = pending.shift();
        (topologySuccessors.get(current) || []).forEach(function (next) {
          if (!reached.has(next)) {
            reached.add(next);
            pending.push(next);
          }
        });
      }
      return reached;
    }
    var reachability = new Map();
    transformations.forEach(function (id) {
      reachability.set(id, topologyReachable(id));
    });
    var unassigned = new Set(transformations),
      components = [];
    while (unassigned.size) {
      var seed = Array.from(unassigned).sort()[0],
        forward = reachability.get(seed);
      var component = Array.from(unassigned)
        .filter(function (id) {
          return forward.has(id) && reachability.get(id).has(seed);
        })
        .sort();
      component.forEach(function (id) {
        unassigned.delete(id);
      });
      components.push(component);
    }
    var componentOf = new Map();
    components.forEach(function (component, index) {
      component.forEach(function (id) {
        componentOf.set(id, index);
      });
    });
    var hasExternalIncoming = new Set();
    relations.forEach(function (pair) {
      var from = componentOf.get(pair[0]),
        to = componentOf.get(pair[1]);
      if (from !== to) hasExternalIncoming.add(to);
    });
    var starts = components
      .filter(function (component, index) {
        return !hasExternalIncoming.has(index);
      })
      .map(function (component) {
        return component[0];
      })
      .sort();
    var seen = new Set(
        starts.filter(function (id) {
          return allowed.has(id);
        }),
      ),
      queue = Array.from(seen);
    while (queue.length) {
      var id = queue.shift();
      edges
        .filter(function (pair) {
          return pair[0] === id;
        })
        .forEach(function (pair) {
          if (!seen.has(pair[1])) {
            seen.add(pair[1]);
            queue.push(pair[1]);
          }
        });
    }
    return Array.from(seen);
  }
  var before = accessibleTransformations(beforeScenario);
  var after = accessibleTransformations(afterScenario);
  currentScenario =
    scenarios.find(function (s) {
      return s.id === currentScenarioId;
    }) || currentScenario;
  var current = accessibleTransformations(currentScenario);
  function relationsWithin(set) {
    return relations.filter(function (pair) {
      return set.indexOf(pair[0]) >= 0 && set.indexOf(pair[1]) >= 0;
    });
  }
  return {
    schema: 'tgcv-integrated-illustrative-demo-001',
    provenance: provenance,
    mapping_rule: mappingRule,
    accessibility_basis:
      'TGCV transformation relations filtered by current mappings, conditions and scenario restrictions',
    system_model_id: systemModel.model_id,
    mappings: mappings,
    transformations: transformations,
    relations: relations,
    before: {
      scenario_id: beforeScenario.id,
      transformations: before,
      relations: relationsWithin(before),
    },
    interaction: {
      id: 'm',
      description: hasComparison
        ? 'cambiar del escenario block_ac a baseline'
        : 'sin comparación antes/después: se representa el escenario actual',
      rule_version: '1',
      enable_transformations: after.filter(function (x) {
        return before.indexOf(x) < 0;
      }),
    },
    after: {
      scenario_id: afterScenario.id,
      transformations: after,
      relations: relationsWithin(after),
    },
    current: {
      scenario_id: currentScenario.id,
      transformations: current,
      relations: relationsWithin(current),
    },
  };
}
function deriveTgcvDemo(fixture) {
  assert(
    fixture && fixture.schema === 'tgcv-integrated-illustrative-demo-001',
    'Esquema de demostración TGCV no compatible.',
  );
  assert(
    Array.isArray(fixture.mappings) &&
      Array.isArray(fixture.transformations) &&
      Array.isArray(fixture.relations),
    'Faltan transformaciones, relaciones o correspondencias explícitas.',
  );
  var all = new Set(fixture.transformations),
    before = new Set(fixture.before.transformations),
    after = new Set(fixture.after.transformations),
    current = new Set((fixture.current || fixture.after).transformations);
  assert(all.size === fixture.transformations.length, 'Transformaciones TGCV duplicadas.');
  fixture.mappings.forEach(function (m) {
    assert(
      typeof m.provenance === 'string' &&
        m.provenance.trim() &&
        typeof m.mapping_rule === 'string' &&
        m.mapping_rule.trim(),
      'Cada correspondencia debe conservar su procedencia y regla.',
    );
    assert(
      all.has(m.tgcv_transformation_id),
      'La correspondencia apunta a una transformación inexistente.',
    );
  });
  function validateRelations(relations, set, label) {
    relations.forEach(function (pair) {
      assert(Array.isArray(pair) && pair.length === 2, label + ': relación inválida.');
      assert(
        set.has(pair[0]) && set.has(pair[1]),
        label + ': relación con extremo inexistente (' + pair.join(', ') + ').',
      );
    });
  }
  validateRelations(fixture.relations, all, 'Relaciones TGCV');
  validateRelations(fixture.before.relations, before, 'Relaciones anteriores');
  validateRelations(fixture.after.relations, after, 'Relaciones posteriores');
  validateRelations(
    (fixture.current || fixture.after).relations,
    current,
    'Relaciones del escenario actual',
  );
  var delta = Array.from(after)
    .filter(function (x) {
      return !before.has(x);
    })
    .sort();
  function reachable(sequence, set, relations) {
    return (
      sequence.length > 0 &&
      sequence.every(function (x) {
        return set.has(x);
      }) &&
      sequence.slice(1).every(function (x, i) {
        return relations.some(function (pair) {
          return pair[0] === sequence[i] && pair[1] === x;
        });
      })
    );
  }
  function scenarioRoutes(scenario) {
    return {
      tau_ab_bd: reachable(
        ['tau_t_ab', 'tau_t_bd'],
        new Set(scenario.transformations),
        scenario.relations,
      ),
      tau_ac_cd: reachable(
        ['tau_t_ac', 'tau_t_cd'],
        new Set(scenario.transformations),
        scenario.relations,
      ),
    };
  }
  return {
    schema: 'tgcv-integrated-derived-001',
    provenance: fixture.provenance,
    system_model_id: fixture.system_model_id,
    mapping_rule: fixture.mapping_rule,
    mappings: fixture.mappings,
    relations: fixture.relations.map(function (pair) {
      return pair.slice();
    }),
    before: {
      scenario_id: fixture.before.scenario_id,
      transformations: Array.from(before).sort(),
      relations: fixture.before.relations.map(function (x) {
        return x.slice();
      }),
    },
    after: {
      scenario_id: fixture.after.scenario_id,
      transformations: Array.from(after).sort(),
      relations: fixture.after.relations.map(function (x) {
        return x.slice();
      }),
    },
    current: {
      scenario_id: (fixture.current || fixture.after).scenario_id,
      transformations: Array.from(current).sort(),
      relations: (fixture.current || fixture.after).relations.map(function (x) {
        return x.slice();
      }),
    },
    delta: delta,
    trajectories: { before: scenarioRoutes(fixture.before), after: scenarioRoutes(fixture.after) },
  };
}

function computeTransformationGraph(model, scenarioId, effective = []) {
  const fixture = tgcvDemoFixture(model, scenarioId, effective);
  return fixture && { ...deriveTgcvDemo(fixture), source_model_canonical: canonical(model) };
}

export { computeTransformationGraph };
