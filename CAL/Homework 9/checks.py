"""Verify every answer in Homework 9 (Problem Set 9, Integration).

Run with the project venv interpreter:
  D:\\HANU_FIT\\...\\research-scale-100k\\.venv\\Scripts\\python.exe checks.py
Prints one PASS/FAIL line per check plus a final count.
"""
import sympy as sp
from sympy import (symbols, sqrt, sin, cos, tan, sec, exp, log, asin, acos,
                   atan, integrate, diff, limit, oo, pi, Rational as R, Abs,
                   simplify, Integral, asec, ln, nsimplify, N)

x, t, u, a, b, y = symbols('x t u a b y', real=True)
ap, bp = symbols('a b', positive=True)
xp = symbols('x', positive=True)

results = []


def chk(label, cond, extra=""):
    ok = bool(cond)
    results.append(ok)
    print(("PASS " if ok else "FAIL ") + label + (("  " + extra) if extra and not ok else ""))


def zero(label, expr):
    """assert expr simplifies to 0"""
    e = simplify(expr)
    chk(label, e == 0, "residual=%s" % e)


def eq(label, got, want):
    d = simplify(got - want)
    chk(label, d == 0, "got=%s want=%s diff=%s" % (got, want, d))


def eqn(label, got, want, tol=1e-18):
    chk(label, abs(complex(N(got - want))) < tol, "got=%s want=%s" % (N(got), N(want)))


def zero_pts(label, expr, var, pts, tol=1e-12):
    """assert expr vanishes at each sample point (used whenAbs/sign blocks simplify)."""
    r = simplify(expr)
    vals = []
    for v in pts:
        try:
            vals.append(complex(N(r.subs(var, v))))
        except Exception:
            vals.append(complex('nan'))
    chk(label, all(abs(z) < tol for z in vals), "residuals=%s" % vals)


def quad_mp(f, a, b):
    import mpmath as mp
    mp.mp.dps = 30
    return mp.quad(f, [a, b])



# ---------------------------------------------------------------- 1
# (a) int (1/(2x^3) + 4 sqrt(x)) dx
F = -1/(4*x**2) + R(8, 3)*x**R(3, 2)
zero("1(a)", diff(F, x) - (1/(2*x**3) + 4*sqrt(x)))
# (b)
F = u**4/4 - u**2 + 7*u
zero("1(b)", diff(F, u) - (u**3 - 2*u + 7))
# (c)
F = -4*cos(x) + 2*sin(x)
zero("1(c)", diff(F, x) - (4*sin(x) + 2*cos(x)))
# (d) sec x (tan x + cos x) = sec x tan x + 1  ->  sec x + x
F = sec(x) + x
zero("1(d)", diff(F, x) - sec(x)*(tan(x) + cos(x)))
# (e)
F = 3*xp**R(1, 3) - 5*exp(xp)
zero("1(e)", diff(F, xp) - (xp**R(-2, 3) - 5*exp(xp)))
# (f)
F = R(3, 4)*log(Abs(x)) - tan(x)
zero_pts("1(f)", diff(F, x) - (R(3, 4)/x - sec(x)**2), x, [-2, -0.3, 0.5, 3])
# (g)
F = atan(x) + 2*asin(x)
zero("1(g)", diff(F, x) - (1/(1 + x**2) + 2/sqrt(1 - x**2)))

# ---------------------------------------------------------------- 2  IVP
Y = 2*sqrt(x) - R(2, 3)*x**R(3, 2) - R(4, 3)
zero("2 (ode)", diff(Y, x) - (1 - x)/sqrt(x))
chk("2 (ic y(1)=0)", simplify(Y.subs(x, 1)) == 0)

# ---------------------------------------------------------------- 3
F = R(1, 2)*asec(x**2 - 1)
integrand = x/((x**2 - 1)*sqrt(x**4 - 2*x**2))
for v in [R(3, 2), 1.7, 2.5]:
    eqn("3 (at x=%.1f)" % v, diff(F, x).subs(x, v), integrand.subs(x, v), 1e-12)

# ---------------------------------------------------------------- 4
F = (1 + xp**R(2, 3))**R(3, 2)
zero("4", diff(F, xp) - sqrt(1 + xp**R(-2, 3)))

