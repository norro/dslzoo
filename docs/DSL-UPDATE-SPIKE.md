# Research spike - extending the Robotics DSL Zoo

Research date: 2026-10-25. Prepared by Codex at the maintainer's request.
Baseline: working branch at `067d394`, bibliography `dslzoo.bib` (144 entries),
and `generator/vocabulary.toml`. Exploratory selection and proposed
classifications, pending maintainer review. No entries have been added to the
bibliography and no deployment is part of this spike.

## Screening result: 7 of 8 excluded under the original protocol

**Seven of the eight main publications fail both original inclusion routes
(IC1 and IC2) and are therefore excluded under the original protocol.**
RoboSC (ICRA 2023) is the sole eligible main publication in this assessment.
Six excluded papers were published in venues absent from both lists;
KiloBot was identified only as an arXiv preprint without a qualifying venue
publication. The supporting manuals, preprint versions and thesis are not
additional items in this denominator.

This is exclusion for failure of inclusion criteria, not a finding that seven
papers fail EC1-EC3 or lack scientific merit. The targeted sample does not
estimate the original protocol's recall or an exclusion rate for the wider
literature. Full criterion-level evidence and remaining scope/access questions
appear below. The requested [proposal for search sources and revised
criteria](DSL-UPDATE-PROTOCOL-PROPOSAL.md) is a draft for review, not an adopted
protocol or a retrospective change to the JOSER survey.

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
5.1-5.2). This spike does not reproduce that search or review. Only the
RoboSC ICRA article meets an original inclusion route; the other seven main
publications require an explicitly expanded search scope. The criterion-level
assessment below distinguishes this venue restriction from content relevance.
Every classification below is my inference, not an annotation endorsed by
the language authors.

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

## Assessment against the original selection criteria

Assessment date: 2026-10-25. These are single-reviewer assessments of the
eight main publications, with supporting documents assessed separately.
Passing content screening does not establish eligibility under the original
search protocol.

### Meaning and logic of the criteria

