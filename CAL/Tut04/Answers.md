# PROBLEM SET 4 — DETERMINANTS (Solutions)

---

## 3.1 INTRODUCTION TO DETERMINANTS

**1.** $\begin{vmatrix} 3 & 0 & 4 \\ 2 & 3 & 2 \\ 0 & 5 & -1 \end{vmatrix}$

**Across the first row:**
$$\det = 3\begin{vmatrix}3&2\\5&-1\end{vmatrix} - 0\begin{vmatrix}2&2\\0&-1\end{vmatrix} + 4\begin{vmatrix}2&3\\0&5\end{vmatrix}$$
$$= 3(3\cdot(-1) - 2\cdot5) + 4(2\cdot5 - 3\cdot0) = 3(-13) + 4(10) = -39 + 40 = \boxed{1}$$

**Down the second column:**
$$\det = -0\begin{vmatrix}2&2\\0&-1\end{vmatrix} + 3\begin{vmatrix}3&4\\0&-1\end{vmatrix} - 5\begin{vmatrix}3&4\\2&2\end{vmatrix}$$
$$= 3(3\cdot(-1)-4\cdot0) - 5(3\cdot2-4\cdot2) = 3(-3) - 5(-2) = -9 + 10 = \boxed{1}$$

Both expansions confirm $\det = 1$.

---

**2.** $\begin{vmatrix} 0 & 4 & 1 \\ 5 & -3 & 0 \\ 2 & 3 & 1 \end{vmatrix}$

**Across the first row:**
$$\det = 0\begin{vmatrix}-3&0\\3&1\end{vmatrix} - 4\begin{vmatrix}5&0\\2&1\end{vmatrix} + 1\begin{vmatrix}5&-3\\2&3\end{vmatrix}$$
$$= -4(5\cdot1-0\cdot2) + (5\cdot3-(-3)\cdot2) = -4(5) + (15+6) = -20 + 21 = \boxed{1}$$

**Down the second column:**
$$\det = -4\begin{vmatrix}5&0\\2&1\end{vmatrix} + (-3)\begin{vmatrix}0&1\\2&1\end{vmatrix} - 3\begin{vmatrix}0&1\\5&0\end{vmatrix}$$
$$= -4(5) - 3(0-2) - 3(0-5) = -20 + 6 + 15 = \boxed{1}$$

Both expansions confirm $\det = 1$.

---

**9.** $\begin{vmatrix} 4 & 0 & 0 & 5 \\ 1 & 7 & 2 & -5 \\ 3 & 0 & 0 & 0 \\ 8 & 3 & 1 & 7 \end{vmatrix}$

Row 3 has three zeros, so expand across row 3. The only nonzero entry is $a_{31}=3$:
$$\det = 3\begin{vmatrix}0&0&5\\7&2&-5\\3&1&7\end{vmatrix}$$

Now expand the sub-determinant across its first row (which is $0,0,5$):
$$\begin{vmatrix}0&0&5\\7&2&-5\\3&1&7\end{vmatrix} = 5\begin{vmatrix}7&2\\3&1\end{vmatrix} = 5(7\cdot1-2\cdot3)=5(1)=5$$

$$\det = 3\cdot5 = \boxed{15}$$

---

**10.** $\begin{vmatrix} 1 & -2 & 5 & 2 \\ 0 & 0 & 3 & 0 \\ 2 & -4 & -3 & 5 \\ 2 & 0 & 3 & 5 \end{vmatrix}$

Row 2 has three zeros; the only nonzero entry is $a_{23}=3$. Expand across row 2:
$$C_{23}=(-1)^{2+3}\begin{vmatrix}1&-2&2\\2&-4&5\\2&0&5\end{vmatrix} = -\begin{vmatrix}1&-2&2\\2&-4&5\\2&0&5\end{vmatrix}$$

$$\begin{vmatrix}1&-2&2\\2&-4&5\\2&0&5\end{vmatrix} = 1\begin{vmatrix}-4&5\\0&5\end{vmatrix}-(-2)\begin{vmatrix}2&5\\2&5\end{vmatrix}+2\begin{vmatrix}2&-4\\2&0\end{vmatrix}$$
$$= (-20-0)+2(10-10)+2(0+8) = -20 + 0 + 16 = -4$$

$$\det = 3\cdot(-(-4)) = \boxed{12}$$

---

**12.** $\begin{vmatrix} 3 & 0 & 0 & 0 \\ 7 & -2 & 0 & 0 \\ 2 & 6 & 3 & 0 \\ 3 & -8 & 4 & -3 \end{vmatrix}$

This is a lower-triangular matrix, so the determinant is the product of the diagonal entries:
$$\det = 3\cdot(-2)\cdot3\cdot(-3) = \boxed{54}$$

---

**13.** $\begin{vmatrix} 4 & 0 & -7 & 3 & -5 \\ 0 & 0 & 2 & 0 & 0 \\ 7 & 3 & -6 & 4 & -8 \\ 5 & 0 & 5 & 2 & -3 \\ 0 & 0 & 9 & -1 & 2 \end{vmatrix}$

Row 2 has four zeros; the only nonzero entry is $a_{23}=2$. Expand across row 2:
$$C_{23}=(-1)^{2+3}M_{23}=-M_{23},\quad M_{23}=\begin{vmatrix}4&0&3&-5\\7&3&4&-8\\5&0&2&-3\\0&0&-1&2\end{vmatrix}$$

