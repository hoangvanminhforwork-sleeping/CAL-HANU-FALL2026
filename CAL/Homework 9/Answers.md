**PROBLEM SET 9. INTEGRATION**

> Source: `Homework 9.pdf` (4 pages): Part 1 (Chapter 5), Part 2 (Chapter 7), Part 3 (Chapter 14).
> 25 numbered problems, 73 answerable parts. Every integral / derivative / limit / area
> below was re-derived independently with SymPy (`checks.py`, 99/99 checks pass).
>
> Reading notes: the PDF's text layer is corrupt for mathematics (Cambria Math glyphs), so
> all formulas here were transcribed from 150-dpi page images, and the four limits that are
> easy to misread were re-cropped at 3–4× zoom: 6(e) is $\frac{3}{\sqrt t}-5\sqrt t-t^{-3/2}$,
> 24(b) is $\int_{-y}^{2y}$ (not $2y-y^2$), 22 is the half-disc, 23 the triangle
> $(0,0),(2,4),(3,3)$. No problem statement appears to be self-contradictory.
>
> Reproduce the verification with
> `D:\HANU_FIT\NCKH\Culinary_CSI_Translation_Though_Dynamic_Fact_Insertion\research-scale-100k\.venv\Scripts\python.exe checks.py`.

---

## PART 1 — CHAPTER 5

### 1. Evaluate the integrals.

**(a)** $\displaystyle\int\left[\frac{1}{2x^{3}}+4\sqrt{x}\right]dx$

**Solution.** Write everything as a power: $\frac12 x^{-3}+4x^{1/2}$. Then
$$\int\frac12x^{-3}dx=\frac12\cdot\frac{x^{-2}}{-2}=-\frac{1}{4x^{2}},\qquad \int4x^{1/2}dx=4\cdot\frac{x^{3/2}}{3/2}=\frac83x^{3/2}.$$
$$\boxed{\;-\frac{1}{4x^{2}}+\frac{8}{3}x^{3/2}+C\;}$$

**(b)** $\displaystyle\int[u^{3}-2u+7]\,du$ — power rule term by term:
$$\boxed{\;\frac{u^{4}}{4}-u^{2}+7u+C\;}$$

**(c)** $\displaystyle\int[4\sin x+2\cos x]\,dx$ — since $(\cos x)'=-\sin x$ and $(\sin x)'=\cos x$:
$$\boxed{\;-4\cos x+2\sin x+C\;}$$

**(d)** $\displaystyle\int\sec x(\tan x+\cos x)\,dx$

**Solution.** Expand the product: $\sec x\tan x+\sec x\cos x=\sec x\tan x+1$. The first term is exactly $(\sec x)'$.
$$\boxed{\;\sec x+x+C\;}$$

**(e)** $\displaystyle\int\left[x^{-2/3}-5e^{x}\right]dx$ — here $\int x^{-2/3}dx=\frac{x^{1/3}}{1/3}=3x^{1/3}$:
$$\boxed{\;3x^{1/3}-5e^{x}+C\;}$$

**(f)** $\displaystyle\int\left[\frac{3}{4x}-\sec^{2}x\right]dx$ — $\int\frac{dx}{x}=\ln|x|$, $\int\sec^2x\,dx=\tan x$:
$$\boxed{\;\frac34\ln|x|-\tan x+C\;}$$

**(g)** $\displaystyle\int\left[\frac{1}{1+x^{2}}+\frac{2}{\sqrt{1-x^{2}}}\right]dx$ — these are the standard derivative pairs $(\arctan x)'$ and $(\arcsin x)'$:
$$\boxed{\;\arctan x+2\arcsin x+C\;}$$

---

### 2. Solve the initial-value problem $\dfrac{dy}{dx}=\dfrac{1-x}{\sqrt{x}},\quad y(1)=0$.

**Solution.** Split the fraction: $\dfrac{1-x}{\sqrt x}=x^{-1/2}-x^{1/2}$. Antidifferentiate:
$$y=2x^{1/2}-\frac{2}{3}x^{3/2}+C .$$
Impose $y(1)=0$: $2-\frac23+C=0\Rightarrow C=-\frac43$.
$$\boxed{\;y=2\sqrt{x}-\frac{2}{3}x^{3/2}-\frac{4}{3}\;}$$

*Check:* $y'=x^{-1/2}-x^{1/2}$ ✓ and $y(1)=2-\tfrac23-\tfrac43=0$ ✓.

---

### 3. Evaluate $\displaystyle\int\frac{x}{(x^{2}-1)\sqrt{x^{4}-2x^{2}}}\,dx$ using $u=x^{2}-1$.

**Solution.** With $u=x^2-1$, $du=2x\,dx$, so $x\,dx=\frac12du$. Also
$$x^{4}-2x^{2}=(x^{2})^{2}-2x^{2}=(x^{2}-1)^{2}-1=u^{2}-1 .$$
Hence
$$\int\frac{x\,dx}{(x^{2}-1)\sqrt{x^{4}-2x^{2}}}=\frac12\int\frac{du}{u\sqrt{u^{2}-1}}=\frac12\operatorname{arcsec}|u|+C .$$
$$\boxed{\;\frac12\operatorname{arcsec}\left(x^{2}-1\right)+C=\frac12\arccos\!\left(\frac{1}{x^{2}-1}\right)+C\;}$$
(equivalently, since the domain has $|x^2-1|>1$).

---

### 4. Evaluate $\displaystyle\int\sqrt{1+x^{-2/3}}\,dx$ using $u=1+x^{2/3}$.

