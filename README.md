<p align="center">
  <img src="assets/banner.svg" alt="DANA-κ — Distribution-Aware Neighborhood Attention for crystal thermal conductivity" width="1100">
</p>

<p align="center">
  <strong>Accelerated Discovery of Ultralow-Thermal-Conductivity Crystals</strong><br>
  via Structure-to-Property Prediction and Machine-Learning Interatomic Potentials
</p>

<p align="center">
  Xiao-Qi Han · Ze-Feng Gao · Ke-Xin Pang · Peng-Jie Guo · Zhong-Yi Lu
</p>

<p align="center">
  <a href="https://arxiv.org/abs/2611.38832"><img src="https://img.shields.io/badge/arXiv-2611.38832-B31B1B" alt="Paper: arXiv 2611.38832"></a>
  <a href="https://doi.org/10.5281/zenodo.24520420"><img src="https://img.shields.io/badge/Zenodo-10.5281%2Fzenodo.24520420-1682D4" alt="Dataset DOI: 10.5281/zenodo.24520420"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/code-GPL--3.0-5368D5" alt="Code license: GPL-3.0-only"></a>
  <a href="NOTICE.md"><img src="https://img.shields.io/badge/data%20%26%20weights-CC%20BY%204.0-319879" alt="Project data and weights: CC BY 4.0"></a>
  <a href="https://github.com/xqh19970407/DaNa-kappa/actions/workflows/tests.yml"><img src="https://github.com/xqh19970407/DaNa-kappa/actions/workflows/tests.yml/badge.svg" alt="Lightweight checks"></a>
</p>

<p align="center">
  <a href="https://arxiv.org/abs/2611.38832"><strong>Paper</strong></a> ·
  <a href="https://zenodo.org/records/24520420"><strong>Data &amp; models</strong></a> ·
  <a href="#quick-start"><strong>Quick start</strong></a> ·
  <a href="#58-dft-crystal-phases"><strong>58 crystal phases</strong></a> ·
  <a href="#citation"><strong>Citation</strong></a>
</p>

**DANA-κ** predicts 300 K lattice thermal conductivity directly from a crystal
structure. This repository brings together pretrained inference, screening
filters, GRACE phonon transport, VASP validation scripts, and the released
crystal–conductivity data behind the paper.

<table align="center">
  <tr>
    <td align="center"><strong>1,953,259</strong><br>structure predictions</td>
    <td align="center"><strong>58</strong><br>DFT phases with κ &lt; 2</td>
    <td align="center"><strong>29</strong><br>DFT phases with κ &lt; 0.5</td>
    <td align="center"><strong>0.1826</strong><br>lowest DFT κ: CsKAu₂</td>
  </tr>
</table>

Conductivities are in **W m⁻¹ K⁻¹**. Reported values are diagonal averages of
the population-plus-coherence lattice thermal-conductivity tensor; electronic
thermal conductivity is excluded.

## Paper overview

<p align="center">
  <a href="assets/paper_figure1.pdf">
    <img src="assets/paper_figure1.png" alt="Paper Figure 1: DANA predictions versus DFT, literature-model accuracy, and observed computational costs" width="1100">
  </a>
</p>

**Figure 1 from the paper.** DFT follow-up predictions, literature benchmark
accuracy, and computational costs. Click the figure for the vector PDF.
The batch-inference cost is measured over the full-pool prediction run; it is
not the startup time of the example CLI. [Figure source](assets/SOURCES.md)

## What is included

- **Direct prediction:** CIF → atom/line graphs → DANA-κ → positive conductivity.
- **Pretrained models:** independent random, space-group, and low-κ OOD checkpoints.
- **Multilevel screening:** physical-property filters, a computational-budget
  estimate, structure deduplication, GRACE transport, and portable VASP stages.
- **Open results:** CIFs, conductivities, calculation settings, provenance, and
  FC2/FC3 data for the released low-conductivity cohort.

