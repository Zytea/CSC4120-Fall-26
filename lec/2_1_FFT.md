# Lec 2.1: Fast Fourier Transform

## Exam Facts

- **Convolution = polynomial product**:
  - the output of an **LTI system** (input $a$, impulse response $b$) at time $k$ is the coefficient of $x^k$ in $C(x) = A(x)B(x)$
  - computed directly: **$\boldsymbol{\Theta(d^2)}$** for degree $d$:

    $$
    c_k = \sum_{i=0}^{k} a_i b_{k-i}
    $$

- **Representations** of a degree-$d$ polynomial:
  1. its **$\boldsymbol{d + 1}$ coefficients**
  2. its **$\boldsymbol{d + 1}$ values** at **any** $d + 1$ distinct points
- $M_n(x)$: the Vandermonde matrix, entry $(j, k) = x_j^k$:

| | Operation | Cost |
|---|---|---|
| ==**evaluation**== | $A(x) = M_n(x)\,a$, Horner per point | $O(n^2)$ |
| ==**interpolation**== | $a = M_n(x)^{-1}A(x)$, Gaussian elimination | $O(n^3)$ |
| product in value form | $C(x_j) = A(x_j)B(x_j)$, at $n \ge \deg C + 1$ points | $O(n)$ |

- At arbitrary points, evaluate → multiply → interpolate costs $O(d^3)$.

  → the FFT **chooses the points**: the complex roots of unity

  - **interpolation by hand** at given points:
    - factor out the zeros ($p(x_i) = 0$ → factor $x - x_i$), then a small Vandermonde system
    - or Lagrange through the $d + 1$ points $(x_i, y_i)$:

      $$
      p(x) = \sum_{i=0}^{d} y_i \prod_{j=0,\, j \ne i}^{d} \frac{x - x_j}{x_i - x_j}
      $$

- **Roots of unity**:

  $$
  \omega = e^{2\pi i/n}, \qquad \omega^{n/2} = -1, \qquad \omega^{j + n/2} = -\omega^j, \qquad \sum_{m=0}^{n-1}\omega^{km} = \begin{cases} n & n \mid k\\ 0 & \text{otherwise}\end{cases}
  $$

  - $\omega$ **primitive**: its powers give all $n$ roots
  - $n = 4$: $\omega = i$, roots $1, i, -1, -i$
  - **$\boldsymbol{\pm}$ paired**, and **their squares are the $\boldsymbol{(\frac{n}{2})}$-th roots** → $n$ a power of 2 → paired at every level
- **FFT** = the DFT, $n$ a power of 2:

  $$
  \text{FFT}(a, \omega) = M_n(\omega)\,a = \big(A(\omega^0), \dots, A(\omega^{n-1})\big), \qquad (M_n(\omega))_{jk} = \omega^{jk}
  $$

  - even/odd split, two half-size FFTs with $\omega^2$, then $\frac{n}{2}$ **butterflies**:

    $$
    A(x) = A_e(x^2) + x\,A_o(x^2), \qquad r_j = s_j + \omega^js'_j, \quad r_{j+n/2} = s_j - \omega^js'_j
    $$

    $$
    T(n) = 2T(\frac{n}{2}) + \Theta(n) = \Theta(n\log n)
    $$

  - unrolled:
    - $\log n$ levels of $\frac{n}{2}$ butterflies
    - inputs in **bit-reversed** order ($n = 8$: $0, 4, 2, 6, 1, 5, 3, 7$)
  - **inverse FFT**, $O(n\log n)$:

    $$
    M_n(\omega)^{-1} = \frac1n M_n(\omega^{-1}), \qquad \text{coefficients} = \frac1n\,\text{FFT}(\text{values}, \omega^{-1})
    $$

    - $\omega^{-1} = \bar\omega = \omega^{n-1}$, **not $\boldsymbol{-\omega}$**
  - **$\boldsymbol{n = 4}$, $\boldsymbol{\omega = i}$**:

    $$
    \text{FFT}(a) = \begin{pmatrix} a_0 + a_1 + a_2 + a_3\\ a_0 + ia_1 - a_2 - ia_3\\ a_0 - a_1 + a_2 - a_3\\ a_0 - ia_1 - a_2 + ia_3 \end{pmatrix}
    $$

    - inverse: $i \leftrightarrow -i$, then $\mathbin{÷} 4$
  - **modulo a prime $\boldsymbol{q}$**:
    - $\omega$ with $\omega, \omega^2, \dots, \omega^n$ distinct and $\omega^n \equiv 1$, e.g. $3$ mod 7 for $n = 6$
    - inverse $n^{-1}M_n(\omega^{-1}) \bmod q$
- **Multiplying with the FFT**:
  - $n$ = the smallest power of 2 $\ge \deg A + \deg B + 1$, pad with 0s
  - 2 FFTs + $n$ products + 1 inverse FFT: **$\boldsymbol{O(n\log n)}$**
  - traps:
    1. too small an $n$ **wraps around**: position $k$ gets $c_k + c_{k+n}$
    2. $\omega$ not primitive → singular $M_n$
    3. $\omega$ instead of $\omega^{-1}$ → reversed output
    4. the $\frac1n$ forgotten, or applied at every level instead of **once**
  - **fast convolution**: $x^ux^v = x^{u+v}$
    - for an array $A$ of $n$ integers:

      $$
      p(x) = \sum_{i=0}^{n-1} x^{A[i]}
      $$

      → $p^2$, $p^3$ count the pair and triple sums

    - a sliding dot product = a product with one sequence reversed
    - values in $O(n)$ → **$\boldsymbol{O(n\log n)}$**

| Question | Method |
|---|---|
| interpolate at given points by hand | factor out the zeros, then a small Vandermonde system or Lagrange |
| FFT of a short vector | the values at $\omega^0, \dots, \omega^{n-1}$<br>by rows of $M_n(\omega)$: $\Theta(n^2)$<br>or by butterflies: $O(n\log n)$ |
| which $\omega$ | $e^{2\pi i/n}$, $n$ = # entries, a power of 2 |
| of which sequence is $v$ the FFT | inverse FFT: FFT with $\omega^{-1}$, then $\mathbin{÷} n$: $O(n\log n)$ |
| multiply polynomials by the FFT | $n \ge \deg C + 1$, pad, FFT both, multiply pointwise, inverse FFT: $O(n\log n)$ |
| a wrong FFT product | $n$ too small → pad to $n \ge \deg C + 1$ |
| FT modulo a prime | powers of $\omega$ mod $q$<br>inverse $n^{-1}M_n(\omega^{-1})$ mod $q$ |
| sum or product of the roots of unity | geometric sum<br>$\omega^{n(n-1)/2} = (-1)^{n-1}$ |
| $O(n\log n)$ for a structured matrix (Hadamard) | blocks → two half-size products + butterflies<br>$T(n) = 2T(\frac n2) + O(n) = O(n\log n)$ |
| output of an LTI system | convolution: the coefficients of $A(x)B(x)$, $O(n\log n)$ by the FFT |
| cost of evaluating $p(x)$ | Horner: $n$ multiplications, $n$ additions: $\Theta(n)$ |
| all pair or triple sums | $p(x) = \sum_{i=0}^{n-1} x^{A[i]}$: $p^2$, $p^3$<br>distinct indices: $p^2 - p(x^2)$, $p^3 - 3p(x^2)p(x) + 2p(x^3)$<br>one FFT product each, $O(n\log n)$ for values in $O(n)$ |
| matching with wild cards | `a`, `b`, `*` → $1, -1, 0$, $P$ reversed<br>a match where the coefficient = # non-`*`<br>one FFT product, $O(n\log n)$ |

## 1. Convolution and Polynomial Multiplication

- Computing the **output of a linear system** is the same as **multiplying polynomials**.
- ==**Linear time-invariant (LTI) system**== $S$, in **discrete time** $t = 0, 1, 2, \dots$:
  - **linear**: $x_1(t) \to y_1(t)$ and $x_2(t) \to y_2(t)$ give $\alpha x_1(t) + \beta x_2(t) \to \alpha y_1(t) + \beta y_2(t)$
  - **time-invariant**: $x(t - i) \to y(t - i)$