Column 2 of $M_{23}$ is $(0,3,0,0)$, so expand along it (only $a_{22}=3$):
$$M_{23}=3\begin{vmatrix}4&3&-5\\5&2&-3\\0&-1&2\end{vmatrix}$$
$$=3\big[4(2\cdot2-(-3)(-1))-3(5\cdot2-(-3)\cdot0)+(-5)(5\cdot(-1)-2\cdot0)\big]$$
$$=3\big[4(1)-3(10)-5(-5)\big]=3(4-30+25)=3(-1)=-3$$

$$\det = a_{23}C_{23} = 2\cdot\big(-(-3)\big) = \boxed{6}$$

---

**24.** $\begin{bmatrix} 1 & 0 & 1 \\ -3 & 4 & -4 \\ 2 & -3 & 1 \end{bmatrix}$, $\begin{bmatrix} k & 0 & k \\ -3 & 4 & -4 \\ 2 & -3 & 1 \end{bmatrix}$

The second matrix is obtained from the first by the row operation **$k\cdot R_1 \to R_1$** (multiplying row 1 by $k$). Multiplying a single row by $k$ multiplies the determinant by $k$:
$$\det B = k\,\det A$$

$$\det A = \begin{vmatrix}1&0&1\\-3&4&-4\\2&-3&1\end{vmatrix} = 1(4\cdot1-(-4)(-3)) + 1((-3)(-3)-4\cdot2) = (4-12)+(9-8) = -8+1 = -7$$

$$\det A = -7,\qquad \det B = \boxed{-7k}$$

---

**34.** $E=\begin{bmatrix}1&0\\k&1\end{bmatrix}$, $A=\begin{bmatrix}a&b\\c&d\end{bmatrix}$

$\det E = 1\cdot1-0\cdot k = 1$

$$EA=\begin{bmatrix}1&0\\k&1\end{bmatrix}\begin{bmatrix}a&b\\c&d\end{bmatrix}=\begin{bmatrix}a&b\\ka+c&kb+d\end{bmatrix}$$
$$\det(EA)=a(kb+d)-b(ka+c)=akb+ad-bka-bc=ad-bc=\det A$$

$$(\det E)(\det A)=1(ad-bc)=ad-bc$$

Therefore $\det(EA)=\det A=(\det E)(\det A)$. ✔

---

**35.** $E=\begin{bmatrix}0&1\\1&0\end{bmatrix}$, $A=\begin{bmatrix}a&b\\c&d\end{bmatrix}$

$\det E = 0\cdot0-1\cdot1 = -1$

$$EA=\begin{bmatrix}0&1\\1&0\end{bmatrix}\begin{bmatrix}a&b\\c&d\end{bmatrix}=\begin{bmatrix}c&d\\a&b\end{bmatrix}$$
$$\det(EA)=c\cdot b-d\cdot a=cb-ad=-(ad-bc)=-\det A$$

$$(\det E)(\det A)=(-1)(ad-bc)=-(ad-bc)$$

Therefore $\det(EA)=-(\det A)=(\det E)(\det A)$. ✔
---

## 3.2 PROPERTIES OF DETERMINANTS

**5.** $\begin{vmatrix} 1 & 5 & -4 \\ -1 & -4 & 5 \\ -2 & -8 & 7 \end{vmatrix}$

Reduce to echelon form using row replacements (each leaves the determinant unchanged):
$$\begin{bmatrix}1&5&-4\\-1&-4&5\\-2&-8&7\end{bmatrix}
\xrightarrow{R_2+R_1}\begin{bmatrix}1&5&-4\\0&1&1\\-2&-8&7\end{bmatrix}
\xrightarrow{R_3+2R_1}\begin{bmatrix}1&5&-4\\0&1&1\\0&2&-1\end{bmatrix}
\xrightarrow{R_3-2R_2}\begin{bmatrix}1&5&-4\\0&1&1\\0&0&-3\end{bmatrix}$$

The result is upper triangular:
$$\det = 1\cdot1\cdot(-3) = \boxed{-3}$$

---

**7.** $\begin{vmatrix} 1 & 3 & 0 & 2 \\ -2 & -5 & 7 & 4 \\ 3 & 5 & 2 & 1 \\ 1 & -1 & 2 & -3 \end{vmatrix}$

$$\begin{bmatrix}1&3&0&2\\-2&-5&7&4\\3&5&2&1\\1&-1&2&-3\end{bmatrix}
\xrightarrow{R_2+2R_1}\begin{bmatrix}1&3&0&2\\0&1&7&8\\3&5&2&1\\1&-1&2&-3\end{bmatrix}$$
$$\xrightarrow{R_3-3R_1,\ R_4-R_1}\begin{bmatrix}1&3&0&2\\0&1&7&8\\0&-4&2&-5\\0&-4&2&-5\end{bmatrix}$$

Rows 3 and 4 are identical, so the determinant is zero:
$$\det = \boxed{0}$$

---

**8.** $\begin{vmatrix} 1 & 3 & 2 & -4 \\ 0 & 1 & 2 & -5 \\ 2 & 7 & 6 & -3 \\ -3 & -10 & -7 & 2 \end{vmatrix}$

