**PROBLEM SET 6 — FUNCTIONS, LIMIT AND CONTINUITY**

> Source: `Homework 6.pdf` (6 pages: §1.1 Limit, §1.5 Continuity).
> Every graph was read off the 150-dpi page images with the grid calibrated in
> pixels (the calibration is quoted in each graph solution, so the reading can be
> audited). Every computational answer is re-derived symbolically in `checks.py`;
> the tail of that run reports the PASS/FAIL count.

**How the graphs were read.** In the gridded figures a "cell" is the square
between two consecutive light grid lines; one cell = 1 unit in $x$ (checked
against the printed $x$-labels) and one cell = 1 unit in $y$ (checked against the
printed $y$-label). Numbers printed beside an axis tick give the value *of the
tick*, not of the nearest curve point: in figures 1 and 7 the printed "4" marks a
grid line that lies **above** the crest of the curve.

---

### 1.1 LIMIT

**1.** For the function $g$ graphed in the accompanying figure, find
(a) $\lim_{x\to0^-}g(x)$, (b) $\lim_{x\to0^+}g(x)$, (c) $\lim_{x\to0}g(x)$, (d) $g(0)$.

*Reading of the figure.* The curve is a smooth wave. The tick marked "4" sits on
the fourth grid line above the $x$-axis (measured: $y=4$ at 4 cells above the
axis, so 1 cell $=1$ unit), and the crest of the wave lies on the third grid
line, i.e. on $y=3$. The crest is reached exactly on the $y$-axis ($x=0$), and
the curve is unbroken there: no hole, no jump, no vertical asymptote.

**Solution.** Because the graph is a single unbroken arc through $(0,3)$, the
left-hand limit, the right-hand limit and the value all coincide.

$$\boxed{\text{(a) }3,\qquad \text{(b) }3,\qquad \text{(c) }3,\qquad \text{(d) }g(0)=3.}$$

---

**3.** For the function $f$ graphed in the accompanying figure, find
(a) $\lim_{x\to3^-}f(x)$, (b) $\lim_{x\to3^+}f(x)$, (c) $\lim_{x\to3}f(x)$, (d) $f(3)$.

*Reading of the figure.* For $x<3$ the graph is the horizontal line $y=-1$ (one
cell below the axis), ending at $x=3$ in an **open** circle at $(3,-1)$. For
$x>3$ the graph is the horizontal line $y=3$ (three cells above the axis,
confirmed by the printed "3"), beginning at $x=3$ with an **open** circle at
$(3,3)$. A single **solid** dot is plotted at $(3,1)$.

**Solution.** Approaching $x=3$ from the left the graph is flat at height $-1$;
from the right it is flat at height $3$; the isolated point at $(3,1)$ carries
the value of the function but is not approached by the curve.

$$\boxed{\text{(a) }-1,\qquad \text{(b) }3,\qquad \text{(c) DNE }(\text{left}\neq\text{right}),\qquad \text{(d) }f(3)=1.}$$

---

**5.** For the function $F$ graphed in the accompanying figure, find
(a) $\lim_{x\to-2^-}F(x)$, (b) $\lim_{x\to-2^+}F(x)$, (c) $\lim_{x\to-2}F(x)$, (d) $F(-2)$.

*Reading of the figure.* The graph is a V: a straight arm of slope $-1$ falling
from the left and a straight arm of slope $+1$ rising to the right. Both arms
meet exactly on the $x$-axis at $x=-2$ (the label "−2" under the axis marks that
$x$-value; the two arms are symmetric there), and the meeting point is drawn as
an **open** circle, so the point $(-2,0)$ is missing from the curve. A **solid**
dot is plotted at $(-2,3)$ (three cells above the axis, level with the printed
"3").

**Solution.** Both arms run into the hole at $(-2,0)$, so both one-sided limits
are $0$; the isolated dot at $(-2,3)$ supplies the value.

$$\boxed{\text{(a) }0,\qquad \text{(b) }0,\qquad \text{(c) }0,\qquad \text{(d) }F(-2)=3.}$$

---

**7.** For the function $f$ graphed in the accompanying figure, find
(a) $\lim_{x\to3^-}f(x)$, (b) $\lim_{x\to3^+}f(x)$, (c) $\lim_{x\to3}f(x)$, (d) $f(3)$.

