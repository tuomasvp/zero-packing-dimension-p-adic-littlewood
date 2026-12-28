#!/usr/bin/env python3
"""Execute the exact code printed in the manuscript, checked against a literal copy."""
from pathlib import Path
from math import gcd
assert __debug__
s=Path(__file__).with_name('Zero_Packing_Dimension_for_Exceptional_Slopes_p_Adic_Littlewood.tex').read_text()
code=s.split(r'\begin{verbatim}')[1].split(r'\end{verbatim}')[0].strip()
printed='''for M,Q in [(32,47),(27,100),(125,251)]:
    for a in range(M):
        cells = set()
        for q in range(-Q,Q+1):
            if abs(q) < 2: continue
            c = (-239*q) % 577
            d = (577*gcd(q+a,M)-1)//(5*(2*abs(q)+1))
            cells.update(j % 577 for j in range(c-d,c+d))
        assert len(cells) == 577'''
assert code==printed
for M,Q in [(32,47),(27,100),(125,251)]:
    for a in range(M):
        cells = set()
        for q in range(-Q,Q+1):
            if abs(q) < 2: continue
            c = (-239*q) % 577
            d = (577*gcd(q+a,M)-1)//(5*(2*abs(q)+1))
            cells.update(j % 577 for j in range(c-d,c+d))
        assert len(cells) == 577
print("Verified the code from Proposition 11.")

