**PROBLEM SET 7: DERIVATIVES, L'HOSPITAL'S RULE**

> Source: `Homework 7.pdf` (3 pages). Every derivative, limit and differential below
> was re-derived and verified with SymPy by `checks.py` (64/64 checks pass).
> Conventions: $\log$ denotes the **common** logarithm (base 10), $\ln$ the natural
> logarithm; $\sqrt[3]{u}=u^{1/3}$.

---

## CHAPTER 2

### 2.1–2.2 RATES OF CHANGE, TANGENT LINES, DIFFERENTIABILITY

**1.** In parts (a)–(c), use the function $y=\tfrac12x^2$.

(a) Find the average rate of change of $y$ with respect to $x$ over $[3,4]$.
(b) Find the instantaneous rate of change of $y$ with respect to $x$ at $x=3$.
(c) Find the instantaneous rate of change of $y$ with respect to $x$ at a general $x$-value.

**Solution.**

a. $y(3)=\tfrac92=4.5$, $y(4)=8$, so
$$\frac{\Delta y}{\Delta x}=\frac{8-4.5}{4-3}=3.5 .$$

b. $\dfrac{dy}{dx}=x$, hence at $x=3$ the instantaneous rate is $3$.

c. At a general $x$, the instantaneous rate is $\dfrac{dy}{dx}=x$.

$$\boxed{\text{(a) }\tfrac72=3.5,\qquad \text{(b) }3,\qquad \text{(c) }\frac{dy}{dx}=x.}$$

---

**3.** Complete each part for the function $f(x)=x^2+1$.

(a) Find the slope of the tangent line to the graph of $f$ at a general $x$-value.
(b) Find the slope of the tangent line to the graph of $f$ at $x=2$.

**Solution.**

a. From the definition,
$$f'(x)=\lim_{h\to0}\frac{(x+h)^2+1-(x^2+1)}{h}
=\lim_{h\to0}\frac{2xh+h^2}{h}=\lim_{h\to0}(2x+h)=2x .$$

b. $f'(2)=2\cdot 2=4$.

$$\boxed{f'(x)=2x,\qquad f'(2)=4.}$$

---

**8.** Suppose that
$$f(x)=\begin{cases}x^2-1, & x\le 1\\[2pt] k(x-1), & x>1.\end{cases}$$
For what values of $k$ is $f$ (a) continuous? (b) differentiable?

**Solution.** The only point at issue is the join $x=1$, where $f(1)=1^2-1=0$.

a. $\displaystyle\lim_{x\to1^-}f(x)=\lim_{x\to1^-}(x^2-1)=0$ and
$\displaystyle\lim_{x\to1^+}f(x)=\lim_{x\to1^+}k(x-1)=0$ **for every** $k$.
Both one-sided limits equal $f(1)=0$, so $f$ is continuous at $1$ — and since each branch
is a polynomial on its own interval, $f$ is continuous everywhere **for all real $k$**.

b. One-sided derivatives at $x=1$:
$$f'_-(1)=\lim_{h\to0^-}\frac{(1+h)^2-1-0}{h}=\lim_{h\to0^-}(2+h)=2,\qquad
f'_+(1)=\lim_{h\to0^+}\frac{k(1+h-1)-0}{h}=k .$$
$f$ is differentiable at $1$ iff these agree: $k=2$. (For $k=2$ the two pieces also have the
same tangent slope, so the graph joins smoothly.)

$$\boxed{\text{(a) every }k\in\mathbb{R};\qquad \text{(b) }k=2\text{ only.}}$$

---

### 2.3–2.6 PRODUCT, QUOTIENT AND CHAIN RULES

**27.** In each part, evaluate the expression given that $f(1)=1$, $g(1)=-2$,
$f'(1)=3$, and $g'(1)=-1$.