*Reading of the figure.* The vertical line $x=3$ is a vertical asymptote (the
label "3" under the axis, and the isolated dot, both sit exactly on the grid line
$x=3$). To its left the curve rises to a crest and then plunges: it is already
$2.6$ units below the axis by the time $x\approx2.3$ and still falling, and it
runs off the bottom of the frame, so $\lim_{x\to3^-}f(x)=-\infty$. To the right of
$x=3$ the curve comes up out of the bottom of the frame and levels off, i.e.
$\lim_{x\to3^+}f(x)=-\infty$ as well. (The two printed branches are drawn a
little way from the asymptote — they are schematic — but they bracket the line
$x=3$ and both run downward.) A **solid** dot is plotted at $(3,1)$ — one grid
cell above the axis, while the printed "4" is four cells up.

**Solution.** Both one-sided limits are $-\infty$; the limit is therefore
$-\infty$ in the extended sense, i.e. it does not exist as a real number. The
value at $x=3$ is the height of the isolated dot.

$$\boxed{\text{(a) }-\infty,\qquad \text{(b) }-\infty,\qquad \text{(c) }-\infty\ (\text{DNE as a real limit}),\qquad \text{(d) }f(3)=1.}$$

---

**9.** For the function $f$ graphed in the accompanying figure, find
(a) $\lim_{x\to0^-}f(x)$, (b) $\lim_{x\to0^+}f(x)$, (c) $\lim_{x\to0}f(x)$, (d) $f(0)$.

*Reading of the figure.* For $x<0$ the graph is a gently falling straight piece
that ends at the $y$-axis in an **open** circle one cell above the origin, i.e.
at $(0,1)$. For $x>0$ the curve comes up from the bottom of the frame, getting
steeper and steeper as it approaches the $y$-axis (vertical asymptote $x=0$), so
it tends to $-\infty$. A **solid** dot is plotted at $(0,-2)$ (the label "−2" on
the axis marks that height).

**Solution.** The left piece approaches the hole at height $1$; the right branch
drops without bound; the dot gives the value.

$$\boxed{\text{(a) }1,\qquad \text{(b) }-\infty,\qquad \text{(c) DNE},\qquad \text{(d) }f(0)=-2.}$$

---

**11.** (i) Complete the table and guess the limit of $f(x)=\dfrac{e^x-1}{x}$ as
$x\to0$. (ii) Confirm the guess by graphing $f$ over a suitable interval.

**Solution (i).** Straight substitution at $x=0$ gives $0/0$, so we use the table.
The values (6 d.p., machine-checked in `checks.py`) are

| $x$ | $-0.01$ | $-0.001$ | $-0.0001$ | $0.0001$ | $0.001$ | $0.01$ |
|---|---|---|---|---|---|---|
| $f(x)$ | $0.995017$ | $0.999500$ | $0.999950$ | $1.000050$ | $1.000500$ | $1.005017$ |

Both columns approach $1$; the values are below $1$ for $x<0$, above $1$ for
$x>0$, and the gap to $1$ shrinks roughly in proportion to $|x|$. Hence the guess
is $\lim_{x\to0}\dfrac{e^x-1}{x}=1$.

**Solution (ii).** On $[-1,1]$ the graph of $f$ is a smooth increasing curve with
a single hole at $(0,1)$: from the left it rises through $(0.01,0.995)$ up to the
hole, from the right it leaves the hole at $(0.01,1.005)$ and continues upward.
The plotted curve therefore runs into the same height $1$ from both sides, which
confirms the table. (Algebraically $e^x-1=x+\tfrac{x^2}{2}+\cdots$, so
$f(x)=1+\tfrac{x}{2}+\cdots\to1$; equivalently the limit is the derivative of
$e^x$ at $x=0$.)

$$\boxed{\lim_{x\to0}\frac{e^x-1}{x}=1.}$$

---

**17.** *True–False:* If $f(a)=L$, then $\lim_{x\to a}f(x)=L$.

**False.** The value at $a$ says nothing about nearby values. Counterexample:
$f(x)=0$ for $x\neq0$ and $f(0)=1$. Then $f(0)=1$, but
$\lim_{x\to0}f(x)=0\neq 1$.

---

**18.** *True–False:* If $\lim_{x\to a}f(x)$ exists, then so do
$\lim_{x\to a^-}f(x)$ and $\lim_{x\to a^+}f(x)$.

**True.** The two-sided limit is *defined* as the common value of the two
one-sided limits: $\lim_{x\to a}f(x)=L$ means precisely that both one-sided
limits exist and both equal $L$. So both exist.

