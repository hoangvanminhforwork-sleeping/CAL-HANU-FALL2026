**PROBLEM SET 5. VECTOR SPACE OF A MATRIX**

### 4.2 NULL SPACES, COLUMN SPACES

**1.** Determine if $\mathbf{w} = \begin{bmatrix} 1 \\ 3 \\ -4 \end{bmatrix}$ is in $\text{Nul}\,A$, where $A = \begin{bmatrix} 3 & -5 & -3 \\ 6 & -2 & 0 \\ -8 & 4 & 1 \end{bmatrix}$.

**Solution.** $\mathbf{w}\in\text{Nul}\,A$ iff $A\mathbf{w} = \mathbf{0}$. Compute each component:
$$A\mathbf{w} = \begin{bmatrix} 3(1) - 5(3) - 3(-4) \\ 6(1) - 2(3) + 0(-4) \\ -8(1) + 4(3) + 1(-4) \end{bmatrix} = \begin{bmatrix} 3 - 15 + 12 \\ 6 - 6 + 0 \\ -8 + 12 - 4 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \\ 0 \end{bmatrix}.$$

$$\boxed{\mathbf{w}\in\text{Nul}\,A \quad\text{(so } \mathbf{w} = \begin{bmatrix} 1 \\ 3 \\ -4 \end{bmatrix} \text{ is a null vector of } A\text{).}}$$

---

**3.** Find an explicit description of $\text{Nul}\,A$ by listing vectors that span the null space.
$$A = \begin{bmatrix} 1 & 5 & -4 & -3 & 1 \\ 0 & 1 & -2 & 1 & 0 \\ 0 & 0 & 0 & 0 & 0 \end{bmatrix}$$

**Solution.** The matrix is already in echelon form with pivots in columns $1$ and $2$, so $x_1, x_2$ are basic and $x_3, x_4, x_5$ are free.

Row 2: $x_2 - 2x_3 + x_4 = 0 \Rightarrow x_2 = 2x_3 - x_4$.

Row 1: $x_1 + 5x_2 - 4x_3 - 3x_4 + x_5 = 0$, so
$$x_1 = -5(2x_3 - x_4) + 4x_3 + 3x_4 - x_5 = -6x_3 + 8x_4 - x_5.$$

Hence
$$\mathbf{x} = x_3\begin{bmatrix} -6 \\ 2 \\ 1 \\ 0 \\ 0 \end{bmatrix} + x_4\begin{bmatrix} 8 \\ -1 \\ 0 \\ 1 \\ 0 \end{bmatrix} + x_5\begin{bmatrix} -1 \\ 0 \\ 0 \\ 0 \\ 1 \end{bmatrix}.$$

$$\boxed{\text{Nul}\,A = \operatorname{Span}\left\{ \begin{bmatrix} -6 \\ 2 \\ 1 \\ 0 \\ 0 \end{bmatrix},\ \begin{bmatrix} 8 \\ -1 \\ 0 \\ 1 \\ 0 \end{bmatrix},\ \begin{bmatrix} -1 \\ 0 \\ 0 \\ 0 \\ 1 \end{bmatrix} \right\},\qquad \dim\text{Nul}\,A = 3.}$$

---

**15.** Find $A$ such that the given set is $\text{Col}\,A$.
$$\left\{ \begin{bmatrix} 2s + 3t \\ r + s - 2t \\ 4r + s \\ 3r - s - t \end{bmatrix} : r, s, t \text{ real} \right\}$$

**Solution.** Split the general vector into its $r$-, $s$- and $t$-parts:
$$\begin{bmatrix} 2s + 3t \\ r + s - 2t \\ 4r + s \\ 3r - s - t \end{bmatrix}
= r\begin{bmatrix} 0 \\ 1 \\ 4 \\ 3 \end{bmatrix} + s\begin{bmatrix} 2 \\ 1 \\ 1 \\ -1 \end{bmatrix} + t\begin{bmatrix} 3 \\ -2 \\ 0 \\ -1 \end{bmatrix}.$$
So the set is exactly the span of those three vectors, i.e. the column space of the matrix having them as columns (the span of the columns does not change if we add the zero column for $r$ as well, but three columns already suffice):

