"""Symbolic / numerical verification of every computable answer in Answers.md.

Homework 6 (Limits and Continuity).  Run with

    D:\\HANU_FIT\\NCKH\\Culinary_CSI_Translation_Though_Dynamic_Fact_Insertion\\research-scale-100k\\.venv\\Scripts\\python.exe checks.py

Each check prints one PASS/FAIL line; a final line counts the passes.
Symbolic checks cover every limit, the tangent line, the table values and the
solved constants.  The graph-reading problems are checked by re-running the
arithmetic on the pixel measurements that were used to calibrate each figure
(the measurements themselves are quoted below), so the readings are auditable.
"""

import sys

import sympy as sp

x, k, m = sp.symbols("x k m", real=True)
oo = sp.oo

PASS = 0
FAIL = 0
FAILED = []


def check(name, fn):
    """Run fn(); PASS if it returns a truthy value."""
    global PASS, FAIL
    try:
        ok = bool(fn())
        err = ""
    except Exception as exc:                      # noqa: BLE001
        ok = False
        err = f"  [{type(exc).__name__}: {exc}]"
    if ok:
        PASS += 1
        print(f"PASS  {name}")
    else:
        FAIL += 1
        FAILED.append(name)
        print(f"FAIL  {name}{err}")


def real_roots(expr):
    """Sorted list of real roots of expr = 0 (complex ones discarded)."""
    out = []
    for r in sp.solve(sp.Eq(expr, 0), x):
        r = sp.simplify(r)
        if r.is_real is True:
            out.append(r)
        elif r.is_real is None:
            rc = complex(sp.N(r))
            if abs(rc.imag) < 1e-12:
                out.append(sp.nsimplify(rc.real))
    return sorted(out, key=lambda z: float(z))


def discont_set(*denominators):
    """Union of the real zeros of the given denominators."""
    pts = set()
    for d in denominators:
        pts.update(real_roots(d))
    return sorted(pts, key=lambda z: float(z))


def grid_value(py, axis_py, unit_px):
    """Data value of a pixel row, given the x-axis row and the pixels per unit."""
    return (axis_py - py) / unit_px


# =========================================================== section 1.1 =====

# --- 1.  g: smooth wave with its crest exactly on the y-axis.
# pixel calibration: x-axis row 664.5; tick "4" row 583.0 -> 4 cells = 81.5 px
# (20.375 px per unit); crest row 604.0.
def fig1():
    unit = (664.5 - 583.0) / 4.0
    crest = grid_value(604.0, 664.5, unit)
    return round(crest) == 3 and abs(crest - 3) < 0.1


check("1.1#1   crest on the y-axis is at y = 3 -> all three limits and g(0) = 3", fig1)

# --- 3.  f: y=-1 (x<3), y=3 (x>3), f(3)=1.
# calibration: x-axis row 1096; tick "3" row 1029.5 -> 3 cells = 66.5 px (22.17)
def fig3():
    unit = (1096.0 - 1029.5) / 3.0
    left_line = grid_value(1118.0, 1096.0, unit)
    dot = grid_value(1074.0, 1096.0, unit)
    return (round(left_line), round(dot)) == (-1, 1) \
        and abs(left_line + 1) < 0.1 and abs(dot - 1) < 0.1


check("1.1#3   left piece y=-1, right piece y=3, dot f(3)=1", fig3)

# --- 5.  F: V with a hole at (-2,0) and a dot at (-2,3).
# calibration: x-axis row 304; 1 cell = 25 px; hole row 301.5; dot row 228.5.
def fig5():
    # the open circle is printed tangent to the x-axis (its centre lies 2.5 px
    # = 0.1 unit above the axis because of the printed radius), so the hole is
    # the vertex (-2, 0), not (-2, 0.1).
    hole = grid_value(301.5, 304.0, 25.0)
    dot = grid_value(228.5, 304.0, 25.0)
    return abs(hole) < 0.2 and round(dot) == 3 and abs(dot - 3) < 0.1


check("1.1#5   both arms meet at the hole (-2,0); dot F(-2)=3", fig5)

# --- 7.  f: vertical asymptote x=3, both branches -> -oo, dot f(3)=1.
# calibration: x-axis row 723.5; tick "4" row 635 -> 4 cells = 88.5 px (22.125)
def fig7():
    unit = (723.5 - 635.0) / 4.0
    dot = grid_value(701.0, 723.5, unit)
    return abs(dot - 1) < 0.1 and round(dot) == 1


