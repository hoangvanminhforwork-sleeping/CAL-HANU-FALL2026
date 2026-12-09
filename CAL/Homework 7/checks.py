#!/usr/bin/env python
r"""
SymPy verification of every answer in `Answers.md` for
`D:\HANU_FIT\Mathematics\CAL\Homework 7.pdf` (Problem Set 7: Derivatives, L'Hospital's Rule).

Run with:
    D:\\HANU_FIT\\NCKH\\Culinary_CSI_Translation_Though_Dynamic_Fact_Insertion\\research-scale-100k\\.venv\\Scripts\\python.exe checks.py

Strategy
--------
* Explicit derivatives: assert simplify(diff(f(x),x) - claimed) == 0.
* Implicit derivatives: solve F(x,y)=0 for y' and y'' via the standard formulas
        y'   = -F_x / F_y
        y''  = -(F_xx + 2 F_xy y' + F_yy (y')^2) / F_y
  and assert that the claimed expression satisfies the differentiated equation.
* Limits: compare with limit() (and confirm one-sided where it matters).
* Differentials: dy = f'(x0) * dx by direct substitution.

One PASS/FAIL line per check, then a summary count.
"""
import sympy as sp

x, y, h, a, b, k, t = sp.symbols("x y h a b k t", real=True)
FAILS = []
NCHECK = [0]


def check(name, cond):
    """Record one check."""
    ok = bool(cond)
    NCHECK[0] += 1
    if not ok:
        FAILS.append(name)
    print(("PASS  " if ok else "FAIL  ") + name)


def same(expr, zero=0):
    """True iff expr simplifies to zero (symbolically)."""
    try:
        return sp.simplify(sp.together(sp.expand(expr - zero))) == 0
    except Exception:
        return False


def dcheck(name, f, claimed):
    """f is a sympy expression in x; claimed is the claimed derivative."""
    check(name, same(sp.diff(f, x), claimed))


def yp_of(F):
    """y' from F(x,y)=0."""
    return sp.simplify(-sp.diff(F, x) / sp.diff(F, y))


def ypp_of(F):
    """y'' from F(x,y)=0 (expressed in x and y)."""
    Fx, Fy = sp.diff(F, x), sp.diff(F, y)
    Fxx, Fxy, Fyy = sp.diff(F, x, 2), sp.diff(F, x, y), sp.diff(F, y, 2)
    yp = -Fx / Fy
    return sp.simplify(-(Fxx + 2 * Fxy * yp + Fyy * yp**2) / Fy)


# =====================================================================
# CHAPTER 2
# =====================================================================
print("--- Chapter 2 ---")

# 1. y = x^2/2 -------------------------------------------------------
f1 = x**2 / 2
check("1(a) average rate of change on [3,4] = 7/2",
      same((f1.subs(x, 4) - f1.subs(x, 3)) / (4 - 3), sp.Rational(7, 2)))
check("1(b) instantaneous rate at x=3 is 3",
      same(sp.diff(f1, x).subs(x, 3), 3))
check("1(c) instantaneous rate at general x is x",
      same(sp.diff(f1, x), x))

# 3. f(x) = x^2+1 ---------------------------------------------------
f3 = x**2 + 1
check("3(a) slope of tangent at general x is 2x", same(sp.diff(f3, x), 2 * x))
check("3(b) slope of tangent at x=2 is 4", same(sp.diff(f3, x).subs(x, 2), 4))

# 8. piecewise -------------------------------------------------------
# continuity: f(1) = 0, left limit 0, right limit k(x-1) -> 0 for every k
check("8(a) f(1)=0", same((x**2 - 1).subs(x, 1), 0))
check("8(a) left limit at 1 is 0", same(sp.limit(x**2 - 1, x, 1, "-"), 0))
check("8(a) right limit at 1 is 0 for every k",
      same(sp.limit(k * (x - 1), x, 1, "+"), 0))
# differentiability: left derivative 2, right derivative k
check("8(b) left derivative at 1 is 2",
      same(sp.limit((((1 + h) ** 2 - 1) - 0) / h, h, 0, "-"), 2))
check("8(b) right derivative at 1 is k",
      same(sp.limit((k * (1 + h - 1) - 0) / h, h, 0, "+"), k))
check("8(b) equality of one-sided derivatives forces k=2",
      sp.solve(sp.Eq(2, k), k) == [2])

# 27. given f(1)=1, g(1)=-2, f'(1)=3, g'(1)=-1 ----------------------
F1, G1, Fp1, Gp1 = 1, -2, 3, -1
check("27(a) (fg)'(1) = -7", same(Fp1 * G1 + F1 * Gp1, -7))
check("27(b) (f/g)'(1) = -5/4",
      same((Fp1 * G1 - F1 * Gp1) / G1**2, sp.Rational(-5, 4)))
