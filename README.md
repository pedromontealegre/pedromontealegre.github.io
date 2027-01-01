# Pedro Montealegre — academic website

Static website for GitHub Pages and CodeFloe Pages. No runtime dependencies,
external fonts, analytics or API requests. The generated HTML deploys without a
build step. All paths are relative.

## Preview

From this directory: `python3 -m http.server 8000` then visit http://localhost:8000.
The profile’s Download CV (PDF) link opens `cv/pedro-montealegre-cv.pdf`, the full
English academic CV based on the author’s original LaTeX and current site content.
The generated, self-contained LaTeX source is `cv/pedro-montealegre-cv.tex`.
Only professional contact details are public, as explicitly chosen by the author.
The CV excludes standalone preprints. Accepted conference papers are included in
the conference list with their acceptance status; website preprints remain available.

## Updating the site and full CV together

Run `python3 build.py` after changing any site content. It regenerates the
bibliography/service and then the full LaTeX CV and PDF. Building requires Python 3
and LuaLaTeX (TeX Live: fontspec, Latin Modern, geometry, amssymb, microtype,
enumitem, needspace, fancyhdr and hyperref); viewing the deployed site needs none
of these tools. Missing TeX or a compilation error fails the build instead of
silently leaving an outdated CV.

`cv_builder.py` reads publications and academic service from their shared JSON.
It reads the profile, education, projects, students, postdocs and courses directly
from the canonical English HTML sections, including collapsed histories. Keep
their section IDs and structural classes when changing the layout. CV-only
academic information from the original document—visits, awards/scholarship,
journal/conference refereeing and talks—is maintained in `data/cv-details.json`.
Refereeing remains in the full CV, not the website’s service section.

`cv/manifest.json` records source/TeX/PDF hashes and coverage counts. Unchanged
inputs reuse the existing PDF; changes in shared content or the generator trigger
a fresh compilation. Do not maintain another independent bibliography or edit
only the generated PDF/TeX. Publish every changed CV artifact alongside the site
on both GitHub and CodeFloe, and refresh the portable ZIP. Never copy the original
LaTeX’s private contact block or date of birth into public files.

## Languages

The header has a three-line menu button on the left and 🇬🇧 EN / 🇨🇱 ES on the right.
The native disclosure menu starts closed on mobile and desktop, and links to
eight sections using their full section titles: Research areas, Preprints,
Publications, Research projects, Supervised students, Teaching, Academic service
and Contact. Postdoctoral supervision remains on the page without a menu shortcut. Each link targets its own section and uses
the same Spanish translation as that section. The dropdown scrolls vertically if
it exceeds the viewport height.
The menu opens with a click, Enter or Space; JavaScript closes it after selecting
a link or clicking outside, and Escape closes it and returns focus to the button.
Native opening and links remain usable without JavaScript.
English is the initial language; Spanish uses es-CL. `i18n.js` translates interface
text while keeping paper titles, author lists, bibliographic references and proper
names in their original language. It loads before `script.js`, which formats live
publication counts and pagination in the selected language. Language changes keep
filters and disclosure states; the selected language is saved in localStorage.
`?lang=en` or `?lang=es` overrides the saved language for direct links. Without
JavaScript the complete English content remains readable.

## Presentation