**Solution.** From $u=1+x^{2/3}$ we get $x^{2/3}=u-1$, hence $x=(u-1)^{3/2}$ and $dx=\frac32(u-1)^{1/2}du$. Also
$$\sqrt{1+x^{-2/3}}=\sqrt{\frac{x^{2/3}+1}{x^{2/3}}}=\frac{\sqrt{u}}{x^{1/3}}=\frac{\sqrt u}{(u-1)^{1/2}} .$$
The $(u-1)^{1/2}$ cancels:
$$\int\frac{\sqrt u}{(u-1)^{1/2}}\cdot\frac32(u-1)^{1/2}du=\frac32\int u^{1/2}du=\frac32\cdot\frac23u^{3/2}+C=u^{3/2}+C .$$
$$\boxed{\;\left(1+x^{2/3}\right)^{3/2}+C\;}$$

---

### 5. Evaluate the integrals by hand.

**(a)** $\displaystyle\int\frac{\cos 3x}{\sqrt{5+2\sin 3x}}\,dx$

Let $u=5+2\sin3x$, $du=6\cos 3x\,dx\Rightarrow \cos3x\,dx=\frac16du$:
$$\frac16\int u^{-1/2}du=\frac16\cdot2u^{1/2}=\frac13\sqrt u .$$
$$\boxed{\;\frac13\sqrt{5+2\sin 3x}+C\;}$$

**(b)** $\displaystyle\int\frac{\sqrt{3+\sqrt x}}{\sqrt x}\,dx$

Let $u=3+\sqrt x$, $du=\dfrac{dx}{2\sqrt x}\Rightarrow\dfrac{dx}{\sqrt x}=2du$:
$$2\int u^{1/2}du=\frac43u^{3/2}.$$
$$\boxed{\;\frac43\left(3+\sqrt x\right)^{3/2}+C\;}$$

**(c)** $\displaystyle\int\frac{x^{2}}{(ax^{3}+b)^{2}}\,dx$

Let $u=ax^{3}+b$, $du=3ax^{2}dx\Rightarrow x^{2}dx=\dfrac{du}{3a}$:
$$\frac{1}{3a}\int u^{-2}du=-\frac{1}{3au}.$$
$$\boxed{\;-\frac{1}{3a\left(ax^{3}+b\right)}+C\;}$$

**(d)** $\displaystyle\int x\sec^{2}(ax^{2})\,dx$

Let $u=ax^{2}$, $du=2ax\,dx\Rightarrow x\,dx=\dfrac{du}{2a}$; and $\int\sec^{2}u\,du=\tan u$:
$$\boxed{\;\frac{1}{2a}\tan\left(ax^{2}\right)+C\;}$$

---

### 6. Evaluate using FTC and properties of the definite integral.

**(a)** $\displaystyle\int_{-3}^{0}(x^{2}-4x+7)\,dx$

Antiderivative $\frac{x^{3}}{3}-2x^{2}+7x$:
$$\left(0\right)-\left(\frac{-27}{3}-2\cdot9+7(-3)\right)=0-(-9-18-21).$$
$$\boxed{\;48\;}$$

**(b)** $\displaystyle\int_{-1}^{2}x(1+x^{3})\,dx=\int_{-1}^{2}(x+x^{4})dx=\left[\frac{x^{2}}{2}+\frac{x^{5}}{5}\right]_{-1}^{2}$

Upper: $2+\frac{32}{5}=\frac{42}{5}$; lower: $\frac12-\frac15=\frac{3}{10}$. Difference $\frac{42}{5}-\frac{3}{10}=\frac{84-3}{10}$.
$$\boxed{\;\frac{81}{10}\;}$$

**(c)** $\displaystyle\int_{1}^{3}\frac{dx}{x^{2}}=\left[-\frac1x\right]_{1}^{3}=-\frac13+1$
$$\boxed{\;\frac23\;}$$

**(d)** $\displaystyle\int_{1}^{8}\left(5x^{2/3}-4x^{-2}\right)dx=\left[3x^{5/3}+4x^{-1}\right]_{1}^{8}=\left(96+\tfrac12\right)-(3+4)$
$$\boxed{\;\frac{179}{2}\;}$$

**(e)** $\displaystyle\int_{1}^{4}\left(\frac{3}{\sqrt t}-5\sqrt t-t^{-3/2}\right)dt=\left[6t^{1/2}-\frac{10}{3}t^{3/2}+2t^{-1/2}\right]_{1}^{4}$

(using $\int t^{-3/2}dt=-2t^{-1/2}$, so the minus sign gives $+2t^{-1/2}$.)
At $t=4$: $12-\frac{80}{3}+1=-\frac{41}{3}$. At $t=1$: $6-\frac{10}{3}+2=\frac{14}{3}$.
$$\left(-\frac{41}{3}\right)-\frac{14}{3}=-\frac{55}{3}.$$
$$\boxed{\;-\frac{55}{3}\;}$$

**(f)** $\displaystyle\int_{0}^{2}|2x-3|\,dx$

The sign changes at $x=\frac32$; for $x<\frac32$, $|2x-3|=3-2x$. (The two triangles have heights $1$ and $3/2$ over bases $3/2$ and $1/2$, giving $\frac12\cdot\frac32\cdot3+\frac12\cdot\frac12\cdot1=\frac94+\frac14$.)
$$\int_{0}^{3/2}(3-2x)dx+\int_{3/2}^{2}(2x-3)dx=\frac94+\frac14 .$$
$$\boxed{\;\frac52\;}$$

**(g)** $\displaystyle\int_{0}^{\pi/2}\left|\frac12-\sin x\right|dx$

$\sin x=\frac12$ at $x=\frac{\pi}{6}$; the expression is non-negative on $\left[0,\frac{\pi}{6}\right]$ and negative on $\left[\frac{\pi}{6},\frac{\pi}{2}\right]$.
$$\int_{0}^{\pi/6}\left(\tfrac12-\sin x\right)dx=\left[\tfrac{x}{2}+\cos x\right]_{0}^{\pi/6}=\frac{\pi}{12}+\frac{\sqrt3}{2}-1,$$
$$\int_{\pi/6}^{\pi/2}\left(\sin x-\tfrac12\right)dx=\left[-\cos x-\tfrac{x}{2}\right]_{\pi/6}^{\pi/2}=\frac{\sqrt3}{2}-\frac{\pi}{6}.$$
Sum: $\sqrt3-1+\frac{\pi}{12}-\frac{\pi}{6}$.
$$\boxed{\;\sqrt3-1-\frac{\pi}{12}\approx0.4703\;}$$