check("27(c) (d/dx)sqrt(f) at 1 = 3/2",
      same(Fp1 / (2 * sp.sqrt(F1)), sp.Rational(3, 2)))
check("27(d) d/dx[f(1)g'(1)] = 0 (constant)",
      same(sp.diff(sp.Integer(F1 * Gp1), x), 0))

# 29(a) f = x^8 - 3 sqrt(x) + 5 x^-3 --------------------------------
f29a = x**8 - 3 * sp.sqrt(x) + 5 * x**-3
dcheck("29(a) f' = 8x^7 - 3/(2 sqrt x) - 15/x^4",
       f29a, 8 * x**7 - sp.Rational(3, 2) / sp.sqrt(x) - 15 / x**4)

# 29(b) f = (2x+1)^101 (5x^2-7) ------------------------------------
f29b = (2 * x + 1) ** 101 * (5 * x**2 - 7)
dcheck("29(b) f' = (2x+1)^100 (1030x^2+10x-1414)",
       f29b, (2 * x + 1) ** 100 * (1030 * x**2 + 10 * x - 1414))
# also the unsimplified product-rule form
check("29(b) unexpanded product-rule form",
      same(sp.diff(f29b, x),
           202 * (2 * x + 1) ** 100 * (5 * x**2 - 7)
           + 10 * x * (2 * x + 1) ** 101))

# 30(a) f = sin x + 2 cos^3 x --------------------------------------
f30a = sp.sin(x) + 2 * sp.cos(x) ** 3
dcheck("30(a) f' = cos x - 6 sin x cos^2 x",
       f30a, sp.cos(x) - 6 * sp.sin(x) * sp.cos(x) ** 2)

# 30(b) f = (1+sec x)(x^2 - tan x) ----------------------------------
f30b = (1 + sp.sec(x)) * (x**2 - sp.tan(x))
dcheck("30(b) f' = sec x tan x (x^2-tan x) + (1+sec x)(2x-sec^2 x)",
       f30b, sp.sec(x) * sp.tan(x) * (x**2 - sp.tan(x))
       + (1 + sp.sec(x)) * (2 * x - sp.sec(x) ** 2))

# 31(a) f = sqrt(3x+1) (x-1)^2 --------------------------------------
f31a = sp.sqrt(3 * x + 1) * (x - 1) ** 2
dcheck("31(a) f' = 3(x-1)^2/(2 sqrt(3x+1)) + 2(x-1) sqrt(3x+1)",
       f31a, 3 * (x - 1) ** 2 / (2 * sp.sqrt(3 * x + 1))
       + 2 * (x - 1) * sp.sqrt(3 * x + 1))
dcheck("31(a) simplified f' = (x-1)(15x+1)/(2 sqrt(3x+1))",
       f31a, (x - 1) * (15 * x + 1) / (2 * sp.sqrt(3 * x + 1)))

# 31(b) f = ((3x+1)/x^2)^3 ------------------------------------------
f31b = ((3 * x + 1) / x**2) ** 3
dcheck("31(b) f' = -3(3x+1)^2(3x+2)/x^7",
       f31b, -3 * (3 * x + 1) ** 2 * (3 * x + 2) / x**7)

# =====================================================================
# CHAPTER 3
# =====================================================================
print("--- Chapter 3 ---")

# 3. 1/y + 1/x = 1 --------------------------------------------------
F3 = 1 / y + 1 / x - 1
yp3 = yp_of(F3)
check("3  implicit y' = -y^2/x^2", same(yp3, -(y**2) / x**2))
# consistency: y = x/(x-1)
check("3  cross-check y = x/(x-1) gives y' = -1/(x-1)^2",
      same(sp.diff(x / (x - 1), x), -1 / (x - 1) ** 2))
check("3  -y^2/x^2 at y=x/(x-1) equals -1/(x-1)^2",
      same((-(y**2) / x**2).subs(y, x / (x - 1)), -1 / (x - 1) ** 2))

# 4. x^3 - y^3 = 6xy ------------------------------------------------
F4 = x**3 - y**3 - 6 * x * y
yp4claim = (x**2 - 2 * y) / (y**2 + 2 * x)
check("4  implicit y' = (x^2-2y)/(y^2+2x)", same(yp_of(F4), yp4claim))

