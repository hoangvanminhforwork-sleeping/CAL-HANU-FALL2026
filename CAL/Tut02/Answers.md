# 2.1 Matrix operations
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

Suppose that $A \mathbf{x} = 0 \xrightarrow{} CA\mathbf{x} = C0 = 0 $

However, according to the asssociative law $A(BC) = (AB)C$ and $CA = I_n$

So $CAx = 0 \Leftrightarrow (CA)x = 0 \Leftrightarrow I_nx = 0 \Leftrightarrow x = 0$ (trivial solution)

**Why $A$ cannot have more columns than rows**
Suppose $A$ has the size of $m \times n$ and $n > m$, so $A \mathbf{x} = 0$ always have free variables, which means $A \mathbf{x} = 0$ have at least non-trivial solution => Contradicts with previous formal proof ($A \mathbf{x} = 0$)


## Problem 24
Suppose $AD = I_m$ (the $m \times m$ identity matrix). Show that for any $\mathbf{b}$ in $\mathbb{R}^m$, the equation $A\mathbf{x} = \mathbf{b}$ has a solution. [Hint: Think about the equation $AD\mathbf{b} = \mathbf{b}$.] Explain why $A$ cannot have more rows than columns.

Because $AD = I_m$, therefore, the size of the matrix $A$ could be $q \times m$ and the size of matrix $D$ could be $m \times p$

$\forall b \in \mathbb{R}^m, \exists x, A \mathbf{x} = b \xrightarrow{} x \in \mathbb{R}^m$

## Problem 28
In Exercises 28, view vectors in $\mathbb{R}^n$ as $n \times 1$ matrices. For $\mathbf{u}$ and $\mathbf{v}$ in $\mathbb{R}^n$, the matrix product $\mathbf{u}^T\mathbf{v}$ is a $1 \times 1$ matrix, called the scalar product, or inner product, of $\mathbf{u}$ and $\mathbf{v}$. It is usually written as a single real number without brackets. The matrix product $\mathbf{u}\mathbf{v}^T$ is an $n \times n$ matrix, called the outer product of $\mathbf{u}$ and $\mathbf{v}$. The products $\mathbf{u}^T\mathbf{v}$ and $\mathbf{u}\mathbf{v}^T$ will appear later in the text.

If $\mathbf{u}$ and $\mathbf{v}$ are in $\mathbb{R}^n$, how are $\mathbf{u}^T\mathbf{v}$ and $\mathbf{v}^T\mathbf{u}$ related? How are $\mathbf{u}\mathbf{v}^T$ and $\mathbf{v}\mathbf{u}^T$ related?

## Problem 29
Prove Theorem 2(b) and 2(c). Use the row-column rule. The $(i,j)$-entry in $A(B + C)$ can be written as
$$a_{i1}(b_{1j} + c_{1j}) + \cdots + a_{in}(b_{nj} + c_{nj}) \quad \text{or} \quad \sum_{k=1}^{n} a_{ik}(b_{kj} + c_{kj})$$