#!/usr/bin/env python3
"""Render the bibliography and academic service into the portable static page."""

import hashlib
import json
import unicodedata
from html import escape
from pathlib import Path
from urllib.parse import urlsplit
from cv_builder import build_cv

ROOT = Path(__file__).resolve().parent


def read_data(name):
    return json.loads((ROOT / 'data' / name).read_text())


def validate_pdf_downloads(records):
    for record in records:
        validate_pdf_downloads(record.get('related_manuscripts', []))
        for item in record['links']:
            url = urlsplit(item['url'])
            host = url.hostname or ''
            assert not (host == 'dropbox.com' or host.endswith('.dropbox.com')), 'Use a local PDF instead of Dropbox'
            if 'PDF' not in item['label']:
                continue
            path = Path(url.path)
            assert not url.scheme and not url.netloc and not path.is_absolute(), f'PDF must use a relative path: {item["url"]}'
            assert path.parts and path.parts[0] == 'papers' and '..' not in path.parts and path.suffix == '.pdf', f'Invalid PDF path: {item["url"]}'
            with (ROOT / path).open('rb') as stream:
                assert stream.read(5) == b'%PDF-', f'Invalid PDF file: {path}'


def link(url, label):
    return f'<a href="{escape(url, quote=True)}">{escape(label)}</a>'


def displayed_links(links, preprint=False):
    has_arxiv = any(urlsplit(item['url']).hostname in ('arxiv.org', 'www.arxiv.org', 'export.arxiv.org') for item in links)
    if not has_arxiv:
        return links
    return [item for item in links if item['label'] != 'PDF (preprint)' and not (preprint and item['label'] == 'PDF')]


def title_key(title):
    return ''.join(c for c in unicodedata.normalize('NFKD', title).casefold() if c.isalnum())


def version_url(version):
    return version['links'][0]['url']


def bibliography_groups(records, definitions):
    by_url = {version_url(record): record for record in records}
    assert len(by_url) == len(records), 'Duplicate publication identifier'
    membership = {}
    for group in definitions:
        assert len(group['versions']) > 1
        for url in group['versions']:
            assert url in by_url, f'Unknown publication: {url}'
            assert url not in membership, f'Publication belongs to two groups: {url}'
            assert by_url[url]['kind'] != 'Preprint', 'Standalone preprint in published group'
            membership[url] = group
    result = []
    used = set()
    for record in records:
        url = version_url(record)
        definition = membership.get(url)
        group_id = definition['id'] if definition else hashlib.sha256(url.encode()).hexdigest()[:12]
        if group_id in used:
            continue
        used.add(group_id)
        versions = [by_url[u] for u in definition['versions']] if definition else [record]
        versions.sort(key=lambda v: (v['kind'] != 'Journal', -v['year'], v['title'].startswith('Brief Announcement:')))
        result.append((group_id, versions))
    return result


