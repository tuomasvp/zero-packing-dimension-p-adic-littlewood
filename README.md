# Zero Packing Dimension for Exceptional Slopes in the Fully Inhomogeneous p-Adic Littlewood Problem

**Author:** Tuomas Peronvuo (Independent Researcher)
**Date:** 2026-12-28
**Format:** Standard `amsart` (8 pages, 3-pass pdfLaTeX, 0 warnings, 0 overfull hboxes)

## Summary

8-page standard amsart paper proving packing and Hausdorff dimension zero for the projection E_p (and union over all p) of fully inhomogeneous p-adic Littlewood exceptional slopes, with uniform denominator intervals across all shifts and positive upper Banach density for positive-entropy slopes. Includes explicit AGVY-free ratios R = 96, 303, 1260 at accuracy 1/10 for p = 2, 3, 5 (with printed.py updated to verify the amsart source).

---

## Reproducible Verification

```bash
cd replay
sha256sum -c SHA256SUMS
python3 cells.py > obs.txt && python3 verify.py >> obs.txt && diff -u checks.txt obs.txt && python3 printed.py
```

---

## AI-Assistance Disclosure

Proof exploration, manuscript drafting, multi-role internal mathematical auditing, verification scripting, and LaTeX typesetting were conducted with AI assistance (OpenAI Astra 6.3). The general theorems (Theorems 1, 5, and 10) are proved analytically without computation; the explicit accuracy-1/10 ratios in Proposition 11 rely on the short finite integer check printed in Section 5 and independently verified in the accompanying archive. Independent human peer review and formal historical priority remain unestablished.

---

## Release SHA-256 Digests

* `paper/Zero_Packing_Dimension_for_Exceptional_Slopes_p_Adic_Littlewood.pdf`: `fe95d7ca9484fb0d1ada0cb0839952ce4e522c0355265e13192861fd9c65a2c0`
* `paper/Zero_Packing_Dimension_for_Exceptional_Slopes_p_Adic_Littlewood.tex`: `9263ef0e0d0206a36a7354816247d44e75b73efe44d6101145fcaad3f0087e8d`
* `hexagon/Hexagon_AllShifts_Packing_Dimension_Source.zip`: `107a1e6c6d6b3917f42e1dd197bb9104f2bac4364bc88e7f830c3c551e05d1c3`
* `archive/AllShifts_Packing_Dimension_Replay.zip`: `f5170c7143edbce0051ce8e54459a4a19e8757c32c4db3312042da5e5109cd9d`
