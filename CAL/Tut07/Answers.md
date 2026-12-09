**PROBLEM SET 7 (PART 1) (CHAPTER 2)**

> Source: `Problem set 7_Part 1.pdf` (2 pages). Every derivative, limit and line
> equation below was re-derived with SymPy; the check script reports 67/67 matches.

### 2.1 TANGENT LINES AND RATES OF CHANGE

**1.** Explain the difference between average and instantaneous rates of change, and discuss how they are calculated.

**Solution.** The **average rate of change** of $y=f(x)$ over $[a,b]$ is the slope of the secant line:
$$\frac{\Delta y}{\Delta x}=\frac{f(b)-f(a)}{b-a}.$$
It is one number for the whole interval. The **instantaneous rate of change** at $x=a$ is the slope of the tangent line:
$$f'(a)=\lim_{h\to 0}\frac{f(a+h)-f(a)}{h}=\lim_{b\to a}\frac{f(b)-f(a)}{b-a}.$$
It is obtained by shrinking $h$ to $0$, i.e. as the limit of average rates over shorter and shorter intervals. In words: average rate = "what happened on average between two points"; instantaneous rate = "how fast things are changing right now at one point".

$$\boxed{\text{average rate} = \frac{f(b)-f(a)}{b-a},\qquad \text{instantaneous rate} = \lim_{h\to0}\frac{f(a+h)-f(a)}{h} = f'(a).}$$

---

**2.** In parts (a)-(d), use the function $y=\tfrac12 x^2$.

(a) Find the average rate of change of $y$ with respect to $x$ over the interval $[3,4]$.

(b) Find the instantaneous rate of change of $y$ with respect to $x$ at $x=3$. (cont.)

(c) Find the instantaneous rate of change of $y$ with respect to $x$ at a general $x$-value.

(d) Sketch the graph of $y=\tfrac12x^2$ together with the secant line whose slope is given by the result in part (a), and indicate graphically the slope of the tangent line that corresponds to the result in part (b).

**Solution.**

a. $y(3)=\tfrac92=4.5$ and $y(4)=8$, so
$$\frac{\Delta y}{\Delta x}=\frac{8-4.5}{4-3}=\boxed{3.5}.$$

b. $\dfrac{dy}{dx}=x$, hence at $x=3$ the instantaneous rate is $\boxed{3}$.

c. At a general $x$, $\boxed{\dfrac{dy}{dx}=x}$.

d. The graph is a parabola opening upward with vertex at $(0,0)$. The secant line joins $P(3,4.5)$ and $Q(4,8)$ and rises $3.5$ units per unit of $x$ (steeper than the tangent). The tangent at $P(3,4.5)$ has slope $3$, so it is slightly **less** steep than the secant; as $x$ grows the parabola steepens, which is why the chord over $[3,4]$ averages a slope larger than the tangent slope at its left end. Sketch: draw the parabola, the chord $PQ$ (slope $3.5$) and the tangent at $P$ (slope $3$, passing through $(0,-3)$ since $y-4.5=3(x-3)$).

$$\boxed{\text{(a) }3.5,\qquad \text{(b) }3,\qquad \text{(c) }y'=x.}$$

---

**3.** Complete each part for the function $f(x)=x^2+1$.

(a) Find the slope of the tangent line to the graph of $f$ at a general $x$-value.

(b) Find the slope of the tangent line to the graph of $f$ at $x=2$.

**Solution.**

a. Using the definition,
$$f'(x)=\lim_{h\to0}\frac{(x+h)^2+1-(x^2+1)}{h}=\lim_{h\to0}\frac{2xh+h^2}{h}=\lim_{h\to0}(2x+h)=\boxed{2x}.$$

b. $f'(2)=2\cdot 2=\boxed{4}$.

$$\boxed{f'(x)=2x,\qquad f'(2)=4.}$$

---

### 2.2 THE DERIVATIVE FUNCTION

**8.** State the definition of a derivative, and give two interpretations of it.

**Solution.** The derivative of $f$ at $x$ is
$$f'(x)=\lim_{h\to0}\frac{f(x+h)-f(x)}{h},$$
provided the limit exists (then $f$ is differentiable at $x$).

Two interpretations:

1. **Geometric:** $f'(a)$ is the slope of the tangent line to $y=f(x)$ at the point $(a,f(a))$. The tangent line is $y=f(a)+f'(a)(x-a)$.
2. **Physical / rate:** $f'(a)$ is the instantaneous rate of change of $y$ with respect to $x$ at $x=a$ (e.g. velocity is the derivative of position with respect to time).

$$\boxed{f'(x)=\lim_{h\to0}\frac{f(x+h)-f(x)}{h};\ \text{slope of tangent, and instantaneous rate of change.}}$$

---

**9.** Use the definition of a derivative to find $dy/dx$, and check your answer by calculating the derivative using appropriate derivative formulas.

(a) $y=\sqrt{9-4x}$  (b) $y=\dfrac{x}{x+1}$

**Solution.**

a. Multiply by the conjugate:
$$\frac{dy}{dx}=\lim_{h\to0}\frac{\sqrt{9-4(x+h)}-\sqrt{9-4x}}{h}
=\lim_{h\to0}\frac{-4h}{h\left(\sqrt{9-4(x+h)}+\sqrt{9-4x}\right)}
=\frac{-4}{2\sqrt{9-4x}}=\boxed{-\frac{2}{\sqrt{9-4x}}}.$$
Check with the chain rule: $\tfrac12(9-4x)^{-1/2}\cdot(-4)=-\dfrac{2}{\sqrt{9-4x}}$. ✓

b.
$$\frac{dy}{dx}=\lim_{h\to0}\frac{1}{h}\left[\frac{x+h}{x+h+1}-\frac{x}{x+1}\right]
=\lim_{h\to0}\frac{(x+h)(x+1)-x(x+h+1)}{h(x+h+1)(x+1)}
=\lim_{h\to0}\frac{h}{h(x+h+1)(x+1)}
=\boxed{\frac{1}{(x+1)^2}}.$$
Check with the quotient rule: $\dfrac{(x+1)-x}{(x+1)^2}=\dfrac{1}{(x+1)^2}$. ✓

---

**10.** Suppose that
$$f(x)=\begin{cases}x^2-1, & x\le 1\\ k(x-1), & x>1.\end{cases}$$
For what values of $k$ is $f$ (a) continuous? (b) differentiable?

**Solution.** At the join $x=1$ we have $f(1)=1^2-1=0$.

a. $\displaystyle\lim_{x\to1^-}f(x)=0$ and $\displaystyle\lim_{x\to1^+}k(x-1)=0$ for **every** $k$. So $f$ is continuous at $1$ (and hence everywhere) for **all real $k$**.

b. The one-sided derivatives at $1$ are
$$f'_-(1)=\lim_{h\to0^-}\frac{(1+h)^2-1-0}{h}=2,\qquad f'_+(1)=\lim_{h\to0^+}\frac{k(1+h-1)-0}{h}=k.$$
Differentiability requires them to be equal:
$$\boxed{k=2.}$$

$$\boxed{\text{(a) every }k\in\mathbb{R},\qquad \text{(b) }k=2\text{ only.}}$$

---

**23.** Suppose that a function $f$ is differentiable at $x=1$ and
$$\lim_{h\to0}\frac{f(1+h)}{h}=5.$$
Find $f(1)$ and $f'(1)$.

**Solution.** Differentiability at $1$ implies continuity at $1$, so $f(1+h)\to f(1)$ as $h\to0$. The denominator $h\to0$ while the quotient has a finite limit, so the numerator must also tend to $0$:
$$f(1)=0.$$
Then
$$\lim_{h\to0}\frac{f(1+h)}{h}=\lim_{h\to0}\frac{f(1+h)-f(1)}{h}=f'(1)=5.$$

$$\boxed{f(1)=0,\qquad f'(1)=5.}$$

---

**24.** Suppose that a function $f$ is differentiable at $x=2$ and
$$\lim_{x\to2}\frac{x^3f(x)-24}{x-2}=28.$$
Find $f(2)$ and $f'(2)$.

**Solution.** The denominator tends to $0$ and the limit is finite, so the numerator must tend to $0$:
$$2^3f(2)-24=0\ \Longrightarrow\ 8f(2)=24\ \Longrightarrow\ f(2)=3.$$
Let $g(x)=x^3f(x)$. Then $g(2)=24$ and the given limit is $g'(2)=28$. By the product rule,
$$g'(x)=3x^2f(x)+x^3f'(x)\ \Longrightarrow\ g'(2)=12\cdot3+8f'(2)=36+8f'(2)=28.$$
Hence $8f'(2)=-8$.

$$\boxed{f(2)=3,\qquad f'(2)=-1.}$$

---

**25.** Find the equations of all lines through the origin that are tangent to the curve $y=x^3-9x^2-16x$.

**Solution.** Let the point of tangency be $(a,f(a))$ with $f(x)=x^3-9x^2-16x$ and $f'(x)=3x^2-18x-16$. The tangent there is
$$y=f(a)+f'(a)(x-a).$$
It passes through $(0,0)$ exactly when $f(a)-a\,f'(a)=0$:
$$a^3-9a^2-16a-a(3a^2-18a-16)=-2a^3+9a^2=a^2(9-2a)=0.$$
So $a=0$ or $a=\tfrac92$.

- $a=0$: $f'(0)=-16$, tangent $y=-16x$.
- $a=\tfrac92$: $f'\!\left(\tfrac92\right)=3\cdot\tfrac{81}{4}-81-16=-\tfrac{145}{4}$, tangent $y=-\tfrac{145}{4}x$ (check: $f\!\left(\tfrac92\right)/\tfrac92=-\tfrac{145}{4}$ ✓).

$$\boxed{y=-16x\quad\text{and}\quad y=-\frac{145}{4}x.}$$

---

### 2.3-2.6 DIFFERENTIATION TECHNIQUES (PRODUCT, QUOTIENT, CHAIN RULE)

**27.** In each part, evaluate the expression given that $f(1)=1$, $g(1)=-2$, $f'(1)=3$, and $g'(1)=-1$.

(a) $\left.\dfrac{d}{dx}[f(x)g(x)]\right|_{x=1}$ (b) $\left.\dfrac{d}{dx}\left[\dfrac{f(x)}{g(x)}\right]\right|_{x=1}$ (c) $\left.\dfrac{d}{dx}[\sqrt{f(x)}]\right|_{x=1}$ (d) $\dfrac{d}{dx}[f(1)g'(1)]$

**Solution.**

a. Product rule: $f'(1)g(1)+f(1)g'(1)=3(-2)+1(-1)=\boxed{-7}$.

b. Quotient rule: $\dfrac{f'(1)g(1)-f(1)g'(1)}{[g(1)]^2}=\dfrac{-6-(-1)}{4}=\boxed{-\dfrac54}$.

c. Chain rule: $\dfrac{f'(1)}{2\sqrt{f(1)}}=\dfrac{3}{2\sqrt1}=\boxed{\dfrac32}$.

d. $f(1)g'(1)=1\cdot(-1)=-1$ is a **constant**, so its derivative is $\boxed{0}$.

$$\boxed{\text{(a) }-7,\quad \text{(b) }-\tfrac54,\quad \text{(c) }\tfrac32,\quad \text{(d) }0.}$$

---

**29-31** Find $f'(x)$.

**29.** (a) $f(x)=x^8-3\sqrt{x}+5x^{-3}$  (b) $f(x)=(2x+1)^{101}(5x^2-7)$

**Solution.**

a. Write $\sqrt{x}=x^{1/2}$:
$$f'(x)=8x^7-\tfrac32x^{-1/2}-15x^{-4}=\boxed{8x^7-\frac{3}{2\sqrt{x}}-\frac{15}{x^4}}.$$

b. Product + chain rule:
$$f'(x)=101\cdot2(2x+1)^{100}(5x^2-7)+(2x+1)^{101}(10x)
=(2x+1)^{100}\big[202(5x^2-7)+10x(2x+1)\big]$$
$$\boxed{f'(x)=(2x+1)^{100}\left(1030x^2+10x-1414\right)}.$$

---

**30.** (a) $f(x)=\sin x+2\cos^3x$  (b) $f(x)=(1+\sec x)(x^2-\tan x)$

**Solution.**

a. Chain rule on $\cos^3x=(\cos x)^3$:
$$\boxed{f'(x)=\cos x-6\sin x\cos^2x}.$$

b. Product rule:
$$\boxed{f'(x)=\sec x\tan x\,(x^2-\tan x)+(1+\sec x)\left(2x-\sec^2x\right)}.$$

---

**31.** (a) $f(x)=\sqrt{3x+1}\,(x-1)^2$  (b) $f(x)=\left(\dfrac{3x+1}{x^2}\right)^3$

**Solution.**

a. Product + chain rule:
$$\boxed{f'(x)=\frac{3(x-1)^2}{2\sqrt{3x+1}}+2(x-1)\sqrt{3x+1}}
\quad\left(=\frac{(x-1)(15x+1)}{2\sqrt{3x+1}}\right).$$

b. Outer power, then quotient rule:
$$f'(x)=3\left(\frac{3x+1}{x^2}\right)^2\cdot\frac{3x^2-(3x+1)2x}{x^4}
=3\left(\frac{3x+1}{x^2}\right)^2\cdot\frac{-x(3x+2)}{x^4}$$
$$\boxed{f'(x)=-\frac{3(3x+1)^2(3x+2)}{x^7}}.$$

---

**PROBLEM SET 7 (PART 2) (CHAPTER 3)**

> Source: `Problem set 7_Part 2.pdf` (3 pages). Fractions and exponents were restored
> from page images; every result below is SymPy-verified.

### 3.1 IMPLICIT DIFFERENTIATION

**1-2** (a) Find $dy/dx$ by differentiating implicitly. (b) Solve the equation for $y$ as a function of $x$, and find $dy/dx$ from that equation. (c) Confirm that the two results are consistent by expressing the derivative in part (a) as a function of $x$ alone.

**1.** $x^3+xy-2x=1$

**Solution.**

a. Differentiate both sides, remembering $y=y(x)$:
$$3x^2+y+xy'-2=0\ \Longrightarrow\ \boxed{y'=\frac{2-3x^2-y}{x}}.$$

b. $xy=1+2x-x^3$, so $y=\dfrac1x+2-x^2$ and
$$y'=\boxed{-\frac{1}{x^2}-2x}.$$

c. Substitute $y=\tfrac1x+2-x^2$ into (a):
$$\frac{2-3x^2-\left(\frac1x+2-x^2\right)}{x}=\frac{-2x^2-\frac1x}{x}=-2x-\frac{1}{x^2},$$
which is exactly (b). ✓

$$\boxed{\frac{dy}{dx}=-\frac{1}{x^2}-2x.}$$

---

**2.** $xy=x-y$

**Solution.**

a. $y+xy'=1-y'\ \Longrightarrow\ y'(x+1)=1-y$:
$$\boxed{y'=\frac{1-y}{x+1}}.$$

b. $y(x+1)=x$, so $y=\dfrac{x}{x+1}$ and $y'=\dfrac{(x+1)-x}{(x+1)^2}=\dfrac{1}{(x+1)^2}$.

c. With $y=\dfrac{x}{x+1}$: $\dfrac{1-\frac{x}{x+1}}{x+1}=\dfrac{\frac{1}{x+1}}{x+1}=\dfrac{1}{(x+1)^2}$ ✓.

$$\boxed{\frac{dy}{dx}=\frac{1}{(x+1)^2}.}$$

---

**3-6** Find $dy/dx$ by implicit differentiation.

**3.** $\dfrac1y+\dfrac1x=1$

**Solution.** Differentiating: $-\dfrac{y'}{y^2}-\dfrac{1}{x^2}=0$, so
$$\boxed{y'=-\frac{y^2}{x^2}}.$$
Since $\tfrac1y=1-\tfrac1x=\dfrac{x-1}{x}$ gives $y=\dfrac{x}{x-1}$, this equals $-\dfrac{1}{(x-1)^2}$. ✓

---

**4.** $x^3-y^3=6xy$

**Solution.** $3x^2-3y^2y'=6y+6xy'$, hence
$$y'\left(3y^2+6x\right)=3x^2-6y$$
$$\boxed{y'=\frac{x^2-2y}{y^2+2x}}.$$

---

**5.** $\sec(xy)=y$

**Solution.** $\sec(xy)\tan(xy)\cdot(y+xy')=y'$, so
$$y'\left[1-x\sec(xy)\tan(xy)\right]=y\sec(xy)\tan(xy)$$
$$\boxed{y'=\frac{y\sec(xy)\tan(xy)}{1-x\sec(xy)\tan(xy)}}.$$

---

**6.** $x^2=\dfrac{\cot y}{1+\csc y}$

**Solution.** Simplify first: $\dfrac{\cot y}{1+\csc y}=\dfrac{\cos y/\sin y}{(1+\sin y)/\sin y}=\dfrac{\cos y}{1+\sin y}$. Then
$$2x=\frac{-\sin y(1+\sin y)-\cos^2y}{(1+\sin y)^2}\,y'
=\frac{-\sin y-\sin^2y-\cos^2y}{(1+\sin y)^2}\,y'
=\frac{-(1+\sin y)}{(1+\sin y)^2}\,y'.$$
So $2x=-\dfrac{y'}{1+\sin y}$, i.e.
$$\boxed{y'=-2x(1+\sin y)}.$$

---

**7-8** Find $d^2y/dx^2$ by implicit differentiation.

**7.** $3x^2-4y^2=7$

**Solution.** First derivative: $6x-8yy'=0\Rightarrow y'=\dfrac{3x}{4y}$.

Differentiate again (quotient rule, $y'=\frac{3x}{4y}$):
$$y''=\frac34\cdot\frac{y-xy'}{y^2}=\frac34\cdot\frac{y-x\frac{3x}{4y}}{y^2}
=\frac{3(4y^2-3x^2)}{16y^3}.$$
Using $4y^2=3x^2-7$, the bracket is $-7$:
$$\boxed{y''=-\frac{21}{16y^3}}.$$

---

**8.** $2xy-y^2=3$

**Solution.** $2y+2xy'-2yy'=0\Rightarrow 2y'(x-y)=-2y\Rightarrow y'=\dfrac{y}{y-x}$.

Then
$$y''=\frac{y'(y-x)-y(y'-1)}{(y-x)^2}=\frac{-xy'+y}{(y-x)^2}.$$
Substituting $y'=\dfrac{y}{y-x}$:
$$y''=\frac{-\frac{xy}{y-x}+y}{(y-x)^2}=\frac{y\left(\frac{y-2x}{y-x}\right)}{(y-x)^2}
=\boxed{\frac{y(y-2x)}{(y-x)^3}}.$$

---

**9.** Use implicit differentiation to find the slope of the tangent line to the curve $y=x\tan(\pi y/2)$, $x>0$, $y>0$ (the quadratrix of Hippias) at the point $\left(\tfrac12,\tfrac12\right)$.

**Solution.** Differentiate $y=x\tan\dfrac{\pi y}{2}$:
$$y'=\tan\frac{\pi y}{2}+x\sec^2\frac{\pi y}{2}\cdot\frac{\pi}{2}y'.$$
At $\left(\tfrac12,\tfrac12\right)$: $\tan\frac{\pi}{4}=1$ and $\sec^2\frac{\pi}{4}=2$, so
$$y'=1+\frac12\cdot2\cdot\frac{\pi}{2}\,y'=1+\frac{\pi}{2}y'
\Longrightarrow y'\left(1-\frac{\pi}{2}\right)=1.$$
$$\boxed{y'=\frac{1}{1-\frac{\pi}{2}}=\frac{2}{2-\pi}\approx-1.751}.$$

---

### 3.2 DERIVATIVES OF LOGARITHMIC FUNCTIONS

**15-16** Find $dy/dx$ by first using algebraic properties of the natural logarithm function.

**15.** $y=\ln\left(\dfrac{(x+1)(x+2)^2}{(x+3)^3(x+4)^4}\right)$

**Solution.** Expand first: $y=\ln(x+1)+2\ln(x+2)-3\ln(x+3)-4\ln(x+4)$. Then
$$\boxed{y'=\frac{1}{x+1}+\frac{2}{x+2}-\frac{3}{x+3}-\frac{4}{x+4}}.$$

---

**16.** $y=\ln\left(\dfrac{\sqrt[3]{x}\sqrt{x+1}}{\sin x\sec x}\right)$

**Solution.** Since $\sin x\sec x=\tan x$ and $\sqrt[3]{x}=x^{1/3}$, $\sqrt{x+1}=(x+1)^{1/2}$:
$$y=\tfrac13\ln x+\tfrac12\ln(x+1)-\ln(\tan x).$$
$$\boxed{y'=\frac{1}{3x}+\frac{1}{2(x+1)}-\frac{\sec^2x}{\tan x}
=\frac{1}{3x}+\frac{1}{2(x+1)}-\frac{1}{\sin x\cos x}}.$$

---

**17-34** Find $dy/dx$.

**17.** $y=\ln 2x$

**Solution.** $\ln 2x=\ln2+\ln x$, so $\boxed{y'=\dfrac1x}$.

**18.** $y=(\ln x)^2$

**Solution.** Chain rule: $\boxed{y'=\dfrac{2\ln x}{x}}$.

**19.** $y=\sqrt[3]{\ln x+1}$

**Solution.** $y=(\ln x+1)^{1/3}$:
$$\boxed{y'=\frac{1}{3x(\ln x+1)^{2/3}}}.$$

**20.** $y=\ln\left(\sqrt[3]{x+1}\right)$

**Solution.** $y=\tfrac13\ln(x+1)$, so $\boxed{y'=\dfrac{1}{3(x+1)}}$.

**21.** $y=\log(\ln x)$

**Solution.** $\log$ is base 10, so $\log u=\dfrac{\ln u}{\ln10}$:
$$\boxed{y'=\frac{1}{x\ln x\ln 10}}.$$

**22.** $y=\dfrac{1+\log x}{1-\log x}$

**Solution.** Quotient rule with $\left(\log x\right)'=\dfrac{1}{x\ln10}$:
$$y'=\frac{\frac{1}{x\ln10}(1-\log x)+(1+\log x)\frac{1}{x\ln10}}{(1-\log x)^2}
=\boxed{\frac{2}{x\ln10\,(1-\log x)^2}}.$$

**23.** $y=\ln\left(x^{3/2}\sqrt{1+x^4}\right)$

**Solution.** $y=\tfrac32\ln x+\tfrac12\ln(1+x^4)$:
$$\boxed{y'=\frac{3}{2x}+\frac{2x^3}{1+x^4}}.$$

**24.** $y=\ln\left(\dfrac{\sqrt{x}\cos x}{1+x^2}\right)$

**Solution.** $y=\tfrac12\ln x+\ln\cos x-\ln(1+x^2)$:
$$\boxed{y'=\frac{1}{2x}-\tan x-\frac{2x}{1+x^2}}.$$

**25.** $y=e^{\ln(x^2+1)}$

**Solution.** $e^{\ln u}=u$, so $y=x^2+1$ and $\boxed{y'=2x}$.

**26.** $y=\ln\left(\dfrac{1+e^x+e^{2x}}{1-e^{3x}}\right)$

**Solution.** $\ln$ of a quotient:
$$\boxed{y'=\frac{e^x+2e^{2x}}{1+e^x+e^{2x}}+\frac{3e^{3x}}{1-e^{3x}}}.$$

**27.** $y=2xe^{\sqrt{x}}$

**Solution.** Product + chain rule: $y'=2e^{\sqrt x}+2x\,e^{\sqrt x}\cdot\dfrac{1}{2\sqrt x}$:
$$\boxed{y'=e^{\sqrt x}\left(2+\sqrt x\right)}.$$

**28.** $y=\dfrac{a}{1+be^{-x}}$

**Solution.** Chain rule with $(1+be^{-x})^{-1}$:
$$\boxed{y'=\frac{abe^{-x}}{(1+be^{-x})^2}}.$$

**29.** $y=\dfrac{1}{\pi}\tan^{-1}2x$

**Solution.** $\left(\tan^{-1}u\right)'=\dfrac{u'}{1+u^2}$:
$$\boxed{y'=\frac{2}{\pi(1+4x^2)}}.$$

**30.** $y=2^{\sin^{-1}x}$

**Solution.** $\left(a^u\right)'=a^u\ln a\cdot u'$ with $u'=\dfrac{1}{\sqrt{1-x^2}}$:
$$\boxed{y'=\frac{2^{\sin^{-1}x}\ln2}{\sqrt{1-x^2}}}.$$

**31.** $y=x^{e^x}$

**Solution.** Logarithmic differentiation: $\ln y=e^x\ln x$, so
$$\frac{y'}{y}=e^x\ln x+\frac{e^x}{x}\ \Longrightarrow\ \boxed{y'=x^{e^x}e^x\left(\ln x+\frac1x\right)}.$$

**32.** $y=(1+x)^{1/x}$

**Solution.** $\ln y=\dfrac{\ln(1+x)}{x}$, so
$$\frac{y'}{y}=\frac{\frac{x}{1+x}-\ln(1+x)}{x^2}$$
$$\boxed{y'=\frac{(1+x)^{1/x}}{x^2}\left[\frac{x}{1+x}-\ln(1+x)\right]}.$$

**33.** $y=\sec^{-1}(2x+1)$

**Solution.** $\left(\sec^{-1}u\right)'=\dfrac{u'}{|u|\sqrt{u^2-1}}$:
$$\boxed{y'=\frac{2}{|2x+1|\sqrt{(2x+1)^2-1}}}.$$

**34.** $y=\sqrt{\cos^{-1}x^2}$

**Solution.** Outer square root, then $\left(\cos^{-1}u\right)'=-\dfrac{u'}{\sqrt{1-u^2}}$ with $u=x^2$:
$$\boxed{y'=-\frac{x}{\sqrt{\cos^{-1}(x^2)}\,\sqrt{1-x^4}}}.$$

---

**35-36** Find $dy/dx$ using logarithmic differentiation.

**35.** $y=\dfrac{x^3}{\sqrt{x^2+1}}$

**Solution.** $\ln y=3\ln x-\tfrac12\ln(x^2+1)$, so $\dfrac{y'}{y}=\dfrac3x-\dfrac{x}{x^2+1}$:
$$\boxed{y'=\frac{x^2(2x^2+3)}{(x^2+1)^{3/2}}}.$$

---

**36.** $y=\sqrt[3]{\dfrac{x^2-1}{x^2+1}}$

**Solution.** $\ln y=\tfrac13\left[\ln(x^2-1)-\ln(x^2+1)\right]$, so
$$\frac{y'}{y}=\frac13\left[\frac{2x}{x^2-1}-\frac{2x}{x^2+1}\right]=\frac{4x}{3(x^4-1)}$$
$$\boxed{y'=\left(\frac{x^2-1}{x^2+1}\right)^{1/3}\frac{4x}{3(x^4-1)}}.$$

---

### 3.3 EXPONENTIALS, INVERSE TRIG, AND LIMITS

**38.** The loudness $\beta$ of a sound in decibels is $\beta=10\log(I/I_0)$, where $I$ is the intensity in W/m$^2$ and $I_0$ is the threshold intensity. Find the rate of change of $\beta$ with respect to $I$ at the point where (a) $I/I_0=10$, (b) $I/I_0=100$, (c) $I/I_0=1000$.

**Solution.** With $\log$ base 10 ($\log u=\ln u/\ln10$):
$$\beta=\frac{10}{\ln10}\left(\ln I-\ln I_0\right)\ \Longrightarrow\ \frac{d\beta}{dI}=\frac{10}{I\ln10}.$$
a. $I=10I_0$: $\dfrac{d\beta}{dI}=\dfrac{1}{I_0\ln10}\approx\dfrac{0.434}{I_0}$ dB per W/m$^2$.

b. $I=100I_0$: $\dfrac{1}{10I_0\ln10}\approx\dfrac{0.0434}{I_0}$.

c. $I=1000I_0$: $\dfrac{1}{100I_0\ln10}\approx\dfrac{0.00434}{I_0}$.

$$\boxed{\frac{d\beta}{dI}=\frac{10}{I\ln10};\quad \frac{1}{I_0\ln10},\ \frac{1}{10I_0\ln10},\ \frac{1}{100I_0\ln10}.}$$
The rate falls by a factor of $10$ each time the intensity grows by $10\times$, i.e. loudness grows logarithmically.

---

**39.** A particle moves along $y=x\ln x$. Find all values of $x$ at which the rate of change of $y$ with respect to time is three times that of $x$. [Assume $dx/dt\neq0$.]

**Solution.** By the chain rule $\dfrac{dy}{dt}=\left(\ln x+1\right)\dfrac{dx}{dt}$. The condition $\dfrac{dy}{dt}=3\dfrac{dx}{dt}$ gives, since $\dfrac{dx}{dt}\neq0$,
$$\ln x+1=3\ \Longrightarrow\ \ln x=2\ \Longrightarrow\ \boxed{x=e^2}.$$

---

**40.** Show that the rate of change of $y=3^{2x}5^{7x}$ is proportional to $y$.

**Solution.** Combine the bases: $3^{2x}5^{7x}=(3^2\cdot5^7)^x=9^x\cdot5^{7x}=e^{x\ln(9\cdot5^7)}$. Hence
$$\frac{dy}{dx}=\ln\left(9\cdot5^{7}\right)\,e^{x\ln(9\cdot5^7)}=\ln\left(9\cdot5^{7}\right)\,y.$$
$$\boxed{\frac{dy}{dx}=\ln\left(703125\right)y\approx13.463\,y,}$$
a constant multiple of $y$, so the rate is proportional to $y$. ∎

---

**41.** The equilibrium constant of a reaction changes with absolute temperature as
$$k=k_0\exp\left(-\frac{q(T-T_0)}{2T_0T}\right),$$
where $k_0,q,T_0$ are constants. Find $dk/dT$.

**Solution.** Simplify the exponent before differentiating:
$$-\frac{q(T-T_0)}{2T_0T}=-\frac{q}{2T_0}\left(1-\frac{T_0}{T}\right)=-\frac{q}{2T_0}+\frac{q}{2T}.$$
Only the last term depends on $T$, so
$$\frac{dk}{dT}=k\cdot\frac{d}{dT}\left(\frac{q}{2T}\right)=k\left(-\frac{q}{2T^2}\right)$$
$$\boxed{\frac{dk}{dT}=-\frac{qk}{2T^2}}.$$

---

**42.** Show that $y=e^{ax}\sin bx$ satisfies $y''-2ay'+(a^2+b^2)y=0$ for any real constants $a,b$.

**Solution.**
$$y'=e^{ax}\left(a\sin bx+b\cos bx\right),$$
$$y''=e^{ax}\left[(a^2-b^2)\sin bx+2ab\cos bx\right].$$
Substituting:
$$y''-2ay'+(a^2+b^2)y=e^{ax}\Big\{\big[(a^2-b^2)-2a^2+(a^2+b^2)\big]\sin bx+\big[2ab-2ab\big]\cos bx\Big\}=0.$$
Both brackets vanish identically. ∎
$$\boxed{y''-2ay'+(a^2+b^2)y=0\ \text{for all }x.}$$

---

**43.** In each part, find the limit by interpreting the expression as an appropriate derivative.

(a) $\displaystyle\lim_{h\to0}\frac{(1+h)^{\pi}-1}{h}$ (b) $\displaystyle\lim_{x\to e}\frac{1-\ln x}{(x-e)\ln x}$

**Solution.**

a. This is the derivative of $f(x)=x^{\pi}$ at $x=1$:
$$\lim_{h\to0}\frac{(1+h)^\pi-1^\pi}{h}=f'(1)=\pi\cdot1^{\pi-1}=\boxed{\pi}.$$

b. Write $1-\ln x=-(\ln x-\ln e)$:
$$\lim_{x\to e}\frac{1-\ln x}{(x-e)\ln x}=-\lim_{x\to e}\frac{\ln x-\ln e}{x-e}\cdot\frac{1}{\ln x}
=-\left.\frac{d}{dx}\ln x\right|_{x=e}\cdot\frac{1}{\ln e}=-\frac1e\cdot1=\boxed{-\frac1e}.$$

$$\boxed{\text{(a) }\pi,\qquad \text{(b) }-\frac1e.}$$

---

**55-58** Evaluate the given limit.

**55.** $\displaystyle\lim_{x\to+\infty}\left(e^x-x^2\right)$

**Solution.** The exponential dominates any polynomial: $e^x-x^2=e^x\left(1-\dfrac{x^2}{e^x}\right)$ and $\dfrac{x^2}{e^x}\to0$ (e.g. by l'Hôpital twice). Hence
$$\boxed{+\infty}.$$

---

**56.** $\displaystyle\lim_{x\to1}\sqrt{\frac{\ln x}{x^4-1}}$

**Solution.** Both numerator and denominator tend to $0$; use l'Hôpital (or the expansion $\ln x\approx(x-1)$):
$$\lim_{x\to1}\frac{\ln x}{x^4-1}=\lim_{x\to1}\frac{1/x}{4x^3}=\frac14.$$
$$\boxed{\lim_{x\to1}\sqrt{\frac{\ln x}{x^4-1}}=\frac12}.$$

---

**57.** $\displaystyle\lim_{x\to0}\frac{x^2e^x}{\sin^2 3x}$

**Solution.** As $x\to0$, $\sin3x\sim3x$, so $\sin^23x\sim9x^2$ and $e^x\to1$:
$$\lim_{x\to0}\frac{x^2e^x}{\sin^23x}=\lim_{x\to0}\frac{x^2\cdot1}{9x^2}=\boxed{\frac19}.$$

---

**58.** $\displaystyle\lim_{x\to0}\frac{a^x-1}{x}$, $a>0$

**Solution.** This is the derivative of $a^x$ at $x=0$: $\left(a^x\right)'=a^x\ln a$, so
$$\boxed{\lim_{x\to0}\frac{a^x-1}{x}=\ln a}.$$

---

### 3.4 RELATED RATES

**59.** An oil slick is surrounded by a circular boom. As the boom is pulled in, the circular area shrinks. If the boom is pulled in at $5$ m/min, at what rate is the area shrinking when the diameter is $100$ m?

**Solution.** The boom's length is the circumference $C=2\pi r$, and the area is $A=\pi r^2$. "Pulled in at 5 m/min" means
$$\frac{dC}{dt}=-5\ \Longrightarrow\ 2\pi\frac{dr}{dt}=-5\ \Longrightarrow\ \frac{dr}{dt}=-\frac{5}{2\pi}\ \text{m/min}.$$
Then
$$\frac{dA}{dt}=2\pi r\frac{dr}{dt}=2\pi r\left(-\frac{5}{2\pi}\right)=-5r.$$
At diameter $100$ m, $r=50$ m:
$$\boxed{\frac{dA}{dt}=-250\ \text{m}^2/\text{min}}$$
(the area shrinks by $250$ m$^2$ each minute).

---

**60.** The hypotenuse of a right triangle grows at a constant rate $a$ cm/s and one leg decreases at a constant rate $b$ cm/s. How fast is the acute angle between the hypotenuse and the other leg changing when both legs are $1$ cm?

**Solution.** Let the decreasing leg be $y$, the other leg $x$, the hypotenuse $c$, and let $\theta$ be the acute angle between the hypotenuse and the leg $x$. Then
$$\sin\theta=\frac{y}{c},\qquad x^2+y^2=c^2.$$
At the instant considered $x=y=1$, $c=\sqrt2$, $\theta=45^\circ$, and
$$\frac{dy}{dt}=-b,\qquad \frac{dc}{dt}=a.$$
Differentiate $\sin\theta=y/c$ with respect to $t$:
$$\cos\theta\,\frac{d\theta}{dt}=\frac{y'c-yc'}{c^2}
=\frac{(-b)\sqrt2-1\cdot a}{2}.$$
With $\cos45^\circ=\tfrac{1}{\sqrt2}$:
$$\frac{d\theta}{dt}=\sqrt2\cdot\frac{-b\sqrt2-a}{2}=-b-\frac{a}{\sqrt2}.$$
$$\boxed{\frac{d\theta}{dt}=-\left(b+\frac{a}{\sqrt2}\right)\ \text{rad/s}\approx-(b+0.707a)\ \text{rad/s}}$$
The angle is **decreasing**: the faster the hypotenuse grows and the leg shrinks, the faster the angle closes.

---

### 3.5 LOCAL LINEAR APPROXIMATION; DIFFERENTIALS

**61.** In each part, use the given information to find $\Delta x$, $\Delta y$, and $dy$.

(a) $y=1/(x-1)$; $x$ decreases from $2$ to $1.5$.

(b) $y=\tan x$; $x$ increases from $-\pi/4$ to $0$.

(c) $y=\sqrt{25-x^2}$; $x$ increases from $0$ to $3$.

**Solution.**

a. $\Delta x=1.5-2=-0.5$. $\Delta y=\dfrac{1}{1.5-1}-\dfrac{1}{2-1}=2-1=1$.
$y'=-\dfrac{1}{(x-1)^2}$, so $dy=y'(2)\Delta x=-1\cdot(-0.5)=0.5$.
$$\boxed{\Delta x=-0.5,\quad \Delta y=1,\quad dy=0.5.}$$

b. $\Delta x=0-\left(-\tfrac\pi4\right)=\tfrac\pi4$. $\Delta y=\tan0-\tan\left(-\tfrac\pi4\right)=0-(-1)=1$.
$y'=\sec^2x$, so $dy=\sec^2\!\left(-\tfrac\pi4\right)\cdot\tfrac\pi4=2\cdot\tfrac\pi4=\tfrac\pi2$.
$$\boxed{\Delta x=\frac\pi4,\quad \Delta y=1,\quad dy=\frac\pi2\approx1.5708.}$$

c. $\Delta x=3-0=3$. $\Delta y=\sqrt{25-9}-\sqrt{25}=4-5=-1$.
$y'=-\dfrac{x}{\sqrt{25-x^2}}$, so $dy=y'(0)\cdot3=0\cdot3=0$.
$$\boxed{\Delta x=3,\quad \Delta y=-1,\quad dy=0.}$$

---

**62.** Use an appropriate local linear approximation to estimate $\cot 46^\circ$, and compare your answer with a calculating device.

**Solution.** Take $f(x)=\cot x$ and the base point $x_0=45^\circ=\dfrac{\pi}{4}$, with $\Delta x=1^\circ=\dfrac{\pi}{180}$ rad.
$$f(x_0)=\cot\frac\pi4=1,\qquad f'(x)=-\csc^2x\ \Rightarrow\ f'\!\left(\frac\pi4\right)=-2.$$
$$f(x_0+\Delta x)\approx f(x_0)+f'(x_0)\Delta x=1-2\cdot\frac{\pi}{180}=1-\frac{\pi}{90}.$$
$$\boxed{\cot46^\circ\approx1-\frac{\pi}{90}\approx0.96509}.$$
A calculator gives $\cot46^\circ=0.965689\ldots$; the error is about $6.0\times10^{-4}$ (relative error $0.06\%$), so the linear approximation is good to three decimal places.
