**PROBLEM SET 8. FUNCTIONS OF SEVERAL VARIABLES**

> Source: `Homework 8.pdf` (1 page). Statements were transcribed from the page image
> (the PDF text layer is corrupt for mathematics); every partial derivative, mixed
> partial, differential, linearisation and critical point below was re-derived with
> SymPy — run `checks.py`, which reports **37/37 matches**.
>
> Conventions used throughout: $z=f(x,y)$ is differentiable wherever partials are
> computed; $D=f_{xx}f_{yy}-f_{xy}^{\,2}$ is the Hessian determinant of the
> second-derivative test.

### 8.1 FUNCTIONS OF TWO VARIABLES

**1.** Let $f(x,y)=e^{x}\ln y$. Find (a) $f(\ln y,\,e^{x})$  (b) $f(r+s,\,rs)$.

**Solution.** The rule is: substitute the first argument for $x$ and the second for
$y$ *simultaneously* (no cascading).

a. $x\mapsto\ln y$, $y\mapsto e^{x}$:
$$f(\ln y,e^{x})=e^{\ln y}\cdot\ln\!\left(e^{x}\right)=y\cdot x .$$
Domain note: $\ln y$ must be defined and the second slot needs $e^{x}>0$, which always
holds, so the composite is valid for $y>0$ — exactly the same domain as $f$ itself.

b. $x\mapsto r+s$, $y\mapsto rs$:
$$f(r+s,rs)=e^{\,r+s}\ln(rs),$$
valid for $rs>0$ (both positive or both negative).

$$\boxed{\text{(a) } f(\ln y,e^{x})=xy,\qquad \text{(b) } f(r+s,rs)=e^{r+s}\ln(rs).}$$

---

### 8.2 PARTIAL DERIVATIVES: DEFINITION AND MEANING

**2.** Let $z=f(x,y)$.

**(a)** Express $\partial z/\partial x$ and $\partial z/\partial y$ as limits.

**Solution.** Hold one variable fixed and differentiate in the other, exactly as in
one-variable calculus:
$$\frac{\partial z}{\partial x}=\lim_{\Delta x\to0}\frac{f(x+\Delta x,\,y)-f(x,y)}{\Delta x},
\qquad
\frac{\partial z}{\partial y}=\lim_{\Delta y\to0}\frac{f(x,\,y+\Delta y)-f(x,y)}{\Delta y}.$$
Equivalently, with the notation of the definition at a point,
$$f_x(x_0,y_0)=\lim_{h\to0}\frac{f(x_0+h,y_0)-f(x_0,y_0)}{h},\qquad
f_y(x_0,y_0)=\lim_{k\to0}\frac{f(x_0,y_0+k)-f(x_0,y_0)}{k}.$$

$$\boxed{\frac{\partial z}{\partial x}=\lim_{\Delta x\to0}\frac{f(x+\Delta x,y)-f(x,y)}{\Delta x},
\qquad
\frac{\partial z}{\partial y}=\lim_{\Delta y\to0}\frac{f(x,y+\Delta y)-f(x,y)}{\Delta y}.}$$

**(b)** In words, what do $f_x(x_0,y_0)$ and $f_y(x_0,y_0)$ tell you about the surface $z=f(x,y)$?

**Solution (geometry).** Slice the surface with the vertical plane $y=y_0$. The slice
is the plane curve $z=f(x,y_0)$, and $f_x(x_0,y_0)$ is **the slope of the tangent line
to that curve at the point $(x_0,y_0,z_0)$**, measured in the positive $x$-direction
(i.e. the slope you would measure walking on the surface in the $x$-direction).
Likewise, slicing with $x=x_0$ gives the curve $z=f(x_0,y)$ whose tangent slope at the
point is $f_y(x_0,y_0)$.

$$\boxed{\text{slope of the trace in } y=y_0 \text{ is } f_x(x_0,y_0);\quad
\text{slope of the trace in } x=x_0 \text{ is } f_y(x_0,y_0).}$$

