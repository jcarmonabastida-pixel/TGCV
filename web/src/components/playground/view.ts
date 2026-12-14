import catalog from './catalog.json';
import { comparison, structure, verify, resolve, direction, type Assessment } from './model';
export async function mount(
  root: HTMLElement,
  calculate = structure,
  source = catalog,
  assessment: Assessment = { alternative: false, d2: false, interference: false, s3: true },
) {
  const en = root.lang === 'en';
  const app = root.querySelector<HTMLElement>('[data-app]')!;
  const live = root.querySelector<HTMLElement>('.pg-live')!;
  let revision = 0;
  // Pin the trusted local reference, then compare the current input on every update.
  const baseline = JSON.stringify(catalog);
  let trusted = await verify().catch(() => false);
  function message(reason: string) {
    switch (reason) {
      case 'measurement':
        return en ? 'Insufficient measurement' : 'Medición insuficiente';
      case 'attribution':
        return en ? 'Attribution not identified' : 'Atribución no identificada';
      case 'coverage':
        return en
          ? 'No evidence for this configuration. This does not imply zero effect.'
          : 'Sin evidencia para esta configuración. No implica efecto cero.';
      default:
        return en ? 'The source could not be verified' : 'No se pudo verificar la fuente';
    }
  }
  const ids = catalog.profiles.map((p) => p.id);
  const pairs = catalog.rows.slice(9).map((r) => [ids.indexOf(r.lhs!), ids.indexOf(r.rhs!)]);
  const data: Record<string, number[]> = Object.fromEntries(
    catalog.rows.map((r) => [r.id, [r.estimate, r.lower, r.upper]]),
  );
  let m = 0,
    i = 0,
    on = false,
    s = 4,
    k = 1,
    bar = 0,
    compare = false,
    contrast = 0;
  function table(keys: string[]) {
    return (
      '<table><caption>' +
      t('Unidades de efecto', 'Effect units') +
      '</caption><tbody>' +
      keys
        .map(
          (key) =>
            '<tr><th scope="row">' +
            key +
            '</th>' +
            data[key]
              .map(
                (v, j) =>
                  '<td>' +
                  t(['Estimación', 'Inferior', 'Superior'], ['Estimate', 'Lower', 'Upper'])[j] +
                  ' ' +
                  n(v) +
                  '</td>',
              )
              .join('') +
            '</tr>',
        )
        .join('') +
      '</tbody></table>'
    );
  }
  const t = <T>(a: T, b: T) => (en ? b : a),
    n = (x: number) =>
      (x > 0 ? '+' : '') +
      x
        .toFixed(6)
        .replace('-', '−')
        .replace('.', en ? '.' : ','),
    btn = (id: string, title: string, active: boolean | null = null, cl = '') =>
      '<button id="pg-' +
      id +
      '" class="' +
      cl +
      '" ' +
      (active == null ? '' : 'aria-pressed="' + active + '"') +
      '>' +
      title +
      '</button>';
  function sel(id: string, title: string, a: string[], v: number) {
    return (
      '<label>' +
      title +
      '<select id="pg-' +
      id +
      '">' +
      a
        .map(
          (x, j) =>
            '<option value="' + j + '" ' + (v === j ? 'selected' : '') + '>' + x + '</option>',
        )
        .join('') +
      '</select></label>'
    );
  }
  function plot(key: string, r = 0.25) {
    const row = resolve(key, m === 2, revision, revision, assessment);
    if (typeof row === 'string') throw Error(row);
    const { estimate: x, lower: l, upper: u } = row,
      pos = (a: number) => 50 + (a * 50) / r;
    return (
      '<b>' +
      n(x) +
      '</b> · ' +
      (l > 0
        ? t('Positivo', 'Positive')
        : u < 0
          ? t('Negativo', 'Negative')
          : t('Signo incierto', 'Uncertain sign')) +
      '<div class="axis" aria-hidden="true"><i style="left:' +
      pos(l) +
      '%;width:' +
      (pos(u) - pos(l)) +
      '%"></i><b style="left:' +
      pos(x) +
      '%"></b></div><div class="scale" aria-hidden="true"><span>−' +
      String(r).replace('.', en ? '.' : ',') +
      '</span><span>0</span><span>+' +
      String(r).replace('.', en ? '.' : ',') +
      '</span></div>' +
      t('Intervalo del 95 %', '95% interval') +
      ' [' +
      n(l) +
      ' … ' +
      n(u) +
      ']' +
      (r === 0.5 && direction(l, u) === 0
        ? t(
            ' Incluye cero. No demuestra equivalencia.',
            ' Includes zero. This does not establish equivalence.',
          )
        : '')
    );
  }
  function diagram(a: number) {
    return (
      '<svg viewBox="0 0 180 92" aria-hidden="true"><g fill="none" stroke="#176b78" stroke-width="2"><rect x="6" y="7" width="168" height="78" rx="18" stroke-dasharray="4 4"/><circle cx="37" cy="46" r="20" fill="#d2e7e5"/><path d="M27 46h20m-10 -10v20"/><path d="M57 46H121" ' +
      (a === 1 ? '' : 'stroke-dasharray="4 4"') +
      '/><rect x="123" y="26" width="40" height="40" rx="8"/><path d="M132 39h22m-22 8h22m-22 8h14"/></g>' +
      (a === 1
        ? '<path d="M108 39l11 7-11 7" fill="none" stroke="#176b78" stroke-width="3"/>'
        : '<circle cx="89" cy="46" r="14" fill="#9c542f"/><text x="89" y="52" text-anchor="middle" fill="white" font-size="19">' +
          (a === 0 ? '−' : '?') +
          '</text>') +
      '</svg>'
    );
  }
  function draw(focus = '', invalid = false) {
    const free = m === 2;
    const check = comparison(free ? k : +on, source, calculate);
    const fallback = check?.precomputed && !free;
    const structuralError = (invalid && focus === 'k') || !check || (free && check.precomputed);
    const a = structuralError ? 2 : (check?.state ?? 2);
    const selected = !free && on && a === 1;
    const row = resolve(ids[i], free, revision, revision, assessment, source);
    const issue =
      structuralError || invalid || !trusted || JSON.stringify(source) !== baseline
        ? 'integrity'
        : free
          ? 'coverage'
          : selected && typeof row === 'string'
            ? row
            : null;
    const ready = selected && !issue;
    if (!ready) compare = false;
    const tip = t(
      'La opción permite solicitar un despliegue. No aporta recursos ni asegura su ejecución.',
      'The option lets the system request deployment. It provides no resources or guarantee of execution.',
    );
    const parameters = t(
      [
        'Éxito completo, error 0',
        'Intento 0',
        'Error 1',
        'Viabilidad temporal 0',
        'Ejecución 0,8 / 0,95 · error 0,1',
        'Ejecución 0,8 / 0,2 · error 0,1',
        'Ejecución 0,8 / 0,95 · error 1',
        'Instalación y activación 0,8',
        'Instalación y activación 0,2',
      ],
      [
        'Full success, error 0',
        'Attempt 0',
        'Error 1',
        'Temporal feasibility 0',
        'Execution 0.8 / 0.95 · error 0.1',
        'Execution 0.8 / 0.2 · error 0.1',
        'Execution 0.8 / 0.95 · error 1',
        'Installation and activation 0.8',
        'Installation and activation 0.2',
      ],
    );
    const names = t(
      [
        'Sin error',
        'Sin intento de despliegue',
        'Controlador erróneo',
        'Ruta inviable',
        'Dos rutas · ejecución alta',
        'Dos rutas · ejecución limitada',
        'Dos rutas · error',
        'Operación facilitada',
        'Operación restringida',
      ],
      [
        'No error',
        'No deployment attempt',
        'Controller error',
        'Infeasible route',
        'Two routes · high execution',
        'Two routes · limited execution',
        'Two routes · error',
        'Fewer operating barriers',
        'More operating barriers',
      ],
    );
    const stages = t(
      ['Acceso', 'Alcance', 'Selección', 'Ejecución', 'Despliegue', 'Medición'],
      ['Access', 'Reach', 'Selection', 'Execution', 'Deployment', 'Measurement'],
    );
    const reasons = t(
      [
        'El despliegue funciona sin error. La continuidad mejora en esta referencia.',
        'No se intenta desplegar aunque la ruta pueda ejecutarse.',
        'El controlador actúa de forma errónea y puede perjudicar la admisión.',
        'El tiempo impide alcanzar el objetivo antes de poder elegir la ruta.',
        'Dos rutas llegan al mismo objetivo. La alternativa tiene alta probabilidad de ejecución.',
        'La ruta alternativa tiene menor probabilidad de ejecutarse.',
        'Hay dos rutas, pero el controlador opera con error.',
        'Instalar y activar es más probable en este perfil.',
        'Se reducen juntas las probabilidades de instalación y activación.',
      ],
      [
        'Deployment works without error. Continuity improves in this reference case.',
        'No deployment is attempted even though the route can run.',
        'The controller acts incorrectly and can harm admission.',
        'The deadline rules out reaching the target before route selection.',
        'Two routes lead to one target. The alternative has a high execution probability.',
        'The alternative route has a lower execution probability.',
        'There are two routes but the controller acts incorrectly.',
        'Installation and activation are more likely in this profile.',
        'Installation and activation probabilities are both reduced.',
      ],
    );
    const stage = i === 3 ? 1 : [4, 5].includes(i) ? 3 : 4;
    const description = t(
      [
        tip,
        '¿Hay una ruta viable hasta el objetivo dentro del plazo?',
        '¿Se eligen el objetivo y una ruta disponible? Elegir no equivale a ejecutar.',
        '¿Puede completarse la ruta elegida? Una segunda ruta no añade otra transformación.',
        '¿Se intenta instalar, configurar y activar el controlador? También importa cómo funciona.',
        'Se analiza la continuidad de admisión. Una medición insuficiente impediría mostrar un efecto.',
      ],
      [
        tip,
        'Can a route reach the target in time?',
        'Are a target and an available route selected? Choosing does not imply execution.',
        'Can the chosen route be completed? A second route adds no new transformation.',
        'Is there an attempt to install, configure and activate the controller? Its behaviour matters too.',
        'Admission continuity is assessed. Inadequate measurement would prevent reporting an effect.',
      ],
    );
    const status =
      a === 2
        ? t('Sin verificar', 'Unverified')
        : a
          ? t('1 accesible', '1 accessible')
          : t('0 accesibles', '0 accessible');
    const block =
      a !== 1 ? 0 : free ? (bar === 5 ? -1 : bar || -1) : i === 3 ? 1 : i === 1 ? 4 : -1;
    const sign = ready
      ? direction(data[ids[i]][1], data[ids[i]][2]) === 1
        ? t('Favorable', 'Favourable')
        : data[ids[i]][2] < 0
          ? t('Adverso', 'Adverse')
          : t('Indeterminado', 'Uncertain')
      : '';
    const none = issue
      ? message(issue)
      : t('Habilita la solicitud para comparar', 'Enable the request to compare');
    const unavailable = t(
      'No se pudo verificar la comparación estructural.',
      'The structural comparison could not be verified.',
    );
    const active = free ? (bar === 5 ? 4 : bar) : stage;
    const title = t('¿Qué cambia al abrir una opción?', 'What changes when an option opens?');
    const detailsOpen = app.querySelector('details[open]');

    app.innerHTML = `
<small class="cv">PLAYGROUND · ${t('EXPERIMENTO SINTÉTICO', 'SYNTHETIC EXPERIMENT')}</small>
${fallback ? t('Fichas precalculadas', 'Precomputed cards') : ''}
<h3>${title}</h3><p>${t('Un sistema puede solicitar un cambio. ¿Conseguirá mantener la admisión del servicio?', 'A system can request a change. Will it maintain service admission?')}</p>
<fieldset><legend>${t('Explorar', 'Explore')}</legend><div class="modes">${t(
      ['Guía', '9 casos', 'Exploración libre'],
      ['Guide', '9 cases', 'Explore freely'],
    )
      .map((v, j) => btn('m' + j, v, m === j))
      .join('')}${btn('reset', t('Reiniciar', 'Reset'))}</div></fieldset>
<section><div class="row">${
      free
        ? sel(
            'k',
            t('Permiso de solicitud', 'Request permission'),
            t(['Ausente', 'Válido', 'Sin verificar'], ['Absent', 'Valid', 'Unverified']),
            k,
          ) +
          sel(
            'bar',
            t('Barrera ilustrativa', 'Illustrative barrier'),
            [
              t('Ninguna impuesta', 'None imposed'),
              ...stages.slice(1, 5),
              t('Error del controlador', 'Controller error'),
            ],
            bar,
          )
        : btn(
            'apply',
            on
              ? t('↶ Deshacer apertura', '↶ Undo opening')
              : t('Habilitar la solicitud →', 'Enable request →'),
            null,
            'primary',
          ) +
          (m === 1
            ? sel(
                'profile',
                t('Perfil documentado', 'Documented profile'),
                ids.map((x, j) => x + ' · ' + names[j]),
                i,
              )
            : names
                .slice(0, 3)
                .map((v, j) => btn('p' + j, v, i === j))
                .join(''))
    }</div>
${m === 1 && i !== 1 ? '<p class="pg-selected">' + ids[i] + ' · ' + names[i] + '</p>' : ''}
${free ? (structuralError ? '' : '<p>' + t('Seis requisitos fijos satisfechos. Solo el permiso cambia la accesibilidad. La barrera explica una dificultad posterior.', 'Six fixed requirements are met. Only permission changes accessibility. The barrier illustrates a later obstacle.') + '</p>') + btn('restore', t('Restaurar perfil documentado', 'Restore documented profile') + ' · ' + names[i]) : ''}</section>
<div class="grid"><article><small>01 / ${t('DEDUCCIÓN ESTRUCTURAL', 'STRUCTURAL DEDUCTION')}</small><h4>${t('Transformación disponible', 'Available transformation')}</h4>
${
  structuralError
    ? '<p role="alert">' + unavailable + '</p>'
    : `<div class="pair"><div>${t('Antes', 'Before')}${diagram(0)}<b>${t('0 accesibles', '0 accessible')}</b></div><div>${t('Después', 'After')}${diagram(a)}<b>${status}</b></div></div>
<p><b>${a === 2 ? t('Cambio desconocido', 'Unknown change') : a ? t('+1 opción abierta · 0 cerradas', '+1 option opened · 0 closed') : t('Sin cambio · 0 abiertas', 'No change · 0 opened')}</b></p>
<div class="note">${t('Servicio (+) y solicitud (documento). La flecha indica una posibilidad. No registra una ejecución ni predice un resultado real.', 'Service (+) and request (document). The arrow shows a possibility. It records no execution and predicts no real outcome.')}</div>`
}</article>
<article><small class="cv">02 / ${t('EVIDENCIA EXPERIMENTAL', 'EXPERIMENTAL EVIDENCE')}</small><h4>${t('Valor · continuidad de admisión', 'Value · admission continuity')}</h4>
<div class="cv result">${ready ? sign : none}</div>
${issue && (issue !== 'coverage' || structuralError) ? btn('retry', t('Volver a comprobar', 'Check again')) : ''}
${ready ? plot(ids[i]) + '<p>' + ids[i] + ' · ' + reasons[i] + '</p>' + (sign === t('Indeterminado', 'Uncertain') ? t('El intervalo incluye cero. No prueba ausencia de efecto.', 'The interval includes zero. It does not prove there is no effect.') : '') : structuralError ? '' : tip}
<p class="note">${t('La diferencia compara el permiso habilitado con su ausencia. No hay dos niveles individuales de Valor.', 'The estimate compares enabled permission against its absence. Individual before and after Value levels are unavailable.')}</p></article></div>
<section><small>03 / ${t('ESQUEMA EXPLICATIVO', 'EXPLANATORY MODEL')}</small><h4>${t('Sigue el proceso', 'Follow the process')}</h4><div class="row">${stages.map((v, j) => btn('s' + j, j + 1 + ' · ' + v + '<span>' + (structuralError ? '' : j === block ? (a === 2 ? t('Por verificar', 'Unverified') : t('Barrera', 'Barrier')) : j === active && a === 1 && (!free || bar) ? t('Mecanismo', 'Mechanism') : '') + '</span>', s === j, 'track')).join('')}</div>
<p><b>${stages[s]}.</b> ${description[s]} ${structuralError ? '' : block >= 0 && s > block && s < 5 ? t('Una condición previa impide confirmar este paso.', 'An earlier condition prevents confirming this step.') : ready && s === stage ? reasons[i] : free && bar === 5 && s === 4 ? t('El controlador puede actuar incorrectamente. Se desconoce el efecto.', 'The controller may act incorrectly. The effect is unknown.') : free && bar === s && s > 0 ? t('En este ejemplo el paso está bloqueado.', 'This step is blocked in this example.') : ''}</p></section>
${
  ready
    ? btn(
        'compare',
        t('Comparar los tres casos de referencia', 'Compare the three reference cases'),
        compare,
      ) +
      (compare
        ? '<section><h4>' +
          t('La misma apertura (+1), tres efectos', 'Same opening (+1), three effects') +
          '</h4>' +
          ids
            .slice(0, 3)
            .map((x, j) => '<div class="mini">' + x + ' · ' + names[j] + ' · ' + plot(x) + '</div>')
            .join('') +
          '</section>'
        : '')
    : ''
}
<details ${detailsOpen ? 'open' : ''}><summary>${t('Método, fuentes y límites', 'Method, sources and limits')}</summary>
${structuralError ? '' : `<p>${t('Accesibilidad significa que una transformación está disponible dentro del sistema, no la facilidad de uso de la interfaz. K1–K6 satisfechas. K7 acredita el permiso sobre una oportunidad existente. Los brazos Z_T=0 y 1 son condiciones alternativas. Una ruta viable no garantiza realización.', 'Accessibility here means a transformation is available within the system. Interface accessibility is a separate issue. K1–K6 are met. K7 establishes permission for an existing opportunity. Z_T=0 and 1 are alternative conditions. A feasible route does not guarantee realisation.')}</p>`}
${ready ? `<p>${t('Efecto directo sobre V_CONT ponderado por q_X, en unidades de efecto. Intervalos simultáneos del 95 % condicionados a 20 mundos por caso, 10 asignaciones por mundo. La incertidumbre de asignación no cubre otros sistemas ni el Valor general.', 'Direct q_X-weighted effect on V_CONT in effect units. Simultaneous 95% intervals conditional on 20 worlds per case, 10 assignments per world. Assignment uncertainty does not cover other systems or general Value.')}</p>` : ''}
${
  ready
    ? '<p>' +
      ids[i] +
      ' · ' +
      names[i] +
      ' · ' +
      t('Parámetros de diseño', 'Design parameters') +
      ' · ' +
      parameters[i] +
      (i >= 7
        ? t(
            ' · intento, configuración y operación 0,8 · error 0,1',
            ' · attempt, configuration and operation 0.8 · error 0.1',
          )
        : i >= 4
          ? t(' · duraciones 1 y 2, pesos iguales', ' · durations 1 and 2, equal weights')
          : '') +
      '</p>' +
      sel(
        'contrast',
        t(
          'Contrastes acreditados · primer caso menos segundo',
          'Documented contrasts · first case minus second',
        ),
        pairs.map(([x, y]) => ids[x] + ' − ' + ids[y]),
        contrast,
      ) +
      '<p>' +
      plot(Object.keys(data)[9 + contrast], 0.5) +
      '</p>' +
      table([ids[i], Object.keys(data)[9 + contrast]]) +
      t(
        'Límites conservadores. Las diferencias entre perfiles no aíslan mecanismos por sí solas.',
        'Conservative bounds. Differences between profiles alone do not isolate mechanisms.',
      )
    : ''
}
<p class="note">C10-S Direct Z_T · ${catalog.source} · ${catalog.scienceSHA} · ${t('Sin predicción material', 'No real-world prediction')} · PT4.1 · C10 v1.51</p></details>`;
    if (focus)
      (
        app.querySelector<HTMLElement>('#pg-' + focus) ??
        app.querySelector<HTMLElement>('#pg-retry') ??
        app.querySelector<HTMLElement>('#pg-apply') ??
        app.querySelector<HTMLElement>('#pg-m2')
      )?.focus();
    live.textContent =
      (structuralError ? unavailable : status) +
      ' · ' +
      (ready ? sign + ' ' + n(data[ids[i]][0]) : none) +
      ' · ' +
      stages[s];
  }
  function choose(j: number) {
    i = j;
    on = true;
    s = j === 3 ? 1 : [4, 5].includes(j) ? 3 : 4;
    compare = false;
  }
  app.addEventListener('click', (e) => {
    const b = e.target instanceof Element && e.target.closest('button');
    if (!b) return;
    let id = b.id.slice(3);

    if (id === 'retry') {
      const ticket = ++revision;
      void verify()
        .catch(() => false)
        .then((ok) => {
          if (ticket !== revision) return;
          trusted = ok;
          render('retry');
        });
      return;
    }
    if (id === 'reset') {
      m = i = bar = contrast = 0;
      k = 1;
      s = 4;
      on = compare = false;
      app.querySelector('details')?.removeAttribute('open');
      id = 'apply';
    } else if (id === 'apply') {
      on = !on;
      compare = false;
      s = on ? (i === 3 ? 1 : [4, 5].includes(i) ? 3 : 4) : 0;
    }
    if (id === 'restore') {
      m = 1;
      choose(i);
      id = 'profile';
    }
    if (id === 'compare') compare = !compare;
    if (/^m\d/.test(id)) {
      if (m === +id[1]) return render(id);
      m = +id[1];
      compare = false;
      if (m === 2) {
        k = 1;
        bar = 0;
        s = 0;
        on = false;
      } else choose(m === 0 && i > 2 ? 0 : i);
    }
    if (/^p\d/.test(id)) choose(+id[1]);
    if (/^s\d/.test(id)) s = +id[1];
    render(id);
  });
  app.addEventListener('change', (e) => {
    if (!(e.target instanceof HTMLSelectElement)) return;
    const id = e.target.id.slice(3),
      j = +e.target.value;
    const limits: Record<string, number> = {
      profile: ids.length,
      k: 3,
      bar: 6,
      contrast: pairs.length,
    };
    if (!Number.isInteger(j) || j < 0 || j >= limits[id] || e.target.selectedIndex !== j) {
      render(id, true);
      return;
    }
    if (id === 'profile') choose(j);
    if (id === 'k') {
      k = j;
      s = 0;
    }
    if (id === 'bar') {
      bar = j;
      s = j === 5 ? 4 : j;
    }
    if (id === 'contrast') contrast = j;
    render(id);
  });

  function render(id = '', invalid = false) {
    revision++;
    draw(id, invalid);
  }
  // Transfer bounded state only on the shared language switch.
  let resume = false;
  const storageKey = 'tgcv.pt43';
  document.querySelectorAll('header a[hreflang]').forEach((link) =>
    link.addEventListener('click', () => {
      if (revision === 1 && !resume && !app.querySelector('details[open]')) return;
      try {
        sessionStorage.setItem(
          storageKey,
          JSON.stringify([
            m,
            i,
            +on,
            s,
            k,
            bar,
            +compare,
            contrast,
            Number(!!app.querySelector('details[open]')),
          ]),
        );
      } catch {
        return;
      }
    }),
  );
  let expanded = false;
  try {
    const values = JSON.parse(sessionStorage.getItem(storageKey) ?? 'null');
    sessionStorage.removeItem(storageKey);
    if (
      Array.isArray(values) &&
      values.length === 9 &&
      values.every((x, j) => Number.isInteger(x) && x >= 0 && x < [3, 9, 2, 6, 3, 6, 2, 6, 2][j])
    ) {
      resume = true;
      m = values[0];
      i = values[1];
      on = m !== 2 && !!values[2];
      s = values[3];
      k = values[4];
      bar = values[5];
      compare = on && !!values[6];
      contrast = values[7];
      expanded = !!values[8];
    }
  } catch {
    /* Storage is optional. */
  }
  render();
  if (resume) app.querySelector<HTMLElement>('#pg-m' + m)?.focus();
  if (expanded) app.querySelector('details')?.setAttribute('open', '');
}
