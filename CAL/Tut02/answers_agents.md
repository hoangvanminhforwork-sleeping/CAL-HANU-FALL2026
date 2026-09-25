
# 2.1 Matrix Operations

## Problem 11
Let $A = \begin{bmatrix} 2 & -3 \\ -4 & 6 \end{bmatrix}$ and $B = \begin{bmatrix} 8 & 4 \\ 5 & 5 \end{bmatrix}$ and $C = \begin{bmatrix} 5 & -2 \\ 3 & 1 \end{bmatrix}$. Verify that $AB = AC$ and yet $B \ne C$

$$
AB = 
\begin{bmatrix}
2 & -3 \\
-4 & 6
\end{bmatrix}

\cdot

\begin{bmatrix}
8 & 4 \\
5 & 5
\end{bmatrix}

= 

\begin{bmatrix}
1 &-7 \\
-2 & 14
\end{bmatrix}
$$

$$
AC = 
\begin{bmatrix}
2 & -3 \\
-4 & 6
\end{bmatrix}

\cdot

\begin{bmatrix}
5 & -2 \\
3 & 1
\end{bmatrix}

= 

\begin{bmatrix}
1 & -7 \\
-2 & 14
\end{bmatrix}
$$

It is easy to see that $AB = AC$ even $B \ne C$

## Problem 13
Let $A = \begin{bmatrix} 3 & -6 \\ -1 & 2 \end{bmatrix}$. Construct a $2 \times 2$ matrix $B$ such that $AB$ is the zero matrix. Use two different nonzero columns for $B$.

Let's find $A\mathbf{x} = 0 \iff \begin{bmatrix} 3 & -6 \\ -1 & 2 \end{bmatrix} \begin{bmatrix} x_1 \\ x_2 \end{bmatrix} = 0$

$$
\xrightarrow{Ar_1 = -\frac{1}{3}Ar_1}
\begin{bmatrix}
-1 & 2 \\
-1 & 2
\end{bmatrix}
\cdot
\begin{bmatrix}
x_1 \\
x_2
\end{bmatrix}
=
0
\iff

-x_1 + 2x_2 = 0 \iff x_1 = 2x_2
$$

We choose $x_2$ as the basic variable

Therefore $x = x_2 \begin{bmatrix} 2 \\ 1 \end{bmatrix}$

For the first column $c_1$ of the matrix $B$: Let's set $x_2 = 1 \implies Bc_1 = \begin{bmatrix} 2 \\ 1 \end{bmatrix}$

For the first column $c_1$ of the matrix $B$: Let's set $x_2 = 2 \implies Bc_2 = \begin{bmatrix} 4 \\ 2 \end{bmatrix}$

$\iff B = \begin{bmatrix} 2 & 4 \\ 1 & 2 \end{bmatrix}$


## Problem 18
Suppose the first two columns, $\mathbf{b}_1$ and $\mathbf{b}_2$, of $B$ are equal. What can you say about the columns of $AB$ (if $AB$ is defined)? Why?

$B$ may look like this: $B = \begin{bmatrix} \mathbf{b_1} & \mathbf{b_2} & ... \end{bmatrix}$, where $\mathbf{b_1} = \mathbf{b_2}$ ($\mathbf{b_1} = \mathbf{b_2} = \mathbf{b}$)

$AB = A \begin{bmatrix} \mathbf{b_1} & \mathbf{b_2} & ... \end{bmatrix} = \begin{bmatrix} A\mathbf{b} & A\mathbf{b} & ... \end{bmatrix}$

So it is easy to see that two first columns of matrix $AB$ will be equal to each other

## Problem 23
Suppose $CA = I_n$ (the $n \times n$ identity matrix). Show that the equation $A\mathbf{x} = \mathbf{0}$ has only the trivial solution. Explain why $A$ cannot have more columns than rows.

**Only the trivial solution:** Suppose $A\mathbf{x} = \mathbf{0}$. Multiply both sides on the left by $C$:
$$
CA\mathbf{x} = C\mathbf{0} = \mathbf{0}
$$
But $CA = I_n$, so
$$
I_n\mathbf{x} = \mathbf{x} = \mathbf{0}
$$
Hence the only solution of $A\mathbf{x} = \mathbf{0}$ is $\mathbf{x} = \mathbf{0}$, i.e. the trivial solution. $\square$

**Why $A$ cannot have more columns than rows:** Assume $A$ is $m \times n$. Since $CA$ is $n \times n$, $C$ must be $n \times m$, so $A$ has $m$ rows and $n$ columns. If $A$ had more columns than rows ($n > m$), then the homogeneous system $A\mathbf{x} = \mathbf{0}$ would have more unknowns than equations, leaving at least one free variable, and therefore a nontrivial solution would exist. That contradicts what we just proved. Therefore $A$ cannot have more columns than rows.

## Problem 24
Suppose $AD = I_m$ (the $m \times m$ identity matrix). Show that for any $\mathbf{b}$ in $\mathbb{R}^m$, the equation $A\mathbf{x} = \mathbf{b}$ has a solution. [Hint: Think about the equation $AD\mathbf{b} = \mathbf{b}$.] Explain why $A$ cannot have more rows than columns.

**A solution exists for every $\mathbf{b}$:** Pick $\mathbf{x} = D\mathbf{b}$. Then
$$
A\mathbf{x} = A(D\mathbf{b}) = (AD)\mathbf{b} = I_m\mathbf{b} = \mathbf{b}
$$
where we used associativity $A(DB) = (AD)B$ for the product. So $\mathbf{x} = D\mathbf{b}$ is a solution of $A\mathbf{x} = \mathbf{b}$ for every $\mathbf{b} \in \mathbb{R}^m$. $\square$

**Why $A$ cannot have more rows than columns:** Write $A$ as $m \times n$. Having a solution of $A\mathbf{x} = \mathbf{b}$ for every $\mathbf{b} \in \mathbb{R}^m$ means the columns of $A$ span $\mathbb{R}^m$. But $n$ vectors can span $\mathbb{R}^m$ only if $n \ge m$. Hence $A$ cannot have more rows than columns ($m \le n$).

In Exercises 28, view vectors in $\mathbb{R}^n$ as $n \times 1$ matrices. For $\mathbf{u}$ and $\mathbf{v}$ in $\mathbb{R}^n$, the matrix product $\mathbf{u}^T\mathbf{v}$ is a $1 \times 1$ matrix, called the scalar product, or inner product, of $\mathbf{u}$ and $\mathbf{v}$. It is usually written as a single real number without brackets. The matrix product $\mathbf{u}\mathbf{v}^T$ is an $n \times n$ matrix, called the outer product of $\mathbf{u}$ and $\mathbf{v}$. The products $\mathbf{u}^T\mathbf{v}$ and $\mathbf{u}\mathbf{v}^T$ will appear later in the text.

## Problem 28
If $\mathbf{u}$ and $\mathbf{v}$ are in $\mathbb{R}^n$, how are $\mathbf{u}^T\mathbf{v}$ and $\mathbf{v}^T\mathbf{u}$ related? How are $\mathbf{u}\mathbf{v}^T$ and $\mathbf{v}\mathbf{u}^T$ related?

Write $\mathbf{u} = \begin{bmatrix} u_1 \\ \vdots \\ u_n \end{bmatrix}$ and $\mathbf{v} = \begin{bmatrix} v_1 \\ \vdots \\ v_n \end{bmatrix}$.

**Inner products:** Both $\mathbf{u}^T\mathbf{v}$ and $\mathbf{v}^T\mathbf{u}$ are the same scalar:
$$
\mathbf{u}^T\mathbf{v} = \begin{bmatrix} u_1 & \cdots & u_n \end{bmatrix}\begin{bmatrix} v_1 \\ \vdots \\ v_n \end{bmatrix} = u_1v_1 + \cdots + u_nv_n
$$
and
$$
\mathbf{v}^T\mathbf{u} = v_1u_1 + \cdots + v_nu_n = u_1v_1 + \cdots + u_nv_n
$$
so $\mathbf{u}^T\mathbf{v} = \mathbf{v}^T\mathbf{u}$. Since it is a real number, taking its transpose changes nothing: $(\mathbf{u}^T\mathbf{v})^T = \mathbf{v}^T\mathbf{u} = \mathbf{u}^T\mathbf{v}$.

**Outer products:** They are transposes of each other:
$$
\mathbf{u}\mathbf{v}^T = \begin{bmatrix} u_1 \\ \vdots \\ u_n \end{bmatrix}\begin{bmatrix} v_1 & \cdots & v_n \end{bmatrix} = \begin{bmatrix} u_1v_1 & \cdots & u_1v_n \\ \vdots & \ddots & \vdots \\ u_nv_1 & \cdots & u_nv_n \end{bmatrix}
$$
while
$$
\mathbf{v}\mathbf{u}^T = \begin{bmatrix} v_1 \\ \vdots \\ v_n \end{bmatrix}\begin{bmatrix} u_1 & \cdots & u_n \end{bmatrix} = \begin{bmatrix} v_1u_1 & \cdots & v_1u_n \\ \vdots & \ddots & \vdots \\ v_nu_1 & \cdots & v_nu_n \end{bmatrix}
$$
Because $u_iv_j = v_ju_i$ for every $i, j$, the $(i,j)$-entry of $\mathbf{u}\mathbf{v}^T$ equals the $(j,i)$-entry of $\mathbf{v}\mathbf{u}^T$. Hence $(\mathbf{v}\mathbf{u}^T)^T = \mathbf{u}\mathbf{v}^T$, i.e. $\mathbf{u}\mathbf{v}^T$ and $\mathbf{v}\mathbf{u}^T$ are transposes of one another. (In general they are not equal unless $\mathbf{u}$ and $\mathbf{v}$ are proportional.)