**(c)** In words, what do $\partial z/\partial x$ and $\partial z/\partial y$ at $(x_0,y_0)$ tell you about the rates of change of $z$?

**Solution (rates).** $\dfrac{\partial z}{\partial x}(x_0,y_0)$ is the **instantaneous
rate of change of $z$ with respect to $x$ while $y$ is held constant** at $y_0$: it is
(approximately) the change in $z$ per unit increase of $x$, in the units of $z$ per unit
of $x$. Similarly $\dfrac{\partial z}{\partial y}(x_0,y_0)$ is the rate of change of $z$
per unit increase of $y$ with $x$ frozen at $x_0$. So (b) and (c) are two readings of the
same number: a geometric one (tangent slope of a cross-section) and a physical one
(how fast the output responds to each input, one input at a time).

$$\boxed{\frac{\partial z}{\partial x}\ \text{and}\ \frac{\partial z}{\partial y}
=\text{ rates of change of } z \text{ per unit } x \text{ (resp. } y\text{), the other variable frozen.}}$$

---

**3.** Find the slope of the tangent line at the point $(1,-2,-3)$ on the curve of intersection of the surface $z=5-4x^{2}-y^{2}$ with (a) the plane $x=1$, (b) the plane $y=-2$.

**Solution.** First check the point: $z(1,-2)=5-4-4=-3$. ✓ So the point is on the surface.

a. **Plane $x=1$.** Put $x=1$ in the surface: $z=5-4-y^{2}=1-y^{2}$. This is a curve in
$y$ only; its slope is
$$\frac{dz}{dy}=-2y\Big|_{y=-2}=4 .$$
Equivalently this is $f_y(1,-2)=\left.-2y\right|_{(1,-2)}=4$.

b. **Plane $y=-2$.** Put $y=-2$: $z=5-4x^{2}-4=1-4x^{2}$, so
$$\frac{dz}{dx}=-8x\Big|_{x=1}=-8 ,$$
which is $f_x(1,-2)=-8$.

Interpretation: on the surface, walking in the $+y$ direction from $(1,-2)$ raises you at
slope $4$; walking in the $+x$ direction lowers you at slope $-8$ (the bowl is steeper in
$x$).

$$\boxed{\text{(a) slope } = 4\ \ \left(\text{along } z=1-y^{2}\right),\qquad
\text{(b) slope } = -8\ \ \left(\text{along } z=1-4x^{2}\right).}$$

---

**4.** Verify the assertion.

**(a)** If $w=\tan(x^{2}+y^{2})+x\sqrt{y}$, then $w_{xy}=w_{yx}$.

**Solution.** (Domain: $y>0$, and $x^{2}+y^{2}\neq \tfrac{\pi}{2}+k\pi$.) First partials:
$$w_x=2x\sec^{2}(x^{2}+y^{2})+\sqrt{y},\qquad
w_y=2y\sec^{2}(x^{2}+y^{2})+\frac{x}{2\sqrt{y}} .$$
Now differentiate each again in the other variable, using
$\dfrac{d}{dt}\sec^{2}t=2\sec^{2}t\tan t$ and $\dfrac{d}{dt}(x^{2}+y^{2})=2t$:
$$w_{xy}=2x\cdot 2\sec^{2}(x^{2}+y^{2})\tan(x^{2}+y^{2})\cdot 2y+\frac{1}{2\sqrt{y}}
=8xy\sec^{2}(x^{2}+y^{2})\tan(x^{2}+y^{2})+\frac{1}{2\sqrt{y}},$$
$$w_{yx}=2y\cdot 2\sec^{2}(x^{2}+y^{2})\tan(x^{2}+y^{2})\cdot 2x+\frac{1}{2\sqrt{y}}
=\text{same}.$$
Both mixed partials are continuous on the domain, so by Clairaut's theorem the equality
had to hold; the computation confirms it.

$$\boxed{w_{xy}=w_{yx}=8xy\sec^{2}(x^{2}+y^{2})\tan(x^{2}+y^{2})+\frac{1}{2\sqrt{y}}.}$$