- ==**Impulse response**== $b(t)$: the output for the **unit impulse** $\delta(t)$, with $\delta(0) = 1$ and $\delta(t) = 0$ for $t \ne 0$.
  - **it determines $\boldsymbol{S}$**:

    $$
    \begin{aligned}
    a(t) &= \sum_{i=0}^{n} a_i\,\delta(t - i) &&\text{(input } a_0, \dots, a_n \text{ = scaled, shifted impulses)}\\
    c(t) &= \sum_{i=0}^{t} a_i\,b(t - i) &&\text{(time invariance, then linearity; } b(t') = 0 \text{ for } t' < 0)
    \end{aligned}
    $$

- The output at time $t$ is the ==**convolution**== of $a$ and $b$.
- **Values of the output** of the linear system = **coefficients of $\boldsymbol{C(x) = A(x)B(x)}$**, with $k$ for $t$:

  $$
  \begin{gathered}
  (a_0 + a_1x + \dots + a_nx^n)(b_0 + b_1x + \dots + b_mx^m) = c_0 + c_1x + \dots + c_{n+m}x^{n+m}\\
  c_k = \sum_{i=0}^{k} a_i\,b_{k-i}
  \end{gathered}
  $$

  - $a_i = 0$ for $i > n$, $b_j = 0$ for $j > m$

```text
t:              0      1      2      3      4      5
a₀·b(t)        a₀b₀   a₀b₁   a₀b₂   a₀b₃
a₁·b(t−1)             a₁b₀   a₁b₁   a₁b₂   a₁b₃
a₂·b(t−2)                    a₂b₀   a₂b₁   a₂b₂   a₂b₃
──────────────────────────────────────────────────────
c(t) = sum      c₀     c₁     c₂     c₃     c₄     c₅
```

Input $a_0, a_1, a_2$, impulse response $b_0, \dots, b_3$: row $i$ is $b$ scaled by $a_i$ and delayed by $i$; column $t$ sums to $c_t$.

- **Directly**: $c_k$ takes $O(k)$ steps → the $2d + 1$ coefficients of a product of two degree-$d$ polynomials: **$\boldsymbol{\Theta(d^2)}$**.
  - the FFT: **$\boldsymbol{O(d\log d)}$**

> [!NOTE]
>
> **Q. A linear, time-invariant system has the following impulse response:** *(DPV 2.6)*
>
> ```text
> t       0      1      …   t₀−1   t₀   t₀+1   …
> b(t)   1/t₀   1/t₀    …   1/t₀    0     0    …
> ```
>
> **(a) Describe in words the effect of this system.**
>
> A **moving average**: the output is the **average of the last $\boldsymbol{t_0}$ input samples**, so the system smooths the signal (a low-pass filter):
>
> $$
> c(t) = \sum_{i=0}^{t} a(i)\,b(t - i) = \frac{1}{t_0}\sum_{i=\max(0,\, t-t_0+1)}^{t} a(i)
> $$
>
> **(b) What is the corresponding polynomial?**
>
> $$
> B(x) = \frac{1}{t_0}\left(1 + x + x^2 + \dots + x^{t_0-1}\right) = \frac{1}{t_0}\cdot\frac{x^{t_0} - 1}{x - 1}
> $$
>
> The output for input $a$ = the coefficients of $A(x)B(x)$.

## 2. Coefficient and Value Representations

### 2.1 Evaluation and Interpolation

- A degree-$d$ polynomial needs **$\boldsymbol{d + 1}$ numbers** and is uniquely characterized by its:
  1. ==**coefficient representation**==: its **$\boldsymbol{d + 1}$ coefficients** $a_0, a_1, \dots, a_d$
  2. ==**value representation**==: its **$\boldsymbol{d + 1}$ values** $A(x_0), A(x_1), \dots, A(x_d)$ at **any** $d + 1$ distinct points $x_0, \dots, x_d$
- ==**Evaluation**==: **list of coefficients** (and points) → **list of values**.
- ==**Interpolation**==: **list of values** → **list of coefficients**.
- In value form, at the same points, **sums and products are pointwise**, in **$\boldsymbol{O(n)}$** given $\ge \deg C + 1$ points:

  $$
  C(x_j) = A(x_j)B(x_j)
  $$

### 2.2 The Vandermonde Matrix

- Evaluating $A$ of degree $\le n - 1$ at $n$ points $x = (x_0, \dots, x_{n-1})$ is a matrix-vector product:

  $$
  \underbrace{\begin{bmatrix}A(x_0)\\A(x_1)\\\vdots\\A(x_{n-1})\end{bmatrix}}_{A(x)}
  =
  \underbrace{\begin{bmatrix}1 & x_0 & x_0^2 & \cdots & x_0^{n-1}\\1 & x_1 & x_1^2 & \cdots & x_1^{n-1}\\\vdots & \vdots & \vdots & & \vdots\\1 & x_{n-1} & x_{n-1}^2 & \cdots & x_{n-1}^{n-1}\end{bmatrix}}_{M_n(x)}
  \underbrace{\begin{bmatrix}a_0\\a_1\\\vdots\\a_{n-1}\end{bmatrix}}_{a}
  $$

- ==**Vandermonde matrix**== $M_n(x)$: row $j$ holds the powers $1, x_j, x_j^2, \dots, x_j^{n-1}$.
- **Evaluation** $A(x) = M_n(x)\,a$: **$\boldsymbol{O(n^2)}$**, $O(n)$ per point by Horner's rule.
- $x_0, \dots, x_{n-1}$ **distinct** → $M_n(x)$ **invertible**:

  $$
  \begin{aligned}
  M_n(x)\,a = 0 \iff\ & A \text{ has } n \text{ distinct roots } x_0, \dots, x_{n-1}\\
  \implies\ & a = 0 && (\deg A \le n - 1)\\
  \implies\ & M_n(x) \text{ invertible}
  \end{aligned}
  $$

  → the value representation is unique

- **Interpolation** $a = M_n(x)^{-1}A(x)$: **$\boldsymbol{O(n^3)}$** by Gaussian elimination.

> Vandermonde systems can be solved in $O(n^2)$: still too slow.

> [!NOTE]
>
> **Q. Suppose we want to evaluate the polynomial $\boldsymbol{p(x) = a_0 + a_1x + a_2x^2 + \cdots + a_nx^n}$ at point $\boldsymbol{x}$.** *(DPV 2.29)*
>
> **(a) Show that the following simple routine, known as Horner's rule, does the job and leaves the answer in $\boldsymbol{z}$.**
>
> ```py
>     z = a_n
>     for i = n − 1 downto 0:
>         z = zx + a_i
> ```
>
> - $z_i$: $z$ after the step for $i$
> - $z_n$: $z$ before the loop
> - **Claim**: $z_i = a_i + a_{i+1}x + \dots + a_nx^{n-i}$
>
>   → after the step for $i = 0$: $z_0 = a_0 + a_1x + \dots + a_nx^n = p(x)$
>
> *Proof*, by induction on the steps.
>
> **Base**: $z_n = a_n$.
>
> **Step $\boldsymbol{i \to i - 1}$**
>
> $$
> \begin{aligned}
> z_{i-1} =\ & z_i\,x + a_{i-1}\\
> =\ & a_{i-1} + a_ix + \dots + a_nx^{n-i+1} && \text{(IH)}
> \end{aligned}
> $$
>
> **(b) How many additions and multiplications does this routine use, as a function of $\boldsymbol{n}$? Can you find a polynomial for which an alternative method is substantially better?**
>
> - **$\boldsymbol{n}$ multiplications and $\boldsymbol{n}$ additions**, one of each per step → $O(n)$ per point
> - $p(x) = x^n$: **repeated squaring** takes $O(\log n)$ multiplications instead of $n$:
>
>   $$
>   x^{2k} = (x^k)^2, \qquad x^{2k+1} = x\,(x^k)^2
>   $$

> [!NOTE]
>
> **Q. Find the unique polynomial of degree 4 that takes on values $\boldsymbol{p(1) = 2}$, $\boldsymbol{p(2) = 1}$, $\boldsymbol{p(3) = 0}$, $\boldsymbol{p(4) = 4}$, and $\boldsymbol{p(5) = 0}$. Write your answer in the coefficient representation.** *(DPV 2.10)*
>
> Interpolation at 5 arbitrary points, by hand: the two zeros give two factors.
>
> 1. $p(3) = p(5) = 0$ → $p(x) = (x - 3)(x - 5)\,q(x)$, $q$ of degree 2
> 2. $q = \frac{p}{(x - 3)(x - 5)}$ at the other points: $q(1) = \frac28 = \frac14$, $q(2) = \frac13$, $q(4) = \frac{4}{-1} = -4$
> 3. interpolate $q(x) = q_0 + q_1x + q_2x^2$, a $3 \times 3$ Vandermonde system:
>
>    $$
>    \begin{bmatrix}1 & 1 & 1\\1 & 2 & 4\\1 & 4 & 16\end{bmatrix}\begin{bmatrix}q_0\\q_1\\q_2\end{bmatrix} = \begin{bmatrix}\frac14\\\frac13\\-4\end{bmatrix} \;\Rightarrow\; q(x) = -\frac43 + \frac73x - \frac34x^2
>    $$
>
> 4. expand:
>
>    $$
>    \begin{aligned}
>    p(x) &= (x^2 - 8x + 15)\Big(-\frac34x^2 + \frac73x - \frac43\Big)\\
>         &= -\frac34x^4 + \frac{25}{3}x^3 - \frac{125}{4}x^2 + \frac{137}{3}x - 20
>    \end{aligned}
>    $$
>
> - in general, ==**Lagrange's formula**== interpolates any $d + 1$ points $(x_i, y_i)$ directly:
>
>   $$
>   p(x) = \sum_{i=0}^{d} y_i \prod_{j=0,\, j \ne i}^{d} \frac{x - x_j}{x_i - x_j}
>   $$

### 2.3 Multiplying Through Values

$C(x) = A(x)B(x)$ with $\deg A = \deg B = d$ → $\deg C = 2d$, $2d + 1$ coefficients:

- **a) Directly**: $c_k = a_0b_k + a_1b_{k-1} + \dots + a_kb_0$ for every $k$: **$\boldsymbol{O(d^2)}$**.
- **b) Using evaluation, multiplication, interpolation**:
  1. **selection**: $n \ge 2d + 1$ distinct points $x_0, \dots, x_{n-1}$
  2. **evaluation**: $A(x_j)$, $B(x_j)$ for all $j$: **$\boldsymbol{O(d^2)}$**
  3. **multiplication**: $C(x_j) = A(x_j)B(x_j)$: **$\boldsymbol{O(d)}$**
  4. **interpolation**: $c_0, \dots, c_{2d}$ from the $C(x_j)$: **$\boldsymbol{O(d^3)}$**