$$\begin{bmatrix}1&3&2&-4\\0&1&2&-5\\2&7&6&-3\\-3&-10&-7&2\end{bmatrix}
\xrightarrow{R_3-2R_1,\ R_4+3R_1}\begin{bmatrix}1&3&2&-4\\0&1&2&-5\\0&1&2&5\\0&-1&-1&-10\end{bmatrix}$$
$$\xrightarrow{R_3-R_2,\ R_4+R_2}\begin{bmatrix}1&3&2&-4\\0&1&2&-5\\0&0&0&10\\0&0&1&-15\end{bmatrix}
\xrightarrow{R_3\leftrightarrow R_4}\begin{bmatrix}1&3&2&-4\\0&1&2&-5\\0&0&1&-15\\0&0&0&10\end{bmatrix}$$

One row swap changes the sign; the matrix is now upper triangular:
$$\det = (-1)(1\cdot1\cdot1\cdot10) = \boxed{-10}$$

---

**10.** $\begin{vmatrix} 1 & 3 & -1 & 0 & -2 \\ 0 & 2 & -4 & -2 & -6 \\ -2 & -6 & 2 & 3 & 10 \\ 1 & 5 & -6 & 2 & -3 \\ 0 & 2 & -4 & 5 & 9 \end{vmatrix}$

Perform row replacements (determinant unchanged):
$$\xrightarrow{R_3+2R_1,\ R_4-R_1}\begin{bmatrix}1&3&-1&0&-2\\0&2&-4&-2&-6\\0&0&0&3&6\\0&2&-5&2&-1\\0&2&-4&5&9\end{bmatrix}$$
$$\xrightarrow{R_4-R_2,\ R_5-R_2}\begin{bmatrix}1&3&-1&0&-2\\0&2&-4&-2&-6\\0&0&0&3&6\\0&0&-1&4&5\\0&0&0&7&15\end{bmatrix}
\xrightarrow{R_3\leftrightarrow R_4}\begin{bmatrix}1&3&-1&0&-2\\0&2&-4&-2&-6\\0&0&-1&4&5\\0&0&0&3&6\\0&0&0&7&15\end{bmatrix}$$
$$\xrightarrow{R_5-\tfrac{7}{3}R_4}\begin{bmatrix}1&3&-1&0&-2\\0&2&-4&-2&-6\\0&0&-1&4&5\\0&0&0&3&6\\0&0&0&0&1\end{bmatrix}$$

One row swap; diagonal product $1\cdot2\cdot(-1)\cdot3\cdot1=-6$:
$$\det = (-1)(-6) = \boxed{6}$$
---

**11.** $\begin{vmatrix} 3 & 4 & -3 & -1 \\ 3 & 0 & 1 & -3 \\ -6 & 0 & -4 & 3 \\ 6 & 8 & -4 & -1 \end{vmatrix}$

Reduce then expand along the first column:
$$\xrightarrow{R_2-R_1,\ R_3+2R_1,\ R_4-2R_1}\begin{bmatrix}3&4&-3&-1\\0&-4&4&-2\\0&8&-10&1\\0&0&2&1\end{bmatrix}$$

Expanding along column 1 ($3$ is the only nonzero entry):
$$\det=3\begin{vmatrix}-4&4&-2\\8&-10&1\\0&2&1\end{vmatrix}$$
$$=3\Big[(-4)(-10\cdot1-1\cdot2)-4(8\cdot1-1\cdot0)+(-2)(8\cdot2-(-10)\cdot0)\Big]$$
$$=3\big[(-4)(-12)-4(8)-2(16)\big]=3(48-32-32)=3(-16)=-48$$
$$\det = \boxed{-48}$$

*(Alternatively $R_3+2R_2$ and $R_4+R_3$ give an upper-triangular matrix with diagonal $3\cdot(-4)\cdot(-2)\cdot(-2)=-48$.)*

---

**12.** $\begin{vmatrix} -1 & 2 & 3 & 0 \\ 3 & 4 & 3 & 0 \\ 11 & 4 & 6 & 6 \\ 4 & 2 & 4 & 3 \end{vmatrix}$

Reduce then expand along column 1:
$$\xrightarrow{R_2+3R_1,\ R_3+11R_1,\ R_4+4R_1}\begin{bmatrix}-1&2&3&0\\0&10&12&0\\0&26&39&6\\0&10&16&3\end{bmatrix}$$

Expanding along column 1: $\det=(-1)\begin{vmatrix}10&12&0\\26&39&6\\10&16&3\end{vmatrix}$
$$= -1\Big[10(39\cdot3-6\cdot16)-12(26\cdot3-6\cdot10)+0\Big]$$
$$= -1\big[10(117-96)-12(78-60)\big]=-1\big[10(21)-12(18)\big]=-1(210-216)=6$$
$$\det = \boxed{6}$$

---

**13.** $\begin{vmatrix} 2 & 5 & 4 & 1 \\ 4 & 7 & 6 & 2 \\ 6 & -2 & -4 & 0 \\ -6 & 7 & 7 & 0 \end{vmatrix}$

