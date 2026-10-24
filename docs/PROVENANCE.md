# Provenance - Robotics DSL Zoo

This document distinguishes the survey data, the preserved website output and
the replacement publishing tools. It is based on the public repository history
and the citation findings recorded in [DECISIONS.md](../DECISIONS.md), checked
on 2026-10-24. For citation links and preservation commitments, see
[Versions and citing](STABLE-REFERENCES.md).

## Survey data and addresses

The SIMPAR 2014 survey used a hand-maintained literature list. Its chapter
prints `http://cor-lab.org/robotics-dsl-zoo` in footnotes 6 and 8; that address
no longer serves the Zoo. The repository starts on 2014-11-26, its first
generated site is commit `6ffcb65` of 2014-12-10, and `dslzoo.bib` was first
committed in `7188b49` on 2015-01-08. These git states postdate the survey
and do not constitute a pinned SIMPAR dataset. The closest preserved website
state from that period is the
[Internet Archive capture of 2014-10-09](https://web.archive.org/web/20141009225401/http://cor-lab.org/robotics-dsl-zoo).

The JOSER 2016 survey cites `https://corlab.github.io/dslzoo/` in footnote 19
and the repository's `query` branch in footnotes 2 and 16. That branch holds
the Python 2 Google Scholar candidate-search script used for JOSER, not the
SIMPAR literature-selection process. Candidate search and manual
classification are separate: the bibliography records the maintainers'
classification of publications, not an automatically inferred classification.

The bibliography uses seven custom fields: `zoo-subdomains`,
`zoo-ap-subdomains`, `zoo-phases`, `zoo-formalism`, `zoo-tool`, `zoo-website`
and `zoo-download`. Commit `22fa8ab` (2015-01-14) introduced `zoo-subdomains`,
`zoo-tool`, `zoo-website` and `zoo-download`; `4559820` (2016-03-10) added
the other three when updating the bibliography from the JOSER survey.

## Publishing tools and the 2026 transition

From 2014 to 2020, the bibliography was maintained by hand and the website
was generated separately, with the resulting HTML committed to `gh-pages`.
The original generator was not committed to the public repository; the HTML
preserves its output, not a reproducible build with the original tools.

Modernization started on 2026-09-28. The replacement Python generator in
`generator/` reads the bibliography, the controlled vocabulary in
`generator/vocabulary.toml` and the citation text in
`docs/STABLE-REFERENCES.md`. GitHub Actions builds and publishes its output
without committing generated HTML. This changes publishing, not the
literature-search methodology: it does not rerun the surveys, add papers or
fill classification gaps automatically.

As documented on 2026-10-24, the fork serves this replacement generator's
output. Corlab still serves the legacy `gh-pages` output with an added
citation note and versions page, deployed through Actions. The new generator
has not been released to corlab.

The replacement is not a byte-identical reconstruction. It counts distinct
entries rather than page appearances in its charts and exposes unassigned
entries instead of silently omitting them from grouped views. Six legacy
pages are redirect stubs; their content and restoration details are in
[Removed legacy pages](REMOVED-PAGES.md). The bibliography still has 144
entries. The fork's syntax, whitespace and vocabulary-spelling corrections
are recorded separately in [CHANGELOG.md](../CHANGELOG.md), version 0.8.2;
they are not part of corlab's bibliography yet.

## Preserved states and limits

| Record | Preserved reference on corlab |
|---|---|
| JOSER-era bibliography, 132 entries | `joser16` (`ddb3c76`) |
| Site state corresponding to that bibliography | `joser16-site` (`fd34a51`) |
| JOSER candidate-search script | `query`, also pinned by `legacy-2015-12-22-query` (`10d0659`) |
| Last bibliography before modernization, 144 entries | `legacy-2020-05-08-bib` (`3eba7a7`) |
| Last legacy site output | `legacy-2020-05-08-site` (`1bc823f`) |

The bibliography and website have separate histories and pins. A website
snapshot is not the bibliography source, and the live site is not a fixed
survey edition. Git history preserves later contributions as well as the
survey-era states. Independent copies include the Software Heritage snapshot
of 2024-06-27 and Internet Archive captures, as described in
[Versions and citing](STABLE-REFERENCES.md).

The preserved records do not recover the original generator's build
environment or establish an exact SIMPAR 2014 bibliography. They also do not
resolve existing missing classifications or establish that the current
bibliography is an exhaustive or newly validated survey.