> [!NOTE]
>
> **Q. $\boldsymbol{A(x) = 1 + 2x + 3x^2}$, $\boldsymbol{B(x) = 2 + x + 4x^2}$ by b) at $\boldsymbol{x = 0, \pm 1, \pm 2}$, interpolating by a $\boldsymbol{5 \times 5}$ Vandermonde inverse. Does this route actually beat the direct $\boldsymbol{O(d^2)}$ method?** *(pre-lecture)*
>
> ❌: interpolation's $O(d^3)$ dominates → slower than the direct $O(d^2)$.
>
> - the product: $C(x) = 2 + 5x + 12x^2 + 11x^3 + 12x^4$

- **Key idea of the FFT**: the only free choice is **which points** to evaluate at.
  - at the complex roots of unity, evaluation and interpolation both take **$\boldsymbol{O(n\log n)}$** → b) takes **$\boldsymbol{O(d\log d)}$**

## 3. Evaluation by Divide and Conquer

- Goal: evaluate $A$ of degree $\le n - 1$ at $n$ points, $n$ a power of 2, by
  1. evaluating **two polynomials of degree $\boldsymbol{\le \frac{n}{2} - 1}$ at $\boldsymbol{\frac{n}{2}}$ points**
  2. combining the results

### 3.1 Even/Odd Split and $\pm$ Pairs

$$
\begin{aligned}
3 + 4x + 6x^2 + 2x^3 + 1x^4 + 10x^5 &= (3 + 6x^2 + 1x^4) + x(4 + 2x^2 + 10x^4)\\
&= (3 + 6x^2 + 1(x^2)^2) + x(4 + 2x^2 + 10(x^2)^2)
\end{aligned}
$$

So $A_e(y) = 3 + 6y + y^2$ and $A_o(y) = 4 + 2y + 10y^2$.

- ==**Even/odd split**==:

  $$
  A(x) = A_e(x^2) + x\,A_o(x^2)
  $$

  - $A_e$: the **even-indexed** coefficients $a_0, a_2, \dots, a_{n-2}$
  - $A_o$: the **odd-indexed** coefficients $a_1, a_3, \dots, a_{n-1}$
  - both of degree $\le \frac{n}{2} - 1$, their coefficients found in $\Theta(n)$
- $A$ at $x_0, \dots, x_{n-1}$ = $A_e, A_o$ at the $n$ squares $x_0^2, \dots, x_{n-1}^2$: **half the degree, still $\boldsymbol{n}$ points**.

> [!NOTE]
>
> **Q. Can we use only $\boldsymbol{\frac{n}{2}}$ points? We need this to make the subproblems half the size.** *(slide question, pre-lecture)*
>
> - ==**$\boldsymbol{\pm}$ pairs**== (positive-negative pairs): $\pm x_0, \pm x_1, \dots, \pm x_{n/2-1}$, e.g. for $n = 8$:
>
>   ```text
>   size 8:     A       (degree ≤ 7)   at  +x₀ −x₀    +x₁ −x₁    +x₂ −x₂    +x₃ −x₃
>   squares:                                 \ /        \ /        \ /        \ /
>   size 4:     Aₑ, Aₒ  (degree ≤ 3)   at    x₀²        x₁²        x₂²        x₃²
>   ```
>
> **Case 1: arbitrary points** ❌
>
> $$
> \begin{aligned}
> \text{only the degree halves} \implies\ & \text{level } k \text{ combines } 2^k \text{ polynomials at all } n \text{ points}\\
> \implies\ & \Theta(n^2) \text{ in total, no gain}
> \end{aligned}
> $$
>
> **Case 2: $\boldsymbol{\pm}$ pairs** ✅
>
> $$
> \begin{aligned}
> (-x_i)^2 = x_i^2 \implies\ & \text{only } \tfrac{n}{2} \text{ distinct squares } x_0^2, \dots, x_{n/2-1}^2\\
> \implies\ & A(\pm x_i) = A_e(x_i^2) \pm x_iA_o(x_i^2) && (O(1) \text{ per pair})
> \end{aligned}
> $$
>
> - if every level splits into $\pm$ pairs, master theorem, case 2 ($f(n) = \Theta(n) = \Theta(n^{\log_2 2})$):
>
>   $$
>   T(n) = 2T(\frac{n}{2}) + \Theta(n) = \Theta(n\log n)
>   $$

### 3.2 Real Points Pair Only Once

Example, $n = 8$: $A(x) = 3 + 4x + 6x^2 + 2x^3 + 4x^4 + 10x^5 + x^6$ at $1, -1, 2, -2, 3, -3, 4, -4$:

1. split:

   $$
   \begin{gathered}
   A(x) = \big(3 + 6x^2 + 4(x^2)^2 + (x^2)^3\big) + x\big(4 + 2x^2 + 10(x^2)^2\big)\\
   \Rightarrow\; A_e(y) = 3 + 6y + 4y^2 + y^3, \quad A_o(y) = 4 + 2y + 10y^2
   \end{gathered}
   $$

2. evaluate $A_e$, $A_o$ only at the $\frac{n}{2} = 4$ squares $y = 1, 4, 9, 16$
3. combine each pair, e.g. at $\pm 3$:

   $$
   A(\pm 3) = A_e(9) \pm 3A_o(9)
   $$

> [!NOTE]
>
> **Q. How to continue? How to keep the set of points consisting of pairs of the form $\boldsymbol{x, -x}$?** *(slide question, pre-lecture)*
>
> - Next level: $A_e$, $A_o$ split again → their $\frac{n}{2}$ points must be **$\boldsymbol{\pm}$ pairs $\boldsymbol{y, -y}$** themselves (then $\frac{n}{4}$ points), and so on down to $1$ point.
>
> **Case 1: real numbers** ❌
>
> $$
> \begin{aligned}
> y = x^2 \ge 0 \implies\ & 1, 4, 9, 16 \text{ contain no pair } y, -y\\
> \implies\ & \text{the trick works only at the top level}
> \end{aligned}
> $$
>
> **Case 2: complex numbers** ✅
>
> - built backward from the point $1$ at the bottom: each level = the square roots of the level below
> - $\pm\sqrt{1} = \pm 1$, then $\pm 1$ and $\pm\sqrt{-1} = \pm i$, …
> - these are the **$\boldsymbol{n}$-th roots of unity**: $\pm$ paired, and their squares, the $(\frac{n}{2})$-th roots, $\pm$ paired again

