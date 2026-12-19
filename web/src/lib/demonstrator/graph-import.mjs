// Bounded historical transcription and graph file adapters from d717c368.
function modelFromEdges(edges, sourceName) {
  const states = [];
  const seen = new Set();
  function addState(id) {
    id = String(id).trim();
    if (!id) throw new Error('Se encontró un estado sin identificador.');
    if (!seen.has(id)) {
      seen.add(id);
      states.push(id);
    }
  }
  edges.forEach(function (e) {
    addState(e[0]);
    addState(e[1]);
  });
  if (!states.length) throw new Error('No se encontraron conexiones dirigidas en el archivo.');
  if (states.length > 500 || edges.length > 2000)
    throw new Error('El grafo supera el límite de 500 estados o 2000 transiciones.');
  const transitions = edges.map(function (e, i) {
    var t = { id: 't_import_' + (i + 1), source: e[0], target: e[1] };
    if (e[2]) t.condition = e[2];
    return t;
  });
  return {
    schema_version: edges.some(function (e) {
      return !!e[2];
    })
      ? 'collective-toy-input-002'
      : 'collective-toy-input-001',
    model_id: 'imported-' + sourceName.replace(/[^a-zA-Z0-9_-]/g, '-').slice(0, 50),
    initial_state: states[0],
    states: states,
    transitions: transitions,
    relations: [],
    rule_profile: { type: 'temporal_prerequisite_graph', version: '1' },
    scenarios: [
      { id: 'baseline', disabled_transitions: [] },
      { id: 'import_check', disabled_transitions: [] },
    ],
    exploration: { max_depth: 100, max_trajectories: 10000 },
  };
}
function parseGraphText(text, fileName) {
  var ext = (fileName.split('.').pop() || '').toLowerCase(),
    edges = [];
  if (ext === 'graphml' || /<graphml\b/i.test(text)) {
    var xml = new globalThis.DOMParser().parseFromString(text, 'application/xml');
    if (xml.querySelector('parsererror')) throw new Error('El archivo GraphML no es XML válido.');
    xml.querySelectorAll('graph > edge, graphml graph edge').forEach(function (e) {
      var a = e.getAttribute('source'),
        b = e.getAttribute('target');
      if (a && b) edges.push([a, b]);
    });
  } else if (
    ext === 'mmd' ||
    ext === 'mermaid' ||
    /\bflowchart\b|\bgraph\s+(TD|TB|BT|LR|RL)\b/i.test(text)
  ) {
    text.split(/\r?\n/).forEach(function (line) {
      var re = /([\w.-]+)\s*(?:-->|---|==>|-\.->)\s*(?:\|[^|]*\|\s*)?([\w.-]+)/g,
        m;
      while ((m = re.exec(line))) edges.push([m[1], m[2]]);
    });
  } else {
    text.split(/\r?\n/).forEach(function (line) {
      var clean = line.replace(/\/\/.*$/, '').trim(),
        re = /"([^"]+)"|([\w.-]+)\s*(?:->|--)/g,
        m,
        source = null;
      while ((m = re.exec(clean))) {
        if (source === null) {
          source = m[1] || m[2];
        } else {
          var target = m[1] || m[2];
          if (target && target !== source) {
            edges.push([source, target]);
            source = null;
          }
        }
      }
      var directed = /^\s*([\w.-]+)\s*->\s*([\w.-]+)/.exec(clean);
      if (
        directed &&
        !edges.some(function (e) {
          return e[0] === directed[1] && e[1] === directed[2];
        })
      )
        edges.push([directed[1], directed[2]]);
    });
  }
  return modelFromEdges(edges, fileName.replace(/\.[^.]+$/, '') || 'graph');
}
function generatedModelFromDimensions(stateCount, edgeCount, systemType) {
  if (!Number.isInteger(stateCount) || stateCount < 1 || stateCount > 500)
    throw new Error('El número de estados debe estar entre 1 y 500.');
  if (!Number.isInteger(edgeCount) || edgeCount < 0 || edgeCount > 2000)
    throw new Error('El número de conexiones debe estar entre 0 y 2000.');
  if (edgeCount > stateCount * stateCount)
    throw new Error(
      'Con ' +
        stateCount +
        ' estados no se pueden generar ' +
        edgeCount +
        ' conexiones dirigidas distintas sin duplicar aristas; reduce el número de conexiones.',
    );
  var states = Array.from({ length: stateCount }, function (_, i) {
      return 'Estado ' + (i + 1);
    }),
    pairs = [],
    used = new Set();
  function add(a, b) {
    var key = a + ':' + b;
    if (used.has(key) || pairs.length >= edgeCount) return;
    used.add(key);
    pairs.push([a, b]);
  }
  for (var i = 0; i < stateCount - 1 && pairs.length < edgeCount; i++) add(i, i + 1);
  for (var a = 0; a < stateCount && pairs.length < edgeCount; a++)
    for (var b = 0; b < stateCount && pairs.length < edgeCount; b++) if (a !== b) add(a, b);
  for (var c = 0; c < stateCount && pairs.length < edgeCount; c++) add(c, c);
  var slug =
    String(systemType || 'generico')
      .normalize('NFD')
      .replace(/[\u0300-\u036f]/g, '')
      .toLowerCase()
      .replace(/[^a-z0-9_-]+/g, '-')
      .replace(/^-+|-+$/g, '')
      .slice(0, 42) || 'generico';
  var model = {
    schema_version: 'collective-toy-input-001',
    model_id: 'generated-' + slug,
    initial_state: states[0],
    states: states,
    transitions: pairs.map(function (pair, i) {
      return { id: 't_generated_' + (i + 1), source: states[pair[0]], target: states[pair[1]] };
    }),
    relations: [],
    rule_profile: { type: 'temporal_prerequisite_graph', version: '1' },
    scenarios: [
      { id: 'baseline', disabled_transitions: [] },
      { id: 'generated_check', disabled_transitions: [] },
    ],
    exploration: { max_depth: 100, max_trajectories: 10000 },
  };
  return {
    model: model,
    unparsed: [],
    summary:
      'Grafo genérico de inicio rápido' +
      (systemType ? ' para «' + systemType + '»' : '') +
      '; topología dirigida ilustrativa y editable.',
  };
}
function parseCompactGraphInstruction(text) {
  var raw = String(text || '')
      .trim()
      .replace(/[.!?]+$/, '')
      .replace(/\s+/g, ' '),
    patterns = [
      {
        re: /^(?:quiero\s+)?modelar\s+un\s+sistema\s+de\s+(.+?)\s+con\s+(\d+)\s+(?:estados?|nodos?)\s+(?:e|y)\s+(\d+)\s+(?:conexiones?|transiciones?|aristas?)$/i,
        type: 1,
        n: 2,
        m: 3,
      },
      {
        re: /^(?:construye|genera|representa|crea|modela)\s+(?:un\s+)?sistema\s+con\s+(\d+)\s+(?:estados?|nodos?)\s+(?:e|y)\s+(\d+)\s+(?:conexiones?|transiciones?|aristas?)(?:\s+de\s+(?:un\s+)?sistema\s+de\s+(.+))?$/i,
        n: 1,
        m: 2,
        type: 3,
      },
      {
        re: /^(?:construye|genera|representa|crea|modela)\s+(?:un\s+)?grafo\s+de\s+(\d+)\s+nodos?\s+(?:de|para)\s+(?:un\s+)?sistema\s+de\s+(.+)$/i,
        n: 1,
        type: 2,
      },
      {
        re: /^(?:construye|genera|representa|crea|modela)\s+(?:un\s+)?grafo\s+de\s+(?:un\s+)?sistema\s+de\s+(.+?)\s+que\s+consta\s+de\s+(\d+)\s+(?:estados?|nodos?)\s+(?:e|y)\s+(\d+)\s+(?:conexiones?|transiciones?|aristas?)$/i,
        type: 1,
        n: 2,
        m: 3,
      },
      {
        re: /^(?:genera|construye|representa|crea|modela)\s+(?:un\s+)?grafo\s+de\s+(\d+)\s+(?:estados?|nodos?)\s+(?:de|para)\s+(?:un\s+)?sistema\s+de\s+(.+)$/i,
        n: 1,
        type: 2,
      },
      {
        re: /^(?:genera|construye|representa|crea|modela)\s+(?:un\s+)?grafo\s+de\s+(\d+)\s+(?:estados?|nodos?)$/i,
        n: 1,
      },
      {
        re: /^(?:genera|construye|representa|crea|modela)\s+(?:un\s+)?sistema\s+de\s+(\d+)\s+(?:estados?|nodos?)$/i,
        n: 1,
      },
      {
        re: /^(?:genera|construye|representa|crea|modela)\s+(?:un\s+)?grafo\s+de\s+(?:un\s+)?sistema\s+de\s+(.+?)\s+que\s+consta\s+de\s+(\d+)\s+(?:estados?|nodos?)$/i,
        type: 1,
        n: 2,
      },
    ];
  for (var i = 0; i < patterns.length; i++) {
    var spec = patterns[i],
      match = spec.re.exec(raw);
    if (!match) continue;
    var n = Number(match[spec.n]),
      m = spec.m ? Number(match[spec.m]) : Math.max(0, n - 1),
      type = spec.type
        ? String(match[spec.type] || '')
            .trim()
            .replace(/[.!?]+$/, '')
        : null;
    if (type && /\s+(?:que\s+consta\s+de|con)\s+\d+\s+(?:estados?|nodos?)$/i.test(type))
      type = type.replace(/\s+(?:que\s+consta\s+de|con)\s+\d+\s+(?:estados?|nodos?)$/i, '').trim();
    var result = generatedModelFromDimensions(n, m, type);
    result.summary += ' Dimensiones solicitadas: ' + n + ' estados y ' + m + ' conexiones.';
    return result;
  }
  return null;
}
function parseExplicitArrowGraph(text) {
  if (!/(?:-->|->|→)/.test(text)) return null;
  var raw = String(text || '').trim(),
    firstArrow = raw.search(/(?:-->|->|→)/),
    colon = raw.indexOf(':');
  if (
    colon >= 0 &&
    colon < firstArrow &&
    /(?:estado|transici|grafo|sistema|conexi|arista)/i.test(raw.slice(0, colon))
  )
    raw = raw.slice(colon + 1);
  var chunks = raw.split(
      /[\n;]+|(?<=\.)\s+(?=[^.\n;]*?(?:-->|->|→))|,(?=\s*[^,\n;]+?\s*(?:-->|->|→))/,
    ),
    edges = [];
  chunks.forEach(function (chunk) {
    chunk = chunk.trim().replace(/[.!?]+$/, '');
    if (!chunk) return;
    var parts = chunk.split(/\s*(?:-->|->|→)\s*/);
    if (parts.length < 2) return;
    parts[0] = parts[0]
      .replace(/^(?:(?:genera|construye|representa|crea|modela)\b[^:]*:\s*)/i, '')
      .trim();
    for (var i = 0; i < parts.length - 1; i++) {
      var source = parts[i].trim().replace(/^[.\s]+|[.\s]+$/g, ''),
        target = parts[i + 1].trim().replace(/^[.\s]+|[.\s]+$/g, '');
      if (source && target && source.toLowerCase() !== target.toLowerCase())
        edges.push([source, target]);
    }
  });
  if (!edges.length) return null;
  var model = modelFromEdges(edges, 'texto_grafo_explicito');
  return {
    model: model,
    unparsed: [],
    summary: 'Grafo construido a partir de las transiciones explícitas indicadas por el usuario.',
  };
}
function parseNaturalLanguageSystem(text) {
  var compact = parseCompactGraphInstruction(text);
  if (compact) return compact;
  var explicit = parseExplicitArrowGraph(text);
  if (explicit) return explicit;
  var sentences = text
      .split(/[\n;]+|(?<=[.!?])\s+/)
      .map(function (s) {
        return s.trim();
      })
      .filter(Boolean),
    edges = [],
    unparsed = [];
  function cleanLabel(s) {
    return s
      .trim()
      .replace(/^(?:(?:el|la|los|las|un|una|unos|unas)\s+|estado de\s+)/i, '')
      .replace(/[.?!,:]+$/, '')
      .trim()
      .replace(/\s+/g, ' ')
      .slice(0, 80);
  }
  function add(a, b, condition) {
    a = cleanLabel(a);
    b = cleanLabel(b);
    condition = condition
      ? condition
          .trim()
          .replace(/[.?!,:]+$/, '')
          .trim()
      : undefined;
    if (a.length < 2 || b.length < 2 || a.toLowerCase() === b.toLowerCase()) return false;
    var old = edges.find(function (e) {
      return (
        e[0].toLowerCase() === a.toLowerCase() &&
        e[1].toLowerCase() === b.toLowerCase() &&
        String(e[2] || '') === String(condition || '')
      );
    });
    if (!old) edges.push([a, b, condition]);
    return true;
  }
  sentences.forEach(function (sentence) {
    var s = sentence.replace(/^\s*(?:por ejemplo|además|después|entonces)\s*[:,]?\s*/i, ''),
      condition = '',
      m,
      matched = false;
    if (
      /\b(?:salvo que|salvo en el caso de que|excepto si|excepto que|excepto cuando|excepto en caso de que|excepto en caso de|a menos que|a no ser que)\b/i.test(
        s,
      )
    ) {
      unparsed.push(sentence);
      return;
    }
    var leading = /^\s*(?:siempre que|si|cuando|en caso de)\s+(.+?),\s*(.+)$/i.exec(s);
    if (leading) {
      condition = leading[1].trim();
      s = leading[2].trim();
    } else {
      var trailing = /^(.+?)\s+(?:siempre que|cuando|en caso de|si)\s+(.+)$/i.exec(s);
      if (trailing) {
        s = trailing[1].trim();
        condition = trailing[2].trim();
      }
    }
    if (
      condition &&
      /(?:^|[^A-Za-z0-9_])quiz[aá]s?(?=$|[^A-Za-z0-9_])|\btal vez\b|\bposiblemente\b|\bprobablemente\b|\bdepende de\b|\bno está claro\b/i.test(
        condition,
      )
    ) {
      unparsed.push(sentence);
      return;
    }
    if (/\b(?:no|nunca|jamás|evita|impide|imposibilita|salvo que|excepto si)\b/i.test(s)) {
      unparsed.push(sentence);
      return;
    }
    if (
      /\bestado\s+de\s+[^,.!?;]+?\s+es\s+seguido\s+por\s+(?:el\s+)?estado\s+de\s+[^,.!?;]+?\s+y\s+(?:después\s+)?por\s+(?:el\s+)?estado\s+de\b/i.test(
        s,
      )
    ) {
      unparsed.push(sentence);
      return;
    }
    var patterns = [
      /\b(?:el\s+)?estado\s+de\s+([^,.!?;]+?)\s+es\s+seguido\s+por\s+(?:el\s+)?estado\s+de\s+([^,.!?;]+)/i,
      /\bvuelve\s+de\s+([^,.!?;]+?)\s+a\s+([^,.!?;]+)/i,
      /\b(?:pasa|transita|cambia|evoluciona|avanza)\s+(?:del estado de\s+|de\s+)([^,.!?;]+?)\s+(?:a|hacia|al estado de)\s+([^,.!?;]+)/i,
      /\bse transforma\s+(?:de\s+)?([^,.!?;]+?)\s+(?:en|a)\s+([^,.!?;]+)/i,
      /\b(?:desde|partiendo de)\s+([^,.!?;]+?)\s*,?\s+(?:el sistema\s+)?(?:pasa|transita|avanza|cambia|evoluciona|llega)\s+(?:a|hacia)\s+([^,.!?;]+)/i,
      /\b([^,.!?;]{2,70}?)\s+(?:conduce|lleva|da lugar)\s+(?:a|hacia)\s+([^,.!?;]+)/i,
      /\b([^,.!?;]{2,70}?)\s+(?:pasa|transita|avanza|cambia|evoluciona|se transforma|se convierte)\s+(?:a|hacia|en)\s+([^,.!?;]+)/i,
    ];
    for (var i = 0; i < patterns.length; i++) {
      m = patterns[i].exec(s);
      if (m && add(m[1], m[2], condition)) {
        matched = true;
        break;
      }
    }
    if (!matched) unparsed.push(sentence);
  });
  if (!edges.length) {
    var parseError = new Error(
      'No se identificaron transiciones con suficiente claridad. Describe relaciones explícitas, por ejemplo: «El proceso pasa de reposo a ejecución» o «La ejecución conduce a resultado». No se ha generado ningún grafo.' +
        (unparsed.length
          ? ' Frases pendientes de aclaración: ' +
            unparsed.join(' | ') +
            '. Reformula o aclara estas frases antes de continuar.'
          : ''),
    );
    parseError.unparsed = unparsed;
    throw parseError;
  }
  var model = modelFromEdges(edges, 'descripcion_sistema');
  model.transitions.forEach(function (t, i) {
    if (edges[i][2]) t.condition = edges[i][2];
  });
  return { model: model, unparsed: unparsed };
}
export { parseGraphText, parseNaturalLanguageSystem };