---

### 7. Area under $y=\sqrt x$ on $[1,9]$.

**Solution.** $\sqrt x\ge0$ there, so area $=\int_1^9 x^{1/2}dx=\left[\frac23x^{3/2}\right]_1^9=\frac23(27-1)$.
$$\boxed{\;\frac{52}{3}\;}$$
**Cross-check.** The chord of the curve over $[1,9]$ gives the trapezoid area $\frac{1+3}{2}\cdot8=16$; $\sqrt x$ is concave, so the true area must exceed it: $\frac{52}{3}\approx17.33>16$ ✓.

---

### 8. Area above the $x$-axis and below $y=(1-x)(x-2)$; sketch the region.

**Solution.** $y=(1-x)(x-2)=-x^{2}+3x-2$ is a downward parabola with roots $x=1,\,x=2$ and vertex at $x=\frac32$, $y=\frac14$. It is positive exactly on $(1,2)$ (between the roots), so the region is the small parabolic cap sitting on the $x$-axis from $1$ to $2$, peaking at $\left(\frac32,\frac14\right)$.
$$A=\int_{1}^{2}\left(-x^{2}+3x-2\right)dx=\left[-\frac{x^{3}}{3}+\frac{3x^{2}}{2}-2x\right]_{1}^{2}=\left(-\frac83+6-4\right)-\left(-\frac13+\frac32-2\right)=-\frac23+\frac56 .$$
$$\boxed{\;\frac16\;}$$

*Sketch:* plot the parabola opening downward, mark the $x$-intercepts $(1,0)$, $(2,0)$, the vertex $\left(\frac32,\frac14\right)$, and shade the cap between the curve and the axis over $[1,2]$.

---

### 9. Sketch $y=x^{2}-1$ and find the total area between the curve and the $x$-axis on $[0,3]$.

**Solution.** $y=0$ at $x=1$, and $x^{2}-1<0$ on $(0,1)$, $>0$ on $(1,3)$ (an upward parabola with vertex $(0,-1)$). "Total area" counts both pieces positively:
$$\int_0^1(1-x^{2})dx=\left[x-\frac{x^{3}}{3}\right]_0^1=\frac23,\qquad \int_1^3(x^{2}-1)dx=\left[\frac{x^{3}}{3}-x\right]_1^3=6+\frac23=\frac{20}{3}.$$
$$\boxed{\;\frac23+\frac{20}{3}=\frac{22}{3}\;}$$
(The signed integral would only be $\frac{20}{3}-\frac23=6$; the question asks for area, not the signed integral.)

---

### 10. Differentiate using FTC Part 2 (and the chain rule version, Formula 18).

Recall: $\dfrac{d}{dx}\displaystyle\int_{a}^{x}f(t)dt=f(x)$ and $\dfrac{d}{dx}\displaystyle\int_{a}^{u(x)}f(t)dt=f(u(x))\,u'(x)$; a variable lower limit flips the sign.

**(a)** $\dfrac{d}{dx}\left[\displaystyle\int_{0}^{x}e^{t^{2}}dt\right]=e^{x^{2}}$.

$$\boxed{\;e^{x^{2}}\;}$$

**(b)** $\dfrac{d}{dx}\left[\displaystyle\int_{0}^{x}\frac{t}{\cos t^{2}}dt\right]$
$$\boxed{\;\frac{x}{\cos\left(x^{2}\right)}\;}$$

**(c)** $\dfrac{d}{dx}\left[\displaystyle\int_{0}^{x}|t-1|\,dt\right]=|x-1|$. (No need to split at $t=1$: the integrand is continuous, so FTC applies directly.)
$$\boxed{\;|x-1|\;}$$

**(d)** $\dfrac{d}{dx}\left[\displaystyle\int_{x}^{\pi}\cos\sqrt t\,dt\right]=-\cos\sqrt x$ (lower limit is the variable one).
$$\boxed{\;-\cos\sqrt{x}\;}$$

**(e)** $\dfrac{d}{dx}\left[\displaystyle\int_{2}^{\sin x}\frac{dt}{1+t^{3}}\right]=\frac{1}{1+\sin^{3}x}\cdot\cos x$
$$\boxed{\;\frac{\cos x}{1+\sin^{3}x}\;}$$

**(f)** $\dfrac{d}{dx}\left[\displaystyle\int_{e}^{\sqrt x}(\ln t)^{2}dt\right]=(\ln\sqrt x)^{2}\cdot\dfrac{1}{2\sqrt x}=\dfrac{(\ln x)^{2}}{4}\cdot\dfrac{1}{2\sqrt x}$
$$\boxed{\;\frac{(\ln x)^{2}}{8\sqrt{x}}\;}$$

---

### 11. Average value of $f(x)=e^{x}+e^{-x}$ on $\left[\ln\frac12,\ln 2\right]$.

**Solution.** The interval has length $\ln2-\ln\frac12=2\ln2$. And $\int(e^{x}+e^{-x})dx=e^{x}-e^{-x}$:
$$\int_{\ln(1/2)}^{\ln2}\left(e^{x}+e^{-x}\right)dx=\left(2-\frac12\right)-\left(\frac12-2\right)=\frac32+\frac32=3 .$$
$$\boxed{\;f_{\text{ave}}=\frac{3}{2\ln 2}\approx2.164\;}$$
**Cross-check.** $f(x)=2\cosh x$ and the interval is symmetric about $0$, so the average is $2\cdot\frac{\sinh b}{b}$ with $b=\ln2$: $\sinh(\ln 2)=\frac{2-\frac12}{2}=\frac34$, hence $\frac{2\cdot\frac34}{\ln2}=\frac{3}{2\ln2}$ ✓.