Column 4 is $(1,2,0,0)$, so expand along it: $\det=1\cdot C_{14}+2\cdot C_{24}$.
$$C_{14}=(-1)^{1+4}\begin{vmatrix}4&7&6\\6&-2&-4\\-6&7&7\end{vmatrix},\qquad C_{24}=(-1)^{2+4}\begin{vmatrix}2&5&4\\6&-2&-4\\-6&7&7\end{vmatrix}$$

$$M_{14}=4(-14+28)-7(42-24)+6(42-12)=4(14)-7(18)+6(30)=56-126+180=110$$
$$M_{24}=2(-14+28)-5(42-24)+4(42-12)=2(14)-5(18)+4(30)=28-90+120=58$$

$$\det = -110 + 2(58) = -110+116 = \boxed{6}$$

---

**15.** $\begin{vmatrix} a & b & c \\ d & e & f \\ 3g & 3h & 3i \end{vmatrix}$

Row 3 has been multiplied by $3$. Multiplying one row by a constant multiplies the determinant by that constant:
$$\det = 3\begin{vmatrix}a&b&c\\d&e&f\\g&h&i\end{vmatrix} = 3\cdot7 = \boxed{21}$$

---

**17.** $\begin{vmatrix} a+d & b+e & c+f \\ d & e & f \\ g & h & i \end{vmatrix}$

Row 1 equals (row 1) + (row 2) of the original matrix. Adding a multiple of one row to another does not change the determinant, and a matrix with two equal rows has determinant $0$:
$$\det = \begin{vmatrix}a&b&c\\d&e&f\\g&h&i\end{vmatrix} + \begin{vmatrix}d&e&f\\d&e&f\\g&h&i\end{vmatrix} = 7 + 0 = \boxed{7}$$

---

**18.** $\begin{vmatrix} d & e & f \\ a & b & c \\ g & h & i \end{vmatrix}$

Rows 1 and 2 have been interchanged. A single row swap changes the sign of the determinant:
$$\det = -7 = \boxed{-7}$$

---

**19.** $\begin{vmatrix} a & b & c \\ 2d+a & 2e+b & 2f+c \\ g & h & i \end{vmatrix}$

Row 2 equals $2\cdot(\text{row 2}) + (\text{row 1})$. Multiplying the row by $2$ gives $2\cdot7$, and adding a multiple of row 1 does not change the determinant:
$$\det = 2\begin{vmatrix}a&b&c\\d&e&f\\g&h&i\end{vmatrix} + 0 = 2\cdot7 = \boxed{14}$$

---

**20.** $\begin{vmatrix} a & b & c \\ d+3g & e+3h & f+3i \\ g & h & i \end{vmatrix}$

Row 2 equals (row 2) + $3\cdot(\text{row 3})$. Adding a multiple of one row to another does not change the determinant:
$$\det = 7 = \boxed{7}$$
---

**22.** $\begin{bmatrix} 5 & 1 & -1 \\ 1 & -3 & -2 \\ 0 & 5 & 3 \end{bmatrix}$

$$\det = 5\begin{vmatrix}-3&-2\\5&3\end{vmatrix} - 1\begin{vmatrix}1&-2\\0&3\end{vmatrix} + (-1)\begin{vmatrix}1&-3\\0&5\end{vmatrix}$$
$$= 5(-9+10) - (3-0) - (5-0) = 5(1)-3-5 = 5-8 = -3\neq 0$$

Since $\det A = -3 \neq 0$, the matrix **is invertible**.

---

**23.** $\begin{bmatrix} 2 & 0 & 0 & 6 \\ 1 & -7 & -5 & 0 \\ 3 & 8 & 6 & 0 \\ 0 & 7 & 5 & 4 \end{bmatrix}$

Expand along row 1 (entries $2,0,0,6$):
$$\det = 2\,C_{11} + 6\,C_{14}$$
$$C_{11}=\begin{vmatrix}-7&-5&0\\8&6&0\\7&5&4\end{vmatrix} = -7(24)-(-5)(32)+0 = -168+160 = -8$$
$$C_{14}=(-1)^{1+4}\begin{vmatrix}1&-7&-5\\3&8&6\\0&7&5\end{vmatrix} = -\Big[1(40-42)+7(15)-5(21)\Big] = -(-2+105-105)= -(-2)=2$$

$$\det = 2(-8)+6(2) = -16+12 = -4 \neq 0$$

Since $\det A = -4 \neq 0$, the matrix **is invertible**.

---

**24.** $\begin{bmatrix} 4 \\ 6 \\ 2 \end{bmatrix}, \begin{bmatrix} -7 \\ 0 \\ 7 \end{bmatrix}, \begin{bmatrix} -3 \\ -5 \\ -2 \end{bmatrix}$

Form the matrix with these as columns and compute its determinant:
$$\det\begin{bmatrix}4&-7&-3\\6&0&-5\\2&7&-2\end{bmatrix}
= 4(0\cdot(-2)-(-5)(7)) - (-7)(6(-2)-(-5)(2)) + (-3)(6(7)-0(2))$$
$$= 4(35) + 7(-12+10) + (-3)(42) = 140 - 14 - 126 = 0$$

The determinant is $0$, so the three vectors are **linearly dependent** (not independent).

---

**26.** $\begin{bmatrix} 3 \\ 5 \\ -6 \\ 4 \end{bmatrix}, \begin{bmatrix} 2 \\ -6 \\ 0 \\ 7 \end{bmatrix}, \begin{bmatrix} -2 \\ -1 \\ 3 \\ 0 \end{bmatrix}, \begin{bmatrix} 0 \\ 0 \\ 0 \\ -2 \end{bmatrix}$