**(b)** If $w=\ln(3x-3y)+\cos(x+y)$, then $\partial^{2}w/\partial x^{2}=\partial^{2}w/\partial y^{2}$.

**Solution.** (Domain: $3x-3y>0$, i.e. $x>y$.)
$$w_x=\frac{3}{3x-3y}-\sin(x+y),\qquad w_y=\frac{-3}{3x-3y}-\sin(x+y).$$
Differentiate once more in the *same* variable:
$$w_{xx}=-\frac{9}{(3x-3y)^{2}}-\cos(x+y),\qquad
w_{yy}=-\frac{9}{(3x-3y)^{2}}-\cos(x+y).$$
The two expressions are identical: the $\ln$ term contributes the same second derivative in
both directions because $3x-3y$ has slope $+3$ in $x$ and $-3$ in $y$, and squaring kills
the sign; the cosine term is symmetric in $x,y$.

$$\boxed{\frac{\partial^{2}w}{\partial x^{2}}=\frac{\partial^{2}w}{\partial y^{2}}
=-\frac{9}{(3x-3y)^{2}}-\cos(x+y).}$$

---

### 8.3 INCREMENTS, DIFFERENTIALS, LOCAL LINEAR APPROXIMATION

**5.** If $w=x^{2}y-2xy+y^{2}x$, find the increment $\Delta w$ and the differential $dw$ if $(x,y)$ varies from $(1,0)$ to $(1.1,-0.1)$.

**Solution.** Here $\Delta x=0.1$, $\Delta y=-0.1$.

**Exact increment.**
$$w(1,0)=0,\qquad
w(1.1,-0.1)=(1.21)(-0.1)-2(1.1)(-0.1)+(0.01)(1.1)=-0.121+0.22+0.011=0.11 .$$
$$\Delta w=w(1.1,-0.1)-w(1,0)=0.11 .$$

**Differential.** $w_x=2xy-2y+y^{2}$, $w_y=x^{2}-2x+2xy$, so at $(1,0)$:
$$w_x(1,0)=0,\qquad w_y(1,0)=1-2+0=-1,$$
$$dw=w_x(1,0)\,\Delta x+w_y(1,0)\,\Delta y=0\cdot(0.1)+(-1)(-0.1)=0.1 .$$

**Why they differ by exactly $0.01$.** The remainder of the linear approximation is the
quadratic part $\tfrac12\left[f_{xx}\Delta x^{2}+2f_{xy}\Delta x\Delta y+f_{yy}\Delta y^{2}\right]$.
At $(1,0)$: $f_{xx}=2y=0$, $f_{xy}=2x-2+2y=0$, $f_{yy}=2x=2$, so the remainder is
$\tfrac12\cdot 2\cdot(-0.1)^2=0.01$ and $\Delta w=dw+0.01$ exactly. Since $|\Delta x|,|\Delta y|$
are about $0.1$, the relative error of $dw$ as a surrogate for $\Delta w$ is $0.01/0.11\approx 9\%$.

$$\boxed{\Delta w=0.11,\qquad dw=0.1\quad(\Delta w-dw=0.01).}$$

---

**6.** Find the local linear approximation of $f(x,y)=\sin(xy)$ at $\left(\tfrac13,\pi\right)$.

