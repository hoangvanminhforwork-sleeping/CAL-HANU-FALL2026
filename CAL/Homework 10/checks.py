"""
Verification harness for Homework 10 -- PROBLEM SET 10. DIFFERENTIAL EQUATIONS.

Every answer in Answers.md is re-derived here independently of the write-up:
  * explicit solutions  -> substituted into the ODE, residual must simplify to 0;
  * implicit solutions  -> total derivative d/dx[Phi(x,y)] with y' taken from the
                           ODE must vanish identically;
  * IVPs                -> the constant is fixed from the initial condition and the
                           condition is re-checked numerically as well;
  * classification      -> structural tests (F_yy = 0 for linear; the zero-curvature
                           criterion F*F_xy - F_x*F_y = 0 for separable).

One PASS/FAIL line per check, final count at the end.

Interpreter:
  D:\\...\\research-scale-100k\\.venv\\Scripts\\python.exe
"""

import sympy as sp

x, y, t, C = sp.symbols("x y t C")
X = sp.Function("X")          # placeholder for odesimp / dsolve
Y = sp.Function("Y")

results = []


def check(name, ok, detail=""):
    results.append(bool(ok))
    tag = "PASS" if ok else "FAIL"
    print(f"{tag}  {name}" + (f"   [{detail}]" if detail else ""))


def zero(expr):
    """True iff expr simplifies to 0 (tolerating symbolically-equal forms)."""
    e = sp.simplify(sp.together(sp.expand(sp.simplify(expr))))
    return e == 0


# ---------------------------------------------------------------------------
# 1. Which equations are separable?
#    Criterion:  y' = F(x,y) is separable on a region where F != 0 iff
#        F * F_xy - F_x * F_y = 0      (i.e. ln|F| has zero mixed derivative).
# ---------------------------------------------------------------------------
print("\n== 1. Separability test ==")

f = sp.Function("f")
g = sp.Function("g")


def curvature(F):
    """Symbolic separability residual F*Fxy - Fx*Fy."""
    return sp.simplify(F * sp.diff(F, x, y) - sp.diff(F, x) * sp.diff(F, y))


F1a = f(x) * g(y)
F1b = f(x) / g(y)
F1c = f(x) + g(y)
F1d = sp.sqrt(f(x) * g(y))

check("1(a)  dy/dx=f(x)g(y) is separable", zero(curvature(F1a)), "F*Fxy-Fx*Fy = 0")
check("1(b)  dy/dx=f(x)/g(y) is separable", zero(curvature(F1b)), "F*Fxy-Fx*Fy = 0")
check(
    "1(c)  dy/dx=f(x)+g(y) is NOT separable",
    not zero(curvature(F1c)),
    "F*Fxy-Fx*Fy = -f'(x)g'(y) != 0",
)
check("1(d)  dy/dx=sqrt(f(x)g(y)) is separable", zero(curvature(F1d)), "F*Fxy-Fx*Fy = 0")

# concrete witness that (c) really fails for non-degenerate f, g
F1c_num = (sp.exp(x) + 1) + (1 + y**2)
res_c = sp.simplify(curvature(F1c_num).subs({x: sp.Rational(1, 2), y: sp.Rational(3, 2)}))
check("1(c)  witness with f=e^x+1, g=1+y^2", not zero(res_c), f"residual = {res_c}")

# ---------------------------------------------------------------------------
# 2. Separation of variables (general solution)
# ---------------------------------------------------------------------------
print("\n== 2. Separation of variables ==")