# ---------------------------------------------------------------- 5
F = R(1, 3)*sqrt(5 + 2*sin(3*x))
zero("5(a)", diff(F, x) - cos(3*x)/sqrt(5 + 2*sin(3*x)))
F = R(4, 3)*(3 + sqrt(xp))**R(3, 2)
zero("5(b)", diff(F, xp) - sqrt(3 + sqrt(xp))/sqrt(xp))
F = -1/(3*ap*(ap*x**3 + bp))
zero("5(c)", diff(F, x) - x**2/(ap*x**3 + bp)**2)
F = tan(ap*x**2)/(2*ap)
zero("5(d)", diff(F, x) - x*sec(ap*x**2)**2)

# ---------------------------------------------------------------- 6
eq("6(a)", integrate(x**2 - 4*x + 7, (x, -3, 0)), 48)
eq("6(b)", integrate(x*(1 + x**3), (x, -1, 2)), R(81, 10))
eq("6(c)", integrate(1/x**2, (x, 1, 3)), R(2, 3))
eq("6(d)", integrate(5*x**R(2, 3) - 4*x**-2, (x, 1, 8)), R(179, 2))
eq("6(e)", integrate(3/sqrt(t) - 5*sqrt(t) - t**R(-3, 2), (t, 1, 4)), R(-55, 3))
eq("6(f)", integrate(Abs(2*x - 3), (x, 0, 2)), R(5, 2))
eq("6(g)", integrate(Abs(R(1, 2) - sin(x)), (x, 0, pi/2)), sqrt(3) - 1 - pi/12)

# ---------------------------------------------------------------- 7
eq("7", integrate(sqrt(x), (x, 1, 9)), R(52, 3))

# ---------------------------------------------------------------- 8
eq("8", integrate((1 - x)*(x - 2), (x, 1, 2)), R(1, 6))

# ---------------------------------------------------------------- 9
A_left = integrate(1 - x**2, (x, 0, 1))
A_right = integrate(x**2 - 1, (x, 1, 3))
eq("9", A_left + A_right, R(22, 3))

# ---------------------------------------------------------------- 10 FTC
zero("10(a)", diff(Integral(exp(t**2), (t, 0, x)).doit(), x) - exp(x**2))
zero("10(b)", diff(Integral(t/cos(t**2), (t, 0, x)).doit(), x) - x/cos(x**2))
# 10(c): sympy cannot differentiate the unevaluated Integral of |t-1|, so the FTC
# step is checked in two ways: (i) the explicit accumulated-area function has
# derivative |x-1|; (ii) that function matches a high-precision quadrature (with the
# kink at t = 1 as a breakpoint) of |t-1|.
import mpmath as mp
mp.mp.dps = 25
ss = sp.Symbol('s', positive=True)
Gexpr = sp.Piecewise((ss - ss**2/2, ss < 1), (R(1, 2) + (ss - 1)**2/2, True))
exact = all(abs(complex(N((diff(Gexpr, ss) - Abs(ss - 1)).subs(ss, v)))) < 1e-14
            for v in [R(1, 2), 1, R(3, 2), 2])
Aq = lambda s: float(mp.quad(lambda tt: abs(tt - 1), [0, 1, s]))
agree = all(abs(float(N(Gexpr.subs(ss, v))) - Aq(v)) < 1e-18 for v in [0.4, 1.0, 2.4])
chk("10(c) d/dx of area = |x-1|", exact)
chk("10(c) area function matches quad", agree)
zero("10(d)", diff(Integral(cos(sqrt(t)), (t, x, pi)).doit(), x) - (-cos(sqrt(x))))
zero("10(e)", diff(Integral(1/(1 + t**3), (t, 2, sin(x))).doit(), x) - cos(x)/(1 + sin(x)**3))
zero("10(f)", diff(Integral(ln(t)**2, (t, sp.E, sqrt(x))).doit(), x) - ln(x)**2/(8*sqrt(x)))

# ---------------------------------------------------------------- 11
eq("11", integrate(exp(x) + exp(-x), (x, log(R(1, 2)), log(2)))/(log(2) - log(R(1, 2))),
   3/(2*log(2)))