$$\boxed{A = \begin{bmatrix} 0 & 2 & 3 \\ 1 & 1 & -2 \\ 4 & 1 & 0 \\ 3 & -1 & -1 \end{bmatrix}.}$$

The three columns are linearly independent (rank $3$), so this $4\times 3$ matrix has exactly the given set as its column space.

---

For the matrices in Exercises 17 and 19: (a) find $k$ such that $\text{Nul}\,A$ is a subspace of $\mathbb{R}^{k}$, and (b) find $k$ such that $\text{Col}\,A$ is a subspace of $\mathbb{R}^{k}$.

**17.** $A = \begin{bmatrix} 2 & -6 \\ -1 & 3 \\ -4 & 12 \\ 3 & -9 \end{bmatrix}$

**Solution.** $A$ is $4\times 2$: four rows and two columns. $\text{Nul}\,A$ is the set of solutions of $A\mathbf{x} = \mathbf{0}$ with $\mathbf{x}\in\mathbb{R}^{2}$, and $\text{Col}\,A$ is spanned by the columns, which are vectors in $\mathbb{R}^{4}$.

$$\boxed{\text{(a) } k = 2 \quad(\text{Nul}\,A \subseteq \mathbb{R}^{2}), \qquad \text{(b) } k = 4 \quad(\text{Col}\,A \subseteq \mathbb{R}^{4}).}$$

---

**19.** $A = \begin{bmatrix} 4 & 5 & -2 & 6 & 0 \\ 1 & 1 & 0 & 1 & 0 \end{bmatrix}$

**Solution.** $A$ is $2\times 5$: two rows and five columns. Solutions $\mathbf{x}$ have five entries; the columns live in $\mathbb{R}^{2}$.

$$\boxed{\text{(a) } k = 5 \quad(\text{Nul}\,A \subseteq \mathbb{R}^{5}), \qquad \text{(b) } k = 2 \quad(\text{Col}\,A \subseteq \mathbb{R}^{2}).}$$

---

**21.** With $A$ as in Exercise 17, find a nonzero vector in $\text{Nul}\,A$ and a nonzero vector in $\text{Col}\,A$.

**Solution.** For $A = \begin{bmatrix} 2 & -6 \\ -1 & 3 \\ -4 & 12 \\ 3 & -9 \end{bmatrix}$ every column is a multiple of $\begin{bmatrix} 2 \\ -1 \\ -4 \\ 3 \end{bmatrix}$: column 2 is $-3$ times column 1. Sending $x_1 = 3,\ x_2 = 1$ kills column 1 and column 2 simultaneously:
$$A\begin{bmatrix} 3 \\ 1 \end{bmatrix} = 3\begin{bmatrix} 2 \\ -1 \\ -4 \\ 3 \end{bmatrix} + \begin{bmatrix} -6 \\ 3 \\ 12 \\ -9 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \\ 0 \\ 0 \end{bmatrix}.$$
So a nonzero null vector is $\begin{bmatrix} 3 \\ 1 \end{bmatrix}$ (the null space is the line spanned by it). A nonzero column vector is simply the first column.

$$\boxed{\begin{bmatrix} 3 \\ 1 \end{bmatrix}\in\text{Nul}\,A,\qquad \begin{bmatrix} 2 \\ -1 \\ -4 \\ 3 \end{bmatrix}\in\text{Col}\,A.}$$

---

### 4.5 THE DIMENSION OF VECTOR SPACE

For each subspace in Exercises 5 and 7, (a) find a basis, and (b) state the dimension.

**5.** $\left\{ \begin{bmatrix} a - 4b - 2c \\ 2a + 5b - 4c \\ -a + 2c \\ -3a + 7b + 6c \end{bmatrix} : a, b, c \text{ in } \mathbb{R} \right\}$

**Solution.** Write the general vector as a combination of $a$, $b$, $c$:
$$\begin{bmatrix} a - 4b - 2c \\ 2a + 5b - 4c \\ -a + 2c \\ -3a + 7b + 6c \end{bmatrix}
= a\begin{bmatrix} 1 \\ 2 \\ -1 \\ -3 \end{bmatrix} + b\begin{bmatrix} -4 \\ 5 \\ 0 \\ 7 \end{bmatrix} + c\begin{bmatrix} -2 \\ -4 \\ 2 \\ 6 \end{bmatrix}.$$
The third generator is redundant: $\begin{bmatrix} -2 \\ -4 \\ 2 \\ 6 \end{bmatrix} = -2\begin{bmatrix} 1 \\ 2 \\ -1 \\ -3 \end{bmatrix}$. The first two are not multiples of each other, so they are independent and span the subspace. (Row-reducing the $4\times 3$ matrix with these as columns gives pivots in columns $1$ and $2$ only, confirming rank $2$.)

