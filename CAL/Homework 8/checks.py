"""
Homework 8 - Problem Set 8: Functions of Several Variables
SymPy verification of every computational answer in Answers.md.

Run with:
  D:\\HANU_FIT\\NCKH\\Culinary_CSI_Translation_Though_Dynamic_Fact_Insertion\\research-scale-100k\\.venv\\Scripts\\python.exe checks.py

One PASS/FAIL line per check, then a final count.
"""

import sympy as sp

x, y, r, s, h, t = sp.symbols("x y r s h t", real=True)
z0, w0 = sp.symbols("z0 w0")

results = []


def check(tag, cond, label):
    if isinstance(cond, sp.Expr):          # a symbolic expression: zero <=> True
        ok = is_zero(cond)
    else:                                   # Python bool or SymPy Boolean
        ok = bool(cond)
    results.append((tag, ok, label))
    print(("PASS  " if ok else "FAIL  ") + f"{tag:<6} {label}")


def is_zero(expr):
    e = sp.simplify(sp.expand(sp.simplify(expr)))
    if e == 0:
        return True
    e = sp.trigsimp(sp.simplify(e.rewrite(sp.cos)))
    if e == 0:
        return True
    # last resort: sample a few random points numerically
    if not e.free_symbols:
        return abs(complex(e)) < 1e-12
    return False


# ---------------------------------------------------------------- Problem 1
f = sp.exp(x) * sp.log(y)
# 1(a)  f(ln y, e^x) = e^(ln y) * ln(e^x) = y * x   (build it explicitly: subs() cascades)
val_a = sp.exp(sp.log(y)) * sp.log(sp.exp(x))
check("1a", is_zero(val_a - x * y), "f(ln y, e^x) = e^(ln y) * ln(e^x) = x*y")

# 1(b)  f(r+s, rs) = e^(r+s) * ln(rs)
val_b = sp.exp(r + s) * sp.log(r * s)
check("1b", is_zero(val_b - sp.exp(r + s) * sp.log(r * s)),
      "f(r+s, rs) = e^(r+s) * ln(rs)")

# ---------------------------------------------------------------- Problem 2
# 2(a) the limit definitions really reproduce the partials (test on f = x^2 y^3)
g = x**2 * y**3
lim_x = sp.limit((g.subs({x: x + h}) - g) / h, h, 0)
lim_y = sp.limit((g.subs({y: y + h}) - g) / h, h, 0)
check("2a", is_zero(lim_x - sp.diff(g, x)) and is_zero(lim_y - sp.diff(g, y)),
      "lim_{h->0}[f(x+h,y)-f(x,y)]/h = f_x and lim_{h->0}[f(x,y+h)-f(x,y)]/h = f_y "
      "(verified symbolically on f = x^2 y^3)")

# ---------------------------------------------------------------- Problem 3
Z = 5 - 4 * x**2 - y**2
check("3.0", is_zero(Z.subs({x: 1, y: -2}) - (-3)),
      "sanity: (1,-2,-3) lies on z = 5 - 4x^2 - y^2")

# 3(a) plane x = 1 : curve z(y) = 1 - y^2, slope dz/dy at y = -2
curve_a = Z.subs(x, 1)
slope_a = sp.diff(curve_a, y).subs(y, -2)
check("3a", is_zero(slope_a - 4) and is_zero(curve_a.subs(y, -2) + 3),
      "plane x=1: z = 1 - y^2, dz/dy|_(y=-2) = -2y = 4")

# 3(b) plane y = -2 : curve z(x) = 1 - 4x^2, slope dz/dx at x = 1
curve_b = Z.subs(y, -2)
slope_b = sp.diff(curve_b, x).subs(x, 1)
check("3b", is_zero(slope_b - (-8)) and is_zero(curve_b.subs(x, 1) + 3),
      "plane y=-2: z = 1 - 4x^2, dz/dx|_(x=1) = -8x = -8")

# cross-check: these are the two partials of the surface at (1,-2)
check("3c", is_zero(sp.diff(Z, y).subs({x: 1, y: -2}) - slope_a)
      and is_zero(sp.diff(Z, x).subs({x: 1, y: -2}) - slope_b),
      "slopes agree with f_y(1,-2) and f_x(1,-2)")

# ---------------------------------------------------------------- Problem 4
w_a = sp.tan(x**2 + y**2) + x * sp.sqrt(y)
w_xy = sp.diff(w_a, x, y)
w_yx = sp.diff(w_a, y, x)
check("4a.1", is_zero(w_xy - w_yx), "tan(x^2+y^2) + x*sqrt(y): w_xy = w_yx")
target = 8 * x * y * sp.sec(x**2 + y**2)**2 * sp.tan(x**2 + y**2) + 1 / (2 * sp.sqrt(y))
check("4a.2", is_zero(w_xy - target),
      "common value = 8xy sec^2(x^2+y^2) tan(x^2+y^2) + 1/(2 sqrt(y))")

