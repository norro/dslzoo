# Restructuring plan - Robotics DSL Zoo

Status: DRAFT rev 4. Current deployment and GitHub settings checked 2026-10-24. On corlab: steps 1 and 2 done; steps 3 and 7 live in their minimal form (citation note and Actions deploy of the legacy site). On the fork only: the provenance document and historical corrections complete step 3; step 4, the first generator version (step 5) deployed by `pages.yml`, and the build test and entry-count guard of step 6. On the fork since 2026-12-14: steps 9a and 9b with provisional IRIs, and a separate candidates page. Not started: steps 5a, 8, 9c. Decision and revision history: [DECISIONS.md](../DECISIONS.md). This document lives only on the fork branch `ai/dslzoo-refresh` and is not meant to be landed on `main` or on corlab.

Audience: maintainers and co-authors of the Robotics DSL Zoo, and future contributors.

Next: review the [literature-update spike](DSL-UPDATE-SPIKE.md) and its
[protocol proposal](DSL-UPDATE-PROTOCOL-PROPOSAL.md), which remains unadopted.
The generator cutover to corlab waits for the survey co-authors' agreement and then the
maintainer's explicit go-ahead. The co-authors need a short explanation of
what has changed, why, and the proposed next steps before that decision.

Authors: Arne Nordmann, with Claude (AI assistant) as investigation and drafting aid.

## 1. Goal and scope

Make the Zoo maintainable again: a bibliography that contributors extend through pull requests, a site that is generated from it in CI, and a documented history. The Zoo is not mission-critical software. The generator runs offline and is never time-critical, so it may be lean and new, may produce different pages and a different structure than the old one, and needs no exhaustive tests.

Scientific rigor applies to two things only, and only to what lands on or is served from corlab (the repository the publications cite). The fork (`origin`) is a working copy, not a reference target, and needs none of it.

1. The references that publications cite and that still exist stay stable (table below).
2. The bibliography stays intact: its history, all publications in it, and their manual classification, made by hand following the process documented in JOSER 2016.

Everything else may change as long as both hold. A prominent notice explains that these references exist, that they stay stable, and why. It appears in the README, on every generated page and on a versions page. The legacy `gh-pages` content is frozen (hand-committed, ruleset-protected); corlab's Actions deploy adds the notice without changing that branch.

The fixed references, because a publication points at them:

| URL or reference | Where it appears | What must stay true |
|---|---|---|
| https://corlab.github.io/dslzoo/ | JOSER 2016 footnote 19; the READMEs | The root keeps answering with the current site |
| https://github.com/corlab/dslzoo/tree/query | JOSER 2016 footnotes 2 and 16 (Google Scholar query script) | Branch `query` keeps its name and content |
| Tag `joser16` (commit ddb3c76, 2016-04-14) | Existing marker of the JOSER-era bibliography | Never moved |
| `dslzoo.bib` at the repository root | Linked from contribute.html, raw use unknown; the data the surveys rest on | Stays at that path; entries, history and manual classification stay intact |

Page names, `#key` anchors and the 41 pages of the legacy site are not fixed (JOSER cites only the root; the legacy state stays pinned by tag `legacy-2020-05-08-site`, the Software Heritage snapshot and the Wayback captures). Open: whether `contribute.html` keeps its name, since the READMEs link to it.

History is never rewritten. The SIMPAR 2014 survey process was manual (no script); `query` is the JOSER 2016 candidate search. The SIMPAR 2014 chapter prints only the former address http://cor-lab.org/robotics-dsl-zoo (footnotes 6 and 8). That address no longer serves the Zoo, so SIMPAR has no working fixed citation URL. Verification details: DECISIONS.md, 2026-10-03.

## 2. Current state

- Both sites are served by GitHub Actions and answer HTTP 200 with the citation note. Corlab serves the legacy site plus the note; the fork serves the new Python generator's output. Corlab `master` and origin `main` are at `b584809`; `gh-pages` stays at `1bc823f`.
- The bibliography has 144 entries. The fork has the four syntax fixes and vocabulary typo corrections; corlab still has the original bibliography. Manual classification gaps remain (section 6).
- `generator/` uses pybtex, pylatexenc, Jinja2 and Markdown, installed with venv and pip. Its build checks the entry count. Six legacy pages are redirect stubs on the fork; restoration details are in [REMOVED-PAGES.md](REMOVED-PAGES.md).
- Corlab's two citation rulesets are active. The maintainer has admin access. Its default workflow token is still read-write; the deploy workflow declares read-only contents permissions and grants Pages write permissions only to the deploy job. Changing the default remains open in step 7.
- Preserved states and independent archives are listed in [STABLE-REFERENCES.md](STABLE-REFERENCES.md). The original investigation and plan revisions are recorded in DECISIONS.md and the changelog.