The [JOSER survey, section 5.1, journal pp. 81-82](https://d-nb.info/1225793025/34)
defines two **alternative** inclusion routes, not two cumulative requirements:

| Criterion | Operational meaning |
|---|---|
| IC1 | Publication in IROS, ICRA, SIMPAR, RSS, JOSER, TRO, AURO, RAS, JFR, SDIR or DSLRob, plus a full-text match for a listed language/model-driven-engineering search term. |
| IC2 | Publication in CG, GPCE, MODELS, MODELSWARD or ICSE, plus a full-text match for a robotics search term. |
| EC1 | Exclude material unavailable online in article form; slides alone and books do not qualify. |
| EC2 | Exclude work without a DSL/metamodel meeting the survey's definition and documented through a grammar, formal specification or example. |
| EC3 | Exclude languages without support for an aspect of the robotics domain. |

The resulting eligibility condition is `(IC1 OR IC2) AND NOT EC1 AND NOT EC2
AND NOT EC3`. The date boundary is a separate issue. A relevant robotics DSL
does not meet IC1 merely because it concerns robotics, or IC2 merely because
it is a language-engineering contribution. A shared publisher also does not
make two venues equivalent. The original EC1 does not explicitly require peer
review; treatment of preprints, reports and theses needs to be distinguished
from the venue restriction.

### Inclusion routes for each main publication

| Main publication | IC1 | IC2 | Reason |
|---|---|---|---|
| RoboChart, Software and Systems Modeling, 2019 | No | No | SoSyM appears in neither venue list. Its robotics and DSL content does not remove that restriction. SoSyM is not the MODELS conference. |
| Scenic, PLDI, 2019 | No | No | PLDI appears in neither list, despite the paper's explicit DSL and robotics terminology. |
| GeoScenario, Intelligent Vehicles Symposium, 2019 | No | No | IV appears in neither list. It is a different IEEE conference from ICRA and IROS. |
| RoboArch, Frontiers in Robotics and AI, 2022 | No | No | Frontiers in Robotics and AI appears in neither list. |
| AMon, Journal of Systems and Software, online 2022/issue 2023 | No | No | JSS appears in neither list. A software-engineering journal is not automatically an IC2 venue. |
| RoboSC, ICRA, 2023 | Yes | No | ICRA is an IC1 venue, and the full article uses `domain-specific language` in its title and abstract. ICRA is not an IC2 venue. |
| KiloBot, arXiv preprint, 2024 | No | No | The identified record is an arXiv preprint, with no established publication in an IC1 or IC2 venue. |
| ROSpec, PACMPL/OOPSLA2, 2025 | No | No | OOPSLA/PACMPL appears in neither list. |

The linked primary sources in the assessments below establish these
publication identities. These are eligibility judgments, not claims that
the original Google Scholar queries were rerun or would still retrieve the
same results today.

### RoboChart - 2019 journal article

Evidence: [published article](https://eprints.whiterose.ac.uk/id/eprint/141624/1/Miyazawa2019_Article_RoboChartModellingAndVerificat.pdf),
especially sections 3-6.

- **IC1:** Not met: SoSyM is outside the original robotics venue list.
- **IC2:** Not met: SoSyM is outside the original software venue list.
- **EC1 does not apply:** The complete published journal article is available
  through the University of York's repository.
- **EC2 does not apply:** Section 3 supplies a robot-specific metamodel,
  well-formedness conditions and examples; sections 4 and 6 define semantics.
  RoboTool supplies implementation support. This is a defined modelling
  language, not just unrestricted use of UML.
- **EC3 does not apply:** Robotic platforms, controllers, communicating state
  machines and timing model robot control software. Section 5 includes robot
  case studies, including a chemical detector and a transporter.

**Assessment:** Content-screening candidate requiring an expanded venue scope.
The earlier reference manual is separate evidence, assessed below.

### Scenic - PLDI 2019 article

Evidence: [full paper](https://people.ucsc.edu/~dfremont/papers/PLDI19.pdf),
especially sections 4-7 and Figure 5.

- **IC1:** Not met: PLDI is absent from the robotics venue list.
- **IC2:** Not met: PLDI is absent from the software venue list.
- **EC1 does not apply:** A complete conference paper is available on an
  author's university website.
- **EC2 does not apply:** Figure 5 provides a grammar; the paper defines
  spatial specifiers, probability distributions, constraints, semantics and
  sampling, with concrete programs.
- **EC3 is defensibly not triggered if perception testing is in scope:**
  The case study generates road scenes for training and testing a vehicle
  detector. This supports Sensing and Estimation through controlled perception
  inputs. It is a concrete application, although not a complete robot or
  controller evaluation.

**Assessment:** Requires expanded venue scope and confirmation that this
perception-training/testing application falls within the intended robotics
scope. The evidence does not justify an unconditional EC3 pass.

### GeoScenario - IV 2019 article

Evidence: [author-hosted article](https://www.cse.chalmers.se/~bergert/paper/2019-iv-geoscenario.pdf),
[institutional publication record](https://uwaterloo.ca/waterloo-intelligent-systems-engineering-lab/references/geoscenario-open-dsl-autonomous-driving-scenario)
and [language documentation with the IV citation](https://geoscenario.readthedocs.io/).

- **IC1:** Not met: IV is absent from the robotics venue list.
- **IC2:** Not met: IV is absent from the software venue list.
- **EC1 remains unconfirmed in this check:** The search index exposes article
  text from an author-hosted PDF, but direct retrieval returned HTTP 403. The
  publication record and documentation alone do not demonstrate current
  full-article access. This access failure is not proof that the article is
  unavailable to every reader.
- **EC2 has supporting evidence:** The language documentation describes an
  XML/OSM DSL with scenario components and examples. This is more than a
  language name or simulator API; checking the complete 2019 article remains
  necessary for a publication-level assessment.
- **EC3 is defensibly not triggered if autonomy-stack testing is in scope:**
  The indexed article describes use in Autonomoose simulation tests. That
  supports navigation-system testing; it does not implement a motion planner.

**Assessment:** Expanded venue scope, full-article access and confirmation of
the autonomous-driving/testing scope remain necessary.

### RoboArch - Frontiers 2022 article

Evidence: [full article](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2022.991637/full),
especially sections 3-5.

- **IC1:** Not met: this journal is absent from the robotics venue list.
- **IC2:** Not met: this journal is absent from the software venue list.
- **EC1 does not apply:** The publisher provides the complete research article.
- **EC2 does not apply:** Section 3.2 defines a metamodel and well-formedness
  conditions. Sections 4-5 define architectural patterns with concrete
  examples, including reactive skills and CorteX. Transformations produce
  RoboChart sketches.
- **EC3 does not apply:** The constructs explicitly connect robotic platforms
  to control, executive and planning layers, including sensor/actuator-facing
  skills. The delivery-robot and mobile-robot examples exercise robotics
  architectural concerns rather than merely mentioning robots.

**Assessment:** Content-screening candidate requiring expanded venue scope.
Its relationship to RoboChart does not remove its distinct architectural
contribution, but language families must not be mistaken for independent
ecosystems.

### AMon - JSS article, online 2022/issue 2023

Evidence: [full published article](https://research.chalmers.se/publication/532511/file/532511_Fulltext.pdf),
especially sections 4-5 and 7.

- **IC1:** Not met: JSS is absent from the robotics venue list.
- **IC2:** Not met: JSS is absent from the software venue list.
- **EC1 does not apply:** The complete journal article is available through
  Chalmers' repository.
- **EC2 does not apply:** Section 4 and Listings 1-4 define adaptation rules,
  triggers, monitoring scopes, periods and assumptions. Validation and code
  generation make these executable specifications rather than prose advice.
- **EC3 does not apply:** The evaluation uses TurtleBot monitoring and UAV
  missions, including generated ROS monitoring code and context-dependent
  changes to data collection. A CPS-wide language can qualify through actual
  robotics support; it need not be exclusive to robotics.

**Assessment:** Content-screening candidate requiring expanded venue scope.
The robotics cases, rather than the generic CPS label, support its inclusion.

### RoboSC - ICRA 2023 article

Evidence: [published article](https://pure.tue.nl/ws/files/303740506/RoboSC_a_domain-specific_language_for_supervisory_controller_synthesis_of_ROS_applications.pdf),
especially section III, Listings 1-4 and section IV.

- **IC1 is met:** The paper appeared at ICRA and contains an original search
  term, `domain-specific language`, in the full text.
- **IC2:** Not met: ICRA is outside the software venue list. IC1 suffices.
- **EC1 does not apply:** TU Eindhoven provides the complete published article.
- **EC2 does not apply:** Listings define messages, services, actions and data
  provisioning; automata and transformations to CIF and ROS explain their
  meaning. The paper also points to a public grammar.
- **EC3 does not apply:** ROS/ROS2 supervisory controllers are the explicit
  target. Line-following and maze-solving robot experiments demonstrate
  concrete applications, beyond a prospective robotics use case.

**Assessment:** The only main publication that meets an original inclusion
route and has evidence against all three exclusions in this assessment. This
does not replace the original protocol's independent second review.

### KiloBot - arXiv 2024 preprint

Evidence: [complete preprint, v1](https://arxiv.org/html/2409.03439v1),
especially sections 3-6.

- **IC1:** Not met: no publication in a listed robotics venue was established.
- **IC2:** Not met: no publication in a listed software venue was established.
- **EC1 does not apply on the criterion's stated format/access test:** The
  complete article is available on arXiv. A preprint is not automatically
  excluded by EC1, but neither does it satisfy either venue requirement.
- **EC2 does not apply:** The paper documents control-flow graphs, branches,
  routines, manipulation-specific nodes and an interpreter through examples.
  EC2 accepts examples; absence of a textual grammar alone is insufficient
  for exclusion of a graphical DSL.
- **EC3 does not apply:** Picking and motion nodes support perception-guided
  industrial manipulation directly. Independent confirmation of deployment
  scale is not necessary to establish this language-to-robotics connection.

**Assessment:** Content-screening candidate requiring a search scope that
admits preprints, or identification of a qualifying published version.

### ROSpec - PACMPL/OOPSLA2 2025 article

Evidence: [full article](https://pcanelas.com/assets/papers/2025-paper-rospec.pdf),
especially sections 4-6 and Figures 9-11.

- **IC1:** Not met: PACMPL/OOPSLA2 is absent from the robotics venue list.
- **IC2:** Not met: PACMPL/OOPSLA2 is absent from the software venue list.
- **EC1 does not apply:** The complete published article is available from
  an author's website.
- **EC2 does not apply:** Figure 9 defines a grammar; type rules and examples
  define specifications for nodes, parameters, communication and integration.
  The contribution is a language with checks, not just ROS documentation.
- **EC3 does not apply:** ROS configuration and component integration are
  robotics software-engineering concerns. Section 6 models a Neobotix MP-400
  warehouse system and evaluates misconfiguration detection. A DSL need not
  specify robot motion to support Architectures and Programming.

**Assessment:** Content-screening candidate requiring expanded venue scope.

### Supporting publications and version boundaries

The spike identifies eight language contributions, not eight interchangeable
publication records. The additional dated documents need their own screening:

| Supporting document | IC1 / IC2 | EC1 | EC2 / EC3 and limits |
|---|---|---|---|
| RoboChart Reference Manual, project bibliography dated February 2016 | Neither: a technical report is not a publication in a listed venue. | Article-format eligibility remains unresolved for a reference manual. The [currently available manual](https://robostar.cs.york.ac.uk/publications/techreports/reports/robochart-reference.pdf) is a substantial specification; online availability alone does not resolve format eligibility. | The current manual documents a robotics metamodel and examples, supporting non-exclusion by EC2/EC3 for that version. The [project record](https://robostar.cs.york.ac.uk/publications/) dates the report to February 2016, but the mutable PDF does not establish the exact contents available then. It is temporal evidence, not an independently eligible 2016 article. |
| Scenic, arXiv v1, 2018 | Neither: the preprint is not a listed venue publication. | Not triggered on format/access: the [complete v1 article](https://arxiv.org/pdf/1809.09310v1) is available. | V1, titled *Scenic: Language-Based Scene Generation*, already gives language syntax, semantics and road-scene examples. EC2 is not triggered; EC3 has the same perception/testing scope qualification as the PLDI paper. Treat it as an earlier version, not an additional language. |
| RoboSC thesis, 2022 | Neither: a thesis is not a listed venue publication. | Unresolved: direct access to the [linked thesis](https://research.tue.nl/files/293023065/Wesselink_B.pdf) returned HTTP 403, and thesis-format eligibility would also need assessment. | Not independently established for this document in this check. Evidence from the 2023 article and current repository must not be substituted for checking the thesis itself. Its role here remains the previously identified temporal lead. |

No amended inclusion protocol is adopted by this assessment. The outcome is
**7/8 excluded for failure of IC1 and IC2; 1/8 eligible via IC1 (RoboSC)**.
Among the seven excluded publications, RoboChart, RoboArch, AMon, KiloBot and
ROSpec have evidence against EC1-EC3 under the stated reading. Scenic and
GeoScenario have the additional scope/access qualifications described above.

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
an explicit expansion of the venue/source scope for seven main publications,
the autonomous-driving scope, the treatment of preprints, resolution of the
document-access and format questions above, and confirmation of the proposed
classifications. No claim of completeness through 2026 follows from this spike.
The [protocol proposal](DSL-UPDATE-PROTOCOL-PROPOSAL.md) compares expanding the
venue lists with revising eligibility and recommends a combined approach.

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
