# Zero Packing Dimension for Exceptional Slopes in the Fully Inhomogeneous p-Adic Littlewood Problem — Verification Archive

**Author:** Tuomas Peronvuo (Independent Researcher)
**Date:** 2026-12-28

## Quick Verification

```bash
sha256sum -c SHA256SUMS
python3 cells.py > obs.txt && python3 verify.py >> obs.txt && diff -u checks.txt obs.txt && python3 printed.py
```