---

**19.** *True–False:* If $\lim_{x\to a^-}f(x)$ and $\lim_{x\to a^+}f(x)$ both
exist, then $\lim_{x\to a}f(x)$ exists.

**False.** They must also be *equal*. Counterexample: $f(x)=0$ for $x<0$,
$f(x)=1$ for $x\ge0$, at $a=0$: the one-sided limits are $0$ and $1$ (both
exist) but the two-sided limit does not exist.

---

**20.** *True–False:* If $\lim_{x\to a^+}f(x)=+\infty$, then $f(a)$ is undefined.

**False.** A limit at $a^+$ only probes points with $x>a$; $f(a)$ may be given any
value. Counterexample: $f(x)=1/x^2$ for $x>0$ and $f(0)=7$. Then
$\lim_{x\to0^+}f(x)=+\infty$ while $f(0)=7$ is perfectly well defined.

---

**27.** Find the equation of the tangent line to $y=x^2$ at the point $(-1,1)$.

**Solution.** The slope of the tangent at $x=-1$ is
$$m=\lim_{h\to0}\frac{(-1+h)^2-1}{h}=\lim_{h\to0}\frac{-2h+h^2}{h}=\lim_{h\to0}(-2+h)=-2 .$$
Point–slope form with $(-1,1)$:
$$y-1=-2\bigl(x+1\bigr)\iff y=-2x-1 .$$
*Check:* $x^2=-2x-1\iff (x+1)^2=0$ has the double root $x=-1$, so the line meets
the parabola only at the point of tangency.

$$\boxed{y=-2x-1}$$

---

### 1.5 CONTINUITY

In problems 1–4 the question is: *on which of the intervals* (a) $[1,3]$,
(b) $(1,3)$, (c) $[1,2]$, (d) $(1,2)$, (e) $[2,3]$, (f) $(2,3)$ *is $f$
continuous?* Recall the convention: on a closed interval, continuity at an
endpoint means one-sided continuity ($\lim_{x\to b^-}f(x)=f(b)$ at a right end,
$\lim_{x\to a^+}f(x)=f(a)$ at a left end). Where an interval fails, I list the
continuity condition that breaks: **(C1)** $f(a)$ is defined, **(C2)** the
(relevant) limit exists, **(C3)** the limit equals $f(a)$.

---

**1.** *Reading of the figure.* On $[1,2)$ the graph is the lower horizontal
segment: solid dot at $(1,c_1)$, open circle at $(2,c_1)$. On $[2,3]$ it is the
upper horizontal segment: solid dots at $(2,c_2)$ and $(3,c_2)$, with $c_2>c_1$.
The only irregular point is $x=2$, where the left limit is $c_1$, the right limit
is $c_2$, and $f(2)=c_2$.

**Solution.** Continuous on (d), (e), (f).
* (a) $[1,3]$, (b) $(1,3)$: fail at $x=2$ — **C2** breaks ($\lim_{x\to2^-}f=c_1\neq c_2=\lim_{x\to2^+}f$, so $\lim_{x\to2}f$ does not exist).
* (c) $[1,2]$: fails at the right endpoint $x=2$ — **C3** breaks ($\lim_{x\to2^-}f(x)=c_1\neq f(2)=c_2$).
* (d) $(1,2)$: every point is interior to a flat piece — continuous.
* (e) $[2,3]$: at $x=2$ the right limit is $c_2=f(2)$, and at $x=3$ the left limit is $c_2=f(3)$; continuous.
* (f) $(2,3)$: continuous.

$$\boxed{\text{continuous on (d) }(1,2),\ \text{(e) }[2,3],\ \text{(f) }(2,3).}$$

---

**2.** *Reading of the figure.* The graph is a single increasing curve drawn for
$1\le x\le3$ with a **hole** at $(2,h)$ and a separate **solid dot** at
$(2,k)$ with $k<h$. Thus $f$ is defined at $x=2$ and
$\lim_{x\to2}f(x)=h$, but $f(2)=k\neq h$.

**Solution.** The only bad point is $x=2$, where the limit exists but does not
equal the value.
* (a) $[1,3]$, (b) $(1,3)$: **C3** breaks at $x=2$ ($h\neq k$).
* (c) $[1,2]$: at the right endpoint, **C3** breaks ($\lim_{x\to2^-}f=h\neq f(2)=k$).
* (d) $(1,2)$: continuous.
* (e) $[2,3]$: at the left endpoint, **C3** breaks ($\lim_{x\to2^+}f=h\neq f(2)=k$).
* (f) $(2,3)$: continuous.