$$\boxed{\text{(a) Basis } = \left\{ \begin{bmatrix} 1 \\ 2 \\ -1 \\ -3 \end{bmatrix},\ \begin{bmatrix} -4 \\ 5 \\ 0 \\ 7 \end{bmatrix} \right\}, \qquad \text{(b) } \dim = 2.}$$

---

**7.** $\left\{ (a, b, c) : a - 3b + c = 0,\ b - 2c = 0,\ 2b - c = 0 \right\}$

**Solution.** From $b - 2c = 0$ we get $b = 2c$. Substituting into $2b - c = 0$: $4c - c = 3c = 0$, hence $c = 0$, then $b = 0$, and the first equation gives $a = 3b - c = 0$. So the only vector in the set is $(0,0,0)$: the subspace is $\{\mathbf{0}\}$. Its basis is the empty set (it contains no nonzero vector), and by convention the empty set spans $\{\mathbf{0}\}$.

$$\boxed{\text{(a) Basis } = \varnothing, \qquad \text{(b) } \dim = 0.}$$

---

**9.** Find the dimension of the subspace $H$ of $\mathbb{R}^{2}$ spanned by $\begin{bmatrix} 2 \\ -5 \end{bmatrix}, \begin{bmatrix} -4 \\ 10 \end{bmatrix}, \begin{bmatrix} -3 \\ 6 \end{bmatrix}$.

**Solution.** $\begin{bmatrix} -4 \\ 10 \end{bmatrix} = -2\begin{bmatrix} 2 \\ -5 \end{bmatrix}$, so the second vector is redundant. The first and third are not scalar multiples of each other ($-3/2 \neq 6/(-5)$), so they are independent. Row-reducing the $2\times 3$ matrix $\begin{bmatrix} 2 & -4 & -3 \\ -5 & 10 & 6 \end{bmatrix}$ gives two pivots.

$$\boxed{\dim H = 2 \quad(\text{a basis is } \left\{ \begin{bmatrix} 2 \\ -5 \end{bmatrix}, \begin{bmatrix} -3 \\ 6 \end{bmatrix} \right\},\ H = \mathbb{R}^{2}).}$$

---

In Exercises 11, find the dimension of the subspace spanned by the given vectors.

**11.** $\begin{bmatrix} 1 \\ 0 \\ 2 \end{bmatrix}, \begin{bmatrix} 3 \\ 1 \\ 1 \end{bmatrix}, \begin{bmatrix} 9 \\ 4 \\ -2 \end{bmatrix}, \begin{bmatrix} -7 \\ -3 \\ 1 \end{bmatrix}$

**Solution.** Let $A$ have these as columns and row-reduce:
$$A = \begin{bmatrix} 1 & 3 & 9 & -7 \\ 0 & 1 & 4 & -3 \\ 2 & 1 & -2 & 1 \end{bmatrix}
\sim \begin{bmatrix} 1 & 3 & 9 & -7 \\ 0 & 1 & 4 & -3 \\ 0 & -5 & -20 & 15 \end{bmatrix}
\sim \begin{bmatrix} 1 & 3 & 9 & -7 \\ 0 & 1 & 4 & -3 \\ 0 & 0 & 0 & 0 \end{bmatrix},$$
since row 3 minus twice row 1 is $(0,-5,-20,15) = -5\,(0,1,4,-3)$. There are two pivots, so the rank is $2$; the first two columns are a basis and the other two are dependent:
$$\begin{bmatrix} 9 \\ 4 \\ -2 \end{bmatrix} = -3\begin{bmatrix} 1 \\ 0 \\ 2 \end{bmatrix} + 4\begin{bmatrix} 3 \\ 1 \\ 1 \end{bmatrix}, \qquad
\begin{bmatrix} -7 \\ -3 \\ 1 \end{bmatrix} = 2\begin{bmatrix} 1 \\ 0 \\ 2 \end{bmatrix} - 3\begin{bmatrix} 3 \\ 1 \\ 1 \end{bmatrix}.$$

