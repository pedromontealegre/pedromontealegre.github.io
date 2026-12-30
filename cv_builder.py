"""Build the full, public LaTeX CV from the website's canonical content."""

import hashlib
import json
import re
import shutil
import subprocess
import tempfile
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin


class Node:
    def __init__(self, tag='', attrs=()):
        self.tag = tag
        self.attrs = dict(attrs)
        self.children = []

    def walk(self):
        yield self
        for child in self.children:
            if isinstance(child, Node):
                yield from child.walk()

    def all(self, tag=None, cls=None, id=None):
        return [node for node in self.walk() if
                (tag is None or node.tag == tag) and
                (cls is None or cls in node.attrs.get('class', '').split()) and
                (id is None or node.attrs.get('id') == id)]

    def first(self, **query):
        found = self.all(**query)
        if not found:
            raise ValueError(f'Missing CV source element: {query}')
        return found[0]

    def raw_text(self):
        if self.tag == 'br':
            return '\n'
        return ''.join(child.raw_text() if isinstance(child, Node) else child for child in self.children)

    def text(self):
        return ' '.join(self.raw_text().split())


class SiteParser(HTMLParser):
    VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr'}

    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.root = Node()
        self.stack = [self.root]
        self.feed(source)

    def handle_starttag(self, tag, attrs):
        node = Node(tag, attrs)
        self.stack[-1].children.append(node)
        if tag not in self.VOID:
            self.stack.append(node)

    def handle_endtag(self, tag):
        for index in range(len(self.stack) - 1, 0, -1):
            if self.stack[index].tag == tag:
                del self.stack[index:]
                break

    def handle_data(self, text):
        self.stack[-1].children.append(text)


def shared_content(html):
    """Read the same profile, projects, students and teaching shown by the site."""
    root = SiteParser(html).root
    profile = root.first(cls='profile')
    position = profile.first(tag='p')
    contact = root.first(id='contact')
    email = next(a.attrs['href'][7:] for a in profile.all(tag='a') if a.attrs.get('href', '').startswith('mailto:'))
    research = root.first(id='research')
    education = research.first(cls='background').first(tag='p').raw_text()

    def project_rows(container):
        rows = []
        for dl in container.all(tag='dl', cls='rows'):
            for row in dl.children:
                if isinstance(row, Node) and row.tag == 'div':
                    rows.append({'period': row.first(tag='dt').text(),
                                 'title': row.first(tag='h4').text(),
                                 'details': row.first(tag='p').text()})
        return rows

    def student_groups(container):
        return [{'program': group.first(tag='h4').text(),
                 'students': [li.text() for li in group.all(tag='li')]}
                for group in container.all(cls='student-group')]

    projects = root.first(id='projects')
    students = root.first(id='students')
    teaching = root.first(id='teaching').first(tag='tbody')
    postdocs = root.first(id='postdocs')
    return {
        'name': profile.first(tag='h1').text(),
        'position': [' '.join(line.split()) for line in position.raw_text().splitlines() if line.strip()],
        'address': [' '.join(line.split()) for line in contact.first(tag='p').raw_text().splitlines() if line.strip()],
        'email': email,
        'profile_links': [{'title': a.text(), 'url': a.attrs['href']}
                          for a in profile.first(cls='profile-links').all(tag='a')
                          if a.text() in ('Google Scholar', 'DBLP')],
        'keywords': [li.text().strip(' ·') for li in research.first(cls='research-areas').all(tag='li')],
        'education': [' '.join(line.split()) for line in education.splitlines() if line.strip()],
        'current_projects': project_rows(projects.first(cls='current-projects')),
        'completed_projects': project_rows(projects.first(cls='projects-history')),
        'current_students': student_groups(students.first(cls='current-students')),
        'former_students': student_groups(students.first(cls='students-history')),
        'postdocs_institution': postdocs.first(tag='h3').text(),
        'postdocs': [li.text() for li in postdocs.all(tag='li')],
        'courses': [{'title': row.first(tag='th').text(), 'years': row.first(tag='td').text()}
                    for row in teaching.all(tag='tr')],
    }