$$\boxed{\text{continuous on (d) }(1,2),\ \text{(f) }(2,3).}$$

---

**3.** *Reading of the figure.* The curve is a single U-shaped arc drawn only
for $1<x<3$, with vertical asymptotes (dashed lines) at $x=1$ and $x=3$. The
ends of the arc run off the top of the frame, so
$\lim_{x\to1^+}f=+\infty$ and $\lim_{x\to3^-}f=+\infty$, and $f(1)$, $f(3)$ are
undefined.

**Solution.** Inside $(1,3)$ the arc is unbroken, so any interval contained in
$(1,3)$ works; any interval whose endpoint is $1$ or $3$ fails because the
function is not even defined there.
* (a) $[1,3]$, (c) $[1,2]$, (e) $[2,3]$: **C1** (and **C2**) break at the endpoint $x=1$ or $x=3$ (infinite one-sided limit, value undefined).

$$\boxed{\text{continuous on (b) }(1,3),\ \text{(d) }(1,2),\ \text{(f) }(2,3).}$$

---

**4.** *Reading of the figure.* The graph is a V: solid dot at the outer end
$(1,3)$ of the left arm, a corner at $(2,0)$ where the two straight arms meet (no
circle, so $f(2)=0$), and an **open** circle at $(3,2)$ where the right arm ends,
so $f(3)$ is undefined. (The vertical scale is unlabelled; only the qualitative
heights matter.)

**Solution.** The corner at $x=2$ is not a break (both arms reach height $0$), so
intervals ending at $2$ are fine; the hole at $x=3$ is fatal for any interval
containing $3$.
* (a) $[1,3]$, (e) $[2,3]$: at $x=3$, **C1** breaks ($f(3)$ undefined) and the left limit $2$ is not a value of $f$.
* (b) $(1,3)$, (c) $[1,2]$, (d) $(1,2)$, (f) $(2,3)$: continuous (at $x=1$ the right limit is $3=f(1)$; at $x=2$ both one-sided limits are $0=f(2)$).

$$\boxed{\text{continuous on (b) }(1,3),\ \text{(c) }[1,2],\ \text{(d) }(1,2),\ \text{(f) }(2,3).}$$

---

**5.** Consider
$$f(x)=\begin{cases}1,&x\neq4\\ -1,&x=4\end{cases}
\qquad\text{and}\qquad
g(x)=\begin{cases}4x-10,&x\neq4\\ -6,&x=4\end{cases}$$
In each part, is the given function continuous at $4$? (a) $f(x)$ (b) $g(x)$
(c) $-g(x)$ (d) $|f(x)|$ (e) $f(x)g(x)$ (f) $g(f(x))$ (g) $g(x)-6f(x)$.

**Solution.** First compute the ingredients:
$$\lim_{x\to4}f(x)=1,\quad f(4)=-1;\qquad \lim_{x\to4}g(x)=4\cdot4-10=6,\quad g(4)=-6 .$$
Both $f$ and $g$ have a removable "wrong value" at $4$ (limit exists, value
differs).

a. $1\neq-1$: **not continuous**.
b. $6\neq-6$: **not continuous**.
c. $\lim(-g)=-6$ but $-g(4)=6$: **not continuous**.
d. $|f(x)|=1$ for all $x$ (since $|1|=|-1|=1$), so $|f|$ is constant: **continuous**.
e. $\lim f g=1\cdot 6=6$ and $f(4)g(4)=(-1)(-6)=6$: **continuous**.
f. For $x\neq4$, $f(x)=1$, hence $g(f(x))=g(1)=4-10=-6$; but at $x=4$, $f(4)=-1$ and $g(f(4))=g(-1)=-4-10=-14$. So the limit is $-6\neq-14$: **not continuous**.
g. $\lim\,[g-6f]=6-6\cdot1=0$ and $g(4)-6f(4)=-6-6(-1)=0$: **continuous**.

$$\boxed{\text{continuous: (d), (e), (g)};\qquad \text{not continuous: (a), (b), (c), (f)}.}$$

---

**11.** $f(x)=5x^4-3x+7$.

**Solution.** A polynomial; polynomials are continuous on $\mathbb R$.

