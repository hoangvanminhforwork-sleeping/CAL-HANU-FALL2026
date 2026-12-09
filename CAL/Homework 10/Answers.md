**PROBLEM SET 10. DIFFERENTIAL EQUATIONS**

> Source: `Homework 10.pdf` (1 page). All **6 numbered problems / 24 subparts** are
> solved below; every solution was re-derived with SymPy (`checks.py`, 41/41 checks).
>
> Separability criterion used throughout: for $y'=F(x,y)$,
> $$y'=f(x)g(y)\ \text{on a region where }F\neq0
> \iff \frac{\partial^2}{\partial x\,\partial y}\ln|F|=0
> \iff F\,F_{xy}-F_xF_y=0 .$$
> Linearity criterion: $y'=F(x,y)$ is linear $\iff F$ is affine in $y$, i.e. $F_{yy}=0$.

---

**1.** Which of the given differential equations are separable?

**Solution.**
a. $\dfrac{dy}{dx}=f(x)g(y)$ — separate by dividing by $g(y)$ (on any interval with $g(y)\neq0$):
$$\frac{dy}{g(y)}=f(x)\,dx .$$
Criterion: $F F_{xy}-F_xF_y=(fg)(f'g')-(f'g)(fg')=0$. ✓ **Separable.**

b. $\dfrac{dy}{dx}=\dfrac{f(x)}{g(y)}$ — multiply by $g(y)$: $g(y)\,dy=f(x)\,dx$.
Criterion: $F=\frac fg$ gives $F F_{xy}-F_xF_y=-\frac{ff'g'}{g^3}+\frac{ff'g'}{g^3}=0$. ✓ **Separable.**