## Problem 29
Prove Theorem 2(b) and 2(c). Use the row-column rule. The $(i,j)$-entry in $A(B + C)$ can be written as
$$a_{i1}(b_{1j} + c_{1j}) + \cdots + a_{in}(b_{nj} + c_{nj}) \quad \text{or} \quad \sum_{k=1}^{n} a_{ik}(b_{kj} + c_{kj})$$

**Theorem 2(b): $A(B + C) = AB + AC$ (left distributivity)**

Using the row-column rule, the $(i,j)$-entry of $A(B + C)$ is
$$
\sum_{k=1}^{n} a_{ik}(b_{kj} + c_{kj}) = \sum_{k=1}^{n} (a_{ik}b_{kj} + a_{ik}c_{kj})
= \sum_{k=1}^{n} a_{ik}b_{kj} + \sum_{k=1}^{n} a_{ik}c_{kj}
$$
The first sum is precisely the $(i,j)$-entry of $AB$, and the second sum is precisely the $(i,j)$-entry of $AC$. Since this holds for every $(i,j)$, we get $A(B + C) = AB + AC$. $\square$

**Theorem 2(c): $(B + C)A = BA + CA$ (right distributivity)**

The $(i,j)$-entry of $(B + C)A$ is obtained by multiplying row $i$ of $B + C$ with column $j$ of $A$:
$$
\sum_{k=1}^{n} (b_{ik} + c_{ik})a_{kj} = \sum_{k=1}^{n} b_{ik}a_{kj} + \sum_{k=1}^{n} c_{ik}a_{kj}
$$
The first sum is the $(i,j)$-entry of $BA$, and the second sum is the $(i,j)$-entry of $CA$. Hence $(B + C)A = BA + CA$ for every $(i,j)$, so $(B + C)A = BA + CA$. $\square$

---

# 2.2 The Inverse of a Matrix

## Problem 7

Let $A = \begin{bmatrix} 1 & 2 \\ 5 & 12 \end{bmatrix}$, $\mathbf{b}_1 = \begin{bmatrix} -1 \\ 3 \end{bmatrix}$, $\mathbf{b}_2 = \begin{bmatrix} 1 \\ -5 \end{bmatrix}$, $\mathbf{b}_3 = \begin{bmatrix} 2 \\ 6 \end{bmatrix}$, and $\mathbf{b}_4 = \begin{bmatrix} 3 \\ 5 \end{bmatrix}$.

a. Find $A^{-1}$, and use it to solve the four equations $A\mathbf{x} = \mathbf{b}_1$, $A\mathbf{x} = \mathbf{b}_2$, $A\mathbf{x} = \mathbf{b}_3$, $A\mathbf{x} = \mathbf{b}_4$.

b. The four equations in part (a) can be solved by the same set of row operations, since the coefficient matrix is the same in each case. Solve the four equations in part (a) by row reducing the augmented matrix $\begin{bmatrix} A & \mathbf{b}_1 & \mathbf{b}_2 & \mathbf{b}_3 & \mathbf{b}_4 \end{bmatrix}$.

### Part (a) — Inverse via the $2 \times 2$ formula

For $A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$, $A^{-1} = \frac{1}{ad - bc}\begin{bmatrix} d & -b \\ -c & a \end{bmatrix}$. Here $ad - bc = 1 \cdot 12 - 2 \cdot 5 = 12 - 10 = 2$, so
$$
A^{-1} = \frac{1}{2}\begin{bmatrix} 12 & -2 \\ -5 & 1 \end{bmatrix} = \begin{bmatrix} 6 & -1 \\ -\frac{5}{2} & \frac{1}{2} \end{bmatrix}
$$

Each solution is $\mathbf{x}_i = A^{-1}\mathbf{b}_i$:
$$
\mathbf{x}_1 = \begin{bmatrix} 6 & -1 \\ -\frac{5}{2} & \frac{1}{2} \end{bmatrix}\begin{bmatrix} -1 \\ 3 \end{bmatrix} = \begin{bmatrix} 6(-1) + (-1)(3) \\ -\frac{5}{2}(-1) + \frac{1}{2}(3) \end{bmatrix} = \begin{bmatrix} -9 \\ 4 \end{bmatrix}
$$
$$
\mathbf{x}_2 = \begin{bmatrix} 6 & -1 \\ -\frac{5}{2} & \frac{1}{2} \end{bmatrix}\begin{bmatrix} 1 \\ -5 \end{bmatrix} = \begin{bmatrix} 6(1) + (-1)(-5) \\ -\frac{5}{2}(1) + \frac{1}{2}(-5) \end{bmatrix} = \begin{bmatrix} 11 \\ -5 \end{bmatrix}
$$
$$
\mathbf{x}_3 = \begin{bmatrix} 6 & -1 \\ -\frac{5}{2} & \frac{1}{2} \end{bmatrix}\begin{bmatrix} 2 \\ 6 \end{bmatrix} = \begin{bmatrix} 6(2) + (-1)(6) \\ -\frac{5}{2}(2) + \frac{1}{2}(6) \end{bmatrix} = \begin{bmatrix} 6 \\ -2 \end{bmatrix}
$$
$$
\mathbf{x}_4 = \begin{bmatrix} 6 & -1 \\ -\frac{5}{2} & \frac{1}{2} \end{bmatrix}\begin{bmatrix} 3 \\ 5 \end{bmatrix} = \begin{bmatrix} 6(3) + (-1)(5) \\ -\frac{5}{2}(3) + \frac{1}{2}(5) \end{bmatrix} = \begin{bmatrix} 13 \\ -5 \end{bmatrix}
$$

### Part (b) — Row reducing the combined augmented matrix

$$
\begin{bmatrix} 1 & 2 & -1 & 1 & 2 & 3 \\ 5 & 12 & 3 & -5 & 6 & 5 \end{bmatrix}
\xrightarrow{R_2 = R_2 - 5R_1}
\begin{bmatrix} 1 & 2 & -1 & 1 & 2 & 3 \\ 0 & 2 & 8 & -10 & -4 & -10 \end{bmatrix}
\xrightarrow{R_2 = \frac{1}{2}R_2}
\begin{bmatrix} 1 & 2 & -1 & 1 & 2 & 3 \\ 0 & 1 & 4 & -5 & -2 & -5 \end{bmatrix}
\xrightarrow{R_1 = R_1 - 2R_2}
\begin{bmatrix} 1 & 0 & -9 & 11 & 6 & 13 \\ 0 & 1 & 4 & -5 & -2 & -5 \end{bmatrix}
$$

Reading off the last four columns gives exactly the same solutions as part (a):
$$
\mathbf{x}_1 = \begin{bmatrix} -9 \\ 4 \end{bmatrix}, \quad
\mathbf{x}_2 = \begin{bmatrix} 11 \\ -5 \end{bmatrix}, \quad
\mathbf{x}_3 = \begin{bmatrix} 6 \\ -2 \end{bmatrix}, \quad
\mathbf{x}_4 = \begin{bmatrix} 13 \\ -5 \end{bmatrix}
$$

---

## Problem 11

Let $A$ be an invertible $n \times n$ matrix, and let $B$ be an $n \times p$ matrix. Show that the equation $AX = B$ has a unique solution $A^{-1}B$.

**Existence:** $X = A^{-1}B$ is a solution, because
$$
A(A^{-1}B) = (AA^{-1})B = I_nB = B
$$

**Uniqueness:** Suppose $X$ is any solution of $AX = B$. Multiply both sides on the left by $A^{-1}$:
$$
A^{-1}(AX) = A^{-1}B \implies (A^{-1}A)X = A^{-1}B \implies I_nX = A^{-1}B \implies X = A^{-1}B
$$
So every solution must equal $A^{-1}B$. Hence $AX = B$ has the unique solution $X = A^{-1}B$. $\square$

---

## Problem 12

Explain why the columns of an $n \times n$ matrix $A$ are linearly independent when $A$ is invertible.

If $A$ is invertible, then the equation $A\mathbf{x} = \mathbf{0}$ has only the trivial solution: multiplying by $A^{-1}$ gives $\mathbf{x} = A^{-1}\mathbf{0} = \mathbf{0}$. But the columns of $A$ are linearly independent exactly when the vector equation
$$
x_1\mathbf{a}_1 + x_2\mathbf{a}_2 + \cdots + x_n\mathbf{a}_n = \mathbf{0}
$$
has only the trivial solution $x_1 = \cdots = x_n = 0$. Since $A\mathbf{x} = \mathbf{0}$ has only the trivial solution, the columns of $A$ are linearly independent. $\square$

