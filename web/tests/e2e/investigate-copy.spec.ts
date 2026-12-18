import { createHash } from 'node:crypto';
import { expect, test } from '@playwright/test';
import { investigateRoutes, learnRoutes, experimentRoutes, connectRoutes } from '../../src/lib/site-navigation';

// SHA-256 of visible units joined with LF, no trailing LF. Source:
// d122286f / 06_WEB / TGCV_WEB_INVESTIGATE_COPY_v1.0.md.
// Read sections 01–07 in order, then graphics separately in display order.
// Expand the A / B shorthand into each configuration and its accessible set.
const approvedBody = {
  es: [
    'Comprender cómo evolucionan las posibilidades de transformación',
    'Investigamos cómo se configuran y evolucionan las posibilidades de transformación de los sistemas, cómo podemos anticipar sus cambios y en qué condiciones pueden contribuir a la construcción de valor.',
    'Conoce la investigación →',
    'Las posibilidades de transformación también cambian',
    'Cuando un sistema se transforma, no solo puede cambiar su estado. También pueden cambiar las transformaciones que están a su alcance.',
    'La evolución de sus capacidades, relaciones, dependencias y condiciones puede abrir nuevas posibilidades, cerrar otras o reconfigurar las existentes.',
    'TGCV sitúa esta dinámica en el centro de su investigación: comprender cómo evolucionan los espacios de transformaciones accesibles de los sistemas.',
    'Comprender los mecanismos que hacen posible el cambio',
    'Comprender esta dinámica requiere investigar cómo se originan las posibilidades de transformación, qué condiciones determinan su accesibilidad y cómo su evolución puede influir en las trayectorias de los sistemas.',
    'Identificar las posibilidades',
    'Cómo representar y determinar las transformaciones accesibles de un sistema.',
    'Comprender su evolución',
    'Cómo los cambios en las condiciones y la estructura del sistema modifican sus posibilidades.',
    'Explorar las trayectorias',
    'Cómo las transformaciones realizadas pueden abrir o cerrar caminos futuros.',
    'Reconocer patrones comunes',
    'Qué mecanismos pueden identificarse en sistemas de distinta naturaleza.',
    'Relacionar posibilidades y valor',
    'En qué condiciones las nuevas posibilidades pueden contribuir a la construcción de valor.',
    'De las preguntas a los modelos y los experimentos',
    'TGCV desarrolla una arquitectura conceptual y metodológica que permite representar las posibilidades de transformación, formular hipótesis sobre su evolución y someterlas a contraste.',
    'Los modelos y experimentos permiten examinar los mecanismos propuestos, identificar sus límites y revisar los fundamentos a partir de los resultados obtenidos.',
    'Profundizar en la arquitectura científica →',
    'El conocimiento se construye a partir de la evidencia',
    'El desarrollo científico de TGCV combina investigación conceptual, formalización, experimentación y evaluación crítica de los resultados.',
    'Cada resultado contribuye a delimitar qué podemos sostener, bajo qué condiciones y qué cuestiones requieren nuevas investigaciones.',
    'Fundamentos conceptuales',
    'Definiciones, relaciones y propuestas teóricas.',
    'Investigación experimental',
    'Modelos, protocolos y experimentos controlados.',
    'Resultados y evidencias',
    'Hallazgos, condiciones y alcance de los contrastes realizados.',
    'Límites y cuestiones abiertas',
    'Aspectos pendientes de contraste, revisión y validación.',
    'Consultar la investigación y sus evidencias →',
    'Una investigación que sigue abriendo posibilidades',
    'TGCV es un programa de investigación aplicada e innovación en evolución, abierto a explorar nuevos sistemas, mecanismos y contextos.',
    'La investigación sobre las dinámicas de transformación, el desarrollo de la inteligencia transformacional y el estudio de su relación con la construcción de valor configuran un horizonte de trabajo interdisciplinar.',
    'Dinámicas de transformación',
    'Comprender cómo evolucionan las posibilidades de los sistemas.',
    'Inteligencia transformacional',
    'Investigar cómo representar, evaluar y utilizar el conocimiento sobre esas posibilidades.',
    'Transformación y valor',
    'Explorar las condiciones bajo las cuales las transformaciones pueden contribuir a construir valor.',
    'Continúa investigando',
    'Aprende',
    'Profundiza en los fundamentos y desarrolla nuevas capacidades.',
    'Accede al conocimiento →',
    'Experimenta',
    'Explora los modelos y las posibilidades mediante la experiencia.',
    'Prueba el demostrador →',
    'Conecta',
    'Comparte preguntas, perspectivas y oportunidades de investigación.',
    'Participa →',
  ],
  en: [
    'Understanding how possibilities for transformation evolve',
    'We study how possibilities for transformation in systems take shape and evolve, how we might anticipate changes and under what conditions they may contribute to value creation.',
    'Get to know the research →',
    'The possibilities for transformation change too',
    'When a system changes, its state may change. So may the transformations available to it.',
    'As capabilities, relationships, dependencies and conditions evolve, new possibilities may emerge, others may disappear and existing ones may be reconfigured.',
    'TGCV places this dynamic at the heart of its research: understanding how spaces of accessible transformations in systems evolve.',
    'Understanding the mechanisms that make change possible',
    'Understanding this dynamic requires investigating how possibilities for transformation arise, what conditions determine their accessibility and how their evolution may shape the trajectories of systems.',
    'Identifying possibilities',
    'How to represent and determine the transformations accessible to a system.',
    'Understanding how they evolve',
    'How changes in a system’s conditions and structure affect its possibilities.',
    'Exploring trajectories',
    'How transformations that are carried out can open or close future paths.',
    'Recognising common patterns',
    'Which mechanisms can be identified in different kinds of systems.',
    'Connecting possibilities and value',
    'Under what conditions new possibilities may contribute to value creation.',
    'From questions to models and experiments',
    'TGCV develops a conceptual and methodological architecture to represent possibilities for transformation, formulate hypotheses about their evolution and test them.',
    'Models and experiments help examine proposed mechanisms, identify their limits and revisit the foundations in light of the results.',
    'Explore the scientific architecture →',
    'Building knowledge from evidence',
    'TGCV combines conceptual research, formalisation, experimentation and critical assessment of results.',
    'Each result helps clarify what we can claim, under which conditions and what still needs investigation.',
    'Conceptual foundations',
    'Definitions, relationships and theoretical proposals.',
    'Experimental research',
    'Models, protocols and controlled experiments.',
    'Findings and evidence',
    'Findings, conditions and scope of the tests conducted.',
    'Limits and open questions',
    'Aspects still requiring testing, review and validation.',
    'Explore the research and its evidence →',
    'Research that keeps opening up possibilities',
    'TGCV is an evolving programme of applied research and innovation, open to exploring new systems, mechanisms and contexts.',
    'Research into transformation dynamics, the development of transformational intelligence and the study of its relationship with value creation shape an interdisciplinary research agenda.',
    'Transformation dynamics',
    'Understanding how the possibilities available to systems evolve.',
    'Transformational intelligence',
    'Investigating how to represent, assess and use knowledge of those possibilities.',
    'Transformation and value',
    'Exploring the conditions under which transformations may contribute to value creation.',
    'Continue investigating',
    'Learn',
    'Explore the foundations and develop new capabilities.',
    'Access knowledge →',
    'Experiment',
    'Explore models and possibilities through experience.',
    'Try the demonstrator →',
    'Connect',
    'Share questions, perspectives and research opportunities.',
    'Take part →',
  ],
};
const approved = {
  es: [
    'f37a7cd0c6126ff43a0186cb89739d71f4f183af6e467f0efcbd7d856757ba11',
    '56c0d565e2c1488d054b2d2e8334b65f95227f3426575de3bf76dd373d75db2e',
  ],
  en: [
    'aaaacb6ce1b4c015620c84b3f04b4a16750d731c0e4e10fb2f4b38e039c29ed0',
    '42c18a8f5116fd9a38a3ffa3d7a1198386064fc8d63fc934f8d4dfd5fca1cae5',
  ],
};
for (const lang of ['es', 'en'] as const) {
  test('Copy v1.0 + AJ-06 ' + lang, async ({ page }) => {
    await page.goto(investigateRoutes[lang]);
    const main = page.getByRole('main');
    const body = await main.locator('h1,h2,h3,p,a:not(p a)').allInnerTexts();
    const labels = await main
      .locator('.hero strong,figure strong,figure span,figure figcaption,figure li')
      .allInnerTexts();
    expect(body.map((t) => t.trim())).toEqual(approvedBody[lang]);
    expect(labels).toHaveLength(11);
    expect(
      [labels].map((units) =>
        createHash('sha256')
          .update(units.map((t) => t.trim()).join('\n'))
          .digest('hex'),
      ),
    ).toEqual([approved[lang][1]]);
    await expect(main.getByRole('link')).toHaveCount(6);
    const link = main.locator('a[href="' + learnRoutes[lang] + '"]');
    await expect(link).toHaveCount(1);
    await expect(link).toHaveAccessibleName(lang === 'es' ? 'Accede al conocimiento →' : 'Access knowledge →');
    await expect(link).toHaveAttribute('href', learnRoutes[lang]);
    await expect(main.locator('article :is(a,button,[tabindex],[role=link])')).toHaveCount(3);
    await page.evaluate(() => document.fonts.ready);
    const closingCards = await page.locator('.end article').evaluateAll((cards) =>
      cards.map((card) => ({
        row: card.getBoundingClientRect().top,
        cta: card.querySelector('p:last-of-type')!.getBoundingClientRect().toJSON(),
      })),
    );
    expect(closingCards).toHaveLength(3);
    for (const card of closingCards) {
      for (const peer of closingCards.filter((other) => Math.abs(other.row - card.row) < 1)) {
        expect(Math.abs(card.cta.bottom - peer.cta.bottom)).toBeLessThan(1);
        if (Math.abs(card.cta.height - peer.cta.height) < 1) {
          expect(Math.abs(card.cta.top - peer.cta.top)).toBeLessThan(1);
        }
      }
    }
    const experimentLink = main.getByRole('link', { name: lang === 'es' ? 'Prueba el demostrador →' : 'Try the demonstrator →', exact: true });
    await expect(experimentLink).toHaveAttribute('href', experimentRoutes[lang]);
    await experimentLink.press('Enter');
    await expect(page).toHaveURL(experimentRoutes[lang]);
    await page.goto(investigateRoutes[lang]);
    await link.press('Enter');
    await expect(page).toHaveURL(learnRoutes[lang]);
    await page.goto(investigateRoutes[lang]);
    const connect = page.getByRole('main').getByRole('link', { name: lang === 'es' ? 'Participa →' : 'Take part →', exact: true });
    await expect(connect).toHaveAttribute('href', connectRoutes[lang]);
    await connect.press('Enter');
    await expect(page).toHaveURL(connectRoutes[lang]);
  });
}