def paper(group_id, versions, selected=False):
    primary = versions[0]
    journal_pdf = primary['kind'] == 'Journal' and any(
        item['label'] == 'PDF (published version)' for item in primary['links'])
    kinds = list(dict.fromkeys(v['kind'] for v in versions))
    attributes = escape(' '.join(f"{v['kind']}:{v['year']}" for v in versions), quote=True)
    parts = [
        f'<article class="paper" id="paper-{group_id}" data-versions="{attributes}" data-selected="{str(selected).lower()}">',
        f'<div class="paper-year">{primary["year"]}<span>{escape(" · ".join(kinds))}</span></div>',
        f'<div><h3>{link(version_url(primary), primary["title"])}</h3>',
        f'<p>{escape(primary["authors"])}</p>',
    ]
    for version in versions:
        url = version_url(version)
        accepted = version.get('status') == 'Accepted'
        status_attribute = ' data-status="Accepted"' if accepted else ''
        parts.append(f'<div class="paper-version" data-version-url="{escape(url, quote=True)}"{status_attribute}>')
        if version['kind'] == 'Preprint':
            parts.append(f'<p class="venue">{escape(version["venue"])}</p>')
            links = version['links']
        else:
            label = 'Journal article' if version['kind'] == 'Journal' else 'Conference paper'
            if version['title'].startswith('Brief Announcement:'):
                label = 'Brief announcement'
            if accepted:
                parts.append(f'<p class="version-label">Accepted at {escape(version["accepted_at"])}</p>')
            else:
                parts.append(f'<p class="version-label">{label} ({version["year"]})</p>')
            if title_key(version['title']) != title_key(primary['title']):
                parts.append(f'<p class="version-title">{link(url, version["title"])}</p>')
            if version['authors'] != primary['authors']:
                parts.append(f'<p class="version-authors">{escape(version["authors"])}</p>')
            parts.append(f'<p class="venue">{link(version.get("venue_url", url), version["venue"])}</p>')
            links = version['links'] if accepted else version['links'][1:]
        if journal_pdf and version['kind'] == 'Conference':
            # The final journal PDF is above; avoid offering an older manuscript
            # again under its preliminary conference reference.
            links = [item for item in links if item['label'] not in ('PDF (preprint)', 'PDF (author version)')]
        links = displayed_links(links, preprint=version['kind'] == 'Preprint')
        if links:
            parts.append('<p class="paper-links">' + ' · '.join(link(x['url'], x['label']) for x in links) + '</p>')
        parts.append('</div>')
        for manuscript in version.get('related_manuscripts', []):
            arxiv = manuscript['links'][0]['url']
            parts.append(f'<div class="paper-version" data-related-manuscript="{escape(arxiv, quote=True)}">')
            parts.append(f'<p class="version-label">Individual manuscript ({manuscript["year"]})</p>')
            parts.append(f'<p class="version-title">{link(arxiv, manuscript["title"])}</p>')
            parts.append(f'<p class="version-authors">{escape(manuscript["authors"])}</p>')
            parts.append(f'<p class="venue">arXiv:{escape(manuscript["arxiv_id"])}</p>')
            parts.append('<p class="paper-links">' + ' · '.join(link(x['url'], x['label']) for x in displayed_links(manuscript['links'], preprint=True)) + '</p></div>')
    return '\n'.join([*parts, '</div></article>'])


def publication_section(section_id, title, groups, preprint=False, selected_urls=()):
    if preprint:
        return f'''<section id="preprints">
  <details class="preprint-details">
    <summary><h2>Preprints <span class="preprint-count">({len(groups)})</span></h2></summary>
    <div class="preprint-content">
      <p class="note">Manuscripts without a journal or conference acceptance or publication.</p>
      <div class="papers" id="preprint-list">
{chr(10).join(paper(group_id, versions) for group_id, versions in groups)}
      </div>
    </div>
  </details>
</section>'''
    prefix = 'preprint-' if preprint else ''
    years = sorted({v['year'] for _, versions in groups for v in versions}, reverse=True)
    kind_filter = '' if preprint else '<label>Publication type<select id="kind"><option value="">All types</option><option value="Journal">Journal</option><option value="Conference">Conference</option></select></label>'
    years_filter = f'<label>Year<select id="{prefix}year"><option value="">All years</option>' + ''.join(f'<option>{year}</option>' for year in years) + '</select></label>'
    list_id = 'preprint-list' if preprint else 'publication-list'
    noun = 'preprints' if preprint else 'publications'
    view_controls = '' if preprint else '''<div class="publication-view" role="group" aria-label="Publication view" hidden>
    <button type="button" id="view-selected" aria-pressed="true" aria-controls="publication-list">Selected publications</button>
    <button type="button" id="view-all" aria-pressed="false" aria-controls="publication-list">All publications</button>
  </div>'''
    return f'''<section id="{section_id}">
  <div class="section-title"><h2>{title}</h2></div>
  {view_controls}
  <div class="filters" hidden>
    <label>Search {noun}<input id="{prefix}search" type="search" placeholder="Title, author, venue…"></label>
    {kind_filter}{years_filter}
  </div>
  <div class="papers" id="{list_id}">
{chr(10).join(paper(group_id, versions, any(version_url(v) in selected_urls for v in versions)) for group_id, versions in groups)}
  </div>
  <p id="{prefix}empty" class="empty-results" hidden>No {noun} match your search.</p>
  <p id="{prefix}result-count" role="status" aria-live="polite"></p>
  <div id="{prefix}publication-controls" class="publication-controls" role="group" aria-label="{title} list controls" hidden>
    <button type="button" id="{prefix}show-more" aria-controls="{list_id}">Show more</button>
    <button type="button" id="{prefix}show-all" aria-controls="{list_id}">Show all</button>
    <button type="button" id="{prefix}show-fewer" aria-controls="{list_id}" hidden>Show fewer</button>
  </div>
</section>'''