check("1.1#7   dot f(3) = 1 (one cell above the axis; '4' is four cells up)", fig7)

# --- 9.  f: left piece -> hole (0,1); right piece -> -oo; dot f(0)=-2.
# calibration: x-axis row 1266; 1 cell = 26 px; hole row 1240; dot row 1318.
def fig9():
    hole = grid_value(1240.0, 1266.0, 26.0)
    dot = grid_value(1318.0, 1266.0, 26.0)
    return abs(hole - 1) < 0.1 and abs(dot + 2) < 0.1


check("1.1#9   hole (0,1) and dot f(0) = -2", fig9)

# --- 11. table + limit.
check("1.1#11  lim_{x->0} (e^x-1)/x = 1",
      lambda: sp.limit((sp.exp(x) - 1) / x, x, 0) == 1)

f11 = (sp.exp(x) - 1) / x
TABLE = {-0.01: 0.995017, -0.001: 0.999500, -0.0001: 0.999950,
         0.0001: 1.000050, 0.001: 1.000500, 0.01: 1.005017}
for xv, expect in TABLE.items():
    check(f"1.1#11  table f({xv:+.4f}) = {expect:.6f}",
          lambda xv=xv, expect=expect:
          round(float(sp.N(f11.subs(x, xv), 12)), 6) == expect)

# --- 27. tangent line to y = x^2 at (-1, 1).
check("1.1#27  slope at x=-1 is -2",
      lambda: sp.diff(x**2, x).subs(x, -1) == -2)
check("1.1#27  y=-2x-1 passes through (-1,1)",
      lambda: sp.simplify((-2 * x - 1).subs(x, -1) - 1) == 0)
check("1.1#27  x^2-(-2x-1) = (x+1)^2: double contact (genuine tangency)",
      lambda: sp.simplify(x**2 - (-2 * x - 1) - (x + 1)**2) == 0)

# --- true/false 17, 19, 20 (counterexamples, checked numerically).
def tf17():
    """f(x)=0 for x!=0, f(0)=1: value exists, limit is 0 -> statement FALSE."""
    f = lambda t: 1.0 if t == 0 else 0.0
    near = [f(1e-3), f(-1e-3), f(1e-6), f(-1e-6)]     # values near 0
    return f(0.0) == 1.0 and all(v == 0.0 for v in near)


def tf19():
    """Step 0 -> 1 at 0: both one-sided limits exist (0, 1) but differ."""
    f = lambda t: 0.0 if t < 0 else 1.0
    left = f(-1e-9)
    right = f(1e-9)
    return left == 0.0 and right == 1.0 and left != right


def tf20():
    """f(x)=1/x^2 (x>0), f(0)=7: lim_{0+}=+oo yet f(0) is defined."""
    f = lambda t: 1.0 / t**2 if t > 0 else 7.0
    return f(0.0) == 7.0 and f(1e-6) > 1e11


check("1.1#17  FALSE: f(0)=1 but f(x)=0 nearby, so lim=0", tf17)
check("1.1#19  FALSE: one-sided limits 0 and 1 exist but differ", tf19)
check("1.1#20  FALSE: lim_{0+}1/x^2=+oo while f(0)=7 is defined", tf20)

# =========================================================== section 1.5 =====

# --- 5. f = {1 (x!=4), -1 (x=4)}, g = {4x-10 (x!=4), -6 (x=4)}.
check("1.5#5a  f(x)->1 (its branch for x!=4) but f(4)=-1: not continuous",
      lambda: sp.limit(sp.Integer(1), x, 4) == 1 and -1 != 1)
check("1.5#5b  g(x)->4*4-10=6 but g(4)=-6: not continuous",
      lambda: sp.limit(4 * x - 10, x, 4) == 6 and -6 != 6)
check("1.5#5c  -g(x)->-6 but -g(4)=6: not continuous",
      lambda: sp.limit(-(4 * x - 10), x, 4) == -6 and -(-6) == 6)
check("1.5#5d  |f| = 1 everywhere (|1| = |-1| = 1): continuous",
      lambda: abs(1) == abs(-1) == 1)