Keep a sober academic style: descriptive section headings, factual text, ordinary
font sizes, white background, and no slogans or decorative graphics. Research
areas shows the three topics in one row on wide screens, separated by middle dots.
At 760px and below, it shows one topic per line and hides the separators. Never
leave two topics on one line and the third alone. Academic background uses three
rows in reverse chronological order (most recent first), with aligned date and
qualification columns; wrapped qualification text stays
in its own column. Preserve the full text and the line separators used by the CV
extractor. Research areas has no generic descriptive paragraph.
The profile includes the program directorship and a larger photo on the left.
Standalone preprints appear before the Publications section, which includes both
published and accepted work. Publications opens in Selected publications view:
10 works, revised following the author's instructions. Works coauthored with
Eric Goles and works with only a Brief Announcement are excluded from Selected;
they remain in the complete bibliography. A full paper with a related BA may
still be selected. The accepted STACS 2027 majority paper is included.
All publications switches to the full catalog and reveals its search/year/type
filters. Selected hides those controls and shows all 10 works; returning to
Selected clears filters. The complete catalog is generated in descending order
by the year of each work’s main reference (journal version when present). Journal/conference
versions share one entry, retaining references, links and version-specific authors.
The 75 publication-version records (74 published, one accepted) form 57 works;
six standalone preprints are in their own section. Selected publications shows all
10 selected works immediately, with no pagination controls. All publications
starts at six works and retains Show more / Show all / Show fewer. Preprints use
a single native disclosure, closed initially. Opening it reveals all six
manuscripts without search, filters or pagination. Printing includes every paper. Without JavaScript
all entries remain readable.
The Publications heading has no repeated DBLP profile link or explanatory
paragraph; the profile-level DBLP link remains above. Individual publications
do not display DBLP links. The result count appears
below the publication list, before its pagination controls, in both views.
Academic service includes editorial boards, program committees, research evaluation
and event organization. All journal/conference refereeing was removed from both
the page and the distributed service dataset at the author's request. Current and
upcoming service (2026/2027) remains visible; earlier years are inside one native
details/summary disclosure labeled 2025 and earlier, closed initially. Empty years
left after removing refereeing are omitted. The years have ordinary headings and
spacing, without internal rules that resemble section boundaries. Editorial
appointments show their start periods uniformly as (from YEAR), without role
labels beside the journal names. TCS starts in 2027, as confirmed by the author.
Printing expands the service-history,
preprint, project-history and student-history disclosures and restores their states. The FONDECYT Mathematics Evaluation
Group term remains 2024–2026, previously confirmed by the author.
Students retain one name and supervision period per line, grouped by program.
Seven current students with open periods (present) are visible. Fourteen entries
with closed supervision periods are inside a single Former students disclosure,
closed initially, with their program groups preserved. Former refers to the end
of the recorded supervision period, without adding a claim about degrees awarded. A separate
Postdoctoral supervision section preserves the original postdoc entry. Teaching uses
a plain two-column Course/Years table, ordered by latest teaching year. Consecutive
years are compacted into ranges while gaps remain explicit (for example, Algebra
2018–2020, 2022–2024). On narrow screens course names and whole year ranges wrap
within the table, without horizontal scrolling by design. The latest supplied CV takes precedence for periods that
changed from Google Sites; Discrete Mathematics (2024) and Scholar links are
retained from Google Sites. Benjamín Jauregui’s doctoral entry includes cotutelle
with Université de Paris, matching the existing Pablo Concha annotation format;
the Master’s entry remains unchanged.
The local photograph `assets/pedro-montealegre.jpg` is the original JPEG downloaded
from the user's Google Sites profile on 2026-10-19, displayed without modification.

## Editing