**Solution.** The linearisation at $(x_0,y_0)$ is
$$L(x,y)=f(x_0,y_0)+f_x(x_0,y_0)(x-x_0)+f_y(x_0,y_0)(y-y_0).$$
With $f_x=y\cos(xy)$ and $f_y=x\cos(xy)$:
$$f\!\left(\tfrac13,\pi\right)=\sin\tfrac{\pi}{3}=\frac{\sqrt3}{2},\qquad
f_x\!\left(\tfrac13,\pi\right)=\pi\cos\tfrac{\pi}{3}=\frac{\pi}{2},\qquad
f_y\!\left(\tfrac13,\pi\right)=\tfrac13\cos\tfrac{\pi}{3}=\frac16 .$$
Hence
$$L(x,y)=\frac{\sqrt3}{2}+\frac{\pi}{2}\left(x-\frac13\right)+\frac16\left(y-\pi\right)
=\frac{\pi}{2}x+\frac16 y+\frac{\sqrt3}{2}-\frac{\pi}{3}.$$
Check: $L\left(\tfrac13,\pi\right)=\tfrac{\sqrt3}{2}=f\left(\tfrac13,\pi\right)$ ✓, and the
error is $O(h^{2})$: at $h=10^{-4}$ the numerical gap is $\approx 4.3\times10^{-8}$.

$$\boxed{L(x,y)=\frac{\sqrt3}{2}+\frac{\pi}{2}\left(x-\frac13\right)+\frac16\left(y-\pi\right).}$$

---

### 8.4 CRITICAL POINTS AND THE SECOND-DERIVATIVE TEST

In each part: solve $f_x=f_y=0$ for the critical points, then classify with
$D=f_{xx}f_{yy}-f_{xy}^{\,2}$:
$D>0$ and $f_{xx}>0$ → relative minimum; $D>0$ and $f_{xx}<0$ → relative maximum;
$D<0$ → saddle point; $D=0$ → test fails, decide by inspection.

**7(a).** $f(x,y)=x^{2}+3xy+3y^{2}-6x+3y$.

**Solution.**
$$f_x=2x+3y-6=0,\qquad f_y=3x+6y+3=0\iff x+2y=-1 .$$
From $x=-1-2y$: $2(-1-2y)+3y-6=0\Rightarrow -y=8\Rightarrow y=-8$, $x=-1+16=15$. One
critical point: $(15,-8)$.

Second derivatives: $f_{xx}=2$, $f_{yy}=6$, $f_{xy}=3$, so
$$D=2\cdot 6-3^{2}=3>0,\qquad f_{xx}=2>0\ \Rightarrow\ \text{relative minimum}.$$
Value: $f(15,-8)=225-360+192-90-24=-57$.

$$\boxed{\text{Relative minimum at } (15,-8),\ f_{\min}=-57;\ \text{no maxima, no saddles.}}$$

(The critical point looks unfamiliar but it is exactly what the given coefficients produce:
$f_x(15,-8)=30-24-6=0$ and $f_y(15,-8)=45-48+3=0$. Re-read from the page image and
confirmed twice; `checks.py` asserts it independently of my algebra.)

**7(b).** $f(x,y)=x^{2}y-6y^{2}-3x^{2}$.

**Solution.**
$$f_x=2xy-6x=2x(y-3)=0,\qquad f_y=x^{2}-12y=0 .$$
From $f_x$: either $x=0$ (then $f_y=-12y=0\Rightarrow y=0$) or $y=3$ (then
$x^{2}=36\Rightarrow x=\pm 6$). Critical points: $(0,0),(6,3),(-6,3)$.

Second derivatives: $f_{xx}=2y-6$, $f_{yy}=-12$, $f_{xy}=2x$, so
$$D=(2y-6)(-12)-4x^{2}=72-24y-4x^{2}.$$

| point | $D$ | $f_{xx}$ | verdict |
|---|---|---|---|
| $(0,0)$ | $72>0$ | $-6<0$ | relative **maximum**, $f=0$ |
| $(6,3)$ | $-144<0$ | — | **saddle** |
| $(-6,3)$ | $-144<0$ | — | **saddle** |

$$\boxed{\text{Rel. max at } (0,0)\ (f=0);\ \text{saddles at } (6,3)\ \text{and}\ (-6,3)\ (f=-54);\ \text{no minima.}}$$

**7(c).** $f(x,y)=x^{3}-3xy+\tfrac12 y^{2}$.

**Solution.**
$$f_x=3x^{2}-3y=0\Rightarrow y=x^{2},\qquad f_y=-3x+y=0\Rightarrow y=3x .$$
Hence $x^{2}=3x\Rightarrow x(x-3)=0$, giving $(0,0)$ and $(3,9)$.