## 4. Complex Roots of Unity

### 4.1 Complex Numbers in Polar Form

- ==**Complex number**== $z = a + bi$ ($i^2 = -1$): the point $(a, b)$ of the complex plane.
- ==**Polar form**== $z = r(\cos\theta + i\sin\theta) = re^{i\theta}$, written $(r, \theta)$:
  - ==**length**== $r = \sqrt{a^2 + b^2}$
  - ==**angle**== $\theta \in [0, 2\pi)$, with $\cos\theta = \frac{a}{r}$, $\sin\theta = \frac{b}{r}$, reduced modulo $2\pi$
  - e.g. $-1 = (1, \pi)$, $i = (1, \frac{\pi}{2})$, $5 + 5i = (5\sqrt2, \frac{\pi}{4})$
- Multiplying is easy in polar form: **multiply the lengths, add the angles**:

  $$
  (r_1, \theta_1) \times (r_2, \theta_2) = (r_1r_2,\ \theta_1 + \theta_2)
  $$

  - $-z = (r, \theta + \pi)$, since $-1 = (1, \pi)$
  - $z$ on the ==**unit circle**== ($r = 1$): $z^n = (1, n\theta)$
  - ==**conjugate**== $\bar z = a - bi = (r, -\theta)$
    - on the unit circle, $\bar z = z^{-1}$

### 4.2 The $n$-th Roots of Unity

- ==**$\boldsymbol{n}$-th roots of unity**==: the $n$ solutions of $z^n = 1$:

  $$
  \begin{aligned}
  z^n = 1 \iff\ & (r^n, n\theta) = (1, 0)\\
  \iff\ & r = 1,\ \theta \text{ a multiple of } \tfrac{2\pi}{n}\\
  \implies\ & n \text{ points equally spaced on the unit circle, starting at } 1
  \end{aligned}
  $$

  $$
  \omega = e^{2\pi i/n} = \cos\tfrac{2\pi}{n} + i\sin\tfrac{2\pi}{n}, \qquad \text{roots: } \omega^0 = 1,\ \omega,\ \omega^2,\ \dots,\ \omega^{n-1}
  $$

- $\omega$ is a ==**primitive**== root: **by taking powers of $\boldsymbol{\omega}$ we get all the roots** $\omega^0, \dots, \omega^{n-1}$, all distinct.
  - $n = 2$: $\omega = -1$
  - $n = 4$: $\omega = i$, roots $1, i, -1, -i$
  - $n = 8$: $\omega = e^{i\pi/4} = \frac{1 + i}{\sqrt2}$
  - $-1$ is a 4th root but not primitive: its powers are $1, -1, 1, -1$
- Exponents work modulo $n$: $\omega^k = \omega^{k \bmod n}$, e.g. $\omega^{-1} = \omega^{n-1}$.

```text
                              ● ω² = i
     ω³ = (−1 + i)/√2 ●       │       ● ω¹ = (1 + i)/√2
                              │
                              │
          ω⁴ = −1 ●───────────┼───────────● ω⁰ = 1
                              │
                              │
             ω⁵ = −ω¹ ●       │       ● ω⁷ = −ω³
                              ● ω⁶ = −i
```

The 8th roots of unity, $\frac{2\pi}{8} = 45^\circ$ apart: the lower half is the upper half negated.

- For **even $\boldsymbol{n}$**, $\omega^{n/2} = (1, \pi) = -1$, so:
  1. the roots are **$\boldsymbol{\pm}$ paired**: $\omega^{j+n/2} = -\omega^j$, i.e. $-(1, \theta) = (1, \theta + \pi)$
  2. **their squares are the $\boldsymbol{(\frac{n}{2})}$-th roots of unity**: $(\omega^j)^2 = (\omega^2)^j$, and $\omega^2 = e^{2\pi i/(n/2)}$ is a primitive $(\frac{n}{2})$-th root
  - each $(\frac{n}{2})$-th root $\omega^{2j}$ is the square of **two $\boldsymbol{\pm}$ paired** $n$-th roots, $\pm\omega^j$
- ==**Sum of powers**==, a geometric series with ratio $\omega^k$, where $\omega^k \ne 1$ unless $n \mid k$ ($\omega$ primitive):

  $$
  \sum_{m=0}^{n-1}\omega^{km} = \begin{cases} n & \text{if } n \mid k\\[2pt] \dfrac{1 - \omega^{kn}}{1 - \omega^k} = 0 & \text{otherwise}\end{cases}
  $$

> [!NOTE]
>
> **Q. The $\boldsymbol{n}$th roots of unity:** *(DPV 2.7)*
>
> - **What is the sum of the $\boldsymbol{n}$th roots of unity?**
>
>   $$
>   \sum_{j=0}^{n-1}\omega^j = \begin{cases}\frac{1 - \omega^n}{1 - \omega} = 0 & n \ge 2\text{: sum of powers, } k = 1\\ 1 & n = 1\end{cases}
>   $$
>
> - **What is their product if $\boldsymbol{n}$ is odd? If $\boldsymbol{n}$ is even?**
>
>   $$
>   \begin{aligned}
>   \prod_{j=0}^{n-1}\omega^j &= \omega^{0 + 1 + \dots + (n-1)} = \omega^{n(n-1)/2} = e^{\frac{2\pi i}{n}\cdot\frac{n(n-1)}{2}} = e^{i\pi(n-1)}\\
>   &= (-1)^{n-1} = \begin{cases}1 & n \text{ odd}\\ -1 & n \text{ even}\end{cases}
>   \end{aligned}
>   $$

### 4.3 Squares Stay Paired

For $n$ a power of 2, **roots are paired, their squares are also paired, …**:

```text
8th roots:   1    −1     i    −i     ω    −ω     ω³   −ω³
              \  /        \  /        \  /        \  /
4th roots:     1           −1          i           −i
                 \        /              \        /
2nd roots:           1                       −1
                        \                  /
1st root:                        1
```

Each node is the square of the pair above it ($\omega = e^{i\pi/4}$).

- Level $k$ of the recursion uses the $(\frac{n}{2^k})$-th roots: **$\boldsymbol{\pm}$ paired at every level**, down to the single root $1$.

  → the $\pm$ pair split never gets stuck

## 5. The FFT: Evaluation at the Roots of Unity

- ==**FFT**==$(a, \omega)$:
  - input: the coefficients $a = (a_0, \dots, a_{n-1})$ of $A$, $n$ a **power of 2**, and $\omega$, a **primitive** $n$-th root of unity
  - output: the values $A(\omega^0), A(\omega^1), \dots, A(\omega^{n-1})$
- In the course code's names:

```python
import cmath

def recursive_fft(a, w_n):                     # w_n: a primitive n-th root of 1
    n = len(a)                                 # a power of 2
    if n == 1:                                 # w_n = 1: A = a0, a constant
        return a
    y_even = recursive_fft(a[::2], w_n * w_n)  # s:  A_e at the (n/2)-th roots
    y_odd = recursive_fft(a[1::2], w_n * w_n)  # s': A_o at the (n/2)-th roots
    y, w = [0] * n, 1                          # w = w_n^j
    for j in range(n // 2):                    # n/2 butterflies
        y[j] = y_even[j] + w * y_odd[j]            # A(w^j)
        y[j + n // 2] = y_even[j] - w * y_odd[j]   # A(-w^j) = A(w^(j + n/2))
        w *= w_n
    return y

def fft(a):                                    # w = e^(2 pi i/n)
    return recursive_fft(a, cmath.exp(2j * cmath.pi / len(a)))
```

- **Correct**, by induction on $n$, with $\omega^2$ a primitive $(\frac{n}{2})$-th root:

  $$
  \begin{aligned}
  \text{the 2 calls} \implies\ & A_e, A_o \text{ at } (\omega^2)^j = \omega^{2j},\ j < \tfrac{n}{2} && \text{(IH)}\\
  \text{the loop} \implies\ & A(\pm\omega^j) = A_e(\omega^{2j}) \pm \omega^jA_o(\omega^{2j}) && (-\omega^j = \omega^{j+n/2})
  \end{aligned}
  $$

- **Cost**: the split $\Theta(n)$, two calls of size $\frac{n}{2}$, $\frac{n}{2}$ butterflies of $\Theta(1)$:

  $$
  \begin{aligned}
  T(n) =\ & 2T(\frac{n}{2}) + O(n)\\
  =\ & O(n\log n) && \text{(master theorem, case 2: } f(n) = \Theta(n^{\log_2 2}))
  \end{aligned}
  $$

