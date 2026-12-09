**PROBLEM SET 6. FUNCTIONS, LIMIT AND CONTINUITY**

### 1.1 LIMIT

1-10 In these exercises, make reasonable assumptions about the graph of the indicated function outside of the region depicted.

**1.** For the function $g$ graphed in the accompanying figure, find
(a) $\lim_{x\to0^{-}}g(x)$
(b) $\lim_{x\to0^{+}}g(x)$
(c) $\lim_{x\to0}g(x)$
(d) $g(0)$

![alt text](1_1_1.png)

**Solution.** The grid gives the scale: the mark labelled $4$ on the $y$-axis lies four grid squares above the origin, so one square is one unit both horizontally and vertically. The graph is a smooth, wave-like curve whose crest lies on the $y$-axis at the point $(0,3)$.

(a) Coming in from the left, the curve rises to the level $3$ and reaches it at $x=0$, so $\lim_{x\to0^{-}}g(x)=3$.

(b) Coming in from the right, the curve rises to exactly the same level, so $\lim_{x\to0^{+}}g(x)=3$.

(c) The two one-sided limits exist and are equal, therefore $\lim_{x\to0}g(x)=3$.

(d) The curve passes through the point $(0,3)$ itself: there is no hole and no detached dot, so $g(0)=3$. Since the limit agrees with the value, $g$ is continuous at $0$.

$$\boxed{\text{(a) } 3,\qquad \text{(b) } 3,\qquad \text{(c) } 3,\qquad \text{(d) } g(0)=3 \ \text{(so } g \text{ is continuous at } 0\text{).}}$$

---

**3.** For the function $f$ graphed in the accompanying figure, find
(a) $\lim_{x\to3^{-}}f(x)$
(b) $\lim_{x\to3^{+}}f(x)$
(c) $\lim_{x\to3}f(x)$
(d) $f(3)$

![alt text](1_1_3.png)

**Solution.** The graph consists of two horizontal rays. To the left of $x=3$ it is the line $y=-1$, ending in an open circle at $(3,-1)$; to the right of $x=3$ it is the line $y=3$, beginning with an open circle at $(3,3)$. A single filled dot at $(3,1)$ carries the value at $x=3$.

(a) On the left the height is constantly $-1$, so $\lim_{x\to3^{-}}f(x)=-1$.

(b) On the right the height is constantly $3$, so $\lim_{x\to3^{+}}f(x)=3$.

(c) The one-sided limits differ ($-1\neq3$), so the two-sided limit does not exist; the graph has a jump of size $4$ at $x=3$.

(d) The filled dot sits at height $1$, so $f(3)=1$. The value is irrelevant to the limit: the limit fails to exist even though $f(3)$ is defined.

$$\boxed{\text{(a) } -1,\qquad \text{(b) } 3,\qquad \text{(c) does not exist},\qquad \text{(d) } f(3)=1.}$$

---

**5.** For the function $F$ graphed in the accompanying figure, find
(a) $\lim_{x\to-2^{-}}F(x)$
(b) $\lim_{x\to-2^{+}}F(x)$
(c) $\lim_{x\to-2}F(x)$
(d) $F(-2)$

![alt text](1_1_5.png)

**Solution.** The graph is V-shaped: two straight arms descend to the point $(-2,0)$ on the $x$-axis, where the meeting point is drawn as an open circle. A detached filled dot marks the point $(-2,3)$.

(a) The left arm descends to height $0$, so $\lim_{x\to-2^{-}}F(x)=0$.

(b) The right arm also descends to height $0$, so $\lim_{x\to-2^{+}}F(x)=0$.

(c) Both one-sided limits equal $0$, hence $\lim_{x\to-2}F(x)=0$. The hole in the graph does not affect the limit.

(d) The filled dot gives the value at $x=-2$: $F(-2)=3$. So the limit exists but differs from the value, and $F$ has a removable discontinuity at $-2$.

$$\boxed{\text{(a) } 0,\qquad \text{(b) } 0,\qquad \text{(c) } 0,\qquad \text{(d) } F(-2)=3.}$$

---

**7.** For the function $f$ graphed in the accompanying figure, find
(a) $\lim_{x\to3^{-}}f(x)$
(b) $\lim_{x\to3^{+}}f(x)$
(c) $\lim_{x\to3}f(x)$
(d) $f(3)$

![alt text](1_1_7.png)

**Solution.** The vertical line $x=3$ is a vertical asymptote: the branch on the left runs downwards ever more steeply as $x\to3^{-}$, and the branch on the right does the same as $x\to3^{+}$. Both branches leave the bottom of the picture, i.e. their heights decrease without bound. A filled dot marks $(3,1)$.

(a) As $x\to3^{-}$ the height tends to $-\infty$, so $\lim_{x\to3^{-}}f(x)=-\infty$.

(b) As $x\to3^{+}$ the height likewise tends to $-\infty$, so $\lim_{x\to3^{+}}f(x)=-\infty$.