$$\boxed{\dim\operatorname{Span}\{\mathbf{v}_1,\mathbf{v}_2,\mathbf{v}_3,\mathbf{v}_4\} = 2.}$$

---

### 4.6 RANK

In Exercises 1 and 3, assume that the matrix $A$ is row equivalent to $B$. Without calculations, list $\text{rank}\,A$ and $\dim\text{Nul}\,A$. Then find bases for $\text{Col}\,A$, $\text{Row}\,A$, and $\text{Nul}\,A$.

**1.** $A = \begin{bmatrix} 1 & -4 & 9 & -7 \\ -1 & 2 & -4 & 1 \\ 5 & -6 & 10 & 7 \end{bmatrix}, \quad B = \begin{bmatrix} 1 & 0 & -1 & 5 \\ 0 & -2 & 5 & -6 \\ 0 & 0 & 0 & 0 \end{bmatrix}$

**Solution.** $B$ has two nonzero rows, so $\text{rank}\,A = 2$ and $\dim\text{Nul}\,A = 4 - 2 = 2$.

*Basis for $\text{Row}\,A$:* the nonzero rows of $B$, namely $\begin{bmatrix} 1 \\ 0 \\ -1 \\ 5 \end{bmatrix}$ and $\begin{bmatrix} 0 \\ -2 \\ 5 \\ -6 \end{bmatrix}$ (equivalently, divide the second by $-2$).

*Basis for $\text{Col}\,A$:* the pivot columns of $B$ are columns $1$ and $2$, so take columns $1$ and $2$ of $A$: $\begin{bmatrix} 1 \\ -1 \\ 5 \end{bmatrix}$ and $\begin{bmatrix} -4 \\ 2 \\ -6 \end{bmatrix}$.

*Basis for $\text{Nul}\,A$:* from $B$, $x_1 - x_3 + 5x_4 = 0$ and $-2x_2 + 5x_3 - 6x_4 = 0$ with $x_3, x_4$ free, so $x_1 = x_3 - 5x_4$ and $x_2 = \tfrac52 x_3 - 3x_4$. Hence
$$\mathbf{x} = x_3\begin{bmatrix} 1 \\ 5/2 \\ 1 \\ 0 \end{bmatrix} + x_4\begin{bmatrix} -5 \\ -3 \\ 0 \\ 1 \end{bmatrix}.$$

$$\boxed{\text{rank}\,A = 2,\quad \dim\text{Nul}\,A = 2;\quad \text{Col}\,A:\left\{\begin{bmatrix} 1 \\ -1 \\ 5 \end{bmatrix},\begin{bmatrix} -4 \\ 2 \\ -6 \end{bmatrix}\right\};\quad \text{Nul}\,A:\left\{\begin{bmatrix} 2 \\ 5 \\ 2 \\ 0 \end{bmatrix},\begin{bmatrix} -5 \\ -3 \\ 0 \\ 1 \end{bmatrix}\right\}.}$$

---

**3.** $A = \begin{bmatrix} 2 & -3 & 6 & 2 & 5 \\ -2 & 3 & -3 & -3 & -4 \\ 4 & -6 & 9 & 5 & 9 \\ -2 & 3 & 3 & -4 & 1 \end{bmatrix}, \quad B = \begin{bmatrix} 2 & -3 & 6 & 2 & 5 \\ 0 & 0 & 3 & -1 & 1 \\ 0 & 0 & 0 & 1 & 3 \\ 0 & 0 & 0 & 0 & 0 \end{bmatrix}$

**Solution.** $B$ has three nonzero rows, so $\text{rank}\,A = 3$ and $\dim\text{Nul}\,A = 5 - 3 = 2$.

*Basis for $\text{Row}\,A$:* the three nonzero rows of $B$.