# 7. 3x^2 - 4y^2 = 7  (second derivative) ---------------------------
F7 = 3 * x**2 - 4 * y**2 - 7
check("7  y' = 3x/(4y)", same(yp_of(F7), 3 * x / (4 * y)))
ypp7 = ypp_of(F7)
check("7  y'' = 3(4y^2-3x^2)/(16y^3)", same(ypp7, 3 * (4 * y**2 - 3 * x**2) / (16 * y**3)))
# the textbook form -21/(16y^3) is valid only ON the curve 3x^2-4y^2=7, i.e.
# after using 3x^2 = 4y^2+7.  Reduce the difference modulo that constraint:
_red7 = sp.expand((ypp7 + 21 / (16 * y**3)) * 16 * y**3).subs(x**2, (4 * y**2 + 7) / 3)
check("7  y'' = -21/(16y^3) on the curve 3x^2-4y^2=7", same(_red7, 0))

# 8. 2xy - y^2 = 3  (second derivative) -----------------------------
F8 = 2 * x * y - y**2 - 3
check("8  y' = y/(y-x)", same(yp_of(F8), y / (y - x)))
ypp8 = ypp_of(F8)
check("8  y'' = y(y-2x)/(y-x)^3", same(ypp8, y * (y - 2 * x) / (y - x) ** 3))

# 15. logarithmic expansion -----------------------------------------
f15 = sp.log((x + 1) * (x + 2) ** 2 / ((x + 3) ** 3 * (x + 4) ** 4))
dcheck("15 y' = 1/(x+1)+2/(x+2)-3/(x+3)-4/(x+4)",
       f15, 1 / (x + 1) + 2 / (x + 2) - 3 / (x + 3) - 4 / (x + 4))

# 17-28, 31, 32 -----------------------------------------------------
dcheck("17 y = ln(2x) -> y' = 1/x", sp.log(2 * x), 1 / x)
dcheck("18 y = (ln x)^2 -> y' = 2 ln x / x", sp.log(x) ** 2, 2 * sp.log(x) / x)
dcheck("19 y = (ln x + 1)^(1/3) -> y' = 1/(3x(ln x+1)^(2/3))",
       (sp.log(x) + 1) ** sp.Rational(1, 3),
       1 / (3 * x * (sp.log(x) + 1) ** sp.Rational(2, 3)))
dcheck("20 y = ln((x+1)^(1/3)) -> y' = 1/(3(x+1))",
       sp.log((x + 1) ** sp.Rational(1, 3)), 1 / (3 * (x + 1)))
dcheck("21 y = log10(ln x) -> y' = 1/(x ln x ln 10)",
       sp.log(sp.log(x), 10), 1 / (x * sp.log(x) * sp.log(10)))
dcheck("22 y = (1+log10 x)/(1-log10 x) -> y' = 2/(x ln10 (1-log10 x)^2)",
       (1 + sp.log(x, 10)) / (1 - sp.log(x, 10)),
       2 / (x * sp.log(10) * (1 - sp.log(x, 10)) ** 2))
dcheck("23 y = ln(x^(3/2) sqrt(1+x^4)) -> y' = 3/(2x) + 2x^3/(1+x^4)",
       sp.log(x ** sp.Rational(3, 2) * sp.sqrt(1 + x**4)),
       3 / (2 * x) + 2 * x**3 / (1 + x**4))
dcheck("24 y = ln(sqrt(x) cos x/(1+x^2)) -> y' = 1/(2x) - tan x - 2x/(1+x^2)",
       sp.log(sp.sqrt(x) * sp.cos(x) / (1 + x**2)),
       1 / (2 * x) - sp.tan(x) - 2 * x / (1 + x**2))
dcheck("25 y = e^(ln(x^2+1)) -> y' = 2x",
       sp.exp(sp.log(x**2 + 1)), 2 * x)
dcheck("26 y = ln((1+e^x+e^2x)/(1-e^3x)) -> y' = (e^x+2e^2x)/(1+e^x+e^2x) + 3e^3x/(1-e^3x)",
       sp.log((1 + sp.exp(x) + sp.exp(2 * x)) / (1 - sp.exp(3 * x))),
       (sp.exp(x) + 2 * sp.exp(2 * x)) / (1 + sp.exp(x) + sp.exp(2 * x))
       + 3 * sp.exp(3 * x) / (1 - sp.exp(3 * x)))
dcheck("27 y = 2x e^sqrt(x) -> y' = e^sqrt(x)(2+sqrt(x))",
       2 * x * sp.exp(sp.sqrt(x)), sp.exp(sp.sqrt(x)) * (2 + sp.sqrt(x)))
dcheck("28 y = a/(1+b e^-x) -> y' = a b e^-x/(1+b e^-x)^2",
       a / (1 + b * sp.exp(-x)),
       a * b * sp.exp(-x) / (1 + b * sp.exp(-x)) ** 2)