# ---------------------------------------------------------------- 12
s1 = t**4/4 - R(2, 3)*t**3 + t + 1
zero("12(a)", diff(s1, t) - (t**3 - 2*t**2 + 1))
chk("12(a) ic", s1.subs(t, 0) == 1)
v2 = 2*sin(2*t) - 1
s2 = -cos(2*t) - t - 2
zero("12(b) v", diff(s2, t) - v2)
zero("12(b) a", diff(v2, t) - 4*cos(2*t))
chk("12(b) ic", v2.subs(t, 0) == -1 and s2.subs(t, 0) == -3)

# ---------------------------------------------------------------- 13
eq("13(a) disp", integrate(2*t - 4, (t, 0, 6)), 12)
eq("13(a) dist", integrate(Abs(2*t - 4), (t, 0, 6)), 20)
eq("13(b) disp", integrate(Abs(t - 3), (t, 0, 5)), R(13, 2))
eq("13(b) dist", integrate(Abs(Abs(t - 3)), (t, 0, 5)), R(13, 2))
eq("13(c) disp", integrate(R(1, 2) - 1/t**2, (t, 1, 3)), R(1, 3))
dist_c = integrate(1/t**2 - R(1, 2), (t, 1, sqrt(2))) + integrate(R(1, 2) - 1/t**2, (t, sqrt(2), 3))
eq("13(c) dist", dist_c, R(10, 3) - 2*sqrt(2))
eq("13(d) disp", integrate(3/sqrt(t), (t, 4, 9)), 6)
eq("13(d) dist", integrate(3/sqrt(t), (t, 4, 9)), 6)

# ---------------------------------------------------------------- 14
eq("14(a) disp", integrate(3 - 2*t, (t, 1, 4)), -6)
eq("14(a) dist", integrate(Abs(3 - 2*t), (t, 1, 4)), R(13, 2))
vb = 2 + R(2, 5)*(sqrt(5*t + 1) - 1)
zero("14(b) v(t)", diff(vb, t) - 1/sqrt(5*t + 1))
eq("14(b) disp", integrate(vb, (t, 0, 3)), R(204, 25))
# v(t) = 2 + (2/5)(sqrt(5t+1) - 1) >= 2 > 0 on [0,3], so distance = displacement
chk("14(b) v>0 on [0,3]", N(min(vb.subs(t, s) for s in [0, 1, 2, 3])) > 0)
eq("14(b) dist", integrate(vb, (t, 0, 3)), R(204, 25))

# ---------------------------------------------------------------- 15
eq("15(a)", integrate((2*x + 1)**4, (x, 0, 1)), R(121, 5))
# 15(b): sympy's direct integrate mishandles the (4-x)^(3/2) branch, so the exact
# value is checked through the u-substituted form int_4^9 (4-u) sqrt(u) du.
eq("15(b)", integrate((4 - u)*sqrt(u), (u, 4, 9)), R(-506, 15))
eqn("15(b) numeric", N(sp.Integral(x*sqrt(4 - x), (x, -5, 0)).evalf()), N(R(-506, 15)), 1e-15)
eq("15(c)", integrate(1/sqrt(3*x + 1), (x, 0, 1)), R(2, 3))
eq("15(d)", integrate(x*sin(x**2), (x, 0, sqrt(pi))), 1)
eq("15(e)", integrate(sin(pi*x)**2*cos(pi*x), (x, 0, 1)), 0)
eq("15(f)", integrate(1/(x*log(x)), (x, sp.E, sp.E**2)), log(2))
eq("15(g)", integrate(1/sqrt(exp(x)), (x, 0, 1)), 2 - 2/sqrt(sp.E))
eq("15(h)", integrate(1/(4 + 9*x**2), (x, 0, 2/sqrt(3))), pi/18)

# ---------------------------------------------------------------- 16
F = R(2, 27)*(4 + 9*x)**R(3, 2)
zero("16(a)", diff(F, x) - sqrt(4 + 9*x))
F = -R(2, 3)*cos(xp)**R(3, 2)
zero("16(b)", diff(F, xp) - sqrt(cos(xp))*sin(xp))
F = log(Abs(log(xp)))
zero_pts("16(c)", diff(F, xp) - 1/(xp*log(xp)), xp, [R(3, 2), 2, sp.E, 5])
eq("16(d)", integrate(sqrt(x)/(x + 9), (x, 0, 9)), 6 - 3*pi/2)