- $n$ must be a power of 2 so that every level splits into $\pm$ pairs: pad $a$ with 0s up to the next power of 2.

> $n = 10^6$: $\sim 2 \times 10^7$ operations instead of $\sim 10^{12}$.

## 6. Interpolation: The Inverse FFT

$$
\langle\text{values}\rangle = \text{FFT}(\langle\text{coefficients}\rangle, \omega), \qquad \langle\text{coefficients}\rangle = \frac1n\,\text{FFT}(\langle\text{values}\rangle, \omega^{-1})
$$

### 6.1 The FFT as a Matrix Product

- At the points $x_j = \omega^j$, the Vandermonde matrix is $M_n(\omega)$, with **entry $\boldsymbol{(j, k) = \omega^{jk}}$** (rows and columns counted from 0):

  $$
  \underbrace{\begin{bmatrix}A(\omega^0)\\A(\omega^1)\\\vdots\\A(\omega^{n-1})\end{bmatrix}}_{A(\omega)}
  =
  \underbrace{\begin{bmatrix}1 & 1 & 1 & \cdots & 1\\1 & \omega & \omega^2 & \cdots & \omega^{n-1}\\1 & \omega^2 & \omega^4 & \cdots & \omega^{2(n-1)}\\\vdots & \vdots & \vdots & & \vdots\\1 & \omega^{n-1} & \omega^{2(n-1)} & \cdots & \omega^{(n-1)(n-1)}\end{bmatrix}}_{M_n(\omega)}
  \begin{bmatrix}a_0\\a_1\\\vdots\\a_{n-1}\end{bmatrix}
  $$

- ==**$\boldsymbol{\textbf{FFT}(a, \omega) = M_n(\omega)\,a}$**==: the FFT computes this matrix-vector product.
  - $M_n(\omega)\,a$: the ==**discrete Fourier transform (DFT)**== of $a$
  - in $O(n\log n)$ instead of $n^2$ multiplications
- **Only $\boldsymbol{n}$ different values in the whole matrix**: $\omega^0, \dots, \omega^{n-1}$, since $\omega^{jk} = \omega^{jk \bmod n}$.

### 6.2 Inversion Formula

- **Fact from linear algebra**:

  $$
  M_n(\omega)^{-1} = \frac1n\,M_n(\omega^{-1})
  $$

  *Proof.*

  $$
  \begin{aligned}
  \big(M_n(\omega)\,M_n(\omega^{-1})\big)_{jk} =\ & \sum_{m=0}^{n-1}\omega^{jm}\,\omega^{-mk}\\
  =\ & \sum_{m=0}^{n-1}\big(\omega^{j-k}\big)^m && \text{(a sum of powers)}\\
  =\ & \begin{cases} n & j = k\\ 0 & j \ne k \end{cases} && (0 < \lvert j - k\rvert < n \text{ for } j \ne k)\\
  \implies M_n(\omega)\,M_n(\omega^{-1}) =\ & nI
  \end{aligned}
  $$

- **Interpolation**, in **$\boldsymbol{O(n\log n)}$**:

  $$
  \begin{aligned}
  a =\ & M_n(\omega)^{-1}A(\omega)\\
  =\ & \frac1n\,M_n(\omega^{-1})\,A(\omega)\\
  =\ & \frac1n\,\text{FFT}(A(\omega), \omega^{-1}) && (\omega^{-1} \text{ is a primitive } n\text{-th root too})
  \end{aligned}
  $$

- $\omega^{-1} = \bar\omega = \omega^{n-1}$: $\omega$ mirrored in the real axis.
  - **not $\boldsymbol{-\omega}$** ($\omega$ turned by $\pi$), except for $n = 4$, where $i^{-1} = -i$
- $n = 4$, $\omega = i$, $\omega^{-1} = -i$:

  $$
  M_4(i) = \begin{bmatrix}1 & 1 & 1 & 1\\1 & i & -1 & -i\\1 & -1 & 1 & -1\\1 & -i & -1 & i\end{bmatrix}, \qquad M_4(i)^{-1} = \frac14 M_4(-i) = \frac14\begin{bmatrix}1 & 1 & 1 & 1\\1 & -i & -1 & i\\1 & -1 & 1 & -1\\1 & i & -1 & -i\end{bmatrix}
  $$

```python
def ifft(y):                                   # (1/n) FFT(y, w^-1)
    n = len(y)
    return [v / n for v in recursive_fft(y, cmath.exp(-2j * cmath.pi / n))]
```

> The columns of $M_n(\omega)$ are orthogonal: $M_n(\omega)\overline{M_n(\omega)} = nI$, since $\overline{\omega^{jk}} = \omega^{-jk}$.
>
> - the FFT rotates $a$ into this **Fourier basis**, the inverse rotates it back

## 7. The Butterfly Circuit

<img src="assets/lec2.1-butterfly.png" alt="FFT_n circuit: FFT_{n/2} with ω² on a0, a2, …, a(n−2) gives s_j; FFT_{n/2} with ω² on a1, a3, …, a(n−1) gives s'_j; a butterfly combines them into r_j and r_(j+n/2)" style="zoom:40%;" />

$\text{FFT}_n$ = two $\text{FFT}_{n/2}$ with $\omega^2$, on $A_e$'s and on $A_o$'s coefficients, + one butterfly per $j = 0, \dots, \frac{n}{2} - 1$.

- Notation:
  - wires carry numbers **left to right**
  - a **weight $\boldsymbol{j}$** means **multiply the number on this wire by $\boldsymbol{\omega^j}$**
  - an unlabeled wire passes it unchanged (weight $\omega^0 = 1$)
  - **two wires coming into a junction from the left are added**
- ==**Butterfly**==, the X-shaped pair of wires:

  $$
  \begin{aligned}
  r_j =\ & s_j + \omega^js'_j\\
  r_{j+n/2} =\ & s_j - \omega^js'_j && (\omega^{j+n/2} = -\omega^j)
  \end{aligned}
  $$

  - $s_j = A_e(\omega^{2j})$, $s'_j = A_o(\omega^{2j})$ → $r_j = A(\omega^j)$, $r_{j+n/2} = A(-\omega^j)$
- **Unrolled** completely:
  1. $\log_2 n$ levels of $\frac{n}{2}$ butterflies ($n$ nodes) → **$\boldsymbol{O(n\log n)}$** operations
  2. the inputs in **bit-reversed** order: every level puts its even indices first
     - $n = 8$: $0, 4, 2, 6, 1, 5, 3, 7$
     - in binary, $000, 100, 010, 110, 001, 101, 011, 111$: the binary of $0, \dots, 7$ mirrored
  3. a **unique path** from each $a_j$ to each $A(\omega^k)$, with weights summing to $jk \bmod n$ → $a_j$ contributes $a_j\omega^{jk}$
  4. a natural fit for **parallel** hardware

```text
                        FFT(a₀ a₁ a₂ a₃ a₄ a₅ a₆ a₇), ω
                      /                                  \
      FFT(a₀ a₂ a₄ a₆), ω²                    FFT(a₁ a₃ a₅ a₇), ω²
         /             \                         /             \
FFT(a₀ a₄), ω⁴    FFT(a₂ a₆), ω⁴        FFT(a₁ a₅), ω⁴    FFT(a₃ a₇), ω⁴
   /     \           /     \               /     \           /     \
 a₀        a₄      a₂        a₆          a₁        a₅      a₃        a₇
```

The recursion for $n = 8$ ($\omega^4 = -1$): the leaves come out bit-reversed.