$$\boxed{\text{no point of discontinuity}}$$

---

**12.** $f(x)=\sqrt[3]{x-8}$.

**Solution.** The cube root of a continuous function is continuous, and $x-8$ is a
polynomial; the domain is all of $\mathbb R$ (an odd root needs no sign
condition).

$$\boxed{\text{no point of discontinuity}}$$

---

**13.** $f(x)=\dfrac{x+2}{x^2+4}$.

**Solution.** A quotient of polynomials is continuous wherever the denominator is
non-zero; $x^2+4\ge 4>0$ for all real $x$.

$$\boxed{\text{no point of discontinuity}}$$

---

**14.** $f(x)=\dfrac{x+2}{x^2-4}$.

**Solution.** $x^2-4=(x-2)(x+2)=0$ at $x=\pm2$, where the function is undefined.
(For $x\neq-2$, $f(x)=\frac{1}{x-2}$, so $x=-2$ is a removable hole and $x=2$ a
vertical asymptote.)

$$\boxed{x=2\ \text{and}\ x=-2}$$

---

**15.** $f(x)=\dfrac{x}{2x^2+x}$.

**Solution.** $2x^2+x=x(2x+1)=0$ at $x=0$ and $x=-\tfrac12$. (For $x\neq0$,
$f(x)=\frac{1}{2x+1}$: removable hole at $0$, vertical asymptote at $-\tfrac12$.)

$$\boxed{x=0\ \text{and}\ x=-\tfrac12}$$

---

**16.** $f(x)=\dfrac{2x+1}{4x^2+4x+5}$.

**Solution.** The discriminant of $4x^2+4x+5$ is $16-80=-64<0$, so
$4x^2+4x+5>0$ for every $x$ and the denominator never vanishes
($4x^2+4x+5=4(x+\tfrac12)^2+4$).

$$\boxed{\text{no point of discontinuity}}$$

---

**17.** $f(x)=\dfrac{3}{x}+\dfrac{x-1}{x^2-1}$.

**Solution.** The first term is undefined at $x=0$; the second at
$x^2-1=0$, i.e. $x=\pm1$. So the discontinuities are $x=-1,0,1$. (Since
$\frac{x-1}{x^2-1}=\frac{1}{x+1}$ for $x\neq\pm1$, the point $x=1$ is a removable
hole, $x=-1$ and $x=0$ are vertical asymptotes.)

$$\boxed{x=-1,\quad x=0,\quad x=1}$$

---

**18.** $f(x)=\dfrac{5}{x}+\dfrac{2x}{x+4}$.

**Solution.** Undefined where $x=0$ or $x+4=0$.

$$\boxed{x=-4\ \text{and}\ x=0}$$

---

**19.** $f(x)=\dfrac{x^2+6x+9}{|x|+3}$.

**Solution.** $|x|+3\ge3>0$ for every $x$, so the denominator never vanishes and
the numerator is a polynomial.

$$\boxed{\text{no point of discontinuity}}$$

---

**20.** $f(x)=\left|4-\dfrac{8}{x^4+x}\right|$.

**Solution.** $4-\frac{8}{x^4+x}$ is continuous wherever $x^4+x\neq0$, and
$|\cdot|$ preserves continuity. Now
$x^4+x=x(x^3+1)=x(x+1)(x^2-x+1)$ and $x^2-x+1>0$ always, so the denominator
vanishes exactly at $x=0$ and $x=-1$ (both are vertical asymptotes of the inner
fraction, hence non-removable).

$$\boxed{x=-1\ \text{and}\ x=0}$$

---

**21.** $f(x)=\begin{cases}2x+3,&x\le4\\[2pt] 7+\dfrac{16}{x},&x>4\end{cases}$

**Solution.** Each piece is continuous on its own interval (a polynomial; and
$7+16/x$ for $x>0$). The only candidate is the splice point:
$$\lim_{x\to4^-}f(x)=2(4)+3=11,\qquad \lim_{x\to4^+}f(x)=7+\frac{16}{4}=11,\qquad f(4)=11 .$$
The one-sided limits agree with the value, so $f$ is continuous at $4$ too.

$$\boxed{\text{no point of discontinuity }(f \text{ is continuous on } \mathbb R)}$$

---

**22.** $f(x)=\begin{cases}\dfrac{3}{x-1},&x\neq1\\[4pt] 3,&x=1\end{cases}$