*Basis for $\text{Col}\,A$:* the pivots of $B$ are in columns $1, 3, 4$, so take columns $1, 3, 4$ of $A$: $\begin{bmatrix} 2 \\ -2 \\ 4 \\ -2 \end{bmatrix}$, $\begin{bmatrix} 6 \\ -3 \\ 9 \\ 3 \end{bmatrix}$, $\begin{bmatrix} 2 \\ -3 \\ 5 \\ -4 \end{bmatrix}$.

*Basis for $\text{Nul}\,A$:* write $B\mathbf{x} = \mathbf{0}$ with free variables $x_2, x_5$:
$$x_4 + 3x_5 = 0 \Rightarrow x_4 = -3x_5,\qquad 3x_3 - x_4 + x_5 = 0 \Rightarrow x_3 = \tfrac{x_4 - x_5}{3} = -\tfrac43 x_5,$$
$$2x_1 - 3x_2 + 6x_3 + 2x_4 + 5x_5 = 0 \Rightarrow x_1 = \tfrac32 x_2 + \tfrac92 x_5.$$
Taking $(x_2,x_5) = (2,0)$ and $(0,6)$ gives the integer vectors $\begin{bmatrix} 3 \\ 2 \\ 0 \\ 0 \\ 0 \end{bmatrix}$ and $\begin{bmatrix} 27 \\ 0 \\ -8 \\ -18 \\ 6 \end{bmatrix}$.

$$\boxed{\text{rank}\,A = 3,\quad \dim\text{Nul}\,A = 2;\quad \text{Nul}\,A:\left\{\begin{bmatrix} 3 \\ 2 \\ 0 \\ 0 \\ 0 \end{bmatrix},\begin{bmatrix} 27 \\ 0 \\ -8 \\ -18 \\ 6 \end{bmatrix}\right\}.}$$

---

**5.** If a $3 \times 8$ matrix $A$ has rank $3$, find $\dim\text{Nul}\,A$, $\dim\text{Row}\,A$, and $\text{rank}\,A^{T}$.

**Solution.** $A$ has $8$ columns, and the Rank Theorem gives $\dim\text{Nul}\,A = 8 - \text{rank}\,A = 8 - 3 = 5$. The row space has dimension equal to the rank, and $\text{rank}\,A^{T} = \text{rank}\,A$ because $A^T$ has the same number of pivots.

$$\boxed{\dim\text{Nul}\,A = 5,\qquad \dim\text{Row}\,A = 3,\qquad \text{rank}\,A^{T} = 3.}$$

---

**7.** Suppose a $5 \times 6$ matrix $A$ has four pivot columns. What is $\dim\text{Nul}\,A$? Is $\text{Col}\,A = \mathbb{R}^{4}$? Why or why not?

**Solution.** Four pivot columns means $\text{rank}\,A = 4$, so $\dim\text{Nul}\,A = 6 - 4 = 2$. The column space is a $4$-dimensional subspace of $\mathbb{R}^{5}$ (there are five rows), so it cannot equal $\mathbb{R}^{4}$: it is not even a subset of $\mathbb{R}^{4}$. A $4$-dimensional subspace of $\mathbb{R}^{5}$ is a hyperplane through the origin, and $\mathbb{R}^{4}$ is not a subspace of $\mathbb{R}^{5}$.

$$\boxed{\dim\text{Nul}\,A = 2;\quad \text{Col}\,A \neq \mathbb{R}^{4}\ \text{(it is a 4-dimensional subspace of } \mathbb{R}^{5}\text{)}.}$$

---

**9.** If the null space of a $7 \times 6$ matrix $A$ is $5$-dimensional, what is the dimension of the column space of $A$?

**Solution.** There are $n = 6$ columns, so by the Rank Theorem $\text{rank}\,A = 6 - \dim\text{Nul}\,A = 6 - 5 = 1$. The column space dimension equals the rank.

$$\boxed{\dim\text{Col}\,A = 1.}$$

---

**11.** If the null space of a $5 \times 6$ matrix $A$ is $4$-dimensional, what is the dimension of the row space of $A$?

**Solution.** $n = 6$ columns, so $\text{rank}\,A = 6 - 4 = 2$. The row space has dimension equal to the rank.

$$\boxed{\dim\text{Row}\,A = 2.}$$

---

**13.** If $A$ is a $4 \times 3$ matrix, what is the largest possible dimension of the row space of $A$? If $A$ is a $3 \times 4$ matrix, what is the largest possible dimension of the row space of $A$? Explain.

