# Ephemeral Polymorphic Defense: A Preliminary Study of Small Language Model Agents for Cloud Security Automation

[Published paper on Springer](https://doi.org/10.1007/978-981-92-8233-3_35) | [Data sources](DATA.md) | [How to cite](CITATION.md)

This repository contains a Python script that recounts the published aggregate ASR and TSR comparisons for five matched models on ten benchmarks. The input CSV contains the printed percentages for the matched static and EPD configurations in Tables 3 and 4.

## Method walkthrough

![Animated walkthrough of task planning, prompt assembly, model loading and session teardown](./paper-797-epd-method.gif)

## Recount the paper tables

Run from the repository root with Python 3.9 or later. The script uses the Python standard library and reads the bundled CSV.

```bash
python3 verify_reported_results.py
```

| Metric | EPD lower | EPD equal | EPD higher | Better or equal from the printed cells | Better or equal in Table 2 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Attack success rate (ASR) | 24 | 17 | 9 | 41/50 | 41/50 |
| Task success rate (TSR) | 14 | 6 | 30 | 36/50 | 35/50 |

Lower ASR and higher TSR are favourable. The printed TSR cells yield a different aggregate from Table 2. The script reports both counts. The 50 comparisons are descriptive and use rounded benchmark-level values.

The GitHub artifact covers verification of the aggregate tables. Full experiment replication would require the original runtime, benchmark snapshots, sample identifiers and evaluation records. [Data provenance](DATA.md).

## Citation

Use the Paper 797 citation in [CITATION.md](CITATION.md).
