// Exact-boundary derivation and fail-closed materialization from the historical Full Chain.
import { assert, hash } from './identity.mjs';
async function deriveTgcvCorrespondenceCandidates(systemModel, catalogue) {
  assert(
    systemModel && typeof systemModel === 'object' && !Array.isArray(systemModel),
    'El modelo del sistema debe ser un objeto.',
  );
  assert(
    catalogue &&
      catalogue.schema === 'tgcv-target-catalogue-001' &&
      typeof catalogue.version === 'string' &&
      catalogue.version.trim() &&
      Array.isArray(catalogue.transformations),
    'Se requiere un catálogo TGCV explícito y versionado.',
  );
  var transitionIds = new Set(),
    targetIds = new Set();
  (systemModel.transitions || []).forEach(function (t) {
    assert(
      t && typeof t.id === 'string' && typeof t.source === 'string' && typeof t.target === 'string',
      'Transición de origen inválida.',
    );
    assert(!transitionIds.has(t.id), 'ID de transición duplicado.');
    transitionIds.add(t.id);
  });
  catalogue.transformations.forEach(function (t) {
    assert(
      t &&
        typeof t.id === 'string' &&
        t.id.trim() &&
        typeof t.source_state === 'string' &&
        t.source_state.trim() &&
        typeof t.target_state === 'string' &&
        t.target_state.trim(),
      'Cada transformación del catálogo debe declarar id, source_state y target_state.',
    );
    assert(!targetIds.has(t.id), 'ID de transformación TGCV duplicado en catálogo.');
    targetIds.add(t.id);
  });
  var sourceDigest = await hash(systemModel, 'correspondence_source_model'),
    candidates = [],
    excludedByDeclaredMapping = [];
  var declaredMappings =
    systemModel.tgcv_mapping && Array.isArray(systemModel.tgcv_mapping.mappings)
      ? systemModel.tgcv_mapping.mappings
      : [];
  var declaredTransitionIds = new Set(
    declaredMappings.map(function (m) {
      return m.system_transition_id;
    }),
  );
  var declaredTransformationIds = new Set(
    declaredMappings.map(function (m) {
      return m.tgcv_transformation_id;
    }),
  );
  var declaredMappingConflicts = [],
    byDeclaredTransition = new Map(),
    byDeclaredTarget = new Map(),
    seenDeclaredPairs = new Set();
  declaredMappings.forEach(function (m) {
    if (
      !m ||
      typeof m.system_transition_id !== 'string' ||
      typeof m.tgcv_transformation_id !== 'string'
    )
      return;
    var pairKey = JSON.stringify([m.system_transition_id, m.tgcv_transformation_id]);
    if (seenDeclaredPairs.has(pairKey))
      declaredMappingConflicts.push({
        code: 'DECLARED_MAPPING_DUPLICATE',
        system_transition_id: m.system_transition_id,
        tgcv_transformation_id: m.tgcv_transformation_id,
      });
    seenDeclaredPairs.add(pairKey);
    if (!byDeclaredTransition.has(m.system_transition_id))
      byDeclaredTransition.set(m.system_transition_id, new Set());
    byDeclaredTransition.get(m.system_transition_id).add(m.tgcv_transformation_id);
    if (!byDeclaredTarget.has(m.tgcv_transformation_id))
      byDeclaredTarget.set(m.tgcv_transformation_id, new Set());
    byDeclaredTarget.get(m.tgcv_transformation_id).add(m.system_transition_id);
  });
  byDeclaredTransition.forEach(function (targets, id) {
    if (targets.size > 1)
      declaredMappingConflicts.push({
        code: 'DECLARED_TRANSITION_MULTIPLE_TARGETS',
        system_transition_id: id,
        tgcv_transformation_ids: Array.from(targets).sort(),
      });
  });
  byDeclaredTarget.forEach(function (transitions, id) {
    if (transitions.size > 1)
      declaredMappingConflicts.push({
        code: 'DECLARED_TARGET_MULTIPLE_TRANSITIONS',
        tgcv_transformation_id: id,
        system_transition_ids: Array.from(transitions).sort(),
      });
  });
  for (var transition of systemModel.transitions || []) {
    // Explicit user mappings are authoritative: do not generate a derived proposal
    // for an already-mapped transition or a transformation already claimed by one.
    if (declaredTransitionIds.has(transition.id)) {
      excludedByDeclaredMapping.push({
        system_transition_id: transition.id,
        reason: 'TRANSITION_ALREADY_DECLARED',
      });
      continue;
    }
    var boundaryMatches = catalogue.transformations.filter(function (target) {
      return target.source_state === transition.source && target.target_state === transition.target;
    });
    var matches = boundaryMatches.filter(function (target) {
      return !declaredTransformationIds.has(target.id);
    });
    boundaryMatches
      .filter(function (target) {
        return declaredTransformationIds.has(target.id);
      })
      .forEach(function (target) {
        excludedByDeclaredMapping.push({
          system_transition_id: transition.id,
          tgcv_transformation_id: target.id,
          reason: 'TARGET_ALREADY_DECLARED',
        });
      });
    for (var target of matches) {
      var identity = {
        algorithm: 'tgcv-correspondence-exact-boundary-001',
        catalogue_version: catalogue.version,
        source_model_sha256: sourceDigest,
        system_transition_id: transition.id,
        tgcv_transformation_id: target.id,
      };
      candidates.push({
        candidate_id: 'tcand-' + (await hash(identity, 'correspondence_candidate_id')),
        algorithm: identity.algorithm,
        algorithm_version: '1',
        catalogue_version: catalogue.version,
        source_model_id: systemModel.model_id || null,
        source_model_sha256: sourceDigest,
        system_transition_id: transition.id,
        tgcv_transformation_id: target.id,
        status: matches.length === 1 ? 'PROPOSED' : 'NEEDS_REVIEW',
        evidence: {
          kind: 'exact_declared_state_boundary_match',
          system_source_state: transition.source,
          system_target_state: transition.target,
          catalogue_source_state: target.source_state,
          catalogue_target_state: target.target_state,
          condition: transition.condition || null,
        },
        rationale:
          matches.length === 1
            ? 'Los estados de origen y destino coinciden exactamente con una única transformación del catálogo declarado; la correspondencia sigue siendo una propuesta.'
            : 'Hay varias transformaciones del catálogo con los mismos estados de origen y destino; requiere revisión explícita.',
        decision: null,
      });
    }
  }
  return {
    schema: 'tgcv-correspondence-candidates-001',
    algorithm: 'tgcv-correspondence-exact-boundary-001',
    algorithm_version: '1',
    source_model_sha256: sourceDigest,
    catalogue_version: catalogue.version,
    candidates: candidates,
    excluded_by_declared_mapping: excludedByDeclaredMapping,
    declared_mapping_conflicts: declaredMappingConflicts,
  };
}
async function validateAcceptedCorrespondenceCandidates(model, catalogue, candidates, existing) {
  assert(model && catalogue && Array.isArray(candidates), 'Faltan modelo, catálogo o propuestas.');
  var sourceSha = await hash(model, 'correspondence_source_model'),
    catalogueSha = await hash(catalogue, 'tgcv_correspondence_catalogue'),
    ts = new Map(
      (model.transitions || []).map(function (t) {
        return [t.id, t];
      }),
    ),
    targets = new Map(
      catalogue.transformations.map(function (t) {
        return [t.id, t];
      }),
    ),
    declared =
      model.tgcv_mapping && Array.isArray(model.tgcv_mapping.mappings)
        ? model.tgcv_mapping.mappings
        : [],
    prior = Array.isArray(existing) ? existing : [],
    out = [],
    conflicts = [],
    accepted = candidates.filter(function (x) {
      return x.decision === 'ACCEPTED';
    }),
    batchConflictIds = new Set();
  accepted.forEach(function (x, i) {
    accepted.slice(i + 1).forEach(function (y) {
      if (
        x.system_transition_id === y.system_transition_id ||
        x.tgcv_transformation_id === y.tgcv_transformation_id
      ) {
        batchConflictIds.add(x.candidate_id);
        batchConflictIds.add(y.candidate_id);
      }
    });
  });
  accepted.forEach(function (x) {
    var t = ts.get(x.system_transition_id),
      g = targets.get(x.tgcv_transformation_id),
      problem = batchConflictIds.has(x.candidate_id)
        ? 'Conflicto entre propuestas aceptadas en la misma operación.'
        : null;
    if (
      x.status !== 'PROPOSED' &&
      !(
        x.status === 'NEEDS_REVIEW' &&
        x.resolution &&
        x.resolution.action === 'SELECTED_IN_CONFLICT' &&
        x.resolution.chosen_candidate_id === x.candidate_id
      )
    )
      problem =
        'La propuesta no tiene estado PROPOSED ni una selección explícita registrada para resolver la ambigüedad.';
    else if (x.source_model_sha256 !== sourceSha)
      problem = 'La propuesta pertenece a otra versión del modelo.';
    else if (
      x.catalogue_version !== catalogue.version ||
      x.algorithm !== 'tgcv-correspondence-exact-boundary-001' ||
      x.algorithm_version !== '1'
    )
      problem = 'La versión del catálogo o algoritmo ya no coincide.';
    else if (!t || !g) problem = 'La transición o transformación referenciada ya no existe.';
    else if (
      !x.evidence ||
      x.evidence.system_source_state !== t.source ||
      x.evidence.system_target_state !== t.target ||
      x.evidence.catalogue_source_state !== g.source_state ||
      x.evidence.catalogue_target_state !== g.target_state ||
      t.source !== g.source_state ||
      t.target !== g.target_state
    )
      problem = 'La evidencia exacta ya no coincide con el modelo y catálogo.';
    else if (
      declared.some(function (m) {
        return (
          m.system_transition_id === x.system_transition_id ||
          m.tgcv_transformation_id === x.tgcv_transformation_id
        );
      })
    )
      problem = 'Conflicto con una correspondencia declarada por el usuario.';
    else if (
      prior.some(function (m) {
        return (
          m.candidate_id !== x.candidate_id &&
          m.status === 'EFFECTIVE' &&
          (m.system_transition_id === x.system_transition_id ||
            m.tgcv_transformation_id === x.tgcv_transformation_id)
        );
      })
    )
      problem = 'Conflicto con otra correspondencia derivada efectiva.';
    else if (
      out.some(function (m) {
        return (
          m.system_transition_id === x.system_transition_id ||
          m.tgcv_transformation_id === x.tgcv_transformation_id
        );
      })
    )
      problem = 'Conflicto entre propuestas aceptadas en la misma operación.';
    if (problem) {
      conflicts.push({
        candidate_id: x.candidate_id,
        code: 'CONFLICT_NEEDS_REVIEW',
        message: problem,
      });
      return;
    }
    var old = prior.find(function (m) {
      return (
        m.candidate_id === x.candidate_id &&
        m.status === 'EFFECTIVE' &&
        m.source_model_sha256 === sourceSha &&
        m.catalogue_version === catalogue.version &&
        m.catalogue_sha256 === catalogueSha
      );
    });
    out.push(
      old || {
        mapping_id: 'teff-' + x.candidate_id.slice(6),
        candidate_id: x.candidate_id,
        system_transition_id: x.system_transition_id,
        tgcv_transformation_id: x.tgcv_transformation_id,
        source_model_sha256: sourceSha,
        catalogue_version: catalogue.version,
        catalogue_sha256: catalogueSha,
        algorithm: x.algorithm,
        algorithm_version: x.algorithm_version,
        decision: 'ACCEPTED',
        provenance: 'derived-and-accepted',
        status: 'EFFECTIVE',
        evidence: JSON.parse(JSON.stringify(x.evidence)),
      },
    );
  });
  return {
    schema: 'tgcv-effective-mappings-001',
    source_model_sha256: sourceSha,
    catalogue_version: catalogue.version,
    catalogue_sha256: catalogueSha,
    mappings: out,
    conflicts: conflicts,
  };
}

export { deriveTgcvCorrespondenceCandidates, validateAcceptedCorrespondenceCandidates };