Survey data, URL history, custom fields and the publishing transition are
documented in [PROVENANCE.md](PROVENANCE.md). Historical changelog corrections
and their evidence are recorded in [DECISIONS.md](../DECISIONS.md).

## 3. Approach

1. Pragmatic over watertight: no byte-identical output, no exhaustive failure testing, no ceremony around hypothetical failures.
2. Keep the cited names, never rewrite history, keep a way back (the old `gh-pages` branch stays as it is).
3. Try on the fork first (its Pages site is live and configured like corlab; a rehearsal, not a reference target, so no rigor needed there), then corlab.
4. Every write to corlab needs the maintainer's explicit go-ahead; the assistant never edits git config and never posts messages for the maintainer.
5. The new generator is written from scratch directly in this repository, from public sources only (`dslzoo.bib` and the HTML of branch `gh-pages`); nothing from the private generator repository described in AGENTS.md is read or used.
6. Public documents carry no secrets, e-mail addresses, local paths or names of individuals attached to roles.
7. Rigor sits at three transitions to corlab: the Pages cutover (before and after, the root answers 200 with the Zoo), every bibliography commit that goes to corlab (entry-count guard, classification unchanged unless the maintainer decided otherwise), and the protected refs (`query`, `gh-pages`, `joser16*`, `legacy-*`), which are not touched.

## 4. Plan