Use these as columns and compute the determinant:
$$\det\begin{bmatrix}3&2&-2&0\\5&-6&-1&0\\-6&0&3&0\\4&7&0&-2\end{bmatrix}$$

Expand along column 4 $(0,0,0,-2)$; the only nonzero entry is $-2$ at position $(4,4)$:
$$= (-2)\,(-1)^{4+4}\begin{vmatrix}3&2&-2\\5&-6&-1\\-6&0&3\end{vmatrix} = (-2)\begin{vmatrix}3&2&-2\\5&-6&-1\\-6&0&3\end{vmatrix}$$

$$\begin{vmatrix}3&2&-2\\5&-6&-1\\-6&0&3\end{vmatrix}
= 3\big((-6)(3)-(-1)(0)\big)-2\big(5\cdot3-(-1)(-6)\big)+(-2)\big(5\cdot0-(-6)(-6)\big)$$
$$= 3(-18)-2(15-6)+(-2)(0-36) = -54-18+72 = 0$$

$$\det = (-2)\cdot 0 = 0$$

Since the determinant is $0$, the four vectors are **linearly dependent**.

---

**29.** Compute $\det B^4$, where $B = \begin{bmatrix} 1 & 0 & 1 \\ 1 & 1 & 2 \\ 1 & 2 & 1 \end{bmatrix}$.

$$\det B^4 = (\det B)^4$$
$$\det B = \begin{vmatrix}1&0&1\\1&1&2\\1&2&1\end{vmatrix} = 1(1\cdot1-2\cdot2) + 1(1\cdot2-1\cdot1) = (1-4)+(2-1) = -3+1 = -2$$

$$(\det B)^4 = (-2)^4 = \boxed{16}$$

---

**31.** Show that if $A$ is invertible, then $\det A^{-1} = \dfrac{1}{\det A}$.

**Theorem (product rule):** If $A$ and $B$ are $n\times n$, then $\det(AB)=(\det A)(\det B)$.

Since $A$ is invertible, $AA^{-1}=I$. Taking determinants:
$$\det(AA^{-1})=\det I = 1$$

Applying the product rule:
$$(\det A)(\det A^{-1}) = 1$$

Because $A$ is invertible, $\det A\neq 0$, so we may divide:
$$\det A^{-1} = \frac{1}{\det A}.\qquad\blacksquare$$
---

## 3.3 CRAMER'S RULE, VOLUME

**5.** $\begin{aligned} x_1 + x_2 &= 3 \\ -3x_1 + 2x_3 &= 0 \\ x_2 - 2x_3 &= 2 \end{aligned}$

$$A=\begin{bmatrix}1&1&0\\-3&0&2\\0&1&-2\end{bmatrix},\quad b=\begin{bmatrix}3\\0\\2\end{bmatrix}$$

$$\det A = 1(0\cdot(-2)-2\cdot1) - 1((-3)(-2)-2\cdot0) + 0 = (0-2)-(6-0) = -2-6 = -8$$

By Cramer's rule, $x_i = \det A_i / \det A$, where $A_i$ is $A$ with column $i$ replaced by $b$:

$$A_1=\begin{bmatrix}3&1&0\\0&0&2\\2&1&-2\end{bmatrix}$$
$$\det A_1 = 3(0\cdot(-2)-2\cdot1) - 1(0\cdot(-2)-2\cdot2) + 0 = 3(-2)-(0-4) = -6+4 = -2,\quad x_1=\frac{-2}{-8}=\tfrac14$$

$$A_2=\begin{bmatrix}1&3&0\\-3&0&2\\0&2&-2\end{bmatrix}$$
$$\det A_2 = 1(0\cdot(-2)-2\cdot2) - 3((-3)(-2)-2\cdot0) + 0 = (0-4)-3(6) = -4-18 = -22,\quad x_2=\frac{-22}{-8}=\tfrac{11}{4}$$

$$A_3=\begin{bmatrix}1&1&3\\-3&0&0\\0&1&2\end{bmatrix}$$
$$\det A_3 = 1(0\cdot2-0\cdot1) - 1((-3)\cdot2-0\cdot0) + 3((-3)\cdot1-0\cdot0) = 0-(-6)+(-9) = -3,\quad x_3=\frac{-3}{-8}=\tfrac38$$

**Solution:** $\boxed{x_1=\dfrac14,\ \ x_2=\dfrac{11}{4},\ \ x_3=\dfrac38}$

Check: $x_1+x_2=\tfrac14+\tfrac{11}{4}=3$ ✔, $-3x_1+2x_3=-\tfrac34+\tfrac34=0$ ✔, $x_2-2x_3=\tfrac{11}{4}-2\cdot\tfrac38=\tfrac{22}{8}-\tfrac68=2$ ✔.
---

**6.** $\begin{aligned} x_1 + 3x_2 + x_3 &= 4 \\ -x_1 + 2x_3 &= 2 \\ 3x_1 + x_2 &= 2 \end{aligned}$

$$A=\begin{bmatrix}1&3&1\\-1&0&2\\3&1&0\end{bmatrix},\quad b=\begin{bmatrix}4\\2\\2\end{bmatrix}$$

