import copy from './copy.json';
import catalog from './catalog.json';
import { comparison, structure, verify, resolve, direction, type Assessment } from './model';
export async function mount(
  root: HTMLElement,
  calculate = structure,
  source = catalog,
  assessment: Assessment = { alternative: false, d2: false, interference: false, s3: true },
) {
  const en = root.lang === 'en';
  const c = en ? copy.en : copy.es;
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
  const noProfile = ids.length;
  const noPermission = 3;
  let m = 0,
    i = noProfile,
    k = noPermission,
    bar = 0,
    compare = false,
    contrast = 0;
  function table(keys: string[], labels: string[]) {
    return (
      '<table><caption>' +
      t('Unidades de efecto', 'Effect units') +
      '</caption><tbody>' +
      keys
        .map(
          (key, index) =>
            '<tr><th scope="row">' +
            labels[index] +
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
    n = (x: number, precision = 6) =>
      (x > 0 ? '+' : '') +
      x
        .toFixed(precision)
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
      (v === a.length
        ? '<option selected disabled value="">' +
          (id === 'k' ? c.permission : c.profile) +
          '</option>'
        : '') +
      '</select></label>'
    );
  }
  function plot(key: string, r = 0.25, compact = false) {
    const row = resolve(key, m === 2, revision, revision, assessment);
    if (typeof row === 'string') throw Error(row);
    const { estimate: x, lower: l, upper: u } = row,
      pos = (a: number) => 50 + (a * 50) / r;
    return (
      '<b>' +
      n(x, compact ? 3 : 6) +
      '</b> · ' +
      (compact
        ? t('unidades de efecto', 'effect units')
        : l > 0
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
      n(l, compact ? 3 : 6) +
      ' … ' +
      n(u, compact ? 3 : 6) +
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
    const on = !free && i !== noProfile;
    const pending = free ? k === noPermission : !on;
    const check = comparison(free && !pending ? k : +on, source, calculate);
    const fallback = check?.precomputed && !free;
    const structuralError = (invalid && focus === 'k') || !check || (free && check.precomputed);
    const a = structuralError ? 2 : (check?.state ?? 2);
    const selected = !free && on && a === 1;
    const row = resolve(ids[i] ?? '', free, revision, revision, assessment, source);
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
    const status = pending
      ? c.pending
      : a === 2
        ? t('Sin verificar', 'Unverified')
        : a
          ? t('1 accesible', '1 accessible')
          : t('0 accesibles', '0 accessible');
    const sign = ready
      ? direction(data[ids[i]][1], data[ids[i]][2]) === 1
        ? t('Favorable', 'Favourable')
        : data[ids[i]][2] < 0
          ? t('Adverso', 'Adverse')
          : t('Indeterminado', 'Uncertain')
      : '';
    const access = [c.absent, c.valid, c.unknown, c.prompt][k];
    const obstacle = [c.none, c.reach, c.selection, c.execution, c.deployment, c.error][bar];
    const none =
      issue && issue !== 'coverage'
        ? message(issue)
        : free
          ? [access, obstacle, c.limit, message('coverage')].join(' ')
          : c.choose;
    const unavailable = t(
      'No se pudo verificar la comparación estructural.',
      'The structural comparison could not be verified.',
    );
    const contrasts = pairs.map(([x, y]) => names[x] + ' − ' + names[y]);
    function step(j: number) {
      if (structuralError) return c.unconfirmed;
      if (j === 0) return status;
      if (j === 5)
        return ready ? sign : issue && issue !== 'coverage' ? message(issue) : c.unconfirmed;
      if (free && issue === 'coverage' && bar && j === Math.min(bar, 4))
        return c.barrier + ' · ' + obstacle;
      if (!ready || j !== stage) return c.unconfirmed;
      return i === 3 ? c.late : i === 1 ? c.attempt : c.condition + ' · ' + names[i];
    }
    const detailsOpen = app.querySelector('[data-pg-method][open]');
    const processOpen = app.querySelector('[data-pg-process][open]');

    app.innerHTML = `
${fallback ? t('Fichas precalculadas', 'Precomputed cards') : ''}
<h3>${c.explore}</h3><p>${c.exploreHint}</p>
<div class="pg-toolbar"><fieldset><legend>${t('Explorar', 'Explore')}</legend><div class="modes">${t(
      ['Guía', '9 casos', 'Exploración libre'],
      ['Guide', '9 cases', 'Explore freely'],
    )
      .map((v, j) => btn('m' + j, v, m === j))
      .join('')}</div></fieldset>
<button id="pg-reset"><svg aria-hidden="true" focusable="false" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 4v6h6M3.3 10a9 9 0 1 1 2.2 8"/></svg>${t('Reiniciar', 'Reset')}</button></div>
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
        : m === 1
          ? sel('profile', t('Perfil documentado', 'Documented profile'), names, i)
          : names
              .slice(0, 3)
              .map((v, j) => btn('p' + j, v, on && i === j))
              .join('')
    }</div>
${m === 1 && on ? '<p class="pg-selected">' + names[i] + '</p>' : ''}
${free ? (structuralError ? '' : '<p>' + t('Seis requisitos fijos satisfechos. Solo el permiso cambia la accesibilidad. La barrera explica una dificultad posterior.', 'Six fixed requirements are met. Only permission changes accessibility. The barrier illustrates a later obstacle.') + '</p>') + btn('restore', i === noProfile ? c.back : t('Restaurar perfil documentado', 'Restore documented profile') + ' · ' + names[i]) : ''}</section>
<div class="grid"><article><h4>${t('Transformación disponible', 'Available transformation')}</h4>
${
  structuralError
    ? '<p role="alert">' + unavailable + '</p>'
    : `<div class="pair"><div>${t('Antes', 'Before')}${diagram(0)}<b>${t('0 accesibles', '0 accessible')}</b></div><div>${t('Después', 'After')}${diagram(pending ? 2 : a)}<b>${status}</b></div></div>
<p><b>${pending ? '' : a === 2 ? t('Cambio desconocido', 'Unknown change') : a ? t('+1 opción abierta · 0 cerradas', '+1 option opened · 0 closed') : t('Sin cambio · 0 abiertas', 'No change · 0 opened')}</b></p>
<div class="note">${t('Servicio (+) y solicitud (documento). La flecha indica una posibilidad. No registra una ejecución ni predice un resultado real.', 'Service (+) and request (document). The arrow shows a possibility. It records no execution and predicts no real outcome.')}</div>`
}</article>
<article class="pg-consequences"><h3>${c.observe}</h3>
${ready ? '<h4>' + c.continuity + '</h4>' : ''}
<div class="cv result">${ready ? sign : none}</div>
${issue && (issue !== 'coverage' || structuralError) ? btn('retry', t('Volver a comprobar', 'Check again')) : ''}
${ready ? '<div class="pg-consequence-plot">' + plot(ids[i], 0.25, true) + '</div><div class="pg-interpretation"><p>' + reasons[i] + '</p>' + (sign === t('Indeterminado', 'Uncertain') ? '<p class="note">' + t('El intervalo incluye cero; no prueba ausencia de efecto.', 'The interval includes zero; it does not prove there is no effect.') + '</p>' : '') + '<p class="note">' + t('Efecto sobre la continuidad, no sobre el valor global.', 'Effect on continuity, not on overall value.') + '</p></div>' : ''}
</article></div>
<details data-pg-process ${processOpen ? 'open' : ''}><summary>${c.understand}</summary><p>${c.understandHint}</p>
<ol class="process">${stages.map((v, j) => '<li><strong>' + v + '</strong><span>' + step(j) + '</span>' + description[j] + '</li>').join('')}</ol></details>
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
            .map((x, j) => '<div class="mini">' + names[j] + ' · ' + plot(x) + '</div>')
            .join('') +
          '</section>'
        : '')
    : ''
}
<details data-pg-method ${detailsOpen ? 'open' : ''}><summary>${t('Método, fuentes y límites', 'Method, sources and limits')}</summary>
${structuralError ? '' : `<p>${c.method} ${tip}</p>`}
${ready ? `<p>${c.effect}${t(', en unidades de efecto. Intervalos simultáneos del 95 % condicionados a 20 mundos por caso, 10 asignaciones por mundo. La incertidumbre de asignación no cubre otros sistemas ni el valor general.', ', in effect units. Simultaneous 95% intervals conditional on 20 worlds per case, 10 assignments per world. Assignment uncertainty does not cover other systems or general value.')}</p><p>${t('La diferencia compara el permiso habilitado con su ausencia. No hay dos niveles individuales de valor.', 'The estimate compares enabled permission against its absence. Individual before and after value levels are unavailable.')}</p><p class="note">${t('Gráfico principal: tres decimales; tabla: seis decimales.', 'Main chart: three decimal places; table: six decimal places.')}</p>` : ''}
${
  ready
    ? '<p>' +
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
        contrasts,
        contrast,
      ) +
      '<p>' +
      plot(Object.keys(data)[9 + contrast], 0.5) +
      '</p>' +
      '<h4>' + t('Nueve escenarios documentados y contraste seleccionado', 'Nine documented scenarios and selected contrast') + '</h4>' +
      table([...ids, Object.keys(data)[9 + contrast]], [...names, t('Contraste: ', 'Contrast: ') + contrasts[contrast]]) +
      t(
        'Límites conservadores. Las diferencias entre perfiles no aíslan mecanismos por sí solas.',
        'Conservative bounds. Differences between profiles alone do not isolate mechanisms.',
      )
    : ''
}
<p class="note">${c.source} · ${t('Sin predicción material', 'No real-world prediction')}</p></details>`;
    if (focus)
      (
        app.querySelector<HTMLElement>('#pg-' + focus) ??
        app.querySelector<HTMLElement>('#pg-retry') ??
        app.querySelector<HTMLElement>('#pg-p0') ??
        app.querySelector<HTMLElement>('#pg-m2')
      )?.focus();
    live.textContent =
      (structuralError ? unavailable : status) +
      ' · ' +
      (ready ? names[i] + ' · ' + sign + ' ' + n(data[ids[i]][0]) : none);
  }
  function choose(j: number) {
    i = j;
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
      m = bar = contrast = 0;
      i = noProfile;
      k = noPermission;
      compare = false;
      app.querySelectorAll('details').forEach(d=>d.removeAttribute('open'));
      return render('p0');
    }
    if (id === 'restore') {
      m = 1;
      if (i !== noProfile) choose(i);
      id = 'profile';
    }
    if (id === 'compare') compare = !compare;
    if (/^m\d/.test(id)) {
      if (m === +id[1]) return render(id);
      m = +id[1];
      compare = false;
      if (m === 2) {
        k = noPermission;
        bar = 0;
      } else if (i === noProfile || (m === 0 && i > 2)) {
        i = noProfile;
      } else choose(i);
    }
    if (/^p\d/.test(id)) {
      if (i === +id[1]) {
        i = noProfile;
        compare = false;
      } else choose(+id[1]);
    }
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
    }
    if (id === 'bar') {
      bar = j;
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
  const storageKey = 'tgcv.pt43.ref1';
  document.querySelectorAll('header a[hreflang]').forEach((link) =>
    link.addEventListener('click', () => {
      if (revision === 1 && !resume && !app.querySelector('details[open]')) return;
      try {
        sessionStorage.setItem(
          storageKey,
          JSON.stringify([
            m,
            i,
            k,
            bar,
            +compare,
            contrast,
            Number(!!app.querySelector('[data-pg-method][open]')),
            Number(!!app.querySelector('[data-pg-process][open]')),
          ]),
        );
      } catch {
        return;
      }
    }),
  );
  let expanded = false;
  let processExpanded = false;
  try {
    const values = JSON.parse(sessionStorage.getItem(storageKey) ?? 'null');
    sessionStorage.removeItem(storageKey);
    if (
      Array.isArray(values) &&
      (values.length === 7 || values.length === 8) &&
      values.every(
        (x, j) => Number.isInteger(x) && x >= 0 && x < [3, noProfile + 1, 4, 6, 2, 6, 2, 2][j],
      )
    ) {
      resume = true;
      m = values[0];
      i = values[1];
      if (m === 0 && i > 2) i = noProfile;
      k = values[2];
      bar = values[3];
      compare = i !== noProfile && m !== 2 && !!values[4];
      contrast = values[5];
      expanded = !!values[6];
      processExpanded = !!values[7];
    }
  } catch {
    /* Storage is optional. */
  }
  render();
  if (resume) app.querySelector<HTMLElement>('#pg-m' + m)?.focus();
  if (expanded) app.querySelector('[data-pg-method]')?.setAttribute('open', '');
  if (processExpanded) app.querySelector('[data-pg-process]')?.setAttribute('open', '');
}