# 2(a) dy/dx = (1+y^2) x^2   ->  arctan y = x^3/3 + C  ->  y = tan(x^3/3 + C)
y2a = sp.tan(x**3 / 3 + C)
check(
    "2(a)  y = tan(x^3/3 + C) satisfies y'=(1+y^2)x^2",
    zero(sp.diff(y2a, x) - (1 + y2a**2) * x**2),
)
check(
    "2(a)  antiderivative form arctan(y) - x^3/3 is constant",
    zero(sp.diff(sp.atan(y2a) - x**3 / 3, x)),
)
sol_2a = sp.dsolve(sp.Eq(sp.Derivative(Y(x), x), (1 + Y(x) ** 2) * x**2))
check(
    "2(a)  dsolve agrees: y = tan(C1 + x^3/3)",
    zero(sol_2a.rhs.subs(sp.Symbol("C1"), C) - y2a),
    f"dsolve -> {sol_2a.rhs}",
)

# 2(b) (1+y^2) y' = e^x y  ->  ln|y| + y^2/2 = e^x + C
Phi2b = sp.log(y) + y**2 / 2 - sp.exp(x)
yp2b = sp.exp(x) * y / (1 + y**2)
check(
    "2(b)  d/dx[ln|y|+y^2/2-e^x] = 0 along (1+y^2)y'=e^x y",
    zero(sp.diff(Phi2b, x) + sp.diff(Phi2b, y) * yp2b),
)
# numeric residual of the implicit curve: pick x0, solve Phi = const for y, then
# finite-difference the TOTAL derivative d/dx[Phi(x,y(x))] = Phi_x + Phi_y*y' along it
Phi2b_f = sp.lambdify((x, y), Phi2b, "math")
yp2b_f = sp.lambdify((x, y), yp2b, "math")
Phi2b_dy = sp.lambdify((x, y), sp.diff(Phi2b, y), "math")
x0, y0 = 0.5, sp.nsolve(Phi2b.subs(x, 0.5) - 1.0, y, 1.0)
y0 = float(y0)
h = 1e-6
fd = (Phi2b_f(x0 + h, y0) - Phi2b_f(x0 - h, y0)) / (2 * h)
tot = fd + Phi2b_dy(x0, y0) * yp2b_f(x0, y0)
check("2(b)  numeric finite-difference residual", abs(tot) < 1e-5, f"|residual| = {abs(tot):.2e}")
# the explicit Lambert-W branch quoted in the write-up
y2b_explicit = sp.sqrt(sp.LambertW(sp.exp(2 * (sp.exp(x) + C))))
check(
    "2(b)  explicit branch y=sqrt(W(e^{2(e^x+C)})) satisfies the ODE",
    zero((1 + y2b_explicit**2) * sp.diff(y2b_explicit, x) - sp.exp(x) * y2b_explicit),
)

# ---------------------------------------------------------------------------
# 3. Initial-value problems by separation
# ---------------------------------------------------------------------------
print("\n== 3. IVP by separation of variables ==")

# 3(a) y' = 1+y^2, y(0)=1  ->  y = tan(x + pi/4)
y3a = sp.tan(x + sp.pi / 4)
check("3(a)  y = tan(x+pi/4) satisfies y'=1+y^2", zero(sp.diff(y3a, x) - (1 + y3a**2)))
check("3(a)  y(0) = 1", sp.simplify(y3a.subs(x, 0)) == 1, f"y(0) = {y3a.subs(x,0)}")
check(
    "3(a)  dsolve with ic agrees",
    zero(sp.dsolve(sp.Eq(sp.Derivative(Y(x), x), 1 + Y(x) ** 2), ics={Y(0): 1}).rhs - y3a),
)