# ---------------------------------------------------------------- 17
val = R(2, 3) - sqrt(2)/3
eq("17 value", integrate(x**3/sqrt(x**2 + 1), (x, 0, 1)), val)
# (a) by parts: [x^2 sqrt(x^2+1)]_0^1 - int_0^1 2x sqrt(x^2+1) dx
byparts = (x**2*sqrt(x**2 + 1)).subs(x, 1) - (x**2*sqrt(x**2 + 1)).subs(x, 0) \
    - integrate(2*x*sqrt(x**2 + 1), (x, 0, 1))
eq("17(a) by parts", byparts, val)
# (b) u = sqrt(x^2+1)  ->  int_1^sqrt2 (u^2-1) du
eq("17(b) u-sub", integrate(u**2 - 1, (u, 1, sqrt(2))), val)

# ---------------------------------------------------------------- 18
F = -(x + 1)*exp(-x)
zero("18(a)", diff(F, x) - x*exp(-x))
F = -x*cos(2*x)/2 + sin(2*x)/4
zero("18(b)", diff(F, x) - x*sin(2*x))
F = (x + R(3, 2))*log(2*x + 3) - x
zero("18(c)", diff(F, x).rewrite(log) - log(2*x + 3))

# ---------------------------------------------------------------- 19
eq("19", integrate(t**2*exp(-t), (t, 0, 5)), 2 - 37*exp(-5))

# ---------------------------------------------------------------- 20
# All of these are log|...| antiderivatives; differentiating them makes SymPy emit
# sign/Abs objects that simplify() will not cancel, so each is checked at sample
# points away from the poles (and at points on both sides of every pole).
zero_pts("20(a)", diff(R(1, 5)*log(Abs((x - 1)/(x + 4))), x) - 1/(x**2 + 3*x - 4),
         x, [-6, -3, 0, 1.5, 3])
zero_pts("20(b)", diff(R(1, 6)*log(Abs((x + 1)/(x + 7))), x) - 1/(x**2 + 8*x + 7),
         x, [-10, -4, -0.5, 0.5, 2])
zero_pts("20(c)", diff(x**2/2 - 2*x + 6*log(Abs(x + 2)), x) - (x**2 + 2)/(x + 2),
         x, [-4, -1, 0, 3])
zero_pts("20(d)", diff(-R(7, 2)*log(Abs(x - 1)) + R(9, 2)*log(Abs(x - 3)) + 2/(x - 3), x)
         - (x**2 + x - 16)/((x - 1)*(x - 3)**2), x, [-2, 0, 2, 2.5, 4, 6])
zero_pts("20(e)", diff(log(Abs(x + 2)) + 4/(x + 2) - 2/(x + 2)**2, x) - x**2/(x + 2)**3,
         x, [-5, -1, 0, 2])
zero_pts("20(f)", diff(log(Abs(x)) - R(1, 2)*log(x**2 + 1), x) - 1/(x**3 + x),
         x, [-3, -0.5, 0.5, 2, 5])

# ---------------------------------------------------------------- 21
eq("21(a)", integrate(exp(-x), (x, 0, oo)), 1)
eq("21(b)", integrate(1/(x**2 + 4), (x, -oo, 2)), 3*pi/8)
eq("21(c)", integrate(1/sqrt(9 - x), (x, 0, 9)), 6)
d = integrate(1/(2*x - 1), (x, 0, 1))
chk("21(d) diverges", d in (oo, -oo) or d.is_finite is False or d.has(sp.nan, oo, -oo, sp.zoo),
    "sympy gave %s" % d)
# and by hand: one-sided pieces
chk("21(d) left piece diverges",
    limit(integrate(1/(2*x - 1), (x, 0, b)), b, R(1, 2), '-') == -oo)

def same_region(label, in_A, in_B, box, n=160):
    """sample the bounding box on a grid; the two membership tests must agree."""
    x0, x1, y0, y1 = box
    bad = 0
    for i in range(n):
        px = x0 + (x1 - x0)*(i + 0.513)/n
        for j in range(n):
            py = y0 + (y1 - y0)*(j + 0.271)/n
            if in_A(px, py) != in_B(px, py):
                bad += 1
    chk(label, bad == 0, "%d disagreeing sample points" % bad)


# ---------------------------------------------------------------- 22
# R: upper half of disc (x-1)^2 + y^2 <= 1
def disc(px, py):
    return (px - 1)**2 + py**2 <= 1 and py >= 0