```mermaid
flowchart LR
    A[Crystal structures] --> B[DANA-κ prediction]
    B --> C[Physical and cost filters]
    C --> D[GRACE phonon transport]
    D --> E[DFT validation]
    classDef structure fill:#F0F4FF,stroke:#7B8BC4,color:#1F3153;
    classDef model fill:#EEF8F0,stroke:#69A578,color:#24573C;
    classDef transport fill:#FFF2E3,stroke:#D59A55,color:#68491E;
    class A,C,E structure;
    class B model;
    class D transport;
```

DANA combines **two-pass neighborhood slot attention** with **sum / mean /
max / standard-deviation aggregation** on an ALiEGNN backbone. It uses
LayerNorm in embeddings and line-graph updates, and a smooth pseudo-Huber
training objective. See the [model card](docs/MODEL_CARD.md) for architecture,
checkpoint identities, training data, and evaluation context.

## Quick start

Set up the pinned inference environment in [the installation guide](docs/INSTALL.md),
then run:

```bash
git clone https://github.com/xqh19970407/DaNa-kappa.git
cd DaNa-kappa

python -m pip install --no-deps -e .
python scripts/get_aliegnn.py
python scripts/get_assets.py models

python -m dana_kappa.predict \
  --manifest examples/manifest.csv \
  --checkpoint checkpoints/dana_random_s123.pt \
  --device cpu --batch-size 3 \
  --output predictions.csv
```

For a compatible GPU installation, use `--device cuda:0`. The manifest has
columns `material_id,cif_path`; CIF paths are relative to the manifest.
The pinned ALiEGNN source is fetched separately. An existing checkout can be
passed with `--upstream PATH`.

## Benchmark results

Errors are **MAE of ln κ**, dimensionless. Avg is the unweighted mean across
the three splits.

| Model / source | Random | Space group | Low-κ OOD | Avg ↓ |
|---|---:|---:|---:|---:|
| ALiEGNN — reported benchmark | 0.379 | 0.512 | 1.245 | 0.712 |
| **DANA-κ — released checkpoints** | **0.369672** | **0.479707** | **1.181701** | **0.677027** |