---

## Problem 23

Suppose $A$ is $n \times n$ and the equation $A\mathbf{x} = \mathbf{0}$ has only the trivial solution. Explain why $A$ has $n$ pivot columns and $A$ is row equivalent to $I_n$. By Theorem 7, this shows that $A$ must be invertible. (This exercise and Exercise 24 will be cited in Section 2.3.)

The equation $A\mathbf{x} = \mathbf{0}$ has only the trivial solution precisely when there are no free variables. A free variable corresponds to a column without a pivot position, so every one of the $n$ columns of $A$ must contain a pivot. Hence $A$ has $n$ pivot columns.

Since $A$ is $n \times n$ and has $n$ pivot columns, its reduced echelon form has a pivot in every row and every column, so it must be the identity matrix $I_n$. Therefore $A$ is row equivalent to $I_n$. By the Invertible Matrix Theorem (Theorem 7), an $n \times n$ matrix that is row equivalent to $I_n$ is invertible. $\square$

---

## Problem 24

Suppose $A$ is $n \times n$ and the equation $A\mathbf{x} = \mathbf{b}$ has a solution for each $\mathbf{b}$ in $\mathbb{R}^n$. Explain why $A$ must be invertible. [Hint: Is $A$ row equivalent to $I_n$?]

Because $A\mathbf{x} = \mathbf{b}$ has a solution for every $\mathbf{b} \in \mathbb{R}^n$, the columns of $A$ span $\mathbb{R}^n$. An $n \times n$ matrix whose columns span $\mathbb{R}^n$ must have a pivot in every row (otherwise some row of the echelon form would be all zeros and the corresponding component of $\mathbf{b}$ could not be produced). With $n$ rows and $n$ columns, a pivot in every row forces a pivot in every column, so $A$ has $n$ pivot columns and is row equivalent to $I_n$. By the Invertible Matrix Theorem, $A$ is invertible. $\square$

---

## Problem 31

Find the inverses of the matrices in Exercises 31, if they exist. Use the algorithm introduced in this section.

$$\begin{bmatrix} 1 & 0 & -2 \\ -3 & 1 & 4 \\ 2 & -3 & 4 \end{bmatrix}$$

Augment $A$ with $I_3$ and row reduce:
$$
\left[\begin{array}{ccc|ccc} 1 & 0 & -2 & 1 & 0 & 0 \\ -3 & 1 & 4 & 0 & 1 & 0 \\ 2 & -3 & 4 & 0 & 0 & 1 \end{array}\right]
\xrightarrow{R_2 = R_2 + 3R_1}
\left[\begin{array}{ccc|ccc} 1 & 0 & -2 & 1 & 0 & 0 \\ 0 & 1 & -2 & 3 & 1 & 0 \\ 2 & -3 & 4 & 0 & 0 & 1 \end{array}\right]
\xrightarrow{R_3 = R_3 - 2R_1}
\left[\begin{array}{ccc|ccc} 1 & 0 & -2 & 1 & 0 & 0 \\ 0 & 1 & -2 & 3 & 1 & 0 \\ 0 & -3 & 8 & -2 & 0 & 1 \end{array}\right]
$$
$$
\xrightarrow{R_3 = R_3 + 3R_2}
\left[\begin{array}{ccc|ccc} 1 & 0 & -2 & 1 & 0 & 0 \\ 0 & 1 & -2 & 3 & 1 & 0 \\ 0 & 0 & 2 & 7 & 3 & 1 \end{array}\right]
\xrightarrow{R_3 = \frac{1}{2}R_3}
\left[\begin{array}{ccc|ccc} 1 & 0 & -2 & 1 & 0 & 0 \\ 0 & 1 & -2 & 3 & 1 & 0 \\ 0 & 0 & 1 & \frac{7}{2} & \frac{3}{2} & \frac{1}{2} \end{array}\right]
\xrightarrow{R_1 = R_1 + 2R_3}
\left[\begin{array}{ccc|ccc} 1 & 0 & 0 & 8 & 3 & 1 \\ 0 & 1 & -2 & 3 & 1 & 0 \\ 0 & 0 & 1 & \frac{7}{2} & \frac{3}{2} & \frac{1}{2} \end{array}\right]
\xrightarrow{R_2 = R_2 + 2R_3}
\left[\begin{array}{ccc|ccc} 1 & 0 & 0 & 8 & 3 & 1 \\ 0 & 1 & 0 & 10 & 4 & 1 \\ 0 & 0 & 1 & \frac{7}{2} & \frac{3}{2} & \frac{1}{2} \end{array}\right]
$$

The left block is $I_3$, so the right block is the inverse:
$$
A^{-1} = \begin{bmatrix} 8 & 3 & 1 \\ 10 & 4 & 1 \\ \frac{7}{2} & \frac{3}{2} & \frac{1}{2} \end{bmatrix}
$$

**Check:** $A A^{-1} = I_3$ (e.g. row 1: $1\cdot 8 + 0\cdot 10 + (-2)\cdot\frac{7}{2} = 8 - 7 = 1$, etc.), so the inverse exists and is correct.

---

## Problem 33

Use the algorithm from this section to find the inverses of $\begin{bmatrix} 1 & 0 & 0 \\ 1 & 1 & 0 \\ 1 & 1 & 1 \end{bmatrix}$ and $\begin{bmatrix} 1 & 0 & 0 & 0 \\ 1 & 1 & 0 & 0 \\ 1 & 1 & 1 & 0 \\ 1 & 1 & 1 & 1 \end{bmatrix}$. Let $A$ be the corresponding $n \times n$ matrix, and let $B$ be its inverse. Guess the form of $B$, and then prove that $AB = I$ and $BA = I$.

**$3 \times 3$ case:**
$$
\left[\begin{array}{ccc|ccc} 1 & 0 & 0 & 1 & 0 & 0 \\ 1 & 1 & 0 & 0 & 1 & 0 \\ 1 & 1 & 1 & 0 & 0 & 1 \end{array}\right]
\xrightarrow{R_2 = R_2 - R_1}
\left[\begin{array}{ccc|ccc} 1 & 0 & 0 & 1 & 0 & 0 \\ 0 & 1 & 0 & -1 & 1 & 0 \\ 1 & 1 & 1 & 0 & 0 & 1 \end{array}\right]
\xrightarrow{R_3 = R_3 - R_1}
\left[\begin{array}{ccc|ccc} 1 & 0 & 0 & 1 & 0 & 0 \\ 0 & 1 & 0 & -1 & 1 & 0 \\ 0 & 1 & 1 & -1 & 0 & 1 \end{array}\right]
\xrightarrow{R_3 = R_3 - R_2}
\left[\begin{array}{ccc|ccc} 1 & 0 & 0 & 1 & 0 & 0 \\ 0 & 1 & 0 & -1 & 1 & 0 \\ 0 & 0 & 1 & 0 & -1 & 1 \end{array}\right]
$$
so
$$
A^{-1} = \begin{bmatrix} 1 & 0 & 0 \\ -1 & 1 & 0 \\ 0 & -1 & 1 \end{bmatrix}
$$

**$4 \times 4$ case:** the same pattern of row operations ($R_k = R_k - R_{k-1}$) gives
$$
A^{-1} = \begin{bmatrix} 1 & 0 & 0 & 0 \\ -1 & 1 & 0 & 0 \\ 0 & -1 & 1 & 0 \\ 0 & 0 & -1 & 1 \end{bmatrix}
$$

**Guessing the form of $B$:** In both cases $B$ has $1$'s on the main diagonal, $-1$'s on the subdiagonal (immediately below the main diagonal), and $0$'s everywhere else:
$$
B_{ij} = \begin{cases} 1 & \text{if } i = j \\ -1 & \text{if } i = j + 1 \\ 0 & \text{otherwise} \end{cases}
$$

**Proof that $AB = I$:** $A$ is lower triangular with $A_{ik} = 1$ for $i \ge k$ and $0$ otherwise. The $(i,j)$-entry of $AB$ is
$$
(AB)_{ij} = \sum_{k=1}^{n} A_{ik}B_{kj} = \sum_{k \le i} B_{kj}
$$
The only nonzero terms of $B_{kj}$ are $k = j$ (value $1$) and $k = j+1$ (value $-1$), so
$$
(AB)_{ij} = [j \le i]\cdot 1 + [j+1 \le i]\cdot(-1)
$$
where $[\cdot]$ is $1$ if the statement is true and $0$ otherwise. If $i = j$: $1 - 0 = 1$. If $i > j$: $1 - 1 = 0$. If $i < j$: $0 - 0 = 0$. Hence $(AB)_{ij} = 1$ when $i = j$ and $0$ otherwise, i.e. $AB = I_n$.