def service_entry(item, year=None):
    url = item.get('urls', {}).get(str(year), item.get('url'))
    return link(url, item['title']) if url else escape(item['title'])


def service_section(service):
    parts = ['<section id="service">', '<h2>Academic service</h2>', '<div class="service-standing"><h3>Editorial boards</h3><ul class="academic-list">']
    for board in service['editorial_boards']:
        role = f' — {escape(board["role"])}' if board.get('role') else ''
        period = board.get('period_label', f'{board["since"]}–present')
        parts.append(f'<li>{service_entry(board)}{role} <span class="muted">({escape(period)})</span></li>')
    parts.append('</ul></div>')
    categories = [
        ('program_committees', 'Program committees'),
        ('research_evaluation', 'Research evaluation'),
        ('organization', 'Event organization'),
    ]
    years = {year for key, _ in categories for item in service[key] for year in item['years']}
    years.update(year for term in service['evaluation_terms'] for year in range(term['start'], term['end'] + 1))
    history_started = False
    for year in sorted(years, reverse=True):
        if year < 2026 and not history_started:
            parts.append('<details class="service-history"><summary>2025 and earlier</summary><div class="service-history-content">')
            history_started = True
        parts.append(f'<div class="service-year" data-year="{year}"><h3>{year}</h3><div class="service-year-content">')
        for key, label in categories:
            entries = [service_entry(item, year) for item in service[key] if year in item['years']]
            if key == 'research_evaluation':
                entries = [f'{service_entry(term)} ({term["start"]}–{term["end"]})' for term in service['evaluation_terms'] if term['start'] <= year <= term['end']] + entries
            if entries:
                parts.append(f'<div class="service-category"><h4>{label}</h4><ul class="academic-list">')
                parts.extend(f'<li>{entry}</li>' for entry in entries)
                parts.append('</ul></div>')
        parts.append('</div></div>')
    if history_started:
        parts.append('</div></details>')
    return '\n'.join([*parts, '</section>'])


def replace_region(html, name, contents):
    start, end = f'<!-- BEGIN {name} -->', f'<!-- END {name} -->'
    assert html.count(start) == html.count(end) == 1, f'Missing or duplicate {name} markers'
    before, rest = html.split(start, 1)
    _, after = rest.split(end, 1)
    return before + start + '\n' + contents + '\n' + end + after


def main():
    records = read_data('publications.json')
    validate_pdf_downloads(records)
    groups = bibliography_groups(records, read_data('publication-groups.json'))
    selection = read_data('selected-publications.json')
    selected_urls = {item['version_url'] for item in selection['works']}
    assert len(selected_urls) == len(selection['works']), 'Duplicate selected publication'
    assert selected_urls <= {version_url(r) for r in records if r['kind'] != 'Preprint'}, 'Unknown selected publication'
    for _, versions in groups:
        if not any(version_url(v) in selected_urls for v in versions):
            continue
        for author in selection.get('excluded_authors', []):
            assert not any(title_key(author) in title_key(v['authors']) for v in versions), f'Excluded selected coauthor: {author}'
        if selection.get('exclude_only_brief_announcements'):
            assert not all(v['title'].lstrip().casefold().startswith('brief announcement:') for v in versions), 'Selected work has only a Brief Announcement'
    published = [(key, versions) for key, versions in groups if versions[0]['kind'] != 'Preprint']
    published.sort(key=lambda group: group[1][0]['year'], reverse=True)
    preprints = [(key, versions) for key, versions in groups if versions[0]['kind'] == 'Preprint']
    html_path = ROOT / 'index.html'
    html = html_path.read_text()
    html = replace_region(html, 'BIBLIOGRAPHY', publication_section('preprints', 'Preprints', preprints, preprint=True) + '\n\n' + publication_section('publications', 'Publications', published, selected_urls=selected_urls))
    html = replace_region(html, 'ACADEMIC SERVICE', service_section(read_data('service.json')))
    html_path.write_text(html)
    build_cv(ROOT, records, read_data('service.json'), displayed_links)
    accepted_count = sum(r.get('status') == 'Accepted' for r in records)
    print(f'Rendered {len(published)} publications ({len(records) - len(preprints)} version records, {accepted_count} accepted), {len(preprints)} standalone preprints, and academic service.')


if __name__ == '__main__':
    main()
