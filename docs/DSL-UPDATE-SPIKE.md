# Research spike - extending the Robotics DSL Zoo

Research date: 2026-10-25. Prepared by Codex at the maintainer's request.
Baseline: working branch at `067d394`, bibliography `dslzoo.bib` (144 entries),
and `generator/vocabulary.toml`. Exploratory selection and proposed
classifications, pending maintainer review. No entries have been added to the
bibliography and no deployment is part of this spike.

## Temporal boundary

**Accepted working cutoff for JOSER: 2016-03-10**, confirmed by the
maintainer on 2026-10-25. It denotes the last import of entries retained in
`joser16`, not a proven literature-search end date.

There are three different dates, rather than one universal cutoff:

| Record | Supported boundary | Evidence |
|---|---|---|
| JOSER survey | Publications through **2015** | Figure 7, journal p. 87, explicitly describes the 1980-2015 distribution. The paper appeared in July 2016. |
| Last curated legacy bibliography and site | Last updates **2020-05-08** | Bibliography `3eba7a7`, site `1bc823f`, preserved by `legacy-2020-05-08-bib` and `legacy-2020-05-08-site`. |
| Publication years in the current bibliography | Latest recorded year **2019** | The 144 entries have `year` values from 1984 to 2019; the final addition was `menghi2019Specification`. |

### Last additions included in `joser16`