**Proof that $BA = I$:** The $(i,j)$-entry of $BA$ is
$$
(BA)_{ij} = \sum_{k=1}^{n} B_{ik}A_{kj} = \sum_{k \ge j} B_{ik}
$$
The only nonzero terms of $B_{ik}$ are $k = i$ (value $1$) and $k = i-1$ (value $-1$), so
$$
(BA)_{ij} = [i \ge j]\cdot 1 + [i-1 \ge j]\cdot(-1)
$$
If $i = j$: $1 - 0 = 1$. If $i > j$: $1 - 1 = 0$. If $i < j$: $0 - 0 = 0$. Hence $BA = I_n$ as well. $\square$

---

## Problem 35

Let $A = \begin{bmatrix} -2 & -7 & -9 \\ 2 & 5 & 6 \\ 1 & 3 & 4 \end{bmatrix}$. Find the third column of $A^{-1}$ without computing the other columns.

The third column of $A^{-1}$ is the unique solution of $A\mathbf{x} = \mathbf{e}_3 = \begin{bmatrix} 0 \\ 0 \\ 1 \end{bmatrix}$. Row reduce the augmented matrix:
$$
\left[\begin{array}{ccc|c} -2 & -7 & -9 & 0 \\ 2 & 5 & 6 & 0 \\ 1 & 3 & 4 & 1 \end{array}\right]
\xrightarrow{R_1 \leftrightarrow R_3}
\left[\begin{array}{ccc|c} 1 & 3 & 4 & 1 \\ 2 & 5 & 6 & 0 \\ -2 & -7 & -9 & 0 \end{array}\right]
\xrightarrow{R_2 = R_2 - 2R_1}
\left[\begin{array}{ccc|c} 1 & 3 & 4 & 1 \\ 0 & -1 & -2 & -2 \\ -2 & -7 & -9 & 0 \end{array}\right]
\xrightarrow{R_3 = R_3 + 2R_1}
\left[\begin{array}{ccc|c} 1 & 3 & 4 & 1 \\ 0 & -1 & -2 & -2 \\ 0 & -1 & -1 & 2 \end{array}\right]
$$
$$
\xrightarrow{R_2 = -R_2}
\left[\begin{array}{ccc|c} 1 & 3 & 4 & 1 \\ 0 & 1 & 2 & 2 \\ 0 & -1 & -1 & 2 \end{array}\right]
\xrightarrow{R_3 = R_3 + R_2}
\left[\begin{array}{ccc|c} 1 & 3 & 4 & 1 \\ 0 & 1 & 2 & 2 \\ 0 & 0 & 1 & 4 \end{array}\right]
\xrightarrow{R_1 = R_1 - 3R_2}
\left[\begin{array}{ccc|c} 1 & 0 & -2 & -5 \\ 0 & 1 & 2 & 2 \\ 0 & 0 & 1 & 4 \end{array}\right]
\xrightarrow{R_1 = R_1 + 2R_3}
\left[\begin{array}{ccc|c} 1 & 0 & 0 & 3 \\ 0 & 1 & 2 & 2 \\ 0 & 0 & 1 & 4 \end{array}\right]
\xrightarrow{R_2 = R_2 - 2R_3}
\left[\begin{array}{ccc|c} 1 & 0 & 0 & 3 \\ 0 & 1 & 0 & -6 \\ 0 & 0 & 1 & 4 \end{array}\right]
$$

Therefore the third column of $A^{-1}$ is
$$
\mathbf{x} = \begin{bmatrix} 3 \\ -6 \\ 4 \end{bmatrix}
$$

**Check:** $A\mathbf{x} = \begin{bmatrix} -2(3) - 7(-6) - 9(4) \\ 2(3) + 5(-6) + 6(4) \\ 1(3) + 3(-6) + 4(4) \end{bmatrix} = \begin{bmatrix} -6 + 42 - 36 \\ 6 - 30 + 24 \\ 3 - 18 + 16 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \\ 1 \end{bmatrix}$. $\checkmark$

---

## Problem 37

Let $A = \begin{bmatrix} 1 & 2 \\ 1 & 3 \\ 1 & 5 \end{bmatrix}$. Construct a $2 \times 3$ matrix $C$ (by trial and error) using only $1$, $-1$, and $0$ as entries, such that $CA = I_2$. Compute $AC$ and note that $AC \neq I_3$.

We need $C$ ($2 \times 3$) such that $CA = I_2$. Writing $C = \begin{bmatrix} \mathbf{c}_1 & \mathbf{c}_2 & \mathbf{c}_3 \end{bmatrix}$ with columns $\mathbf{c}_i \in \mathbb{R}^2$, the condition $CA = I_2$ means
$$
C\begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix} = \mathbf{c}_1 + \mathbf{c}_2 + \mathbf{c}_3 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}, \qquad
C\begin{bmatrix} 2 \\ 3 \\ 5 \end{bmatrix} = 2\mathbf{c}_1 + 3\mathbf{c}_2 + 5\mathbf{c}_3 = \begin{bmatrix} 0 \\ 1 \end{bmatrix}
$$
From the first equation $\mathbf{c}_3 = \begin{bmatrix} 1 \\ 0 \end{bmatrix} - \mathbf{c}_1 - \mathbf{c}_2$. Substituting into the second:
$$
2\mathbf{c}_1 + 3\mathbf{c}_2 + 5\left(\begin{bmatrix} 1 \\ 0 \end{bmatrix} - \mathbf{c}_1 - \mathbf{c}_2\right) = \begin{bmatrix} 0 \\ 1 \end{bmatrix}
\implies -3\mathbf{c}_1 - 2\mathbf{c}_2 = \begin{bmatrix} -5 \\ 1 \end{bmatrix}
$$
Trying $\mathbf{c}_1 = \begin{bmatrix} 1 \\ -1 \end{bmatrix}$ gives $-3\mathbf{c}_1 = \begin{bmatrix} -3 \\ 3 \end{bmatrix}$, so $-2\mathbf{c}_2 = \begin{bmatrix} -2 \\ -2 \end{bmatrix}$, i.e. $\mathbf{c}_2 = \begin{bmatrix} 1 \\ 1 \end{bmatrix}$. Then $\mathbf{c}_3 = \begin{bmatrix} 1 \\ 0 \end{bmatrix} - \begin{bmatrix} 1 \\ -1 \end{bmatrix} - \begin{bmatrix} 1 \\ 1 \end{bmatrix} = \begin{bmatrix} -1 \\ 0 \end{bmatrix}$. Hence
$$
C = \begin{bmatrix} 1 & 1 & -1 \\ -1 & 1 & 0 \end{bmatrix}
$$

**Check $CA = I_2$:**
$$
CA = \begin{bmatrix} 1 & 1 & -1 \\ -1 & 1 & 0 \end{bmatrix}\begin{bmatrix} 1 & 2 \\ 1 & 3 \\ 1 & 5 \end{bmatrix} = \begin{bmatrix} 1+1-1 & 2+3-5 \\ -1+1+0 & -2+3+0 \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} = I_2 \quad \checkmark
$$

**Compute $AC$:**
$$
AC = \begin{bmatrix} 1 & 2 \\ 1 & 3 \\ 1 & 5 \end{bmatrix}\begin{bmatrix} 1 & 1 & -1 \\ -1 & 1 & 0 \end{bmatrix} = \begin{bmatrix} 1-2 & 1+2 & -1+0 \\ 1-3 & 1+3 & -1+0 \\ 1-5 & 1+5 & -1+0 \end{bmatrix} = \begin{bmatrix} -1 & 3 & -1 \\ -2 & 4 & -1 \\ -4 & 6 & -1 \end{bmatrix}
$$
which is clearly not $I_3$. This shows that $CA = I_2$ does not imply $AC = I_3$; a matrix can have a left inverse without being square/invertible.

---

# 2.3 Characterizations of Invertible Matrices

## Problem 7

Unless otherwise specified, assume that all matrices in these exercises are $n \times n$. Determine which of the matrices in Exercises 7 are invertible. Use as few calculations as possible. Justify your answers.

$$\begin{bmatrix} -1 & -3 & 0 & 1 \\ 3 & 5 & 8 & -3 \\ -2 & -6 & 3 & 2 \\ 0 & -1 & 2 & 1 \end{bmatrix}$$

Row reduce to echelon form and count the pivots:
$$
\begin{bmatrix} -1 & -3 & 0 & 1 \\ 3 & 5 & 8 & -3 \\ -2 & -6 & 3 & 2 \\ 0 & -1 & 2 & 1 \end{bmatrix}
\xrightarrow{R_1 = -R_1}
\begin{bmatrix} 1 & 3 & 0 & -1 \\ 3 & 5 & 8 & -3 \\ -2 & -6 & 3 & 2 \\ 0 & -1 & 2 & 1 \end{bmatrix}
\xrightarrow{R_2 = R_2 - 3R_1,\; R_3 = R_3 + 2R_1}
\begin{bmatrix} 1 & 3 & 0 & -1 \\ 0 & -4 & 8 & 0 \\ 0 & 0 & 3 & 0 \\ 0 & -1 & 2 & 1 \end{bmatrix}
$$
$$
\xrightarrow{R_2 = -\frac{1}{4}R_2}
\begin{bmatrix} 1 & 3 & 0 & -1 \\ 0 & 1 & -2 & 0 \\ 0 & 0 & 3 & 0 \\ 0 & -1 & 2 & 1 \end{bmatrix}
\xrightarrow{R_4 = R_4 + R_2}
\begin{bmatrix} 1 & 3 & 0 & -1 \\ 0 & 1 & -2 & 0 \\ 0 & 0 & 3 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}
\xrightarrow{R_3 = \frac{1}{3}R_3}
\begin{bmatrix} 1 & 3 & 0 & -1 \\ 0 & 1 & -2 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}
$$