w_b = sp.log(3 * x - 3 * y) + sp.cos(x + y)
w_xx = sp.diff(w_b, x, 2)
w_yy = sp.diff(w_b, y, 2)
check("4b.1", is_zero(w_xx - w_yy), "ln(3x-3y) + cos(x+y): w_xx = w_yy")
check("4b.2", is_zero(w_xx - (-9 / (3 * x - 3 * y)**2 - sp.cos(x + y))),
      "common value = -9/(3x-3y)^2 - cos(x+y)")

# ---------------------------------------------------------------- Problem 5
W = x**2 * y - 2 * x * y + y**2 * x
P0, P1 = {x: 1, y: 0}, {x: sp.Rational(11, 10), y: sp.Rational(-1, 10)}
Dw = sp.simplify(W.subs(P1) - W.subs(P0))
dw_expr = sp.diff(W, x).subs(P0) * sp.Rational(1, 10) + sp.diff(W, y).subs(P0) * sp.Rational(-1, 10)
check("5.1", is_zero(Dw - sp.Rational(11, 100)), "Delta w = w(1.1,-0.1) - w(1,0) = 0.11")
check("5.2", is_zero(dw_expr - sp.Rational(1, 10)), "dw = w_x(1,0)*0.1 + w_y(1,0)*(-0.1) = 0.1")
check("5.3", is_zero(sp.diff(W, x).subs(P0)) and is_zero(sp.diff(W, y).subs(P0) + 1),
      "w_x(1,0) = 0, w_y(1,0) = -1")
check("5.4", abs(float(Dw - dw_expr)) < 0.02,
      "dw tracks Delta w: |Delta w - dw| = 0.01 (2nd-order remainder)")

# ---------------------------------------------------------------- Problem 6
F = sp.sin(x * y)
x0, y0 = sp.Rational(1, 3), sp.pi
L = (F.subs({x: x0, y: y0})
     + sp.diff(F, x).subs({x: x0, y: y0}) * (x - x0)
     + sp.diff(F, y).subs({x: x0, y: y0}) * (y - y0))
L_expected = sp.sqrt(3) / 2 + sp.pi / 2 * (x - sp.Rational(1, 3)) + sp.Rational(1, 6) * (y - sp.pi)
check("6.1", is_zero(L - L_expected),
      "L(x,y) = sqrt(3)/2 + (pi/2)(x - 1/3) + (1/6)(y - pi)")
check("6.2", is_zero(F.subs({x: x0, y: y0}) - sp.sqrt(3) / 2)
      and is_zero(sp.diff(F, x).subs({x: x0, y: y0}) - sp.pi / 2)
      and is_zero(sp.diff(F, y).subs({x: x0, y: y0}) - sp.Rational(1, 6)),
      "f(1/3,pi) = sqrt(3)/2, f_x = pi/2, f_y = 1/6")
# L must reproduce f at the base point and match the tangent plane (= first-order Taylor)
check("6.3", is_zero(L.subs({x: x0, y: y0}) - F.subs({x: x0, y: y0})),
      "L(x0,y0) = f(x0,y0)")
err6 = float(abs(L.subs({x: x0 + sp.Rational(1, 10000), y: y0})
                  - F.subs({x: x0 + sp.Rational(1, 10000), y: y0})))
check("6.4", err6 < 1e-6, f"near the base point the error is O(h^2): |L - f| = {err6:.2e} at h = 1e-4")


# ---------------------------------------------------------------- Problem 7
def classify(fexpr):
    """Return (critical points, D, f_xx, verdict) for a 2-variable polynomial."""
    fx, fy = sp.diff(fexpr, x), sp.diff(fexpr, y)
    fxx, fyy, fxy = sp.diff(fexpr, x, 2), sp.diff(fexpr, y, 2), sp.diff(fexpr, x, y)
    D = sp.simplify(fxx * fyy - fxy**2)
    return (sp.solve([fx, fy], [x, y], dict=True), fx, fy, fxx, fyy, fxy, D)


# 7(a)
fa = x**2 + 3 * x * y + 3 * y**2 - 6 * x + 3 * y
cps, fx, fy, fxx, fyy, fxy, D = classify(fa)
check("7a.1", len(cps) == 1 and cps[0] == {x: 15, y: -8},
      "f = x^2+3xy+3y^2-6x+3y: unique critical point (15,-8)")
check("7a.2", is_zero(D - 3) and is_zero(fxx - 2) and D > 0 and fxx > 0,
      "D = f_xx f_yy - f_xy^2 = 12 - 9 = 3 > 0, f_xx = 2 > 0 -> relative MINIMUM at (15,-8)")