---

### 12. Position functions from $v$ or $a$.

**(a)** $v(t)=t^{3}-2t^{2}+1$, $s(0)=1$.
$$s(t)=\int v\,dt=\frac{t^{4}}{4}-\frac{2t^{3}}{3}+t+C,\qquad s(0)=C=1 .$$
$$\boxed{\;s(t)=\frac{t^{4}}{4}-\frac{2t^{3}}{3}+t+1\;}$$

**(b)** $a(t)=4\cos 2t$, $v(0)=-1$, $s(0)=-3$.
$$v(t)=\int 4\cos 2t\,dt=2\sin 2t+C,\quad v(0)=C=-1\Rightarrow v(t)=2\sin 2t-1 .$$
$$s(t)=\int\left(2\sin2t-1\right)dt=-\cos 2t-t+D,\quad s(0)=-1+D=-3\Rightarrow D=-2 .$$
$$\boxed{\;v(t)=2\sin 2t-1,\qquad s(t)=-\cos 2t-t-2\;}$$

---

### 13. Displacement and distance travelled.

Strategy: displacement $=\int_a^b v\,dt$ (signed), distance $=\int_a^b|v|\,dt$ (split at the zeros of $v$).

**(a)** $v(t)=2t-4$ on $[0,6]$; zero at $t=2$.
$$\text{disp}=\left[t^{2}-4t\right]_{0}^{6}=36-24=12,$$
$$\text{dist}=\int_0^2(4-2t)dt+\int_2^6(2t-4)dt=4+16=20 .$$
$$\boxed{\;\text{displacement }12,\qquad \text{distance }20\;}$$

**(b)** $v(t)=|t-3|\ge0$ on $[0,5]$, so the two agree:
$$\int_0^3(3-t)dt+\int_3^5(t-3)dt=\frac92+2 .$$
$$\boxed{\;\text{displacement}=\text{distance}=\frac{13}{2}\;}$$

**(c)** $v(t)=\frac12-\frac{1}{t^{2}}$ on $[1,3]$; zero at $t=\sqrt2$ (since $t^2=2$), and $v<0$ on $[1,\sqrt2)$, $v>0$ on $(\sqrt2,3]$.
$$\text{disp}=\left[\frac t2+\frac1t\right]_{1}^{3}=\frac{11}{6}-\frac32=\frac13 .$$
$$\text{dist}=\left(\frac32-\sqrt2\right)+\left(\frac{11}{6}-\sqrt2\right)\quad\left[\text{since }\tfrac t2+\tfrac1t\text{ equals }\sqrt2\text{ at }t=\sqrt2\right]$$
$$\boxed{\;\text{displacement }\frac13,\qquad \text{distance }\frac{10}{3}-2\sqrt2\approx0.5049\;}$$

**(d)** $v(t)=\dfrac{3}{\sqrt t}>0$ on $[4,9]$:
$$\int_4^9 3t^{-1/2}dt=\left[6\sqrt t\right]_4^9=18-12 .$$
$$\boxed{\;\text{displacement}=\text{distance}=6\;}$$

---

### 14. Given acceleration and $v_0$, find displacement and distance.

**(a)** $a(t)=-2$, $v_0=3$, $1\le t\le4$. Then $v(t)=3-2t$, zero at $t=\frac32$ ($v>0$ on $[1,1.5)$, $v<0$ after).
$$\text{disp}=\left[3t-t^{2}\right]_{1}^{4}=(-4)-(2)=-6 .$$
$$\text{dist}=\int_1^{3/2}(3-2t)dt+\int_{3/2}^{4}(2t-3)dt=\frac14+\frac{25}{4} .$$
$$\boxed{\;\text{displacement }-6,\qquad \text{distance }\frac{13}{2}\;}$$

**(b)** $a(t)=\dfrac{1}{\sqrt{5t+1}}$, $v_0=2$, $0\le t\le3$.
$$v(t)=2+\int_0^t\frac{d\tau}{\sqrt{5\tau+1}}=2+\frac{2}{5}\left(\sqrt{5t+1}-1\right)\ \ge 2>0 ,$$
so distance = displacement:
$$s(3)-s(0)=\int_0^3\left[2+\frac25\left(\sqrt{5t+1}-1\right)\right]dt=6+\frac25\left(\frac{2}{15}\cdot\left[\,(5t+1)^{3/2}\,\right]_0^3-3\right).$$
Here $\int_0^3\sqrt{5t+1}\,dt=\frac{2}{15}\left(16^{3/2}-1\right)=\frac{2}{15}\cdot63=\frac{42}{5}$, so
$$=6+\frac25\left(\frac{42}{5}-3\right)=6+\frac25\cdot\frac{27}{5}=6+\frac{54}{25} .$$
$$\boxed{\;\text{displacement}=\text{distance}=\frac{204}{25}=8.16\;}$$

---

### 15. Evaluate by an appropriate substitution.

**(a)** $\displaystyle\int_0^1(2x+1)^{4}dx$; $u=2x+1$, $du=2dx$, $u:1\to3$:
$$\frac12\int_1^3u^{4}du=\frac12\cdot\frac{3^{5}-1}{5}=\frac{242}{10}.$$
$$\boxed{\;\frac{121}{5}\;}$$

**(b)** $\displaystyle\int_{-5}^{0}x\sqrt{4-x}\,dx$; $u=4-x$, $x=4-u$, $dx=-du$, $u:9\to4$:
$$\int_9^4(4-u)u^{1/2}(-du)=\int_4^9\left(4u^{1/2}-u^{3/2}\right)du=\left[\frac83u^{3/2}-\frac25u^{5/2}\right]_4^9 .$$
At $u=9$: $72-\frac{486}{5}=-\frac{126}{5}$; at $u=4$: $\frac{64}{3}-\frac{64}{5}=\frac{128}{15}$.
$$-\frac{126}{5}-\frac{128}{15}=\frac{-378-128}{15}.$$
$$\boxed{\;-\frac{506}{15}\approx-33.73\;}$$
(Sign check: the integrand is $\le0$ on $[-5,0]$ ✓.)