Edit publication metadata in `data/publications.json` (one record per published/accepted
version or standalone preprint). Keep bibliographic references and primary URLs;
Use full journal names in venue references (for example Journal of Cellular
Automata and International Journal of Unconventional Computing), and spell out
words such as International Conference and International Colloquium. Retain
official acronyms such as ACM, SIAM, PODC and DISC. Do not reintroduce abbreviated
journal titles when importing bibliography metadata.
Label links to arXiv abstract pages as `arXiv` in both languages; keep Preprint
as the bibliographic type and keep local PDF version labels distinct.
When a reference already links to arXiv, hide its PDF (preprint) download,
including standalone preprints and related manuscripts. Keep their files and
metadata in the repositories. Publisher PDFs and distinct author-version PDFs
remain visible. A preprint download without an arXiv link remains available.
Store PDF downloads in `papers/` and use relative links. Do not reintroduce Dropbox
links. `build.py` checks that every PDF download link points to a local PDF.
`data/local-pdfs.json` records each copy's size, page count, SHA-256, representation
and associated versions. All 81 records now have a complete local PDF. Keep that
inventory current when adding or replacing files. Original download sources are
recorded separately in the workspace's coordination notes, outside the published site.
`data/publication-groups.json` explicitly associates versions by their primary
publication URL and records the evidence for each relationship. Do not merge
works merely because their topics or authors are similar. The generator chooses
the journal reference as the main version when present.
A record may include `related_manuscripts` with their own title, author list, year,
arXiv identifier and local PDF links. They appear beneath the published reference
without creating another publication or standalone preprint. Three Notes on
Distributed Property Testing includes the author’s individual contribution,
Distributed Subgraph Detection (arXiv:1706.03996); preserve its five-author list
separately from the merged conference paper.
Edit the proposed selection in `data/selected-publications.json`; identify a work
by a published version’s primary URL. The file records the selection criteria and
the source/date of the retained Scholar citation counts; counts are not shown
on the site and are not summed across versions. Membership is explicit and does
not change automatically. The generator checks excluded authors across all
versions of a selected work and rejects a selection containing only BA versions.
Edit academic service in `data/service.json`; it preserves individual events and
years rather than summaries. Optional urls maps associate links with a specific
event year (for example, CLEI/AUTOMATA 2026), avoiding links to that edition on
2025/2024 entries. Editorial board entries omit role labels next to journal names
and use period_label for the uniform wording (from 2027), (from 2026), and
(from 2018), as explicitly requested by the author. Do not reintroduce refereeing lists. The FONDECYT term was corrected from the CV typo
204–2026 after the user explicitly confirmed 2024.
After editing these data, run `python3 build.py` from this directory. Its Python
code uses the standard library; full CV compilation also requires LuaLaTeX. It
replaces the BIBLIOGRAPHY and ACADEMIC SERVICE marker regions in `index.html` and
updates the full CV; edit other page sections directly. Regenerate the
portable ZIP and publish the same content to both public repositories. The private
Sites preview is a separate review copy and can lag the public hosts.
`style.css` includes responsive and print layouts. `script.js` manages the
publication list and ordinary browser printing. The CV download is a separate
full PDF, independent of the selected/filtered page view. All publications and service entries remain
readable without JavaScript or external services.