> [!NOTE]
>
> **Q. The Hadamard matrices $\boldsymbol{H_0, H_1, H_2, \dots}$ are defined as follows:**
>
> - **$\boldsymbol{H_0}$ is the $\boldsymbol{1 \times 1}$ matrix $\boldsymbol{\begin{bmatrix}\boldsymbol{1}\end{bmatrix}}$**
> - **For $\boldsymbol{k > 0}$, $\boldsymbol{H_k}$ is the $\boldsymbol{2^k \times 2^k}$ matrix $\boldsymbol{H_k = \begin{bmatrix}\boldsymbol{H_{k-1}} & \boldsymbol{H_{k-1}}\\\boldsymbol{H_{k-1}} & \boldsymbol{-H_{k-1}}\end{bmatrix}}$**
>
> **Show that if $\boldsymbol{v}$ is a column vector of length $\boldsymbol{n = 2^k}$, then the matrix-vector product $\boldsymbol{H_kv}$ can be calculated using $\boldsymbol{O(n\log n)}$ operations. Assume that all the numbers involved are small enough that basic arithmetic operations like addition and multiplication take unit time.** *(DPV 2.28)*
>
> - **Idea**: split $v$ into halves $v_1, v_2$
>   - the block form needs only **two half-size products**, combined by butterflies with weights $\pm 1$:
>
>     $$
>     \begin{aligned}
>     H_kv =\ & \begin{bmatrix}H_{k-1} & H_{k-1}\\H_{k-1} & -H_{k-1}\end{bmatrix}\begin{bmatrix}v_1\\v_2\end{bmatrix} && \text{(definition of } H_k)\\
>     =\ & \begin{bmatrix}H_{k-1}v_1 + H_{k-1}v_2\\H_{k-1}v_1 - H_{k-1}v_2\end{bmatrix} && \text{(block multiplication)}
>     \end{aligned}
>     $$
>
> ```python
> def hadamard(v):
>     n = len(v)
>     if n == 1:                                         # H_0 v = v
>         return v
>     u, u1 = hadamard(v[:n // 2]), hadamard(v[n // 2:])  # H_{k-1} v1, H_{k-1} v2
>     return [x + y for x, y in zip(u, u1)] + [x - y for x, y in zip(u, u1)]
> ```
>
> - **Correct**, by induction on $k$: the two calls return $H_{k-1}v_1$, $H_{k-1}v_2$.
> - **Cost**: two half-size products + $n$ additions or subtractions, as for the FFT (master theorem, case 2):
>
>   $$
>   T(n) = 2T(\frac{n}{2}) + \Theta(n) = \Theta(n\log n)
>   $$
>
>   - the direct product takes $\Theta(n^2)$

### 7.1 Small FFTs by Hand

- **Matrix way**: output $j$ = row $j$ of $M_n(\omega)$ times $a$, e.g. $A(i) = a_0 + ia_1 - a_2 - ia_3$.
- **Butterfly way**, $n = 4$: the halves use $\omega^2 = -1$, and $\text{FFT}((u, v), -1) = (u + v, u - v)$:

| | FFT, $\boldsymbol{\omega = i}$ | inverse: $\boldsymbol{\omega^{-1} = -i}$, then $\boldsymbol{\mathbin{÷} 4}$ |
|---|---|---|
| evens $(a_0, a_2)$ | $s_0 = a_0 + a_2$, $s_1 = a_0 - a_2$ | same |
| odds $(a_1, a_3)$ | $s'_0 = a_1 + a_3$, $s'_1 = a_1 - a_3$ | same |
| $r_0$, $r_2$ | $s_0 \pm s'_0$ | same |
| $r_1$, $r_3$ | $s_1 \pm i\,s'_1$ | $s_1 \mp i\,s'_1$ |

Output, in this order:

$$
(r_0, r_1, r_2, r_3) = \big(A(1), A(i), A(-1), A(-i)\big)
$$

> [!NOTE]
>
> **Q. (DPV 2.8) Practice with the fast Fourier transform.** *(HW2, 2024 HW2)*
>
> **(a) What is the FFT of $\boldsymbol{(1, 0, 0, 0)}$? What is the appropriate value of $\boldsymbol{\omega}$ is this case? And of which sequence is $\boldsymbol{(1, 0, 0, 0)}$ the FFT?**
>
> - 4 entries → $n = 4$, **$\boldsymbol{\omega = e^{2\pi i/4} = i}$**, primitive: $i, i^2 = -1, i^3 = -i, i^4 = 1$
>   - the inverse uses $\omega^{-1} = -i$ and $\frac14$
> - FFT: $M_4(i)\,(1, 0, 0, 0)^T$ = column 0 of $M_4(i)$ = **$\boldsymbol{(1, 1, 1, 1)}$**: $A(x) = 1$ is $1$ at every point
> - $(1, 0, 0, 0)$ is the FFT of **$\boldsymbol{(\frac14, \frac14, \frac14, \frac14)}$**:
>
>   $$
>   \frac14\,\text{FFT}((1, 0, 0, 0), -i) = \frac14(1, 1, 1, 1)
>   $$
>
> **(b) Repeat for $\boldsymbol{(1, 0, 1, -1)}$.**
>
> - $\omega = i$ again, and the FFT is $A(x) = 1 + x^2 - x^3$ at $1, i, -1, -i$:
>
>   $$
>   \begin{aligned}
>   A(1) &= 1 + 1 - 1 = 1\\
>   A(i) &= 1 + i^2 - i^3 = 1 - 1 + i = i\\
>   A(-1) &= 1 + 1 + 1 = 3\\
>   A(-i) &= 1 + (-i)^2 - (-i)^3 = 1 - 1 - i = -i
>   \end{aligned}
>   $$
>
>   → FFT = **$\boldsymbol{(1, i, 3, -i)}$**
>
> - $(1, 0, 1, -1)$ is the FFT of $\frac14 M_4(-i)\,(1, 0, 1, -1)^T$, the rows of $M_4(-i)$ times $(1, 0, 1, -1)$:
>
>   $$
>   \tfrac14\,(1 + 1 - 1,\ 1 - 1 - i,\ 1 + 1 + 1,\ 1 - 1 + i) = (\tfrac14, -\tfrac i4, \tfrac34, \tfrac i4)
>   $$
>
>   → **$\boldsymbol{(\frac14, -\frac i4, \frac34, \frac i4)}$**
>
> - with $\omega = -i$, also primitive (numpy's convention, the 2024 solution's choice):
>   - the values come in the order $A(1), A(-i), A(-1), A(i)$
>   - FFT $= (1, -i, 3, i)$
>   - inverse $= (\frac14, \frac i4, \frac34, -\frac i4)$

## 8. Multiplying Polynomials with the FFT

To compute $C = A \cdot B$:

1. **$\boldsymbol{n}$** = the smallest power of 2 with $n \ge \deg A + \deg B + 1$, the number of coefficients of $C$
2. **$\boldsymbol{\omega = e^{2\pi i/n}}$**:
   - $n = 4$ → $i$
   - $n = 8$ → $\frac{1 + i}{\sqrt2}$
3. **pad** $a$ and $b$ with 0s to length $n$
4. **evaluate**: $\text{FFT}(a, \omega)$ and $\text{FFT}(b, \omega)$: $O(n\log n)$
5. **multiply pointwise**: $C(\omega^j) = A(\omega^j)B(\omega^j)$: $O(n)$
6. **interpolate**: $c = \frac1n\,\text{FFT}(C(\omega), \omega^{-1})$, in $O(n\log n)$
   - the entries above $\deg C$ come out $0$

- Total **$\boldsymbol{O(n\log n)}$**.
  - $n < 2(\deg A + \deg B + 1)$ → **$\boldsymbol{O(d\log d)}$** for two degree-$d$ polynomials

```python
def polynomial_multiply(a, b):
    m = len(a) + len(b) - 1                    # deg C + 1 coefficients
    n = 1
    while n < m:                               # smallest power of 2 >= m
        n *= 2
    a, b = a + [0] * (n - len(a)), b + [0] * (n - len(b))    # pad with 0s
    c = ifft([u * v for u, v in zip(fft(a), fft(b))])        # C(w^j) = A(w^j) B(w^j)
    return [round(v.real, 9) for v in c[:m]]   # drop the float error
```

```python
>>> polynomial_multiply([1, 1], [1, 0, 1])       # (1 + x)(1 + x^2)
[1.0, 1.0, 1.0, 1.0]
>>> polynomial_multiply([1, 1, 2], [2, 3])       # (1 + x + 2x^2)(2 + 3x)
[2.0, 5.0, 7.0, 6.0]
```

> The course's `polynomial_multiply` pads $n$ zeros in front instead, i.e. multiplies $A$ and $B$ by $x^n$.
>
> - harmless: $(\omega^j)^{2n} = 1$ at the $2n$ points it uses

