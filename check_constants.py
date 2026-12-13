"""Exact checks of the constants in the corollary (q = 1/2, a = 2/5, b = 3/5).

Standard library only; all comparisons are between integers or Fractions.
Run: python3 check_constants.py   (exits 0 if every check holds)
"""
from fractions import Fraction as F
from math import ceil

ok = True


def check(name, cond):
    global ok
    ok = ok and cond
    print(("PASS " if cond else "FAIL ") + name)


q, a = F(1, 2), F(2, 5)
b = 1 - a

# lambda: least integer >= 1 with q^(2 lambda + 1) <= (1 - q)/2
lam = 1
while q ** (2 * lam + 1) > (1 - q) / 2:
    lam += 1
check("lambda = 1", lam == 1)

A = F(2 * (lam + 3)) / ((1 - q) * (1 - 2 * a))
c = min(a, 1 / A)
tau = A / c
theta = A * c * (1 / a + q / (1 - a))
p = F((lam + 3) ** 2) / (2 * ((1 + q) * tau + (lam + 3) ** 2))
check("A = 80", A == 80)
check("c = 1/80", c == F(1, 80))
check("tau = 6400", tau == 6400)
check("theta = 10/3", theta == F(10, 3))
check("p = 1/1202", p == F(1, 1202))

# e^theta < 3^(10/3) < 39, since 3^10 < 39^3
check("3^10 < 39^3", 3 ** 10 < 39 ** 3)
bound = 2 * 39 / p ** 2            # > 2 e^theta / p^2
check("2*39/p^2 = 78*1202^2 < 1.13e8", bound == 78 * 1202 ** 2 and bound < F(113, 1) * 10 ** 6)
C_upper = tau * ceil(bound)
check("C(1/2,2/5) <= tau*ceil(78*1202^2) < 1e12", C_upper < 10 ** 12)
print("C upper bound:", C_upper)

# rates stay positive for N >= 2: r = a - c/N >= a - c/2 > 0
check("a - c/2 > 0", a - c / 2 > 0)
# j(a) = j(b) on the coexistence line, and a(1-a) - r(1-r) = eps(1-2a) + eps^2
bad = [N for N in range(2, 50)
       if a * (1 - a) - (a - c / N) * (1 - (a - c / N)) != (c / N) * (1 - 2 * a) + (c / N) ** 2]
check("current identity N=2..49 (failures: %s)" % bad, len(bad) == 0)
# negative control: the identity without the eps^2 term must fail for every N
bad_ctrl = [N for N in range(2, 50)
            if a * (1 - a) - (a - c / N) * (1 - (a - c / N)) != (c / N) * (1 - 2 * a)]
check("negative control trips (wrong identity fails on %d of 48 N)" % len(bad_ctrl), len(bad_ctrl) == 48)
check("j(a) = j(b)", a * (1 - a) == b * (1 - b))
# E W >= 2(lambda+3) N: tau N^2 (1-q)(1-2a) c/N = A c tau/A ... = 2(lambda+3) N
check("tau (1-q)(1-2a) c = 2(lambda+3)", tau * (1 - q) * (1 - 2 * a) * c == 2 * (lam + 3))
# rank failure bound at k = lambda N, N >= 2
check("q^(2 lambda+1)/(1-q) <= 1/2", q ** (2 * lam + 1) / (1 - q) <= F(1, 2))

print("ALL PASS" if ok else "SOME CHECK FAILED")
raise SystemExit(0 if ok else 1)