(c) Both one-sided limits are $-\infty$, so in the extended sense $\lim_{x\to3}f(x)=-\infty$. Since $-\infty$ is not a real number, the function has no (finite) limit at $3$; it is unbounded below near $3$.

(d) The filled dot is at height $1$, so $f(3)=1$. This isolated value does not repair the infinite discontinuity.

$$\boxed{\text{(a) } -\infty,\qquad \text{(b) } -\infty,\qquad \text{(c) } -\infty \ \text{(no finite limit)},\qquad \text{(d) } f(3)=1.}$$

---

**9.** For the function $f$ graphed in the accompanying figure, find
(a) $\lim_{x\to0^{-}}f(x)$
(b) $\lim_{x\to0^{+}}f(x)$
(c) $\lim_{x\to0}f(x)$
(d) $f(0)$

![alt text](1_1_9.png)

**Solution.** Three features must be read off the graph. On the left a straight line comes in and ends at an open circle on the $y$-axis at height $1$, i.e. at $(0,1)$. On the $y$-axis, two squares below the origin, there is a filled dot at $(0,-2)$. On the right the graph is a steep curve which hugs the $y$-axis and plunges off the bottom of the picture as $x$ decreases towards $0$.

(a) The left-hand line tends to the hole at height $1$, so $\lim_{x\to0^{-}}f(x)=1$.

(b) The right-hand curve has the $y$-axis as a vertical asymptote and its heights decrease without bound, so $\lim_{x\to0^{+}}f(x)=-\infty$.

(c) The one-sided limits are not the same ($1$ versus $-\infty$), so the two-sided limit does not exist.

(d) The value is given by the filled dot at $(0,-2)$: $f(0)=-2$. In particular $f$ is not continuous at $0$, since the left limit $1$ does not equal $f(0)=-2$.

$$\boxed{\text{(a) } 1,\qquad \text{(b) } -\infty,\qquad \text{(c) does not exist},\qquad \text{(d) } f(0)=-2.}$$

---

**11.** (i) Complete the table and make a guess about the limit indicated. (ii) Confirm your conclusions about the limit by graphing a function over an appropriate interval.
$$f(x)=\frac{e^{x}-1}{x};\qquad \lim_{x\to0}f(x)$$

| $x$ | -0.01 | -0.001 | -0.0001 | 0.0001 | 0.001 | 0.01 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| $f(x)$ | 0.995017 | 0.999500 | 0.999950 | 1.000050 | 1.000500 | 1.005017 |

**Solution.** (i) Substituting each $x$ into $f(x) = (e^x-1)/x$ gives the values in the table, for example
$$f(0.01) = \frac{e^{0.01}-1}{0.01} = \frac{0.01005017\ldots}{0.01} = 1.005017\ldots,\qquad f(-0.001) = \frac{-0.0009995\ldots}{-0.001} = 0.999500\ldots$$
On both sides the values crowd towards $1$ as $x\to 0$: from the left $f$ increases towards $1$, from the right it decreases towards $1$. So the natural guess is $\lim_{x\to0}f(x) = 1$.

(ii) The graph of $y = (e^x-1)/x$ on, say, $[-1,1]$ is a smooth curve with a hole at $(0,1)$: it rises through the level $y=1$ from below on the left and comes down to the same level from above on the right. The plotted points of the table sit on this curve on both sides of the hole, confirming that the two one-sided limits are both $1$.

$$\boxed{\lim_{x\to0}\frac{e^{x}-1}{x} = 1.}$$

---

17-20 True-False Determine whether the statement is true or false. Explain your answer.

**17.** If $f(a)=L$, then $\lim_{x\to a}f(x)=L$.

**Solution.** **False.** The value of $f$ at $a$ says nothing about the behaviour of $f$ near $a$. Take
$$f(x)=\begin{cases}1, & x\neq 0\\ 2, & x=0\end{cases}$$
Then $f(0)=2$, but $\lim_{x\to0}f(x) = 1 \neq 2$. (Worse, $f$ need not have a limit at $a$ at all, e.g. $f(x)=\sin(1/x)$ for $x\neq0$ with $f(0)=L$.)

$$\boxed{\text{False: } f(a)=L \text{ does not force } \lim_{x\to a}f(x)=L.}$$

---

**18.** If $\lim_{x\to a}f(x)$ exists, then so do $\lim_{x\to a^{-}}f(x)$ and $\lim_{x\to a^{+}}f(x)$.

**Solution.** **True.** The two-sided statement $\lim_{x\to a}f(x)=L$ means: for every $\varepsilon>0$ there is $\delta>0$ such that $0<|x-a|<\delta$ implies $|f(x)-L|<\varepsilon$. That same $\delta$ works for the restricted conditions $a-\delta<x<a$ and $a<x<a+\delta$, so both one-sided limits exist and both equal $L$.

$$\boxed{\text{True: both one-sided limits exist and equal the two-sided limit.}}$$

---