$$\det A = 1(0\cdot0-2\cdot1) - 3((-1)\cdot0-2\cdot3) + 1((-1)\cdot1-0\cdot3) = (0-2)-3(-6)+(-1) = -2+18-1 = 15$$

Replacing each column in turn by $b$:
$$A_1=\begin{bmatrix}4&3&1\\2&0&2\\2&1&0\end{bmatrix},\quad \det A_1 = 4(0\cdot0-2\cdot1)-3(2\cdot0-2\cdot2)+1(2\cdot1-0\cdot2) = 4(-2)-3(-4)+(2) = -8+12+2 = 6,\quad x_1=\tfrac{6}{15}=\tfrac25$$

$$A_2=\begin{bmatrix}1&4&1\\-1&2&2\\3&2&0\end{bmatrix},\quad \det A_2 = 1(2\cdot0-2\cdot2)-4((-1)\cdot0-2\cdot3)+1((-1)\cdot2-2\cdot3) = (0-4)-4(-6)+(-2-6) = -4+24-8 = 12,\quad x_2=\tfrac{12}{15}=\tfrac45$$

$$A_3=\begin{bmatrix}1&3&4\\-1&0&2\\3&1&2\end{bmatrix},\quad \det A_3 = 1(0\cdot2-2\cdot1)-3((-1)\cdot2-2\cdot3)+4((-1)\cdot1-0\cdot3) = (0-2)-3(-8)+4(-1) = -2+24-4 = 18,\quad x_3=\tfrac{18}{15}=\tfrac65$$

**Solution:** $\boxed{x_1=\dfrac25,\ \ x_2=\dfrac45,\ \ x_3=\dfrac65}$
Check: $x_1+3x_2+x_3=\tfrac25+\tfrac{12}{5}+\tfrac65=\tfrac{20}{5}=4$ ✔, $-x_1+2x_3=-\tfrac25+\tfrac{12}{5}=2$ ✔, $3x_1+x_2=\tfrac65+\tfrac45=2$ ✔.

---

**7.** $\begin{aligned} 6sx_1 + 4x_2 &= 5 \\ 9x_1 + 2sx_2 &= -2 \end{aligned}$

The coefficient matrix is $A=\begin{bmatrix}6s&4\\9&2s\end{bmatrix}$.
$$\det A = (6s)(2s) - 4(9) = 12s^2 - 36 = 12(s^2-3) = 12(s-\sqrt3)(s+\sqrt3)$$

**Unique solution** exists exactly when $\det A\neq 0$, i.e.
$$s\neq \sqrt3 \ \ \text{and}\ \ s\neq -\sqrt3.$$

Using Cramer's rule, the solution is described by
$$x_1=\frac{\det\begin{bmatrix}5&4\\-2&2s\end{bmatrix}}{\det A}=\frac{10s+8}{12(s^2-3)}$$
$$x_2=\frac{\det\begin{bmatrix}6s&5\\9&-2\end{bmatrix}}{\det A}=\frac{-12s-45}{12(s^2-3)}$$

*(For $s=\pm\sqrt3$ the coefficient matrix is singular, so the system has either no solution or infinitely many, rather than a unique solution.)*

---

**8.** $\begin{aligned} 3sx_1 + 5x_2 &= 3 \\ 12x_1 + 5sx_2 &= 2 \end{aligned}$

$$A=\begin{bmatrix}3s&5\\12&5s\end{bmatrix},\qquad \det A = (3s)(5s)-5(12) = 15s^2-60 = 15(s^2-4) = 15(s-2)(s+2)$$

**Unique solution** exactly when $\det A\neq 0$, i.e.
$$s\neq 2 \quad\text{and}\quad s\neq -2.$$

By Cramer's rule,
$$x_1=\frac{\det\begin{bmatrix}3&5\\2&5s\end{bmatrix}}{\det A}=\frac{15s-10}{15(s^2-4)}$$
$$x_2=\frac{\det\begin{bmatrix}3s&3\\12&2\end{bmatrix}}{\det A}=\frac{6s-36}{15(s^2-4)}$$
---

**11.** $\begin{bmatrix} 0 & -2 & -1 \\ 5 & 0 & 0 \\ -1 & 1 & 1 \end{bmatrix}$

Compute all nine cofactors of $A$:
$$C_{11}=\begin{vmatrix}0&0\\1&1\end{vmatrix}=0,\quad C_{12}=-\begin{vmatrix}5&0\\-1&1\end{vmatrix}=-(5)=-5,\quad C_{13}=\begin{vmatrix}5&0\\-1&1\end{vmatrix}=5$$
$$C_{21}=-\begin{vmatrix}-2&-1\\1&1\end{vmatrix}=-(-2+1)=1,\quad C_{22}=\begin{vmatrix}0&-1\\-1&1\end{vmatrix}=-1,\quad C_{23}=-\begin{vmatrix}0&-2\\-1&1\end{vmatrix}=-(0-2)=2$$
$$C_{31}=\begin{vmatrix}-2&-1\\0&0\end{vmatrix}=0,\quad C_{32}=-\begin{vmatrix}0&-1\\5&0\end{vmatrix}=-(0+5)=-5,\quad C_{33}=\begin{vmatrix}0&-2\\5&0\end{vmatrix}=10$$

