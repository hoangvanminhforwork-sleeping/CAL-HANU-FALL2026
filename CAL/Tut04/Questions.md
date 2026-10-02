# PROBLEM SET 4. DETERMINANTS

## 3.1 INTRODUCTION TO DETERMINANTS

Compute the determinants in Exercises 1-8 using a cofactor expansion across the first row. In Exercises 1-4, also compute the determinant by a cofactor expansion down the second column.

**1.** $\begin{vmatrix} 3 & 0 & 4 \\ 2 & 3 & 2 \\ 0 & 5 & -1 \end{vmatrix}$

**2.** $\begin{vmatrix} 0 & 4 & 1 \\ 5 & -3 & 0 \\ 2 & 3 & 1 \end{vmatrix}$

Compute the determinants in Exercises 9-14 by cofactor expansions. At each step, choose a row or column that involves the least amount of computation.

**9.** $\begin{vmatrix} 4 & 0 & 0 & 5 \\ 1 & 7 & 2 & -5 \\ 3 & 0 & 0 & 0 \\ 8 & 3 & 1 & 7 \end{vmatrix}$

**10.** $\begin{vmatrix} 1 & -2 & 5 & 2 \\ 0 & 0 & 3 & 0 \\ 2 & -4 & -3 & 5 \\ 2 & 0 & 3 & 5 \end{vmatrix}$

**12.** $\begin{vmatrix} 3 & 0 & 0 & 0 \\ 7 & -2 & 0 & 0 \\ 2 & 6 & 3 & 0 \\ 3 & -8 & 4 & -3 \end{vmatrix}$

**13.** $\begin{vmatrix} 4 & 0 & -7 & 3 & -5 \\ 0 & 0 & 2 & 0 & 0 \\ 7 & 3 & -6 & 4 & -8 \\ 5 & 0 & 5 & 2 & -3 \\ 0 & 0 & 9 & -1 & 2 \end{vmatrix}$

The expansion of a $3 \times 3$ determinant can be remembered by the following device. Write a second copy of the first two columns to the right of the matrix, and compute the determinant by multiplying entries on six diagonals:

![Problem13And24Between](Problem13And24Between.png)

In Exercises 24, explore the effect of an elementary row operation on the determinant of a matrix. In each case, state the row operation and describe how it affects the determinant.

**24.** $\begin{bmatrix} 1 & 0 & 1 \\ -3 & 4 & -4 \\ 2 & -3 & 1 \end{bmatrix}, \begin{bmatrix} k & 0 & k \\ -3 & 4 & -4 \\ 2 & -3 & 1 \end{bmatrix}$

In Exercises 33-36, verify that $\det EA = (\det E)(\det A)$, where $E$ is the elementary matrix shown and $A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$.

**34.** $\begin{bmatrix} 1 & 0 \\ k & 1 \end{bmatrix}$

**35.** $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$

## 3.2 PROPERTIES OF DETERMINANTS

Find the determinants in Exercises 5-10 by row reduction to echelon form.

**5.** $\begin{vmatrix} 1 & 5 & -4 \\ -1 & -4 & 5 \\ -2 & -8 & 7 \end{vmatrix}$

**7.** $\begin{vmatrix} 1 & 3 & 0 & 2 \\ -2 & -5 & 7 & 4 \\ 3 & 5 & 2 & 1 \\ 1 & -1 & 2 & -3 \end{vmatrix}$

**8.** $\begin{vmatrix} 1 & 3 & 2 & -4 \\ 0 & 1 & 2 & -5 \\ 2 & 7 & 6 & -3 \\ -3 & -10 & -7 & 2 \end{vmatrix}$

**10.** $\begin{vmatrix} 1 & 3 & -1 & 0 & -2 \\ 0 & 2 & -4 & -2 & -6 \\ -2 & -6 & 2 & 3 & 10 \\ 1 & 5 & -6 & 2 & -3 \\ 0 & 2 & -4 & 5 & 9 \end{vmatrix}$

Combine the methods of row reduction and cofactor expansion to compute the determinants in Exercises 11-13.

**11.** $\begin{vmatrix} 3 & 4 & -3 & -1 \\ 3 & 0 & 1 & -3 \\ -6 & 0 & -4 & 3 \\ 6 & 8 & -4 & -1 \end{vmatrix}$

**12.** $\begin{vmatrix} -1 & 2 & 3 & 0 \\ 3 & 4 & 3 & 0 \\ 11 & 4 & 6 & 6 \\ 4 & 2 & 4 & 3 \end{vmatrix}$

**13.** $\begin{vmatrix} 2 & 5 & 4 & 1 \\ 4 & 7 & 6 & 2 \\ 6 & -2 & -4 & 0 \\ -6 & 7 & 7 & 0 \end{vmatrix}$

Find the determinants in Exercises 15-20, where

$$\begin{vmatrix} a & b & c \\ d & e & f \\ g & h & i \end{vmatrix} = 7$$

**15.** $\begin{vmatrix} a & b & c \\ d & e & f \\ 3g & 3h & 3i \end{vmatrix}$

**17.** $\begin{vmatrix} a+d & b+e & c+f \\ d & e & f \\ g & h & i \end{vmatrix}$

**18.** $\begin{vmatrix} d & e & f \\ a & b & c \\ g & h & i \end{vmatrix}$

**19.** $\begin{vmatrix} a & b & c \\ 2d+a & 2e+b & 2f+c \\ g & h & i \end{vmatrix}$

**20.** $\begin{vmatrix} a & b & c \\ d+3g & e+3h & f+3i \\ g & h & i \end{vmatrix}$

