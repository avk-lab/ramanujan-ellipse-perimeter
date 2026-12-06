# An improvement of Ramanujan's second formula for the perimeter of an ellipse

**Alain Van Kerckhoven** (GitHub: avk-lab). French original: 23 July 2025. English version: 29 November 2026.

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24890501.svg)](https://doi.org/10.5281/zenodo.24890501)

**How to cite.** Van Kerckhoven, A. (2026). *An improvement of Ramanujan's second formula for the perimeter of an ellipse*. Zenodo. https://doi.org/10.5281/zenodo.24890501

Paper: [`paper/ramanujan-ellipse-perimeter.pdf`](paper/ramanujan-ellipse-perimeter.pdf) (5 pages).

Ramanujan's second approximation of the perimeter of an ellipse with semi-axes a ≥ b,

    P_R2 = π(a+b) [1 + 3h / (10 + √(4−3h))],   h = ((a−b)/(a+b))²,

is extremely accurate, but it underestimates the perimeter and tends to 4a·(14π/44) instead of 4a as b → 0.
The paper adds two correction terms,

    P★ = π(a+b) [1 + 3h / (10 + √(4−3h)) + C t(h)⁶ + B hᵖ (1−h)² ln(1−h)],
    t(h) = √(4−3h) − 2,   C = 4/π − 14/11,   B = −1/(8π),   p ≥ 6 (p = 6 in the computations),

which restore the limit 4a and the logarithmic term of the exact asymptotics, without changing the series in h
through h⁵.

**Result.** For very elongated ellipses (b/a < 0.0125) the new formula is much more accurate (relative error
1.3·10⁻⁵ instead of −3.8·10⁻⁴ at b/a = 10⁻³). For nearly circular ellipses (b/a > 0.70) the two formulas are
practically equivalent. In between, Ramanujan's formula is more accurate.

## Contents

```
paper/  ramanujan-ellipse-perimeter.tex, .pdf   the paper (figures drawn with pgfplots from errors.dat)
        errors.dat                              relative errors of both formulas, 241 values of b/a
code/   ramanujan_ellipse.py                    exact perimeter by the AGM in 60-digit arithmetic, both formulas
```

## Reproducing

Python 3, standard library only:

```bash
cd code
python3 ramanujan_ellipse.py          # table of relative errors for p = 6..12, and series coefficients in h
python3 ramanujan_ellipse.py curves   # writes errors.dat (data of the two figures)
```

## About this version

The English version was prepared with the help of Claude Code (model claude-opus-5-5). The numerical values were
recomputed in 60-digit arithmetic, and a few points of the French original were corrected; they are listed at the end
of the paper.

## License

Paper and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code: MIT (see `LICENSE`).
