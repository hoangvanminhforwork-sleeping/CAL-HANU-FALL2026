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