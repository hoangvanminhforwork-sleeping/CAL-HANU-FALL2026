# 1. Linear equation

$$
a_1x_1 + a_2x_2 + a_3x_3 + \dots + a_nx_n = b
$$

Trong đó $a \in \mathbb{R}, b \in \mathbb{R}$

Một **hệ phương trình tuyến tính (system of linear equations)** hoặc **linear system** là gồm nhiều linear equations, có nhiều biến giống nhau

Một Linear equations có thể có:
- Không có nghiệm nào => Linear equation is inconsistent
- Có một nghiệm => Consistent
- Có nhiều nghiệm => Conssitent

# 2. Biểu diễn dưới dạng ma trận
Ví dụ:

$$
\left\{
\begin{array}{rccrl}
x_1 & - & 2x_2 & + & x_3 & = & 0\\
& & 2x_2 & - & 8x_3 & = & 8\\
-4x_1 & + & 5x_2 & + & 9x_3 & = &-9
\end{array}
\right.
$$

Ma trận hệ số (Coefficient matrix):
$$
\begin{bmatrix}
1 & -2 & 1 \\
0 & 2 & -8 \\
-4 & 5 & 9
\end{bmatrix}
$$

Ma trận mở rộng (Augmented matrix):
$$
\begin{bmatrix}
1 & -2 & 1 & 0 \\
0 & 2 & -8 & 8 \\
-4 & 5 & 9 & -9 \\
\end{bmatrix}
$$

# 3. Ma trận dưới dạng ký hiệu

## 3.0. Formal setup

Ta có một ma trận $A$, với:

* $I$: số dòng (rows)
* $J$: số cột (columns)

Khi đó:

$$
A = \left(e^i_j\right)_{1 \leq i \leq I,\;1 \leq j \leq J}
$$

hay:

$$
A \in \mathbb{R}^{I \times J}
$$

Trong đó $e^i_j$ là một phần tử (**entry**) của $A$, nằm tại dòng $i$ và cột $j$.

Ta định nghĩa tập các chỉ số dòng và cột:

$$
\mathcal{I} = \{1,2,\ldots,I\}
$$

$$
\mathcal{J} = \{1,2,\ldots,J\}
$$

Do đó, mỗi entry $e^i_j$ được xác định bởi một cặp chỉ số:

$$
(i,j) \in \mathcal{I} \times \mathcal{J}
$$

Tập tất cả các entry của $A$ được ký hiệu là:

$$
E(A)
=
\left\{
e^i_j
\;\middle|\;
i \in \mathcal{I},\;
j \in \mathcal{J}
\right\}
$$

---

## 3.1. Rows và Columns

### Row

Row thứ $i$ của $A$ được ký hiệu là $r_i$:

$$
r_i
=
\left(
e^i_1,
e^i_2,
\ldots,
e^i_J
\right),
\qquad
i \in \mathcal{I}
$$

Hay viết ngắn gọn:

$$
r_i
=
\left(e^i_j\right)_{j=1}^{J}
$$

Như vậy, row $r_i$ chứa tất cả các entry có cùng chỉ số dòng $i$:

$$
r_i
=
\left\{
e^i_j
\;\middle|\;
j \in \mathcal{J}
\right\}
$$

> Lưu ý: về mặt toán học chặt chẽ, $r_i$ nên được xem là một **ordered tuple** thay vì một set, vì thứ tự của các entry trong một row có ý nghĩa.

### Column

Column thứ $j$ của $A$ được ký hiệu là $c_j$:

$$
c_j
=
\left(
e^1_j,
e^2_j,
\ldots,
e^I_j
\right),
\qquad
j \in \mathcal{J}
$$

Hay viết ngắn gọn:

$$
c_j
=
\left(e^i_j\right)_{i=1}^{I}
$$

Như vậy, column $c_j$ chứa tất cả các entry có cùng chỉ số cột $j$:

$$
c_j
=
\left\{
e^i_j
\;\middle|\;
i \in \mathcal{I}
\right\}
$$

# 4. Elementary row operations
- Scaling: Nhân một dòng với hằng số $C$: $r_i = Cr_1$ với $C \ne 0$

- Interchange: Swap vị trí của các row: $r_i = r_j$ và $r_j = r_i$

- Replacement: Biến đổi một row $r_i$ thành tổng của $r_i$ và $cr_i'$ ($c \in R$)

# 5. Echelon form

## a. Điều kiện 1: All nonzero rows are above any rows of all zeros

- Ta có row $r_i = \begin{bmatrix} 0 & 1 & -1 & \dots & 1 \end{bmatrix}$ (Tức có phần tử khác 0)

- Ta có row $r_k = \begin{bmatrix} 0 & 0 & 0 & \dots & 0 \end{bmatrix}$ (Toàn bộ phần tử = 0)

- Thì những hàng như $r_k$ phải nằm ở dưới những hàng như $r_i$

## b. Leading entry

**Leading entry của một dòng: Phần tử khác 0 đầu tiên từ trái sang phải**

- Ta có row $r_i = \begin{bmatrix} 0 & 0 & e^i_L & \dots & 2 \end{bmatrix}$

- Nếu $e^i_L \ne 0$ thì $e^i_L$ được gọi là **leading entry** của $r_i$

**Leading entry của một cột: Bên dưới leading entry đều là 0**

- Ta có column 
$$
c_j = \begin{bmatrix} 
2 \\
e^i_L \\
0 \\
\dots \\
0
\end{bmatrix}
$$

- Nếu $e^i_L \ne 0$ thì $e^i_L$ được gọi là **leading entry** của $c_j$

**Điều kiện 2: All entries in a column below a leading entry are zeros**

Cho $e^i_{L_j} \in r_i$, vậy $\forall i' > i, e^{i'}_j = 0$

**Điều kiện 3: Each leading entry of a row is in a column to the right of the leading entry of the row above it**

Cho hai row $r_i$ và $r_{i'}, {i'} > i$, có hai leading entry tương ứng là $e^i_{L_1}$ và $e^{i'}_{L_2}$ thì $L_2 > L_1$

# 6. Pivot position

# 6. Pivot position
