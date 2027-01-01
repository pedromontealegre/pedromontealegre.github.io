'use strict';

const siteMenu = document.querySelector('.site-menu');
siteMenu.addEventListener('click', event => {
  if (event.target.closest('a')) siteMenu.open = false;
});
document.addEventListener('click', event => {
  if (!siteMenu.contains(event.target)) siteMenu.open = false;
});
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && siteMenu.open) {
    siteMenu.open = false;
    siteMenu.querySelector('summary').focus();
  }
});

const PAGE_SIZE = 6;
const normalize = value => value.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();

function initializeList(sectionId, prefix, noun) {
  const section = document.querySelector(`#${sectionId}`);
  const papers = [...section.querySelectorAll('.paper')];
  const search = section.querySelector(`#${prefix}search`);
  const kind = section.querySelector('#kind');
  const year = section.querySelector(`#${prefix}year`);
  const controls = section.querySelector(`#${prefix}publication-controls`);
  const showMore = section.querySelector(`#${prefix}show-more`);
  const showAll = section.querySelector(`#${prefix}show-all`);
  const showFewer = section.querySelector(`#${prefix}show-fewer`);
  const selectedView = section.querySelector('#view-selected');
  const allView = section.querySelector('#view-all');
  const filters = section.querySelector('.filters');
  let selectedOnly = Boolean(selectedView);
  let visibleLimit = PAGE_SIZE;
  let matchingPapers = [];

  function renderPapers() {
    const query = normalize(search.value.trim());
    matchingPapers = papers.filter(paper => {
      const matchingVersion = paper.dataset.versions.split(' ').some(version => {
        const [versionKind, versionYear] = version.split(':');
        return (!kind?.value || versionKind === kind.value) && (!year.value || versionYear === year.value);
      });
      return (!selectedOnly || paper.dataset.selected === 'true') &&
        matchingVersion && normalize(paper.textContent).includes(query);
    });
    const shown = selectedOnly ? matchingPapers : matchingPapers.slice(0, visibleLimit);
    const visible = new Set(shown);
    for (const paper of papers) paper.hidden = !visible.has(paper);
    const filtered = search.value.trim() || kind?.value || year.value;
    const visibleNoun = selectedOnly ? 'selected publications' : noun;
    section.querySelector(`#${prefix}result-count`).textContent =
      window.SiteI18n.resultCount(shown.length, matchingPapers.length, selectedOnly, filtered);
    if (selectedView) {
      selectedView.setAttribute('aria-pressed', String(selectedOnly));
      allView.setAttribute('aria-pressed', String(!selectedOnly));
    }
    filters.hidden = selectedOnly;
    section.querySelector(`#${prefix}empty`).hidden = matchingPapers.length > 0;
    controls.hidden = selectedOnly || matchingPapers.length <= PAGE_SIZE;
    const remaining = matchingPapers.length - shown.length;
    showMore.hidden = remaining <= 0;
    showAll.hidden = remaining <= 0;
    showFewer.hidden = selectedOnly || shown.length <= PAGE_SIZE;
    showMore.textContent = window.SiteI18n.showMore(Math.min(PAGE_SIZE, remaining));
    showAll.textContent = window.SiteI18n.showAll(matchingPapers.length);
  }

  function revealPapers(limit) {
    const firstNew = matchingPapers[visibleLimit];
    const shrinking = limit < visibleLimit;
    visibleLimit = limit;
    renderPapers();
    const target = shrinking ? matchingPapers[0] : firstNew;
    target?.querySelector('h3 a')?.focus({ preventScroll: !shrinking });
  }

  for (const control of [search, kind, year].filter(Boolean)) {
    control.addEventListener('input', () => {
      // A search or year/type filter always queries the complete bibliography.
      selectedOnly = false;
      visibleLimit = PAGE_SIZE;
      renderPapers();
    });
  }
  showMore.addEventListener('click', () => revealPapers(visibleLimit + PAGE_SIZE));
  showAll.addEventListener('click', () => revealPapers(matchingPapers.length));
  showFewer.addEventListener('click', () => revealPapers(PAGE_SIZE));
  if (selectedView) {
    selectedView.addEventListener('click', () => {
      selectedOnly = true;
      for (const control of [search, kind, year]) control.value = '';
      visibleLimit = PAGE_SIZE;
      renderPapers();
    });
    allView.addEventListener('click', () => {
      selectedOnly = false;
      visibleLimit = PAGE_SIZE;
      renderPapers();
    });
    section.querySelector('.publication-view').hidden = false;
  }
  document.addEventListener('pedro-language-change', renderPapers);
  renderPapers();
}

initializeList('publications', '', 'publications');

// Include collapsed content in a printed CV, then restore each disclosure.
let disclosuresBeforePrint = null;
window.addEventListener('beforeprint', () => {
  if (disclosuresBeforePrint) return;
  disclosuresBeforePrint = [...document.querySelectorAll('.service-history, .preprint-details, .projects-history, .students-history')].map(details => [details, details.open]);
  for (const [details] of disclosuresBeforePrint) details.open = true;
});
window.addEventListener('afterprint', () => {
  if (!disclosuresBeforePrint) return;
  for (const [details, open] of disclosuresBeforePrint) details.open = open;
  disclosuresBeforePrint = null;
});