c. $\dfrac{dy}{dx}=f(x)+g(y)$ — a **sum** does not factor into $f(x)g(y)$.
Criterion: $F=f(x)+g(y)$ has $F_{xy}=0$, so
$$F F_{xy}-F_xF_y=-f'(x)g'(y),$$
which vanishes only in the degenerate cases $f'\equiv0$ or $g'\equiv0$ (then the equation is really $y'=f(x)+c$, separable). **Not separable in general.** For example $f=e^x+1$, $g=1+y^2$ gives residual $-3e^{1/2}\neq0$.

d. $\dfrac{dy}{dx}=\sqrt{f(x)g(y)}$ — divide by $\sqrt{g(y)}$ (need $f(x)g(y)\ge0$ on the domain):
$$\frac{dy}{\sqrt{g(y)}}=\sqrt{f(x)}\,dx .$$
Criterion: with $F=\sqrt{fg}$, $F_x=\frac{f'g}{2F}$, $F_y=\frac{fg'}{2F}$ and $F_{xy}=\frac{f'g'}{4F}$, so $F F_{xy}-F_xF_y=\frac{f'g'}{4}-\frac{f'g'}{4}=0$. ✓ **Separable.**

$$\boxed{\text{Separable: (a), (b), (d).}\qquad \text{(c) is not separable (except degenerate } f'g'\equiv0\text{).}}$$

---

**2.** Solve the differential equation by the method of separation of variables.

**Solution.**

a. $\dfrac{dy}{dx}=(1+y^2)x^2$. Divide by $1+y^2$ (never zero) and integrate:
$$\int\frac{dy}{1+y^2}=\int x^2\,dx\ \Longrightarrow\ \arctan y=\frac{x^3}{3}+C .$$
Inverting, on any interval where $\frac{x^3}{3}+C\in\left(-\frac\pi2,\frac\pi2\right)$,
$$\boxed{y=\tan\!\left(\frac{x^3}{3}+C\right)}.$$
(No solutions are lost: $1+y^2>0$ everywhere.)

b. $(1+y^2)y'=e^xy$. This is separable,
$$\frac{1+y^2}{y}\,dy=e^x\,dx\ \Longrightarrow\ \int\left(\frac1y+y\right)dy=\int e^x dx$$
$$\boxed{\ln|y|+\frac{y^2}{2}=e^x+C}$$
on any interval with $y\neq0$. The division by $y$ discards the equilibrium solution $y\equiv0$, which does satisfy the ODE and must be listed separately. The relation is implicit: writing $u=y^2$ turns it into $u e^{u}=e^{2(e^{x}+C)}$, so the explicit branches are $y=\pm\sqrt{W\!\left(e^{2(e^{x}+C)}\right)}$ ($W$ = Lambert $W$); the implicit form is the standard answer.

---

**3.** Solve the initial-value problem by the method of separation of variables.

**Solution.**

a. $y'=1+y^2,\ y(0)=1$:
$$\int\frac{dy}{1+y^2}=\int dx\ \Longrightarrow\ \arctan y=x+C,\qquad \arctan 1=0+C\Rightarrow C=\frac{\pi}{4}.$$
$$\boxed{y=\tan\!\left(x+\frac{\pi}{4}\right)},\qquad -\frac{3\pi}{4}<x<\frac{\pi}{4}.$$
The solution blows up at the ends of that interval, where $x+\frac\pi4\to\pm\frac\pi2$.

b. $y'=\dfrac{y^5}{x(1+y^4)},\ y(1)=1$. Separate and integrate:
$$\frac{1+y^4}{y^5}\,dy=\frac{dx}{x}\ \Longrightarrow\ \int\left(y^{-5}+y^{-1}\right)dy=\ln|x|+C$$
$$-\frac{1}{4y^4}+\ln|y|=\ln|x|+C .$$
Initial condition $(x,y)=(1,1)$: $-\frac14+0=0+C\Rightarrow C=-\frac14$. Hence
$$\boxed{\ln|y|-\frac{1}{4y^4}=\ln|x|-\frac14}
\quad\text{i.e.}\quad
\boxed{\ln\left|\frac{y}{x}\right|=\frac{1-y^4}{4y^4}},\qquad x>0,\ y>0 .$$
The relation is implicit (a logarithm plus a rational term in $y$, not solvable for $y$ in elementary functions); it defines $y$ uniquely near $(1,1)$ since $\partial_y\Phi=y^{-5}+y^{-1}=2\neq0$ there.

---

**4.** Solve the differential equation by the method of integrating factors.

**Solution.** In each part write the equation as $y'+P(x)y=Q(x)$ and use $\mu=e^{\int P\,dx}$, so that $(\mu y)'=\mu Q$.

a. $y'+4y=e^{-3x}$: $P=4$, $\mu=e^{4x}$.
$$(e^{4x}y)'=e^{4x}e^{-3x}=e^{x}\ \Longrightarrow\ e^{4x}y=e^{x}+C$$
$$\boxed{y=e^{-3x}+Ce^{-4x}}$$

b. $y'+2xy=x$: $P=2x$, $\mu=e^{x^2}$.
$$(e^{x^2}y)'=xe^{x^2}\ \Longrightarrow\ e^{x^2}y=\tfrac12e^{x^2}+C$$
$$\boxed{y=\frac12+Ce^{-x^2}}$$

c. $y'+y=\cos(e^x)$: $P=1$, $\mu=e^{x}$.
$$(e^{x}y)'=e^{x}\cos(e^{x})\ \Longrightarrow\ e^{x}y=\sin(e^{x})+C\quad(\text{since }\tfrac{d}{dx}\sin(e^x)=e^x\cos(e^x))$$
$$\boxed{y=e^{-x}\big[\sin(e^{x})+C\big]}$$

d. $2y'+4y=1$, i.e. $y'+2y=\tfrac12$: $P=2$, $\mu=e^{2x}$.
$$(e^{2x}y)'=\tfrac12e^{2x}\ \Longrightarrow\ e^{2x}y=\tfrac14e^{2x}+C$$
$$\boxed{y=\frac14+Ce^{-2x}}$$

e. $(x^2+1)y'+xy=0$, i.e. $y'+\dfrac{x}{x^2+1}y=0$: $\mu=\exp\!\left(\tfrac12\ln(x^2+1)\right)=\sqrt{x^2+1}$.
$$\left(\sqrt{x^2+1}\,y\right)'=0\ \Longrightarrow\ \sqrt{x^2+1}\,y=C$$
$$\boxed{y=\frac{C}{\sqrt{x^2+1}}}$$

f. $y'+y+\dfrac{1}{1-e^{x}}=0$, i.e. $y'+y=\dfrac{1}{e^{x}-1}$: $P=1$, $\mu=e^{x}$.
$$(e^{x}y)'=\frac{e^{x}}{e^{x}-1}\ \Longrightarrow\ e^{x}y=\ln|e^{x}-1|+C$$
$$\boxed{y=e^{-x}\big[\ln|e^{x}-1|+C\big]}$$
The coefficient $\frac{1}{1-e^x}$ is singular at $x=0$, so a solution exists on $(-\infty,0)$ or on $(0,\infty)$, never across $0$; on each such interval $|e^x-1|$ is either $e^x-1$ or $1-e^x$.

---

**5.** Solve the initial-value problem by the method of integrating factors.

**Solution.**

a. $xy'+y=x,\ y(1)=2$. The left side is already exact: $(xy)'=x$, so $xy=\frac{x^2}{2}+C$, i.e. $y=\frac x2+\frac Cx$. Then $2=\frac12+C\Rightarrow C=\frac32$:
$$\boxed{y=\frac{x}{2}+\frac{3}{2x}}$$

b. $xy'-y=x^2,\ y(1)=-1$. Divide by $x$: $y'-\frac1xy=x$, $P=-\frac1x$, $\mu=\frac1x$.
$$\left(\frac yx\right)'=1\ \Longrightarrow\ \frac yx=x+C\ \Longrightarrow\ y=x^2+Cx .$$
$-1=1+C\Rightarrow C=-2$:
$$\boxed{y=x^2-2x}$$

c. $y'-2xy=2x,\ y(0)=3$: $P=-2x$, $\mu=e^{-x^2}$.
$$\left(e^{-x^2}y\right)'=2xe^{-x^2}\ \Longrightarrow\ e^{-x^2}y=-e^{-x^2}+C\ \Longrightarrow\ y=-1+Ce^{x^2}.$$
$3=-1+C\Rightarrow C=4$:
$$\boxed{y=4e^{x^2}-1}$$

d. $\dfrac{dy}{dt}+y=2,\ y(0)=1$: $\mu=e^{t}$.
$$\left(e^{t}y\right)'=2e^{t}\ \Longrightarrow\ e^{t}y=2e^{t}+C\ \Longrightarrow\ y=2+Ce^{-t}.$$
$1=2+C\Rightarrow C=-1$:
$$\boxed{y=2-e^{-t}}$$

e. $y'-xy=x,\ y(0)=3$: $P=-x$, $\mu=e^{-x^2/2}$.
$$\left(e^{-x^2/2}y\right)'=xe^{-x^2/2}\ \Longrightarrow\ e^{-x^2/2}y=-e^{-x^2/2}+C\ \Longrightarrow\ y=-1+Ce^{x^2/2}.$$
$3=-1+C\Rightarrow C=4$:
$$\boxed{y=4e^{x^2/2}-1}$$

f. $xy'+2y=4x^2,\ y(1)=2$. Divide by $x$: $y'+\frac2xy=4x$, $P=\frac2x$, $\mu=x^2$.
$$\left(x^2y\right)'=4x^3\ \Longrightarrow\ x^2y=x^4+C\ \Longrightarrow\ y=x^2+\frac{C}{x^2}.$$
$2=1+C\Rightarrow C=1$:
$$\boxed{y=x^2+\frac{1}{x^2}}$$

---

**6.** Classify the following first-order differential equations as separable, linear, both, or neither.

**Solution.** Write each equation as $y'=F(x,y)$. *Linear* $\iff F_{yy}=0$ (equivalently the equation can be put in the form $y'+P(x)y=Q(x)$); *separable* $\iff F F_{xy}-F_xF_y=0$.