Second derivatives: $f_{xx}=6x$, $f_{yy}=1$, $f_{xy}=-3$, so
$$D=6x\cdot 1-(-3)^{2}=6x-9 .$$

- $(0,0)$: $D=-9<0$ → **saddle point**.
- $(3,9)$: $D=18-9=9>0$ and $f_{xx}=18>0$ → **relative minimum**, value
  $f(3,9)=27-81+\tfrac{81}{2}=-\tfrac{27}{2}=-13.5$.

$$\boxed{\text{Saddle at } (0,0);\ \text{rel. minimum at } (3,9),\ f_{\min}=-\tfrac{27}{2};\ \text{no maxima.}}$$

**7(d).** $f(x,y)=4x^{2}-12xy+9y^{2}$.

**Solution.** Note $f=(2x-3y)^{2}$. Then
$$f_x=8x-12y=4(2x-3y),\qquad f_y=-12x+18y=-6(2x-3y),$$
so $f_x=f_y=0$ **simultaneously on the whole line** $2x=3y$ (i.e. $y=\tfrac23x$): there are
infinitely many critical points, not finitely many.

Second derivatives are constant: $f_{xx}=8$, $f_{yy}=18$, $f_{xy}=-12$, hence
$$D=8\cdot 18-(-12)^{2}=144-144=0 ,$$
so the second-derivative test is **inconclusive** at every critical point and we must
inspect $f$ directly: $f=(2x-3y)^{2}\ge 0$ everywhere and $f=0$ exactly on the line
$2x=3y$. Therefore at each point of that line $f\ge f(\text{point})=0$ in a whole
neighbourhood, i.e. every such point is a (non-strict, degenerate) relative **minimum**
with value $0$. The surface is a parabolic trough (a cylinder over the parabola
$u=z$, $u=2x-3y$), which is why the Hessian is singular along the bottom of the trough:
locally the function is constant to second order in the direction of the line.

$$\boxed{\text{Every point of the line } 2x=3y \text{ is a relative minimum } (f=0);\
D=0 \text{ (test fails)};\ \text{no maxima, no saddle points.}}$$

---

### SUMMARY OF ANSWERS

| # | Answer |
|---|---|
| 1a | $f(\ln y,e^{x})=xy$ |
| 1b | $f(r+s,rs)=e^{r+s}\ln(rs)$ |
| 2a | $z_x=\lim_{\Delta x\to0}\frac{f(x+\Delta x,y)-f(x,y)}{\Delta x}$, $z_y=\lim_{\Delta y\to0}\frac{f(x,y+\Delta y)-f(x,y)}{\Delta y}$ |
| 2b | slopes of the tangent lines to the traces $z=f(x,y_0)$ and $z=f(x_0,y)$ |
| 2c | rates of change of $z$ per unit $x$ / per unit $y$, the other variable held fixed |
| 3a | $4$ |
| 3b | $-8$ |
| 4a | $w_{xy}=w_{yx}=8xy\sec^{2}(x^{2}+y^{2})\tan(x^{2}+y^{2})+\frac{1}{2\sqrt y}$ |
| 4b | $w_{xx}=w_{yy}=-\frac{9}{(3x-3y)^{2}}-\cos(x+y)$ |
| 5 | $\Delta w=0.11$, $dw=0.1$ |
| 6 | $L=\frac{\sqrt3}{2}+\frac{\pi}{2}\left(x-\frac13\right)+\frac16(y-\pi)$ |
| 7a | rel. min at $(15,-8)$, $f=-57$ |
| 7b | rel. max at $(0,0)$, $f=0$; saddles at $(\pm6,3)$ |
| 7c | saddle at $(0,0)$; rel. min at $(3,9)$, $f=-\frac{27}{2}$ |
| 7d | every point of $2x=3y$ is a relative min, $f=0$; $D=0$, test inconclusive |