| # | Step | Who and where | Effort (rough) |
|---|---|---|---|
| 1 | Backup and pins: a git bundle of all corlab refs including pull-request heads (the head of PR 12 exists only on GitHub), kept in one place outside the repository (the maintainer decided against a second copy); annotated tags on the fork for the key states: `legacy-2020-05-08-site` (1bc823f, last hand-generated site), `legacy-2020-05-08-bib` (3eba7a7, last bibliography state), `legacy-2015-12-22-query` (10d0659, tip of `query`), `joser16-site` (fd34a51, site state matching `joser16`); later the same tags on corlab. `joser16` is never moved. **Status: done 2026-10-03**, bundle restore-tested, tags identical on both remotes (DECISIONS.md). | Claude and maintainer, fork first, then corlab with go-ahead | 1 h |
| 2 | Optional guard on corlab: one repository ruleset that blocks deletion and force-push for `query`, `gh-pages`, `joser16*` and `legacy-*`, with no bypass list; any admin can switch it off. Try it on a throwaway repository first. **Status: done on corlab 2026-10-03**; throwaway trial skipped (no rulesets on private repositories without GitHub Pro). | Maintainer-approved, corlab | 0.5 h |
| 3 | Stability notice and documentation: README section "Stable references" (what is cited, that it stays stable, why: tags, rulesets, public archives); the text of the note shown on every page and of the versions page, handed to the generator (step 5); a short `docs/PROVENANCE.md` (URL generations, `query` = JOSER search, SIMPAR manual, tags, what is and is not preserved) and historical changelog corrections. **Status 2026-10-24:** note, versions page (`docs/STABLE-REFERENCES.md`) and README section live on corlab; provenance and historical corrections completed on the fork, not yet released to corlab. | Claude drafts, maintainer confirms governance files | 1 h |
| 4 | Bibliography hygiene as its own small commit: the four syntax fixes, `.gitattributes` for line endings, check that two parsers agree on all entries. **Status 2026-10-02:** done on the fork, not yet on corlab (open points before the cherry-pick: section 5, item 7). The vocabulary typos and the 25 entries without a phase are not part of this step; they belong to the lint in step 6. | Claude, fork | 1 h |
| 5 | New generator in Python (venv and pip with `generator/requirements.txt`, pybtex plus a guard that the entry count equals the parsed count, Jinja2). Lean and free: new or different pages and structure are fine, only the root must answer with the Zoo; page names and anchors of the legacy site are not fixed and the six 2015 leftover pages need not be carried over. The structure comes from the controlled vocabulary and the peculiarities of the old site are not requirements (DECISIONS.md). The old generator is read only for approach and goals. Written directly in this repository (plan A, 2026-10-03). Every page carries a note with the fixed citation addresses that links a versions page. **Status 2026-10-04:** first version in `generator/`, deployed to the fork by `pages.yml`; not on corlab, its release is the cutover of step 7 (DECISIONS.md). | Claude with maintainer review | 3 to 5 h |
| 5a | Deferred, not required. It touches the bibliography, whose history and classification are fixed by section 1: one file per entry would split the history of `dslzoo.bib`. Revisit only after the generator runs. Preferred form then: one file per entry in `bib/` (file name = key), with `dslzoo.bib` kept at the repository root as a generated aggregate, checked for sync in CI. | Maintainer decides if and when, Claude implements | 2 to 3 h, if ever |
| 6 | Minimal CI: the build succeeds and the entry-count guard holds (parsed entries = entries in the bibliography), so no publication is silently dropped. Everything else (required fields, vocabulary tokens, internal links, markup characters) is optional and runs as warnings, not as gates. **Status 2026-10-04:** build and guard are in `generator/build.py` and run in `pages.yml` on the fork; the warnings exist (40 at that date); not on corlab. | Claude | 0.5 h |
| 7 | CI deploy: one GitHub Actions workflow builds the site and publishes it with Pages (Pages source set to GitHub Actions); the `gh-pages` branch stays untouched as the way back (restore it by switching the Pages source back and triggering a legacy Pages build). Trial on the fork first, then corlab with go-ahead; set the default workflow token to read-only. Cutover check on corlab: before and after the switch the root answers 200 with the Zoo (after: with the stability notice); the way back is verified. **Status:** fork trial 2026-10-03 (byte-identical to `gh-pages`, marker file proves Actions served it, rollback verified: source back to `gh-pages` plus a manual legacy build). Since 2026-10-04 corlab is served by Actions (a copy of `gh-pages` plus the citation note, stand-in until the generator), checked before and after, way back documented (DECISIONS.md). | Claude, then maintainer flips the setting | 1 to 2 h |
| 8 | Contributor path: README and CONTRIBUTING updated, PR template. | Claude | 0.5 h |
| 9a | Semantic web layer: make all zoo information accessible for semantic web tooling and LLMs (step 9 is 9a to 9c). The generator additionally emits the bibliography and the controlled vocabulary as linked data, from the same build and without touching `dslzoo.bib`: JSON-LD (and Turtle) with one resource per entry, the classification axes as a SKOS concept scheme built from `vocabulary.toml`, a dataset description, and JSON-LD embedded in the generated pages for crawlers. Pages has no content negotiation, so the files sit at fixed paths. The data describes the current edition; the pinned states stay the citable ones (versions page). Open before the first release to corlab: the IRI scheme for entries and terms (host and pattern; minting identifiers creates a new stability duty, so derive them from the bibliography key and decide once) and the license (decision 4; publishing the data as a dataset wants one, and it needs the co-authors). **Status 2026-12-14:** on the fork ahead of the corlab cutover, IRIs derived from the base URL plus key or slug, base provisional (DECISIONS.md); IRI host and license still open for corlab. | Claude with maintainer review; maintainer decides the IRI scheme | 3 to 5 h |
| 9b | LLM-facing files: `llms.txt` at the site root (a proposed convention, not a standard; adoption by crawlers is unclear, so keep it cheap), plain Markdown or JSON views of entries and categories, `sitemap.xml` and `robots.txt` (the site has neither today). Links the data files of 9a. **Status 2026-12-14:** on the fork (`llms.txt`, `data/dslzoo.md`, `data/entries.json`, `sitemap.xml`, `robots.txt`). | Claude | 1 h |
| 9c | Candidate, not committed: MCP server for the zoo (search and filter entries by subdomain, phase and tool, return an entry as BibTeX or JSON-LD). Static Pages cannot host a server. Preferred form then: a small local (stdio) package that reads the published data files of 9a, with no hosting; a remote server needs a separate host and operation, which does not fit a not-mission-critical artifact. Decide after 9a and 9b, since it needs the dataset anyway. | Maintainer decides if and when, Claude implements | 3 to 5 h, if ever |