**19.** If $\lim_{x\to a^{-}}f(x)$ and $\lim_{x\to a^{+}}f(x)$ exist, then so does $\lim_{x\to a}f(x)$.

**Solution.** **False.** The one-sided limits must also be *equal*. For the sign function
$$f(x)=\begin{cases}-1, & x<0\\ 1, & x>0\end{cases}$$
at $a=0$ we have $\lim_{x\to0^-}f(x) = -1$ and $\lim_{x\to0^+}f(x) = 1$; both exist but differ, so $\lim_{x\to0}f(x)$ does not exist (the graph has a jump of size $2$).

$$\boxed{\text{False: the two one-sided limits must exist \emph{and} be equal.}}$$

---

**20.** If $\lim_{x\to a^{+}}f(x)=+\infty$, then $f(a)$ is undefined.

**Solution.** **False.** A statement about the limiting behaviour as $x\to a^{+}$ constrains only values $f(x)$ with $x>a$, never the single value at $a$. For example
$$f(x)=\frac{1}{x^{2}}\ \ (x\neq0),\qquad f(0)=0$$
satisfies $\lim_{x\to0^{+}}f(x) = +\infty$, yet $f(0)=0$ is perfectly well defined.

$$\boxed{\text{False: } f(a) \text{ may still be defined.}}$$

---

**27.** Find the equation of the tangent line to the graph $y=x^{2}$ at the point $(-1,1)$.

**Solution.** The slope of the tangent at $x=-1$ is the derivative there: $y' = 2x$, so $m = 2(-1) = -2$. With the point-slope form through $(-1,1)$:
$$y - 1 = -2\bigl(x - (-1)\bigr) = -2(x+1) \;\Longrightarrow\; y = -2x - 2 + 1 = -2x - 1.$$
Check: the line passes through $(-1, 1)$ since $-2(-1)-1 = 1$, and its slope $-2$ equals $y'(-1)$.

$$\boxed{y = -2x - 1.}$$

---

### 1.5 CONTINUITY

1-4 Let $f$ be the function whose graph is shown. On which of the following intervals, if any, is $f$ continuous?
(a) $[1, 3]$
(b) $(1, 3)$
(c) $[1, 2]$
(d) $(1, 2)$
(e) $[2, 3]$
(f) $(2, 3)$
For each interval on which $f$ is not continuous, indicate which conditions for the continuity of $f$ do not hold.

**1.** The graph is the one in the first figure ($1\le x\le 3$).

![alt text](1_5_1.png)

**Solution.** Read off the graph: $f(x)=1$ for $1\le x<2$, with a filled dot at $(1,1)$ and an open circle at $(2,1)$; and $f(x)=2$ for $2\le x\le3$, with filled dots at both $(2,2)$ and $(3,2)$. Hence $f(1)=1$, $f(2)=2$, $f(3)=2$.

At an interior point continuity needs $\lim_{x\to c}f(x)=f(c)$; at the left endpoint $1$ of an interval it needs $\lim_{x\to1^{+}}f(x)=f(1)$; at the right endpoint $3$ it needs $\lim_{x\to3^{-}}f(x)=f(3)$. The only problem is $x=2$, where
$$\lim_{x\to2^{-}}f(x)=1,\qquad \lim_{x\to2^{+}}f(x)=2,\qquad f(2)=2.$$
The left-hand limit differs from the value (and the two-sided limit does not exist), so $f$ is not continuous at $2$; every other point of $[1,3]$ is fine.

- (a) $[1,3]$: **not** continuous (fails at $x=2$).
- (b) $(1,3)$: **not** continuous (fails at $x=2$).
- (c) $[1,2]$: **not** continuous — at the right endpoint $2$, $\lim_{x\to2^{-}}f(x)=1\neq2=f(2)$.
- (d) $(1,2)$: **continuous** (there $f\equiv1$).
- (e) $[2,3]$: **continuous** — at $2$ the relevant one-sided limit is $\lim_{x\to2^{+}}f(x)=2=f(2)$, and $f\equiv2$ on the rest.
- (f) $(2,3)$: **continuous** (there $f\equiv2$).

$$\boxed{\text{Continuous on (d) } (1,2),\ \text{(e) } [2,3],\ \text{(f) } (2,3);\ \text{not on (a), (b), (c): the left limit at } 2 \text{ misses } f(2).}$$

---

**2.** The graph is the one in the second figure.

![alt text](1_5_2.png)

**Solution.** The curve rises continuously from a filled dot at $x=1$ to a filled dot at $x=3$. At $x=2$ the curve itself has an open circle, and a detached filled dot marks a lower value, so
$$\lim_{x\to2}f(x)=(\text{height of the hole}),\qquad f(2)=(\text{height of the dot})<\lim_{x\to2}f(x).$$
Thus the limit at $2$ exists but does not equal the value: the discontinuity at $x=2$ is removable (a hole), and it is the only one.

