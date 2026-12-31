# Academic site and full CV maintenance

- `website/` is the canonical public site. Run `python3 build.py` after every
  content change, including edits to profile, projects, students or teaching in
  `index.html`. This updates both the website and its full LaTeX CV/PDF.
- Publications and service use shared JSON. Additional CV-only academic history
  uses `data/cv-details.json`. Do not maintain a second publication list or copy
  old CV text over newer author-confirmed dates, roles or metadata.
- Keep HTML section IDs/structural classes used by `cv_builder.py`, or update the
  extractor and verify coverage when changing them.
- The public CV must include the complete academic content, including refereeing
  history from the original CV. Website service omits refereeing at the author's
  request. Include only professional contact details in public source/PDF;
  never include home address, personal email/phone or date of birth.
- Exclude standalone preprints from the CV, retaining them on the website. Put
  accepted conference papers in the conference list with acceptance indicated,
  without a separate accepted-papers section. CV manifest conference totals include
  accepted entries; accepted_papers is a subset count.
- The generated PDF is `cv/pedro-montealegre-cv.pdf`; its self-contained LaTeX
  source and source/PDF manifest are beside it. Publish all changed CV artifacts
  along with site changes to both authorized hosts. Follow the workspace's
  coordination/permission rules before any mutation or Git operation.
- Preserve sober styling, full journal names, arXiv links, author-provided PDF
  versions, grouped references, and the existing publication/EN–ES controls.
- Do not publish Python bytecode/cache directories or temporary TeX compilation
  files. Keep the generated PDF, TeX and manifest in the portable archive.
