# Figure sources

`dana-kappa-logo.png` is the project logo supplied by the authors on
2026-12-02. The original 1447 × 1087 PNG is retained unchanged and displayed
at 420 pixels wide in the README.

`banner.svg` is editable repository artwork.

`paper_figure1.pdf` is Figure 1 from the authors' current manuscript
(2026-12-01), accompanying [arXiv:2611.38832](https://arxiv.org/abs/2611.38832).
It was checked to be identical to the figure in the published
[arXiv source, version 1](https://arxiv.org/src/2611.38832v1).
`paper_figure1.png` is a 300 dpi rendering of that PDF for GitHub display:

```bash
pdftocairo -png -r 300 -singlefile assets/paper_figure1.pdf assets/paper_figure1
```

The figure shows the DFT follow-up comparison, the literature benchmark,
and measured computational costs under the paper's settings. The full-pool
batch timing is not the startup time of the example inference CLI.

The 58-phase comparison CSV and README table reproduce Table 1 of the
current manuscript, also unchanged from arXiv v1, with DFT and GRACE values checked against the released data
at the four-decimal precision used in the paper. Its DANA column uses
DFT-relaxed input structures. The original `DANA_source_kappa_W_mK`
column in the release CSVs uses source structures and is retained unchanged.