Cofactor matrix $\mathcal{C}=\begin{bmatrix}0&-5&5\\1&-1&2\\0&-5&10\end{bmatrix}$, so
$$\operatorname{adj} A=\mathcal{C}^{T}=\begin{bmatrix}0&1&0\\-5&-1&-5\\5&2&10\end{bmatrix}$$

$$\det A = (-2)C_{12}+(-1)C_{13} = (-2)(-5)+(-1)(5) = 10-5=5$$

By Theorem 8, $A^{-1}=\tfrac{1}{\det A}\,\operatorname{adj}A$:
$$A^{-1}=\frac{1}{5}\begin{bmatrix}0&1&0\\-5&-1&-5\\5&2&10\end{bmatrix}=\boxed{\begin{bmatrix}0&\tfrac15&0\\-1&-\tfrac15&-1\\1&\tfrac25&2\end{bmatrix}}$$

---

**12.** $\begin{bmatrix} 1 & 1 & 3 \\ -2 & 2 & 1 \\ 0 & 1 & 1 \end{bmatrix}$

Cofactors:
$$C_{11}=\begin{vmatrix}2&1\\1&1\end{vmatrix}=1,\quad C_{12}=-\begin{vmatrix}-2&1\\0&1\end{vmatrix}=2,\quad C_{13}=\begin{vmatrix}-2&2\\0&1\end{vmatrix}=-2$$
$$C_{21}=-\begin{vmatrix}1&3\\1&1\end{vmatrix}=2,\quad C_{22}=\begin{vmatrix}1&3\\0&1\end{vmatrix}=1,\quad C_{23}=-\begin{vmatrix}1&1\\0&1\end{vmatrix}=-1$$
$$C_{31}=\begin{vmatrix}1&3\\2&1\end{vmatrix}=-5,\quad C_{32}=-\begin{vmatrix}1&3\\-2&1\end{vmatrix}=-7,\quad C_{33}=\begin{vmatrix}1&1\\-2&2\end{vmatrix}=4$$

$$\operatorname{adj} A=\begin{bmatrix}1&2&-5\\2&1&-7\\-2&-1&4\end{bmatrix},\qquad \det A = 1(1)+1(2)+3(-2) = 1+2-6 = -3$$

$$A^{-1}=\frac{1}{-3}\begin{bmatrix}1&2&-5\\2&1&-7\\-2&-1&4\end{bmatrix}=\boxed{\begin{bmatrix}-\tfrac13&-\tfrac23&\tfrac53\\-\tfrac23&-\tfrac13&\tfrac73\\\tfrac23&\tfrac13&-\tfrac43\end{bmatrix}}$$

---

**17.** Show that if $A$ is $2\times 2$, then Theorem 8 gives the same formula for $A^{-1}$ as Theorem 4 in Section 2.2.

Take $A=\begin{bmatrix}a&b\\c&d\end{bmatrix}$ with $\det A = ad-bc$. The cofactors are
$$C_{11}=d,\quad C_{12}=-c,\quad C_{21}=-b,\quad C_{22}=a$$

The cofactor matrix is $\mathcal{C}=\begin{bmatrix}d&-c\\-b&a\end{bmatrix}$, so
$$\operatorname{adj}A=\mathcal{C}^{T}=\begin{bmatrix}d&-b\\-c&a\end{bmatrix}$$

Theorem 8 gives
$$A^{-1}=\frac{1}{\det A}\operatorname{adj}A=\frac{1}{ad-bc}\begin{bmatrix}d&-b\\-c&a\end{bmatrix}$$

This is exactly the formula of Theorem 4 in Section 2.2 ($A^{-1}=\tfrac{1}{ad-bc}\begin{bmatrix}d&-b\\-c&a\end{bmatrix}$). ✔

---

**18.** Suppose that all the entries in $A$ are integers and $\det A=1$. Explain why all the entries in $A^{-1}$ are integers.

By Theorem 8, $A^{-1}=\tfrac{1}{\det A}\operatorname{adj}A = \operatorname{adj}A$ (since $\det A=1$). The entries of $\operatorname{adj}A$ are cofactors of $A$, and each cofactor is (up to sign) the determinant of a submatrix obtained by deleting one row and one column of $A$. Because the entries of $A$ are integers, every such submatrix has integer entries, so every cofactor is an integer. Hence all entries of $\operatorname{adj}A = A^{-1}$ are integers.
---

# CHAPTER 3 SUPPLEMENTARY EXERCISES

**3.** Show that $\begin{vmatrix} 1 & a & b+c \\ 1 & b & a+c \\ 1 & c & a+b \end{vmatrix} = 0$ using row operations.

Subtract row 1 from rows 2 and 3 (determinant unchanged):
$$\begin{vmatrix}1&a&b+c\\1&b&a+c\\1&c&a+b\end{vmatrix}
=\begin{vmatrix}1&a&b+c\\0&b-a&a-b\\0&c-a&a-c\end{vmatrix}$$

Now row 2 is $(b-a)\,(0,1,-1)$ and row 3 is $(c-a)\,(0,1,-1)$. These two rows are proportional (each is a scalar multiple of $(0,1,-1)$). A matrix with two proportional rows has determinant $0$. Hence
$$\det = 0.\qquad\blacksquare$$

---