def tex(text):
    escapes = {'\\': r'\textbackslash{}', '&': r'\&', '%': r'\%', '$': r'\$',
               '#': r'\#', '_': r'\_', '{': r'\{', '}': r'\}', '~': r'\textasciitilde{}',
               '^': r'\textasciicircum{}', 'ℤ': r'\ensuremath{\mathbb{Z}}',
               '²': r'\textsuperscript{2}', '\u00ad': ''}
    return ''.join(escapes.get(char, char) for char in str(text))


def href(url, title):
    if not url:
        return tex(title)
    if any(char in url for char in '{}\\\n\r'):
        raise ValueError('Unsupported URL characters in CV')
    escaped = ''.join({'%': r'\%', '#': r'\#', '&': r'\&', '_': r'\_'}.get(char, char) for char in url)
    return r'\href{' + escaped + '}{' + tex(title) + '}'


def years(values):
    values = sorted(set(values))
    spans = []
    for value in values:
        if spans and value == spans[-1][-1] + 1:
            spans[-1].append(value)
        else:
            spans.append([value])
    return ', '.join(str(span[0]) if len(span) == 1 else f'{span[0]}–{span[-1]}' for span in spans)


def render_cv(shared, extra, records, service, displayed_links, updated):
    name = shared['name']
    parts = [r'''\documentclass[11pt,letterpaper]{article}
\usepackage[margin=1in]{geometry}
\usepackage{fontspec}
\setmainfont{Latin Modern Roman}
\usepackage{amssymb,microtype,enumitem,needspace,fancyhdr,hyperref}
\hypersetup{hidelinks,pdftitle={Pedro Montealegre — Curriculum vitae},pdfauthor={Pedro Montealegre}}
\setlength{\parindent}{0pt}
\setlength{\parskip}{5pt}
\setlength{\emergencystretch}{3em}
\setlist[itemize]{leftmargin=1.3em,itemsep=3pt,topsep=4pt,parsep=0pt}
\setlist[enumerate]{leftmargin=2.8em,itemsep=10pt,topsep=5pt,parsep=0pt}
\pagestyle{fancy}
\fancyhf{}
\renewcommand{\headrulewidth}{0pt}
\fancyfoot[L]{\footnotesize Pedro Montealegre}
\fancyfoot[R]{\footnotesize\thepage}
\begin{document}
% Generated from public website content and data/cv-details.json.
% Update those sources and run python3 build.py to update the site and CV together.
\begin{center}
{\Large\bfseries Pedro Montealegre}\\[4pt]
Curriculum vitae
\end{center}
\small''']
    parts.append(r'\fancyfoot[C]{\footnotesize Updated ' + tex(updated) + '}')

    def section(title):
        parts.extend([r'\Needspace{6\baselineskip}', r'\section*{' + tex(title) + '}'])

    def subsection(title):
        parts.extend([r'\Needspace{5\baselineskip}', r'\subsection*{' + tex(title) + '}'])

    def bullets(items):
        parts.append(r'\begin{itemize}')
        parts.extend(r'\item ' + item for item in items)
        parts.append(r'\end{itemize}')

    section('Current position')
    parts.append(r'\\'.join(tex(line) for line in shared['position']))
    section('Professional contact')
    parts.append(r'\\'.join(tex(line) for line in shared['address']) + r'\\')
    parts.append(href('mailto:' + shared['email'], shared['email']) + r'\quad ' + tex(extra['professional_phone']) + r'\\')
    parts.append(href('https://pedromontealegre.codefloe.page/', 'Website') + r'\quad ' +
                 r'\quad '.join(href(a['url'], a['title']) for a in shared['profile_links']))
    section('Academic background')
    education = []
    for line in shared['education']:
        for degree, native in extra['native_degrees'].items():
            if degree in line:
                line = line.replace(degree, f'{degree} ({native})')
        education.append(tex(line))
    bullets(education)
    parts.append(r'\textbf{Keywords:} ' + tex(' · '.join(dict.fromkeys(shared['keywords'] + extra['additional_keywords']))))

    def publication_list(title, entries):
        if not entries:
            return
        entries = sorted(entries, key=lambda record: record['year'], reverse=True)
        subsection(title)
        parts.append(r'\begin{enumerate}')
        for number, record in zip(range(len(entries), 0, -1), entries):
            parts.append(r'\Needspace{5\baselineskip}')
            parts.append(r'\item[{' + tex(f'[{number}]') + '}] ' + tex(record['authors']) + r'\\')
            parts.append(r'\textit{' + href(record['links'][0]['url'], record['title']) + r'}\\')
            venue = record['venue']
            if record.get('status') == 'Accepted':
                venue += ' — accepted.'
            parts.append(tex(venue))
            links = [item for item in displayed_links(record['links'], preprint=record['kind'] == 'Preprint')
                     if item['label'] not in ('Journal version', 'Proceedings version')]
            if links:
                parts.append(r'\\{\footnotesize ' + r' · '.join(href(urljoin('https://pedromontealegre.codefloe.page/', a['url']), a['label']) for a in links) + '}')
            for manuscript in record.get('related_manuscripts', []):
                parts.append(r'\par {\footnotesize Individual manuscript: \textit{' +
                             href(manuscript['links'][0]['url'], manuscript['title']) + '}. ' +
                             tex(manuscript['authors']) + '. ' +
                             href(manuscript['links'][0]['url'], 'arXiv:' + manuscript['arxiv_id']) + '.}')
        parts.append(r'\end{enumerate}')

    section('Publications')
    publication_list('Preprints', [r for r in records if r['kind'] == 'Preprint'])
    publication_list('Accepted papers', [r for r in records if r.get('status') == 'Accepted'])
    publication_list('Articles in journals', [r for r in records if r['kind'] == 'Journal'])
    publication_list('Conference papers', [r for r in records if r['kind'] == 'Conference' and r.get('status') != 'Accepted'])

    section('Research visits')
    bullets([tex(v['institution'] + ' — ' + v['dates']) for v in extra['visits']])
    section('Grants and awards')
    for title, key in [('Current research projects', 'current_projects'), ('Completed projects and grants', 'completed_projects')]:
        subsection(title)
        bullets([tex(p['period'] + ' — ' + p['title'] + '. ' + p['details']) for p in shared[key]])
    subsection('Scholarships and distinctions')
    bullets([tex(a['period'] + ' — ' + a['title']) for a in extra['awards_and_scholarships']])

    section('Supervised students')
    for title, key in [('Current students', 'current_students'), ('Former students', 'former_students')]:
        subsection(title)
        for group in shared[key]:
            parts.append(r'\Needspace{4\baselineskip}\textbf{' + tex(group['program']) + '}')
            bullets([tex(s) for s in group['students']])
    subsection('Postdoctoral supervision')
    parts.append(tex(shared['postdocs_institution']))
    bullets([tex(p) for p in shared['postdocs']])
    section('Teaching')
    bullets([tex(c['title'] + ' — ' + c['years']) for c in shared['courses']])

    section('Academic service')
    subsection('Editorial boards')
    bullets([href(b.get('url'), b['title']) + ' (' + tex(b.get('period_label', f'from {b["since"]}')) + ')' for b in service['editorial_boards']])
    for title, key in [('Program committees', 'program_committees'), ('Research evaluation', 'research_evaluation'), ('Event organization', 'organization')]:
        subsection(title)
        items = []
        if key == 'research_evaluation':
            items.extend(tex(f'{term["start"]}–{term["end"]} — {term["title"]}') for term in service['evaluation_terms'])
        for item in service[key]:
            if item.get('urls'):
                period = ', '.join(href(item['urls'].get(str(year), item.get('url')), str(year)) for year in sorted(item['years']))
                items.append(period + ' — ' + tex(item['title']))
            else:
                items.append(tex(years(item['years']) + ' — ') + href(item.get('url'), item['title']))
        bullets(items)
    subsection('Journal refereeing')
    bullets([tex(item) for item in extra['journal_reviews']])
    subsection('Conference refereeing')
    bullets([tex(item['title'] + ' — ' + years(item['years'])) for item in extra['conference_reviews']])
    section('Talks')
    bullets([tex(item) for item in extra['talks']])
    parts.append(r'\end{document}')
    return '\n'.join(parts) + '\n'