def disc_dxdy(px, py):
    return 0 <= py <= 1 and 1 - sqrt(1 - py**2) <= px <= 1 + sqrt(1 - py**2)


same_region("22 (dxdy) limits describe R", disc, disc_dxdy, (0, 2, -0.1, 1.1))
A1 = integrate(integrate(1, (y, 0, sqrt(1 - (x - 1)**2))), (x, 0, 2))
A2 = integrate(integrate(1, (x, 1 - sqrt(1 - y**2), 1 + sqrt(1 - y**2))), (y, 0, 1))
eq("22 (dxdy) area = pi/2", A2, pi/2)
eqn("22 (dydx) area = pi/2 (numeric)", quad_mp(lambda s: mp.sqrt(1 - (s - 1)**2), 0, 2), N(pi/2), 1e-13)
g = x**2*y
eq("22 order-swap (test f=x^2 y)",
   integrate(integrate(g, (y, 0, sqrt(1 - (x - 1)**2))), (x, 0, 2)),
   integrate(integrate(g, (x, 1 - sqrt(1 - y**2), 1 + sqrt(1 - y**2))), (y, 0, 1)))

# ---------------------------------------------------------------- 23
# R: triangle (0,0),(2,4),(3,3); y=x below for 0<=x<=3, y=2x for x<=2, y=6-x for 2<=x<=3
def tri(px, py):
    """barycentric test for the triangle (0,0),(2,4),(3,3)"""
    (ax, ay), (bx, by), (cx, cy) = (0, 0), (2, 4), (3, 3)
    d = (by - cy)*(ax - cx) + (cx - bx)*(ay - cy)
    l1 = ((by - cy)*(px - cx) + (cx - bx)*(py - cy))/d
    l2 = ((cy - ay)*(px - cx) + (ax - cx)*(py - cy))/d
    l3 = 1 - l1 - l2
    return l1 >= -1e-12 and l2 >= -1e-12 and l3 >= -1e-12


def tri_slices(px, py):
    if 0 <= px <= 2:
        lo, hi = px, 2*px
    elif 2 < px <= 3:
        lo, hi = px, 6 - px
    else:
        return False
    return lo <= py <= hi


same_region("23 vertical slices describe R", tri, tri_slices, (-0.1, 3.1, -0.1, 4.1))
I1 = integrate(integrate(1, (y, x, 2*x)), (x, 0, 2)) \
    + integrate(integrate(1, (y, x, 6 - x)), (x, 2, 3))
eq("23 area = area of triangle = 3", I1, 3)
sha = R(1, 2)*abs(0*(4 - 3) + 2*(3 - 0) + 3*(0 - 4))
eq("23 area matches shoelace", I1, sha)
h = x*y**2
J_slices = integrate(integrate(h, (y, x, 2*x)), (x, 0, 2)) \
    + integrate(integrate(h, (y, x, 6 - x)), (x, 2, 3))
J_horiz = integrate(integrate(h, (x, y/2, y)), (y, 0, 3)) \
    + integrate(integrate(h, (x, y/2, 6 - y)), (y, 3, 4))
eq("23 test f=x y^2 (two orders)", J_slices, J_horiz)

# ---------------------------------------------------------------- 24
eq("24(a)", integrate(integrate(cos(pi*x**2), (y, 0, 2*x)), (x, R(1, 2), 1)), -sqrt(2)/(2*pi))
eq("24(b)", integrate(integrate(x*exp(y**3), (x, -y, 2*y)), (y, 0, 2)), (exp(8) - 1)/2)

# ---------------------------------------------------------------- 25
eq("25(a)",
   integrate(integrate(exp(x)*exp(y), (y, 0, x/2)), (x, 0, 2)),
   integrate(integrate(exp(x)*exp(y), (x, 2*y, 2)), (y, 0, 1)))
eq("25(a) value", integrate(integrate(exp(x)*exp(y), (x, 2*y, 2)), (y, 0, 1)),
   R(2, 3)*exp(3) - exp(2) + R(1, 3))
eq("25(b)",
   integrate(integrate(sin(x)/x, (x, y, pi)), (y, 0, pi)),
   integrate(integrate(sin(x)/x, (y, 0, x)), (x, 0, pi)))
eq("25(b) value", integrate(integrate(sin(x)/x, (y, 0, x)), (x, 0, pi)), 2)

print()
print("%d/%d checks passed" % (sum(results), len(results)))