- (a) $[1,3]$: **not** continuous (fails at $x=2$).
- (b) $(1,3)$: **not** continuous (fails at $x=2$).
- (c) $[1,2]$: **not** continuous — at $x=2$ the limit exists but is not $f(2)$.
- (d) $(1,2)$: **continuous** (the curve is unbroken there).
- (e) $[2,3]$: **not** continuous — again $f(2)$ is not the limit.
- (f) $(2,3)$: **continuous** (the curve is unbroken there).

$$\boxed{\text{Continuous only on (d) } (1,2) \text{ and (f) } (2,3);\ \text{at } x=2 \text{ the limit exists but } \neq f(2).}$$

---

**3.** The graph is the one in the third figure.

![alt text](1_5_3.png)

**Solution.** The graph is a single unbroken U-shaped curve, drawn between the dashed lines $x=1$ and $x=3$; its ends lie on those lines, so $f$ is defined on the whole closed interval $[1,3]$ and is continuous at every point of it. The dashed lines only mark the ends of the pictured domain, not breaks in the curve: at $x=1$ the right-hand limit equals $f(1)$, at $x=3$ the left-hand limit equals $f(3)$, and at interior points the two-sided limit equals the value.

$$\boxed{\text{Continuous on all six intervals: (a) } [1,3],\ \text{(b) } (1,3),\ \text{(c) } [1,2],\ \text{(d) } (1,2),\ \text{(e) } [2,3],\ \text{(f) } (2,3).}$$

---

**4.** The graph is the one in the fourth figure.

![alt text](1_5_4.png)

**Solution.** The graph is a V: it starts at the filled dot $(1,2)$, descends to the vertex $(2,0)$ on the $x$-axis, and rises again to an open circle at $x=3$. Hence $f(1)=2$, $f(2)=0$, and $f$ has no value at $3$ (the open circle means $f(3)$ is undefined). On $(1,3)$ the graph is unbroken, so $f$ is continuous there.

- (a) $[1,3]$: **not** continuous — $f(3)$ is undefined, so the condition "$f(3)$ exists and equals $\lim_{x\to3^{-}}f(x)$" fails.
- (b) $(1,3)$: **continuous**.
- (c) $[1,2]$: **continuous** — at $x=1$, $\lim_{x\to1^{+}}f(x)=2=f(1)$; at $x=2$, both one-sided limits are $0=f(2)$.
- (d) $(1,2)$: **continuous**.
- (e) $[2,3]$: **not** continuous — $f(3)$ is undefined.
- (f) $(2,3)$: **continuous**.

$$\boxed{\text{Continuous on (b), (c), (d), (f)};\ \text{not on (a) and (e), since } f(3) \text{ is undefined.}}$$

---

**5.** Consider the functions $f(x)=\begin{cases}1, & x\neq 4 \\ -1, & x=4\end{cases}$ and $g(x)=\begin{cases}4x-10, & x\neq 4 \\ -6, & x=4\end{cases}$. In each part, is the given function continuous at $x=4$?

a. $f(x)$
b. $g(x)$
c. $-g(x)$
d. $|f(x)|$
e. $f(x)g(x)$
f. $g(f(x))$
g. $g(x)-6f(x)$

**Solution.** Both functions have a hole at $x=4$ that is filled in with a different value, so we compare the limit at $4$ with the value at $4$. Note $\lim_{x\to4}4x-10 = 6$, while $g(4) = -6$ and $f(4) = -1$.

a. For $x\neq4$, $f(x)=1$, so $\lim_{x\to4}f(x)=1$, but $f(4)=-1$. Limit $\neq$ value $\Rightarrow$ **not continuous**.

b. For $x\neq4$, $g(x)=4x-10 \to 6$, but $g(4)=-6$. **Not continuous**.

c. $\lim_{x\to4}(-g(x)) = -6$, while $-g(4) = -(-6) = 6$. **Not continuous**.

d. $|f(x)| = |1| = 1$ for $x\neq4$ and $|f(4)| = |-1| = 1$. The function equals the constant $1$ everywhere, so the limit is $1$ and equals the value. **Continuous.**

e. For $x\neq4$, $f(x)g(x) = 1\cdot(4x-10) \to 6$; at $x=4$, $f(4)g(4) = (-1)(-6) = 6$. Equal $\Rightarrow$ **continuous**.

f. For $x\neq4$, $f(x)=1\neq4$, so $g(f(x)) = g(1) = 4(1)-10 = -6$, hence the limit at $4$ is $-6$. At $x=4$, $f(4) = -1 \neq 4$, so $g(f(4)) = g(-1) = 4(-1)-10 = -14$. Limit $\neq$ value $\Rightarrow$ **not continuous**.

g. For $x\neq4$, $g(x)-6f(x) = (4x-10) - 6 = 4x - 16 \to 0$; at $x=4$, $g(4)-6f(4) = -6 - 6(-1) = 0$. Equal $\Rightarrow$ **continuous**.

$$\boxed{\text{(a) no, (b) no, (c) no, (d) yes, (e) yes, (f) no, (g) yes.}}$$

