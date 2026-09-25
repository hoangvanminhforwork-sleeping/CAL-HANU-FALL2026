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