The ALiEGNN row is reported by [Wang et al.](https://arxiv.org/abs/2605.11610).
The three DANA checkpoints were trained independently; they are not an
ensemble. Public test scores informed architecture exploration, so these are
**development benchmark results**. Frozen-weight replay reproduces the
predictions; retraining stability and individual module effects require
separate comparisons. [Validation details](docs/validation.json)

## 58 DFT crystal phases

The paper reports **58 phases with DFT κ < 2**, including **29 below 0.5**.
Every chemical formula below links to its released **DFT-relaxed CIF**.

All values are at **300 K**, in **W m⁻¹ K⁻¹**. The DANA column in this paper
table uses **DFT-relaxed structures as inputs**; GRACE uses its own relaxed
structures. It is distinct from the source-structure predictions in the
original release CSVs.

<!-- BEGIN DFT58 PREVIEW -->
| Crystal phase / CIF | Space group | DANA κ | GRACE κ | DFT κ ↓ |
|---|---:|---:|---:|---:|
| [CsKAu₂](data/structures/dft/dft_CsKAu2_sg225_f916255c.cif) | 225 | 0.2949 | 0.1752 | 0.1826 |
| [SrLaPbAu](data/structures/dft/dft_SrLaPbAu_sg216_40d7405d.cif) | 216 | 0.9532 | 0.3983 | 0.2254 |
| [SrLaSnAu](data/structures/dft/dft_SrLaSnAu_sg216_0af611d8.cif) | 216 | 1.3628 | 0.4636 | 0.3530 |
| [BaPd](data/structures/dft/dft_BaPd_sg221_d27a1b72.cif) | 221 | 6.9368 | 1.5594 | 0.9805 |
| [NaRbS](data/structures/dft/dft_NaRbS_sg187_183d07c3.cif) | 187 | 2.4876 | 1.0222 | 1.1616 |
<!-- END DFT58 PREVIEW -->

<details>
<summary><strong>Show all 58 phases — chemical formula, space group, DANA, GRACE, and DFT</strong></summary>

<!-- BEGIN DFT58 TABLE -->
| Crystal phase / CIF | Space group | DANA κ | GRACE κ | DFT κ ↓ |
|---|---:|---:|---:|---:|
| [CsKAu₂](data/structures/dft/dft_CsKAu2_sg225_f916255c.cif) | 225 | 0.2949 | 0.1752 | 0.1826 |
| [SrLaPbAu](data/structures/dft/dft_SrLaPbAu_sg216_40d7405d.cif) | 216 | 0.9532 | 0.3983 | 0.2254 |
| [CsBaHgSb](data/structures/dft/dft_CsBaHgSb_sg216_60fc0958.cif) | 216 | 0.4670 | 0.3831 | 0.2626 |
| [CsKAuBr](data/structures/dft/dft_CsKAuBr_sg216_24f8f2ae.cif) | 216 | 0.2492 | 0.1824 | 0.2657 |
| [CsKRbSb](data/structures/dft/dft_CsKRbSb_sg216_155038b3.cif) | 216 | 0.3638 | 0.3996 | 0.2675 |
| [CsRbAu₂](data/structures/dft/dft_CsRbAu2_sg225_635208cc.cif) | 225 | 0.2488 | 0.2307 | 0.2736 |
| [KNaHgTe](data/structures/dft/dft_KNaHgTe_sg216_91e0532e.cif) | 216 | 0.7703 | 0.3562 | 0.2849 |
| [CsKNaSb](data/structures/dft/dft_CsKNaSb_sg216_88d5b8e2.cif) | 216 | 0.3686 | 0.4339 | 0.2925 |
| [Rb₂HgS](data/structures/dft/dft_Rb2HgS_sg225_9b003aad.cif) | 225 | 0.7270 | 0.2167 | 0.3078 |
| [NaTlHgTe](data/structures/dft/dft_NaTlHgTe_sg216_4e8215b8.cif) | 216 | 0.6223 | 0.3430 | 0.3212 |
| [K₂HgSe](data/structures/dft/dft_K2HgSe_sg225_13c23947.cif) | 225 | 0.7505 | 0.3288 | 0.3309 |
| [Cs₂AuI](data/structures/dft/dft_Cs2AuI_sg225_68d1bb11.cif) | 225 | 0.3376 | 0.1561 | 0.3350 |
| [CaLaPbAu](data/structures/dft/dft_CaLaPbAu_sg216_e7b8bdd0.cif) | 216 | 1.0178 | 0.5359 | 0.3456 |
| [SrLaSnAu](data/structures/dft/dft_SrLaSnAu_sg216_0af611d8.cif) | 216 | 1.3628 | 0.4636 | 0.3530 |
| [CsRbAuCl](data/structures/dft/dft_CsRbAuCl_sg216_1e8f28d3.cif) | 216 | 0.2674 | 0.1794 | 0.3675 |
| [Cs₂AuCl](data/structures/dft/dft_Cs2AuCl_sg225_85fd5ee9.cif) | 225 | 0.2445 | 0.3452 | 0.3920 |
| [RbSrHgBi](data/structures/dft/dft_RbSrHgBi_sg216_da03ebcc.cif) | 216 | 0.4119 | 0.3438 | 0.3953 |
| [RbBaHgSb](data/structures/dft/dft_RbBaHgSb_sg216_caa6478e.cif) | 216 | 0.4562 | 0.6323 | 0.3986 |
| [KRbI₂](data/structures/dft/dft_KRbI2_sg225_1fd7c081.cif) | 225 | 0.3971 | 0.4888 | 0.4064 |
| [RbSrHgSb](data/structures/dft/dft_RbSrHgSb_sg216_9a82d4ba.cif) | 216 | 0.6051 | 0.5076 | 0.4102 |
| [Rb₂AuBr](data/structures/dft/dft_Rb2AuBr_sg225_f6df3cf9.cif) | 225 | 0.4176 | 0.1869 | 0.4188 |
| [BaNaHgSb](data/structures/dft/dft_BaNaHgSb_sg216_a9e9536d.cif) | 216 | 0.9529 | 0.5063 | 0.4368 |
| [NaHgAsPb](data/structures/dft/dft_NaHgAsPb_sg216_7fd96e0e.cif) | 216 | 0.7163 | 0.2298 | 0.4437 |
| [Cs₂AuBr](data/structures/dft/dft_Cs2AuBr_sg225_4d58024b.cif) | 225 | 0.2705 | 0.2137 | 0.4451 |
| [Cs₂AgBr](data/structures/dft/dft_Cs2AgBr_sg225_932b710a.cif) | 225 | 0.3753 | 0.1803 | 0.4573 |
| [KNaTlBi](data/structures/dft/dft_KNaTlBi_sg216_47a037d0.cif) | 216 | 0.6315 | 0.3800 | 0.4677 |
| [MgTlBi](data/structures/dft/dft_MgTlBi_sg216_df8272f9.cif) | 216 | 0.8394 | 0.4663 | 0.4739 |
| [NaSnHgSb](data/structures/dft/dft_NaSnHgSb_sg216_4f7b93c4.cif) | 216 | 0.9297 | 0.2345 | 0.4851 |
| [PbCl₂](data/structures/dft/dft_PbCl2_sg225_10be6963.cif) | 225 | 1.5372 | 0.4992 | 0.4967 |
| [CaInGaHg](data/structures/dft/dft_CaInGaHg_sg216_96323446.cif) | 216 | 0.8996 | 0.4647 | 0.5075 |
| [KBaHgBi](data/structures/dft/dft_KBaHgBi_sg216_561ce354.cif) | 216 | 0.4409 | 0.4851 | 0.5209 |
| [RbAu](data/structures/dft/dft_RbAu_sg187_efcc495c.cif)* | 187 | 0.7862 | 0.4919 | 0.5295 |
| [KBaCdBi](data/structures/dft/dft_KBaCdBi_sg216_9cfa4fa2.cif) | 216 | 0.3511 | 0.5011 | 0.5553 |
| [BaCaHgGe](data/structures/dft/dft_BaCaHgGe_sg216_ec71d23a.cif) | 216 | 1.4819 | 0.5202 | 0.5789 |
| [CaTlCdIn](data/structures/dft/dft_CaTlCdIn_sg216_e3458d7d.cif) | 216 | 0.8602 | 0.3543 | 0.6117 |
| [CsRbCl₂](data/structures/dft/dft_CsRbCl2_sg225_8016d313.cif) | 225 | 0.5874 | 0.7282 | 0.6143 |
| [LuMgSnAu](data/structures/dft/dft_LuMgSnAu_sg216_92d6904a.cif) | 216 | 2.4684 | 0.5133 | 0.6145 |
| [KCaHgSb](data/structures/dft/dft_KCaHgSb_sg216_d13fbfe1.cif) | 216 | 0.9615 | 0.5824 | 0.6195 |
| [KBaNaSn](data/structures/dft/dft_KBaNaSn_sg216_1688e48a.cif) | 216 | 0.3952 | 0.5505 | 0.6860 |
| [CsKS](data/structures/dft/dft_CsKS_sg216_8fe71031.cif) | 216 | 2.3229 | 1.2557 | 0.7313 |
| [KNa₂As](data/structures/dft/dft_KNa2As_sg225_f395e209.cif) | 225 | 0.9372 | 0.7390 | 0.7428 |
| [NaLaBiAu](data/structures/dft/dft_NaLaBiAu_sg216_a6173c8e.cif) | 216 | 0.9871 | 0.6001 | 0.8086 |
| [Rb₂Pd](data/structures/dft/dft_Rb2Pd_sg225_e528f0e9.cif) | 225 | 1.0611 | 1.1227 | 0.8137 |
| [BaBrCl](data/structures/dft/dft_BaBrCl_sg216_436db387.cif) | 216 | 2.1440 | 1.0957 | 0.8395 |
| [RbTlS](data/structures/dft/dft_RbTlS_sg156_7f003398.cif)† | 156 | 0.6623 | 0.7061 | 0.8947 |
| [BaPd](data/structures/dft/dft_BaPd_sg221_d27a1b72.cif) | 221 | 6.9368 | 1.5594 | 0.9805 |
| [TlBiPb](data/structures/dft/dft_TlBiPb_sg216_618c4d8d.cif) | 216 | 1.3556 | 0.2352 | 1.0370 |
| [CsAg](data/structures/dft/dft_CsAg_sg225_668b2c11.cif) | 225 | 1.1128 | 1.7481 | 1.1321 |
| [KNa₂Bi](data/structures/dft/dft_KNa2Bi_sg225_0758baa6.cif) | 225 | 0.9891 | 1.3101 | 1.1494 |
| [NaRbS](data/structures/dft/dft_NaRbS_sg187_183d07c3.cif) | 187 | 2.4876 | 1.0222 | 1.1616 |
| [RbBaBi](data/structures/dft/dft_RbBaBi_sg216_a7e9797c.cif) | 216 | 1.9531 | 0.8547 | 1.2662 |
| [CsAgS](data/structures/dft/dft_CsAgS_sg187_fc7c8e70.cif) | 187 | 2.4202 | 0.8967 | 1.2691 |
| [CsAgSe](data/structures/dft/dft_CsAgSe_sg187_e7e83c17.cif) | 187 | 3.7507 | 1.2736 | 1.2892 |
| [RbAgS](data/structures/dft/dft_RbAgS_sg187_3dbe6c4b.cif) | 187 | 1.8099 | 1.1709 | 1.3198 |
| [SrIBr](data/structures/dft/dft_SrIBr_sg156_c07d8553.cif) | 156 | 1.6212 | 1.4585 | 1.3594 |
| [RbBaAs](data/structures/dft/dft_RbBaAs_sg216_344b3391.cif) | 216 | 2.9884 | 1.1680 | 1.4524 |
| [Sr₂ZnSi](data/structures/dft/dft_Sr2ZnSi_sg225_b27cd806.cif) | 225 | 1.7409 | 1.9358 | 1.5517 |
| [BaTlP](data/structures/dft/dft_BaTlP_sg156_b2bf742e.cif)† | 156 | 3.2687 | 1.6639 | 1.9037 |
<!-- END DFT58 TABLE -->

</details>

Download the [paper comparison CSV](data/paper_dft58_comparison.csv),
[original DFT labels](data/dft_low2.csv), or
[per-material DFT settings](data/dft_parameters_58.csv).
`*` marks RbAu's conditional acoustic acceptance; `†` marks small negative
frequencies on denser paths for RbTlS and BaTlP. These are completed screening
calculations, with quality annotations; materialwise convergence validation
is not claimed. [Data definitions and quality flags](docs/DATA.md)

## Data and pretrained models

The complete release is hosted on [Zenodo, v1](https://zenodo.org/records/24520420).
Small structures and tables are also included in this repository.

| Resource | Contents | Download |
|---|---|---|
| **CIFs & results** | 1,712 positive low-κ GRACE structures, 60 completed DFT structures, and result tables | [5.4 MB](https://zenodo.org/records/24520420/files/dana-kappa-cifs-results-v0.1.0.zip?download=1) |
| **DANA checkpoints** | Random, space-group, and low-κ OOD models | [260.0 MB](https://zenodo.org/records/24520420/files/dana-kappa-models-v0.1.0.zip?download=1) |
| **Full-pool predictions** | DANA predictions for 1,953,259 source records | [208.4 MB](https://zenodo.org/records/24520420/files/dana-kappa-fullpool-predictions-v0.1.0.zip?download=1) |
| **DFT force constants** | FC2/FC3 and reference transport outputs for 58 low-κ phases | [286.2 MB](https://zenodo.org/records/24520420/files/dana-kappa-dft58-force-constants-v0.1.0.zip?download=1) |

```bash
python scripts/get_assets.py models
python scripts/get_assets.py predictions --dest downloads/fullpool
python scripts/get_assets.py force_constants --dest downloads/dft58
python scripts/get_assets.py data --dest downloads/cifs-results
```

The downloader verifies SHA256 before extraction. An existing archive can be
used with `--archive /path/to/file.zip`.
[Asset manifest and checksums](configs/assets.json) ·
[Data and provenance](docs/DATA.md)

The release contains 4,724 GRACE results and 60 DFT results overall. The
positive low-κ subsets contain 1,712 GRACE records and 58 DFT phases.
Thirteen zero-valued GRACE results are excluded from the positive subset.
Records from the source collections are not globally deduplicated compositions.

## Screening and transport workflows

```bash
# Candidate prioritization with source-property metadata
python -m dana_kappa.screen predictions.csv \
  --metadata examples/metadata.csv --dana-threshold 8 --output selected.csv

# GRACE: structure relaxation → force constants → thermal conductivity
python -m dana_kappa.grace examples/BaPd.source.cif \
  --output runs/BaPd_grace --device cpu --threads 4

# Prepare an independent VASP validation project
python -m dana_kappa.vasp --phase prepare \
  --cif examples/CsKAu2.source.cif --workdir runs/CsKAu2_dft \
  --potcar-root /path/to/your/PAW_PBE \
  --paw-map configs/paw_example_CsKAu2.json
```

GRACE and VASP use separate environments. Subsequent VASP phases, archived
force-constant transport, deduplication, and budget formulas are documented in
[WORKFLOWS.md](docs/WORKFLOWS.md). The scripts prepare and execute local
workflow stages; they do not automatically submit remote jobs.

## Documentation

| Guide | Topics |
|---|---|
| [Installation](docs/INSTALL.md) | Pinned inference, GRACE, and DFT environments |
| [Model card](docs/MODEL_CARD.md) | Architecture, training data, checkpoints, evaluation, and limits |
| [Workflows](docs/WORKFLOWS.md) | Inference, filtering, budgets, deduplication, GRACE, and VASP |
| [Data](docs/DATA.md) | Geometry roles, labels, quality annotations, source terms, and provenance |
| [Validation](docs/validation.json) | Frozen-model replay and release checks |

## Citation

If you use DANA-κ or these workflows and datasets, please cite our paper:

```bibtex
@misc{han2026accelerateddiscoveryultralowthermalconductivitycrystals,
      title={Accelerated Discovery of Ultralow-Thermal-Conductivity Crystals via Structure-to-Property Prediction and Machine-Learning Interatomic Potentials},
      author={Xiao-Qi Han and Ze-Feng Gao and Ke-Xin Pang and Peng-Jie Guo and Zhong-Yi Lu},
      year={2026},
      eprint={2611.38832},
      archivePrefix={arXiv},
      primaryClass={cond-mat.mtrl-sci},
      url={https://arxiv.org/abs/2611.38832},
}
```

[Paper BibTeX](docs/PAPER_CITATION.bib) ·
[Dataset citation](docs/DATA_CITATION.bib) ·
[GitHub citation metadata](CITATION.cff)

Please also cite the upstream datasets and models used in your experiments;
the relevant sources are listed in the documentation.

## License

**Code:** GPL-3.0-only. **Project-generated labels and DANA weights:** CC BY 4.0.
Source structures and external models retain their original terms.
VASP executables, PAW files, and GRACE model weights are not redistributed.
See [LICENSE](LICENSE) and [NOTICE.md](NOTICE.md).

---

中文：本仓库提供DANA-κ预训练推理、多层级材料筛选流程，以及1712条低κ GRACE记录和
58种低κ DFT晶体相的结构与结果。上方完整材料表可展开查看，每个化学式均链接对应的DFT优化结构。
