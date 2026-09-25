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