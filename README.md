Robotics DSL Zoo - v0.10.0
==========================

This repository hosts the bibliography and site generator of the Robotics DSL
Zoo. The [live zoo](https://corlab.github.io/dslzoo/) currently serves the frozen
legacy site with a citation note. The [fork preview](https://norro.github.io/dslzoo/)
uses `generator/` to build the site from `dslzoo.bib`, plus a separate page for the
spike's candidate DSLs in `candidates.bib` (proposals, not Zoo entries), and the
bibliography as linked data (JSON-LD, Turtle with SKOS vocabulary), JSON, Markdown and
`llms.txt`, linked from the preview's [llms.txt](https://norro.github.io/dslzoo/llms.txt). Both deploy through GitHub
Actions; `gh-pages` keeps the legacy site as a fallback.

See [CHANGELOG.md](CHANGELOG.md) for release history and
[DECISIONS.md](DECISIONS.md) for the reasoning behind recent project changes.
Survey data and publishing history: [Provenance](docs/PROVENANCE.md).
The draft restructuring plan is in [docs/RESTRUCTURING-PLAN.md](docs/RESTRUCTURING-PLAN.md).
Exploratory additions and the JOSER cutoff: [Literature-update spike](docs/DSL-UPDATE-SPIKE.md).
Proposed search sources and revised eligibility: [Update protocol proposal](docs/DSL-UPDATE-PROTOCOL-PROPOSAL.md)
(draft, not adopted).

Stable references
-----------------

This is a **dynamic, live** Robotics DSL and model zoo, on `corlab` as well as on
its fork `norro/dslzoo`. **The citable truth for the SIMPAR 2014 and JOSER 2016
surveys lies on `corlab` in pinned states that do not change** (tags such as
`joser16`, the branch `query`). Where to find it, what stays stable and why:
[docs/STABLE-REFERENCES.md](docs/STABLE-REFERENCES.md).

How to contribute
-----------------

To contribute to the zoo, fork the repository, extend the dslzoo.bib file and
create a pull request. See also: http://corlab.github.io/dslzoo/contribute.html