a. $y'-3y=\sin x$, i.e. $y'=\underbrace{3y+\sin x}_{F}$. Here $F_{yy}=0$ and $P=-3$, $Q=\sin x$: **linear**. But $F F_{xy}-F_xF_y=-3\cos x\not\equiv0$, and a sum $3y+\sin x$ does not factor as $f(x)g(y)$: **not separable**.

b. $y'+xy=x$, i.e. $y'=x(1-y)$. **Linear** ($P=x$, $Q=x$) and **separable** ($f(x)=x$, $g(y)=1-y$; check $F F_{xy}-F_xF_y=0$): **both**.

c. $y\dfrac{dy}{dx}-x=1$, i.e. $y'=\dfrac{x+1}{y}$. **Separable** ($y\,dy=(x+1)dx$), but $F_{yy}=\dfrac{2(x+1)}{y^3}\not\equiv0$ because of the product $y\,y'$: **not linear**.

d. $y'+xy^2=\sin(xy)$, i.e. $y'=\sin(xy)-xy^2$. Not linear ($F_{yy}=-x\big(x\sin(xy)+2\big)\neq0$) and not separable (mixed term $\sin(xy)$ couples $x$ and $y$): **neither**.

$$\boxed{\text{(a) linear only}\quad\text{(b) both}\quad\text{(c) separable only}\quad\text{(d) neither}}$$

| | equation | separable | linear | verdict |
|---|---|---|---|---|
| (a) | $y'-3y=\sin x$ | no | yes | linear |
| (b) | $y'+xy=x$ | yes | yes | both |
| (c) | $yy'-x=1$ | yes | no | separable |
| (d) | $y'+xy^2=\sin(xy)$ | no | no | neither |

---

### Verification (`checks.py`)

The script re-derives every statement above independently of this write-up:

* **Problem 1** — the symbolic identity $F F_{xy}-F_xF_y=0$ is evaluated for the four general forms with $f,g$ left as arbitrary functions, plus a concrete witness $(f,g)=(e^x+1,1+y^2)$ showing (c) fails.
* **Problem 2–4** — explicit answers are substituted into the ODE and the residual is simplified to $0$; implicit answers are verified by the total derivative $\frac{d}{dx}\Phi(x,y)=\Phi_x+\Phi_y\,y'$ with $y'$ taken from the ODE (this vanishes identically only if the level curves are solutions). Problems 2(a) and 3(a) are cross-checked against `sympy.dsolve`, 2(b) and 3(b) additionally against a finite-difference residual evaluated on the solution curve.
* **Problem 5** — six residuals plus six initial conditions ($12$ checks).
* **Problem 6** — the structural tests $F_{yy}=0$ and $F F_{xy}-F_xF_y=0$.

Run it with

```
D:\HANU_FIT\NCKH\Culinary_CSI_Translation_Though_Dynamic_Fact_Insertion\research-scale-100k\.venv\Scripts\python.exe "D:\HANU_FIT\Mathematics\CAL\Homework 10\checks.py"
```

Result: `TOTAL: 41/41 checks passed`.