Sources: user-supplied CV, existing public website
https://sites.google.com/view/pedro-montealegre/home and
https://dblp.org/pid/135/8022.html (consulted 2026-10-19).
The original CV supplied 40 journal and 34 conference records. One of the seven
additional manuscripts is now accepted at STACS 2027; six remain standalone
preprints (81 records in total). DBLP confirms 2024 bibliographic data for A Meta-Theorem
for Distributed Certification and On the parameterized complexity of freezing dynamics.
Other CV records have not all been independently checked. Each paper now has
explicit Journal version / Proceedings version references and local PDF links where
available. Per-publication DBLP links were removed at the author’s request; the
profile-level link remains. The original Google Sites supplied 55 preprint and
67 published-version links, associated by title and publication type. PDF copies
are now hosted directly by each website, including all 22 distinct Dropbox sources
(one was a shared folder whose matching PDF was extracted unchanged). Public arXiv
abstract links remain useful version references; downloads use local copies.
The SIROCCO 2022 version of A Meta-Theorem and its Algorithmica 2024 journal
version now share a single entry, with both references. Truncated LaTeX title fields
were corrected using the original website.
The current inventory has 129 local PDFs, including older URLs retained unchanged
for compatibility. The author's Archivo.zip supplies preferred downloads for 35
bibliographic versions: 24 publisher PDFs and 11 author manuscripts. Published
copies take precedence over manuscript alternatives of the same publication;
conference and journal copies remain distinct. All 81 records now have a complete
PDF, including Fast-Parallel (2018) and Majority networks (2022). Labels distinguish
PDF (published version), PDF (author version), and PDF (preprint). An older
conference manuscript download is omitted from a grouped entry when its final
journal PDF is available above; its bibliographic reference remains visible.
The ZIP contains 49 PDF entries (40 distinct contents); duplicate copies and older
manuscript revisions do not override the corresponding final copies. Original
bytes are preserved. Twenty subsequent author-supplied publisher PDFs complete
PODC 2016 (Brief Announcement: Deterministic Graph Connectivity), PODC 2020
(Compact Distributed Certification of Planar Graphs), and ISAAC 2020
(Shared vs Private Randomness), Information and Computation 2020 (The complexity
of the asynchronous prediction of the majority automata), and Physica A 2020
(Competing activists—Political polarization), PODC 2026 (Distributed Treewidth
Computation and Courcelle’s Theorem), STOC 2026 (What Can Be Computed Locally
Revisited), and TCS 2026 (Complexity of the freezing majority rule with L-shaped
neighborhoods), JCSS 2025 (Compact distributed certification of geometric graph
classes), and TCS 2025 (Dynamical stability of threshold networks over undirected
signed graphs), OPODIS 2025 (Recognizing Hereditary Properties), and PODC 2025
(Brief Announcement: Deciding FO Formulas Efficiently in Congested Networks),
PODC 2025 (Deterministic Distributed DFS via Cycle Separators in Planar Graphs),
PODC 2024 (Brief Announcement: Distributed Model Checking), and DISC 2024
(Distributed Model Checking on Graphs of Bounded Treedepth), PODC2025
(Brief Announcement: Strong and Hiding Distributed Certification of k-Coloring),
and Advances in Applied Mathematics 2024 (On the parameterized complexity of
freezing dynamics), Discrete Applied Mathematics 2023 (Local certification of
graphs with bounded genus), Chaos, Solitons & Fractals 2022 (Majority networks
and consensus dynamics), and DISC2023 (Distributed Certification for Classes
of Dense Graphs).
The PODC 2016 title is corrected
from the PDF. That BA is a secondary reference within a selected journal work;
works whose only publication is a BA remain excluded from Selected. Twenty subsequent author-supplied publisher PDFs complete
PODC 2016 (Brief Announcement: Deterministic Graph Connectivity), PODC 2020
(Compact Distributed Certification of Planar Graphs), and ISAAC 2020
(Shared vs Private Randomness), Information and Computation 2020 (The complexity
of the asynchronous prediction of the majority automata), and Physica A 2020
(Competing activists—Political polarization), PODC 2026 (Distributed Treewidth
Computation and Courcelle’s Theorem), STOC 2026 (What Can Be Computed Locally
Revisited), and TCS 2026 (Complexity of the freezing majority rule with L-shaped
neighborhoods), JCSS 2025 (Compact distributed certification of geometric graph
classes), and TCS 2025 (Dynamical stability of threshold networks over undirected
signed graphs), OPODIS 2025 (Recognizing Hereditary Properties), and PODC 2025
(Brief Announcement: Deciding FO Formulas Efficiently in Congested Networks),
PODC 2025 (Deterministic Distributed DFS via Cycle Separators in Planar Graphs),
PODC 2024 (Brief Announcement: Distributed Model Checking), and DISC 2024
(Distributed Model Checking on Graphs of Bounded Treedepth), PODC2025
(Brief Announcement: Strong and Hiding Distributed Certification of k-Coloring),
and Advances in Applied Mathematics 2024 (On the parameterized complexity of
freezing dynamics).
The PODC 2016 title is corrected
from the PDF. That BA is a secondary reference within a selected journal work;
works whose only publication is a BA remain excluded from Selected. Do not replace these author-supplied files with arXiv copies.

The dead author-page link for Sandpiles prediction and crossover was replaced
with a verified Research Square preprint (rs-3872054/v1). The first-page-only
institutional collection previously linked for Majority networks has been removed
from full-text downloads; it does not contain the complete paper.

