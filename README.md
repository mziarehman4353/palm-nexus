# PALM-Nexus

### Observation-Conditional Multimodal Intelligence under Structured Missingness and Geographical Distribution Shift

**Anonymous research repository | Double-anonymized peer review**

## Overview

PALM-Nexus investigates the conditions under which multimodal observations improve, degrade or fail to improve predictive intelligence in the presence of structured observation missingness, heterogeneous modality reliability and geographical distribution shift.

Using multitemporal synthetic aperture radar (SAR) and optical satellite observations for oil palm mapping as an empirical testbed, the study integrates analytical characterization, multi-paradigm machine learning, observation-conditioned routing, geographical validation and distributional sensitivity analysis.

Rather than assuming that additional modalities necessarily improve predictive performance, PALM-Nexus examines their conditional utility and identifies circumstances under which indiscriminate fusion, reconstruction-oriented representation learning and geographically heterogeneous observation availability can undermine downstream discrimination.

## Research Objectives

The investigation addresses five interconnected scientific questions:

- How does structured observation missingness influence the predictive utility of multimodal information?
- Under what analytical conditions can reconstruction-oriented learning preserve nuisance variation at the expense of discriminative information?
- How do temporal observation windows and modality availability interact with predictive architecture and fusion strategy?
- Can observation-conditioned routing improve reliability relative to conventional multimodal integration strategies?
- To what extent do internally evaluated predictive relationships persist under geographically separated external evaluation?

## Scientific Contributions

The research combines the following methodological and empirical components:

- Analytical characterization of reconstruction–discrimination incompatibility under independent and class-conditional observation mechanisms.
- Empirical investigation of structured optical missingness and environmental associations.
- Matched comparisons across supervised, semi-supervised, self-supervised and unsupervised learning paradigms.
- Observation-conditioned multimodal routing with geographically penalized action selection.
- Selective prediction and geographical coverage diagnostics.
- Distributional sensitivity analysis using total-variation ambiguity sets.
- Frozen external evaluation and multiplicity-adjusted geographical cluster-bootstrap inference.
- Evidence-qualified reproducibility assessment through historical archive verification and statistical replay.

The study retains favorable, unfavorable and statistically inconclusive findings. It does not assume universal multimodal superiority or claim that the proposed routing mechanism consistently outperforms all alternative strategies.

## Experimental Scope

| Experimental dimension | Scope |
|---|---|
| Development cohort | 900 locations |
| Development geographical groups | 45 grids |
| External evaluation cohort | 600 locations |
| External geographical groups | 243 one-degree spatial cells |
| Combined experimental locations | 1,500 |
| Observation windows | Three temporal windows in the expanded experiments |
| Location–time combinations | 4,500 |
| Satellite band arrays | 22,082 |
| Primary sensor modalities | Sentinel-1 SAR and Sentinel-2 optical |
| Environmental context | NASA POWER |
| Predictive architectures | Logistic regression, random forest, support vector machine, histogram gradient boosting and multilayer perceptron |
| Learning paradigms | Supervised, semi-supervised, self-supervised and unsupervised |
| Development evaluation | Geographically grouped nested validation |
| External evaluation | Frozen configurations without external outcome-driven tuning |
| External benchmark | 30 model–strategy configurations |
| External statistical comparisons | 75 metric-specific paired contrasts |
| Bootstrap replications | 20,000 primary and 60,000 sensitivity replications per contrast |

The external evaluation uses geographically separated reference observations within a regional Southeast Asian study domain. Differences in reference-label provenance, spatial support and temporal correspondence are retained as explicit interpretation boundaries.

## Methodological Architecture

The computational investigation follows an observation-conditioned evaluation framework:

```text
Multitemporal satellite observations
                |
                v
Observation validity and availability screening
                |
                v
Modality-specific feature representations
                |
                v
Geographically grouped development evaluation
                |
                v
Matched learning and fusion comparisons
                |
                v
Observation-conditioned routing
                |
                v
Selective and distributional reliability assessment
                |
                v
Frozen external evaluation
                |
                v
Statistical inference and evidence verification
```

The framework distinguishes physical observation availability from operational modality usability. The presence of an acquired satellite array does not necessarily establish sufficient valid information for downstream prediction.

## Repository Structure

```text
.
├── README.md
├── notebooks/
│   └── historical/
├── scripts/
└── docs/
    ├── REPRODUCIBILITY.md
    ├── DATA_PROVENANCE.md
    └── LIMITATIONS.md
```

### Historical experiment notebooks

`notebooks/historical/`

Contains selected original computational experiment notebooks covering the research development and verification process. Notebook filenames preserve milestone provenance. Historical execution outputs have been removed from the distributed source notebooks.

These notebooks document the implemented experimental procedures and are not represented as a unified, independently validated, end-to-end execution pipeline.

### Verification utilities

`scripts/`

Contains release verification and result-summary utilities supporting artifact inspection, integrity assessment and interpretation of the distributed experimental evidence.

### Research documentation

`docs/`

Provides methodological interpretation, data provenance, reproducibility boundaries, access limitations and software-reuse guidance.

Reviewers are encouraged to consult the following documentation before attempting computational reproduction:

- `docs/REPRODUCIBILITY.md`
- `docs/DATA_PROVENANCE.md`
- `docs/LIMITATIONS.md`

## Reviewer Guide

The recommended inspection sequence is:

1. Review this README to establish the scientific scope and evidence boundaries.
2. Consult the data provenance documentation to understand reference datasets, satellite observations and source restrictions.
3. Inspect the historical notebooks corresponding to the relevant experimental components.
4. Examine the implemented preprocessing, model configurations, geographical partitions and evaluation procedures.
5. Inspect the verification utilities and available aggregate experimental evidence.
6. Consult the reproducibility and limitations documentation before interpreting the scope of computational verification.

Historical notebooks may depend on intermediate artifacts generated during earlier experimental stages. Their execution requirements should be assessed individually.

## Computational Environment

The experiments were designed around resource-constrained computational infrastructure, primarily using Python-based scientific computing and machine-learning environments.

The research adopted a CPU-first execution strategy, with GPU acceleration available where computationally necessary.

Software dependencies and execution requirements are documented within the relevant notebooks and accompanying research documentation where available.

Computational requirements vary across satellite acquisition, feature extraction, representation learning, predictive evaluation and statistical verification. The repository does not claim that all historical experiments can be reproduced through a single command or within a fixed execution time.

## Data Provenance and Availability

The study draws upon authentic satellite observations, environmental covariates and independently published geographical reference datasets.

Primary data sources include:

- Sentinel-1 synthetic aperture radar observations.
- Sentinel-2 multispectral optical observations and scene classification information.
- NASA POWER environmental covariates.
- Published oil palm geographical reference datasets used for development and external evaluation.

Source-specific provenance, access conditions and methodological restrictions are described in `docs/DATA_PROVENANCE.md`.

This repository does not redistribute raw Sentinel arrays, third-party reference annotations, restricted geographical identifiers or point-level reference records.

Third-party datasets remain subject to their respective original licensing, attribution and redistribution requirements. Access to the research code does not confer additional rights to redistribute underlying third-party datasets.

## Statistical Verification

The external evaluation was conducted using frozen predictive configurations and geographically clustered statistical inference.

The statistical verification framework includes:

- Paired comparisons across predictive strategies.
- Geographical cluster-bootstrap resampling.
- Multiplicity-adjusted confidence intervals.
- Extreme-quantile sensitivity assessment.
- Historical statistical replay.
- Explicit retention of unfavorable and inconclusive comparisons.

The primary external statistical analysis used 20,000 bootstrap replications per contrast. A subsequent sensitivity assessment used 60,000 replications per contrast to investigate the numerical stability of extreme confidence boundaries.

Comparisons whose inferential classification was sensitive to bootstrap resolution were treated conservatively. Statistically inconclusive differences are not interpreted as demonstrated equivalence.

## Reproducibility and Evidence Integrity

The research maintains a distinction between historical experimental execution, archived evidence verification, statistical replay and independent computational reproduction.

The historical verification process established the following bounded evidence:

| Verification component | Recorded outcome |
|---|---|
| Historical full archives verified | 34 of 38 |
| Historical archive member checks | 28,147 |
| Failed member checks within verified archives | 0 |
| External statistical contrasts replayed | 75 of 75 |
| Primary bootstrap evaluations | 1,500,000 |
| Additional sensitivity bootstrap evaluations | 4,500,000 |
| Unavailable historical full archives | 4 |

Review-level alternatives were retained for unavailable historical full archives. However, successful verification of a review-level artifact does not establish recovery or complete reproducibility of its corresponding full historical archive.

These outcomes describe the historical research audit. They do not imply that every underlying artifact is distributed through this repository.

The distributed source notebooks and verification utilities should therefore be interpreted within the documented evidence boundaries.

## Scientific Limitations

The following limitations are integral to the interpretation of PALM-Nexus:

- Complete physical radiometric calibration of all optical observations was not established.
- Exact temporal correspondence between satellite observations and all reference labels could not be independently confirmed.
- Point-level external reference labels do not establish complete patch-level semantic purity.
- Complete independence of the underlying reference annotation lineage was not established.
- Environmental associations with optical availability do not establish a causal missingness mechanism.
- Distributional sensitivity results depend on the specified ambiguity sets and conditional-risk assumptions.
- Selective prediction can reduce geographical representation despite improving aggregate predictive reliability.
- External statistical inference depends on the adopted geographical clustering structure.
- Some historical full experimental archives remain unavailable.
- Independent end-to-end reproduction from raw satellite acquisition through final model retraining has not been established.

The proposed approach should not be interpreted as a universal solution to multimodal missingness, geographical distribution shift or predictive reliability.

## Research Transparency

The repository preserves the scientific distinction between analytical results, empirical observations, methodological assumptions and unresolved limitations.

Negative results and inconclusive comparisons are retained as part of the research evidence. The absence of a statistically supported performance improvement is not treated as evidence of equivalence.

No claim of universal algorithmic superiority, exhaustive state-of-the-art coverage or independently established global novelty is made.

## Anonymous Peer Review

This repository is intended to support double-anonymized scientific peer review.

Author identities, institutional affiliations, personal contact information and identifying links to permanent research repositories are withheld from the reviewer-facing documentation.

Permanent repository identifiers and complete attribution metadata will be supplied through the appropriate editorial and publication channels.

The anonymous research materials are intended to facilitate methodological inspection and evidence assessment without unnecessary direct disclosure of author identities.

Questions concerning the research materials may be communicated through the journal's editorial review process.

## Citation and Attribution

The associated manuscript is currently prepared for anonymous scientific review.

Complete manuscript citation details, permanent research archive identifiers and author attribution will be provided in the identified publication version.

Third-party dataset citations and applicable licensing obligations remain in force throughout the anonymous review process.

## Repository Status

**Empirical research artifact release — bounded historical verification.**

This repository provides selected computational research materials supporting the associated manuscript. It does not claim complete raw-data redistribution, independent end-to-end retraining or universal predictive superiority.