---

11-22 Find values of $x$, if any, at which $f$ is not continuous.

**11.** $f(x)=5x^{4}-3x+7$

**Solution.** $f$ is a polynomial. Polynomials are continuous at every real number (sums and products of the continuous functions $x\mapsto x$ and $x\mapsto$ constant).

$$\boxed{f \text{ is continuous for all } x\in\mathbb{R};\ \text{no points of discontinuity.}}$$

---

**12.** $f(x)=\sqrt[3]{x-8}$

**Solution.** The cube root is defined for every real number and is continuous on $\mathbb{R}$; the inner function $x-8$ is continuous, so the composition is continuous everywhere.

$$\boxed{f \text{ is continuous for all } x\in\mathbb{R};\ \text{no points of discontinuity.}}$$

---

**13.** $f(x)=\dfrac{x+2}{x^{2}+4}$

**Solution.** A quotient of polynomials is continuous wherever the denominator is nonzero. Here $x^{2}+4\ge 4>0$ for all real $x$, so the denominator never vanishes.

$$\boxed{f \text{ is continuous for all } x\in\mathbb{R};\ \text{no points of discontinuity.}}$$

---

**14.** $f(x)=\dfrac{x+2}{x^{2}-4}$

**Solution.** $x^{2}-4 = (x-2)(x+2)$ vanishes at $x=2$ and $x=-2$; a rational function is continuous everywhere else. (The factor $x+2$ cancels, so $f(x) = 1/(x-2)$ for $x\neq-2$: at $x=-2$ there is a removable hole with limit $-\tfrac14$, while at $x=2$ the graph has a vertical asymptote.)

$$\boxed{f \text{ is not continuous at } x = -2 \text{ and } x = 2.}$$

---

**15.** $f(x)=\dfrac{x}{2x^{2}+x}$

**Solution.** $2x^{2}+x = x(2x+1)$ vanishes at $x=0$ and $x=-\tfrac12$. Elsewhere $f$ is a quotient of polynomials with nonzero denominator, hence continuous. (For $x\neq0$, $f(x) = 1/(2x+1)$: the discontinuity at $0$ is removable, with limit $1$; the one at $-\tfrac12$ is a vertical asymptote.)

$$\boxed{f \text{ is not continuous at } x = 0 \text{ and } x = -\tfrac12.}$$

---

**16.** $f(x)=\dfrac{2x+1}{4x^{2}+4x+5}$

**Solution.** The discriminant of $4x^{2}+4x+5$ is $4^{2}-4\cdot4\cdot5 = 16-80 = -64<0$, so the denominator has no real zeros (indeed $4x^{2}+4x+5 = (2x+1)^2+4 \ge 4$). A rational function is continuous wherever its denominator is nonzero.

$$\boxed{f \text{ is continuous for all } x\in\mathbb{R};\ \text{no points of discontinuity.}}$$

---

**17.** $f(x)=\dfrac{3}{x}+\dfrac{x-1}{x^{2}-1}$

**Solution.** The first term is undefined at $x=0$; the second has denominator $x^{2}-1 = (x-1)(x+1)$, zero at $x=1$ and $x=-1$. So the only candidates are $x = -1, 0, 1$, and at every other point $f$ is a sum of continuous quotients. (At $x=1$ the factor $x-1$ cancels: $f(x) = \tfrac3x + \tfrac{1}{x+1}$ for $x\neq\pm1$, so $x=1$ is a removable hole with limit $\tfrac32$.)

$$\boxed{f \text{ is not continuous at } x = -1,\ x = 0,\ x = 1.}$$

---

**18.** $f(x)=\dfrac{5}{x}+\dfrac{2x}{x+4}$

**Solution.** The denominators are $x$ and $x+4$, which vanish at $x=0$ and $x=-4$ respectively; away from those two points $f$ is a sum of continuous functions.

$$\boxed{f \text{ is not continuous at } x = -4 \text{ and } x = 0.}$$

---

**19.** $f(x)=\dfrac{x^{2}+6x+9}{|x|+3}$

**Solution.** The numerator is a polynomial and the denominator is $|x|+3\ge 3>0$ for every real $x$; $|x|$ is continuous, so the quotient is continuous everywhere.

$$\boxed{f \text{ is continuous for all } x\in\mathbb{R};\ \text{no points of discontinuity.}}$$

---

**20.** $f(x)=\left|4-\dfrac{8}{x^{4}+x}\right|$

**Solution.** The absolute value of a continuous function is continuous, so we only need where the inner expression fails: $x^{4}+x = x(x^{3}+1) = x(x+1)(x^{2}-x+1)$ vanishes at $x=0$ and at $x=-1$ (the quadratic factor $x^{2}-x+1$ has discriminant $-3<0$). At both points the term $8/(x^4+x)$ blows up, and the absolute value does not repair an infinite discontinuity.

$$\boxed{f \text{ is not continuous at } x = -1 \text{ and } x = 0.}$$