The supplied ACRI 2016 volume contains A Fast Parallel Algorithm for the Robust
Prediction of the Two-Dimensional Strict Majority Automaton, printed pages 166–175
(PDF pages 184–193). Its ten pages were extracted unchanged into
`papers/robust-prediction-strict-majority-automaton-2016.pdf` and linked as PDF.
The two supplied volume files are byte-identical; the ACRI 2018 paper is not in
them. A link to chapter 7 of Diego Maldonado’s 2018 thesis (PDF page 123)
was added as Thesis chapter; its opening explicitly relates its contents to the
conference publication. Chapter 7 (PDF pages 123–138) is now a local 16-page
PDF. Its extracted text is identical to those source pages; the file was compacted
without image downsampling. The author has now supplied the separate proceedings
PDF in Archivo.zip; that complete conference PDF is the preferred download.
The user supplied the published PDFs of Symmetrizable Boolean networks and
Introducing the activity parameter for elementary cellular automata. These are
stored unchanged in `papers/` and linked as PDF (not Preprint). The former
replaces the UCLM download link that could not be verified. Title, authors and
publication metadata were checked from the supplied PDFs. The manuscript,
published-copy and related-chapter labels are kept distinct. Full search details and sources are in the coordination task
`complete-documents.md` outside the published site directory.
On 2026-12-09, the bibliography was reviewed against DBLP and arXiv. Added:

- The Two-Dimensional Majority Rule is P-Complete — arXiv:2610.04311.
- On the Power of Alternating Local Certification with Constant-Size Certificates — arXiv:2610.23694.
- Tight Bounds for Anonymous Parity Certification — arXiv:2610.38829.
- Lower Bounds for the Distributed Computation of Degeneracy and k-Core — arXiv:2611.21511.

Titles, authors, submission dates and public full-text links were checked on the
primary arXiv records; they are labeled Preprint without claiming conference or
journal acceptance. The profile, sober presentation and original local PDFs
were retained. The bibliography refresh was on 9 December 2026; the layout was updated on
28 December 2026.
On 2026-12-28, an author search through the arXiv API sorted by submission date
identified two December manuscripts absent from this site. The primary arXiv
records confirmed titles, authors and submission on 1 December 2026:

- The Weisfeiler–Leman Dimension of Planar Graphs is Two — https://arxiv.org/abs/2612.02788
- Is Probability Harder than Possibility? Complexity Dichotomies in Bootstrap Percolation — https://arxiv.org/abs/2612.02322

Both are labeled Preprint and link to their arXiv record and PDF. No conference or
journal acceptance is inferred. At that update, the previous 79 entries and their links were preserved; the
majority-paper acceptance update is documented below. The underlying bibliography has 81 version records, now displayed as 57 works
(including the accepted STACS paper) and six standalone preprints, with up to six
works initially visible per list.
Personal address, birth date, private email and phone numbers are omitted.


## Version grouping (2026-12-28)

Sixteen explicit groups preserve all titles, authors, venues and links. Most share
an exact title and/or the same arXiv manuscript. Renamed versions were checked
against primary journal footnotes, including:

- Graph reconstruction (JCSS 2020 / SIROCCO 2018): https://www.sciencedirect.com/science/article/pii/S0022000018306329
- Broadcast randomness (Information and Computation 2021 / SIROCCO 2014): https://www.sciencedirect.com/science/article/pii/S0890540120301619
- Broadcast locality (SIAM J. Discrete Math. 2020 / LATIN 2018 / PODC 2016): https://www.dim.uchile.cl/~rapaport/loc.pdf
- Asynchronous freezing CA (Information and Computation 2021 / ACRI 2018): https://www.sciencedirect.com/science/article/pii/S0890540121000791
- Freezing totalistic stability (Information and Computation 2020 / AUTOMATA 2017): https://www.sciencedirect.com/science/article/pii/S0890540120300237
- Firing memory (DCDS 2020 / AUTOMATA 2019): https://www.aimsciences.org/article/doi/10.3934/dcds.2020245

