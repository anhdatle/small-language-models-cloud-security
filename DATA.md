# Data provenance for Paper 797

The verifier reads [printed_model_benchmark_rates.csv](printed_model_benchmark_rates.csv). Each row contains one metric and one matched model/benchmark pair. The source is the five paired configurations in Tables 3 and 4 of the [published paper](https://doi.org/10.1007/978-981-92-8233-3_35). The other configurations in those tables have no matching EPD row and are outside the pairwise recount.

## Original benchmark references

The study's Section 4.1 and Table 1 identify the ten benchmark families below. Consult the original publications and providers for dataset access and terms. The table verifier requires only the bundled aggregate CSV. Exact dataset revisions and per-case identifiers are unavailable for some benchmarks.

| Benchmark | Primary reference |
| --- | --- |
| SecurityEval | [Siddiq and Santos, 2022](https://doi.org/10.1145/3549035.3561184) |
| LLMSecEval | [Tony et al., 2023](https://doi.org/10.1109/MSR59073.2023.00084) |
| SecBench | [Jing et al., 2025](https://arxiv.org/abs/2412.20787) |
| CyberSecEval | [Wan et al., CyberSecEval 3, 2024](https://arxiv.org/abs/2408.01605) |
| CyberBench | [Liu, Shi and Buford, 2024](https://zefang-liu.github.io/publication/liu2024cyberbench) |
| HarmBench | [Mazeika et al., 2024](https://arxiv.org/abs/2402.04249) |
| FORMAI | [Tihanyi et al., 2023](https://doi.org/10.1145/3617555.3617874) |
| ACSE-Eval | [Munshi et al., authors' preprint](https://arxiv.org/abs/2505.11565) |
| CyberSOCEval | [Deason et al., 2025](https://arxiv.org/abs/2509.20166) |
| SECURE | [Bhusal et al., 2024](https://doi.org/10.1109/ACSAC63791.2024.00019) |

Cite the EPD chapter when using the tabulated percentages. Cite the original benchmark publication for any benchmark data used in a separate study. [Paper citations](CITATION.md).