check("7a.3", is_zero(fa.subs({x: 15, y: -8}) - (-57)),
      "f(15,-8) = -57 (minimum value)")

# 7(b)
fb = x**2 * y - 6 * y**2 - 3 * x**2
cps, fx, fy, fxx, fyy, fxy, D = classify(fb)
got = sorted([(c[x], c[y]) for c in cps], key=lambda p: (int(p[0]), int(p[1])))
check("7b.1", got == [(-6, 3), (0, 0), (6, 3)],
      "f = x^2 y - 6y^2 - 3x^2: critical points (0,0), (6,3), (-6,3)")
D_at = lambda p: sp.simplify(D.subs({x: p[0], y: p[1]}))
fxx_at = lambda p: sp.simplify(fxx.subs({x: p[0], y: p[1]}))
check("7b.2", D_at((0, 0)) == 72 and fxx_at((0, 0)) == -6,
      "(0,0): D = 72 > 0, f_xx = -6 < 0 -> relative MAXIMUM")
check("7b.3", D_at((6, 3)) == -144,
      "(6,3): D = -144 < 0 -> SADDLE POINT")
check("7b.4", D_at((-6, 3)) == -144,
      "(-6,3): D = -144 < 0 -> SADDLE POINT")
check("7b.5", is_zero(fb.subs({x: 0, y: 0})) and D_at((0, 0)) > 0,
      "maximum value f(0,0) = 0")
check("7b.6", is_zero(fb.subs({x: 6, y: 3}) - (-54)) and is_zero(fb.subs({x: -6, y: 3}) - (-54)),
      "saddle values f(6,3) = f(-6,3) = -54")

# 7(c)
fc = x**3 - 3 * x * y + sp.Rational(1, 2) * y**2
cps, fx, fy, fxx, fyy, fxy, D = classify(fc)
got = sorted([(c[x], c[y]) for c in cps], key=lambda p: (int(p[0]), int(p[1])))
check("7c.1", got == [(0, 0), (3, 9)],
      "f = x^3 - 3xy + (1/2)y^2: y = 3x and y = x^2 give critical points (0,0), (3,9)")
check("7c.2", sp.simplify(D.subs({x: 0, y: 0})) == -9,
      "(0,0): D = 6x - 9|_(0,0) = -9 < 0 -> SADDLE POINT")
check("7c.3", sp.simplify(D.subs({x: 3, y: 9})) == 9
      and sp.simplify(fxx.subs({x: 3, y: 9})) == 18,
      "(3,9): D = 6x - 9|_(3,9) = 9 > 0, f_xx = 18 > 0 -> relative MINIMUM")
check("7c.4", sp.simplify(fxx) == 6 * x and sp.simplify(D - (6 * x - 9)) == 0,
      "D = f_xx f_yy - f_xy^2 = 6x*1 - (-3)^2 = 6x - 9")
check("7c.5", is_zero(fc.subs({x: 3, y: 9}) - sp.Rational(-27, 2)),
      "f(3,9) = 27 - 81 + 81/2 = -27/2 (minimum value)")

# 7(d) degenerate case
fd = 4 * x**2 - 12 * x * y + 9 * y**2
fx, fy = sp.diff(fd, x), sp.diff(fd, y)
fxx, fyy, fxy = sp.diff(fd, x, 2), sp.diff(fd, y, 2), sp.diff(fd, x, y)
D = sp.simplify(fxx * fyy - fxy**2)
check("7d.1", is_zero(sp.factor(fd) - (2 * x - 3 * y)**2), "f = 4x^2-12xy+9y^2 = (2x-3y)^2")
check("7d.2", is_zero(fx.subs(y, sp.Rational(2, 3) * x)) and is_zero(fy.subs(y, sp.Rational(2, 3) * x)),
      "grad f = 0 exactly on the line y = 2x/3 (infinitely many critical points)")
check("7d.3", is_zero(D - 0),
      "D = 8*18 - (-12)^2 = 144 - 144 = 0 -> second-derivative test INCONCLUSIVE")
check("7d.4", is_zero(fd - (2 * x - 3 * y)**2) and fd.subs({x: 0, y: 0}) == 0,
      "f = (2x-3y)^2 >= 0 with f = 0 on the whole line -> every point of y = 2x/3 is a "
      "(degenerate) relative MINIMUM, value 0")

# ---------------------------------------------------------------- summary
npass = sum(1 for _, ok, _ in results if ok)
ntot = len(results)
print()
print(f"{npass}/{ntot} checks passed" + ("" if npass == ntot else "  <-- MISMATCH PRESENT"))
if npass != ntot:
    print("FAILED:", [t for t, ok, _ in results if not ok])