**(c)** $\displaystyle\int_0^1\frac{dx}{\sqrt{3x+1}}$; $u=3x+1$:
$$\frac13\int_1^4u^{-1/2}du=\frac13\cdot2\left(2-1\right).$$
$$\boxed{\;\frac23\;}$$

**(d)** $\displaystyle\int_0^{\sqrt\pi}x\sin\left(x^{2}\right)dx$; $u=x^{2}$, $du=2x\,dx$, $u:0\to\pi$:
$$\frac12\int_0^{\pi}\sin u\,du=\frac12\left[-\cos u\right]_0^{\pi}=\frac12(1+1).$$
$$\boxed{\;1\;}$$

**(e)** $\displaystyle\int_0^1\sin^{2}(\pi x)\cos(\pi x)\,dx$; $u=\sin(\pi x)$, $du=\pi\cos(\pi x)dx$; $u(0)=0$, $u(1)=\sin\pi=0$:
$$\frac1\pi\int_0^0u^{2}du=0 .$$
$$\boxed{\;0\;}$$
(Equivalently, $\sin^2(\pi x)\cos(\pi x)$ is the derivative of $\frac{1}{3\pi}\sin^{3}(\pi x)$, and $\sin^{3}(\pi x)$ vanishes at both $x=0$ and $x=1$.)

**(f)** $\displaystyle\int_e^{e^{2}}\frac{dx}{x\ln x}$; $u=\ln x$, $du=\frac{dx}{x}$, $u:1\to2$:
$$\int_1^2\frac{du}{u}=\ln2 .$$
$$\boxed{\;\ln 2\;}$$

**(g)** $\displaystyle\int_0^1\frac{dx}{\sqrt{e^{x}}}=\int_0^1e^{-x/2}dx=\left[-2e^{-x/2}\right]_0^1$
$$\boxed{\;2-\frac{2}{\sqrt e}\approx0.7869\;}$$

**(h)** $\displaystyle\int_0^{2/\sqrt3}\frac{dx}{4+9x^{2}}$

Write $4+9x^2=9\left(\frac49+x^{2}\right)$ and use $\int\frac{dx}{a^{2}+x^{2}}=\frac1a\arctan\frac xa$ with $a=\frac23$:
$$\frac19\int_0^{2/\sqrt3}\frac{dx}{\left(\frac23\right)^{2}+x^{2}}=\frac19\cdot\frac{3}{2}\arctan\frac{3x}{2}\Big|_0^{2/\sqrt3}=\frac16\arctan\sqrt3=\frac16\cdot\frac{\pi}{3}.$$
$$\boxed{\;\frac{\pi}{18}\;}$$

---

## PART 2 — CHAPTER 7

### 16. Evaluate with an appropriate $u$-substitution.

**(a)** $\displaystyle\int\sqrt{4+9x}\,dx$; $u=4+9x$, $du=9dx$:
$$\frac19\cdot\frac23u^{3/2}=\frac{2}{27}\left(4+9x\right)^{3/2}.$$
$$\boxed{\;\frac{2}{27}\left(4+9x\right)^{3/2}+C\;}$$

**(b)** $\displaystyle\int\sqrt{\cos x}\,\sin x\,dx$; $u=\cos x$, $du=-\sin x\,dx$:
$$-\int u^{1/2}du=-\frac23u^{3/2}.$$
$$\boxed{\;-\frac23\left(\cos x\right)^{3/2}+C\;}$$

**(c)** $\displaystyle\int\frac{dx}{x\ln x}$; $u=\ln x$, $du=\frac{dx}{x}$:
$$\boxed{\;\ln\left|\ln x\right|+C\;}$$

**(d)** $\displaystyle\int_0^9\frac{\sqrt x}{x+9}\,dx$; $u=\sqrt x$, $x=u^{2}$, $dx=2u\,du$, $u:0\to3$:
$$\int_0^3\frac{u}{u^{2}+9}\,2u\,du=2\int_0^3\frac{u^{2}}{u^{2}+9}du=2\int_0^3\left(1-\frac{9}{u^{2}+9}\right)du .$$
$$=2\left[u-3\arctan\frac u3\right]_0^3=2\left(3-3\cdot\frac\pi4\right).$$
$$\boxed{\;6-\frac{3\pi}{2}\approx1.288\;}$$

---

### 17. $\displaystyle\int_0^1\frac{x^{3}}{\sqrt{x^{2}+1}}\,dx$ two ways.

**(a) By parts.** Take $u=x^{2}$, $dv=\dfrac{x\,dx}{\sqrt{x^{2}+1}}$, so $v=\sqrt{x^{2}+1}$:
$$\int\frac{x^{3}dx}{\sqrt{x^{2}+1}}=\left[x^{2}\sqrt{x^{2}+1}\right]_0^1-\int_0^1 2x\sqrt{x^{2}+1}\,dx=\sqrt2-\left[\frac23\left(x^{2}+1\right)^{3/2}\right]_0^1$$
$$=\sqrt2-\frac23\left(2\sqrt2-1\right)=\sqrt2-\frac{4\sqrt2}{3}+\frac23=\frac23-\frac{\sqrt2}{3}.$$
$$\boxed{\;\frac{2-\sqrt2}{3}\approx0.1953\;}$$

