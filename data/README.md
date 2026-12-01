# Crystal–conductivity pairs

Use `grace_low2.csv` for the 1,712 low-κ potential labels and `dft_low2.csv`
for the 58 low-κ DFT labels. Paths are relative to this directory.
All completed labels are in `grace_results.csv` and `dft_results.csv`, with
matching typed JSONL exports. See [data documentation](../docs/DATA.md) for
geometry roles, units, aliases, quality flags, source terms and download links.

`paper_dft58_comparison.csv` reproduces Table 1 of the authors' current
manuscript (2026-12-01), accompanying
[arXiv:2611.38832](https://arxiv.org/abs/2611.38832), at four-decimal precision.
Its DANA predictions use DFT-relaxed input structures; the original
`DANA_source_kappa_W_mK` column uses source structures. These are different
geometry roles. The original release tables remain unchanged.
Paths in the paper-comparison CSV are relative to the repository root.
