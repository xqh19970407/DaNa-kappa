#!/usr/bin/env python3
"""Render the paper's 58-phase comparison into README; no inference is run."""
import csv
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]


def render(rows):
    lines=['| Crystal phase / CIF | Space group | DANA κ | GRACE κ | DFT κ ↓ |',
           '|---|---:|---:|---:|---:|']
    for row in rows:
        formula=row['formula'].translate(str.maketrans('0123456789','₀₁₂₃₄₅₆₇₈₉'))
        annotation='*' if 'conditional_acoustic_acceptance' in row['quality_annotation'] else ''
        if 'small_negative_frequency_on_dense_path' in row['quality_annotation']:annotation+='†'
        lines.append('| '+' | '.join([
            f"[{formula}]({row['dft_cif_path']}){annotation}",row['spacegroup'],
            row['DANA_DFT_relaxed_kappa_W_mK'],row['GRACE_kappa_W_mK'],row['DFT_kappa_W_mK']])+' |')
    return '\n'.join(lines)


def replace(text,name,value):
    start=f'<!-- BEGIN {name} -->';end=f'<!-- END {name} -->'
    before,remainder=text.split(start,1);_,after=remainder.split(end,1)
    return before+start+'\n'+value+'\n'+end+after


def main():
    with (ROOT/'data/paper_dft58_comparison.csv').open() as handle:rows=list(csv.DictReader(handle))
    rows.sort(key=lambda r:float(r['DFT_kappa_W_mK']))
    assert len(rows)==58
    assert len({(r['formula'],r['spacegroup']) for r in rows})==58
    assert all((ROOT/r['dft_cif_path']).is_file() for r in rows)
    selected={'CsKAu2','SrLaPbAu','SrLaSnAu','BaPd','NaRbS'}
    text=(ROOT/'README.md').read_text()
    text=replace(text,'DFT58 PREVIEW',render([r for r in rows if r['formula'] in selected]))
    text=replace(text,'DFT58 TABLE',render(rows))
    (ROOT/'README.md').write_text(text)
    print('README updated: five examples and the full 58-phase paper table.')


if __name__=='__main__':main()