---

**21.** $f(x)=\begin{cases}2x+3, & x\le 4 \\ 7+\dfrac{16}{x}, & x>4\end{cases}$

**Solution.** Each piece is continuous on its own interval (a polynomial; and a rational function with denominator nonzero for $x>4$). Only $x=4$ needs checking:
$$\lim_{x\to4^{-}}f(x) = 2(4)+3 = 11,\qquad \lim_{x\to4^{+}}f(x) = 7+\frac{16}{4} = 7+4 = 11,\qquad f(4) = 11.$$
The one-sided limits agree with each other and with the value, so $f$ is continuous at $4$.

$$\boxed{f \text{ is continuous for all } x\in\mathbb{R};\ \text{no points of discontinuity.}}$$

---

**22.** $f(x)=\begin{cases}\dfrac{3}{x-1}, & x\neq 1 \\ 3, & x=1\end{cases}$

**Solution.** For $x\neq1$ the function is a rational function with nonzero denominator, hence continuous. At $x=1$,
$$\lim_{x\to1^{-}}\frac{3}{x-1} = -\infty,\qquad \lim_{x\to1^{+}}\frac{3}{x-1} = +\infty,$$
so the limit does not exist (infinite discontinuity); in particular it cannot equal $f(1)=3$.

$$\boxed{f \text{ is not continuous at } x = 1.}$$

---

23-28 True-False Determine whether the statement is true or false. Explain your answer.

**23.** If $f(x)$ is continuous at $x=c$, then so is $|f(x)|$.

**Solution.** **True.** If $f$ is continuous at $c$, then $\lim_{x\to c}f(x) = f(c)$, and the absolute value is continuous, so by the composition rule
$$\lim_{x\to c}|f(x)| = \bigl|\lim_{x\to c}f(x)\bigr| = |f(c)|.$$
(Concretely, $\bigl||f(x)|-|f(c)|\bigr| \le |f(x)-f(c)|$, so the same $\delta$ works.) Equivalently $|f(x)| = \sqrt{f(x)^2}$ is a composition of continuous functions.

$$\boxed{\text{True.}}$$

---

**24.** If $|f(x)|$ is continuous at $x=c$, then so is $f(x)$.

**Solution.** **False.** Take $f(x) = 1$ for $x\ge0$ and $f(x) = -1$ for $x<0$, with $c=0$. Then $|f(x)| = 1$ is constant, hence continuous at $0$, but $\lim_{x\to0^-}f(x) = -1 \neq 1 = \lim_{x\to0^+}f(x)$, so $f$ is not continuous at $0$. Absolute value destroys the sign information.

$$\boxed{\text{False: } f \text{ may jump between } \pm L.}$$

---

**25.** If $f$ and $g$ are discontinuous at $x=c$, then so is $f+g$.

**Solution.** **False.** Let
$$f(x)=\begin{cases}1, & x\ge 0\\ 0, & x<0\end{cases}\qquad g(x)=\begin{cases}0, & x\ge 0\\ 1, & x<0\end{cases}$$
Both have a jump at $c=0$ (left limit $0$, right limit $1$ for $f$; the reverse for $g$), yet $(f+g)(x) = 1$ for every $x$, which is continuous.

$$\boxed{\text{False: the jumps can cancel.}}$$

---

**26.** If $f$ and $g$ are discontinuous at $x=c$, then so is $fg$.

**Solution.** **False.** With $f,g$ as in Exercise 25, $f(x)g(x) = 0$ for every $x$ (one factor is always $0$), so $fg$ is the zero function, which is continuous at $c=0$ even though both factors are discontinuous there.

$$\boxed{\text{False: the product may be continuous.}}$$

---

**27.** If $\sqrt{f(x)}$ is continuous at $x=c$, then so is $f(x)$.

**Solution.** **True.** Where $\sqrt{f}$ is defined and continuous at $c$, we have $f(x) = \bigl(\sqrt{f(x)}\bigr)^{2}$ near $c$, a product of the continuous function $\sqrt{f}$ with itself. Hence
$$\lim_{x\to c} f(x) = \Bigl(\lim_{x\to c}\sqrt{f(x)}\Bigr)^{2} = \bigl(\sqrt{f(c)}\bigr)^{2} = f(c).$$

$$\boxed{\text{True: } f = (\sqrt{f})^{2}.}$$

---

**28.** If $f(x)$ is continuous at $x=c$, then so is $\sqrt{f(x)}$.

**Solution.** **False.** $\sqrt{f}$ can fail to be defined near $c$. Take $f(x) = x$ (continuous everywhere) and $c=0$: then $\sqrt{f(x)} = \sqrt{x}$ is not defined for $x<0$, so it cannot be continuous at $0$ (continuity at $c$ requires the function to be defined on an interval containing $c$). Even where it is defined, one needs $f(c)>0$ (or $f\equiv 0$ locally); if $f(c)<0$ the square root does not exist at all.