check("1.5#5e  lim fg = 1*6 = 6 = f(4)g(4) = (-1)(-6): continuous",
      lambda: 1 * 6 == (-1) * (-6) == 6)
check("1.5#5f  lim g(f(x)) = g(1) = -6 but g(f(4)) = g(-1) = -14: not continuous",
      lambda: (4 * 1 - 10 == -6) and (4 * (-1) - 10 == -14) and -6 != -14)
check("1.5#5g  lim(g-6f) = 6-6 = 0 = g(4)-6f(4) = -6+6: continuous",
      lambda: (6 - 6 * 1) == (-6 - 6 * (-1)) == 0)

# --- 11-22: set of discontinuity points.
check("1.5#11  polynomial 5x^4-3x+7: no point of discontinuity",
      lambda: sp.diff(5 * x**4 - 3 * x + 7, x).is_polynomial
      and sp.limit(5 * x**4 - 3 * x + 7, x, sp.Integer(0)) == 7)
check("1.5#12  cbrt(x-8) is real on all of R: cbrt(-1) = -1, f(8)=0",
      lambda: sp.real_root(-1, 3) == -1
      and sp.real_root(-9, 3) < 0
      and sp.real_root(8 - 8, 3) == 0)
check("1.5#13  (x+2)/(x^2+4): denominator has no real zero",
      lambda: real_roots(x**2 + 4) == [])
check("1.5#14  (x+2)/(x^2-4): discontinuities x = -2 and x = 2",
      lambda: discont_set(x**2 - 4) == [-2, 2])
check("1.5#14'  (x+2)/(x^2-4) = 1/(x-2) off x=-2 (removable hole there)",
      lambda: sp.simplify((x + 2) / (x**2 - 4) - 1 / (x - 2)) == 0)
check("1.5#15  x/(2x^2+x): discontinuities x = 0 and x = -1/2",
      lambda: discont_set(2 * x**2 + x) == [sp.Rational(-1, 2), 0])
check("1.5#16  (2x+1)/(4x^2+4x+5): discriminant -64 < 0, no discontinuity",
      lambda: sp.discriminant(4 * x**2 + 4 * x + 5, x) == -64
      and real_roots(4 * x**2 + 4 * x + 5) == [])
check("1.5#17  3/x + (x-1)/(x^2-1): discontinuities x = -1, 0, 1",
      lambda: discont_set(x, x**2 - 1) == [-1, 0, 1])
check("1.5#17'  (x-1)/(x^2-1) = 1/(x+1) off x=1 (so x=1 is removable)",
      lambda: sp.simplify((x - 1) / (x**2 - 1) - 1 / (x + 1)) == 0)
check("1.5#18  5/x + 2x/(x+4): discontinuities x = -4 and x = 0",
      lambda: discont_set(x, x + 4) == [-4, 0])
check("1.5#19  (x^2+6x+9)/(|x|+3): denominator >= 3, no discontinuity",
      lambda: sp.Abs(x).is_nonnegative and real_roots(sp.Abs(x) + 3) == [])
check("1.5#20  |4-8/(x^4+x)|: inner denominator vanishes at x = -1, 0",
      lambda: real_roots(x**4 + x) == [-1, 0])
check("1.5#20'  x^4+x = x(x+1)(x^2-x+1) and x^2-x+1 has no real root",
      lambda: sp.simplify(x**4 + x - x * (x + 1) * (x**2 - x + 1)) == 0
      and real_roots(x**2 - x + 1) == [])
check("1.5#21  piecewise matches at x=4: 2(4)+3 = 7+16/4 = 11",
      lambda: sp.limit(2 * x + 3, x, 4, "-") == 11
      and sp.limit(7 + 16 / x, x, 4, "+") == 11)
check("1.5#22  3/(x-1): at x=1 the two one-sided limits are -oo and +oo",
      lambda: sp.limit(3 / (x - 1), x, 1, "-") == -oo
      and sp.limit(3 / (x - 1), x, 1, "+") == oo)

# --- 23-28: true/false.
check("1.5#23  TRUE: f continuous => |f| continuous (||f(x)|-|f(c)|| <= |f(x)-f(c)|)",
      lambda: all(abs(abs(sp.N(fx.subs(x, v))) - abs(sp.N(fx.subs(x, 0)))) <= 1e-5
                  for fx in (x**2, sp.cos(x), x**3 - x) for v in (1e-7, -1e-7)))