The STOC 2026 work and PODC 2025 FO brief announcement are associated via the
shared arXiv record (https://arxiv.org/abs/2411.14825) and the revised STOC manuscript.
Each version retains its own author list. Similar subjects alone are not evidence
of a version relationship; other records remain separate.


## Original selection proposal (2026-12-28; superseded below)

Google Scholar’s public HTML profile was successfully retrieved with an ordinary
HTTP request, after the search tool could not open it. Its citation-sorted table
contained 97 entries. The six leading entries and their visible counts were:

- Three notes on distributed property testing — 60.
- Compact distributed certification of planar graphs — 54.
- The complexity of the bootstraping percolation and other problems — 52.
- Algorithms parameterized by vertex cover and modular width, through potential maximal cliques — 43.
- A Meta-Theorem for Distributed Certification — 41.
- PSPACE-completeness of majority automata networks — 41.

Source: https://scholar.google.com/citations?user=yCePkkQAAAAJ&hl=en&sortby=citedby
These are counts for the displayed Scholar entries at the review date, not sums
across journal/conference versions. Existing bibliographic years and titles are
kept from the CV/verified publications when Scholar differs.
The initial default-selection proposal was the union of these six works and the seven
works with a PODC or STOC version in the current bibliography: treedepth model
checking, local FO logic, distributed treewidth/Courcelle, planar DFS, strong and
hiding k-coloring certification, planar certification, and broadcast locality.
The initial proposal contained 12 works. The author subsequently removed the
bootstrap-percolation and PSPACE-completeness papers (Eric Goles coauthorship),
removed the standalone k-coloring Brief Announcement, and added the accepted
STACS paper. The current selection has 10 works. All 57 publication works remain
searchable, accessible in All publications, and included in printing.


## Accepted majority paper and selection revision (2026-12-28)

The author reported that The Two-Dimensional Majority Rule is P-Complete, by
Pedro Montealegre and Martín Ríos-Wilson, has been accepted at STACS 2027. The
conference acronym/name was checked at https://www.stacs-conf.org/ and
https://events.gwdg.de/event/1460/; the acceptance status comes from the author’s
message, not a claim that an accepted-paper list was independently verified.
The record is now Conference / 2027 / Accepted, with accepted_at and status_source
fields. It is in Publications and Selected, and is absent from Preprints.
The public page says Accepted at STACS 2027 and links the conference reference
to its official site. Both original arXiv record and PDF links remain visible.
No proceedings DOI, pages or published status have been invented.
For future accepted records, preserve manuscript links, set status to Accepted,
accepted_at to the venue label and venue_url to the official conference page,
and record the actual source of the status. Use the conference year in year.
The first manuscript URL remains a stable identifier until a published record
is available.


## Service and supervision updates (2026-12-28)

The author reported an editorial appointment at Theoretical Computer Science
(TCS) from 2027 and program-committee membership at DISC and IPEC in 2027.
The author subsequently confirmed that the TCS invitation was accepted and the
2027 appointment agreed. The public Editorial boards list keeps all three journal
names with (from YEAR) and no adjacent role label, following the author's final
wording instruction. This replaces the earlier Editor (from 2027) presentation.
These are author-supplied updates; official web pages were used to verify names
and event links, not to claim independent verification of future appointments.
Official links checked and added:

- TCS: https://www.sciencedirect.com/journal/theoretical-computer-science
- Conferencia Latinoamericana de Informática (CLEI) 2026: https://conferencia2026.clei.org/
- AUTOMATA 2026: https://automataandacri2026.ugent.be/automata/
- XXII Summer School on Discrete Mathematics, 2027: https://eventos.cmm.uchile.cl/discretas2027/

Journal and conference refereeing was removed entirely from the service source
and generated page, including the printable CV. The service list now contains
40 entries after expanding multiyear service, across 12 nonempty annual headings;
2022 and 2018 disappeared because they contained only refereeing. Historical
service remains in one disclosure. Internal year/history rules were replaced
with heading/spacing hierarchy inside the Academic service section.
The postdoc heading is Postdoctoral supervision. Benjamín Jauregui’s doctoral
entry now states cotutelle with Université de Paris, using the same muted-span
format as Pablo Concha. All 10 selected publications now appear immediately;
the full catalog retains its controls.


## Compact bibliography and historical links (2026-12-28)

Preprints is now a native details/summary disclosure, closed initially with the
number of manuscripts in its heading. Its search, year selector, result count
and pagination were removed from generated HTML. All manuscript references and
links remain present, accessible when expanded and included in printing.
Selected publications still shows all 10 works, without a search/filter bar.
Search, type and year filters are visible only in All publications. The generator
explicitly sorts publication works by main-reference year, most recent first;
filtering preserves that order. Preprint, service, project-history and student-history disclosure states are
restored after printing.
Research interests was simplified to Research areas with Distributed computing,
Graph algorithms and Automata networks. This is an implementation recommendation
in response to the user’s wording question, not a claim that they approved that
exact alternative heading.

Historical service entries through 2025 have event-edition or institution/program
links where useful. FONDECYT activities are plain text at the author’s request,
including the Mathematics Evaluation Group term and Exploración evaluation. Existing event links from the original Google Sites
were restored where available, and missing links were found in primary sources:

- CLEI 2025: https://conferencia2025.clei.org/en/home/
- AUTOMATA 2025: https://automata-wan-2025.univ-lille.fr/automata/committees
- AUTOMATA 2024: https://automata2024.webspace.durham.ac.uk/committees/
- DISC 2023: https://www.disc-conference.org/wp/disc2023/
- SIROCCO 2023: https://sirocco2023.networks.imdea.org/
- OPODIS 2020: https://opodis2020.unistra.fr/
- Summer school 2023: https://eventos.cmm.uchile.cl/discretas2023/index.html
- The Automata Factory 2017/2019/2020: https://theautomatafactory.wixsite.com/2017 , https://theautomatafactory.wixsite.com/2019 , https://theautomatafactory.wixsite.com/2020
- The Automata Factory 2021: https://sites.google.com/view/the-automata-factory/home
- JMZS 2019, discrete mathematics session: https://www.jmzs.cl/2019/invitados/sesiones.php
- JGA 2015: https://www.univ-orleans.fr/lifo/evenements/JGA2015/
- EJC-IM 2015: https://www.univ-orleans.fr/lifo/evenements/EJCIM2015/
- ANR: https://anr.fr/fr/lanr/nous-connaitre/missions/
- NWO Veni 2025 call (PDF): https://www.nwo.nl/sites/nwo/files/media-files/Call%20for%20Proposals%20Veni%202025_EN.pdf
- NCN: https://www.ncn.gov.pl/en/o-ncn/zadania-ncn

CIBCB 2020’s original cibcb2020.uai.cl host did not resolve in the checks. Its link
uses the official proceedings DOI https://doi.org/10.1109/CIBCB48159.2020, which
resolved to https://ieeexplore.ieee.org/xpl/conhome/9276489/proceeding (HTTP 200).
The Factory 2019/2020 returned HTTP 200 through ordinary requests despite not
opening in the search tool. The two previously unlinked editorial journal names
now use their official Springer/World Scientific URLs; those publishers blocked
automated requests during checking, so availability was not claimed verified.
All 40 service activities and dates are preserved. FONDECYT links were subsequently
removed from Service as requested; other event and institutional links remain.


## Project and student histories (2026-12-28)

Research projects separates four current projects from five completed projects
and research-funding grants, with the latter in one closed disclosure. Current
references and roles are preserved. Restored from the latest supplied CV:

- STIC–AmSud CANA, 2023–2024, principal investigator; name, dates and PI role explicitly confirmed by the author in this conversation. Do not replace it with the older site's CAMA 2022–2024 or attach that entry's 22-STIC-02 code.
- FONDECYT Regular 1200006, 2020–2024, co-researcher.
- FONDECYT Iniciación 11190482, 2019–2021, principal investigator.
- PAI–CONICYT academic-incorporation grant PAI77170068, 2018–2021.
- STIC–AmSud CoDANet 88881.197456/2018-01, 2018–2020.

Closed periods follow the latest CV where it differs from the original site.
PI roles for CoDANet and the PAI grant are retained from the author's Google Sites
(the CV does not contradict them). The award and doctoral scholarship in the CV
are not presented as research projects. No new grant links were added.
Student entries are split by their recorded periods: seven open/current PhD
entries, and fourteen previous supervision entries (three PhD, eleven Master's).
All 21 original list entries, names, periods, Scholar links and cotutelle notes
are retained exactly. This does not assert new graduation dates. The separate
Postdoctoral supervision section remains unchanged.
Project/student sections are edited directly in index.html, outside generated
regions, and survive bibliography/service regeneration. Printing opens all four
disclosures (preprints, service, projects, students) and restores each state.


## Teaching proposal and footer credit (2026-12-28)

CANA now includes Principal investigator, supplied directly by the author.
The proposed Teaching layout is a simple Course/Years table: eight course names
preserved, sorted by most recent recorded year, with continuous years expressed
as ranges. Expanding every displayed range reproduces the exact original year
sets, including the gaps in Algebra and Introduction to Programming. Row/column
headers use native table semantics. The two columns have fixed relative widths;
long course names and lists of ranges wrap, keeping each range together. Styling
is scoped to Teaching, uses ordinary text and light row rules, and includes print
row-break handling. This is an implemented proposal for review, not an assertion
that the user approved this exact visual layout.
At the author's request the last line of the footer, below Updated, reads
Built with OpenAI Codex (GPT‑6). It is a small, muted text credit without new links
or logos, and refers to assistance with the website. The footer retains its
existing print behavior.

## Mobile preview (Sites)

An owner-private review copy was published on 2026-12-28:

https://pedro-montealegre-preview-20261228.adventurouschaff128.chatgpt.site

Open in Safari on iPhone and sign in with the same account as this chat.
The copy includes the photograph, all 81 references grouped into publication works
and standalone preprints, academic service as requested by the author, and three local PDFs.
Sites source: `sites/pedro-montealegre-preview-20261228/` in this workspace.
`website/` remains the portable source for GitHub/CodeFloe; changes must also be
copied into the review Site before publishing it again.

## GitHub Pages

Upload the **contents** of this directory to the root of a dedicated repository.
Use `<username>.github.io` as repository name for a root user website, or any
repository name for `https://<username>.github.io/<repository>/`.
In Settings → Pages, choose Deploy from a branch, select the published branch
and `/ (root)`. The included `.nojekyll` disables Jekyll processing.
See https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site

## CodeFloe Pages

Upload the **same contents** to the root of a dedicated repository. In its Pages
settings enable Pages and select the branch containing these files (default: `pages`).
There is no hosting build step. A repository named `pages` gets
`https://<username>.codefloe.page/`; other names get
`https://<username>.codefloe.page/<repository>/`.
See https://docs.codefloe.com/pages/ and https://docs.codefloe.com/pages/configuration/

The workspace's current remote is `pedromontealegre/cv-and-website` on CodeFloe.
Skydive published the academic site in the dedicated public repositories
`pedromontealegre/pedromontealegre.github.io` on GitHub (main) and
`pedromontealegre/pages` on CodeFloe (pages). Their public root URLs were verified:
https://pedromontealegre.github.io/ and https://pedromontealegre.codefloe.page/.
Deploy the same updated content, including papers/, to each repository. A site's
availability does not establish that it already carries the latest revision.
The `pages` branch of cv-and-website contains a separate workshop; preserve it.
Do not publish the workspace root:
it contains coordination files and is not the site directory.

## Migration

Choose one canonical public URL even if both providers host a copy. After that
choice, add a canonical link with the actual URL to index.html on both copies.
No canonical URL or domain has been invented in this draft.
Leave the Google Site published with a prominent message and link:

> My website has moved. Please visit [NEW URL] for my updated research,
> publications, and contact information.

Google Sites does not offer native automatic external redirects from the
`sites.google.com` URL. Do not embed a redirect script: embedded code runs in an
iframe and does not provide a reliable page redirect. Update DBLP, Scholar and
institutional profile links when the new URL is live. An optional custom domain
can later be pointed to either provider without changing the address visitors use.