**4.** Show that $\begin{vmatrix} a & b & c \\ a+x & b+x & c+x \\ a+y & b+y & c+y \end{vmatrix} = 0$ using row operations.

Subtract row 1 from rows 2 and 3 (determinant unchanged):
$$\begin{vmatrix}a&b&c\\a+x&b+x&c+x\\a+y&b+y&c+y\end{vmatrix}
=\begin{vmatrix}a&b&c\\x&x&x\\y&y&y\end{vmatrix}$$

Row 2 is $x(1,1,1)$ and row 3 is $y(1,1,1)$; these two rows are proportional, so
$$\det = 0.\qquad\blacksquare$$

*(Equivalently, subtract $\frac{y}{x}\cdot R_2$ from $R_3$ to obtain a row of zeros.)*

---

**5.** Compute $\begin{vmatrix} 9 & 1 & 9 & 9 & 9 \\ 9 & 0 & 9 & 9 & 2 \\ 4 & 0 & 0 & 5 & 0 \\ 9 & 0 & 3 & 9 & 0 \\ 6 & 0 & 0 & 7 & 0 \end{vmatrix}$.

Column 2 is $(1,0,0,0,0)$, so expand along it; the only nonzero entry is $a_{12}=1$:
$$\det = (-1)^{1+2}\begin{vmatrix}9&9&9&2\\4&0&5&0\\9&3&9&0\\6&0&7&0\end{vmatrix}=-\begin{vmatrix}9&9&9&2\\4&0&5&0\\9&3&9&0\\6&0&7&0\end{vmatrix}$$

In the $4\times4$, column 4 is $(2,0,0,0)$, having its only nonzero entry in row 1:
$$=-\left(2\cdot(-1)^{1+4}\begin{vmatrix}4&0&5\\9&3&9\\6&0&7\end{vmatrix}\right)= 2\begin{vmatrix}4&0&5\\9&3&9\\6&0&7\end{vmatrix}$$

Expand the $3\times3$ along column 2 (entry $3$ at position $(2,2)$):
$$=2\cdot3\cdot(-1)^{2+2}\begin{vmatrix}4&5\\6&7\end{vmatrix} = 6(4\cdot7-5\cdot6)=6(28-30)=6(-2)=-12$$

$$\det = \boxed{-12}$$

---

**7.** Show that the line through the distinct points $(x_1,y_1)$ and $(x_2,y_2)$ has equation
$$\det\begin{bmatrix}1&x&y\\1&x_1&y_1\\1&x_2&y_2\end{bmatrix}=0.$$

Expand the determinant along the top row:
$$\det = 1(x_1y_2-y_1x_2)-x(1\cdot y_2-y_1\cdot1)+y(1\cdot x_2-x_1\cdot1)$$
$$= (x_1y_2-y_1x_2) - x(y_2-y_1) + y(x_2-x_1)$$

This is a linear equation $Ax+By+C=0$ in $x$ and $y$, hence it represents a line. It is satisfied at $(x_1,y_1)$, since substituting $x=x_1,y=y_1$ makes the first and second rows equal (so the determinant is $0$). Likewise it is satisfied at $(x_2,y_2)$. Since the two points are distinct, the equation defines **the** line through them. ✔

---

**9.** Use row operations to show $\det T=(b-a)(c-a)(c-b)$ where $T=\begin{bmatrix}1&a&a^2\\1&b&b^2\\1&c&c^2\end{bmatrix}$.

Subtract row 1 from rows 2 and 3 (determinant unchanged):
$$\det T = \begin{vmatrix}1&a&a^2\\0&b-a&b^2-a^2\\0&c-a&c^2-a^2\end{vmatrix}
=\begin{vmatrix}1&a&a^2\\0&b-a&(b-a)(b+a)\\0&c-a&(c-a)(c+a)\end{vmatrix}$$

Expand along the first column (only the $1$ contributes):
$$=(b-a)(c-a)\begin{vmatrix}1&a+b\\1&a+c\end{vmatrix}$$

$$= (b-a)(c-a)\big[(a+c)-(a+b)\big]=(b-a)(c-a)(c-b).\qquad\blacksquare$$

---

**13.** Show that if $A$ is invertible, then $\operatorname{adj}A$ is invertible and $(\operatorname{adj}A)^{-1}=\frac{1}{\det A}A$.

**Hint:** To show $C$ is the inverse of $B$, it suffices to show $BC=I$ (or $CB=I$). Let $C=\frac{1}{\det A}A$.

Using Theorem 8, $A\operatorname{adj}A = (\det A)I$. Taking the hint, show $(\operatorname{adj}A)C=I$:
$$(\operatorname{adj}A)\,C = \operatorname{adj}A\cdot\frac{1}{\det A}A = \frac{1}{\det A}\,(\operatorname{adj}A\cdot A)$$

Since also $(\operatorname{adj}A)A = (\det A)I$ (Theorem 8), we get
$$(\operatorname{adj}A)\,C=\frac{1}{\det A}\,(\det A)I = I.$$

Because a square matrix with a two-sided inverse is invertible, $\operatorname{adj}A$ is invertible, and its inverse is
$$(\operatorname{adj}A)^{-1}=C=\frac{1}{\det A}A.\qquad\blacksquare$$

---

*End of Problem Set 4 solutions.*