The echelon form has a pivot in every one of the 4 rows (and 4 columns), so the matrix has 4 pivot positions. A square matrix is invertible exactly when it has a pivot in every row (equivalently, is row equivalent to $I_4$). Therefore this matrix **is invertible**. $\square$

---

## Problem 13

An $m \times n$ upper triangular matrix is one whose entries below the main diagonal are $0$'s (as in Exercise 8). When is a square upper triangular matrix invertible? Justify your answer.

A square upper triangular matrix is invertible **if and only if all of its diagonal entries are nonzero**.

**Justification:** Row reduction of an upper triangular matrix only needs to eliminate entries above the pivots. The pivot in column $j$ is exactly the diagonal entry $a_{jj}$ (after the entries above it have been cleared, the $(j,j)$ position still holds $a_{jj}$). Hence a pivot appears in every column precisely when every diagonal entry $a_{jj} \ne 0$. If some diagonal entry is $0$, then that column has no pivot, so the matrix is not row equivalent to $I_n$ and is not invertible. Equivalently, the determinant of a triangular matrix is the product of its diagonal entries, and a matrix is invertible iff its determinant is nonzero. $\square$

---

## Problem 14

An $m \times n$ lower triangular matrix is one whose entries above the main diagonal are $0$'s (as in Exercise 3). When is a square lower triangular matrix invertible? Justify your answer.

A square lower triangular matrix is invertible **if and only if all of its diagonal entries are nonzero**.

**Justification:** The same argument as for upper triangular matrices applies: during row reduction the pivot in column $j$ is the diagonal entry $a_{jj}$, so a pivot appears in every column exactly when every $a_{jj} \ne 0$. Equivalently, the determinant of a triangular matrix (upper or lower) is the product of its diagonal entries, and the matrix is invertible iff this product is nonzero. $\square$

---

## Problem 17

If $A$ is invertible, then the columns of $A^{-1}$ are linearly independent. Explain why.

If $A$ is invertible, then $A^{-1}$ is also invertible, since $(A^{-1})^{-1} = A$. By the Invertible Matrix Theorem, the columns of any invertible square matrix are linearly independent. Applying this to the invertible matrix $A^{-1}$, its columns are linearly independent. $\square$

---

## Problem 19

If the columns of a $7 \times 7$ matrix $D$ are linearly independent, what can you say about solutions of $D\mathbf{x} = \mathbf{b}$? Why?

By the Invertible Matrix Theorem, a square matrix whose columns are linearly independent is invertible. Hence $D$ is invertible, and the equation $D\mathbf{x} = \mathbf{b}$ has the **unique solution**
$$
\mathbf{x} = D^{-1}\mathbf{b}
$$
for every $\mathbf{b} \in \mathbb{R}^7$. (Existence: $\mathbf{x} = D^{-1}\mathbf{b}$ works since $D(D^{-1}\mathbf{b}) = \mathbf{b}$. Uniqueness: if $D\mathbf{x} = \mathbf{b}$, multiplying by $D^{-1}$ forces $\mathbf{x} = D^{-1}\mathbf{b}$.) $\square$

---

## Problem 20

If $n \times n$ matrices $E$ and $F$ have the property that $EF = I$, then $E$ and $F$ commute. Explain why.

Since $E$ and $F$ are square and $EF = I$, the Invertible Matrix Theorem tells us that $F$ is invertible with $F^{-1} = E$ (a square matrix with a right inverse is invertible, and the right inverse is the inverse). Then $E = F^{-1}$, so
$$
FE = FF^{-1} = I = EF
$$
Therefore $E$ and $F$ commute: $EF = FE = I$. $\square$

---

## Problem 21

If the equation $G\mathbf{x} = \mathbf{y}$ has more than one solution for some $\mathbf{y}$ in $\mathbb{R}^n$, can the columns of $G$ span $\mathbb{R}^n$? Why or why not?

**No.** If $G\mathbf{x} = \mathbf{y}$ has two distinct solutions $\mathbf{x}_1 \ne \mathbf{x}_2$, then their difference is a nontrivial solution of the homogeneous equation:
$$
G(\mathbf{x}_1 - \mathbf{x}_2) = G\mathbf{x}_1 - G\mathbf{x}_2 = \mathbf{y} - \mathbf{y} = \mathbf{0}, \qquad \mathbf{x}_1 - \mathbf{x}_2 \ne \mathbf{0}
$$
So $G\mathbf{x} = \mathbf{0}$ has a nontrivial solution, which means the columns of $G$ are linearly dependent. For an $n \times n$ matrix, linearly dependent columns imply $G$ is not invertible, and by the Invertible Matrix Theorem its columns do not span $\mathbb{R}^n$. (Equivalently, if the columns of $G$ did span $\mathbb{R}^n$, then $G$ would be invertible and $G\mathbf{x} = \mathbf{y}$ would have exactly one solution, contradicting the hypothesis.) $\square$

---

# 2.4 Partitioned Matrices

## Problem 3

In Exercises 3, 5 assume that the matrices are partitioned conformably for block multiplication. Compute the products shown in Exercises 3.

$$\begin{bmatrix} 0 & I \\ I & 0 \end{bmatrix} \begin{bmatrix} W & X \\ Y & Z \end{bmatrix}$$

Multiply block by block, exactly as for ordinary matrices:
$$
\begin{bmatrix} 0 & I \\ I & 0 \end{bmatrix} \begin{bmatrix} W & X \\ Y & Z \end{bmatrix}
= \begin{bmatrix} 0\cdot W + I\cdot Y & 0\cdot X + I\cdot Z \\ I\cdot W + 0\cdot Y & I\cdot X + 0\cdot Z \end{bmatrix}
= \begin{bmatrix} Y & Z \\ W & X \end{bmatrix}
$$
So the product is $\begin{bmatrix} Y & Z \\ W & X \end{bmatrix}$. (The block matrix $\begin{bmatrix} 0 & I \\ I & 0 \end{bmatrix}$ swaps the two block rows.)

---

## Problem 5

In Exercises 5, find formulas for $X$, $Y$, and $Z$ in terms of $A$, $B$, and $C$, and justify your calculations. In some cases, you may need to make assumptions about the size of a matrix in order to produce a formula. [Hint: Compute the product on the left, and set it equal to the right side.]

$$\begin{bmatrix} A & B \\ C & 0 \end{bmatrix} \begin{bmatrix} I & 0 \\ X & Y \end{bmatrix} = \begin{bmatrix} 0 & I \\ Z & 0 \end{bmatrix}$$

Compute the product on the left:
$$
\begin{bmatrix} A & B \\ C & 0 \end{bmatrix} \begin{bmatrix} I & 0 \\ X & Y \end{bmatrix}
= \begin{bmatrix} A\cdot I + B\cdot X & A\cdot 0 + B\cdot Y \\ C\cdot I + 0\cdot X & C\cdot 0 + 0\cdot Y \end{bmatrix}
= \begin{bmatrix} A + BX & BY \\ C & 0 \end{bmatrix}
$$
Setting this equal to the right-hand side $\begin{bmatrix} 0 & I \\ Z & 0 \end{bmatrix}$ gives the four block equations:
$$
A + BX = 0, \qquad BY = I, \qquad C = Z, \qquad 0 = 0
$$
Assuming $B$ is square and invertible, we solve:
$$
BX = -A \implies X = -B^{-1}A, \qquad BY = I \implies Y = B^{-1}, \qquad Z = C
$$
Therefore
$$
X = -B^{-1}A, \qquad Y = B^{-1}, \qquad Z = C
$$

---

## Problem 15

Suppose $A_{11}$ is invertible. Find $X$ and $Y$ such that
$$\begin{bmatrix} A_{11} & A_{12} \\ A_{21} & A_{22} \end{bmatrix} = \begin{bmatrix} I & 0 \\ X & I \end{bmatrix} \begin{bmatrix} A_{11} & 0 \\ 0 & S \end{bmatrix} \begin{bmatrix} I & Y \\ 0 & I \end{bmatrix} \tag{7}$$

where $S = A_{22} - A_{21}A_{11}^{-1}A_{12}$. The matrix $S$ is called the Schur complement of $A_{11}$. Likewise, if $A_{22}$ is invertible, the matrix $A_{11} - A_{12}A_{22}^{-1}A_{21}$ is called the Schur complement of $A_{22}$. Such expressions occur frequently in the theory of systems engineering, and elsewhere.

