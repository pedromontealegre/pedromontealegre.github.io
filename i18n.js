'use strict';

(() => {
  const translations = {
    'Skip to content': 'Ir al contenido',
    'Research': 'Investigación', 'Publications': 'Publicaciones', 'Projects': 'Proyectos',
    'Students': 'Estudiantes', 'Teaching': 'Docencia', 'Service': 'Servicio', 'Academic service': 'Servicio académico',
    'Contact': 'Contacto', 'Associate Professor': 'Profesor asociado',
    'Director of the': 'Director de la carrera de', 'Computer Science': 'Ingeniería en Computer Science',
    'program': '', 'Faculty of Engineering and Sciences': 'Facultad de Ingeniería y Ciencias',
    'Download CV (PDF)': 'Descargar CV (PDF)', 'Research areas': 'Áreas de investigación',
    'Distributed computing': 'Computación distribuida', 'Graph algorithms': 'Algoritmos de grafos',
    'Automata networks': 'Redes de autómatas', 'Academic background': 'Formación académica',
    'PhD in Computer Science, Université d’Orléans, France.': 'Doctorado en Informática, Université d’Orléans, Francia.',
    'Engineering degree in Mathematics, Universidad de Chile.': 'Ingeniería Civil Matemática, Universidad de Chile.',
    'Postdoctoral researcher, Universidad Adolfo Ibáñez.': 'Investigador postdoctoral, Universidad Adolfo Ibáñez.',
    'Manuscripts without a journal or conference acceptance or publication.': 'Manuscritos aún no aceptados ni publicados en revistas o congresos.',
    'Selected publications': 'Publicaciones seleccionadas', 'All publications': 'Todas las publicaciones',
    'Search publications': 'Buscar publicaciones', 'Publication type': 'Tipo de publicación',
    'Year': 'Año', 'Years': 'Años', 'All years': 'Todos los años', 'All types': 'Todos los tipos',
    'Journal': 'Revista', 'Conference': 'Congreso', 'Journal · Conference': 'Revista · Congreso',
    'No publications match your search.': 'No hay publicaciones que coincidan con la búsqueda.',
    'Show more': 'Mostrar más', 'Show all': 'Mostrar todas', 'Show fewer': 'Mostrar menos',
    'Research projects': 'Proyectos de investigación', 'Current projects': 'Proyectos vigentes',
    'Completed projects and grants': 'Proyectos y fondos anteriores',
    'Millennium Nucleus for Social Data Science · SODAS': 'Núcleo Milenio en Ciencias de Datos Sociales · SODAS',
    'PAI–CONICYT · Academic incorporation grant': 'PAI–CONICYT · Subvención a la incorporación académica',
    'Supervised students': 'Estudiantes supervisados', 'Current students': 'Estudiantes actuales',
    'Former students': 'Estudiantes anteriores',
    'PhD program in Complex System Engineering, Universidad Adolfo Ibáñez': 'Doctorado en Ingeniería de Sistemas Complejos, Universidad Adolfo Ibáñez',
    'PhD program in Data Science, Universidad Adolfo Ibáñez': 'Doctorado en Ciencia de Datos, Universidad Adolfo Ibáñez',
    'PhD program in Applied Mathematics, Universidad de Chile': 'Doctorado en Matemáticas Aplicadas, Universidad de Chile',
    'Master program in Applied Mathematics, Universidad de Chile': 'Magíster en Matemáticas Aplicadas, Universidad de Chile',
    'Postdoctoral supervision': 'Supervisión de postdoctorados',
    '(cotutelle with Université de Paris)': '(cotutela con Université de Paris)',
    '(cotutelle with Université Aix-Marseille)': '(cotutela con Université Aix-Marseille)',
    'Course': 'Curso', 'Algorithms': 'Algoritmos', 'Algebra': 'Álgebra',
    'Linear Algebra': 'Álgebra Lineal', 'Discrete Mathematics': 'Matemáticas Discretas',
    'Introduction to Programming': 'Introducción a la Programación',
    'Introduction to Scientific Research': 'Introducción a la Investigación Científica',
    'Workshop on Data Management and Analysis': 'Taller de Manejo y Análisis de Datos',
    'Data Structures and Algorithms': 'Estructuras de Datos y Algoritmos',
    'Editorial boards': 'Comités editoriales', 'Program committees': 'Comités de programa',
    'Research evaluation': 'Evaluación de proyectos', 'Event organization': 'Organización de eventos',
    '2025 and earlier': '2025 y anteriores',
    'FONDECYT (Chile) — Mathematics Evaluation Group for Postdoctoral, Iniciación and Regular projects': 'FONDECYT (Chile) — Grupo de Evaluación de Matemáticas para proyectos de Postdoctorado, Iniciación y Regular',
    'FONDECYT (Chile) — Inter/Trans-disciplinary Evaluation Group for Exploración projects': 'FONDECYT (Chile) — Grupo de Evaluación Inter/Transdisciplinario para proyectos de Exploración',
    'Back to top': 'Volver arriba', 'Built with OpenAI Codex (GPT‑6).': 'Sitio creado con OpenAI Codex (GPT‑6).',
    'Diagonal Las Torres 2640 · Office 324-E': 'Diagonal Las Torres 2640 · Oficina 324-E',
    'Journal version': 'Versión de revista', 'Proceedings version': 'Versión en actas',
    'Thesis chapter (PDF)': 'Capítulo de tesis (PDF)',
    'PDF (published version)': 'PDF (versión publicada)', 'PDF (author version)': 'PDF (versión del autor)',
    'PDF (preprint)': 'PDF (preprint)',
    'Menu': 'Menú', 'Main navigation': 'Navegación principal', 'Publication view': 'Vista de publicaciones',
    'Publications list controls': 'Controles de la lista de publicaciones',
    'Title, author, venue…': 'Título, autor, revista o congreso…',
    'Language': 'Idioma'
  };
  const pageRoot = document.body;
  const originals = new WeakMap();
  const attributes = new WeakMap();
  let language = 'en';

  function translate(text) {
    if (language === 'en') return text;
    const trimmed = text.trim();
    let result = translations[trimmed];
    if (result === undefined) {
      const prefix = Object.keys(translations).find(key => key.length > 20 && trimmed.startsWith(key + ' ('));
      if (prefix) result = translations[prefix] + trimmed.slice(prefix.length);
    }
    if (result === undefined) {
      result = trimmed
        .replace(/\(from (\d{4})\)/g, '(desde $1)')
        .replace(/–present/g, '–actualidad')
        .replace(/^Principal investigator\b/, 'Investigador responsable')
        .replace(/^Co-researcher\b/, 'Coinvestigador')
        .replace(/^International coordinator\b/, 'Coordinador internacional')
        .replace(/^Journal article \(/, 'Artículo de revista (')
        .replace(/^Conference paper \(/, 'Artículo de congreso (')
        .replace(/^Individual manuscript \(/, 'Manuscrito individual (')
        .replace(/^Brief announcement \(/, 'Comunicación breve (')
        .replace(/^Accepted at /, 'Aceptado en ')
        .replace(/^Updated (\d+) December (\d+) ·$/, 'Actualizado el $1 de diciembre de $2 ·')
        .replace(/Summer School on Discrete Mathematics/g, 'Escuela de Verano en Matemática Discreta')
        .replace(/\(chair\)/g, '(presidente)')
        .replace(/— web chair/g, '— responsable del sitio web')
        .replace(/— discrete mathematics session/g, '— sesión de matemática discreta');
    }
    return text.slice(0, text.indexOf(trimmed)) + result + text.slice(text.indexOf(trimmed) + trimmed.length);
  }

  function applyLanguage(next, persist = false) {
    language = next === 'es' ? 'es' : 'en';
    document.documentElement.lang = language === 'es' ? 'es-CL' : 'en';
    const walker = document.createTreeWalker(pageRoot, NodeFilter.SHOW_TEXT);
    let node;
    while ((node = walker.nextNode())) {
      const parent = node.parentElement;
      if (!parent || parent.closest('script, style, [data-language]')) continue;
      // Titles, authors, journal/conference references and proper names stay original.
      if (parent.closest('.paper h3, .paper .venue, .paper .version-title, .paper .version-authors') ||
          (parent.closest('.paper') && parent.tagName === 'P' && !parent.className)) continue;
      if (!originals.has(node)) originals.set(node, node.nodeValue);
      node.nodeValue = translate(originals.get(node));
    }
    for (const element of pageRoot.querySelectorAll('[aria-label], [placeholder]')) {
      if (element.hasAttribute('data-language')) continue;
      if (!attributes.has(element)) attributes.set(element, {});
      const saved = attributes.get(element);
      for (const key of ['aria-label', 'placeholder']) {
        if (!element.hasAttribute(key)) continue;
        if (!(key in saved)) saved[key] = element.getAttribute(key);
        element.setAttribute(key, translate(saved[key]));
      }
    }
    for (const button of pageRoot.querySelectorAll('[data-language]')) {
      button.setAttribute('aria-pressed', String(button.dataset.language === language));
    }
    document.dispatchEvent(new CustomEvent('pedro-language-change', { detail: { language } }));
    if (persist) {
      try { localStorage.setItem('pedro-website-language', language); } catch {}
      try { const url = new URL(location.href); url.searchParams.set('lang', language); history.replaceState(null, '', url); } catch {}
    }
  }

  window.SiteI18n = {
    get language() { return language; }, translate, setLanguage: applyLanguage,
    resultCount(shown, total, selected, filtered) {
      if (language === 'es') return `Mostrando ${shown} de ${total} publicaciones${selected ? ' seleccionadas' : ''}${filtered ? ' que coinciden con la búsqueda' : ''}`;
      return `Showing ${shown} of ${total}${filtered ? ' matching' : ''} ${selected ? 'selected publications' : 'publications'}`;
    },
    showMore(n) { return language === 'es' ? `Mostrar ${n} más` : `Show ${n} more`; },
    showAll(n) { return language === 'es' ? `Mostrar las ${n}` : `Show all ${n}`; }
  };
  for (const button of pageRoot.querySelectorAll('[data-language]')) {
    button.addEventListener('click', () => applyLanguage(button.dataset.language, true));
  }
  let initial = 'en';
  try { initial = localStorage.getItem('pedro-website-language') || 'en'; } catch {}
  try { initial = new URL(location.href).searchParams.get('lang') || initial; } catch {}
  applyLanguage(initial);
})();