**(b) $u=\sqrt{x^{2}+1}$.** Then $u^{2}=x^{2}+1$, $u\,du=x\,dx$, $x^{2}=u^{2}-1$, $x:0\to1$ gives $u:1\to\sqrt2$, and
$$\frac{x^{3}dx}{\sqrt{x^{2}+1}}=\frac{x^{2}\cdot x\,dx}{\sqrt{x^{2}+1}}=\frac{(u^{2}-1)\,u\,du}{u}=\left(u^{2}-1\right)du .$$
$$\int_1^{\sqrt2}\left(u^{2}-1\right)du=\left[\frac{u^{3}}{3}-u\right]_1^{\sqrt2}=\left(\frac{2\sqrt2}{3}-\sqrt2\right)-\left(\frac13-1\right)=\frac23-\frac{\sqrt2}{3}.$$
$$\boxed{\;\frac{2-\sqrt2}{3}\;}\ \text{— identical, as it must be.}$$

---

### 18. Integration by parts.

**(a)** $\displaystyle\int xe^{-x}dx$: $u=x$, $dv=e^{-x}dx\Rightarrow du=dx$, $v=-e^{-x}$:
$$=-xe^{-x}+\int e^{-x}dx=-xe^{-x}-e^{-x}.$$
$$\boxed{\;-(x+1)e^{-x}+C\;}$$

**(b)** $\displaystyle\int x\sin 2x\,dx$: $u=x$, $dv=\sin2x\,dx\Rightarrow v=-\frac12\cos2x$:
$$=-\frac{x\cos 2x}{2}+\frac12\int\cos 2x\,dx=-\frac{x\cos2x}{2}+\frac{\sin 2x}{4}.$$
$$\boxed{\;-\frac{x\cos 2x}{2}+\frac{\sin 2x}{4}+C\;}$$

**(c)** $\displaystyle\int\ln(2x+3)\,dx$: $u=\ln(2x+3)$, $dv=dx\Rightarrow du=\frac{2\,dx}{2x+3}$, $v=x$. It is cleaner to use $v=x+\frac32$ (any antiderivative of $1$ works):
$$\int\ln(2x+3)dx=x\ln(2x+3)-\int\frac{2x}{2x+3}dx=x\ln(2x+3)-\int\left(1-\frac{3}{2x+3}\right)dx$$
$$=x\ln(2x+3)-x+\frac32\ln(2x+3).$$
$$\boxed{\;\left(x+\frac32\right)\ln(2x+3)-x+C\;}$$

---

### 19. Particle with $v(t)=t^{2}e^{-t}$: how far from $t=0$ to $t=5$?

**Solution.** $t^{2}e^{-t}>0$ for $t>0$, so distance $=$ displacement $=\int_0^5t^{2}e^{-t}dt$. Integrate by parts twice (or use the standard $\int t^2e^{-t}dt=-e^{-t}\left(t^{2}+2t+2\right)$):
$$\int_0^5t^{2}e^{-t}dt=\left[-e^{-t}\left(t^{2}+2t+2\right)\right]_0^5=-e^{-5}(25+10+2)+2 .$$
$$\boxed{\;2-37e^{-5}\approx1.7507\;}$$

---

### 20. Partial fractions.

**(a)** $\displaystyle\int\frac{dx}{x^{2}+3x-4}=\int\frac{dx}{(x+4)(x-1)}$

$\dfrac{1}{(x+4)(x-1)}=\dfrac{A}{x+4}+\dfrac{B}{x-1}$ with $1=A(x-1)+B(x+4)$; $x=1\Rightarrow B=\frac15$, $x=-4\Rightarrow A=-\frac15$.
$$\boxed{\;\frac15\ln\left|\frac{x-1}{x+4}\right|+C\;}$$

**(b)** $\displaystyle\int\frac{dx}{x^{2}+8x+7}=\int\frac{dx}{(x+1)(x+7)}$

$\dfrac{1}{(x+1)(x+7)}=\dfrac16\left(\dfrac{1}{x+1}-\dfrac{1}{x+7}\right)$ since $(x+7)-(x+1)=6$.
$$\boxed{\;\frac16\ln\left|\frac{x+1}{x+7}\right|+C\;}$$

**(c)** $\displaystyle\int\frac{x^{2}+2}{x+2}dx$ — improper fraction; divide: $x^{2}+2=(x-2)(x+2)+6$, so the quotient is $x-2$ with remainder $6$.
$$\boxed{\;\frac{x^{2}}{2}-2x+6\ln|x+2|+C\;}$$

**(d)** $\displaystyle\int\frac{x^{2}+x-16}{(x-1)(x-3)^{2}}dx$

Decompose: $\dfrac{A}{x-1}+\dfrac{B}{x-3}+\dfrac{C}{(x-3)^{2}}$ with
$$x^{2}+x-16=A(x-3)^{2}+B(x-1)(x-3)+C(x-1).$$
$x=1$: $4A=-14\Rightarrow A=-\frac72$. $x=3$: $2C=-4\Rightarrow C=-2$. Comparing $x^{2}$ coefficients: $A+B=1\Rightarrow B=\frac92$.
$$\int\left[-\frac{7/2}{x-1}+\frac{9/2}{x-3}-\frac{2}{(x-3)^{2}}\right]dx .$$
$$\boxed{\;-\frac72\ln|x-1|+\frac92\ln|x-3|+\frac{2}{x-3}+C\;}$$

**(e)** $\displaystyle\int\frac{x^{2}}{(x+2)^{3}}dx$ — substitute $u=x+2$, $x=u-2$:
$$\int\frac{u^{2}-4u+4}{u^{3}}du=\int\left(\frac1u-\frac{4}{u^{2}}+\frac{4}{u^{3}}\right)du=\ln|u|+\frac4u-\frac{2}{u^{2}} .$$
$$\boxed{\;\ln|x+2|+\frac{4}{x+2}-\frac{2}{(x+2)^{2}}+C\;}$$

**(f)** $\displaystyle\int\frac{dx}{x^{3}+x}=\int\frac{dx}{x\left(x^{2}+1\right)}$

