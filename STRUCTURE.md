# Structure

One folder per instrument, by type and year; one file per section.

| Folder | What | Path | Example |
| --- | --- | --- | --- |
| `constitution/` | The Constitution of Mauritius (GN 54 of 1968) | `constitution/s-<n>.md`, `sch-<nn>.md` | `constitution/s-015.md` |
| `acts/` | Acts of Parliament, Ordinances and the codes | `acts/<year>/<number>-<slug>/` | `acts/2001/15-companies-act/s-001.md` |
| `government-notices/` | Subsidiary legislation published as Government Notices (regulations, rules, orders) | `government-notices/<year>/<GN number>-<slug>/` | `government-notices/2026/177-road-traffic-prescribed-forms-regulations-2026/r-001.md` |
| `proclamations/` | Proclamations (commencement of Acts, Parliament, office of President) | `proclamations/<year>/<number>-<slug>/` | `proclamations/2026/12-to-fix-the-date-of-the-coming-into-operation-of/p-001.md` |
| `data/`, `tools/` | Tables and the tools that read them | | |

- `<year>` is the year of the instrument's number (Act No. 15 of 2001 -> `acts/2001/`). Older laws the Revised Laws cite
  by chapter keep that: the Criminal Code, Cap 195 of 1838, is `acts/1838/cap-195-criminal-code/`; the Code Civil
  Mauricien (Decaen's decree of 1808) is `acts/1808/code-civil-mauricien/`; the Code de Commerce is
  `acts/1809/208-code-de-commerce/`.
- `<slug>` is the short title in lower case, ASCII, hyphens.
- Files: `s-001.md` section 1, `s-039-a.md` section 39A; codes `art-0001.md` (article 1); regulations `r-001.md`;
  other numbered paragraphs `p-001.md`; schedules `sch-01.md`. When a text could not be cut into sections it is one
  file, `text.md`. Each folder has a `README.md` with the title and every version: day, kind and source.
- No folder holds more than 1,000 entries: a text with more than 900 units keeps them in subfolders by the thousand (`acts/1808/code-civil-mauricien/art-1000-1999/art-1382.md`); the largest year of government notices holds about 450.

## Commits

One commit per version, dated 12:00 Indian/Mauritius on the day it took effect (`In-force:` trailer):

- as published in the Government Gazette: the Gazette date printed on the instrument (Constitution s. 46(4)); a later
  commencement the text states is quoted in `In-force-evidence:`;
- Revised Laws consolidation: the latest "w.e.f." (with effect from) date its amendment notes state; with no
  amendment notes, the enactment date in its heading.

Days before 1970 are committed at 1970-01-01 00:00 UTC with the real day at the start of the subject and in
`In-force:`. The author is the instrument (`Act No. 18 of 2026 <act-2026-18@supremecourt.govmu.org.invalid>`) or,
for a consolidation, the Attorney General's Office.
