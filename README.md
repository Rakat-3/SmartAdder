# SmartAdder

**An Analytical–Machine Learning Framework for Consistency-Aware Prediction and Multi-Objective Optimization of Approximate Adders**

![Python](https://img.shields.io/badge/Python-Machine%20Learning-3776AB?logo=python&logoColor=white)
![Verilog](https://img.shields.io/badge/HDL-Verilog-555555)
![Technology](https://img.shields.io/badge/CMOS-SKY130%20%28130%20nm%29-00796B)
![Research](https://img.shields.io/badge/Research-Approximate%20Computing-673AB7)

**Author:** Rakat Murshed  
**Contact:** [rakatmurshed13@gmail.com](mailto:rakatmurshed13@gmail.com)  
**Repository:** [Rakat-3/SmartAdder](https://github.com/Rakat-3/SmartAdder)

---

## Overview

SmartAdder is an independent research project that combines analytical error modeling, machine learning and hardware design optimization to support the selection of approximate digital adders. The objective is to predict hardware performance and numerical errors using circuit parameters available before synthesis, and to identify designs that satisfy engineering requirements.

The framework uses architecture-aware features, analytical error references, Extra Trees regression, error magnitude normalization and mathematical consistency enforcement.

## Research at a glance

| Research component | Details |
|---|---|
| Original dataset | 2,018 circuit configurations |
| Fresh validation | 32 additional configurations |
| Adder architectures | RCA, CLA, LOA, TRUNC, AMA2-inspired |
| Bit widths | 8–64 bits |
| Functional tests | 10,000 random input pairs per configuration |
| Prediction outputs | 7 hardware and numerical error metrics |
| Design space | 6,057 candidate configurations |
| CMOS technology | SKY130, 130 nm |
| Main ML algorithm | Extra Trees regression |

## Adder architectures

| Architecture | Type | Original configurations | Description |
|---|---|---:|---|
| RCA | Exact | 29 | Ripple carry addition |
| CLA | Exact | 15 | Four-bit grouped carry lookahead addition |
| LOA | Approximate | 658 | OR-based lower-part approximation |
| TRUNC | Approximate | 658 | Zeroed lower sum bits with suppressed boundary carry |
| AMA2 | Approximate | 658 | AMA2-inspired simplified sum with exact carry logic |
| **Total** | | **2,018** | |

AMA2 is a logic-level implementation inspired by approximate mirror adders, not a transistor-level reproduction.

## Research workflow

```mermaid
flowchart TD
    A[Parameterized Verilog adders] --> B[Functional simulation]
    A --> C[Logic synthesis and SKY130 mapping]
    C --> D[Area, timing and power estimation]
    B --> E[Numerical error metrics]
    D --> F[Characterization dataset]
    E --> F
    F --> G[Feature engineering and analytical references]
    G --> H[Extra Trees regression]
    H --> I[Mathematical consistency enforcement]
    I --> J[Constraint filtering and Pareto ranking]
    J --> K[Fresh circuit validation]
```

## Prediction targets

| Hardware metrics | Numerical error metrics |
|---|---|
| Area (µm²) | Error rate (ER, %) |
| Power (µW) | Mean error distance (MED) |
| Delay (ns) | Normalized mean error distance (NMED) |
| | Maximum observed error |

Six regression models are used for prediction; NMED is derived from the corrected MED. Exact adder error metrics are set to zero.

## Experimental results

### Prediction performance

| Target | Primary holdout R² | Supported unseen-width R² | Fresh R² |
|---|---:|---:|---:|
| Area | 0.998882 | 0.996218 | 0.999766 |
| Power | 0.998879 | 0.997260 | 0.999759 |
| Delay | 0.997571 | 0.997091 | 0.999424 |
| ER | 0.99999998 | 0.99999926 | 0.999978 |
| MED | 0.999851 | 0.999805 | 0.999976 |
| NMED | 0.999984 | 0.999931 | 0.999978 |
| Maximum observed error | 0.99999956 | 0.999992 | 0.999968 |

Fresh validation MAE: **3.7474 µm²** (area), **0.3813 µW** (power), **0.0750 ns** (delay). R² is a coefficient of determination, not percentage prediction accuracy.

### Consistency-aware prediction

| Evaluation panel | Conventional ML: inconsistent configurations | SmartAdder: inconsistent configurations |
|---|---:|---:|
| Primary holdout (397) | 388 | 0 |
| Supported unseen widths (237) | 234 | 0 |
| Fresh configurations (32) | 27 | 0 |

Zero violations refers to the mathematical checks implemented in the framework, not a guarantee of prediction accuracy.

### Design optimization case study

A freshly evaluated **34-bit TRUNC adder with 24 approximate bits** produced the following synthesis-level results:

| Metric | Evaluated value | Reduction vs. same-width exact RCA |
|---|---:|---:|
| Area | 260.2496 µm² | 71.74% |
| Power | 24.00 µW | 72.13% |
| Delay | 3.3676 ns | 73.64% |
| NMED | 0.00048827 | — |
| Sampled error rate | 100% | — |

All six freshly evaluated recommendations from two illustrative optimization scenarios satisfied their specified timing and NMED constraints. The RCA reference did not meet the 10 ns timing constraint; the reductions are not comparisons against an equally timing-feasible baseline. Application-level error tolerance remains to be established.

## Tools and experimental environment

- **Hardware:** Verilog HDL, Icarus Verilog, GTKWave, Yosys, OpenSTA, SKY130 high-density standard-cell library (`sky130_fd_sc_hd`).
- **Software:** Python, NumPy, pandas, scikit-learn, Matplotlib, JupyterLab, joblib.
- **Nominal conditions:** TT process corner, 1.8 V, 25°C, 10 ns target timing constraint; unsigned operands and zero carry-in.

## Repository organization

The project is organized around these research components. Some hardware scripts and documentation may need to be added if they have not yet been uploaded.

```text
SmartAdder/
├── data/           # Raw and processed characterization datasets
├── notebooks/      # Data analysis, training and evaluation notebooks
├── models/         # Trained models and model metadata
├── results/        # Experimental tables, figures and metrics
├── hardware/       # RTL and testbenches (when included)
├── scripts/        # Automation and inference scripts (when included)
├── documentation/  # Setup and reproducibility notes (when included)
└── README.md
```

## Getting started

Clone the repository:

```bash
git clone https://github.com/Rakat-3/SmartAdder.git
cd SmartAdder
```

Create a Python environment and install the core analysis dependencies:

```bash
python -m venv .venv
```

Activate it on Windows Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

On Linux or macOS:

```bash
source .venv/bin/activate
```

```bash
python -m pip install numpy pandas scikit-learn matplotlib joblib jupyterlab
python -m jupyterlab
```

These are starter dependencies, not a version-locked reproduction environment. Use the original experiment versions and configuration settings for exact reproduction. Review notebook paths and dependencies before running; local absolute paths may need updating. Only load serialized model files from trusted sources.

### Reproducing the experiments

Run the notebooks in their numbered order, following the workflow below:

1. Dataset validation and exploratory data analysis.
2. Feature engineering and leakage-aware dataset splitting.
3. Baseline model training and evaluation.
4. Hybrid analytical–ML model development and consistency enforcement.
5. Constraint-driven design optimization.
6. Fresh hardware validation, ablation and bootstrap analysis.
7. Publication table and figure generation.

The primary holdout uses 1,621 development and 397 test configurations. The unseen-width challenge holds out 16, 40 and 64 bits, with 1,094 development configurations and 237 supported evaluation configurations after excluding 120 unsupported designs. The 32 fresh configurations were selected rather than randomly sampled; 15 have unmatched recorded hardware signatures.

Reproducing the original hardware characterization additionally requires the RTL, testbenches, synthesis and timing scripts, the SKY130 Liberty file and the original tool settings. The Python dependencies alone are not sufficient. See the available project files for the current release contents.

## Limitations

- Hardware values are synthesis-level and static timing estimates, not physical silicon measurements.
- The experiments use a single nominal operating corner and uniformly distributed unsigned inputs.
- Unseen-width performance applies only to supported architecture families; some fresh configurations share hardware signatures with original designs.
- Analytical-only models achieved lower raw numerical error MAE on the fresh dataset. SmartAdder does not universally outperform simpler models.
- Candidate rankings and timing margins do not guarantee global optimality or feasibility for arbitrary designs.

## Citation

If you use this project, please cite the repository. The accompanying manuscript is being prepared for journal submission; no publication DOI is claimed.

```bibtex
@misc{murshed2026smartadder,
  author = {Murshed, Rakat},
  title  = {SmartAdder: An Analytical--Machine Learning Framework for
            Consistency-Aware Prediction and Multi-Objective Optimization
            of Approximate Adders},
  year   = {2026},
  howpublished = {GitHub repository},
  url    = {https://github.com/Rakat-3/SmartAdder}
}
```

## License and contact

See the repository's `LICENSE` file for the applicable license. Third-party tools and libraries remain subject to their own licenses.

For research questions, reproducibility issues or collaboration, contact **Rakat Murshed** at [rakatmurshed13@gmail.com](mailto:rakatmurshed13@gmail.com), or open an issue on [GitHub](https://github.com/Rakat-3/SmartAdder/issues).

---

*SmartAdder — Connecting analytical circuit knowledge, machine learning and hardware-efficient design.*