(a) $\left.\dfrac{d}{dx}[f(x)g(x)]\right|_{x=1}$
(b) $\left.\dfrac{d}{dx}\!\left[\dfrac{f(x)}{g(x)}\right]\right|_{x=1}$
(c) $\left.\dfrac{d}{dx}\big[\sqrt{f(x)}\,\big]\right|_{x=1}$
(d) $\dfrac{d}{dx}[f(1)g'(1)]$

**Solution.**

a. Product rule: $f'(1)g(1)+f(1)g'(1)=3(-2)+1(-1)=-7$.

b. Quotient rule: $\dfrac{f'(1)g(1)-f(1)g'(1)}{[g(1)]^2}
=\dfrac{3(-2)-(1)(-1)}{(-2)^2}=\dfrac{-6+1}{4}=-\dfrac54$.

c. Chain rule: $\dfrac{f'(1)}{2\sqrt{f(1)}}=\dfrac{3}{2\sqrt1}=\dfrac32$.

d. $f(1)g'(1)=1\cdot(-1)=-1$ is a **number**, not a function of $x$; the derivative of a
constant is $0$.

$$\boxed{\text{(a) }-7,\qquad \text{(b) }-\frac54,\qquad \text{(c) }\frac32,\qquad \text{(d) }0.}$$

---

**29-31** Find $f'(x)$.

**29.** (a) $f(x)=x^8-3\sqrt{x}+5x^{-3}$  (b) $f(x)=(2x+1)^{101}(5x^2-7)$

**Solution.**

a. Write $\sqrt{x}=x^{1/2}$:
$$f'(x)=8x^7-3\cdot\tfrac12x^{-1/2}+5(-3)x^{-4}
=8x^7-\frac{3}{2\sqrt{x}}-\frac{15}{x^4}.$$

b. Product rule plus chain rule on $(2x+1)^{101}$:
$$f'(x)=101(2x+1)^{100}\cdot 2\,(5x^2-7)+(2x+1)^{101}(10x)
=(2x+1)^{100}\big[202(5x^2-7)+10x(2x+1)\big]$$
$$=(2x+1)^{100}\big[1010x^2-1414+20x^2+10x\big].$$

$$\boxed{\text{(a) }8x^7-\frac{3}{2\sqrt{x}}-\frac{15}{x^4},\qquad
\text{(b) }(2x+1)^{100}\left(1030x^2+10x-1414\right).}$$

---

**30.** (a) $f(x)=\sin x+2\cos^3x$  (b) $f(x)=(1+\sec x)(x^2-\tan x)$

**Solution.**

a. $\cos^3x=(\cos x)^3$, so by the chain rule
$\dfrac{d}{dx}2\cos^3x=2\cdot3\cos^2x\cdot(-\sin x)=-6\sin x\cos^2x$:
$$f'(x)=\cos x-6\sin x\cos^2x .$$

b. Product rule, with $(\sec x)'=\sec x\tan x$ and $(\tan x)'=\sec^2x$:
$$f'(x)=\sec x\tan x\,(x^2-\tan x)+(1+\sec x)\left(2x-\sec^2x\right).$$

$$\boxed{\text{(a) }\cos x-6\sin x\cos^2x,\qquad
\text{(b) }\sec x\tan x\,(x^2-\tan x)+(1+\sec x)\left(2x-\sec^2x\right).}$$

---

**31.** (a) $f(x)=\sqrt{3x+1}\,(x-1)^2$  (b) $f(x)=\left(\dfrac{3x+1}{x^2}\right)^{3}$

**Solution.**

a. Product rule with $\left(\sqrt{3x+1}\right)'=\dfrac{3}{2\sqrt{3x+1}}$:
$$f'(x)=\frac{3}{2\sqrt{3x+1}}(x-1)^2+2(x-1)\sqrt{3x+1}
=\frac{(x-1)\big[3(x-1)+4(3x+1)\big]}{2\sqrt{3x+1}}
=\frac{(x-1)(15x+1)}{2\sqrt{3x+1}} .$$

b. Outer power, then the quotient rule on the inside function:
$$\frac{d}{dx}\frac{3x+1}{x^2}=\frac{3x^2-(3x+1)2x}{x^4}=\frac{-3x^2-2x}{x^4}=-\frac{3x+2}{x^3},$$
$$f'(x)=3\left(\frac{3x+1}{x^2}\right)^{2}\left(-\frac{3x+2}{x^3}\right)
=3\cdot\frac{(3x+1)^2}{x^4}\cdot\left(-\frac{3x+2}{x^3}\right).$$

$$\boxed{\text{(a) }\frac{(x-1)(15x+1)}{2\sqrt{3x+1}},\qquad
\text{(b) }-\frac{3(3x+1)^2(3x+2)}{x^7}.}$$

---

## CHAPTER 3

### 3.1 IMPLICIT DIFFERENTIATION

**3-4** Find $dy/dx$ by implicit differentiation.

**3.** $\dfrac1y+\dfrac1x=1$

**Solution.** Differentiate with $y=y(x)$; note $\left(y^{-1}\right)'=-y^{-2}y'$:
$$-\frac{y'}{y^2}-\frac{1}{x^2}=0\;\Longrightarrow\;\frac{y'}{y^2}=-\frac{1}{x^2}
\;\Longrightarrow\; y'=-\frac{y^2}{x^2}.$$
*Check.* Solving, $\tfrac1y=1-\tfrac1x=\dfrac{x-1}{x}$, so $y=\dfrac{x}{x-1}$ and
$y'=-\dfrac{1}{(x-1)^2}$; and $-\dfrac{y^2}{x^2}=-\dfrac{x^2/(x-1)^2}{x^2}=-\dfrac{1}{(x-1)^2}$ ✓

$$\boxed{\frac{dy}{dx}=-\frac{y^2}{x^2}=-\frac{1}{(x-1)^2}.}$$

---

**4.** $x^3-y^3=6xy$

**Solution.** $3x^2-3y^2y'=6y+6xy'$, so
$$y'\left(3y^2+6x\right)=3x^2-6y .$$

$$\boxed{\frac{dy}{dx}=\frac{x^2-2y}{y^2+2x}.}$$

---

**7-8** Find $d^2y/dx^2$ by implicit differentiation.

**7.** $3x^2-4y^2=7$

**Solution.** $6x-8yy'=0\Rightarrow y'=\dfrac{3x}{4y}$.
Differentiate again with the quotient rule, remembering $y$ depends on $x$:
$$y''=\frac34\cdot\frac{y-xy'}{y^2}
=\frac34\cdot\frac{y-x\cdot\frac{3x}{4y}}{y^2}
=\frac34\cdot\frac{4y^2-3x^2}{4y^3}
=\frac{3(4y^2-3x^2)}{16y^3}.$$
Now use the original equation in the form $3x^2=4y^2+7$, so $4y^2-3x^2=-7$:
$$y''=\frac{3(-7)}{16y^3}.$$

$$\boxed{\frac{d^2y}{dx^2}=\frac{3(4y^2-3x^2)}{16y^3}=-\frac{21}{16y^3}.}$$

---

**8.** $2xy-y^2=3$

**Solution.** $2y+2xy'-2yy'=0\Rightarrow y'(x-y)=-y$, i.e.
$$y'=\frac{y}{y-x}.$$
Differentiate $y'(x-y)=-y$ again:
$$y''(x-y)+y'(1-y')=-y'\;\Longrightarrow\;y''=\frac{y'^2-2y'}{x-y}=\frac{y'(y'-2)}{x-y}.$$
With $y'=\dfrac{y}{y-x}$: $\;y'-2=\dfrac{y-2(y-x)}{y-x}=\dfrac{2x-y}{y-x}$, hence
$$y''=\frac{\frac{y}{y-x}\cdot\frac{2x-y}{y-x}}{x-y}
=\frac{y(2x-y)}{(y-x)^2(x-y)}=\frac{y(y-2x)}{(y-x)^3},$$
using $2x-y=-(y-2x)$ and $x-y=-(y-x)$.

$$\boxed{\frac{d^2y}{dx^2}=\frac{y(y-2x)}{(y-x)^3}.}$$

---

### 3.2 DERIVATIVES OF LOGARITHMIC FUNCTIONS

**15.** Find $dy/dx$ by first using algebraic properties of the natural logarithm function.
$$y=\ln\left(\frac{(x+1)(x+2)^2}{(x+3)^3(x+4)^4}\right)$$

**Solution.** A log of a quotient is a difference, a log of a product a sum:
$$y=\ln(x+1)+2\ln(x+2)-3\ln(x+3)-4\ln(x+4).$$
Each term differentiates to $\dfrac{1}{x+a}$:

$$\boxed{\frac{dy}{dx}=\frac{1}{x+1}+\frac{2}{x+2}-\frac{3}{x+3}-\frac{4}{x+4}.}$$

---

**17-32** Find $dy/dx$.

**17.** $y=\ln 2x$

**Solution.** $\ln 2x=\ln 2+\ln x$, and $\ln 2$ is constant.

$$\boxed{\frac{dy}{dx}=\frac1x.}$$

---

**18.** $y=(\ln x)^2$

**Solution.** Chain rule with $u=\ln x$: $y'=2u\cdot u'=2\ln x\cdot\dfrac1x$.

$$\boxed{\frac{dy}{dx}=\frac{2\ln x}{x}.}$$

---

**19.** $y=\sqrt[3]{\ln x+1}=(\ln x+1)^{1/3}$

**Solution.**
$$y'=\tfrac13(\ln x+1)^{-2/3}\cdot\frac1x .$$

$$\boxed{\frac{dy}{dx}=\frac{1}{3x\,(\ln x+1)^{2/3}}.}$$

---

**20.** $y=\ln\left(\sqrt[3]{x+1}\right)$

**Solution.** $\ln\left((x+1)^{1/3}\right)=\tfrac13\ln(x+1)$.

$$\boxed{\frac{dy}{dx}=\frac{1}{3(x+1)}.}$$

---

**21.** $y=\log(\ln x)$

**Solution.** $\log$ is base $10$: $\log u=\dfrac{\ln u}{\ln 10}$, so
$y'=\dfrac{1}{\ln10}\cdot\dfrac{1}{\ln x}\cdot\dfrac1x$.

$$\boxed{\frac{dy}{dx}=\frac{1}{x\ln x\,\ln 10}.}$$

---

**22.** $y=\dfrac{1+\log x}{1-\log x}$

**Solution.** With $\left(\log x\right)'=\dfrac{1}{x\ln10}$ and both derivatives equal
$+\dfrac{1}{x\ln10}$, the quotient rule gives
$$y'=\frac{\frac{1}{x\ln10}(1-\log x)+(1+\log x)\frac{1}{x\ln10}}{(1-\log x)^2}
=\frac{\frac{2}{x\ln10}}{(1-\log x)^2}.$$

$$\boxed{\frac{dy}{dx}=\frac{2}{x\ln10\,(1-\log x)^2}.}$$

---

**23.** $y=\ln\left(x^{3/2}\sqrt{1+x^4}\right)$

**Solution.** $y=\tfrac32\ln x+\tfrac12\ln(1+x^4)$.

$$\boxed{\frac{dy}{dx}=\frac{3}{2x}+\frac{2x^3}{1+x^4}.}$$

---

**24.** $y=\ln\left(\dfrac{\sqrt{x}\cos x}{1+x^2}\right)$

**Solution.** $y=\tfrac12\ln x+\ln\cos x-\ln(1+x^2)$, and $(\ln\cos x)'=-\tan x$.

$$\boxed{\frac{dy}{dx}=\frac{1}{2x}-\tan x-\frac{2x}{1+x^2}.}$$

---

**25.** $y=e^{\ln(x^2+1)}$

**Solution.** $e^{\ln u}=u$ for $u>0$, so $y=x^2+1$ identically.

$$\boxed{\frac{dy}{dx}=2x.}$$

---

**26.** $y=\ln\left(\dfrac{1+e^x+e^{2x}}{1-e^{3x}}\right)$

**Solution.** $y=\ln(1+e^x+e^{2x})-\ln(1-e^{3x})$; chain rule on each piece.

$$\boxed{\frac{dy}{dx}=\frac{e^x+2e^{2x}}{1+e^x+e^{2x}}+\frac{3e^{3x}}{1-e^{3x}}.}$$

---

**27.** $y=2xe^{\sqrt x}$

**Solution.** Product rule with $\left(e^{\sqrt x}\right)'=e^{\sqrt x}\cdot\dfrac{1}{2\sqrt x}$:
$$y'=2e^{\sqrt x}+2x\cdot\frac{e^{\sqrt x}}{2\sqrt x}=e^{\sqrt x}\left(2+\sqrt x\right).$$

$$\boxed{\frac{dy}{dx}=e^{\sqrt x}\left(2+\sqrt x\right).}$$

---

**28.** $y=\dfrac{a}{1+be^{-x}}$

**Solution.** $y=a(1+be^{-x})^{-1}$, so
$$y'=-a(1+be^{-x})^{-2}\cdot\left(-be^{-x}\right).$$

$$\boxed{\frac{dy}{dx}=\frac{abe^{-x}}{\left(1+be^{-x}\right)^{2}}.}$$

---

**31.** $y=x^{(e^x)}$

**Solution.** Logarithmic differentiation: $\ln y=e^x\ln x$, so
$$\frac{y'}{y}=e^x\ln x+e^x\cdot\frac1x .$$

$$\boxed{\frac{dy}{dx}=x^{e^x}e^x\left(\ln x+\frac1x\right).}$$

---

**32.** $y=(1+x)^{1/x}$

**Solution.** $\ln y=\dfrac{\ln(1+x)}{x}$, hence
$$\frac{y'}{y}=\frac{\frac{x}{1+x}-\ln(1+x)}{x^2}.$$

$$\boxed{\frac{dy}{dx}=\frac{(1+x)^{1/x}}{x^2}\left[\frac{x}{1+x}-\ln(1+x)\right].}$$

---

**35-36** Find $dy/dx$ using logarithmic differentiation.

**35.** $y=\dfrac{x^3}{\sqrt{x^2+1}}$

**Solution.** $\ln y=3\ln x-\tfrac12\ln(x^2+1)$, so
$$\frac{y'}{y}=\frac3x-\frac{x}{x^2+1}=\frac{3(x^2+1)-x^2}{x(x^2+1)}=\frac{2x^2+3}{x(x^2+1)}.$$
Multiplying by $y=\dfrac{x^3}{\sqrt{x^2+1}}$:

$$\boxed{\frac{dy}{dx}=\frac{x^2\left(2x^2+3\right)}{\left(x^2+1\right)^{3/2}}.}$$

---

**36.** $y=\sqrt[3]{\dfrac{x^2-1}{x^2+1}}$

**Solution.** $\ln y=\tfrac13\left[\ln(x^2-1)-\ln(x^2+1)\right]$, so
$$\frac{y'}{y}=\frac13\left[\frac{2x}{x^2-1}-\frac{2x}{x^2+1}\right]
=\frac{2x}{3}\cdot\frac{2}{(x^2-1)(x^2+1)}=\frac{4x}{3(x^4-1)}.$$

$$\boxed{\frac{dy}{dx}=\left(\frac{x^2-1}{x^2+1}\right)^{1/3}\frac{4x}{3\left(x^4-1\right)}.}$$

---

### 3.3 L'HOSPITAL'S RULE

**55-58** Evaluate the given limit.

**55.** $\displaystyle\lim_{x\to+\infty}\left(e^x-x^2\right)$

**Solution.** Factor out the dominant term: $e^x-x^2=e^x\left(1-\dfrac{x^2}{e^x}\right)$.
By l'Hôpital twice, $\displaystyle\lim_{x\to\infty}\frac{x^2}{e^x}
=\lim\frac{2x}{e^x}=\lim\frac{2}{e^x}=0$, so $1-\dfrac{x^2}{e^x}\to1$ and $e^x\to\infty$.

$$\boxed{+\infty}$$

---

**56.** $\displaystyle\lim_{x\to1}\sqrt{\frac{\ln x}{x^4-1}}$

**Solution.** The quotient $\dfrac{\ln x}{x^4-1}$ is $\dfrac00$ at $x=1$; by l'Hôpital,
$$\lim_{x\to1}\frac{\ln x}{x^4-1}=\lim_{x\to1}\frac{1/x}{4x^3}=\frac14 .$$
Both $\ln x$ and $x^4-1$ are negative for $0<x<1$, so the quotient stays positive from both
sides and the square root is continuous at $\tfrac14$.

$$\boxed{\frac12}$$

---

**57.** $\displaystyle\lim_{x\to0}\frac{x^2e^x}{\sin^2 3x}$

**Solution.** Use $\sin3x\sim3x$, so $\sin^23x\sim9x^2$, and $e^x\to e^0=1$:
$$\frac{x^2e^x}{\sin^23x}=\frac{e^x}{9}\cdot\frac{9x^2}{\sin^23x}\longrightarrow\frac{1}{9}\cdot1 .$$

$$\boxed{\frac19}$$

---

**58.** $\displaystyle\lim_{x\to0}\frac{a^x-1}{x},\quad a>0$

**Solution.** $\dfrac00$ form; l'Hôpital with $\left(a^x\right)'=a^x\ln a$:
$$\lim_{x\to0}\frac{a^x-1}{x}=\lim_{x\to0}\frac{a^x\ln a}{1}=\ln a .$$
(Equivalently: this is the derivative of $a^x$ at $x=0$.)

$$\boxed{\ln a}$$

---

### 3.5 DIFFERENTIALS

**59.** In each part, use the given information to find $\Delta x$, $\Delta y$, and $dy$.

Recall $\Delta x=x_1-x_0$, $\Delta y=f(x_1)-f(x_0)$, and $dy=f'(x_0)\,\Delta x$.

**(a)** $y=\dfrac{1}{x-1}$; $x$ decreases from $2$ to $1.5$.

**Solution.** $\Delta x=1.5-2=-\tfrac12$. $\Delta y=\dfrac{1}{1.5-1}-\dfrac{1}{2-1}=2-1=1$.
$y'=-\dfrac{1}{(x-1)^2}$, so at $x_0=2$: $y'(2)=-1$ and $dy=(-1)\left(-\tfrac12\right)=\tfrac12$.

$$\boxed{\Delta x=-\tfrac12,\qquad \Delta y=1,\qquad dy=\tfrac12.}$$

**(b)** $y=\tan x$; $x$ increases from $-\pi/4$ to $0$.

**Solution.** $\Delta x=0-\left(-\tfrac\pi4\right)=\tfrac\pi4$.
$\Delta y=\tan0-\tan\left(-\tfrac\pi4\right)=0-(-1)=1$.
$y'=\sec^2x$, so $y'\!\left(-\tfrac\pi4\right)=\sec^2\left(-\tfrac\pi4\right)=2$ and
$dy=2\cdot\tfrac\pi4=\tfrac\pi2$.

$$\boxed{\Delta x=\tfrac\pi4,\qquad \Delta y=1,\qquad dy=\tfrac\pi2\approx1.5708.}$$

**(c)** $y=\sqrt{25-x^2}$; $x$ increases from $0$ to $3$.

**Solution.** $\Delta x=3-0=3$. $\Delta y=\sqrt{25-9}-\sqrt{25}=4-5=-1$.
$y'=-\dfrac{x}{\sqrt{25-x^2}}$, so $y'(0)=0$ and $dy=0\cdot 3=0$.

$$\boxed{\Delta x=3,\qquad \Delta y=-1,\qquad dy=0.}$$

---

*Verification: `checks.py` re-derives all 45 answers symbolically (64 assertions).*
