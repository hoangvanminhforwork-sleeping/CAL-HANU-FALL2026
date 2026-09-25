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