$\dfrac{1}{x(x^{2}+1)}=\dfrac{A}{x}+\dfrac{Bx+D}{x^{2}+1}$ with $1=A(x^{2}+1)+x(Bx+D)$: $x^{0}$: $A=1$; $x^{2}$: $A+B=0\Rightarrow B=-1$; $x$: $D=0$.
$$\boxed{\;\ln|x|-\frac12\ln\left(x^{2}+1\right)+C\;}$$

---

### 21. Evaluate if it converges.

**(a)** $\displaystyle\int_0^{+\infty}e^{-x}dx=\lim_{b\to\infty}\left[-e^{-x}\right]_0^{b}=\lim_{b\to\infty}\left(1-e^{-b}\right)$
$$\boxed{\;\text{converges to }1\;}$$

**(b)** $\displaystyle\int_{-\infty}^{2}\frac{dx}{x^{2}+4}=\lim_{a\to-\infty}\left[\frac12\arctan\frac x2\right]_a^2=\frac12\left(\frac\pi4-\left(-\frac\pi2\right)\right)$
$$\boxed{\;\text{converges to }\frac{3\pi}{8}\;}$$

**(c)** $\displaystyle\int_0^9\frac{dx}{\sqrt{9-x}}$ — the integrand blows up at $x=9$, so
$$\lim_{b\to9^{-}}\left[-2\sqrt{9-x}\right]_0^{b}=\lim_{b\to9^{-}}\left(-2\sqrt{9-b}+6\right) .$$
$$\boxed{\;\text{converges to }6\;}$$

**(d)** $\displaystyle\int_0^1\frac{dx}{2x-1}$ — the integrand has an interior (non-integrable) singularity at $x=\frac12$. Splitting,
$$\int_0^{1/2}\frac{dx}{2x-1}=\lim_{b\to(1/2)^{-}}\frac12\left[\ln|2x-1|\right]_0^{b}=-\infty .$$
$$\boxed{\;\text{diverges (to }-\infty\text{)};}$$
the right-hand piece diverges to $+\infty$, so neither the split nor the principal value is a convergent improper integral.

---

## PART 3 — CHAPTER 14

### 22. Fill in the limits for $\displaystyle\int_{\square}^{\square}\!\!\int_{\square}^{\square}f(x,y)\,dx\,dy$ over the shaded $R$.

**Solution.** The figure is the **upper half of the disc of radius $1$ centred at $(1,0)$**: the boundary is $y=\sqrt{1-(x-1)^{2}}$ for $0\le x\le2$, sitting on $y=0$.
Since the *inner* differential in the printed integral is $dx$, the outer variable must be $y$: $0\le y\le1$, and for fixed $y$ the horizontal slice runs from the left semicircle to the right semicircle, $x=1\mp\sqrt{1-y^{2}}$.
$$\boxed{\;\int_{0}^{1}\int_{1-\sqrt{1-y^{2}}}^{\;1+\sqrt{1-y^{2}}}f(x,y)\,dx\,dy\;}$$
(For reference, the other order is $\int_0^2\int_0^{\sqrt{1-(x-1)^2}}f\,dy\,dx$; both give area $\pi/2$.)

---

### 23. Fill in the limits for $\displaystyle\int_0^2\!\!\int_{\square}^{\square}f\,dy\,dx+\int_2^3\!\!\int_{\square}^{\square}f\,dy\,dx$ over $R$.

**Solution.** $R$ is the triangle with vertices $(0,0)$, $(2,4)$, $(3,3)$. Its three edges are
$$y=x\ \ (\text{from }(0,0)\text{ to }(3,3)),\qquad y=2x\ \ (\text{from }(0,0)\text{ to }(2,4)),\qquad y=6-x\ \ (\text{from }(2,4)\text{ to }(3,3)).$$
The lower boundary is always $y=x$; the upper boundary is $y=2x$ for $0\le x\le2$ and $y=6-x$ for $2\le x\le3$ — exactly the split the problem proposes.
$$\boxed{\;\int_{0}^{2}\!\!\int_{x}^{2x}f\,dy\,dx+\int_{2}^{3}\!\!\int_{x}^{6-x}f\,dy\,dx\;}$$
(Consistency check: the area is $3$, matching the shoelace formula $\frac12|0(4-3)+2(3-0)+3(0-4)|=3$.)

---

### 24. Evaluate the iterated integral.

**(a)** $\displaystyle\int_{1/2}^{1}\!\!\int_{0}^{2x}\cos\left(\pi x^{2}\right)dy\,dx$

The inner integral is free of $y$ in the integrand: it contributes a factor $2x$.
$$\int_{1/2}^{1}2x\cos\left(\pi x^{2}\right)dx,\qquad u=\pi x^{2},\ du=2\pi x\,dx$$
$$=\frac{1}{\pi}\left[\sin\left(\pi x^{2}\right)\right]_{1/2}^{1}=\frac{1}{\pi}\left(\sin\pi-\sin\frac\pi4\right)=-\frac{\sqrt2}{2\pi}.$$
$$\boxed{\;-\frac{\sqrt{2}}{2\pi}\approx-0.2251\;}$$

**(b)** $\displaystyle\int_{0}^{2}\!\!\int_{-y}^{2y}xe^{y^{3}}dx\,dy$

The $y^{3}$ in the exponent is a constant for the inner ($x$-)integration, which is the whole point:
$$\int_{-y}^{2y}x\,dx=\frac{x^{2}}{2}\Big|_{-y}^{2y}=\frac{4y^{2}-y^{2}}{2}=\frac32y^{2},$$
$$\int_0^2\frac32y^{2}e^{y^{3}}dy=\frac32\cdot\frac{1}{3}\left[e^{y^{3}}\right]_0^2=\frac12\left(e^{8}-1\right).$$
$$\boxed{\;\frac{e^{8}-1}{2}\approx1489.9\;}$$

---

### 25. Reverse the order of integration.

**(a)** $\displaystyle\int_0^2\!\!\int_0^{x/2}e^{x}e^{y}\,dy\,dx$