$$\boxed{\text{False: } \sqrt{f} \text{ need not even be defined near } c.}$$

---

**29.** Find a value of the constant $k$, if possible, that will make the function continuous everywhere.

a. $f(x)=\begin{cases}7x-2, & x\le 1 \\ kx^{2}, & x>1\end{cases}$
b. $f(x)=\begin{cases}kx^{2}, & x\le 2 \\ 2x+k, & x>2\end{cases}$

**Solution.** In each case the two pieces are polynomials, hence continuous on their own intervals; continuity at the join requires the one-sided limits to coincide (and, since the join point belongs to the left piece, to equal the value there).

a. At $x=1$:
$$\lim_{x\to1^{-}}f(x) = 7(1)-2 = 5,\qquad \lim_{x\to1^{+}}f(x) = k(1)^{2} = k,\qquad f(1) = 5.$$
Continuity needs $k = 5$.

b. At $x=2$:
$$\lim_{x\to2^{-}}f(x) = k(2)^{2} = 4k,\qquad \lim_{x\to2^{+}}f(x) = 2(2)+k = 4+k,\qquad f(2) = 4k.$$
Continuity needs $4k = 4+k$, i.e. $3k = 4$, so $k = \tfrac43$.

$$\boxed{\text{(a) } k = 5, \qquad \text{(b) } k = \tfrac43.}$$

---

**31.** Find values of the constants $k$ and $m$, if possible, that will make the function $f$ continuous everywhere.
$$f(x)=\begin{cases}x^{2}+5, & x>2 \\ m(x+1)+k, & -1<x\le 2 \\ 2x^{3}+x+7, & x\le -1\end{cases}$$

**Solution.** Each piece is a polynomial, so only the two join points $x=2$ and $x=-1$ matter.

At $x=2$: the middle piece gives $f(2) = m(3)+k = 3m+k$ and $\lim_{x\to2^{-}}f(x) = 3m+k$; the top piece gives $\lim_{x\to2^{+}}f(x) = 2^{2}+5 = 9$. Hence
$$3m + k = 9. \tag{1}$$

At $x=-1$: the bottom piece gives $f(-1) = 2(-1)^{3}+(-1)+7 = -2-1+7 = 4$ and $\lim_{x\to-1^{-}}f(x) = 4$; the middle piece gives $\lim_{x\to-1^{+}}f(x) = m(0)+k = k$. Hence
$$k = 4. \tag{2}$$
Substituting into (1): $3m + 4 = 9 \Rightarrow m = \tfrac53$.

$$\boxed{k = 4,\qquad m = \tfrac53.}$$

---

**32.** On which of the following intervals is $f(x)=\dfrac{1}{\sqrt{x-2}}$ continuous?

a. $[2,+\infty)$
b. $(-\infty,+\infty)$
c. $(2,+\infty)$
d. $[1,2)$

**Solution.** The square root needs $x-2\ge0$, and the quotient needs $\sqrt{x-2}\neq0$, i.e. $x-2>0$. So the domain is $(2,+\infty)$. On that interval $x-2>0$, $\sqrt{x-2}$ is continuous and never zero, so the reciprocal is continuous. Hence $f$ is continuous on $(2,+\infty)$ and on no larger interval:

- (a) fails: $f(2)$ is undefined, so $f$ is not continuous at the endpoint $2$ (and not defined there).
- (b) fails: $f$ is not even defined for $x\le 2$.
- (c) correct.
- (d) fails: no point of $[1,2)$ is in the domain.

$$\boxed{\text{Answer: (c) } (2,+\infty).}$$

---

35-36 Find the values of $x$ (if any) at which $f$ is not continuous, and determine whether each such value is a removable discontinuity.

**35.** a. $f(x)=\dfrac{|x|}{x}$  b. $f(x)=\dfrac{x^{2}+3x}{x+3}$  c. $f(x)=\dfrac{x-2}{|x|-2}$

**Solution.**

a. Undefined at $x=0$ only. For $x>0$, $f(x) = x/x = 1$; for $x<0$, $f(x) = -x/x = -1$. So $\lim_{x\to0^{-}}f(x) = -1$ and $\lim_{x\to0^{+}}f(x) = 1$: the limit does not exist, and no single value could fill the gap. **Not removable** (jump discontinuity).

b. Undefined at $x=-3$ only (the denominator $x+3$). For $x\neq-3$,
$$f(x) = \frac{x(x+3)}{x+3} = x,$$
so $\lim_{x\to-3}f(x) = -3$ exists. **Removable** discontinuity at $x=-3$ (a hole at $(-3,-3)$); defining $f(-3) = -3$ makes $f$ continuous.