First multiply the first two block factors:
$$
\begin{bmatrix} I & 0 \\ X & I \end{bmatrix} \begin{bmatrix} A_{11} & 0 \\ 0 & S \end{bmatrix}
= \begin{bmatrix} I\cdot A_{11} + 0\cdot 0 & I\cdot 0 + 0\cdot S \\ X\cdot A_{11} + I\cdot 0 & X\cdot 0 + I\cdot S \end{bmatrix}
= \begin{bmatrix} A_{11} & 0 \\ XA_{11} & S \end{bmatrix}
$$
Now multiply by the third factor:
$$
\begin{bmatrix} A_{11} & 0 \\ XA_{11} & S \end{bmatrix} \begin{bmatrix} I & Y \\ 0 & I \end{bmatrix}
= \begin{bmatrix} A_{11}\cdot I + 0\cdot 0 & A_{11}\cdot Y + 0\cdot I \\ XA_{11}\cdot I + S\cdot 0 & XA_{11}\cdot Y + S\cdot I \end{bmatrix}
= \begin{bmatrix} A_{11} & A_{11}Y \\ XA_{11} & XA_{11}Y + S \end{bmatrix}
$$
Setting this equal to $\begin{bmatrix} A_{11} & A_{12} \\ A_{21} & A_{22} \end{bmatrix}$:
$$
A_{11}Y = A_{12} \implies Y = A_{11}^{-1}A_{12}, \qquad
XA_{11} = A_{21} \implies X = A_{21}A_{11}^{-1}
$$
The bottom-right block then checks out automatically:
$$
XA_{11}Y + S = A_{21}A_{11}^{-1}A_{11}A_{11}^{-1}A_{12} + S = A_{21}A_{11}^{-1}A_{12} + (A_{22} - A_{21}A_{11}^{-1}A_{12}) = A_{22}
$$
Therefore
$$
X = A_{21}A_{11}^{-1}, \qquad Y = A_{11}^{-1}A_{12}
$$

---

## Problem 21

a. Verify that $A^2 = I$ when $A = \begin{bmatrix} 1 & 0 \\ 3 & -1 \end{bmatrix}$.

b. Use partitioned matrices to show that $M^2 = I$ when

$$M = \begin{bmatrix} 1 & 0 & 0 & 0 \\ 3 & -1 & 0 & 0 \\ 1 & 0 & -1 & 0 \\ 0 & 1 & -3 & 1 \end{bmatrix}$$

### Part (a)
$$
A^2 = \begin{bmatrix} 1 & 0 \\ 3 & -1 \end{bmatrix}\begin{bmatrix} 1 & 0 \\ 3 & -1 \end{bmatrix}
= \begin{bmatrix} 1\cdot 1 + 0\cdot 3 & 1\cdot 0 + 0\cdot(-1) \\ 3\cdot 1 + (-1)\cdot 3 & 3\cdot 0 + (-1)(-1) \end{bmatrix}
= \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} = I \quad \checkmark
$$

### Part (b)
Partition $M$ into $2 \times 2$ blocks:
$$
M = \begin{bmatrix} A & 0 \\ I & D \end{bmatrix}, \qquad
A = \begin{bmatrix} 1 & 0 \\ 3 & -1 \end{bmatrix}, \quad
D = \begin{bmatrix} -1 & 0 \\ -3 & 1 \end{bmatrix}
$$
where $0$ is the $2 \times 2$ zero matrix and $I = I_2$. Then
$$
M^2 = \begin{bmatrix} A & 0 \\ I & D \end{bmatrix}\begin{bmatrix} A & 0 \\ I & D \end{bmatrix}
= \begin{bmatrix} A\cdot A + 0\cdot I & A\cdot 0 + 0\cdot D \\ I\cdot A + D\cdot I & I\cdot 0 + D\cdot D \end{bmatrix}
= \begin{bmatrix} A^2 & 0 \\ A + D & D^2 \end{bmatrix}
$$
Now compute each block:
$$
A^2 = I \quad \text{(from part (a))}
$$
$$
A + D = \begin{bmatrix} 1 & 0 \\ 3 & -1 \end{bmatrix} + \begin{bmatrix} -1 & 0 \\ -3 & 1 \end{bmatrix} = \begin{bmatrix} 0 & 0 \\ 0 & 0 \end{bmatrix} = 0
$$
$$
D^2 = \begin{bmatrix} -1 & 0 \\ -3 & 1 \end{bmatrix}\begin{bmatrix} -1 & 0 \\ -3 & 1 \end{bmatrix}
= \begin{bmatrix} (-1)(-1) + 0\cdot(-3) & (-1)\cdot 0 + 0\cdot 1 \\ (-3)(-1) + 1\cdot(-3) & (-3)\cdot 0 + 1\cdot 1 \end{bmatrix}
= \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} = I
$$
Therefore
$$
M^2 = \begin{bmatrix} I & 0 \\ 0 & I \end{bmatrix} = I_4 \quad \checkmark
$$

---

## Problem 23

Use partitioned matrices to prove by induction that the product of two lower triangular matrices is also lower triangular. [Hint: A $(k + 1) \times (k + 1)$ matrix $A_1$ can be written in the form below, where $a$ is a scalar, $\mathbf{v}$ is in $\mathbb{R}^k$, and $A$ is a $k \times k$ lower triangular matrix. See the Study Guide for help with induction.]

$$A_1 = \begin{bmatrix} a & \mathbf{0}^T \\ \mathbf{v} & A \end{bmatrix}$$

**Base case ($k = 1$):** A $1 \times 1$ matrix is trivially lower triangular, and the product of two $1 \times 1$ matrices is a $1 \times 1$ matrix, hence lower triangular.

**Inductive step:** Assume the product of any two $k \times k$ lower triangular matrices is lower triangular. Let
$$
A_1 = \begin{bmatrix} a & \mathbf{0}^T \\ \mathbf{v} & A \end{bmatrix}, \qquad
B_1 = \begin{bmatrix} b & \mathbf{0}^T \\ \mathbf{w} & B \end{bmatrix}
$$
be two $(k+1) \times (k+1)$ lower triangular matrices, where $a, b$ are scalars, $\mathbf{v}, \mathbf{w} \in \mathbb{R}^k$, and $A, B$ are $k \times k$ lower triangular. Their product is
$$
A_1B_1 = \begin{bmatrix} a & \mathbf{0}^T \\ \mathbf{v} & A \end{bmatrix}\begin{bmatrix} b & \mathbf{0}^T \\ \mathbf{w} & B \end{bmatrix}
= \begin{bmatrix} ab + \mathbf{0}^T\mathbf{w} & a\mathbf{0}^T + \mathbf{0}^TB \\ \mathbf{v}b + A\mathbf{w} & \mathbf{v}\mathbf{0}^T + AB \end{bmatrix}
= \begin{bmatrix} ab & \mathbf{0}^T \\ b\mathbf{v} + A\mathbf{w} & AB \end{bmatrix}
$$
The top-right block is $\mathbf{0}^T$, so the product has zeros above the main diagonal. By the induction hypothesis, $AB$ is $k \times k$ lower triangular. Hence $A_1B_1$ is lower triangular. By induction, the product of two lower triangular matrices of any size is lower triangular. $\square$

---

## Problem 25

Without using row reduction, find the inverse of

$$A = \begin{bmatrix} 1 & 2 & 0 & 0 & 0 \\ 3 & 5 & 0 & 0 & 0 \\ 0 & 0 & 2 & 0 & 0 \\ 0 & 0 & 0 & 7 & 8 \\ 0 & 0 & 0 & 5 & 6 \end{bmatrix}$$

Partition $A$ as a block diagonal matrix:
$$
A = \begin{bmatrix} A_1 & 0 & 0 \\ 0 & A_2 & 0 \\ 0 & 0 & A_3 \end{bmatrix}, \qquad
A_1 = \begin{bmatrix} 1 & 2 \\ 3 & 5 \end{bmatrix}, \quad
A_2 = \begin{bmatrix} 2 \end{bmatrix}, \quad
A_3 = \begin{bmatrix} 7 & 8 \\ 5 & 6 \end{bmatrix}
$$
The inverse of a block diagonal matrix is the block diagonal matrix of the inverses of the blocks:
$$
A^{-1} = \begin{bmatrix} A_1^{-1} & 0 & 0 \\ 0 & A_2^{-1} & 0 \\ 0 & 0 & A_3^{-1} \end{bmatrix}
$$
Compute each block inverse with the $2 \times 2$ formula:
$$
A_1^{-1} = \frac{1}{1\cdot 5 - 2\cdot 3}\begin{bmatrix} 5 & -2 \\ -3 & 1 \end{bmatrix} = \frac{1}{-1}\begin{bmatrix} 5 & -2 \\ -3 & 1 \end{bmatrix} = \begin{bmatrix} -5 & 2 \\ 3 & -1 \end{bmatrix}
$$
$$
A_2^{-1} = \begin{bmatrix} \frac{1}{2} \end{bmatrix}
$$
$$
A_3^{-1} = \frac{1}{7\cdot 6 - 8\cdot 5}\begin{bmatrix} 6 & -8 \\ -5 & 7 \end{bmatrix} = \frac{1}{2}\begin{bmatrix} 6 & -8 \\ -5 & 7 \end{bmatrix} = \begin{bmatrix} 3 & -4 \\ -\frac{5}{2} & \frac{7}{2} \end{bmatrix}
$$
Therefore
$$
A^{-1} = \begin{bmatrix} -5 & 2 & 0 & 0 & 0 \\ 3 & -1 & 0 & 0 & 0 \\ 0 & 0 & \frac{1}{2} & 0 & 0 \\ 0 & 0 & 0 & 3 & -4 \\ 0 & 0 & 0 & -\frac{5}{2} & \frac{7}{2} \end{bmatrix}
$$