> [!IMPORTANT]
>
> **Too small an $\boldsymbol{n}$ wraps around**: $\omega^n = 1$ → position $k$ of the result gets $c_k + c_{k+n}$.
>
> - 5 coefficients → $n = 8$:
>
>   $$
>   (1 + 2x + 3x^2)(2 + x + 4x^2) = 2 + 5x + 12x^2 + 11x^3 + 12x^4
>   $$
>
> - $n = 4$ returns $(14, 5, 12, 11)$: $c_0 + c_4 = 2 + 12$
>
> Other slips:
>
> - $\omega$ not primitive, e.g. $\omega = -1$ for $n = 4$: the points $1, -1, 1, -1$ repeat → $M_4(-1)$ singular, no interpolation
> - $\omega$ instead of $\omega^{-1}$ in step 6 reverses the output:
>
>   $$
>   \frac1n\,\text{FFT}(\text{FFT}(a, \omega), \omega) = (a_0, a_{n-1}, \dots, a_1)
>   $$
>
> - the $\frac1n$ forgotten, or applied at every level of the recursion: once, to the final output (or $\frac12$ per level)

> [!NOTE]
>
> **Q. Ben multiplies two polynomials with the FFT. In his small example, $\boldsymbol{a = (0, 1)}$ and $\boldsymbol{b = (0, 1)}$, both $\boldsymbol{0 + x}$, and he computes:**
>
> $$
> \begin{gathered}
> A = F(a) = B = F(b) = (1, -1)\\
> C = A * B = (1, 1), \qquad c = F^{-1}(C) = (1, 0)
> \end{gathered}
> $$
>
> **So $\boldsymbol{c}$ is $\boldsymbol{1 + 0 \cdot x}$, clearly wrong. Point out his mistake in one sentence. Ben swears that his FFT $\boldsymbol{F}$ and inverse FFT $\boldsymbol{F^{-1}}$ are correct.** *(MIT 6.046 Quiz 1)*
>
> **No padding**: the product $x^2$ has degree 2 and needs $n \ge 3$ points, i.e. $n = 4$. With $n = 2$, $x^2$ wraps around onto $x^0$.
>
> - padded, $n = 4$, $\omega = i$:
>
>   $$
>   \begin{gathered}
>   A = B = \text{FFT}(0, 1, 0, 0) = (1, i, -1, -i), \qquad C = (1, -1, 1, -1)\\
>   c = \tfrac14\,\text{FFT}(C, -i) = (0, 0, 1, 0) = x^2
>   \end{gathered}
>   $$
>
> - his pointwise product $A * B$ is right: no convolution, no reversed $b$

> [!NOTE]
>
> **Q. (DPV 2.9) Practice with polynomial multiplication by FFT.** *(HW2, 2024 HW2)*
>
> **(a) Suppose that you want to multiply the two polynomials $\boldsymbol{x + 1}$ and $\boldsymbol{x^2 + 1}$ using the FFT. Choose an appropriate power of two, find the FFT of the two sequences, multiply the results componentwise, and compute the inverse FFT to get the final result.**
>
> - **setup**: $\deg C = 1 + 2 = 3$ → 4 coefficients → **$\boldsymbol{n = 4}$, $\boldsymbol{\omega = i}$**
>   - padded sequences: $x + 1$ → $a = (1, 1, 0, 0)$, $x^2 + 1$ → $b = (1, 0, 1, 0)$
> - **FFTs** = the values at $1, i, -1, -i$:
>   - $\text{FFT}(a, i)$ = values of $1 + x$ = **$\boldsymbol{(2, 1 + i, 0, 1 - i)}$**
>   - $\text{FFT}(b, i)$ = values of $1 + x^2$ = **$\boldsymbol{(2, 0, 2, 0)}$**
>   - the official solution's last entry of $\text{FFT}(a)$, "$i - 1$", is a typo for $1 - i$
> - componentwise product: **$\boldsymbol{(4, 0, 0, 0)}$**
> - inverse FFT:
>
>   $$
>   \frac14\,\text{FFT}((4, 0, 0, 0), -i) = \frac14 \cdot 4 \cdot (\text{column 0 of } M_4(-i)) = (1, 1, 1, 1)
>   $$
>
> - **$\boldsymbol{(x + 1)(x^2 + 1) = 1 + x + x^2 + x^3}$**
>
> **(b) Repeat for the pair of polynomials $\boldsymbol{1 + x + 2x^2}$ and $\boldsymbol{2 + 3x}$.**
>
> - $\deg C = 2 + 1 = 3$ → **$\boldsymbol{n = 4}$, $\boldsymbol{\omega = i}$**, with $a = (1, 1, 2, 0)$ and $b = (2, 3, 0, 0)$
> - $\text{FFT}(a, i)$ by butterflies: $s = (1 + 2, 1 - 2) = (3, -1)$, $s' = (1 + 0, 1 - 0) = (1, 1)$
>
>   → $(3 + 1, -1 + i, 3 - 1, -1 - i)$ = **$\boldsymbol{(4, -1 + i, 2, -1 - i)}$**
>
> - $\text{FFT}(b, i)$ = values of $2 + 3x$ at $1, i, -1, -i$ = **$\boldsymbol{(5, 2 + 3i, -1, 2 - 3i)}$**
> - componentwise product:
>
>   $$
>   \begin{aligned}
>   4 \cdot 5 &= 20\\
>   (-1 + i)(2 + 3i) &= -2 - 3i + 2i + 3i^2 = -5 - i\\
>   2 \cdot (-1) &= -2\\
>   (-1 - i)(2 - 3i) &= -2 + 3i - 2i + 3i^2 = -5 + i
>   \end{aligned}
>   $$
>
>   → **$\boldsymbol{(20, -5 - i, -2, -5 + i)}$**
>
> - inverse FFT, butterflies with $\omega^{-1} = -i$, then $\mathbin{÷} 4$:
>
>   $$
>   \begin{aligned}
>   s &= (20 + (-2),\ 20 - (-2)) = (18, 22)\\
>   s' &= \big((-5 - i) + (-5 + i),\ (-5 - i) - (-5 + i)\big) = (-10, -2i)\\
>   r &= (18 - 10,\ 22 + (-i)(-2i),\ 18 + 10,\ 22 - (-i)(-2i)) = (8, 20, 28, 24)\\
>   \frac{r}{4} &= (2, 5, 7, 6)
>   \end{aligned}
>   $$
>
> - **$\boldsymbol{(1 + x + 2x^2)(2 + 3x) = 2 + 5x + 7x^2 + 6x^3}$**

> [!NOTE]
>
> **Q. The Fourier transform (FT) also works in modular arithmetic, for example modulo 7.** *(DPV 2.30)*
>
> **(a) There is a number $\boldsymbol{\omega}$ such that all the powers $\boldsymbol{\omega, \omega^2, \dots, \omega^6}$ are distinct (modulo 7). Find this $\boldsymbol{\omega}$, and show that $\boldsymbol{\omega + \omega^2 + \dots + \omega^6 = 0}$.**
>
> **$\boldsymbol{\omega = 3}$**:
>
> $$
> 3^1, 3^2, \dots, 3^6 \equiv 3, 2, 6, 4, 5, 1 \pmod 7, \qquad 3 + 2 + 6 + 4 + 5 + 1 = 21 \equiv 0
> $$
>
> - $3$ plays the role of $e^{2\pi i/6}$: $3^6 \equiv 1$, all powers distinct → the sum of powers is 0, as for the complex roots
> - $\omega = 5 = 3^{-1}$ works too
>
> **(b) Using the matrix form of the FT, produce the transform of the sequence $\boldsymbol{(0, 1, 1, 1, 5, 2)}$ modulo 7: multiply it by $\boldsymbol{M_6(\omega)}$, all arithmetic modulo 7.**
> $$
> M_6(3)= \begin{bmatrix} 1&1&1&1&1&1\\ 1&3&2&6&4&5\\ 1&2&4&1&2&4\\ 1&6&1&6&1&6\\ 1&4&2&1&4&2\\ 1&5&4&6&2&3 \end{bmatrix} \pmod7.
> $$
> Entry $j$ = $A(3^j)$ for $A(x) = x + x^2 + x^3 + 5x^4 + 2x^5$, at $x = 1, 3, 2, 6, 4, 5$:
>
> $$
> \text{FT} = (3, 6, 4, 2, 3, 3), \qquad \text{e.g. } A(3) \equiv 3 + 2 + 6 + 5 \cdot 4 + 2 \cdot 5 = 41 \equiv 6
> $$
>
> **(c) Write down the matrix that performs the inverse FT. Show that multiplying by it returns the original sequence.**
> $$
> \begin{bmatrix} 6&6&6&6&6&6\\ 6&2&3&1&5&4\\ 6&3&5&6&3&5\\ 6&1&6&1&6&1\\ 6&5&3&6&5&3\\ 6&4&5&1&3&2 \end{bmatrix}
> $$
>
> $$
> \begin{aligned}
> M_6(\omega)^{-1} =\ & \frac16\,M_6(\omega^{-1})\\
> \equiv\ & 6\,M_6(5) \pmod 7 && (6 \cdot 6 \equiv 1,\ 3 \cdot 5 \equiv 1)
> \end{aligned}
> $$
>
> - entry $(j, k)$ = $6 \cdot 5^{jk} \bmod 7$
> - times $(3, 6, 4, 2, 3, 3)$ → $(0, 1, 1, 1, 5, 2)$, e.g. entry 0: $6(3 + 6 + 4 + 2 + 3 + 3) = 6 \cdot 21 \equiv 0$
>
> **(d) Show how to multiply the polynomials $\boldsymbol{x^2 + x + 1}$ and $\boldsymbol{x^3 + 2x - 1}$ using the FT modulo 7.**
>
> Degree 5 → 6 coefficients, $n = 6$, with $-1 \equiv 6$:
>
> $$
> \begin{aligned}
> \text{FT}(1, 1, 1, 0, 0, 0) &= (3, 6, 0, 1, 0, 3)\\
> \text{FT}(6, 2, 0, 1, 0, 0) &= (2, 4, 4, 3, 1, 1)\\
> \text{pointwise product} &= (6, 3, 0, 3, 0, 3)\\
> 6\,M_6(5)\,(6, 3, 0, 3, 0, 3) &= (6, 1, 1, 3, 1, 1)
> \end{aligned}
> $$
>
> → $x^5 + x^4 + 3x^3 + x^2 + x - 1$, as by direct multiplication.