Planning estimate for steps 1 to 8, including completed work: roughly 6 to 9 hours of Claude work and 2 to 3 hours for the maintainer (reviews, go-aheads, one message to the co-author who ran the last regenerations, checks in a browser). These are rough estimates (plus or minus 50 percent). Steps 9a to 9c are not included.

Not part of the plan unless wanted later: byte-identical reproduction, fixed page names and anchors, three legacy views under `/versions/`, a rulesets-and-notice ceremony for every change, a Zenodo record or license track (needs the co-authors' agreement), renaming `master` on corlab, modernization beyond the new generator's own output.

## 5. Decisions needed

1. Decided, done 2026-10-03: tags and rulesets on corlab (steps 1 and 2).
2. Decided, trialled on the fork: Pages via Actions with `gh-pages` kept as fallback (step 7). The new-generator cutover to corlab remains pending the survey co-authors' agreement and the maintainer's explicit go-ahead.
3. Decided (rev 4, supersedes the plan A point that all 41 page names stay): only the references that publications cite stay fixed; page names and anchors are free. Open: does `contribute.html` keep its name?
4. Later, not now: license and citation file (CITATION.cff), which need the co-authors.
5. Deferred (rev 4): the bibliography split (step 5a).
6. Open: the citable state for SIMPAR 2014. The chapter prints only the dead former address (section 1), so the zoo has no pinned state from that time: the repository starts on 2014-11-26 and the bibliography was first committed on 2015-01-08, after the survey. The closest preserved states are the Internet Archive capture `20141009225401` of the former address and, in git, the first generated site of 2014-12-10 (commit 6ffcb65). Options: say exactly this in the notice and on the versions page (current text); additionally tag the first generated site on corlab as a new tag (needs the maintainer's go-ahead).
7. Open, due when the bibliography commits are cherry-picked to corlab: (a) keep or revert the new spelling of nine classification tokens changed on 2026-10-02 (`Error and Exeption Handling` to `Error and Exception Handling and Fault Tolerance` in eight entries, `Control of Handling and Events` to `Control and Handling of Events` in one; tag `legacy-2020-05-08-bib` keeps the original); reverting means the generator maps the old spellings; (b) whether the whitespace-only commit goes to corlab, with a `.git-blame-ignore-revs` entry to keep `git blame` useful.
8. Open (2026-10-04), for step 9a: the IRI scheme for entries and vocabulary terms (host and pattern), to be fixed before the first machine-readable release to corlab because published identifiers become a stability duty; and whether to publish the data before a license exists (item 4).

## 6. Risks and open items

- Pages semantics when switching the source (a short gap, extensionless URLs, custom 404) are measured on the fork before corlab. Rollback needs both a Pages source change to `gh-pages` and a manual legacy Pages build; a source change alone leaves the previous Actions artifact served. Trial results: DECISIONS.md, 2026-10-03.
- Silent BibTeX parser failures: covered by the entry-count guard and the syntax fixes.
- Markup characters inside entries would render raw: a lint warning (step 6, optional).
- Unverified: whether the old charts render in current browsers; organization-level policy beyond the repository settings.
- Rights (license, contributor consent, one image of unknown provenance) are unresolved and deliberately left out.
- Content gaps in `dslzoo.bib` that need the maintainer, not a mechanical fix (left as they are): 25 entries without `zoo-phases` (the old site silently left them off the phase pages); 6 entries with an empty `zoo-subdomains` and 1 without the field; 6 entries with lowercase subdomain tokens (`components`, `transformation`, `perception`, `robot-structure`, `manipulation-and-grasping`), of which only `components` has a page on the old site; free-text `zoo-formalism` values such as `CFG?`. Step 6 may report these as warnings.

## 7. Sources

- JOSER 2016: A Survey on Domain-Specific Modeling and Languages in Robotics, Journal of Software Engineering for Robotics 7(1), 75-99, DOI 10.6092/JOSER_2016_07_01_p75.
- SIMPAR 2014: A Survey on Domain-Specific Languages in Robotics, LNCS 8810, 195-206, DOI 10.1007/978-3-319-11900-7_17.
- Software Heritage snapshot of corlab/dslzoo (2024-06-27) and Wayback Machine captures of corlab.github.io/dslzoo (public archives).
- Repository history, the original read-only investigation of 2026-09-29 (recorded in CHANGELOG.md and DECISIONS.md), and GitHub settings and both live sites rechecked 2026-10-24 during documentation cleanup.