**Check:** $A_1A_1^{-1} = \begin{bmatrix} 1 & 2 \\ 3 & 5 \end{bmatrix}\begin{bmatrix} -5 & 2 \\ 3 & -1 \end{bmatrix} = \begin{bmatrix} -5+6 & 2-2 \\ -15+15 & 6-5 \end{bmatrix} = I_2$ and $A_3A_3^{-1} = \begin{bmatrix} 7 & 8 \\ 5 & 6 \end{bmatrix}\begin{bmatrix} 3 & -4 \\ -\frac{5}{2} & \frac{7}{2} \end{bmatrix} = \begin{bmatrix} 21-20 & -28+28 \\ 15-15 & -20+21 \end{bmatrix} = I_2$, so the block diagonal inverse is correct. $\checkmark$

---

# 2.5 Matrix Factorizations

## Problem 3

In Exercises 3, 5 solve the equation $A\mathbf{x} = \mathbf{b}$ by using the LU factorization given for $A$. In Exercises 1 and 2, also solve $A\mathbf{x} = \mathbf{b}$ by ordinary row reduction.

$$A = \begin{bmatrix} 2 & -1 & 2 \\ -6 & 0 & -2 \\ 8 & -1 & 5 \end{bmatrix}, \quad \mathbf{b} = \begin{bmatrix} 1 \\ 0 \\ 4 \end{bmatrix}, \quad A = \begin{bmatrix} 1 & 0 & 0 \\ -3 & 1 & 0 \\ 4 & -1 & 1 \end{bmatrix}\begin{bmatrix} 2 & -1 & 2 \\ 0 & -3 & 4 \\ 0 & 0 & 1 \end{bmatrix}$$

### Solution

The LU factorization is given, so we solve in two steps:
1. Solve $L\mathbf{y} = \mathbf{b}$ (forward substitution).
2. Solve $U\mathbf{x} = \mathbf{y}$ (back substitution).

**Step 1 — Solve $L\mathbf{y} = \mathbf{b}$:**
$$
\begin{bmatrix} 1 & 0 & 0 \\ -3 & 1 & 0 \\ 4 & -1 & 1 \end{bmatrix}\begin{bmatrix} y_1 \\ y_2 \\ y_3 \end{bmatrix} = \begin{bmatrix} 1 \\ 0 \\ 4 \end{bmatrix}
$$
$$
y_1 = 1
$$
$$
-3y_1 + y_2 = 0 \implies -3(1) + y_2 = 0 \implies y_2 = 3
$$
$$
4y_1 - y_2 + y_3 = 4 \implies 4(1) - 3 + y_3 = 4 \implies y_3 = 3
$$
$$
\mathbf{y} = \begin{bmatrix} 1 \\ 3 \\ 3 \end{bmatrix}
$$

**Step 2 — Solve $U\mathbf{x} = \mathbf{y}$:**
$$
\begin{bmatrix} 2 & -1 & 2 \\ 0 & -3 & 4 \\ 0 & 0 & 1 \end{bmatrix}\begin{bmatrix} x_1 \\ x_2 \\ x_3 \end{bmatrix} = \begin{bmatrix} 1 \\ 3 \\ 3 \end{bmatrix}
$$
$$
x_3 = 3
$$
$$
-3x_2 + 4x_3 = 3 \implies -3x_2 + 4(3) = 3 \implies -3x_2 = -9 \implies x_2 = 3
$$
$$
2x_1 - x_2 + 2x_3 = 1 \implies 2x_1 - 3 + 6 = 1 \implies 2x_1 = -2 \implies x_1 = -1
$$
$$
\mathbf{x} = \begin{bmatrix} -1 \\ 3 \\ 3 \end{bmatrix}
$$

**Check:**
$$
A\mathbf{x} = \begin{bmatrix} 2 & -1 & 2 \\ -6 & 0 & -2 \\ 8 & -1 & 5 \end{bmatrix}\begin{bmatrix} -1 \\ 3 \\ 3 \end{bmatrix} = \begin{bmatrix} -2 - 3 + 6 \\ 6 + 0 - 6 \\ -8 - 3 + 15 \end{bmatrix} = \begin{bmatrix} 1 \\ 0 \\ 4 \end{bmatrix} = \mathbf{b} \quad \checkmark
$$

---

## Problem 5

$$A = \begin{bmatrix} 1 & -2 & -4 & -3 \\ 2 & -7 & -7 & -6 \\ -1 & 2 & 6 & 4 \\ -4 & -1 & 9 & 8 \end{bmatrix}, \quad \mathbf{b} = \begin{bmatrix} 1 \\ 7 \\ 0 \\ 3 \end{bmatrix}, \quad A = \begin{bmatrix} 1 & 0 & 0 & 0 \\ 2 & 1 & 0 & 0 \\ -1 & 0 & 1 & 0 \\ -4 & 3 & -5 & 1 \end{bmatrix}\begin{bmatrix} 1 & -2 & -4 & -3 \\ 0 & -3 & 1 & 0 \\ 0 & 0 & 2 & 1 \\ 0 & 0 & 0 & 1 \end{bmatrix}$$

### Solution

**Step 1 — Solve $L\mathbf{y} = \mathbf{b}$ (forward substitution):**
$$
\begin{bmatrix} 1 & 0 & 0 & 0 \\ 2 & 1 & 0 & 0 \\ -1 & 0 & 1 & 0 \\ -4 & 3 & -5 & 1 \end{bmatrix}\begin{bmatrix} y_1 \\ y_2 \\ y_3 \\ y_4 \end{bmatrix} = \begin{bmatrix} 1 \\ 7 \\ 0 \\ 3 \end{bmatrix}
$$
$$
y_1 = 1
$$
$$
2y_1 + y_2 = 7 \implies 2(1) + y_2 = 7 \implies y_2 = 5
$$
$$
-y_1 + y_3 = 0 \implies -1 + y_3 = 0 \implies y_3 = 1
$$
$$
-4y_1 + 3y_2 - 5y_3 + y_4 = 3 \implies -4 + 15 - 5 + y_4 = 3 \implies 6 + y_4 = 3 \implies y_4 = -3
$$
$$
\mathbf{y} = \begin{bmatrix} 1 \\ 5 \\ 1 \\ -3 \end{bmatrix}
$$

**Step 2 — Solve $U\mathbf{x} = \mathbf{y}$ (back substitution):**
$$
\begin{bmatrix} 1 & -2 & -4 & -3 \\ 0 & -3 & 1 & 0 \\ 0 & 0 & 2 & 1 \\ 0 & 0 & 0 & 1 \end{bmatrix}\begin{bmatrix} x_1 \\ x_2 \\ x_3 \\ x_4 \end{bmatrix} = \begin{bmatrix} 1 \\ 5 \\ 1 \\ -3 \end{bmatrix}
$$
$$
x_4 = -3
$$
$$
2x_3 + x_4 = 1 \implies 2x_3 - 3 = 1 \implies 2x_3 = 4 \implies x_3 = 2
$$
$$
-3x_2 + x_3 = 5 \implies -3x_2 + 2 = 5 \implies -3x_2 = 3 \implies x_2 = -1
$$
$$
x_1 - 2x_2 - 4x_3 - 3x_4 = 1 \implies x_1 + 2 - 8 + 9 = 1 \implies x_1 + 3 = 1 \implies x_1 = -2
$$
$$
\mathbf{x} = \begin{bmatrix} -2 \\ -1 \\ 2 \\ -3 \end{bmatrix}
$$

**Check:**
$$
A\mathbf{x} = \begin{bmatrix} 1 & -2 & -4 & -3 \\ 2 & -7 & -7 & -6 \\ -1 & 2 & 6 & 4 \\ -4 & -1 & 9 & 8 \end{bmatrix}\begin{bmatrix} -2 \\ -1 \\ 2 \\ -3 \end{bmatrix} = \begin{bmatrix} -2 + 2 - 8 + 9 \\ -4 + 7 - 14 + 18 \\ 2 - 2 + 12 - 12 \\ 8 + 1 + 18 - 24 \end{bmatrix} = \begin{bmatrix} 1 \\ 7 \\ 0 \\ 3 \end{bmatrix} = \mathbf{b} \quad \checkmark
$$

---

## Problem 11

Find an LU factorization of the matrices in Exercises 11, 13 (with $L$ unit lower triangular). Note that MATLAB will usually produce a permuted LU factorization because it uses partial pivoting for numerical accuracy.

$$\begin{bmatrix} 3 & -6 & 3 \\ 6 & -7 & 2 \\ -1 & 7 & 0 \end{bmatrix}$$

### Solution

We row reduce $A$ to an upper triangular matrix $U$ using only row replacements, recording the multipliers in $L$. The multiplier used to eliminate the entry in row $i$, column $k$ is the negative of the coefficient, i.e. $L_{ik}$ equals the multiple of row $k$ that was subtracted from row $i$.