The region is $\left\{(x,y):0\le x\le2,\ 0\le y\le \frac x2\right\}$, i.e. the triangle under $y=\frac x2$: it is also described by $0\le y\le1$, $2y\le x\le 2$.
$$\boxed{\;\int_{0}^{1}\!\!\int_{2y}^{2}e^{x+y}\,dx\,dy\;}$$
(Both versions equal $\frac{2e^{3}}{3}-e^{2}+\frac13\approx6.334$.)

**(b)** $\displaystyle\int_0^{\pi}\!\!\int_{y}^{\pi}\frac{\sin x}{x}\,dx\,dy$

The region is $0\le y\le x\le\pi$ (a triangle in the square). Reversing: $0\le x\le\pi$, $0\le y\le x$; now the inner integral is trivial and the $1/x$ cancels the $x$-integration difficulty:
$$\boxed{\;\int_{0}^{\pi}\!\!\int_{0}^{x}\frac{\sin x}{x}\,dy\,dx=\int_0^\pi \sin x\,dx=2\;}$$
The reversed form is the one you can actually evaluate: $\int_0^\pi\frac{\sin x}{x}dx$ (the original inner integral) has no elementary antiderivative.

---

## Summary of boxed answers

| # | answer | # | answer |
|---|--------|---|--------|
| 1a | $-\frac{1}{4x^2}+\frac83x^{3/2}+C$ | 15a | $\frac{121}{5}$ |
| 1b | $\frac{u^4}{4}-u^2+7u+C$ | 15b | $-\frac{506}{15}$ |
| 1c | $2\sin x-4\cos x+C$ | 15c | $\frac23$ |
| 1d | $\sec x+x+C$ | 15d | $1$ |
| 1e | $3x^{1/3}-5e^x+C$ | 15e | $0$ |
| 1f | $\frac34\ln|x|-\tan x+C$ | 15f | $\ln2$ |
| 1g | $\arctan x+2\arcsin x+C$ | 15g | $2-\frac{2}{\sqrt e}$ |
| 2 | $2\sqrt x-\frac23x^{3/2}-\frac43$ | 15h | $\frac{\pi}{18}$ |
| 3 | $\frac12\operatorname{arcsec}(x^2-1)+C$ | 16a | $\frac{2}{27}(4+9x)^{3/2}+C$ |
| 4 | $(1+x^{2/3})^{3/2}+C$ | 16b | $-\frac23\cos^{3/2}x+C$ |
| 5a | $\frac13\sqrt{5+2\sin3x}+C$ | 16c | $\ln|\ln x|+C$ |
| 5b | $\frac43(3+\sqrt x)^{3/2}+C$ | 16d | $6-\frac{3\pi}{2}$ |
| 5c | $-\frac{1}{3a(ax^3+b)}+C$ | 17 | $\frac{2-\sqrt2}{3}$ |
| 5d | $\frac{1}{2a}\tan(ax^2)+C$ | 18a | $-(x+1)e^{-x}+C$ |
| 6a | $48$ | 18b | $-\frac{x\cos2x}{2}+\frac{\sin2x}{4}+C$ |
| 6b | $\frac{81}{10}$ | 18c | $(x+\frac32)\ln(2x+3)-x+C$ |
| 6c | $\frac23$ | 19 | $2-37e^{-5}$ |
| 6d | $\frac{179}{2}$ | 20a | $\frac15\ln\left|\frac{x-1}{x+4}\right|+C$ |
| 6e | $-\frac{55}{3}$ | 20b | $\frac16\ln\left|\frac{x+1}{x+7}\right|+C$ |
| 6f | $\frac52$ | 20c | $\frac{x^2}{2}-2x+6\ln|x+2|+C$ |
| 6g | $\sqrt3-1-\frac{\pi}{12}$ | 20d | $-\frac72\ln|x-1|+\frac92\ln|x-3|+\frac{2}{x-3}+C$ |
| 7 | $\frac{52}{3}$ | 20e | $\ln|x+2|+\frac{4}{x+2}-\frac{2}{(x+2)^2}+C$ |
| 8 | $\frac16$ | 20f | $\ln|x|-\frac12\ln(x^2+1)+C$ |
| 9 | $\frac{22}{3}$ | 21a | $1$ (converges) |
| 10a | $e^{x^2}$ | 21b | $\frac{3\pi}{8}$ |
| 10b | $\frac{x}{\cos x^2}$ | 21c | $6$ |
| 10c | $|x-1|$ | 21d | diverges |
| 10d | $-\cos\sqrt x$ | 22 | $\int_0^1\!\!\int_{1-\sqrt{1-y^2}}^{1+\sqrt{1-y^2}}f\,dx\,dy$ |
| 10e | $\frac{\cos x}{1+\sin^3x}$ | 23 | $\int_0^2\!\!\int_x^{2x}\!+\!\int_2^3\!\!\int_x^{6-x}$ |
| 10f | $\frac{(\ln x)^2}{8\sqrt x}$ | 24a | $-\frac{\sqrt2}{2\pi}$ |
| 11 | $\frac{3}{2\ln2}$ | 24b | $\frac{e^8-1}{2}$ |
| 12a | $\frac{t^4}{4}-\frac{2t^3}{3}+t+1$ | 25a | $\int_0^1\!\!\int_{2y}^{2}e^{x+y}dx\,dy$ |
| 12b | $v=2\sin2t-1,\ s=-\cos2t-t-2$ | 25b | $\int_0^\pi\!\!\int_0^x\frac{\sin x}{x}dy\,dx=2$ |
| 13a | $12$; $20$ | 13c | $\frac13$; $\frac{10}{3}-2\sqrt2$ |
| 13b | $\frac{13}{2}$; $\frac{13}{2}$ | 13d | $6$; $6$ |
| 14a | $-6$; $\frac{13}{2}$ | 14b | $\frac{204}{25}$; $\frac{204}{25}$ |
