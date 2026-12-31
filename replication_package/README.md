# Replication package

Coding data for the paper *Fault Localization in Deep Learning-based Software: A Structured Survey Toward Sustainable Debugging* by Alaa Abukaresh, Maysaa Alsafadi, Amal Chaaben, and Mohamed Wiem Mkaouer.

## Contents

| File | What it holds |
|---|---|
| `data/studies.csv` | One row for each of the 21 studies: role, location, fault, evidence, inputs, output, evaluation, metric, and bibliographic record (Tables 3 and 5) |
| `data/evidence_map.csv` | One row for each study, location, and evidence combination (Table 4) |
| `CODEBOOK.md` | Selection rules, the localization rule, and the meaning of every column and category |
| `verify_counts.py` | Recomputes the counts stated in the paper and compares them with the data |
| [`../docs/index.html`](../docs/index.html) | Companion page for browsing the studies. Download it and open it in any browser |
| `LICENSE`, `LICENSE-DATA.md` | Terms for reuse |

## Check the counts

```
python verify_counts.py
```

It needs Python 3.8 or later and no other packages. It prints each count beside the value in the paper and exits with status 1 if any differ.

## What this package does and does not support

It lets readers check how each study was coded, recompute the paper's counts, and recode studies under different rules.

It does not let readers repeat the literature search. The study set is purposive. We did not keep a complete record of the search or of each screening decision, so none is included. No inter-rater agreement was measured. GUIDER (S21) was coded from its abstract only.

Reported results are the original authors' own and are not comparable across studies. The papers themselves are not included for copyright reasons; each row links to its published record.

## License

Code (`verify_counts.py` and the code of the web page) is under the [MIT License](LICENSE). Data, documentation, and web page text are under [CC BY 4.0](LICENSE-DATA.md).