Follow-up git investigation on 2026-10-25 identifies **2016-03-10 at
14:39:23 CET** as the last commit adding entries that are retained in the
tag: [`4559820`](https://github.com/corlab/dslzoo/commit/45598205e3be6aa2f8abe207f339e9e1a3d3b752),
"Updated bib source file based on JOSER survey query". This is a batch
import, not a uniquely identifiable last individual paper. Examples of
retained additions are `aertbelien2014etasl`, `abdellatif2012rigorous` and
`zhang2003control`. The bibliography grew from 38 to 136 entries; changed
keys and duplicate records prevent treating that as 98 distinct new works.

The only later bibliography commit included in the tag,
[`ddb3c76`](https://github.com/corlab/dslzoo/commit/ddb3c76a3b52538afaff6064d6812adf512232dd)
on **2016-04-14 at 13:08:43 CEST**, adds no entry keys. It removes four
duplicate records and corrects metadata, leaving 132 entries. The annotated
tag was created that day at **13:58:53 CEST**.

Thus **2016-03-10 is the evidenced last-import date** and **2016-04-14 is
the snapshot finalization date**. The maintainer selected the former as the
working cutoff. Neither proves the literature-search end date.
Publication-year coverage remains a separate claim.

The [JOSER article](https://d-nb.info/1225793025/34), sections 5 and 6 and
Figure 7, supports a publication-year boundary of 2015. I did not find an exact
last-search date. Submission on 2015-08-31 and revision on 2016-04-12 are
manuscript dates, not documented search dates. Likewise, the `query` branch's
last commit on 2015-12-22 does not establish when searches ran; the preserved
script does not set a publication-year limit.

The paper reports **137** selected publications. The pinned `joser16`
bibliography instead contains **132** entries, all with recorded years no
later than 2014. These are different records; their discrepancy remains
unresolved here. For example, `nordmann2015modeling` was added in `558c0da`
on 2016-04-14, after the tagged commit. The tag must stay unchanged.

The defensible description is: **the Zoo rests on a survey covering work
through 2015, followed by individual additions until May 2020, including
publications dated through 2019.** This does not establish complete coverage
of any of those years.

## Search and screening

This is a targeted eight-language feasibility spike, not a systematic survey
update or a representative sample. Searches followed named language projects,
their papers and related work, using author/institutional repositories,
publisher pages and project documentation. Sources were checked for a
robotics use case and concrete language constructs, examples or a metamodel.

The existing bibliography was checked against language names, identifying
authors, paper titles and available identifiers, with comparison to both
historical bibliography tags. None of the eight language contributions below
was identified in those files. A substring search for `RoboSC` does match
**Roboscoop**, an existing, different framework; it is not a duplicate.
PROMISE (`garcia2019high`) and Specification Patterns for Robotic Missions
(`menghi2019Specification`) are already present and were excluded.

JOSER used venue-based searches, EC1-EC3 and review by two authors (sections
5.1-5.2). This spike does not reproduce that search or review. A future
protocol would need additional venues for several candidates, including
PLDI, OOPSLA and the Intelligent Vehicles Symposium. Every classification
below is my inference, not an annotation endorsed by the language authors.

## Eight candidates and proposed classification

Names in the classification columns are exact terms from the current
`vocabulary.toml`. Multiple assignments are allowed. A blank A&P discipline
means no assignment to the Architectures and Programming subdomain is
proposed. Dates identify publication evidence, not proven first invention or
first software release dates.

Relative to the accepted 2016-03-10 cutoff, **RoboChart is the only candidate
with an identified earlier publication**: the project bibliography dates its
reference manual to February 2016. Its 2019 journal article is later work on
the same language. Treat RoboChart as an earlier missing contribution, not a
language first appearing after the cutoff. For the other seven candidates,
the earliest publication evidence identified in this spike postdates the
cutoff; this does not prove their development began afterward.

### Work available before the last legacy update, but missing from the Zoo

| Language and source | Contribution and language evidence | Subdomain | A&P discipline | Development phase |
|---|---|---|---|---|
| **RoboChart**, 2016 manual; 2019 journal article. [Project bibliography](https://robostar.cs.york.ac.uk/publications/); [Miyazawa et al., Software and Systems Modeling](https://eprints.whiterose.ac.uk/id/eprint/141624/), DOI `10.1007/s10270-018-00710-z`. | UML-like robot-controller models with state machines, timing, a component model and formal semantics; implemented in RoboTool. The manual is listed as February 2016. | Architectures and Programming | Control and Handling of Events; Concurrency; Security and Safety | Functional Design; Capability Building |
| **Scenic**, 2018 preprint; PLDI 2019. [Fremont et al., paper](https://people.ucsc.edu/~dfremont/papers/PLDI19.pdf), DOI `10.1145/3314221.3314633`; [2018 preprint](https://arxiv.org/abs/1809.09310). | Probabilistic scenario DSL describing spatial configurations and constraints; language syntax and semantics, with a perception-system case study. | Sensing and Estimation | - | Scenario Building; Capability Building; System Benchmarking |
| **GeoScenario**, IV 2019. [Queiroz et al., institutional record](https://uwaterloo.ca/waterloo-intelligent-systems-engineering-lab/references/geoscenario-open-dsl-autonomous-driving-scenario); [language specification](https://geoscenario.readthedocs.io/). | XML/OSM-based description of autonomous-driving test scenarios, including traffic participants and execution information; specification and examples available. | Motion Planning | - | Scenario Building; System Benchmarking |

Scenic and GeoScenario are **scope-review candidates**: their autonomous-driving
applications overlap robotics, but they describe environments and tests
rather than robot-controller implementation. The proposed Motion Planning
assignment for GeoScenario concerns testing an autonomy stack in navigation
scenarios, not implementation of a motion planner. Scenic's Capability
Building assignment follows the existing phase definition's inclusion of
training data. These interpretations need maintainer review.

### Work with publication evidence after the last legacy update

| Language and source | Contribution and language evidence | Subdomain | A&P discipline | Development phase |
|---|---|---|---|---|
| **RoboArch**, 2022. [Barnett et al., Frontiers in Robotics and AI](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2022.991637/full), DOI `10.3389/frobt.2022.991637`. | Layered robotics architectures and architectural patterns; metamodel, examples and transformation into RoboChart model sketches. Published 2022-10-28. | Architectures and Programming | Architectural Structures and Viewpoints; Architectural Styles; Design Patterns | Functional Design; Capability Building |
| **AMon**, online 2022; journal issue 2023. [Vierhauser et al., Journal of Systems and Software](https://research.chalmers.se/publication/532511/file/532511_Fulltext.pdf), DOI `10.1016/j.jss.2022.111507`. | Adaptive runtime-monitoring rules; concrete examples, Xtext/Xtend implementation and code generation. Evaluated on TurtleBot robots and UAVs. Online 2022-09-22. | Architectures and Programming | Control and Handling of Events; Error and Exception Handling and Fault Tolerance | Capability Building; Product Maintenance |
| **RoboSC**, 2022 thesis; ICRA 2023 paper. [Wesselink et al., institutional record](https://research.tue.nl/nl/publications/robosc-a-domain-specific-language-for-supervisory-controller-synt/), DOI `10.1109/ICRA48891.2023.10161436`; [language and examples](https://github.com/bartwesselink/robosc); [2022 thesis](https://research.tue.nl/files/293023065/Wesselink_B.pdf). | DSL for supervisory-controller synthesis with ROS/ROS2 concepts, a documented Xtext grammar and generation of integration artifacts. | Architectures and Programming | Control and Handling of Events; Security and Safety | Functional Design; Capability Building; System Deployment |
| **KiloBot**, 2024 preprint. [Gao et al., paper](https://arxiv.org/html/2409.03439v1); [publication record](https://arxiv.org/abs/2409.03439), identifier `arXiv:2409.03439`. | Graphical control-flow DSL for perception-guided industrial manipulation, with task-and-motion-planning primitives, routines and an interpreter. Public preprint submitted 2024-09-05; peer-reviewed publication status not established in this spike. | Motion Planning; Architectures and Programming | Control and Handling of Events; Interaction and Presentation | Capability Building; Product Deployment |
| **ROSpec**, OOPSLA 2025. [Canelas et al., paper](https://pcanelas.com/assets/papers/2025-paper-rospec.pdf), DOI `10.1145/3763169`; [language documentation](https://rospec.pcanelas.com/). | ROS component and integration specifications, with grammar and type rules for detecting configuration and connection errors. Published in PACMPL 9, OOPSLA2, October 2025. | Architectures and Programming | Architectural Structures and Viewpoints; Distribution of Components | Capability Building; System Deployment |

RoboArch and RoboChart belong to the same research family, but describe
different concerns. They should not be counted as two independent tool
ecosystems. AMon is a CPS language with concrete robotics evaluations, so its
inclusion rests on those cases. KiloBot's publication date does not date the
beginning of its reported industrial use, and the deployment claims were not
independently verified. ROSpec's classification concerns static component
integration, not runtime robot behavior.

## Outcome and limits

The existing vocabulary can express a first classification of all eight
candidates without adding terms. The sample exposes plausible additions in
formal controller design, architectural patterns, runtime monitoring,
configuration verification, scenario generation and industrial manipulation.
It supports the usefulness of updating the Zoo; it does not measure the size
or distribution of the missing literature.

The five rows in the second table provide publication evidence from 2022-2025.
The three rows in the first table show that checking only publications after
2020 would miss relevant earlier contributions. A future survey update could
therefore search **2016 onward with 2015 as an overlap year**, deduplicate
against the existing Zoo, reconcile the survey/tag discrepancy, record search
dates and venues, and review classifications before import.
That is a proposal, not an adopted search protocol.

The research left `dslzoo.bib`, its classifications, the generator, historical
refs and both deployments unchanged. Before any import, the open reviews are
the autonomous-driving scope, the treatment of preprints, and confirmation of
the proposed classifications. No claim of completeness through 2026 follows
from this spike.

## Reproducing the local evidence

Entry counts, years and identities were checked from top-level BibTeX entry
headers and `year` fields in the working copy and via:

```sh
git show joser16:dslzoo.bib
git show legacy-2020-05-08-bib:dslzoo.bib
git log --format='%h %as %s' -- dslzoo.bib
git show origin/query:query.py
git show origin/query:src/icinput
```

Results: 132 entries in `joser16`; 144 in the legacy bibliography and current
working copy. Current and legacy entry-key sets are identical after trimming
header whitespace. Classification terms were checked against the vocabulary.
These checks do not resolve the survey/tag count discrepancy or independently
validate the original annotations.