c. Undefined where $|x| = 2$, i.e. at $x=2$ and $x=-2$.
- At $x=2$: for $x$ near $2$ we have $x>0$, so $|x| = x$ and $f(x) = \dfrac{x-2}{x-2} = 1$; thus $\lim_{x\to2}f(x) = 1$. **Removable** (hole at $(2,1)$).
- At $x=-2$: for $x$ near $-2$, $|x| = -x$, so $f(x) = \dfrac{x-2}{-x-2} = -\dfrac{x-2}{x+2}$, whose numerator tends to $-4\neq0$ while the denominator tends to $0$: the limit is infinite. **Not removable** (vertical asymptote $x=-2$).

$$\boxed{x=0 \text{ (not removable) in (a)};\ x=-3 \text{ (removable) in (b)};\ x=2 \text{ (removable) and } x=-2 \text{ (not removable) in (c)}.}$$

---

**36.** a. $f(x)=\dfrac{x^{2}-4}{x^{3}-8}$  b. $f(x)=\begin{cases}2x-3, & x\le 2 \\ x^{2}, & x>2\end{cases}$  c. $f(x)=\begin{cases}3x^{2}+5, & x\neq 1 \\ 6, & x=1\end{cases}$

**Solution.**

a. Undefined at $x=2$ only ($x^{3}-8 = (x-2)(x^{2}+2x+4)$, and $x^{2}+2x+4 = (x+1)^{2}+3>0$). Factor and cancel:
$$f(x) = \frac{(x-2)(x+2)}{(x-2)(x^{2}+2x+4)} = \frac{x+2}{x^{2}+2x+4}\quad (x\neq 2),$$
so $\lim_{x\to2}f(x) = \dfrac{4}{4+4+4} = \dfrac{4}{12} = \dfrac13$. **Removable** discontinuity at $x=2$ (hole at $(2,\tfrac13)$).

b. Each piece is a polynomial; only $x=2$ matters. $\lim_{x\to2^{-}}f(x) = 2(2)-3 = 1 = f(2)$, but $\lim_{x\to2^{+}}f(x) = 2^{2} = 4$. The one-sided limits differ, so the discontinuity is a **jump and is not removable**.

c. Each piece is a polynomial; only $x=1$ matters. $\lim_{x\to1}f(x) = 3(1)^{2}+5 = 8$, while $f(1) = 6$. The limit exists but differs from the value, so the discontinuity is **removable** (hole at $(1,8)$, filled by $(1,6)$); redefining $f(1)=8$ makes $f$ continuous.

$$\boxed{\text{(a) } x=2 \text{ removable};\ \text{(b) } x=2 \text{ not removable (jump)};\ \text{(c) } x=1 \text{ removable}.}$$

---

**45.** Show that the equation $x^{3}+x^{2}-2x=1$ has at least one solution in the interval $[-1,1]$.

**Solution.** Rewrite the equation as $p(x) = x^{3}+x^{2}-2x-1 = 0$. The polynomial $p$ is continuous on the closed interval $[-1,1]$. Evaluate at the endpoints:
$$p(-1) = (-1)^{3}+(-1)^{2}-2(-1)-1 = -1+1+2-1 = 1>0,$$
$$p(1) = 1^{3}+1^{2}-2(1)-1 = 1+1-2-1 = -1<0.$$
So $p(-1) = 1 > 0 > -1 = p(1)$: the values at the endpoints have opposite signs. By the Intermediate Value Theorem, for the number $0$ between $p(-1)$ and $p(1)$ there is a $c\in(-1,1)$ with $p(c) = 0$.

$$\boxed{\exists\,c\in(-1,1):\ c^{3}+c^{2}-2c = 1 \quad(\text{by the IVT; here } c\approx -0.445).}$$

---

**48.** Prove: If $p(x)$ is a polynomial of odd degree, then the equation $p(x)=0$ has at least one real solution.

**Solution.** Write $p(x) = a_nx^{n}+a_{n-1}x^{n-1}+\cdots+a_0$ with $n$ odd and $a_n\neq0$. Factor out the leading term:
$$p(x) = x^{n}\Bigl(a_n + \frac{a_{n-1}}{x}+\cdots+\frac{a_0}{x^{n}}\Bigr).$$
As $x\to+\infty$ the bracket tends to $a_n$ and $x^{n}\to+\infty$; as $x\to-\infty$ the bracket still tends to $a_n$ but $x^{n}\to-\infty$ because $n$ is odd. Hence
$$\lim_{x\to+\infty}p(x) = +\infty\cdot\operatorname{sign}(a_n),\qquad \lim_{x\to-\infty}p(x) = -\infty\cdot\operatorname{sign}(a_n),$$
i.e. $p$ takes arbitrarily large values of one sign for large positive $x$ and arbitrarily large values of the opposite sign for large negative $x$. Choose $M>0$ so large that $p(M)$ and $p(-M)$ have opposite signs. Polynomials are continuous on $[-M,M]$, so the Intermediate Value Theorem applied to the number $0$ between $p(-M)$ and $p(M)$ gives a $c\in(-M,M)$ with $p(c) = 0$. Hence $p$ has at least one real root.

$$\boxed{\text{Every real polynomial of odd degree has at least one real zero (IVT + opposite end behaviour).}}$$
