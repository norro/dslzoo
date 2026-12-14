# Changelog

All notable changes to the Robotics DSL Zoo bib source are documented here.
Versioning follows [semver](https://semver.org/).

> **Note on 0.1.0-0.8.0:** the project never used version numbers before this
> file existed. Those entries are reconstructed retroactively from git history
> (`git log`) on 2026-09-28, grouped by the date each change actually landed on
> `master`. They approximate the real history but are not authoritative
> releases - see [DECISIONS.md](DECISIONS.md).

## [Unreleased]

## [0.10.0] - 2026-12-14

### Added
- Fork preview: the eight spike candidates in `candidates.bib` on their own
  marked "Candidates" page, with status under the original and the draft
  protocol. Not part of `dslzoo.bib`, the other pages or any count.
- Fork preview, plan steps 9a and 9b: the bibliography as linked data
  (`data/dslzoo.jsonld`, `data/dslzoo.ttl`; schema.org entries, SKOS concept
  schemes for the classification), plain `data/entries.json` and
  `data/dslzoo.md`, dataset JSON-LD embedded in the home page, `llms.txt`,
  `sitemap.xml` and `robots.txt`. IRIs are provisional (fork base URL).
- Criterion-level assessment of the eight spike publications: seven fail both
  original venue-based inclusion routes; RoboSC is the sole eligible main
  publication in the current assessment, pending independent second review.
- Draft update protocol comparing broader search sources and venue-independent
  eligibility, with separate main and provisional collections. No revised
  protocol is adopted and no bibliography entries are imported.

### Changed
- Project instructions moved from `CLAUDE.md` to canonical `AGENTS.md`.
- README and roadmap link the protocol proposal as a draft for review.

## [0.9.3] - 2026-10-25

### Added
- Literature-update spike: evidence for the survey and legacy-site temporal
  boundaries, eight missing DSL candidates and proposed Zoo classifications.
- Accepted working JOSER cutoff of 2016-03-10, based on the last import of
  entries retained in `joser16`; RoboChart's February 2016 manual places it
  before this cutoff. The precise literature-search end date remains unknown.

### Changed
- Generator cutover to corlab waits for survey co-author agreement before
  the maintainer's explicit go-ahead.

## [0.9.2] - 2026-10-24

### Added
- `docs/PROVENANCE.md`: survey data and URL history, the JOSER candidate
  search, preserved states and the replacement of the publishing tools.

### Fixed
- Historical entries distinguish the original generator's absence from the
  public repository, PR #9's 2018 merge, seven PR merges plus the manual
  application of PR #12 in September 2019, and the actual custom-field names
  and introduction dates. Verified against git history on 2026-10-24.

## [0.9.1] - 2026-10-24

### Fixed
- README distinguishes the generated fork preview from corlab's legacy site
  with its citation note; both deploy through GitHub Actions.
- Plan reflects the current deployment and active citation rulesets; corlab's
  default workflow token still has write permissions. Live sites and GitHub
  configuration checked during cleanup.
- Rollback instructions in the plan and workflow comment include the manual
  legacy Pages build required after switching the source to `gh-pages`.

### Changed
- Plan revision history and legacy-page origins consolidated in DECISIONS.md;
  current-state documentation condensed without changing project rules.
- Removed-page guide identifies the redirect map as the implemented
  configuration rather than a proposal.

## [0.9.0] - 2026-10-16

### Added
- Citation tags `joser16-site`, `legacy-2015-12-22-query`,
  `legacy-2020-05-08-bib` and `legacy-2020-05-08-site` pushed to `corlab`
  (step 1 of the plan complete). Identical tag objects on both remotes; no
  branch on `corlab` changed. `v0.8.2` stays on the fork.
- Two repository rulesets on `corlab` (step 2 of the plan, no bypass list):
  `protect-cited-branches` blocks deletion and force-push for `query` and
  `gh-pages`; `protect-cited-tags` blocks deletion, force-push and update for
  `joser16*` and `legacy-*`. Read back via the API; enforcement not probed
  destructively.
- `.github/workflows/pages.yml` and `.github/citation-note.py`: publish the
  site through GitHub Actions, a copy of `gh-pages` with the citation note
  added (stand-in until the generator exists). Trialled on the fork on
  2026-10-03; live on `corlab` since 2026-10-04, checked before and after (see
  DECISIONS.md).
- `docs/STABLE-REFERENCES.md` (source text of the versions page) and the README
  section "Stable references" (step 3 of the plan): the zoo is live and dynamic
  on `corlab` and on the fork; the citable truth for the SIMPAR 2014 and JOSER
  2016 surveys lies on `corlab` in pinned states; where to find them, what
  stays stable and why. Shown as a framed note above the navigation on every
  page and as `versions.html`; live on `corlab` since 2026-10-04.

### Changed
- Plan rev 4 (`docs/RESTRUCTURING-PLAN.md`): scientific rigor re-scoped to
  `corlab` and the references the publications cite; page names and anchors of
  the legacy site no longer fixed; stability notice added; step 5a deferred,
  step 6 reduced to a build test and entry-count guard (DECISIONS.md,
  CLAUDE.md).
- Never-move rule for the citation tags scoped to `corlab` (CLAUDE.md,
  DECISIONS.md). The three `legacy-*` tags were re-created on the fork with
  the same targets and a message without the fork-only plan pointer, ahead of
  their push to `corlab`.
- `generator/`: the new site generator (plan step 5, first version). `build.py`
  builds the site from `dslzoo.bib`, `docs/STABLE-REFERENCES.md` and the
  vocabulary in `vocabulary.toml`; it fails if the parsed entry count differs
  from the file. New look without Bootstrap, jQuery, d3 or Google Charts;
  sortable and filterable index; six removed legacy pages become redirect
  stubs (`redirects.toml`). Deployed to the fork on every push to
  `ai/dslzoo-refresh`; not released to `corlab` (DECISIONS.md).
- `docs/REMOVED-PAGES.md`: the six legacy pages the generator does not build
  (what they were, where the originals are, how to restore one).
- `.gitignore` for `.venv/` and `site/`.
- Plan step 5 changed to plan A: the new generator is written directly in this
  repository from public sources instead of in a private repository first;
  the peculiarities of the old site are not requirements of the generator
  (DECISIONS.md).
- `.github/workflows/pages.yml` builds with the generator instead of copying
  `gh-pages` and adding the note; the fork deploys on pushes to
  `ai/dslzoo-refresh`. Not for `corlab` before the cutover (DECISIONS.md).
- SIMPAR 2014 verified to print only the former address
  `http://cor-lab.org/robotics-dsl-zoo` (dead); plan statements corrected.
- Docs cleanup (DECISIONS.md, 2026-10-16): `CLAUDE.md` corrected (citation
  addresses, `query` is the JOSER 2016 search, SIMPAR 2014 a hand-maintained
  list; branch and generator sections match the current state) and densified;
  plan status lines and progress log condensed, generator stack corrected to
  venv and pip; README sentence on how the site is published.

### Removed
- `.github/citation-note.py`: the generator renders the note and the versions
  page itself.

## [0.8.2] - 2026-10-02

### Added
- `CLAUDE.md` documenting remote/branch conventions for future sessions.
- `docs/RESTRUCTURING-PLAN.md`: draft lean restructuring plan (rev 3, eight
  steps) from a read-only investigation: fixed citation names, backup and
  tags, provenance docs, bibliography hygiene, a new Python generator, CI
  deploy via Pages.
- Annotated tags on the fork pinning the cited states (step 1 of the plan):
  `legacy-2020-05-08-site`, `legacy-2020-05-08-bib`, `legacy-2015-12-22-query`,
  `joser16-site`. corlab is untouched; `joser16` is unchanged.
- `.gitattributes` (`* text=auto eol=lf`) to keep line endings consistent; the
  index was already LF, so no blob changes.

### Fixed
- `dslzoo.bib`, four syntax defects (step 4 of the plan): missing comma after
  `year` in `Araiza-Illan2016` and after `url` in `Ciccozzi2016Adopting`;
  duplicate `booktitle` in `hochgeschwender2014declarative` (identical value,
  second copy removed); duplicate `keywords` in `Detzner2019Novel` (merged into
  one field). Before: pybtex aborted on the file, bibtexparser silently read
  142 of 144 entries. After: both read all 144 and agree on every field.
- `dslzoo.bib`, vocabulary: `zoo-ap-subdomains` tokens "Error and Exeption
  Handling" (8 entries) and "Control of Handling and Events" (1 entry) now use
  the canonical names "Error and Exception Handling and Fault Tolerance" and
  "Control and Handling of Events". The old site silently left these 9 entries
  off those pages.

### Changed
- `dslzoo.bib` normalised: one blank line between entries, 2-space indent,
  `name = value` spacing, no trailing whitespace, LF, `, ` between vocabulary
  tokens; entry types and field names lower-case; every entry ends its last
  field with a comma. No content change beyond the vocabulary fix above
  (verified with two parsers). The whitespace-only part is its own commit, so
  `git blame --ignore-rev` can skip it.
- Splitting `dslzoo.bib` is on the roadmap as step 5a of the plan.
- Machine-readable and LLM access (semantic web layer, `llms.txt`, possibly an
  MCP server) is on the roadmap as step 9 of the plan; not started.
- `master` renamed to `main`.
- Restructuring plan approved: consolidate bib source, generator, and docs
  into `main`; stop committing generated HTML; build and deploy to
  `gh-pages` via CI instead. Documented as an explicit tooling-generation
  break (2014-2020 vs. 2026) rather than a silent rewrite, since this repo
  is a citable academic artifact - see `DECISIONS.md` and the upcoming
  `PROVENANCE.md`.
- Scope widened from "Arne's own fork" to `corlab/dslzoo` directly, the repo
  the two associated publications actually cite - confirmed admin access.

## [0.8.1] - 2026-09-28

### Changed
- Reactivated the project: fast-forwarded `norro/dslzoo` (this fork) to match
  upstream `corlab/dslzoo` (was 39 commits behind on `master`, 9 on
  `gh-pages`, no unique fork commits).
- Established a feature-branch workflow (`ai/dslzoo-refresh`); `master` stays
  untouched until changes are reviewed and cherry-picked.
- Added this changelog, `DECISIONS.md`, and a versioned README header.

### Known issues
- The original site generator (bib -> HTML) was not committed to the public
  repository. At this point, the repository held the bibliography and the
  generated HTML in `gh-pages`, but no tooling to regenerate the site.

## [0.8.0] - 2020-05-08

### Added
- Specification Patterns for Robotic Missions reference (Claudio Menghi, PR #20).

### Fixed
- URL on the `menghi2019Specification` entry.

## [0.7.0] - 2020-04-06

### Added
- New bibliography entry (Sergio Garcia Gonzalo, PR #19).

### Fixed
- Typos in bib entries.

## [0.6.1] - 2019-12-04

### Added
- Detzner 2019 "Novel..." entry.

## [0.6.0] - 2019-09-15

### Added
- Seven community pull requests merged in one backlog-clearing pass, most of
  which had been open since late 2018:
  - HRI-testing entry (emassey2)
  - Model-driven code-generator-composition entry (Zahid)
  - Model-based-framework entries (Khoi)
  - Saglietti & Meitner entry, plus website/tool field cleanup (Minh Nguyen)
  - A journal entry (kerikon)
  - Gritzner & Greenyer 2018 entry, plus a syntax fix (Debaraj Barua)
  - Civilian multi-robot mission entry (PR #14)
- PR #12 applied manually in `f541d21` (the commit message records that the
  PR was broken).

### Changed
- Naming-convention cleanup across bib keys (xwavex).

## [0.5.0] - 2019-03-21

### Added
- CoBlox entry (davidcshepherd, PR #17). PR #9 had already added the language
  and code generator composition entry on 2018-11-06 (`aee72e4`).

## [0.4.0] - 2016-04-14

### Changed
- Bibliography refreshed against the JOSER "Survey on Domain-Specific
  Languages in Robotics" query results.
- Custom fields `zoo-ap-subdomains`, `zoo-phases` and `zoo-formalism`
  introduced in that refresh (`4559820`, 2016-03-10).
- ICRA 2015 entry added.
- Title formatting cleanup (subscript/superscript issues).

## [0.3.2] - 2015-09-11

### Added
- LRP publication (Johan Fabry).

### Fixed
- A BibTeX entry error.

## [0.3.1] - 2015-05-13

### Added
- SIMPAR 2014 "Structured Design and Development of DSLs in Robotics" paper
  (Sebastian Wrede, PR #5).

## [0.3.0] - 2015-03-12

### Added
- IROS 2013 deployment-DSL entry, DSLRob paper details, RPSL/SIMPAR paper
  (nicoh, PRs #3-#4).

## [0.2.1] - 2015-01-14

### Added
- Custom zoo-specific BibTeX fields `zoo-subdomains`, `zoo-tool`,
  `zoo-website` and `zoo-download` (`22fa8ab`, 2015-01-14).
- First community entry (Lotz et al. 2014).

### Changed
- Cleanup: use `keywords` field instead of `mendeley-tags`.

## [0.2.0] - 2015-01-08

### Added
- Initial `dslzoo.bib` source file.

## [0.1.0] - 2014-11-26

### Added
- Initial repository scaffold and dummy landing page (swrede, Arne Nordmann).