# 3(b) y' = y^5/(x(1+y^4)), y(1)=1 -> -1/(4y^4) + ln|y| = ln|x| - 1/4
Phi3b = -1 / (4 * y**4) + sp.log(y) - sp.log(x)
yp3b = y**5 / (x * (1 + y**4))
check(
    "3(b)  d/dx[-1/(4y^4)+ln|y|-ln|x|] = 0 along the ODE",
    zero(sp.diff(Phi3b, x) + sp.diff(Phi3b, y) * yp3b),
)
check(
    "3(b)  curve passes through (1,1) with constant C=-1/4",
    sp.simplify(Phi3b.subs({x: 1, y: 1}) + sp.Rational(1, 4)) == 0,
    f"Phi(1,1) = {sp.simplify(Phi3b.subs({x:1,y:1}))}",
)
# numeric residual on the solution curve through (1,1), evaluated at x = 2
Phi3b_f = sp.lambdify((x, y), Phi3b, "math")
y_at_2 = float(sp.nsolve(Phi3b.subs(x, 2) + sp.Rational(1, 4), y, 1.2))
yp3b_f = sp.lambdify((x, y), yp3b, "math")
Phi3b_df = sp.lambdify((x, y), sp.diff(Phi3b, x), "math")
Phi3b_dy = sp.lambdify((x, y), sp.diff(Phi3b, y), "math")
x1 = 2.0
tot = Phi3b_df(x1, y_at_2) + Phi3b_dy(x1, y_at_2) * yp3b_f(x1, y_at_2)
check(
    "3(b)  numeric check at x=2 on the curve",
    abs(tot) < 1e-8,
    f"y(2) = {y_at_2:.6f}, |residual| = {abs(tot):.2e}",
)

# ---------------------------------------------------------------------------
# 4. Integrating factors (general solution)
# ---------------------------------------------------------------------------
print("\n== 4. Integrating factors (general) ==")

# (a) y' + 4y = e^{-3x},  mu = e^{4x}  ->  y = e^{-3x} + C e^{-4x}
y4a = sp.exp(-3 * x) + C * sp.exp(-4 * x)
check("4(a)  y = e^{-3x}+C e^{-4x}", zero(sp.diff(y4a, x) + 4 * y4a - sp.exp(-3 * x)))

# (b) y' + 2xy = x,  mu = e^{x^2}  ->  y = 1/2 + C e^{-x^2}
y4b = sp.Rational(1, 2) + C * sp.exp(-x**2)
check("4(b)  y = 1/2 + C e^{-x^2}", zero(sp.diff(y4b, x) + 2 * x * y4b - x))

# (c) y' + y = cos(e^x),  mu = e^x  ->  y = e^{-x}(sin(e^x)+C)
y4c = sp.exp(-x) * (sp.sin(sp.exp(x)) + C)
check("4(c)  y = e^{-x}(sin(e^x)+C)", zero(sp.diff(y4c, x) + y4c - sp.cos(sp.exp(x))))

# (d) 2y' + 4y = 1,  i.e. y' + 2y = 1/2  ->  y = 1/4 + C e^{-2x}
y4d = sp.Rational(1, 4) + C * sp.exp(-2 * x)
check("4(d)  2y'+4y=1, y = 1/4 + C e^{-2x}", zero(2 * sp.diff(y4d, x) + 4 * y4d - 1))

# (e) (x^2+1)y' + xy = 0,  mu = sqrt(x^2+1)  ->  y = C/sqrt(x^2+1)
y4e = C / sp.sqrt(x**2 + 1)
check("4(e)  y = C/sqrt(x^2+1)", zero((x**2 + 1) * sp.diff(y4e, x) + x * y4e))

# (f) y' + y + 1/(1-e^x) = 0,  mu = e^x  ->  y = e^{-x}(ln|e^x-1| + C)
y4f_pos = sp.exp(-x) * (sp.log(sp.exp(x) - 1) + C)      # branch x > 0
y4f_neg = sp.exp(-x) * (sp.log(1 - sp.exp(x)) + C)      # branch x < 0
rhs4f = lambda yy: sp.diff(yy, x) + yy + 1 / (1 - sp.exp(x))
check("4(f)  y = e^{-x}(ln(e^x-1)+C), branch x>0", zero(rhs4f(y4f_pos)))
check("4(f)  y = e^{-x}(ln(1-e^x)+C), branch x<0", zero(rhs4f(y4f_neg)))
# numeric confirmation of the |.| branch at a point x<0
yf = sp.lambdify((x, C), y4f_neg.subs(C, 0.7), "math")
ode_f = lambda xx: yf(xx + 1e-6, 0) - yf(xx - 1e-6, 0)
res = ode_f(-1.0) / 2e-6 + yf(-1.0, 0) + 1 / (1 - sp.exp(-1.0))
check("4(f)  numeric residual at x = -1", abs(res) < 1e-5, f"residual = {res:.2e}")