def build_cv(root, records, service, displayed_links):
    root = Path(root)
    shared = shared_content((root / 'index.html').read_text())
    extra = json.loads((root / 'data/cv-details.json').read_text())
    payload = {'shared': shared, 'extra': extra, 'publications': records, 'service': service,
               'generator': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
               'build_rules': hashlib.sha256((root / 'build.py').read_bytes()).hexdigest()}
    digest = hashlib.sha256(json.dumps(payload, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
    output = root / 'cv'
    output.mkdir(exist_ok=True)
    tex_path = output / 'pedro-montealegre-cv.tex'
    pdf_path = output / 'pedro-montealegre-cv.pdf'
    manifest_path = output / 'manifest.json'
    if manifest_path.exists() and tex_path.exists() and pdf_path.exists():
        old = json.loads(manifest_path.read_text())
        if (old.get('source_sha256') == digest and
                old.get('tex_sha256') == hashlib.sha256(tex_path.read_bytes()).hexdigest() and
                old.get('pdf_sha256') == hashlib.sha256(pdf_path.read_bytes()).hexdigest()):
            print('Full LaTeX CV is current.')
            return
    engine = shutil.which('lualatex')
    if not engine:
        raise RuntimeError('Updating the full CV requires LuaLaTeX (TeX Live with fontspec and Latin Modern). See README.md.')
    updated = datetime.now(timezone.utc).strftime('%d %B %Y').lstrip('0')
    source = render_cv(shared, extra, records, service, displayed_links, updated)
    with tempfile.TemporaryDirectory(prefix='pedro-cv-') as temp:
        temp = Path(temp)
        (temp / tex_path.name).write_text(source)
        for _ in range(2):
            result = subprocess.run([engine, '-no-shell-escape', '-interaction=nonstopmode', '-halt-on-error', tex_path.name],
                                    cwd=temp, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
            if result.returncode:
                raise RuntimeError('CV compilation failed:\n' + result.stdout[-7000:])
        pdf = (temp / pdf_path.name).read_bytes()
        if not pdf.startswith(b'%PDF-'):
            raise ValueError('CV compiler did not produce a PDF')
        log = (temp / tex_path.with_suffix('.log').name).read_text(errors='replace')
        if 'Missing character:' in log or 'Overfull \\hbox' in log:
            raise ValueError('CV has missing glyphs or overflowing lines:\n' + '\n'.join(line for line in log.splitlines() if 'Missing character:' in line or 'Overfull' in line))
        tex_path.write_text(source)
        pdf_path.write_bytes(pdf)
    counts = {'journal_articles': sum(r['kind'] == 'Journal' for r in records),
              'conference_papers': sum(r['kind'] == 'Conference' and r.get('status') != 'Accepted' for r in records),
              'accepted_papers': sum(r.get('status') == 'Accepted' for r in records),
              'preprints': sum(r['kind'] == 'Preprint' for r in records),
              'related_manuscripts': sum(len(r.get('related_manuscripts', [])) for r in records),
              'projects': len(shared['current_projects']) + len(shared['completed_projects']),
              'students': sum(len(g['students']) for key in ('current_students', 'former_students') for g in shared[key]),
              'postdocs': len(shared['postdocs']), 'courses': len(shared['courses']),
              'visits': len(extra['visits']), 'talks': len(extra['talks']),
              'journal_refereeing': len(extra['journal_reviews']), 'conference_refereeing': len(extra['conference_reviews'])}
    manifest_path.write_text(json.dumps({'updated': updated, 'source_sha256': digest,
                                        'tex_sha256': hashlib.sha256(source.encode()).hexdigest(),
                                        'pdf_sha256': hashlib.sha256(pdf).hexdigest(), 'counts': counts}, indent=2) + '\n')
    print('Built full LaTeX CV:', counts)