$$
A = \begin{bmatrix} 3 & -6 & 3 \\ 6 & -7 & 2 \\ -1 & 7 & 0 \end{bmatrix}
\xrightarrow{R_2 = R_2 - 2R_1}
\begin{bmatrix} 3 & -6 & 3 \\ 0 & 5 & -4 \\ -1 & 7 & 0 \end{bmatrix}
\xrightarrow{R_3 = R_3 + \frac{1}{3}R_1}
\begin{bmatrix} 3 & -6 & 3 \\ 0 & 5 & -4 \\ 0 & 5 & 1 \end{bmatrix}
\xrightarrow{R_3 = R_3 - R_2}
\begin{bmatrix} 3 & -6 & 3 \\ 0 & 5 & -4 \\ 0 & 0 & 5 \end{bmatrix}
$$

The multipliers were:
- Row 2: $R_2 - 2R_1 \implies L_{21} = 2$
- Row 3: $R_3 + \frac{1}{3}R_1 \implies L_{31} = -\frac{1}{3}$
- Row 3: $R_3 - R_2 \implies L_{32} = 1$

So
$$
L = \begin{bmatrix} 1 & 0 & 0 \\ 2 & 1 & 0 \\ -\frac{1}{3} & 1 & 1 \end{bmatrix}, \qquad
U = \begin{bmatrix} 3 & -6 & 3 \\ 0 & 5 & -4 \\ 0 & 0 & 5 \end{bmatrix}
$$

**Check $A = LU$:**
$$
LU = \begin{bmatrix} 1 & 0 & 0 \\ 2 & 1 & 0 \\ -\frac{1}{3} & 1 & 1 \end{bmatrix}\begin{bmatrix} 3 & -6 & 3 \\ 0 & 5 & -4 \\ 0 & 0 & 5 \end{bmatrix}
$$
- Row 1: $\begin{bmatrix} 3 & -6 & 3 \end{bmatrix}$
- Row 2: $2\begin{bmatrix} 3 & -6 & 3 \end{bmatrix} + \begin{bmatrix} 0 & 5 & -4 \end{bmatrix} = \begin{bmatrix} 6 & -12 & 6 \end{bmatrix} + \begin{bmatrix} 0 & 5 & -4 \end{bmatrix} = \begin{bmatrix} 6 & -7 & 2 \end{bmatrix}$
- Row 3: $-\frac{1}{3}\begin{bmatrix} 3 & -6 & 3 \end{bmatrix} + \begin{bmatrix} 0 & 5 & -4 \end{bmatrix} + \begin{bmatrix} 0 & 0 & 5 \end{bmatrix} = \begin{bmatrix} -1 & 2 & -1 \end{bmatrix} + \begin{bmatrix} 0 & 5 & -4 \end{bmatrix} + \begin{bmatrix} 0 & 0 & 5 \end{bmatrix} = \begin{bmatrix} -1 & 7 & 0 \end{bmatrix}$

This reproduces $A$ exactly, so $A = LU$. $\checkmark$

---

## Problem 13

Find an LU factorization of the matrices in Exercises 11, 13 (with $L$ unit lower triangular).

$$\begin{bmatrix} 1 & 3 & -5 & -3 \\ -1 & -5 & 8 & 4 \\ 4 & 2 & -5 & -7 \\ -2 & -4 & 7 & 5 \end{bmatrix}$$

### Solution

Row reduce $A$ to $U$, recording the multipliers in $L$:
$$
A = \begin{bmatrix} 1 & 3 & -5 & -3 \\ -1 & -5 & 8 & 4 \\ 4 & 2 & -5 & -7 \\ -2 & -4 & 7 & 5 \end{bmatrix}
\xrightarrow{R_2 = R_2 + R_1,\; R_3 = R_3 - 4R_1,\; R_4 = R_4 + 2R_1}
\begin{bmatrix} 1 & 3 & -5 & -3 \\ 0 & -2 & 3 & 1 \\ 0 & -10 & 15 & 5 \\ 0 & 2 & -3 & -1 \end{bmatrix}
$$
$$
\xrightarrow{R_3 = R_3 - 5R_2,\; R_4 = R_4 + R_2}
\begin{bmatrix} 1 & 3 & -5 & -3 \\ 0 & -2 & 3 & 1 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \end{bmatrix}
$$

The multipliers were:
- Row 2: $R_2 + R_1 \implies L_{21} = -1$
- Row 3: $R_3 - 4R_1 \implies L_{31} = 4$
- Row 4: $R_4 + 2R_1 \implies L_{41} = -2$
- Row 3: $R_3 - 5R_2 \implies L_{32} = 5$
- Row 4: $R_4 + R_2 \implies L_{42} = -1$

So
$$
L = \begin{bmatrix} 1 & 0 & 0 & 0 \\ -1 & 1 & 0 & 0 \\ 4 & 5 & 1 & 0 \\ -2 & -1 & 0 & 1 \end{bmatrix}, \qquad
U = \begin{bmatrix} 1 & 3 & -5 & -3 \\ 0 & -2 & 3 & 1 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \end{bmatrix}
$$

(Here $U$ has two zero rows, reflecting that $A$ has rank 2; the LU factorization still holds.)

**Check $A = LU$:**
- Row 1: $\begin{bmatrix} 1 & 3 & -5 & -3 \end{bmatrix}$
- Row 2: $-\begin{bmatrix} 1 & 3 & -5 & -3 \end{bmatrix} + \begin{bmatrix} 0 & -2 & 3 & 1 \end{bmatrix} = \begin{bmatrix} -1 & -5 & 8 & 4 \end{bmatrix}$
- Row 3: $4\begin{bmatrix} 1 & 3 & -5 & -3 \end{bmatrix} + 5\begin{bmatrix} 0 & -2 & 3 & 1 \end{bmatrix} = \begin{bmatrix} 4 & 12 & -20 & -12 \end{bmatrix} + \begin{bmatrix} 0 & -10 & 15 & 5 \end{bmatrix} = \begin{bmatrix} 4 & 2 & -5 & -7 \end{bmatrix}$
- Row 4: $-2\begin{bmatrix} 1 & 3 & -5 & -3 \end{bmatrix} - \begin{bmatrix} 0 & -2 & 3 & 1 \end{bmatrix} = \begin{bmatrix} -2 & -6 & 10 & 6 \end{bmatrix} + \begin{bmatrix} 0 & 2 & -3 & -1 \end{bmatrix} = \begin{bmatrix} -2 & -4 & 7 & 5 \end{bmatrix}$

This reproduces $A$ exactly, so $A = LU$. $\checkmark$

---

## Problem 25

(Singular Value Decomposition) Suppose $A = UDV^T$, where $U$ and $V$ are $n \times n$ matrices with the property that $U^TU = I$ and $V^TV = I$, and where $D$ is a diagonal matrix with positive numbers $\sigma_1, \dots, \sigma_n$ on the diagonal. Show that $A$ is invertible, and find a formula for $A^{-1}$.

### Solution

**Show that $U$ and $V$ are invertible:** Since $U$ is $n \times n$ and $U^TU = I_n$, the matrix $U$ is invertible with inverse $U^{-1} = U^T$ (a square matrix with a left inverse equal to its transpose is invertible, and the left inverse is the inverse). Similarly, $V^TV = I_n$ implies $V$ is invertible with $V^{-1} = V^T$.

**Show that $D$ is invertible:** $D$ is diagonal with diagonal entries $\sigma_1, \dots, \sigma_n$, all positive (so all nonzero). The determinant of a diagonal matrix is the product of its diagonal entries, $\det(D) = \sigma_1\sigma_2\cdots\sigma_n \ne 0$, so $D$ is invertible, with
$$
D^{-1} = \begin{bmatrix} \frac{1}{\sigma_1} & & \\ & \ddots & \\ & & \frac{1}{\sigma_n} \end{bmatrix}
$$

**Show that $A$ is invertible:** $A = UDV^T$ is a product of invertible matrices $U$, $D$, and $V^T$ (the transpose of an invertible matrix is invertible). A product of invertible matrices is invertible, so $A$ is invertible.

**Formula for $A^{-1}$:** Using the rule $(XYZ)^{-1} = Z^{-1}Y^{-1}X^{-1}$:
$$
A^{-1} = (UDV^T)^{-1} = (V^T)^{-1}D^{-1}U^{-1}
$$
Now $(V^T)^{-1} = V$ (since $V^{-1} = V^T$) and $U^{-1} = U^T$, so
$$
\boxed{A^{-1} = VD^{-1}U^T = V\begin{bmatrix} \frac{1}{\sigma_1} & & \\ & \ddots & \\ & & \frac{1}{\sigma_n} \end{bmatrix}U^T}
$$

**Verification:** $A A^{-1} = (UDV^T)(VD^{-1}U^T) = UD(V^TV)D^{-1}U^T = UD\,I\,D^{-1}U^T = U(DD^{-1})U^T = UIU^T = UU^T = I$, since $U^{-1} = U^T$. $\checkmark$