In Exercises 21-23, use determinants to find out if the matrix is invertible.

**22.** $\begin{bmatrix} 5 & 1 & -1 \\ 1 & -3 & -2 \\ 0 & 5 & 3 \end{bmatrix}$

**23.** $\begin{bmatrix} 2 & 0 & 0 & 6 \\ 1 & -7 & -5 & 0 \\ 3 & 8 & 6 & 0 \\ 0 & 7 & 5 & 4 \end{bmatrix}$

In Exercises 24-26, use determinants to decide if the set of vectors is linearly independent.

**24.** $\begin{bmatrix} 4 \\ 6 \\ 2 \end{bmatrix}, \begin{bmatrix} -7 \\ 0 \\ 7 \end{bmatrix}, \begin{bmatrix} -3 \\ -5 \\ -2 \end{bmatrix}$

**26.** $\begin{bmatrix} 3 \\ 5 \\ -6 \\ 4 \end{bmatrix}, \begin{bmatrix} 2 \\ -6 \\ 0 \\ 7 \end{bmatrix}, \begin{bmatrix} -2 \\ -1 \\ 3 \\ 0 \end{bmatrix}, \begin{bmatrix} 0 \\ 0 \\ 0 \\ -2 \end{bmatrix}$

In Exercises 27 and 28, $A$ and $B$ are $n \times n$ matrices. Mark each statement True or False. Justify each answer.

**29.** Compute $\det B^4$, where $B = \begin{bmatrix} 1 & 0 & 1 \\ 1 & 1 & 2 \\ 1 & 2 & 1 \end{bmatrix}$.

In Exercises 31, mention an appropriate theorem in your explanation.

**31.** Show that if $A$ is invertible, then $\det A^{-1} = \frac{1}{\det A}$.

## 3.3 CRAMER'S RULE, VOLUME

Use Cramer's rule to compute the solutions of the systems in Exercises 5, 6.

**5.**
$$\begin{aligned} x_1 + x_2 &= 3 \\ -3x_1 + 2x_3 &= 0 \\ x_2 - 2x_3 &= 2 \end{aligned}$$

**6.**
$$\begin{aligned} x_1 + 3x_2 + x_3 &= 4 \\ -x_1 + 2x_3 &= 2 \\ 3x_1 + x_2 &= 2 \end{aligned}$$

In Exercises 7-8, determine the value of the parameter $s$ for which the system has a unique solution, and describe the solution.

**7.**
$$\begin{aligned} 6sx_1 + 4x_2 &= 5 \\ 9x_1 + 2sx_2 &= -2 \end{aligned}$$

**8.**
$$\begin{aligned} 3sx_1 + 5x_2 &= 3 \\ 12x_1 + 5sx_2 &= 2 \end{aligned}$$

In Exercises 11-16, compute the adjugate of the given matrix, and then use Theorem 8 to give the inverse of the matrix.

**11.** $\begin{bmatrix} 0 & -2 & -1 \\ 5 & 0 & 0 \\ -1 & 1 & 1 \end{bmatrix}$

**12.** $\begin{bmatrix} 1 & 1 & 3 \\ -2 & 2 & 1 \\ 0 & 1 & 1 \end{bmatrix}$

**17.** Show that if $A$ is $2 \times 2$, then Theorem 8 gives the same formula for $A^{-1}$ as that given by Theorem 4 in Section 2.2.

**18.** Suppose that all the entries in $A$ are integers and $\det A = 1$. Explain why all the entries in $A^{-1}$ are integers.

# CHAPTER 3 SUPPLEMENTARY EXERCISES

Use row operations to show that the determinants in Exercises 3, 4 are all zero.

**3.** $\begin{vmatrix} 1 & a & b+c \\ 1 & b & a+c \\ 1 & c & a+b \end{vmatrix}$

**4.** $\begin{vmatrix} a & b & c \\ a+x & b+x & c+x \\ a+y & b+y & c+y \end{vmatrix}$

Compute the determinants in Exercises 5 and 6.

**5.** $\begin{vmatrix} 9 & 1 & 9 & 9 & 9 \\ 9 & 0 & 9 & 9 & 2 \\ 4 & 0 & 0 & 5 & 0 \\ 9 & 0 & 3 & 9 & 0 \\ 6 & 0 & 0 & 7 & 0 \end{vmatrix}$

**7.** Show that the equation of the line in $\mathbb{R}^2$ through distinct points $(x_1, y_1)$ and $(x_2, y_2)$ can be written as $\det \begin{bmatrix} 1 & x & y \\ 1 & x_1 & y_1 \\ 1 & x_2 & y_2 \end{bmatrix} = 0$

Exercises 9 concern determinants of the following Vandermonde matrices.

$$T = \begin{bmatrix} 1 & a & a^2 \\ 1 & b & b^2 \\ 1 & c & c^2 \end{bmatrix}, V(t) = \begin{bmatrix} 1 & t & t^2 & t^3 \\ 1 & x_1 & x_1^2 & x_1^3 \\ 1 & x_2 & x_2^2 & x_2^3 \\ 1 & x_3 & x_3^2 & x_3^3 \end{bmatrix}$$

**9.** Use row operations to show that $\det T = (b-a)(c-a)(c-b)$

**13.** Show that if $A$ is invertible, then $\operatorname{adj} A$ is invertible, and $(\operatorname{adj} A)^{-1} = \frac{1}{\det A} A$
[Hint: Given matrices $B$ and $C$, what calculation(s) would show that $C$ is the inverse of $B$?]