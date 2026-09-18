# 1.1 Excercise

## Problem 07: Do Row Operations and Describe the Solution Set of the System
$$
\begin{bmatrix}
1 & 7 & 3 & -4 \\
0 & 1 & -1 & 3 \\
0 & 0 & 0 & 1 \\
0 & 0 & 1 & -2
\end{bmatrix}
\xrightarrow{R_3 \leftrightarrow R_4}
\begin{bmatrix}
1 & 7 & 3 & -4 \\
0 & 1 & -1 & 3 \\
0 & 0 & 1 & -2 \\
0 & 0 & 0 & 1
\end{bmatrix}
$$

Consider $R_4$ of the reduced matrix, this row is equivalent to the equation:

$$0x_1 + 0x_2 + 0x_3 = 1$$

$\Rightarrow$ The system is inconsistent.

$\Rightarrow$ The solution set: $\emptyset$ (or $\varnothing$)

## Problem 11: Solve the system

$$
\left\{
\begin{array}{rccrl}
     &   & x_2 & + & 4x_3 & = -5 \\
 x_1 & + & 3x_2 & + & 5x_3 & = -2 \\
3x_1 & + & 7x_2 & + & 7x_3 & = 6
\end{array}
\right.
$$

The augmented matrix of the system:

$$
\begin{bmatrix}
0 & 1 & 4 & -5 \\
1 & 3 & 5 & -2 \\
3 & 7 & 7 & 6
\end{bmatrix}

\xrightarrow{r_2 \to 3r_2}

\begin{bmatrix}
0 & 1 & 4 & -5 \\
3 & 9 & 15 & -6 \\
3 & 7 & 7 & 6
\end{bmatrix}

\xrightarrow{r_3 \to r_3 - r_2}

\begin{bmatrix}
0 & 1 & 4 & -5 \\
3 & 9 & 15 & -6 \\
0 & -2 & -8 & 12
\end{bmatrix}
$$
$$
\xrightarrow{r_1 \to 2r_1}

\begin{bmatrix}
0 & 2 & 8 & -10 \\
3 & 9 & 15 & -6 \\
0 & -2 & -8 & 12
\end{bmatrix}

\xrightarrow{r_1 \to r_1 + r_3}

\begin{bmatrix}
0 & 0 & 0 & 2 \\
3 & 9 & 15 & -6 \\
0 & -2 & -8 & 12
\end{bmatrix}
$$ 
Consider $R_1$ of the reduced matrix, this row corresponds to the equation:

$$0x_1 + 0x_2 + 0x_3 = 2$$

$\Rightarrow$ The system is inconsistent.

$\Rightarrow$ The solution set: $\emptyset$

## Problem 19: Determine the value(s) of $h$ to make the system consistent
$$
\begin{bmatrix}
1 & h & 4 \\
3 & 6 & 8 
\end{bmatrix}

\xrightarrow{r_1 \to 3r_1}

\begin{bmatrix}
3 & 3h & 12 \\
3 & 6 & 8 
\end{bmatrix}

\xrightarrow{r_2 \to r_2 - r_1}

\begin{bmatrix}
3 & 3h & 12 \\
0 & 6 - 3h & -4
\end{bmatrix}
$$

Consider $r_2$, this row is equivalent to the equation $(6 - 3h)y = -4$ where y is the variable

$\Rightarrow 6 - 3h \ne 0$ to make the $(6 - 3h)y = -4$ exists $\Rightarrow h \ne 2$

## Excercise 25: Find an equation involving $g, h, k$ to make the matrix consistent

$$
\begin{bmatrix}
1 & -4 & 7 & g\\
0 & 3 & -5 & h\\
-2 & 5 & -9 & k
\end{bmatrix}

\xrightarrow{r_3 \to r_3 + 2r_1}

\begin{bmatrix}
1 & -4 & 7 & g\\
0 & 3 & -5 & h\\
0 & -3 & 6 & k+2g
\end{bmatrix}

\xrightarrow{r_3 \to r_3 + r_2}

\begin{bmatrix}
1 & -4 & 7 & g\\
0 & 3 & -5 & h\\
0 & 0 & 1 & k+2g+h
\end{bmatrix}

\xrightarrow{r_1 \to 3r_1 + 4r_2}

\begin{bmatrix}
3 & 0 & 1 & 3g + 4h\\
0 & 3 & -5 & h\\
0 & 0 & 1 & k+2g+h
\end{bmatrix}
$$

$$
\xrightarrow{r_1 \to r_1 - r_3}

\begin{bmatrix}
3 & 0 & 0 & (3g + 4h) - (k+2g+h)\\
0 & 3 & -5 & h\\
0 & 0 & 1 & k+2g+h
\end{bmatrix}

\xrightarrow{r_2 \to 5r_3 + r_2}

\begin{bmatrix}
3 & 0 & 0 & (3g + 4h) - (k+2g+h)\\
0 & 3 & 0 & h + 5(k+2g+h)\\
0 & 0 & 1 & k+2g+h
\end{bmatrix}

\xrightarrow{shortend}

\begin{bmatrix}
3 & 0 & 0 & g + 3h - k\\
0 & 3 & 0 & 10g + 6h + 5k\\
0 & 0 & 1 & 2g + h + k
\end{bmatrix}
$$
As shown in the system, $\operatorname{rank}(A) = \operatorname{rank}(A|b)$, therefore, the system is consistent with $\forall g, h, k \in \mathbb{R}$.

## Problem 25: Transform the matrix from $A$ to $B$ and vice versa
$$
A = 
\begin{bmatrix}
0 & -2 & 5 \\
1 & 4 & -7 \\
3 & -1 & 6
\end{bmatrix}

\qquad \qquad

B = 
\begin{bmatrix}
1 & 4 & -7 \\
0 & -2 & 5 \\
3 & -1 & 6
\end{bmatrix}
$$

Consider the matrix $A$

$$
A = 
\begin{bmatrix}
0 & -2 & 5 \\
1 & 4 & -7 \\
3 & -1 & 6
\end{bmatrix}

\xrightarrow{r_1 \leftrightarrow r_2}

\begin{bmatrix}
1 & 4 & -7 \\
0 & -2 & 5 \\
3 & -1 & 6
\end{bmatrix}
$$

Consider the matrix $B$

$$
B = 
\begin{bmatrix}
1 & 4 & -7 \\
0 & -2 & 5 \\
3 & -1 & 6
\end{bmatrix}

\xrightarrow{r_1 \leftrightarrow r_2}

\begin{bmatrix}
0 & -2 & 5 \\
1 & 4 & -7 \\
3 & -1 & 6
\end{bmatrix}
$$

# Excercise 1.2
## Problem 7, 11 and 14: Solve the system
### Problem 07

$$
\begin{bmatrix}
1 & 3 & 4 & 7\\
3 & 9 & 7 & 6
\end{bmatrix}

\xrightarrow{r_1 = 3r_1}

\begin{bmatrix}
3 & 9 & 12 & 21\\
3 & 9 & 7 & 6
\end{bmatrix}

\xrightarrow{r_2 = r_2 - r_1}

\begin{bmatrix}
3 & 9 & 12 & 21\\
0 & 0 & -5 & -15
\end{bmatrix}

\xrightarrow{r_2 = \frac{1}{5}r_2}

\begin{bmatrix}
3 & 9 & 12 & 21\\
0 & 0 & 1 & 3
\end{bmatrix}
$$

$$
\xrightarrow{r_2 = 12r_2}

\begin{bmatrix}
3 & 9 & 12 & 21\\
0 & 0 & 12 & 36
\end{bmatrix}

\xrightarrow{r_1 = r_2 - r_1}

\begin{bmatrix}
-3 & -9 & 0 & 15\\
0 & 0 & 12 & 36
\end{bmatrix}

\xrightarrow{r_1 = \frac{1}{3}r_1 \qquad r_2 = \frac{1}{12}r_2}

\begin{bmatrix}
-1 & -3 & 0 & -5\\
0 & 0 & 1 & 3
\end{bmatrix}

\xrightarrow{r_1 = -r_1}

\begin{bmatrix}
1 & 3 & 0 & 5\\
0 & 0 & 1 & 3
\end{bmatrix}
$$

Let's consider $x_1$ as the basic variable, $x_2$ is the free variable, the solution set of the system can be represented in parametric vector form as
$$
\begin{bmatrix} x_1 \\ x_2 \\ x_3 \end{bmatrix} = \begin{bmatrix} 5 \\ 0 \\ 3 \end{bmatrix} + x_2 \begin{bmatrix} -3 \\ 1 \\ 0 \end{bmatrix}, \quad x_2 \in \mathbb{R}
$$

### Problem 11
$$
\begin{bmatrix}
3 & -4 & 2 & 0 \\
-9 & 12 & -6 & 0 \\
-6 & 8 & -4 & 0
\end{bmatrix}

\xrightarrow{r_2 = \frac{-1}{3}r_2 \quad \quad r_3 = \frac{-1}{2}r_3}

\begin{bmatrix}
3 & -4 & 2 & 0 \\
3 & -4 & 2 & 0 \\
3 & -4 & 2 & 0
\end{bmatrix}
$$

As shown, the matrix has the solution set: $\forall x_1, x_2, x_3 \in \mathbb{R}$ and no constraint about dependency

### Problem 14
$$
\begin{bmatrix}
1 & -3 & 0 & -1 & 0 & -2 \\
0 & 1 & 0 & 0 & -4 & 1 \\
0 & 0 & 0 & 1 & 9 & 4 \\
0 & 0 & 0 & 0 & 0 & 0
\end{bmatrix}

\xrightarrow{r_1 = r_1 + r_3}

\begin{bmatrix}
1 & -3 & 0 & 0 & 9 & 2 \\
0 & 1 & 0 & 0 & -4 & 1 \\
0 & 0 & 0 & 1 & 9 & 4 \\
0 & 0 & 0 & 0 & 0 & 0
\end{bmatrix}

\xrightarrow{r_2 = 3r_2}

\begin{bmatrix}
1 & -3 & 0 & 0 & 9 & 2 \\
0 & 3 & 0 & 0 & -12 & 3 \\
0 & 0 & 0 & 1 & 9 & 4 \\
0 & 0 & 0 & 0 & 0 & 0
\end{bmatrix}

\xrightarrow{r_1 = r_1 + r_2}

\begin{bmatrix}
1 & 0 & 0 & 0 & -3 & -1 \\
0 & 3 & 0 & 0 & -12 & 3 \\
0 & 0 & 0 & 1 & 9 & 4 \\
0 & 0 & 0 & 0 & 0 & 0
\end{bmatrix}
$$

For the sake of simplicity, the matrix can be reduced as
- Ignore the last row (r4)
- Ignore the third column (c3)

$$
\begin{bmatrix}
1 & 0 & 0 & -3 & -1 \\
0 & 3 & 0 & -12 & 3 \\
0 & 0 & 1 & 9 & 4 \\
\end{bmatrix}

\xrightarrow{r_1 = 3r_1}

\begin{bmatrix}
3 & 0 & 0 & -9 & -3 \\
0 & 3 & 0 & -12 & 3 \\
0 & 0 & 1 & 9 & 4 \\
\end{bmatrix}

\xrightarrow{r_1 = r_1 + r_3}

\begin{bmatrix}
3 & 0 & 1 & 0 & 1 \\
0 & 3 & 0 & -12 & 3 \\
0 & 0 & 1 & 9 & 4 \\
\end{bmatrix}
$$

<font color="red">Please revisit this problem again #########################</font>

## Problem 15: Is the system consistent? If so, determine whether the solution is unique.

$$
A = \begin{bmatrix}
\blacksquare & * & * & * \\
0 & \blacksquare & * & * \\
0 & 0 & \blacksquare & 0
\end{bmatrix}
\quad \quad \quad
B = \begin{bmatrix}
0 & \blacksquare & * & * & * \\
0 & 0 & \blacksquare & * & * \\
0 & 0 & 0 & 0 & \blacksquare
\end{bmatrix}
$$

**Notation**:
* $\blacksquare$: **Nonzero leading entry (Pivot)**, where $\blacksquare \in \mathbb{R}$ and $\blacksquare \neq 0$.
* $*$: **Any value**, representing a coefficient $c \in \mathbb{R}$.

**Part A**

$$
A = \begin{bmatrix}
\blacksquare & * & * & * \\
0 & \blacksquare & * & * \\
0 & 0 & \blacksquare & 0
\end{bmatrix}
$$

* **Consistency:** Consider matrix $A$. Row 3 has the form $[0 \quad 0 \quad \blacksquare \mid 0]$, which implies $\blacksquare \cdot x_3 = 0 \implies x_3 = 0$. Since there is no row of the form $[0 \quad 0 \quad 0 \mid \blacksquare]$ (which corresponds to $0 = \text{nonzero}$), **the system is consistent**.
* **Uniqueness:** Every column in the coefficient matrix (columns 1 to 3) contains a pivot ($\blacksquare$). Therefore, there are no free variables, and **the system has a unique solution**.

**Part B**

$$
B = \begin{bmatrix}
0 & \blacksquare & * & * & * \\
0 & 0 & \blacksquare & * & * \\
0 & 0 & 0 & 0 & \blacksquare
\end{bmatrix}
$$

* **Consistency:** Consider matrix $B$. Row 3 has the form $[0 \quad 0 \quad 0 \quad 0 \mid \blacksquare]$, which corresponds to the equation: $0x_1 + 0x_2 + 0x_3 + 0x_4 = \blacksquare$
  Since $\blacksquare \neq 0$, this yields $0 = \text{nonzero}$, which is a contradiction. Thus, **the system is inconsistent**.

## Problem 17: Determine the value(s) of $h$ to make the system consistent
$$
\begin{bmatrix}
1 & h & 4 \\
3 & 6 & 8
\end{bmatrix}

\xrightarrow{r_1 \leftarrow 3r_1}

\begin{bmatrix}
3 & 3h & 12 \\
3 & 6 & 8
\end{bmatrix}

\xrightarrow{r_2 \leftarrow r_1 - r_2}

\begin{bmatrix}
3 & 3h & 12 \\
0 & 3h - 6 & 4
\end{bmatrix}
$$

To make the matrix become **consistent**: There is no row has the form $[0 \quad 0 \mid a \in \mathbb{R}, a \ne 0] \Leftrightarrow 3h - 6 \ne 0 \Leftrightarrow h \ne 2$

## Problem 19 and 20: Choose $h$ and $k$ to make the system: (a) no soluton, (b) a unique solution, (c) many solution

### Problem 19
$$
\left\{
\begin{array}{rccrl}
x_1 & + & hx_2 & = 2 \\
4x_1 & + & 8x_2 & = k
\end{array}
\right.

\xrightarrow{transform}

\begin{bmatrix}
1 & h & 2 \\
4 & 8 & k
\end{bmatrix}

\xrightarrow{r_1 = 4r_1}

\begin{bmatrix}
4 & 4h & 8 \\
4 & 8 & k
\end{bmatrix}

\xrightarrow{r_2 = r_1 - r_2}

\begin{bmatrix}
4 & 4h & 8 \\
0 & 4h - 8 & 8 - k
\end{bmatrix}
$$

**(a) No solution**: Has one row has the form $[0 \quad 0 \mid a \in \mathbb{R}, a \ne 0]$

$$
\Leftrightarrow

\left\{
\begin{array}{rccrl}
4h - 8 & = 0 \\
8 - k & \ne 0
\end{array}
\right.

\Leftrightarrow

\left\{
\begin{array}{rccrl}
h & = 2 \\
k & \ne 8
\end{array}
\right.

$$
**(b) Unique solution**: No row has the form $[0 \quad 0 \mid a \in \mathbb{R}, a \ne 0]$ and every column has to have a pivot

$$
\left\{
\begin{array}{rccrl}
x_1 & + & hx_2 & = 2 \\
4x_1 & + & 8x_2 & = k
\end{array}
\right.

\xrightarrow{transform}

\begin{bmatrix}
1 & h & 2 \\
4 & 8 & k
\end{bmatrix}

\xrightarrow{r1 \leftarrow 4r1}

\begin{bmatrix}
4 & 4h & 8 \\
4 & 8 & k
\end{bmatrix}
$$

$$
\xrightarrow{r2 \leftarrow r1- r2}

\begin{bmatrix}
4 & 4h & 8 \\
0 & 4h-8 & 8-k
\end{bmatrix}

\xrightarrow{}

\left\{
\begin{array}{rccrl}
4h & = 0 \\
4h - 8 & = 0 \\
8 - k & \ne 0
\end{array}
\right.

\xrightarrow{}

\left\{
\begin{array}{rccrl}
h = 0 \\
h \ne 2\\
k \ne 8
\end{array}
\right.
$$

**(c) Has many solutions**: 
- There are rows having the form as $[0 \quad 0 \mid 0]$
- The number of rows that DOES NOT HAVE form as $[0 \quad 0 \mid 0]$ smaller than number of variables (2)

$$
\begin{bmatrix}
4 & 4h & 8 \\
0 & 4h - 8 & 8 - k
\end{bmatrix}

\xrightarrow{}

\left\{
\begin{array}{rccrl}
4h & - & 8 & = & 0 \\
4h &  &  & \ne & 0 \\
8 & - & k & = & 0 \\
\end{array}
\right.

\xrightarrow{}

\left\{
\begin{array}{rccrl}
h = 2 \\
h \ne 0 \\
k = 8
\end{array}
\right.
$$

### Problem 20
$$
\left\{
\begin{array}{rccrl}
x_1 & + & 3x_2 & = 2 \\
3x_1 & + & hx_2 & = k
\end{array}
\right.

\xrightarrow{transform}

\begin{bmatrix}
1 & 3 & 2 \\
3 & h & k
\end{bmatrix}

\xrightarrow{r1 \leftarrow 3r1}

\begin{bmatrix}
3 & 9 & 6 \\
3 & h & k
\end{bmatrix}

\xrightarrow{r2 = r2 - r1}

\begin{bmatrix}
3 & 9 & 6 \\
0 & h - 9 & k - 6
\end{bmatrix}
$$

**(a) No solution**: 
Has one row has the form $[0 \quad 0 \mid a \in \mathbb{R}, a \ne 0]$

$$
\begin{bmatrix}
3 & 9 & 6 \\
0 & h - 9 & k - 6
\end{bmatrix}

\xrightarrow{}

\left\{
\begin{array}{rccrl}
h - 9 = 0 \\
k - 6 \ne 0
\end{array}
\right.

\xrightarrow{}

\left\{
\begin{array}{rccrl}
h = 9 \\
k \ne 6
\end{array}
\right.
$$

**(b) Unique solution**: No row has the form $[0 \quad 0 \mid a \in \mathbb{R}, a \ne 0]$ and every column has to have a pivot

$$
\begin{bmatrix}
3 & 9 & 6 \\
3 & h & k
\end{bmatrix}

\xrightarrow{r2 = r2 - r1}

\begin{bmatrix}
3 & 9 & 6 \\
0 & h - 9 & k - 6
\end{bmatrix}

\xrightarrow{r1 = r2 + r1}

\begin{bmatrix}
3 & h & k \\
0 & h - 9 & k - 6
\end{bmatrix}
$$

$$
\xrightarrow{}

\left\{
\begin{array}{rccrl}
h = 0 & (pivot)\\ 
k \ne 0 & (pivot)\\
h - 9 \ne 0 \\
k - 6 \ne 0
\end{array}
\right.

\xrightarrow{}

\left\{
\begin{array}{rccrl}
h = 0 & (pivot)\\ 
k \ne 0 & (pivot)\\
h \ne 9 \\
k \ne 6
\end{array}
\right.
$$

**(c) Has many solutions**: 
- There are rows having the form as $[0 \quad 0 \mid 0]$
- The number of rows that DOES NOT HAVE form as $[0 \quad 0 \mid 0]$ smaller than number of variables (2)

$$
\begin{bmatrix}
3 & 9 & 6 \\
0 & h - 9 & k - 6
\end{bmatrix}

\xrightarrow{}

\left\{
\begin{array}{rccrl}
h - 9 = 0 \\ 
k - 6 = 0
\end{array}
\right.

\xrightarrow{}

\left\{
\begin{array}{rccrl}
h = 9 \\ 
k = 6
\end{array}
\right.
$$

## Problem 23: Suppose a 3 × 5 coefficient matrix for a system has three pivot columns. Is the system consistent? Why or why not?

Assume that the coefficient matrix has the form following:
$$
\begin{bmatrix}
0 & e & e & e & e \\
0 & 0 & e & e & e \\
0 & 0 & 0 & e & e \\
\end{bmatrix}
$$
where $e \in \mathbb{R}$ and $e \ne 0$, and each element $e$ are independent from each other

A system of linear equations is said to be consistent if it has **either one** solution or **infinitely** many solutions => Yes

As shown from the matrix, we have free variables, at column 4 and 5

## Problem 25
Assume that the coefficient matrix has the form following:
$$
\begin{bmatrix}
0 & ... & p & e \\
0 & 0 & p & e\\
... & 0 & ... & e \\
0 & 0 & ... & p
\end{bmatrix}
$$

where $p \in \mathbb{R}$ and $p \ne 0$, $p$ is pivot value, and each element $p$ are independent from each other

## Problem 28
Assume that the coefficient matrix has the form following:
$$
\begin{bmatrix}
0 & ... & p & e \\
0 & 0 & p & e\\
... & 0 & ... & e \\
0 & 0 & ... & p
\end{bmatrix}
$$

where $p \in \mathbb{R}$ and $p \ne 0$, $p$ is pivot value, and each element $p$ are independent from each other

# Excercise 1.3
## Problem 11: Given $a_1, a_2, a_3, b$, check if $b$ is a linear combination of $a_1, a_2, a_3$
$$
a_1 =
\begin{bmatrix}
1 \\
-2 \\
0
\end{bmatrix}

\quad 

a_2 =
\begin{bmatrix}
0 \\
1 \\
2
\end{bmatrix}

\quad 

a_3 =
\begin{bmatrix}
5 \\
-6 \\
8
\end{bmatrix}

\quad 

b =
\begin{bmatrix}
2 \\
-1 \\
6
\end{bmatrix}
$$

To check whether $b$ is a linear of combinations of ${a_1, a_2, a_3}$ or not, we transform all vectors into matrix

$$
\begin{bmatrix}
1 & 0 & 5 & 2 \\
-2 & 1 & -6 & -1 \\
0 & 2 & 8 & 6 
\end{bmatrix}

\xrightarrow{r1 = 2r1}

\begin{bmatrix}
2 & 0 & 10 & 4 \\
-2 & 1 & -6 & -1 \\
0 & 2 & 8 & 6 
\end{bmatrix}

$$
$$
\xrightarrow{r2 = r1 + r2}

\begin{bmatrix}
2 & 0 & 10 & 4 \\
0 & 1 & 4 & 3 \\
0 & 2 & 8 & 6 
\end{bmatrix}

\xrightarrow{r2 = 2r2}

\begin{bmatrix}
2 & 0 & 10 & 4 \\
0 & 2 & 8 & 6 \\
0 & 2 & 8 & 6 
\end{bmatrix}

\xrightarrow{r3 = r2 - r3}

\begin{bmatrix}
2 & 0 & 10 & 4 \\
0 & 2 & 8 & 6 \\
0 & 0 & 0 & 0 
\end{bmatrix}
$$

Solution set: Infinite => $b$ is the linear combination of $a_1, a_2, a_3$

## Problem 13: Is $b$ a linear combination of matrix $A$?

$$
A = \begin{bmatrix}
1 & -4 & 2\\
0 & 3 & 5 \\
-2 & 8 & -4
\end{bmatrix}

\quad \quad \quad
b = \begin{bmatrix}
3 \\
-7 \\
-3
\end{bmatrix}
$$

Let's form an augmented matrix
$$
\begin{bmatrix}
1 & -4 & 2 & 3\\
0 & 3 & 5 & -7\\
-2 & 8 & -4 & -3
\end{bmatrix}

\xrightarrow{r1 = 2r1}

\begin{bmatrix}
2 & -8 & 4 & 6\\
0 & 3 & 5 & -7\\
-2 & 8 & -4 & -3
\end{bmatrix}

\xrightarrow{r1 = r1 + r3}

\begin{bmatrix}
0 & 0 & 0 & 3\\
0 & 3 & 5 & -7\\
-2 & 8 & -4 & -3
\end{bmatrix}
$$

The row $r1$ has the form $[0 \quad 0 \quad 0 \mid a]$ where $a = 3, a \ne 0$ => $b$ cannot be the linear combination of matrix $A$

## Problem 15: List five vectors in $Span(v1, v2)$. For each vector, show the weights on $v1$ and $v2$ used to generate the vector and list the three entries of the vector. Do not make a sketch

$$
v1 = 
\begin{bmatrix}
7\\
1\\
6
\end{bmatrix}

\quad \quad 

v2 = 
\begin{bmatrix}
-5\\
3\\
0
\end{bmatrix}
$$

Let's define $W = \{(0, 0), (0, 1), (1, 0), (1, 1), (0, 10)\}$

For $w1 = (0, 0)$
$$
0
\begin{bmatrix}
7\\
1\\
6
\end{bmatrix}
+
0
\begin{bmatrix}
-5\\
3\\
0
\end{bmatrix}
=
\begin{bmatrix}
0\\
0\\
0
\end{bmatrix}
$$
---
For $w2 = (0, 1)$
$$
0
\begin{bmatrix}
7\\
1\\
6
\end{bmatrix}
+
1
\begin{bmatrix}
-5\\
3\\
0
\end{bmatrix}
=
\begin{bmatrix}
-5\\
3\\
0
\end{bmatrix}
$$

---
For $w3 = (1, 0)$
$$
1
\begin{bmatrix}
7\\
1\\
6
\end{bmatrix}
+
0
\begin{bmatrix}
-5\\
3\\
0
\end{bmatrix}
=
\begin{bmatrix}
7\\
1\\
6
\end{bmatrix}
$$

---
For $w4 = (1, 1)$
$$
\begin{bmatrix}
7\\
1\\
6
\end{bmatrix}

+

\begin{bmatrix}
-5\\
3\\
0
\end{bmatrix}
=
\begin{bmatrix}
2\\
4\\
6
\end{bmatrix}
$$

---
For $w5 = (0, 10)$
$$
0
\begin{bmatrix}
7\\
1\\
6
\end{bmatrix}

+
10
\begin{bmatrix}
-5\\
3\\
0
\end{bmatrix}
=
\begin{bmatrix}
-50\\
30\\
6
\end{bmatrix}
$$

## Problem 17: Let

$$
a_1 = 
\begin{bmatrix}
1\\
4\\
-2
\end{bmatrix}

\quad \quad

a_2 = 
\begin{bmatrix}
-2\\
-3\\
7
\end{bmatrix}

\quad \quad

a_2 = 
\begin{bmatrix}
4\\
1\\
h
\end{bmatrix}
$$

Given $a_1$ and $a_2$, vector $b$ is spanned if $\exist a, b \in mathbb{R}$ that satisfies:

$$
\begin{bmatrix}
1 & -2 & 4\\
4 & -3 & 1\\
-2 & 7 & h
\end{bmatrix}

\xrightarrow{r1 = 2r1}

$$

## Problem 19: Give a geometric description $Span(v_1, v_2)$ for the vectors $v_1$ and $v_2$
$$
v_1 = 
\begin{bmatrix} 
8 \\
2 \\
-6
\end{bmatrix}

\quad \quad

v_2 = 
\begin{bmatrix} 
12 \\
3 \\
-9
\end{bmatrix}
$$

We can see that, there is a weight $w \in \mathbb{R}$ and $w \ne 0$, that $wv_1 = v_2$ ($w = 1.5$)

**Final answer**: $\text{Span}\{\mathbf{v_1}, \mathbf{v_2}\}$ is the line through $\mathbf{v_1}$ (or $\mathbf{v_2}$) and the origin in $\mathbb{R}^3$.

## Problem 22: Construct a 3 × 3 matrix $A$, with nonzero entries, and a vector $b \in \mathbb{R}$ such that $b$ is not in the set spanned by the columns of $A$

Let

$$
A = 
\begin{bmatrix}
1 & 2 & 3 \\
4 & 5 & 6 \\
7 & 8 & 9
\end{bmatrix}

\quad \quad
$$

To make $b$ is not in the set spanned by the columns of $A$:

**Case 01**: $b \in \mathbb{R}^n$ where $n \ne 3$. An example could be $b = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$

**Case 02**: $b \in \mathbb{R}^3$ but $b$ cannot be a linear combination of all columns in $A$. An example could be $b = \begin{bmatrix} 1 \\ 0 \\ 0 \end{bmatrix}$

## Problem 23: True/False statement and Justify

**a.** Another notation for the vector $\begin{bmatrix} -4 \\ 3 \end{bmatrix}$ is $\begin{bmatrix} -4 & 3 \end{bmatrix}$. <span style="color: red; font-weight: bold;">FALSE</span>

  **Explanation:** Because $\begin{bmatrix} -4 \\ 3 \end{bmatrix}$ is a column vector ($2 \times 1$), while $\begin{bmatrix} -4 & 3 \end{bmatrix}$ is a row vector ($1 \times 2$). Another notation for a column vector uses a comma, such as $(-4, 3)$.

**b.** The points in the plane corresponding to $\begin{bmatrix} -2 \\ 5 \end{bmatrix}$ and $\begin{bmatrix} -5 \\ 2 \end{bmatrix}$ lie on a line through the origin. <span style="color: red; font-weight: bold;">FALSE</span>

  **Explanation:** Two vectors lie on the same line through the origin if and only if one is a scalar multiple of the other ($\mathbf{v}_2 = c\mathbf{v}_1$). Here, $\frac{-5}{-2} = 2.5 \neq \frac{2}{5} = 0.4$, so they are not collinear.

**c.** An example of a linear combination of vectors $\mathbf{v}_1$ and $\mathbf{v}_2$ is the vector $\frac{1}{2}\mathbf{v}_1$. <span style="color: green; font-weight: bold;">TRUE</span>

  **Explanation:** A linear combination has the form $c_1\mathbf{v}_1 + c_2\mathbf{v}_2$. Choosing $c_1 = \frac{1}{2}$ and $c_2 = 0$ gives $\frac{1}{2}\mathbf{v}_1 + 0\mathbf{v}_2 = \frac{1}{2}\mathbf{v}_1$.

**d.** The solution set of the linear system whose augmented matrix is $\begin{bmatrix} \mathbf{a}_1 & \mathbf{a}_2 & \mathbf{a}_3 & \mathbf{b} \end{bmatrix}$ is the same as the solution set of the equation $x_1\mathbf{a}_1 + x_2\mathbf{a}_2 + x_3\mathbf{a}_3 = \mathbf{b}$. <span style="color: green; font-weight: bold;">TRUE</span>

  **Explanation:** By definition, the augmented matrix represents the vector equation $x_1\mathbf{a}_1 + x_2\mathbf{a}_2 + x_3\mathbf{a}_3 = \mathbf{b}$, meaning both forms describe the exact same system of equations and have identical solution sets.

**e.** The set $\text{Span}\{\mathbf{u}, \mathbf{v}\}$ is always visualized as a plane through the origin. <span style="color: red; font-weight: bold;">FALSE</span>

  **Explanation:** It is a plane through the origin only if $\mathbf{u}$ and $\mathbf{v}$ are linearly independent (not multiples of each other). If $\mathbf{u}$ and $\mathbf{v}$ are collinear (or if one/both are zero vectors), $\text{Span}\{\mathbf{u}, \mathbf{v}\}$ is a line through the origin or just the origin itself $\{0\}$.

## Problem 25

Let
$$A = \begin{bmatrix} 1 & 0 & -4 \\ 0 & 3 & -2 \\ -2 & 6 & 3 \end{bmatrix}, \quad \mathbf{a}_1 = \begin{bmatrix} 1 \\ 0 \\ -2 \end{bmatrix}, \quad \mathbf{a}_2 = \begin{bmatrix} 0 \\ 3 \\ 6 \end{bmatrix}, \quad \mathbf{a}_3 = \begin{bmatrix} -4 \\ -2 \\ 3 \end{bmatrix}, \quad \mathbf{b} = \begin{bmatrix} 4 \\ 1 \\ -4 \end{bmatrix}$$

and $W = \text{Span}\{\mathbf{a}_1, \mathbf{a}_2, \mathbf{a}_3\}$.

---

### Part a

* **Is $\mathbf{b}$ in $\{\mathbf{a}_1, \mathbf{a}_2, \mathbf{a}_3\}$?**  
  **No.** Comparing $\mathbf{b}$ directly with each vector in the set:
  $$\mathbf{b} = \begin{bmatrix} 4 \\ 1 \\ -4 \end{bmatrix} \neq \mathbf{a}_1, \quad \mathbf{b} \neq \mathbf{a}_2, \quad \mathbf{b} \neq \mathbf{a}_3$$
  Therefore, $\mathbf{b} \notin \{\mathbf{a}_1, \mathbf{a}_2, \mathbf{a}_3\}$.

* **How many vectors are in $\{\mathbf{a}_1, \mathbf{a}_2, \mathbf{a}_3\}$?**  
  There are **$3$ vectors** in the set $\{\mathbf{a}_1, \mathbf{a}_2, \mathbf{a}_3\}$.

---

### Part b

* **Is $\mathbf{b}$ in $W$?**  
  To check if $\mathbf{b} \in W = \text{Span}\{\mathbf{a}_1, \mathbf{a}_2, \mathbf{a}_3\}$, we set up the augmented matrix $[A \mid \mathbf{b}]$ and perform row operations:

  $$\begin{bmatrix} 1 & 0 & -4 & \mid & 4 \\ 0 & 3 & -2 & \mid & 1 \\ -2 & 6 & 3 & \mid & -4 \end{bmatrix}$$

  Apply $R_3 \leftarrow R_3 + 2R_1$:
  $$\begin{bmatrix} 1 & 0 & -4 & \mid & 4 \\ 0 & 3 & -2 & \mid & 1 \\ 0 & 6 & -5 & \mid & 4 \end{bmatrix}$$

  Apply $R_3 \leftarrow R_3 - 2R_2$:
  $$\begin{bmatrix} 1 & 0 & -4 & \mid & 4 \\ 0 & 3 & -2 & \mid & 1 \\ 0 & 0 & -1 & \mid & 2 \end{bmatrix}$$

  The system is **consistent** (there is no row of the form $[0 \; 0 \; 0 \mid c]$ with $c \neq 0$). Thus, a solution exists, which means **$\mathbf{b}$ is in $W$**.

* **How many vectors are in $W$?**  
  There are **infinitely many vectors** in $W$, because $W = \{c_1\mathbf{a}_1 + c_2\mathbf{a}_2 + c_3\mathbf{a}_3 \mid c_1, c_2, c_3 \in \mathbb{R}\}$ and the scalars $c_1, c_2, c_3$ can take any real values.

---

### Part c

* **Show that $\mathbf{a}_1$ is in $W$:**  
  By definition of $W = \text{Span}\{\mathbf{a}_1, \mathbf{a}_2, \mathbf{a}_3\}$, any linear combination of $\mathbf{a}_1, \mathbf{a}_2, \mathbf{a}_3$ belongs to $W$. We can write $\mathbf{a}_1$ as:
  $$\mathbf{a}_1 = 1\mathbf{a}_1 + 0\mathbf{a}_2 + 0\mathbf{a}_3$$

  Since $\mathbf{a}_1$ can be expressed as a linear combination of $\{\mathbf{a}_1, \mathbf{a}_2, \mathbf{a}_3\}$ with coefficients $c_1 = 1, c_2 = 0, c_3 = 0$, **$\mathbf{a}_1$ is in $W$**.

## Problem 33

Let $\mathbf{u} = (u_1, u_2, \dots, u_n)$, $\mathbf{v} = (v_1, v_2, \dots, v_n)$, and $\mathbf{w} = (w_1, w_2, \dots, w_n)$ be vectors in $\mathbb{R}^n$.

---

### Part a: Verify $(\mathbf{u} + \mathbf{v}) + \mathbf{w} = \mathbf{u} + (\mathbf{v} + \mathbf{w})$

* **Left-Hand Side (LHS):**
  $$\mathbf{u} + \mathbf{v} = (u_1 + v_1, u_2 + v_2, \dots, u_n + v_n)$$
  
  $$(\mathbf{u} + \mathbf{v}) + \mathbf{w} = ((u_1 + v_1) + w_1, (u_2 + v_2) + w_2, \dots, (u_n + v_n) + w_n)$$

* **Right-Hand Side (RHS):**
  $$\mathbf{v} + \mathbf{w} = (v_1 + w_1, v_2 + w_2, \dots, v_n + w_n)$$
  
  $$\mathbf{u} + (\mathbf{v} + \mathbf{w}) = (u_1 + (v_1 + w_1), u_2 + (v_2 + w_2), \dots, u_n + (v_n + w_n))$$

Since addition of real numbers is associative, $(u_i + v_i) + w_i = u_i + (v_i + w_i)$ for all $i = 1, 2, \dots, n$.

Therefore, **$\text{LHS} = \text{RHS}$**, which verifies $(\mathbf{u} + \mathbf{v}) + \mathbf{w} = \mathbf{u} + (\mathbf{v} + \mathbf{w})$.

---

### Part b: Verify $c(\mathbf{u} + \mathbf{v}) = c\mathbf{u} + c\mathbf{v}$ for each scalar $c$

* **Left-Hand Side (LHS):**
  $$\mathbf{u} + \mathbf{v} = (u_1 + v_1, u_2 + v_2, \dots, u_n + v_n)$$
  
  $$c(\mathbf{u} + \mathbf{v}) = (c(u_1 + v_1), c(u_2 + v_2), \dots, c(u_n + v_n))$$

* **Right-Hand Side (RHS):**
  $$c\mathbf{u} = (cu_1, cu_2, \dots, cu_n) \quad \text{and} \quad c\mathbf{v} = (cv_1, cv_2, \dots, cv_n)$$
  
  $$c\mathbf{u} + c\mathbf{v} = (cu_1 + cv_1, cu_2 + cv_2, \dots, cu_n + cv_n)$$

Since real numbers satisfy the distributive property, $c(u_i + v_i) = cu_i + cv_i$ for all $i = 1, 2, \dots, n$.

Therefore, **$\text{LHS} = \text{RHS}$**, which verifies $c(\mathbf{u} + \mathbf{v}) = c\mathbf{u} + c\mathbf{v}$.

# Excercises 1.4
## Problem 08

$$
z_1 
\begin{bmatrix}
4 \\
-2
\end{bmatrix} 

+ 

z_2
\begin{bmatrix}
-4 \\
5
\end{bmatrix} 

+

z_3
\begin{bmatrix}
-5 \\
4
\end{bmatrix} 

+

z_4
\begin{bmatrix}
3 \\
0
\end{bmatrix} 

= 

\begin{bmatrix}
4 \\
13
\end{bmatrix}
$$
$$
\xleftrightarrow{}

\begin{bmatrix}
4 & -4 & -5\\
-2 & 5 & 4
\end{bmatrix}

\begin{bmatrix}
z_1 \\
z_2 \\
z_3 \\
z_4
\end{bmatrix}

= 

\begin{bmatrix}
4 \\
13
\end{bmatrix}
$$

## Problem 13 and Problem 17: Let 
$$u = 
\begin{bmatrix} 
0 \\ 4 \\ 4 
\end{bmatrix} 

\quad 

A = 
\begin{bmatrix} 
3 & -5 \\ 
-2 & 6 \\ 
1 & 1 
\end{bmatrix}
$$

### Problem 13
Is $u$ in the plane $\mathbb{R}^3$ spanned by the columns of $A$ (See the figure) Why or why not?

<img src="Problem 13 pic.png" alt="Problem 13 pic" width="500">

If $u \in \mathbb{R}^3$ spanned by columns of $A$ => $u$ is the linear combination of columns of $A$ => The augmented matrix $[A \mid u]$ is consistent

$$
\begin{bmatrix} 
3 & -5 & 0\\ 
-2 & 6 & 4\\ 
1 & 1 & 4
\end{bmatrix}

\xrightarrow{r3 = 2r3}

\begin{bmatrix} 
3 & -5 & 0\\ 
-2 & 6 & 4\\ 
2 & 2 & 8
\end{bmatrix}

\xrightarrow{r3 = r2 + r3}

\begin{bmatrix} 
3 & -5 & 0\\ 
-2 & 6 & 4\\ 
0 & 8 & 12
\end{bmatrix}

\xrightarrow{r2 = 1.5r2}

\begin{bmatrix} 
3 & -5 & 0\\ 
-3 & 9 & 6\\ 
0 & 8 & 12
\end{bmatrix}
$$

$$
\xrightarrow{r2 = r2 + r3}

\begin{bmatrix} 
3 & -5 & 0\\ 
0 & 4 & 6\\ 
0 & 8 & 12
\end{bmatrix}

\xrightarrow{r3 = 2r2 - r3}

\begin{bmatrix} 
3 & -5 & 0\\ 
0 & 4 & 6\\ 
0 & 0 & 0
\end{bmatrix}
$$

=> $\mathbf{u}$ is in the plane spanned by the columns of $A$ because the augmented matrix $[A \mid \mathbf{u}]$ is consistent

### Problem 17
How many rows of $A$ contain a pivot position? Does the equation $Ax = b$ have a solution for each 𝐛 in $\mathbb{R}^4$ ?

The rows that have pivot position is 2. If $b$ is the linear combination of all column vectors of $A$, then yes, for each $b \in \mathbb{R}^4$,  $Ax = b$ has solution

## Question 23

**a. The equation $A\mathbf{x} = \mathbf{b}$ is referred to as a vector equation.** **<font color="red">FALSE</font>**
* **Explanation:** The equation $A\mathbf{x} = \mathbf{b}$ is referred to as a **matrix equation**. A **vector equation** is written in the form $x_1\mathbf{a}_1 + x_2\mathbf{a}_2 + \dots + x_n\mathbf{a}_n = \mathbf{b}$.

---

**b. A vector $\mathbf{b}$ is a linear combination of the columns of a matrix $A$ if and only if the equation $A\mathbf{x} = \mathbf{b}$ has at least one solution.** **<font color="green">TRUE</font>**
* **Explanation:** By definition, the product $A\mathbf{x}$ is a linear combination of the columns of $A$. Therefore, $\mathbf{b}$ is a linear combination of the columns of $A$ if and only if there exists a vector $\mathbf{x}$ such that $A\mathbf{x} = \mathbf{b}$.

---

**c. The equation $A\mathbf{x} = \mathbf{b}$ is consistent if the augmented matrix $[A \quad \mathbf{b}]$ has a pivot position in every row.** **<font color="red">FALSE</font>**
* **Explanation:** The equation $A\mathbf{x} = \mathbf{b}$ is consistent if and only if the augmented matrix $[A \quad \mathbf{b}]$ does **not** have a pivot position in the last column (the column corresponding to $\mathbf{b}$). If $[A \quad \mathbf{b}]$ has a pivot position in every row, the pivot could fall in the $\mathbf{b}$ column, which produces an inconsistent row of the form $[0 \; \dots \; 0 \mid 1]$.

---

**d. The first entry in the product $A\mathbf{x}$ is a sum of products.** **<font color="green">TRUE</font>**
* **Explanation:** By the row-vector rule for computing $A\mathbf{x}$, the first entry in $A\mathbf{x}$ is the dot product of the first row of $A$ and the vector $\mathbf{x}$, which is a sum of products:
  $$ (A\mathbf{x})_1 = a_{11}x_1 + a_{12}x_2 + \dots + a_{1n}x_n $$

---

**e. If the columns of an $m \times n$ matrix $A$ span $\mathbb{R}^m$, then the equation $A\mathbf{x} = \mathbf{b}$ is consistent for each $\mathbf{b}$ in $\mathbb{R}^m$.** **<font color="green">TRUE</font>**
* **Explanation:** Each column of an $m \times n$ matrix $A$ is a vector in $\mathbb{R}^m$. By definition, if the columns of $A$ span $\mathbb{R}^m$, then every vector $\mathbf{b} \in \mathbb{R}^m$ can be written as a linear combination of the columns of $A$. Consequently, $A\mathbf{x} = \mathbf{b}$ is consistent for every $\mathbf{b} \in \mathbb{R}^m$.

---

**f. If $A$ is an $m \times n$ matrix and if the equation $A\mathbf{x} = \mathbf{b}$ is inconsistent for some $\mathbf{b}$ in $\mathbb{R}^m$, then $A$ cannot have a pivot position in every row.** **<font color="green">TRUE</font>**
* **Explanation:** According to Theorem 4 (Lay's Linear Algebra), a matrix $A$ has a pivot position in every row if and only if $A\mathbf{x} = \mathbf{b}$ is consistent for **every** $\mathbf{b} \in \mathbb{R}^m$. Taking the contrapositive of this theorem: if there exists at least one $\mathbf{b} \in \mathbb{R}^m$ for which $A\mathbf{x} = \mathbf{b}$ is inconsistent, then $A$ cannot have a pivot position in every row.

## Problem 25

Note that 

$$
\begin{bmatrix} 4 & -3 & 1 \\ 5 & -2 & 5 \\ -6 & 2 & -3 \end{bmatrix} \begin{bmatrix} -3 \\ -1 \\ 2 \end{bmatrix} = \begin{bmatrix} -7 \\ -3 \\ 10 \end{bmatrix}$$

Use this fact (and no row operations) to find scalars $c_1, c_2, c_3$ such that 

$$
\begin{bmatrix} -7 \\ -3 \\ 10 \end{bmatrix} = c_1 \begin{bmatrix} 4 \\ 5 \\ -6 \end{bmatrix} + c_2 \begin{bmatrix} -3 \\ -2 \\ 2 \end{bmatrix} + c_3 \begin{bmatrix} 1 \\ 5 \\ -3 \end{bmatrix}

$$.


By definition of matrix-vector multiplication $A\mathbf{x}$, if $A = \begin{bmatrix} \mathbf{a}_1 & \mathbf{a}_2 & \mathbf{a}_3 \end{bmatrix}$ and $\mathbf{x} = \begin{bmatrix} x_1 \\ x_2 \\ x_3 \end{bmatrix}$, then:

$$A\mathbf{x} = x_1\mathbf{a}_1 + x_2\mathbf{a}_2 + x_3\mathbf{a}_3$$

Applying this definition to the given matrix equation:

$$\begin{bmatrix} 4 & -3 & 1 \\ 5 & -2 & 5 \\ -6 & 2 & -3 \end{bmatrix} \begin{bmatrix} -3 \\ -1 \\ 2 \end{bmatrix} = -3 \begin{bmatrix} 4 \\ 5 \\ -6 \end{bmatrix} + (-1) \begin{bmatrix} -3 \\ -2 \\ 2 \end{bmatrix} + 2 \begin{bmatrix} 1 \\ 5 \\ -3 \end{bmatrix} = \begin{bmatrix} -7 \\ -3 \\ 10 \end{bmatrix}$$

Comparing this linear combination with the required equation:

$$\begin{bmatrix} -7 \\ -3 \\ 10 \end{bmatrix} = c_1 \begin{bmatrix} 4 \\ 5 \\ -6 \end{bmatrix} + c_2 \begin{bmatrix} -3 \\ -2 \\ 2 \end{bmatrix} + c_3 \begin{bmatrix} 1 \\ 5 \\ -3 \end{bmatrix}$$

We obtain the values for the scalars directly:

* $c_1 = -3$
* $c_2 = -1$
* $c_3 = 2$

## Problem 27
Let $\mathbf{q}_1, \mathbf{q}_2, \mathbf{q}_3$, and $\mathbf{v}$ represent vectors in $\mathbb{R}^5$, and let $x_1, x_2$, and $x_3$ denote scalars. Write the following vector equation as a matrix equation. Identify any symbols you choose to use.

$$x_1 \mathbf{q}_1 + x_2 \mathbf{q}_2 + x_3 \mathbf{q}_3 = \mathbf{v}$$


By the definition of matrix-vector multiplication, a linear combination of vectors can be written as a single matrix-vector product:

$$\begin{bmatrix} \mathbf{q}_1 & \mathbf{q}_2 & \mathbf{q}_3 \end{bmatrix} \begin{bmatrix} x_1 \\ x_2 \\ x_3 \end{bmatrix} = \mathbf{v}$$

Thus, the vector equation can be expressed in the standard matrix form:

$$A\mathbf{x} = \mathbf{v}$$

where:
* $A = \begin{bmatrix} \mathbf{q}_1 & \mathbf{q}_2 & \mathbf{q}_3 \end{bmatrix}$ is a $5 \times 3$ matrix whose columns are the vectors $\mathbf{q}_1, \mathbf{q}_2, \mathbf{q}_3$.
* $\mathbf{x} = \begin{bmatrix} x_1 \\ x_2 \\ x_3 \end{bmatrix}$ is a vector in $\mathbb{R}^3$ formed by the given scalars.
* $\mathbf{v}$ is the target vector in $\mathbb{R}^5$.

## Problem 28

Rewrite the (numerical) matrix equation below in symbolic form as a vector equation, using symbols $\mathbf{v}_1, \mathbf{v}_2, \dots$ for the vectors and $c_1, c_2, \dots$ for scalars. Define what each symbol represents, using the data given in the matrix equation.

$$\begin{bmatrix} -3 & 5 & -4 & 9 & 7 \\ 5 & 8 & 1 & -2 & -4 \end{bmatrix} \begin{bmatrix} -3 \\ 2 \\ 4 \\ -1 \\ 2 \end{bmatrix} = \begin{bmatrix} 8 \\ -1 \end{bmatrix}$$

The symbolic vector equation is:

$$c_1 \mathbf{v}_1 + c_2 \mathbf{v}_2 + c_3 \mathbf{v}_3 + c_4 \mathbf{v}_4 + c_5 \mathbf{v}_5 = \mathbf{b}$$

where:
* Scalars: $c_1 = -3$, $c_2 = 2$, $c_3 = 4$, $c_4 = -1$, $c_5 = 2$
* Vectors: 
  $$\mathbf{v}_1 = \begin{bmatrix} -3 \\ 5 \end{bmatrix}, \mathbf{v}_2 = \begin{bmatrix} 5 \\ 8 \end{bmatrix}, \mathbf{v}_3 = \begin{bmatrix} -4 \\ 1 \end{bmatrix}, \mathbf{v}_4 = \begin{bmatrix} 9 \\ -2 \end{bmatrix}, \mathbf{v}_5 = \begin{bmatrix} 7 \\ -4 \end{bmatrix}, \mathbf{b} = \begin{bmatrix} 8 \\ -1 \end{bmatrix}$$


## Problem 31

Let $A$ be a $3 \times 2$ matrix. Explain why the equation $A\mathbf{x} = \mathbf{b}$ cannot be consistent for all $\mathbf{b}$ in $\mathbb{R}^3$. Generalize your argument to the case of an arbitrary $A$ with more rows than columns.


* **For the $3 \times 2$ matrix $A$:**
  Matrix $A$ has 3 rows and 2 columns, so it can have at most 2 pivot positions (since each column can contain at most one pivot). Because there are 3 rows, at least one row will not contain a pivot position. According to Theorem 4, since $A$ does not have a pivot in every row, the equation $A\mathbf{x} = \mathbf{b}$ cannot be consistent for all $\mathbf{b} \in \mathbb{R}^3$.

* **Generalization ($m \times n$ matrix with $m > n$):**
  If $A$ is an $m \times n$ matrix with more rows than columns ($m > n$), the matrix can have at most $n$ pivot positions. Since $n < m$, $A$ cannot have a pivot position in every row. Therefore, $A\mathbf{x} = \mathbf{b}$ cannot be consistent for all $\mathbf{b} \in \mathbb{R}^m$.

## Problem 32

Could a set of three vectors in $\mathbb{R}^4$ span all of $\mathbb{R}^4$? Explain. What about $n$ vectors in $\mathbb{R}^m$ when $n$ is less than $m$?

* **Three vectors in $\mathbb{R}^4$:**
  **No.** Let $A$ be the $4 \times 3$ matrix formed by these 3 column vectors. Since $A$ has 4 rows and only 3 columns, it can have at most 3 pivot positions. Thus, $A$ cannot have a pivot position in every row. By Theorem 4, the columns of $A$ do not span $\mathbb{R}^4$.

* **Generalization ($n$ vectors in $\mathbb{R}^m$ with $n < m$):**
  **No.** A set of $n$ vectors in $\mathbb{R}^m$ with $n < m$ can never span $\mathbb{R}^m$. The coefficient matrix $A$ formed by these vectors as columns has size $m \times n$. Since $n < m$, $A$ can have at most $n$ pivots, meaning it cannot have a pivot in all $m$ rows. Hence, the vectors cannot span $\mathbb{R}^m$.

# Excercise 1.5
## Problem 7, 8, 10: Describe all solutions of $Ax = 0$ in parametric vector form, where $A$ is row equivalent to the given matrix

### Problem 07

$$
\begin{bmatrix}
1 & 3 & -3 & 7 \\
0 & 1 & -4 & 5
\end{bmatrix}
\xrightarrow{R_1 \to R_1 - 3R_2}
\begin{bmatrix}
1 & 0 & 9 & -8 \\
0 & 1 & -4 & 5
\end{bmatrix}
$$

* The pivots are in column 1 and column 2, so $x_1$ and $x_2$ are **basic variables**.
* Columns 3 and 4 do not contain pivots, so $x_3$ and $x_4$ are **free variables**.

Express the basic variables in terms of the free variables:

$$
\begin{aligned}
x_1 + 9x_3 - 8x_4 = 0 \implies x_1 = -9x_3 + 8x_4 \\
x_2 - 4x_3 + 5x_4 = 0 \implies x_2 = 4x_3 - 5x_4
\end{aligned}
$$

$$
\mathbf{x} = 
\begin{bmatrix}
x_1 \\
x_2 \\
x_3 \\
x_4
\end{bmatrix}
= 
\begin{bmatrix}
-9x_3 + 8x_4 \\
4x_3 - 5x_4 \\
x_3 \\
x_4
\end{bmatrix}
= 
x_3
\begin{bmatrix}
-9 \\
4 \\
1 \\
0
\end{bmatrix}
+ 
x_4
\begin{bmatrix}
8 \\
-5 \\
0 \\
1
\end{bmatrix}
\quad \text{where } x_3, x_4 \in \mathbb{R}
$$

### Problem 08
$$
\begin{bmatrix}
1 & -2 & -9 & 5 \\
0 & 1 & 2 & -6
\end{bmatrix}

\xrightarrow{r1 = r1 + 2r2}

\begin{bmatrix}
1 & 0 & -5 & -7 \\
0 & 1 & 2 & -6
\end{bmatrix}
$$

- The pivots are in column 1 and column 2, so $x_1$ and $x_2$ are **basic variables**.
- Columns 3 and 4 do not contain pivots, so $x_3$ and $x_4$ are **free variables**.

Express the basic variables in terms of the free variables:

$$
\begin{aligned}
x_1 - 5x_3 - 7x_4 = 0 \implies x_1 = 5x_3 + 7x_4 \\
x_2 + 2x_3 - 6x_4 = 0 \implies x_2 = -2x_3 + 6x_4
\end{aligned}
$$

$$
\mathbf{x} = 
\begin{bmatrix}
x_1 \\
x_2 \\
x_3 \\
x_4
\end{bmatrix}

= 

x_3
\begin{bmatrix}
5 \\
-2 \\
1 \\
0
\end{bmatrix}
+ 
x_4
\begin{bmatrix}
7 \\
6 \\
0 \\
1
\end{bmatrix}
\quad \text{where } x_3, x_4 \in \mathbb{R}
$$

### Problem 10

$$
\begin{bmatrix}
1 & 3 & 0 & -4 \\
2 & 6 & 0 & -8
\end{bmatrix}
\xrightarrow{R_2 \to R_2 - 2R_1}
\begin{bmatrix}
1 & 3 & 0 & -4 \\
0 & 0 & 0 & 0
\end{bmatrix}
$$

* The pivot is in column 1, so $x_1$ is the **basic variable**.
* Columns 2, 3, and 4 do not contain pivots, so $x_2, x_3,$ and $x_4$ are **free variables**.

Express the basic variable in terms of the free variables:

$$
x_1 + 3x_2 + 0x_3 - 4x_4 = 0 \implies x_1 = -3x_2 + 4x_4
$$

$$
\mathbf{x} = 
\begin{bmatrix}
x_1 \\
x_2 \\
x_3 \\
x_4
\end{bmatrix}
= 
\begin{bmatrix}
-3x_2 + 4x_4 \\
x_2 \\
x_3 \\
x_4
\end{bmatrix}
= 
x_2
\begin{bmatrix}
-3 \\
1 \\
0 \\
0
\end{bmatrix}
+ 
x_3
\begin{bmatrix}
0 \\
0 \\
1 \\
0
\end{bmatrix}
+ 
x_4
\begin{bmatrix}
4 \\
0 \\
0 \\
1
\end{bmatrix}
\quad \text{where } x_2, x_3, x_4 \in \mathbb{R}
$$

## Problem 13
Suppose the solution set of a certain system of linear equations can be described as 
$$x_1 = 5 + 4x_3, \quad 𝑥_2 = −2 − 7x_3$$
with $x_3$ free. Use vectors to describe this set as a line in $\mathbb{R}^3$

$$
\mathbf{x} = 

\begin{bmatrix}
5 + 4x_3 \\
−2 − 7x_3 \\
x_3
\end{bmatrix}

= 
\begin{bmatrix}
5 \\
−2 \\
0
\end{bmatrix}
+
\begin{bmatrix}
4x_3 \\
−7x_3 \\
x_3
\end{bmatrix}

=
\begin{bmatrix}
5 \\
−2 \\
0
\end{bmatrix}
+
x_3
\begin{bmatrix}
4 \\
−7 \\
1
\end{bmatrix}
$$

## Problem 15

$$
\left\{
\begin{array}{rccrl}
x_1 & + & 3x_2 & + & x_3 & = 1 \\
-4x_1 & - & 9x_2 & + & 2x_3 & = -1 \\
 & & -3x_2 & - & 6x_3 & = -3
\end{array}
\right.

\xrightarrow{}

\begin{bmatrix}
1 & 3 & 1 & 1 \\
-4 & -9 & 2 & -1 \\
0 & -3 & -6 & -3
\end{bmatrix}

\xrightarrow{r_1 = 4r_1}

\begin{bmatrix}
4 & 12 & 4 & 4 \\
-4 & -9 & 2 & -1 \\
0 & -3 & -6 & -3
\end{bmatrix}
$$
$$
\xrightarrow{r_2 = r_1 + r_2}

\begin{bmatrix}
4 & 12 & 4 & 4 \\
0 & 3 & 6 & 3 \\
0 & -3 & -6 & -3
\end{bmatrix}

\xrightarrow{r_3 = r_2 + r_3}

\begin{bmatrix}
4 & 12 & 4 & 4 \\
0 & 3 & 6 & 3 \\
0 & 0 & 0 & 0
\end{bmatrix}

\xrightarrow{r_1 = 0.25r_1, r_2 = \frac{1}{3}r_2}

\begin{bmatrix}
\fcolorbox{black}{white}{\color{black}{$1$}} & 3 & 1 & 1 \\
0 & \fcolorbox{black}{white}{\color{black}{$1$}} & 2 & 1 \\
0 & 0 & 0 & 0
\end{bmatrix}
$$

$$
\left\{
\begin{array}{rccrl}
x_1 + 3x_2 + x_3 = 1 \\
x_2 + 2x_3 = 1
\end{array}
\right.

\xrightarrow{}

\left\{
\begin{array}{rccrl}
x_1 = 1 - 3x_2 - x_3\\
x_2 = 1 - 2x_3
\end{array}
\right.

\xrightarrow{x_2 \leftarrow 1 - 2x_3}

\left\{
\begin{array}{rccrl}
x_1 = 1 - 3(1 - 2x_3) - x_3\\
x_2 = 1 - 2x_3
\end{array}
\right.

\xrightarrow{}

\left\{
\begin{array}{rccrl}
x_1 = -2 + 5x_3\\
x_2 = 1 - 2x_3
\end{array}
\right.
$$

$$
\mathbf{x} =

\begin{bmatrix}
x_1\\
x_2 \\
x_3
\end{bmatrix}

=

\begin{bmatrix}
-2 + 5x_3 \\
1 - 2x_3 \\
x_3
\end{bmatrix}
= 
\begin{bmatrix}
-2 \\
1 \\
0
\end{bmatrix}
+
x_3
\begin{bmatrix}
5 \\
-2 \\
1
\end{bmatrix}
$$

## Problem 18: Describe and compare the solutionn set of

$$
EQ1: x_1 - 3x_2 + 5x_3 = 0 \quad \quad \quad \quad EQ2: x_1 - 3x_2 + 5x_3 = 4
$$

**Describe EQ1**
$$
x_1 - 3x_2 + 5x_3 = 0 

\Leftrightarrow

x_1 = 3x_2 - 5x_3
$$

Let's call $x_2 = t, t \in \mathbb{R}$ and $x_3 = k, k \in \mathbb{R}$

$$
\mathbf{x} = 
\begin{bmatrix}
x_1 \\
x_2 \\
x_3
\end{bmatrix}

= 

\begin{bmatrix}
3t - 5k \\
t \\
k
\end{bmatrix}

= 
t
\begin{bmatrix}
3 \\
1 \\
0
\end{bmatrix}
+
k
\begin{bmatrix}
-5 \\
0 \\
1
\end{bmatrix}
$$

**Describe EQ2**
$$
x_1 - 3x_2 + 5x_3 = 4 

\Leftrightarrow

x_1 = 4 + 3x_2 - 5x_3
$$

Let's call $x_2 = t, t \in \mathbb{R}$ and $x_3 = k, k \in \mathbb{R}$

$$
\mathbf{x} = 
\begin{bmatrix}
x_1 \\
x_2 \\
x_3
\end{bmatrix}

= 

\begin{bmatrix}
4 + 3t - 5k \\
t \\
k
\end{bmatrix}

= 
\begin{bmatrix}
4 \\
0 \\
0
\end{bmatrix}
+
t
\begin{bmatrix}
3 \\
1 \\
0
\end{bmatrix}
+
k
\begin{bmatrix}
-5 \\
0 \\
1
\end{bmatrix}
$$

## Problem 29 - 32: (a) does the equation $A\mathbf{x} = \mathbf{b}$ have a nontrivial solution and (b) does the equation $A\mathbf{x} = \mathbf{b}$ have at least one solution for every possible b?

### Problem 29: A matrix $3 \times 3$ with three pivot positions

The matrix maybe has this form (Note that $e \in \mathbb{R}$ are independent with each others)

$$
\begin{bmatrix}
1 & e & e \\
0 & 1 & e \\
0 & 0 & 1
\end{bmatrix}
$$

**Problem Details:**
- Matrix $A$ has size $3 \times 3$.
- Matrix $A$ has $3$ pivot positions (every row and every column contains a pivot).

#### (a) Does the equation $A\mathbf{x} = \mathbf{0}$ have a nontrivial solution? <font color="red"><b>NO</b></font>

**Explanation:**
Since $A$ is a $3 \times 3$ matrix with $3$ pivot positions, every column of $A$ contains a pivot. This implies that there are **no free variables** in the homogeneous linear system $A\mathbf{x} = \mathbf{0}$. Therefore, $A\mathbf{x} = \mathbf{0}$ has only the trivial solution ($\mathbf{x} = \mathbf{0}$) and does not have any nontrivial solution.

#### (b) Does the equation $A\mathbf{x} = \mathbf{b}$ have at least one solution for every possible $\mathbf{b}$? <font color="green"><b>YES</b></font>

**Explanation:**
Since $A$ has $3$ pivot positions in a $3 \times 3$ matrix, there is a **pivot position in every row**. According to linear algebra principles, when a matrix has a pivot position in every row, its columns span the entire space $\mathbb{R}^3$. Consequently, the equation $A\mathbf{x} = \mathbf{b}$ is consistent and has at least one solution for every vector $\mathbf{b} \in \mathbb{R}^3$.

### Problem 31 Solution

**Problem Details:**
- Matrix $A$ has size $3 \times 2$.
- Matrix $A$ has $2$ pivot positions.

---

#### (a) Does the equation $A\mathbf{x} = \mathbf{0}$ have a nontrivial solution?

**Answer:** **No.**

**Proof / Explanation:**
Since $A$ is a $3 \times 2$ matrix with $2$ pivot positions, both of its $2$ columns contain a pivot position. This means there are **no free variables** in the system $A\mathbf{x} = \mathbf{0}$. Therefore, $A\mathbf{x} = \mathbf{0}$ has only the trivial solution ($\mathbf{x} = \mathbf{0}$) and no nontrivial solutions.

---

#### (b) Does the equation $A\mathbf{x} = \mathbf{b}$ have at least one solution for every possible $\mathbf{b}$?

**Answer:** **No.**

**Proof / Explanation:**
Since $A$ is a $3 \times 2$ matrix, it has $3$ rows but only $2$ pivot positions. Thus, **not every row contains a pivot position** (at least one row is without a pivot). Consequently, the columns of $A$ do not span $\mathbb{R}^3$, so $A\mathbf{x} = \mathbf{b}$ cannot have a solution for every possible $\mathbf{b} \in \mathbb{R}^3$.

---

### Problem 33 Solution

**Problem Details:**
Given $A = \begin{bmatrix} -2 & -6 \\ 7 & 21 \\ -3 & -9 \end{bmatrix}$, find one nontrivial solution of $A\mathbf{x} = \mathbf{0}$ by inspection.

---

**Solution:**

Rewriting $A\mathbf{x} = \mathbf{0}$ as a vector equation:
$$x_1 \begin{bmatrix} -2 \\ 7 \\ -3 \end{bmatrix} + x_2 \begin{bmatrix} -6 \\ 21 \\ -9 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \\ 0 \end{bmatrix}$$

Notice that the second column is exactly $3$ times the first column:
$$\mathbf{a}_2 = 3\mathbf{a}_1 \implies 3\mathbf{a}_1 - 1\mathbf{a}_2 = \mathbf{0}$$

Thus, a nontrivial solution is:
$$\mathbf{x} = \begin{bmatrix} 3 \\ -1 \end{bmatrix}$$
*(Note: Any non-zero scalar multiple like $\begin{bmatrix} -3 \\ 1 \end{bmatrix}$ is also correct).*