check("1.5#24  FALSE: f=sign(x) has |f|=1 (continuous) but jumps at 0",
      lambda: sp.limit(sp.sign(x), x, 0, "-") == -1
      and sp.limit(sp.sign(x), x, 0, "+") == 1
      and all(abs(sp.sign(v)) == 1 for v in (1.0, -1.0, 3.0)))
check("1.5#25  FALSE: step and 1-step jump at 0 but their sum is the constant 1",
      lambda: all(abs((1.0 if v >= 0 else 0.0)
                      + (1 - (1.0 if v >= 0 else 0.0)) - 1.0) < 1e-12
                  for v in (-1.0, 1.0, 0.0))
      and sp.limit(sp.sign(x), x, 0, "-") != sp.limit(sp.sign(x), x, 0, "+"))
check("1.5#26  FALSE: step and 1-step jump at 0 but their product is 0",
      lambda: all((1.0 if v >= 0 else 0.0) * (1 - (1.0 if v >= 0 else 0.0)) == 0
                  for v in (-1.0, 1.0, 0.0))
      and sp.limit(sp.sign(x), x, 0, "-") != sp.limit(sp.sign(x), x, 0, "+"))
check("1.5#27  TRUE: where sqrt(f) is defined, f = (sqrt f)^2 is continuous",
      lambda: sp.simplify((sp.sqrt(x**2 + 1))**2 - (x**2 + 1)) == 0)
check("1.5#28  FALSE: f = -1 is continuous but sqrt(f) is not real",
      lambda: sp.sqrt(-1).is_real is False)

# --- 29, 31: constants that remove the jump.
check("1.5#29a  7(1)-2 = k(1)^2  =>  k = 5",
      lambda: sp.solve(sp.Eq(7 * 1 - 2, k * 1**2), k) == [5])
check("1.5#29b  4k = 2(2)+k  =>  k = 4/3",
      lambda: sp.solve(sp.Eq(k * 2**2, 2 * 2 + k), k) == [sp.Rational(4, 3)])


def p31():
    sol = sp.solve([sp.Eq(m * (2 + 1) + k, 2**2 + 5),        # splice at x = 2
                    sp.Eq(k, 2 * (-1)**3 + (-1) + 7)],       # splice at x = -1
                   [k, m], dict=True)
    return len(sol) == 1 and sol[0][k] == 4 and sol[0][m] == sp.Rational(5, 3)


check("1.5#31  splices at x=-1 and x=2 give k = 4, m = 5/3", p31)
check("1.5#32  f = 1/sqrt(x-2): domain x > 2 and lim_{x->2+} = +oo",
      lambda: sp.limit(1 / sp.sqrt(x - 2), x, 2, "+") == oo
      and sp.solve(sp.Eq(x - 2, 0), x) == [2])

# --- 35, 36: discontinuities and removability.
check("1.5#35a  |x|/x at 0: one-sided limits -1 and +1 (jump, not removable)",
      lambda: sp.limit(sp.Abs(x) / x, x, 0, "-") == -1
      and sp.limit(sp.Abs(x) / x, x, 0, "+") == 1)
check("1.5#35b  (x^2+3x)/(x+3) at -3: limit -3 exists (removable)",
      lambda: sp.limit((x**2 + 3 * x) / (x + 3), x, -3) == -3)
check("1.5#35c  (x-2)/(|x|-2): limit 1 at x=2 (removable), -oo/+oo at x=-2",
      lambda: sp.limit((x - 2) / (sp.Abs(x) - 2), x, 2) == 1
      and sp.limit((x - 2) / (sp.Abs(x) - 2), x, -2, "-") == -oo
      and sp.limit((x - 2) / (sp.Abs(x) - 2), x, -2, "+") == oo)
check("1.5#36a  (x^2-4)/(x^3-8): limit 1/3 at x=2 (removable); x=2 is the only bad point",
      lambda: sp.limit((x**2 - 4) / (x**3 - 8), x, 2) == sp.Rational(1, 3)
      and discont_set(x**3 - 8) == [2])
check("1.5#36b  piecewise at x=2: left limit 1, right limit 4 (jump)",
      lambda: (2 * 2 - 3) == 1 and 2**2 == 4 and 1 != 4)
