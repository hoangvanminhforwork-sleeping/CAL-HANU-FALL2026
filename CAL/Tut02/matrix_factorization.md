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