### 8.1 Fast Convolution: Sums and Pattern Matching

- **Sums of pairs**: $x^u \cdot x^v = x^{u + v}$
  - in this product, the coefficient of $x^s$ counts the pairs $(u, v) \in U \times V$ with $u + v = s$:

    $$
    \Big(\sum_{u \in U} x^u\Big)\Big(\sum_{v \in V} x^v\Big)
    $$

- **Sliding dot products** of $p_0, \dots, p_{m-1}$ along $s_0, \dots, s_{n-1}$:

  $$
  \sum_{i=0}^{m-1} s_{j+i}\,p_i, \qquad 0 \le j \le n - m
  $$

  - with $p$ reversed, each is one coefficient of the product
- Values or lengths in $O(n)$ → one FFT product, **$\boldsymbol{O(n\log n)}$**, instead of all $\Theta(n^2)$ pairs or $\Theta(nm)$ alignments.

> [!NOTE]
>
> **Q. An array $\boldsymbol{A}$ holds $\boldsymbol{n}$ integers, each at most $\boldsymbol{O(n)}$ in size. Output every integer that can be made by summing:** *(CMU 15-451 recitation 13, Berkeley CS170 2026 spring HW7)*
>
> **(a) a pair of its elements, the same element allowed twice.**
>
> $p(x) = \sum_{i=0}^{n-1} x^{A[i]}$, of degree $O(n)$ (shift all values by the minimum if some are negative):
>
> $$
> p(x)^2 = \sum_{i,j=0}^{n-1} x^{A[i] + A[j]}
> $$
>
> The sums are the exponents with a nonzero coefficient, by one FFT product: $O(n\log n)$.
>
> **(b) a pair, without using the same element twice.**
>
> $p(x^2) = \sum_{i=0}^{n-1} x^{2A[i]}$ counts the pairs $i = j$:
>
> $$
> p(x)^2 - p(x^2)
> $$
>
> **(c) a triple, the same element allowed several times.**
>
> $$
> p(x)^3 = \sum_{i,j,k=0}^{n-1} x^{A[i] + A[j] + A[k]}
> $$
>
> - with $0 \le A[i] \le n$: some $A[i] + A[j] + A[k] = n$ iff $[x^n]\,p(x)^3 > 0$
> - one FFT of length $\ge 3n + 1$, cube each value, one inverse FFT: $O(n\log n)$, rounding the output to integers
>
> **(d) a triple, without using the same element more than once.**
>
> $$
> p(x)^3 - 3\,p(x^2)\,p(x) + 2\,p(x^3)
> $$
>
> - $p(x^2)p(x)$: the triples with $i = j$, and likewise $j = k$ and $i = k$
> - $p(x^3)$: the triples with $i = j = k$
>
> | triple | $\boldsymbol{p(x)^3}$ | $\boldsymbol{-3\,p(x^2)p(x)}$ | $\boldsymbol{+2\,p(x^3)}$ | total |
> |---|---|---|---|---|
> | $i, j, k$ distinct | 1 | 0 | 0 | 1 |
> | exactly two equal | 1 | $-1$ | 0 | 0 |
> | $i = j = k$ | 1 | $-3$ | 2 | 0 |

> [!NOTE]
>
> **Q. A source string $\boldsymbol{S[0..n-1]}$ consists of the symbols `a` and `b`, a pattern $\boldsymbol{P[0..m-1]}$, $\boldsymbol{m \ll n}$, of `a`, `b` and the wild card `*`, which matches one symbol, `a` or `b`. The other symbols must match exactly.**
>
> **Output the sorted list $\boldsymbol{M}$ of the positions $\boldsymbol{j}$ where $\boldsymbol{P}$ matches $\boldsymbol{S[j..j + m - 1]}$, e.g. `S = ababbab` and `P = ab*` give $\boldsymbol{M = [0, 2]}$.** *(MIT 6.046 PS2)*
>
> **(a) Describe a naive $\boldsymbol{O(nm)}$ algorithm.**
>
> Compare $P$ with $S[j..j + m - 1]$ for every $j = 0, \dots, n - m$: $O(m)$ each.
>
> **(b) Reduce the problem to polynomial multiplication, and illustrate on the example.**
>
> - encode `a`, `b`, `*` as $1$, $-1$, $0$
>   - a pair of symbols contributes:
>
>     $$
>     \begin{cases} 1 & \text{match}\\ -1 & \text{mismatch}\\ 0 & \text{wild card} \end{cases}
>     $$
>
> - $j$ matches iff the sum reaches $k$ = # non-`*` symbols of $P$:
>
>   $$
>   \sum_{i=0}^{m-1} S[j + i]\,P[i] = k
>   $$
>
> - this sum is a coefficient of a product, with $P$ reversed:
>
>   $$
>   \begin{gathered}
>   f_S(x) = \sum_{i=0}^{n-1} S[i]\,x^i, \qquad f_P(x) = \sum_{i=0}^{m-1} P[m - 1 - i]\,x^i\\
>   \Rightarrow\; [x^{m-1+j}]\,f_S f_P = \sum_{i=0}^{m-1} S[j + i]\,P[i], \qquad 0 \le j \le n - m
>   \end{gathered}
>   $$
>
> - example: $S \to (1, -1, 1, -1, -1, 1, -1)$, $P \to (1, -1, 0)$, $k = 2$:
>
>   $$
>   \begin{gathered}
>   (1 - x + x^2 - x^3 - x^4 + x^5 - x^6)(-x + x^2)\\
>   = -x + 2x^2 - 2x^3 + 2x^4 - 2x^6 + 2x^7 - x^8
>   \end{gathered}
>   $$
>
>   - $j = 0, \dots, 4$ ↔ $x^2, \dots, x^6$: coefficients $2, -2, 2, 0, -2$ → $M = [0, 2]$
>
> **(c) With an FFT for the product, what is the running time?**
>
> **$\boldsymbol{O(n\log n)}$**: one product of degree $< n + m \le 2n$, then one scan.
>
> **(d) Now a DNA strand $\boldsymbol{D[0..n-1]}$ over `A`, `C`, `G`, `T`, and a pattern over `A`, `C`, `G`, `T`, `*`, e.g. `D = ACGACCAT` and `P = AC*A` give $\boldsymbol{M = [0, 3]}$. Give an efficient algorithm, illustrated on the example.**
>
> 1. encode each symbol as 2 binary ones: `A`, `C`, `G`, `T`, `*` as `aa`, `ab`, `ba`, `bb`, `**`
> 2. solve (b)
> 3. keep the even matches, halved
>
> - `D` → `aa ab ba aa ab ab aa bb`, `P` → `aa ab ** aa`
> - binary matches at $0, 6$ → $M = [0, 3]$, still $O(n\log n)$
