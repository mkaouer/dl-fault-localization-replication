# Codebook

## Selection

- **Included:** English-language research that localizes, ranks, or narrows a fault-bearing artifact in a DL-based software system, or compares such techniques, and reports enough detail for coding.
- **Excluded:** conventional software fault localization that merely uses DL; detection, prediction, or repair without a localization output; generic industrial fault diagnosis; hardware-only accelerator faults.
- Conference, preprint, and journal versions of one contribution count as one study.

## Localization rule

A study counts as localization only if its output identifies an artifact that can be inspected in the program at hand: a data item; a weight, neuron, or neuron pathway; a layer or model component; a source statement; or a named setting reported with its position. An output that gives only a fault category is coded as diagnosis.

## Columns of `studies.csv`

| Column | Meaning |
|---|---|
| `id` | Study number used in the paper (S1 to S21) |
| `study` | Technique or author name |
| `role` | `localization`, `diagnosis` (returns only a fault category), or `comparison` (compares existing tools). Only `localization` studies enter the counts |
| `location_category` | Facet F1, grouped as in Table 4. Several values are separated by `; `. Empty for studies outside the counts |
| `location_as_reported` | Facet F1 as worded in Table 3 |
| `fault_or_failure` | Facet F2: the fault or failure considered |
| `evidence_category` | Facet F3, grouped as in Table 4. Several values are possible |
| `evidence_as_reported` | Facet F3 as worded in Table 3 |
| `inputs`, `output` | Facets F4 and F5 |
| `evaluation_subjects` | Facet F6: what the technique was evaluated on and where the faults came from |
| `main_reported_result` | Main result as stated by the study's authors |
| `metric_evaluates` | What that result measures (see below) |
| `publication_tier` | `emerging` for preprints and accepted articles without an issue; otherwise `published` |
| `coded_from` | `full text` or `abstract` |
| `year`, `title`, `authors`, `venue`, `url` | Bibliographic record |

## Location categories

`data`, `preprocessing`, `architecture/layer`, `neuron/weight`, `configuration`, `source statement`, `deployment`. No study is coded `deployment`.

DeepDiagnosis (S7) and Kim et al. (S14) also name faulty settings, but without a position, so only their layer-level output is counted.

## Evidence categories

| Value | Meaning |
|---|---|
| `static rules` | Rules checked on the program or model graph without training |
| `telemetry` | Losses, gradients, weights, or activations observed during training |
| `spectrum` | Statistical association between execution behavior and failures |
| `mutation` | Changes to the program or model whose effects score candidates |
| `verification` | Formal or symbolic analysis of the network |
| `learned` | A trained classifier or ranker |
| `LLM` | Reasoning by a large language model |

DeepDiagnosis also applies rules, but to values observed during training, so it is counted under `telemetry` only.

## Values of `metric_evaluates`

| Value | Meaning |
|---|---|
| `location` | The returned artifact is compared with a known fault |
| `partly location` | Only some returned locations are compared with a known fault |
| `indirect` | The effect of using the artifact, such as repair or generated inputs |
| `issue found` | Whether a known issue is reported |
| `user study` | How many bugs people find with the tool |
| `diagnosis` | The fault category |
| `comparison` | Results of a comparison of existing tools |