**Solution.** The row space of $A$ is spanned by its rows, so its dimension is at most the number of rows; it is also equal to the rank, which is at most the number of columns (each pivot sits in a distinct column). Hence $\dim\text{Row}\,A \le \min(\text{rows}, \text{columns})$, and this bound is attained by a matrix with a pivot in every possible position.

For $4\times 3$: $\min(4,3) = 3$. For $3\times 4$: $\min(3,4) = 3$.

$$\boxed{\text{Largest } \dim\text{Row}\,A = 3 \text{ for } 4\times 3, \qquad \text{largest } \dim\text{Row}\,A = 3 \text{ for } 3\times 4.}$$

---

**15.** If $A$ is a $6 \times 4$ matrix, what is the smallest possible dimension of $\text{Nul}\,A$?

**Solution.** $\dim\text{Nul}\,A = 4 - \text{rank}\,A$, minimised by making the rank as large as possible. Since $A$ has only $4$ columns, $\text{rank}\,A \le 4$, and rank $4$ is attainable (e.g. $A$ with a pivot in each column). So the smallest possible nullity is $4 - 4 = 0$.

$$\boxed{\min \dim\text{Nul}\,A = 0.}$$

---

**31.** Verify that $\text{rank}\,\mathbf{u}\mathbf{v}^{T} \le 1$ if $\mathbf{u} = \begin{bmatrix} 2 \\ -3 \\ 5 \end{bmatrix}$ and $\mathbf{v} = \begin{bmatrix} a \\ b \\ c \end{bmatrix}$.

**Solution.** Multiply out:
$$\mathbf{u}\mathbf{v}^{T} = \begin{bmatrix} 2 \\ -3 \\ 5 \end{bmatrix}\begin{bmatrix} a & b & c \end{bmatrix}
= \begin{bmatrix} 2a & 2b & 2c \\ -3a & -3b & -3c \\ 5a & 5b & 5c \end{bmatrix}.$$
Every row is a scalar multiple of $\mathbf{v}^{T} = \begin{bmatrix} a & b & c \end{bmatrix}$ (namely $2\mathbf{v}^T$, $-3\mathbf{v}^T$, $5\mathbf{v}^T$), so the row space is contained in $\operatorname{Span}\{\mathbf{v}^T\}$, a space of dimension at most $1$. Therefore $\text{rank}\,\mathbf{u}\mathbf{v}^{T} \le 1$; if $\mathbf{v} = \mathbf{0}$ the product is the zero matrix and the rank is $0$, and if $\mathbf{v}\neq\mathbf{0}$ and $\mathbf{u}\neq\mathbf{0}$ the rank is exactly $1$. Columns behave the same way (each column is a multiple of $\mathbf{u}$).

$$\boxed{\text{rank}\,\mathbf{u}\mathbf{v}^{T} \le 1 \quad(\text{here } =1 \text{ whenever } \mathbf{v}\neq\mathbf{0}).}$$

---

**32.** Let $\mathbf{u} = \begin{bmatrix} 1 \\ 2 \end{bmatrix}$. Find $\mathbf{v}$ in $\mathbb{R}^{3}$ such that $\begin{bmatrix} 1 & -3 & 4 \\ 2 & -6 & 8 \end{bmatrix} = \mathbf{u}\mathbf{v}^{T}$.

**Solution.** For $\mathbf{u} = \begin{bmatrix} 1 \\ 2 \end{bmatrix}$ and $\mathbf{v} = \begin{bmatrix} v_1 \\ v_2 \\ v_3 \end{bmatrix}$,
$$\mathbf{u}\mathbf{v}^{T} = \begin{bmatrix} v_1 & v_2 & v_3 \\ 2v_1 & 2v_2 & 2v_3 \end{bmatrix}.$$
The first row must be $\begin{bmatrix} 1 & -3 & 4 \end{bmatrix}$, so $v_1 = 1$, $v_2 = -3$, $v_3 = 4$; the second row is then automatically $\begin{bmatrix} 2 & -6 & 8 \end{bmatrix}$, which matches.

$$\boxed{\mathbf{v} = \begin{bmatrix} 1 \\ -3 \\ 4 \end{bmatrix}.}$$
