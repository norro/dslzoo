# Proposal - sources and selection criteria for a DSL Zoo update

Draft: 2026-10-25. Prepared by Codex at the maintainer's request, following
the [spike's criterion-level assessment](DSL-UPDATE-SPIKE.md#assessment-against-the-original-selection-criteria).
**For discussion; no revised protocol or bibliography import is adopted.**
Venue recommendations are reasoned proposals based on the cited papers and
official scope descriptions, not evidence of complete coverage of these venues.

## Finding and recommendation

The original JOSER protocol excludes **7/8 main spike publications** because
they satisfy neither IC1 nor IC2. Six are in unlisted venues; KiloBot has only
an identified preprint record. RoboSC at ICRA satisfies IC1. This targeted
sample exposes a limitation of the closed venue lists; it does not establish
an 87.5% miss rate for the literature as a whole.

**Recommendation: broaden the planned search sources and make eligibility
independent of venue membership.** Preserve the language-definition and
robotics-content requirements. Report peer-reviewed research and provisional
preprints/reports separately. This addresses the observed venue problem
without admitting every paper that merely mentions robots or DSLs.

| Option | Benefit | Cost / limitation |
|---|---|---|
| Expand the original IC1/IC2 venue lists only | Small methodological change; straightforward comparison with the original search. | Six new venues address six observed omissions, but future unlisted venues remain excluded. KiloBot still needs a separate source route. |
| Replace venue lists with unrestricted cross-venue searching | Eligibility follows the actual contribution rather than its outlet. | Search breadth, reproducibility and screening effort are harder to control. A content rule alone is not a search strategy. |
| **Combine structured venue searches with logged supplementary discovery; use venue-independent eligibility** | Repeatable core search with a route for relevant work outside the selected outlets. | Requires explicit discovery provenance, version handling and separate publication-status reporting. Recommended. |

The original IC1/IC2 combine retrieval rules and eligibility. The draft below
separates those functions. New labels identify a proposed protocol for a new
update; the historical criteria and JOSER results retain their original meaning.

## Proposed conferences and journals to search

Retain the original IC1 robotics venues and IC2 software venues as historical
search strata, searching the relevant years where records exist. An inactive
venue contributes its historical archive, not an assumed current edition.

### Priority 1 - six outlets evidenced by the spike

| Additional venue / publication series | Reason to search it | Concrete evidence |
|---|---|---|
| **Software and Systems Modeling (SoSyM)** | Modelling languages, metamodels, semantics and model transformations directly match the Zoo's subject. | [Official scope](https://link.springer.com/journal/10270/aims-and-scope); [RoboChart article](https://eprints.whiterose.ac.uk/id/eprint/141624/). |
| **PLDI** and **OOPSLA**, including their named **PACMPL** issues | Robot-related languages can make programming-language contributions outside traditional robotics/MDE venues. Search conference and journal metadata aliases. | [Scenic at PLDI](https://people.ucsc.edu/~dfremont/papers/PLDI19.pdf); [ROSpec in OOPSLA2](https://pcanelas.com/assets/papers/2025-paper-rospec.pdf); official [PLDI](https://pldi26.sigplan.org/track/pldi-2026-papers) and [OOPSLA](https://2026.splashcon.org/track/splash-2026/oopsla-2026) descriptions. |
| **Frontiers in Robotics and AI** | Adds a robotics outlet with demonstrated architectural-modelling content. | [RoboArch article](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2022.991637/full). |
| **Journal of Systems and Software (JSS)** | Captures software-engineering DSLs with concrete robotics support, including runtime monitoring and adaptation. | [AMon article](https://research.chalmers.se/publication/532511/file/532511_Fulltext.pdf). |
| **IEEE Intelligent Vehicles Symposium (IV)** | Captures scenario languages for autonomous-system testing, if that application scope is accepted. | [GeoScenario's project citation and specification](https://geoscenario.readthedocs.io/). Adding IV does not by itself resolve GeoScenario's access or EC3 questions. |

These are six outlets because PLDI and OOPSLA are separate series. Adding
them would remove the venue barrier for six excluded spike papers; it would
not establish their final inclusion. Searching PACMPL's named PLDI/OOPSLA
issues does not imply that every PACMPL issue must be searched systematically.
The [2026 PLDI call](https://pldi26.sigplan.org/track/pldi-2026-papers)
illustrates why conference-only metadata matching would be insufficient.

### Priority 2 - four additions justified by subject coverage

| Additional venue / series | Reason and limitation |
|---|---|
| **IEEE Robotics and Automation Letters (RA-L)** | Its [official scope](https://www.ieee-ras.org/publications/ra-l/) covers robotics research and application studies. It provides another robotics search stratum beyond the original list. No additional qualifying DSL paper from RA-L has been established by this spike. |
| **Software Language Engineering (SLE)** | The [official description](https://conf.researchr.org/home/sle-2026) covers language design, implementation and evolution, directly relevant to DSL contributions. Robotics relevance must still be demonstrated. |
| **European Conference on Modelling Foundations and Applications (ECMFA)** | The [official description](https://conf.researchr.org/track/ecmfa-2026/ecmfa-2026) covers model-based engineering foundations and applications. Search the conference series across its publication outlets, rather than relying on one publisher or proceedings format. |
| **International Workshop on Robotics Software Engineering (RoSE)** | Its [stated mission](https://conf.researchr.org/home/icse-2025/rose-2025) connects robotics and software engineering. Screen actual research papers; a workshop talk or abstract alone would not qualify. Co-location with ICSE does not make a RoSE paper an ICSE main-conference paper. |

This makes ten proposed additions to the original search strata. Priority 1
has direct evidence from this sample; priority 2 is a reasoned coverage
extension. The list is a starting search plan, not a completeness claim or an
exclusive list of eligible outlets.

## Publication sources and supplementary discovery

| Source | Proposed use | Boundary |
|---|---|---|
| **Publisher records plus institutional and author repositories** | Establish publication identity and retrieve published or accepted versions. Existing spike examples include White Rose, Chalmers and TU Eindhoven. | A repository is an access source, not a separate venue or evidence of peer review. Match the manuscript to the publication record. |
| **arXiv and institutional technical-report series** | Search for complete research manuscripts using combined robotics and language/modelling terms; retain version identifiers and publication status. KiloBot motivates this route. | Unreviewed manuscripts would enter a separate provisional collection. [arXiv explicitly distinguishes moderation from peer review](https://info.arxiv.org/help/moderation/index.html). |
| **Project documentation, source repositories, manuals and theses** | Discover associated papers and corroborate grammars, examples, implementations and dates. Pin the relevant version where possible. | Supporting evidence by default, rather than independently included article records. A mutable manual cannot prove its historical contents; a repository README cannot substitute for a research article. |

Proposed supplementary search: inspect references and forward citations of
the spike papers and papers included from the structured search, with one
generation of citation expansion for the first pass. Log seeds, direction,
search date and discovered records; do not expand recursively without recording
a protocol amendment. A qualifying paper found outside the planned venues
would remain eligible, with its discovery route recorded. Existing spike
papers would be labelled as known seeds, not counted as newly retrieved hits.

## Draft revised inclusion and exclusion criteria

All definitions below are proposals. Publication year, search cutoff and
deduplication remain separate protocol parameters. The earlier suggestion of
2016 onward with 2015 as overlap remains a proposal; the accepted 2016-03-10
working JOSER boundary is a historical import date, not a substitute for a
new search's publication-year interval.

### Inclusion routes

| Draft criterion | Proposed wording and effect |
|---|---|
| **U-IC1 - main collection** | A peer-reviewed conference, workshop or journal research article reports a DSL or metamodel supporting robotic systems engineering. Eligibility does not depend on membership in the planned venue list. Apply U-EC1 to U-EC3. A published version or matching accepted manuscript may provide the full text. |
| **U-IC2 - provisional collection** | A publicly available, identifiable and versioned research manuscript, such as a preprint or technical report, reports a DSL or metamodel supporting robotic systems engineering, but peer-reviewed publication has not been established. Apply the same content and access tests; identify it explicitly as provisional and report it separately. Manuals, theses and bare project pages remain supporting material. |

The routes are alternatives: `(U-IC1 OR U-IC2) AND NOT U-EC1 AND NOT U-EC2
AND NOT U-EC3`. Their labels do not preserve the meanings of original IC1/IC2.
Separating publication status is a new reporting choice, not a claim that the
original EC1 already required peer review.

### Exclusions and clarifications

| Draft criterion | Proposed treatment | What this changes |
|---|---|---|
| **U-EC1 - assessable research article** | Exclude records without an obtainable online full research article/manuscript, or records consisting only of slides, an abstract, a poster, a book, a thesis or a manual. Use an author/institutional copy where appropriate. A failed automated request is initially `pending full text`; record access attempts before a final access exclusion. Open access is not itself required. | Clarifies access versus document type. Preserves exclusion of books/slides; assigns theses/manuals to supporting evidence. A transient HTTP 403 does not establish universal unavailability. |
| **U-EC2 - documented language contribution** | Exclude work without a DSL/metamodel satisfying the survey's language definition, or without a grammar, formal specification or sufficiently concrete language example in the article and traceable supporting material. Mere terminology, a generic framework or unexplained configuration files are insufficient. | Preserve the substance of EC2. Explicitly allow textual, graphical, internal and external DSLs when their constructs and meaning are documented. Supporting material must match the assessed version; later documentation does not prove historical adequacy. |
| **U-EC3 - concrete robotics support** | Exclude work without a concrete connection to a robotics concern. Evidence may be a worked robotics example, robot-specific formal model or implemented robotics integration; physical robot experiments are not mandatory. Generic CPS relevance or a possible future robotics application is insufficient. | Preserve the substance of EC3 and make its boundary explicit. Proposed scope includes autonomous vehicles, perception development, scenario testing, monitoring and component integration when they support a robotics concern. Controller implementation is not mandatory. |

The proposed U-EC3 interpretation would make Scenic and GeoScenario eligible
for content review as perception/testing languages. It would not waive their
other checks. If autonomous driving or environment modelling is intentionally
outside the Zoo's scope, retain their exclusion regardless of venue additions.

### Search and reporting consequences

Use the original language/MDE terms as a starting query vocabulary in the
robotics strata and robotics terms in the software/language strata. For
cross-venue and preprint searches, combine both groups. Publish exact query
strings and field restrictions before the actual search; keywords retrieve
candidates, while U-EC2/U-EC3 decide substantive relevance.

Record both original-protocol eligibility and update-protocol eligibility,
plus discovery route, outlet, publication status, version, access evidence,
exclusion reason and domain classification. Have a second reviewer check
eligibility and resolve disagreements. Version pairs of the same paper count
once; distinct papers about the same language retain separate records linked
to that language. Label new language contributions separately from extensions
and follow-up studies. Report main and provisional collections separately,
and do not compare their combined count directly with JOSER's 137 articles.

## Effect on the eight spike publications

| Publications | Under the original criteria | Under the proposed update criteria |
|---|---|---|
| RoboSC | Eligible via IC1 in the current assessment. | Main-collection candidate; retain second-review requirement. |
| RoboChart, RoboArch, AMon, ROSpec | Excluded: neither IC1 nor IC2. | Main-collection candidates without the venue barrier; existing content evidence remains subject to second review. |
| Scenic, GeoScenario | Excluded: neither IC1 nor IC2. | Potential main-collection candidates if the proposed scope is accepted. GeoScenario still needs a successful full-article access/content check. |
| KiloBot | Excluded: neither IC1 nor IC2. | Provisional-collection candidate, not a confirmed peer-reviewed addition. |

The proposal therefore does not turn 7/8 exclusions into eight accepted
records. It removes venue-based rejection, clarifies the two scope cases and
provides a labelled route for the preprint. Before running a survey update,
the maintainer and co-authors would need to settle the hybrid search approach,
the provisional collection and the proposed U-EC3 scope, then finalize the
search interval, exact queries and review procedure.
