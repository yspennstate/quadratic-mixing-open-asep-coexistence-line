# Quadratic mixing for open ASEP on the coexistence line

Yitzchak Shmalo

Elboim and Schmid conjectured that the open asymmetric simple exclusion process on a segment of length N mixes in time of order N^2 on the coexistence line. We prove the upper bound when the boundary rates satisfy Liggett's condition: for every asymmetry q in (0,1) and every left density a in (0,1/2), with right density 1-a, the mixing time is at most C(q,a)N^2 with an explicit constant. For q=1/2 and a=2/5 one may take C=10^12. The proof lowers the left density by order 1/N, which separates the mean currents of two stationary product systems by order N over time N^2. An exponential bound on an ordered list of discrepancies turns this current difference into coalescence, and the change of rates costs a bounded factor.

## Files

- `quadratic-mixing-open-asep-coexistence-line.tex`, [`quadratic-mixing-open-asep-coexistence-line.pdf`](quadratic-mixing-open-asep-coexistence-line.pdf): the paper. The bibliography is inside the .tex; it compiles with pdflatex run twice.
- `check_constants.py`: checks the numerical constants of the proof in exact rational arithmetic (Python 3, standard library only). Run `python check_constants.py`; it prints each check and ends with `ALL PASS`.
- `CHECK.log`: the output of that run.

Archived on Zenodo: https://doi.org/10.5281/zenodo.25143995

Archived on Zenodo: https://doi.org/10.5281/zenodo.25143994 (all versions); current version https://doi.org/10.5281/zenodo.25160141