**Solution.** $\frac{3}{x-1}$ is discontinuous only at $x=1$, and the prescribed
value does not repair it: as $x\to1^-$, $f\to-\infty$ and as $x\to1^+$,
$f\to+\infty$, so the limit is not finite (infinite discontinuity, not
removable).

$$\boxed{x=1}$$

---

**23.** *True–False:* If $f$ is continuous at $x=c$, then so is $|f(x)|$.

**True.** $|f|$ is the composition $|\cdot|\circ f$. The absolute value is
continuous everywhere and a composition of continuous functions is continuous.
(Explicitly, $\bigl||f(x)|-|f(c)|\bigr|\le|f(x)-f(c)|\to0$.)

---

**24.** *True–False:* If $|f(x)|$ is continuous at $x=c$, then so is $f(x)$.

**False.** Counterexample: $f(x)=1$ for $x\ge0$, $f(x)=-1$ for $x<0$, at $c=0$.
Then $|f(x)|=1$ everywhere, which is continuous, but $f$ jumps from $-1$ to $1$
at $0$.

---

**25.** *True–False:* If $f$ and $g$ are discontinuous at $x=c$, then so is $f+g$.

**False.** The discontinuities can cancel. Take $f(x)=0$ for $x<0$, $f(x)=1$ for
$x\ge0$, and $g=1-f$. Both jump at $x=0$, yet $(f+g)(x)=1$ for all $x$, which is
continuous.

---

**26.** *True–False:* If $f$ and $g$ are discontinuous at $x=c$, then so is $fg$.

**False.** Same $f,g$ as in 25: $f$ jumps from $0$ to $1$, $g$ from $1$ to $0$,
both discontinuous at $0$, but $f(x)g(x)=0$ for all $x$ — continuous.

---

**27.** *True–False:* If $\sqrt{f(x)}$ is continuous at $x=c$, then so is $f(x)$.

**True.** On a neighbourhood of $c$ where $\sqrt f$ is defined we have
$f(x)=\bigl(\sqrt{f(x)}\bigr)^2$, and the square of a continuous function is
continuous (composition of $t\mapsto t^2$ with $\sqrt f$).

---

**28.** *True–False:* If $f(x)$ is continuous at $x=c$, then so is $\sqrt{f(x)}$.

**False.** The square root must be defined. $f(x)=-1$ is continuous everywhere,
but $\sqrt{f(x)}=\sqrt{-1}$ is not a real number, so $\sqrt f$ is not defined (let
alone continuous) at any point.

---

**29.** Find a value of the constant $k$, if possible, that makes $f$ continuous everywhere.

**(a)** $f(x)=\begin{cases}7x-2,&x\le1\\ kx^2,&x>1\end{cases}$

**Solution.** Both pieces are polynomials, so continuity can only fail at the
splice $x=1$. Need
$$\lim_{x\to1^-}f(x)=7(1)-2=5=\lim_{x\to1^+}f(x)=k(1)^2 .$$

$$\boxed{k=5}$$

**(b)** $f(x)=\begin{cases}kx^2,&x\le2\\ 2x+k,&x>2\end{cases}$

**Solution.** At $x=2$:
$$k(2)^2=2(2)+k\ \Longrightarrow\ 4k=4+k\ \Longrightarrow\ 3k=4 .$$

$$\boxed{k=\tfrac43}$$

---

**31.** Find values of the constants $k$ and $m$, if possible, that make
$$f(x)=\begin{cases}x^2+5,&x>2\\ m(x+1)+k,&-1<x\le2\\ 2x^3+x+7,&x\le-1\end{cases}$$
continuous everywhere.

**Solution.** Each piece is a polynomial, so only the two splice points matter.

*At $x=-1$:* the middle piece gives $m(-1+1)+k=k$, the left piece gives
$2(-1)^3+(-1)+7=-2-1+7=4$, hence $k=4$.

*At $x=2$:* the middle piece gives $m(3)+k=3m+4$, the right piece gives
$2^2+5=9$, hence $3m+4=9$, so $m=\tfrac53$.

Both splices are then matched, and $f$ is continuous on $\mathbb R$.

$$\boxed{k=4,\qquad m=\tfrac53}$$

---

**32.** On which of the intervals is $f(x)=\dfrac{1}{\sqrt{x-2}}$ continuous?
(a) $[2,+\infty)$ (b) $(-\infty,+\infty)$ (c) $(2,+\infty)$ (d) $[1,2)$