# ---------------------------------------------------------------------------
# 5. Initial-value problems with integrating factors
# ---------------------------------------------------------------------------
print("\n== 5. IVP with integrating factors ==")

cases5 = [
    # (label, y(x), ODE residual expr, x0, y0)
    ("5(a)", x / 2 + 3 / (2 * x), lambda yy: x * sp.diff(yy, x) + yy - x, 1, 2),
    ("5(b)", x**2 - 2 * x, lambda yy: x * sp.diff(yy, x) - yy - x**2, 1, -1),
    ("5(c)", 4 * sp.exp(x**2) - 1, lambda yy: sp.diff(yy, x) - 2 * x * yy - 2 * x, 0, 3),
    ("5(d)", 2 - sp.exp(-t), lambda yy: sp.diff(yy, t) + yy - 2, 0, 1),
    ("5(e)", 4 * sp.exp(x**2 / 2) - 1, lambda yy: sp.diff(yy, x) - x * yy - x, 0, 3),
    ("5(f)", x**2 + 1 / x**2, lambda yy: x * sp.diff(yy, x) + 2 * yy - 4 * x**2, 1, 2),
]

for label, yy, resfun, x0, y0 in cases5:
    var = t if yy.has(t) else x
    check(f"{label}  ODE residual", zero(resfun(yy)))
    val = sp.simplify(yy.subs(var, x0))
    check(f"{label}  initial condition y({x0}) = {y0}", val == y0, f"y({x0}) = {val}")

# ---------------------------------------------------------------------------
# 6. Classification: separable / linear / both / neither
#    linear  <=>  y' = F(x,y) with F_yy = 0   (F affine in y)
#    separable <=> F*F_xy - F_x*F_y = 0
# ---------------------------------------------------------------------------
print("\n== 6. Classification ==")


def is_linear(F):
    return zero(sp.diff(F, y, 2))


def is_separable(F):
    return zero(curvature(F))


# (a) y' = 3y + sin x                         -> linear only
Fa = 3 * y + sp.sin(x)
check(
    "6(a)  y'-3y=sin x : linear, not separable",
    is_linear(Fa) and not is_separable(Fa),
    f"F_yy = {sp.simplify(sp.diff(Fa,y,2))}, sep-residual = {curvature(Fa)}",
)

# (b) y' = x(1-y)                             -> both
Fb = x - x * y
check(
    "6(b)  y'+xy=x : both separable and linear",
    is_linear(Fb) and is_separable(Fb),
    f"F_yy = 0, sep-residual = {curvature(Fb)}",
)

# (c) y y' - x = 1  ->  y' = (x+1)/y          -> separable only
Fc = (x + 1) / y
check(
    "6(c)  yy'-x=1 : separable, not linear",
    is_separable(Fc) and not is_linear(Fc),
    f"F_yy = {sp.simplify(sp.diff(Fc,y,2))}, sep-residual = {curvature(Fc)}",
)

# (d) y' = sin(xy) - x y^2                    -> neither
Fd = sp.sin(x * y) - x * y**2
check(
    "6(d)  y'+xy^2=sin(xy) : neither",
    not is_linear(Fd) and not is_separable(Fd),
    f"F_yy = {sp.simplify(sp.diff(Fd,y,2))}, sep-residual = {curvature(Fd)}",
)

# ---------------------------------------------------------------------------
print("\n" + "-" * 60)
print(f"TOTAL: {sum(results)}/{len(results)} checks passed"
      + ("" if all(results) else f"   ({len(results)-sum(results)} FAILED)"))