dcheck("31 y = x^(e^x) -> y' = x^(e^x) e^x (ln x + 1/x)",
       x ** sp.exp(x), x ** sp.exp(x) * sp.exp(x) * (sp.log(x) + 1 / x))
dcheck("32 y = (1+x)^(1/x) -> y' = (1+x)^(1/x)/x^2 [x/(1+x) - ln(1+x)]",
       (1 + x) ** (1 / x),
       (1 + x) ** (1 / x) / x**2 * (x / (1 + x) - sp.log(1 + x)))

# 35, 36 logarithmic differentiation ---------------------------------
dcheck("35 y = x^3/sqrt(x^2+1) -> y' = x^2(2x^2+3)/(x^2+1)^(3/2)",
       x**3 / sp.sqrt(x**2 + 1),
       x**2 * (2 * x**2 + 3) / (x**2 + 1) ** sp.Rational(3, 2))
dcheck("36 y = ((x^2-1)/(x^2+1))^(1/3) -> y' = ((x^2-1)/(x^2+1))^(1/3) * 4x/(3(x^4-1))",
       ((x**2 - 1) / (x**2 + 1)) ** sp.Rational(1, 3),
       ((x**2 - 1) / (x**2 + 1)) ** sp.Rational(1, 3) * 4 * x / (3 * (x**4 - 1)))

# 55-58 limits ------------------------------------------------------
check("55 lim_{x->+oo}(e^x - x^2) = +oo",
      sp.limit(sp.exp(x) - x**2, x, sp.oo) is sp.oo)
# e^x - x^2 dominates: show x^2/e^x -> 0 so the difference -> +oo
check("55 auxiliary x^2 e^-x -> 0", sp.limit(x**2 * sp.exp(-x), x, sp.oo) == 0)
check("56 lim_{x->1} sqrt(ln x/(x^4-1)) = 1/2",
      same(sp.limit(sp.sqrt(sp.log(x) / (x**4 - 1)), x, 1, "+"), sp.Rational(1, 2)))
check("56 inner ratio (ln x)/(x^4-1) -> 1/4 (l'Hospital)",
      same(sp.limit(sp.log(x) / (x**4 - 1), x, 1, "+"), sp.Rational(1, 4)))
check("57 lim_{x->0} x^2 e^x / sin^2(3x) = 1/9",
      same(sp.limit(x**2 * sp.exp(x) / sp.sin(3 * x) ** 2, x, 0), sp.Rational(1, 9)))
check("58 lim_{x->0}(a^x-1)/x = ln a",
      same(sp.limit((a**x - 1) / x, x, 0), sp.log(a)))

# 59 differentials --------------------------------------------------
# (a) y = 1/(x-1), x: 2 -> 1.5
ya = 1 / (x - 1)
dxa, x0a = sp.Rational(-1, 2), 2
check("59(a) Delta x = -0.5", same(dxa, sp.Rational(-1, 2)))
check("59(a) Delta y = 1",
      same(ya.subs(x, sp.Rational(3, 2)) - ya.subs(x, 2), 1))
check("59(a) dy = f'(2) Delta x = 0.5",
      same(sp.diff(ya, x).subs(x, x0a) * dxa, sp.Rational(1, 2)))

# (b) y = tan x, x: -pi/4 -> 0
yb = sp.tan(x)
dxb, x0b = sp.pi / 4, -sp.pi / 4
check("59(b) Delta x = pi/4", same(dxb, sp.pi / 4))
check("59(b) Delta y = 1", same(yb.subs(x, 0) - yb.subs(x, -sp.pi / 4), 1))
check("59(b) dy = sec^2(-pi/4) Delta x = pi/2",
      same(sp.diff(yb, x).subs(x, x0b) * dxb, sp.pi / 2))

# (c) y = sqrt(25-x^2), x: 0 -> 3
yc = sp.sqrt(25 - x**2)
dxc, x0c = 3, 0
check("59(c) Delta x = 3", same(dxc, 3))
check("59(c) Delta y = -1", same(yc.subs(x, 3) - yc.subs(x, 0), -1))
check("59(c) dy = f'(0) Delta x = 0",
      same(sp.diff(yc, x).subs(x, x0c) * dxc, 0))

# =====================================================================
print()
print("TOTAL CHECKS: %d   PASSED: %d   FAILED: %d"
      % (NCHECK[0], NCHECK[0] - len(FAILS), len(FAILS)))
if FAILS:
    print("FAILED CHECKS:")
    for nm in FAILS:
        print("   -", nm)
else:
    print("ALL CHECKS PASSED")