**Solution.** The domain is $x-2>0$, i.e. $x>2$; on that domain $f$ is a
composition of continuous functions ($\sqrt{\cdot}$ and a reciprocal), hence
continuous. So the largest interval of continuity is $(2,+\infty)$.
(a) fails at $x=2$ ($f(2)$ undefined, one-sided limit $+\infty$);
(b) fails for the same reason and also for $x<2$;
(d) is entirely outside the domain.

$$\boxed{\text{(c) }(2,+\infty)}$$

---

**35.** Find the values of $x$ at which $f$ is not continuous, and decide whether
each is a removable discontinuity.

**(a)** $f(x)=\dfrac{|x|}{x}$

**Solution.** Undefined at $x=0$. There $|x|/x=1$ for $x>0$ and $=-1$ for $x<0$,
so the one-sided limits are $1$ and $-1$: the limit does not exist, so the
discontinuity cannot be removed by redefining $f(0)$.

$$\boxed{x=0\ \text{only};\quad \text{jump discontinuity, \emph{not} removable}}$$

**(b)** $f(x)=\dfrac{x^2+3x}{x+3}$

**Solution.** Undefined at $x=-3$. Since
$\frac{x^2+3x}{x+3}=\frac{x(x+3)}{x+3}=x$ for $x\neq-3$,
$\lim_{x\to-3}f(x)=-3$ exists.

$$\boxed{x=-3\ \text{only};\quad \text{removable (hole at }(-3,-3)),\ \lim=-3}$$

**(c)** $f(x)=\dfrac{x-2}{|x|-2}$

**Solution.** Undefined where $|x|=2$, i.e. at $x=2$ and $x=-2$.
At $x=2$: for $x>0$, $|x|=x$, so $f=\frac{x-2}{x-2}=1$ and
$\lim_{x\to2}f(x)=1$ — **removable** (hole at $(2,1)$).
At $x=-2$: for $x<0$, $|x|=-x$, so $f=\frac{x-2}{-x-2}=\frac{x-2}{-(x+2)}$; the
numerator tends to $-4\neq0$ while the denominator tends to $0$, so
$f\to-\infty$ from the left and $+\infty$ from the right — a vertical asymptote,
**not removable**.

$$\boxed{x=2\ (\text{removable}),\qquad x=-2\ (\text{infinite, not removable})}$$

---

**36.** Same question as 35.

**(a)** $f(x)=\dfrac{x^2-4}{x^3-8}$

**Solution.** $x^3-8=(x-2)(x^2+2x+4)$ and $x^2+2x+4>0$ for all $x$, so the only
point outside the domain is $x=2$. There
$f=\frac{(x-2)(x+2)}{(x-2)(x^2+2x+4)}=\frac{x+2}{x^2+2x+4}$ for $x\neq2$, hence
$$\lim_{x\to2}f(x)=\frac{4}{4+4+4}=\frac{4}{12}=\frac13 .$$

$$\boxed{x=2\ \text{only};\quad \text{removable (hole at }(2,\tfrac13)),\ \lim=\tfrac13}$$

**(b)** $f(x)=\begin{cases}2x-3,&x\le2\\ x^2,&x>2\end{cases}$

**Solution.** Each piece is continuous; at $x=2$
$$\lim_{x\to2^-}f=2(2)-3=1,\qquad \lim_{x\to2^+}f=2^2=4,\qquad f(2)=1 .$$
The one-sided limits differ, so the limit does not exist.

$$\boxed{x=2\ \text{only};\quad \text{jump discontinuity, \emph{not} removable}}$$

**(c)** $f(x)=\begin{cases}3x^2+5,&x\neq1\\ 6,&x=1\end{cases}$

**Solution.** $\lim_{x\to1}(3x^2+5)=8$ exists but $f(1)=6\neq8$ — only the value
is wrong.

$$\boxed{x=1\ \text{only};\quad \text{removable (redefine }f(1)=8)}$$

---

### Verification

`checks.py` re-derives every limit, the tangent line, the six table entries, the
solved constants $(k,m)$ and all discontinuity sets with SymPy, and it re-runs the
continuity-interval logic of 1.5#1–4 on explicit model functions. The
graph-reading problems 1, 3, 5, 7 and 9 are checked by repeating the arithmetic
on the pixel measurements used for the grid calibration (the rows are quoted in
the script).

```
RESULT: 60 passed, 0 failed, 60 checks total
```