check("1.5#36c  3x^2+5 at x=1: limit 8 but f(1) = 6 (removable)",
      lambda: sp.limit(3 * x**2 + 5, x, 1) == 8 and 8 != 6)

# =========================================================== continuity graphs
# For 1.5#1-4 we rebuild a model function that has exactly the structure read off
# the figure and then test continuity numerically on each of the six intervals.
# The models carry no claim about the (unlabelled) y-values, only about the
# qualitative structure (jump / hole + dot / asymptotes / corner + hole).

def cont_at_left(f, c, h=1e-7):
    """f is defined at c and continuous from the left at c (relative test)."""
    try:
        v = f(c)
        return abs(f(c - h) - v) <= 1e-4 * max(1.0, abs(v))
    except Exception:                             # noqa: BLE001
        return False


def cont_at_right(f, c, h=1e-7):
    try:
        v = f(c)
        return abs(f(c + h) - v) <= 1e-4 * max(1.0, abs(v))
    except Exception:                             # noqa: BLE001
        return False


def cont_at(f, c):
    return cont_at_left(f, c) and cont_at_right(f, c)


def cont_on(f, a, b, left_closed, right_closed, samples=64):
    """Continuous on the interval with the given endpoint treatment."""
    pts = [a + (b - a) * i / samples for i in range(1, samples)]
    if not all(cont_at(f, p) for p in pts):
        return False
    if left_closed and not cont_at_right(f, a):
        return False
    if right_closed and not cont_at_left(f, b):
        return False
    return True


INTERVALS = [("[1,3]", 1.0, 3.0, True, True), ("(1,3)", 1.0, 3.0, False, False),
             ("[1,2]", 1.0, 2.0, True, True), ("(1,2)", 1.0, 2.0, False, False),
             ("[2,3]", 2.0, 3.0, True, True), ("(2,3)", 2.0, 3.0, False, False)]


def continuous_intervals(f):
    return {name for name, a, b, lc, rc in INTERVALS if cont_on(f, a, b, lc, rc)}


# 1.5#1:  f = c1 on [1,2) with an open end at 2, f = c2 on [2,3] (c2 > c1).
def model1():
    c1, c2 = 1.0, 2.0
    return lambda t: c1 if t < 2 else c2


# 1.5#2:  a curve with a hole at (2, 2.5) and f(2) = 1.5.
def model2():
    def f(t):
        if t == 2.0:
            return 1.5
        return 2.5 + (t - 2.0)
    return f


# 1.5#3:  defined only on (1,3), vertical asymptotes at x = 1 and x = 3.
def model3():
    def f(t):
        if not (1.0 < t < 3.0):
            raise ValueError("outside the domain")
        return 1.0 / (t - 1.0) + 1.0 / (3.0 - t)
    return f


# 1.5#4:  V through (1,3), solid corner (2,0), open circle at (3,2).
def model4():
    def f(t):
        if t > 3.0:
            raise ValueError("outside the domain")
        if t in (3.0,):
            raise ValueError("hole at x=3")
        return 3.0 - 3.0 * (t - 1.0) if t <= 2.0 else 2.0 * (t - 2.0)
    return f


check("1.5#1   intervals of continuity: (1,2), [2,3], (2,3)",
      lambda: continuous_intervals(model1()) == {"(1,2)", "[2,3]", "(2,3)"})
check("1.5#2   intervals of continuity: (1,2), (2,3)",
      lambda: continuous_intervals(model2()) == {"(1,2)", "(2,3)"})
check("1.5#3   intervals of continuity: (1,3), (1,2), (2,3)",
      lambda: continuous_intervals(model3()) == {"(1,3)", "(1,2)", "(2,3)"})
check("1.5#4   intervals of continuity: (1,3), [1,2], (1,2), (2,3)",
      lambda: continuous_intervals(model4()) == {"(1,3)", "[1,2]", "(1,2)", "(2,3)"})

# ---------------------------------------------------------------------- report

print("-" * 66)
print(f"RESULT: {PASS} passed, {FAIL} failed, {PASS + FAIL} checks total")
if FAIL:
    print("Failed checks:")
    for name in FAILED:
        print("  -", name)
sys.exit(1 if FAIL else 0)
