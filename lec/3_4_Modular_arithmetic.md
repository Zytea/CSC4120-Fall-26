# Lec 3.4: Modular Arithmetic

## Exam Facts

**Congruence**

- ==**$\boldsymbol{x \bmod N}$**==:
  1. the **remainder** $r$ in $x = qN + r$, $0 \le r < N$
     - also for $x < 0$: $-15 \bmod 8 = 1$
  2. the **class** $\{x + kN : k \in \mathbb{Z}\}$
- ==**$\boldsymbol{x \equiv y \pmod N}$**== $\iff N \mid (x - y) \iff y = x + kN \iff$ same remainder → **$\boldsymbol{N}$ equivalence classes**.
- ==**Substitution rule**==: $x \equiv x'$, $y \equiv y'$ → $x \pm y \equiv x' \pm y'$, $xy \equiv x'y'$ → **reduce operands mod $\boldsymbol{N}$ at any stage**.
- **An exponent never reduces mod $\boldsymbol{N}$, only mod a period** $k$ with $x^k \equiv \pm 1$:

  $$
  y = qk + r \;\Rightarrow\; x^y = (x^k)^q\, x^r \equiv (\pm 1)^q\, x^r \pmod N
  $$

  - $2^5 \equiv 1 \pmod{31}$ → $2^{345} \equiv 1$
  - $2 \equiv -1 \pmod 3$ → $2^{2^{2006}} \equiv 1$

**Costs and algorithms**

- **Costs**, $n$-bit $x, y \in [0, N)$:

| Operation mod $\boldsymbol{N}$ | How | Cost |
|---|---|---|
| $x + y$, $x - y$ | $(x + y) - N\,\mathbf 1\{x + y \ge N\}$, $(x - y) + N\,\mathbf 1\{x < y\}$ | **$\boldsymbol{O(n)}$** |
| $xy$ | multiply ($O(n^2)$, $\le 2n$ bits), then divide by $N$ ($O(n^2)$) and keep the remainder | **$\boldsymbol{O(n^2)}$** |
| $\frac{x}{y}$ | $y^{-1}$ by extended Euclid ($O(n^3)$), then multiply | **$\boldsymbol{O(n^3)}$** |
| $x^y$ | repeated squaring, reducing mod $N$ after every multiplication | **$\boldsymbol{O(n^3)}$** |

- Multiplication and `divide`: $T(n) = T(n - 1) + O(n) = O(n^2)$
  - multiplication: one bit of $y$ per call
  - `divide`: one bit of $x$ per call

- **Division**:
  - ==**Inverse**== $a^{-1}$: $a a^{-1} \equiv 1 \pmod N$, unique
    - **exists $\boldsymbol{\iff \gcd(a, N) = 1}$** ($2^{-1} \bmod 6$ ❌)
    - $N$ prime → every $a \not\equiv 0$ has one
    - $\frac{x}{y} \equiv x \cdot y^{-1}$
  
  - **cancelling** $x$: $ax \equiv bx \Rightarrow a \equiv b$ for all $a$, $b$ $\iff \gcd(x, N) = 1$
  
  - ==**Euclid**==: $\gcd(a, b) = \gcd(b, a \bmod b)$, $\gcd(a, 0) = a$
    - $a \bmod b < \frac{a}{2}$ → **$\boldsymbol{\le 2n}$ calls**, $O(n^2)$ each → **$\boldsymbol{O(n^3)}$**
  
  - ==**Extended Euclid**==: $(x, y, d)$ with $ax + by = d = \gcd(a, b)$, $O(n^3)$:
  
    $$
    \operatorname{ext}(a, b) = \begin{cases} (1, 0, a) & b = 0\\ (y', x' - \lfloor \frac{a}{b} \rfloor y', d) & (x', y', d) = \operatorname{ext}(b, a \bmod b) \end{cases}
    $$
    $b x' + (a \bmod b) y' = d$, $a \bmod b = a - \lfloor \frac{a}{b} \rfloor b$
  
  - by hand: Euclid down, then back-substitute the remainders up to $ax + Ny = 1$ → $a^{-1} \equiv x \pmod N$
  
- ==**Repeated squaring**==, one recursive call, $z = x^{\lfloor y/2 \rfloor} \bmod N$:

  $$
  x^y \bmod N = \begin{cases} z^2 \bmod N & y \text{ even}\\ x z^2 \bmod N & y \text{ odd} \end{cases} \qquad T(n) = T(n - 1) + \Theta(n^2) = O(n^3)
  $$

  - ❌ $x^y$ in full: $\approx y \log x$ bits, exponential in $n$
  - ❌ $y - 1$ multiplications by $x$: $\approx 2^n$
  - ❌ squaring without reducing mod $N$: $s_k \approx n2^k$ bits at level $k$ → $O(n^2 4^n)$
    - no better than iterating: both $O(n^2y^2)$

| Question | Method |
|---|---|
| $x \bmod N$ for $x < 0$ | $x = qN + r$, $0 \le r < N$: $-15 = (-2) \cdot 8 + 1$ → $1$ |
| justify the substitution rule | $x' = x + kN$, $y' = y + lN$<br>change one operand at a time, each difference is a multiple of $N$<br>then transitivity |
| a sum or product of big numbers mod $N$ | reduce the operands first: $xy \bmod N = \big((x \bmod N)(y \bmod N)\big) \bmod N$ |
| $x^y \bmod N$ by hand | the least $k$ with $x^k \equiv \pm 1$, $y = qk + r$ → $x^y \equiv (\pm 1)^q x^r$ |
| is $a^y - b^z$ divisible by $N$? | each power by its period: $4^6 \equiv 9^6 \equiv 1 \pmod{35}$ → $4^{1536} - 9^{4824} \equiv 1 - 1 = 0$ |
| cost of an operation mod $N$ | $\pm$: $O(n)$<br>$\times$: $O(n^2)$<br>$\mathbin{÷}$ and $x^y$: $O(n^3)$ |
| correctness and cost of `divide` | induction on $x$: $x = 2\lfloor \frac x2 \rfloor + (x \bmod 2)$, $\le 1$ subtraction<br>→ $T(n) = T(n - 1) + O(n) = O(n^2)$ |
| does $a^{-1} \bmod N$ exist? | $\iff \gcd(a, N) = 1$, symmetric in $a$ and $N$ |
| $\frac{x}{y} \bmod N$ | $x \cdot y^{-1} \bmod N$, defined iff $\gcd(y, N) = 1$ |
| $\gcd(a, b)$ | $\gcd(a, b) = \gcd(b, a \bmod b)$ down to $\gcd(d, 0) = d$: $\le 2n$ calls, $O(n^3)$ |
| $a^{-1} \bmod N$ by hand | Euclid down, back-substitute up to $ax + Ny = 1$ → $a^{-1} \equiv x$<br>extended Euclid: $O(n^3)$ |
| may $x$ be cancelled in $ax \equiv bx$? | ✅ iff $\gcd(x, N) = 1$: $\begin{cases}\text{multiply by } x^{-1} & \gcd(x, N) = 1\\ a = \frac{N}{d},\ b = 0 \text{ refute it} & d = \gcd(x, N) > 1\end{cases}$ |
| cost of `mod_exp` | one bit of $y$ per call, $O(n^2)$ each: $T(n) = T(n - 1) + \Theta(n^2) = O(n^3)$ |
| cost of $x^y$ in full | level $k$ squares $s_k \approx n2^k$ bits: $\sum_{k=1}^{n} O(n^2 4^k) = O(n^2 4^n)$<br>iterative: $\sum_{i=1}^{y-1} O(in \cdot n) = O(n^2y^2)$ |

## 1. $x \bmod N$ and Congruence

- ==**Modular arithmetic**==: a system for dealing with a **restricted range of integers**, $0, 1, \dots, N - 1$, that wraps around like a clock.
- ==**$\boldsymbol{x \bmod N}$**==, two interpretations:
  1. **an integer**: the ==**remainder**== $r$ of $x$ divided by $N$: $x = qN + r$, $0 \le r < N$
  2. **an infinite set of integers**: $\{y : N \mid (x - y)\} = \{x + kN : k \in \mathbb{Z}\}$, **all integers** at the same clock time as $x$
- The remainder is never negative: $-15 = (-2) \cdot 8 + 1$ → $-15 \bmod 8 = 1$.

> Python's `%` and `//` follow this definition: `-15 % 8` is `1`, `-15 // 8` is `-2`.

- ==**Congruence**==: the equivalence relation $\equiv$ that "mod $N$" defines:

$$
x \equiv y \pmod N \iff N \text{ divides } (x - y) \iff y = x + kN \text{ for some } k \in \mathbb{Z}
$$

- Reflexive, symmetric, transitive → **$\boldsymbol{N}$ equivalence classes**, one per remainder $i = 0, \dots, N - 1$: $\{i + kN : k \in \mathbb{Z}\}$.
  - $x \equiv y \iff x \bmod N = y \bmod N$
  - each class holds negatives: $59 \equiv -1 \pmod{60}$, 59 minutes past the hour = 1 minute to the next

```text
 class  integers                                mod 8 clock
   0    ... -16  -8   0   8  16  24 ...              0
   1    ... -15  -7   1   9  17  25 ...          7       1
   2    ... -14  -6   2  10  18  26 ...        6           2
   3    ... -13  -5   3  11  19  27 ...          5       3
   4    ... -12  -4   4  12  20  28 ...              4
   5    ... -11  -3   5  13  21  29 ...
   6    ... -10  -2   6  14  22  30 ...
   7    ...  -9  -1   7  15  23  31 ...
```

Mod 8 **projects all integers onto a finite set**, the 8 clock positions: e.g. $14 \bmod 8 = 6$, and $6 + 3 = 9 \equiv 1$, 3 steps clockwise from 6.

## 2. Substitution Rule

- $\equiv \pmod N$ is a ==**congruence relation**==: an **equivalence** relation **compatible** with $+$, $-$, $\times$, i.e. the ==**substitution rule**== holds:

$$
\begin{gathered}
x \equiv x',\ y \equiv y' \pmod N\\
\Longrightarrow\; x + y \equiv x' + y',\quad x - y \equiv x' - y',\quad xy \equiv x'y' \pmod N
\end{gathered}
$$

- $+$, $-$, $\times$ **don't distinguish integers in the same class**: they act on the classes.

> [!NOTE]
>
> **Q. Starting from the definition of $\boldsymbol{x \equiv y \bmod N}$ (namely, that $\boldsymbol{N}$ divides $\boldsymbol{x - y}$), justify the substitution rule $\boldsymbol{x \equiv x' \bmod N,\ y \equiv y' \bmod N \Rightarrow x + y \equiv x' + y' \bmod N}$, and also the corresponding rule for multiplication.** *(slide question, DPV 1.9)*
>
> - $x' = x + kN$, $y' = y + lN$
> - substitute one operand at a time
>
> **Sum**
>
> $$
> \begin{aligned}
> (x' + y) - (x + y) = kN \implies\ & x + y \equiv x' + y\\
> (x' + y') - (x' + y) = lN \implies\ & x' + y \equiv x' + y'\\
> \implies\ & x + y \equiv x' + y' && \text{(transitivity)}
> \end{aligned}
> $$
>
> **Product**
>
> $$
> \begin{aligned}
> x'y - xy = (ky)N \implies\ & xy \equiv x'y\\
> x'y' - x'y = (x'l)N \implies\ & x'y \equiv x'y'\\
> \implies\ & xy \equiv x'y' && \text{(transitivity)}
> \end{aligned}
> $$
>
> **Difference**: the same as the sum, with $-y$, $-y'$ in place of $y$, $y'$.

> Check, mod 8: $-15 + 10 = -5$ and $17 + (-6) = 11$ → classes $1 + 2 = 3$ both times: **always the same projections**.

> [!NOTE]
>
> **Q. You watch an entire season of your favorite television show in one sitting, starting at midnight. There are 25 episodes, each lasting 3 hours. At what time of day are you done? $\boldsymbol{(25 \cdot 3) \bmod 24 =}$** ==$3$==
>
> **Do we need to calculate the large number $\boldsymbol{x \cdot y}$ of size $\boldsymbol{2n}$ bits?** *(slide question)*
>
> **At 3 a.m.**, without forming the product:
>
> - the result doesn't change if 25 is replaced by any number $\equiv 25 \pmod{24}$
> - take the smallest, the remainder $25 \bmod 24 = 1$: $(1 \cdot 3) \bmod 24 = 3$

- Associativity, commutativity and distributivity also hold mod $N$.

  → **it is legal to reduce intermediate results to their remainders modulo $\boldsymbol{N}$ at any stage**:

$$
\begin{gathered}
(x + y) \bmod N = \big((x \bmod N) + (y \bmod N)\big) \bmod N\\
xy \bmod N = \big((x \bmod N)(y \bmod N)\big) \bmod N
\end{gathered}
$$

- **Dramatic help in big calculations**: $67321637 + 73747728 \equiv 7 + 8 \equiv 5 \pmod{10}$, the last digits suffice.

> [!NOTE]
>
> **Q. Computing $\boldsymbol{2^{345} \bmod 31}$ directly would need a 100+ digit number. Using the same substitution idea, can you find a small power of 2 that's already $\boldsymbol{\equiv 1 \pmod{31}}$? Try $\boldsymbol{2^1}$ through $\boldsymbol{2^5 \bmod 31}$ — does any hit 1?** *(pre-lecture)*
>
> ✅: $2^1, \dots, 2^5 \equiv 2, 4, 8, 16, 1$, so $2^5 = 32 \equiv 1$, and $345 = 5 \cdot 69$:
>
> $$
> 2^{345} = (2^5)^{69} \equiv 1^{69} = 1 \pmod{31}
> $$

> [!IMPORTANT]
>
> Reduce **operands**, never an **exponent** mod $N$: $2^5 \bmod 3 = 2$, but $2^{5 \bmod 3} \bmod 3 = 1$.
>
> An exponent reduces only **mod a period** $k$ with $x^k \equiv \pm 1$, by the substitution rule:
>
> $$
> y = qk + r \;\Rightarrow\; x^y = (x^k)^q\, x^r \equiv (\pm 1)^q\, x^r \pmod N
> $$

> [!NOTE]
>
> **Q. What is $\boldsymbol{2^{2^{2006}} \pmod 3}$?** *(DPV 1.12)*
>
> **1**:
>
> $$
> \begin{aligned}
> 2^{2^{2006}} \equiv\ & (-1)^{2^{2006}} && (2 \equiv -1 \pmod 3)\\
> =\ & 1 && (2^{2006} \text{ even})
> \end{aligned}
> $$

> [!NOTE]
>
> **Q. Is $\boldsymbol{4^{1536} - 9^{4824}}$ divisible by 35?** *(DPV 1.11)*
>
> ✅: find powers $\equiv 1 \pmod{35}$:
>
> $$
> \begin{aligned}
> 4^3 = 64 \equiv -6 \implies\ & 4^6 \equiv (-6)^2 = 36 \equiv 1\\
> 9^3 = 729 \equiv -6 \implies\ & 9^6 \equiv (-6)^2 = 36 \equiv 1\\
> \implies\ & 4^{1536} - 9^{4824} = (4^6)^{256} - (9^6)^{804} \equiv 1 - 1 = 0 \pmod{35}
> \end{aligned}
> $$

## 3. Cost of Modular Operations

- Cost = # ==**bit operations**==, as a function of **$\boldsymbol{n}$ = # of bits** of $x$, $y$, $N$: $n = \lceil \log(N + 1) \rceil$.

> Numbers of hundreds or thousands of bits, as in cryptography, exceed a machine word.
>
> - they are added and multiplied word by word, in effect bit by bit

> [!NOTE]
>
> **Q. Complexity of modular addition, multiplication, division, exponentiation?** *(slide question)*
>
> For $n$-bit $x, y \in [0, N)$:
>
> | Operation mod $\boldsymbol{N}$ | How | Cost |
> |---|---|---|
> | $x + y$, $x - y$ | $(x + y) - N\,\mathbf 1\{x + y \ge N\}$, $(x - y) + N\,\mathbf 1\{x < y\}$ | **$\boldsymbol{O(n)}$** |
> | $xy$ | multiply ($O(n^2)$, $\le 2n$ bits), then divide by $N$ ($O(n^2)$) and keep the remainder | **$\boldsymbol{O(n^2)}$** |
> | $\frac{x}{y}$ | $y^{-1}$ by extended Euclid ($O(n^3)$), then multiply | **$\boldsymbol{O(n^3)}$** |
> | $x^y$ | repeated squaring, reducing mod $N$ after every multiplication | **$\boldsymbol{O(n^3)}$** |

### 3.1 Addition and Multiplication

- ==**Addition**==: one right-to-left pass over the $n$ bit columns, **$\boldsymbol{\Theta(n)}$**:
  - per column: 2 input bits + the carry-in → 1 output bit + a carry-out, $O(1)$
  - optimal: reading the input already takes $n$ steps
- **Multiplication**: one bit of $y$ per call, each an $O(n)$ shift and addition:

$$
T(n, n) = T(n, n - 1) + O(n), \quad T(n, 1) = O(n) \;\Longrightarrow\; T(n, n) = O(n^2)
$$

### 3.2 Division with Remainder

- ==**Division**== of $x \ge 0$ by $y \ge 1$: the **quotient** $q$ and the **remainder** $r$ with $x = qy + r$, $0 \le r < y$.
- Same recursion as multiplication, halving $x$:

```python
def divide(x, y):                       # x >= 0, y >= 1: (q, r) with x = q*y + r, 0 <= r < y
    if x == 0:
        return 0, 0
    q, r = divide(x // 2, y)            # x // 2: right shift
    q, r = 2 * q, 2 * r                 # 2*(x // 2) = 2q*y + 2r
    if x % 2 == 1:                      # x odd: its last bit is 1
        r += 1
    if r >= y:                          # r <= 2y - 1: one subtraction suffices
        r, q = r - y, q + 1
    return q, r
```

> [!NOTE]
>
> **Q. Justify the correctness of the recursive division algorithm given in page 25, and show that it takes time $\boldsymbol{O(n^2)}$ on $\boldsymbol{n}$-bit inputs.** *(DPV 1.8)*
>
> **Correct**, by induction on $x$:
>
> - IH for the call on $\lfloor \frac{x}{2} \rfloor < x$: $\lfloor \frac{x}{2} \rfloor = qy + r$, $0 \le r < y$
>
> **Case $\boldsymbol{x = 0}$**: returns $(0, 0)$, as $0 = 0 \cdot y + 0$.
>
> **Case $\boldsymbol{x > 0}$**
>
> $$
> \begin{aligned}
> x =\ & 2\lfloor \tfrac{x}{2} \rfloor + (x \bmod 2)\\
> =\ & 2q \cdot y + (2r + x \bmod 2) && \text{(IH)}\\
> 0 \le r < y \implies\ & 0 \le 2r + x \bmod 2 \le 2y - 1\\
> 2r + x \bmod 2 \ge y \implies\ & \text{one subtraction of } y \text{ (and } q + 1\text{) puts it in } [0, y)
> \end{aligned}
> $$
>
> **$\boldsymbol{O(n^2)}$**:
>
> - $x$ loses one bit per call → $n$ calls
> - each call: a few shifts, a parity test, a comparison and $\le 1$ subtraction on $n$-bit numbers, $O(n)$
>
> $$
> \begin{aligned}
> T(n) =\ & T(n - 1) + O(n)\\
> =\ & n \cdot O(n) = O(n^2) && \text{(expansion)}
> \end{aligned}
> $$

## 4. Modular Division

- $z = \frac{x}{y} = x \cdot \frac{1}{y} = x \cdot y^{-1}$, where $y^{-1} \cdot y = 1$ → **dividing by $\boldsymbol{y}$ = multiplying by $\boldsymbol{y^{-1}}$**.
- Mod $N$, $y^{-1}$ is the $z$ that solves $zy \equiv 1 \pmod N$.
- ==**Multiplicative inverse**== of $a \bmod N$: an $x$ with $ax \equiv 1 \pmod N$, written $a^{-1}$.
  - **unique** mod $N$, for $ax \equiv ax' \equiv 1$:

    $$
    x \equiv x \cdot ax' = ax \cdot x' \equiv x'
    $$

  - **does not always exist!**

> [!NOTE]
>
> **Q. Example: find $\boldsymbol{2^{-1} \bmod 6}$. Can we find a $\boldsymbol{z}$ s.t. $\boldsymbol{z2 \equiv 1 \bmod 6}$?** *(slide question)*
>
> ❌: $z2 = 1 + 6k$ is impossible: the left side is even, the right side odd.

- ==**$\boldsymbol{\gcd(a, N)}$**==: the **greatest common divisor**, the largest integer dividing both $a$ and $N$.
- $a$ is ==**relatively prime**== to $N$ if $\gcd(a, N) = 1$.
- ==**Modular division theorem**==, for any integer $a$:

$$
a^{-1} \bmod N \text{ exists} \iff \gcd(a, N) = 1
$$

- Consequences:
  - $a \not\equiv 0 \pmod N$ is needed: $\gcd(0, N) = N$
  - $N$ **prime** → every $a \not\equiv 0$ has an inverse
  - when it exists, the **extended Euclid algorithm** finds it in **$\boldsymbol{O(n^3)}$**

*Proof.*

**Case $\boldsymbol{\Rightarrow}$**, by contrapositive

$$
\begin{aligned}
d = \gcd(a, N) > 1 \implies\ & d \mid ax - kN = ax \bmod N \quad \forall x && (d \mid a,\ d \mid N)\\
\implies\ & ax \bmod N \in \{0, d, 2d, \dots, N - d\}\\
\implies\ & ax \bmod N \ne 1\text{: no inverse}
\end{aligned}
$$

**Case $\boldsymbol{\Leftarrow}$**, by construction

$$
\begin{aligned}
\gcd(a, N) = 1 \implies\ & ax + Ny = 1 \text{ for integers } x, y && \text{(extended Euclid)}\\
\implies\ & ax = 1 - Ny \equiv 1 \pmod N\\
\implies\ & a^{-1} = x \bmod N
\end{aligned}
$$

> [!NOTE]
>
> **Q. Division mod $\boldsymbol{N}$ means multiplying by an inverse. Does 4 have an inverse mod 10? Does 3? Fill in $\boldsymbol{4z \bmod 10}$ and $\boldsymbol{3z \bmod 10}$ for $\boldsymbol{z = 1}$ through 9.** *(pre-lecture)*
>
> - $4z \bmod 10 = 4, 8, 2, 6, 0, 4, 8, 2, 6$: never 1 → no inverse ❌, as $\gcd(4, 10) = 2$ divides every value
> - $3z \bmod 10 = 3, 6, 9, 2, 5, 8, 1, 4, 7$: 1 at $z = 7$ → $3^{-1} =$ ==7==, as $\gcd(3, 10) = 1$ makes $z \mapsto 3z \bmod 10$ a permutation of the residues

- ==**Modular division**==: $\frac{x}{y} \bmod N = x \cdot y^{-1} \bmod N$, defined **only when $\boldsymbol{\gcd(y, N) = 1}$**: multiplication by the inverse, not integer division.

### 4.1 Euclid's Algorithm

- Via factoring: $1035 = 3^2 \cdot 5 \cdot 23$, $759 = 3 \cdot 11 \cdot 23$ → $\gcd(1035, 759) = 3 \cdot 23 = 69$.
  - but **no efficient algorithm for factoring** is known
- ==**Euclid's rule**==: $x \ge y > 0$ → $\gcd(x, y) = \gcd(x \bmod y, y)$.

  $$
  \begin{aligned}
  d \mid x, y \iff\ & d \mid x - y, y\\
  \implies\ & \gcd(x, y) = \gcd(x - y, y) && \text{(the same common divisors)}\\
  \implies\ & \gcd(x, y) = \gcd(x - \lfloor \tfrac{x}{y} \rfloor y, y) && (\text{subtract } y,\ \lfloor \tfrac{x}{y} \rfloor \text{ times})\\
  =\ & \gcd(x \bmod y, y) && (x - \lfloor \tfrac{x}{y} \rfloor y = x \bmod y)
  \end{aligned}
  $$

```python
def euclid(a, b):                       # a >= b >= 0: gcd(a, b)
    if b == 0:
        return a                        # gcd(a, 0) = a
    return euclid(b, a % b)             # gcd(a, b) = gcd(b, a mod b)
```

- **Correct**:
  - Euclid's rule, and the base $\gcd(a, 0) = a$
  - terminates: $b$ strictly decreases, as $a \bmod b < b$
- **$\boldsymbol{O(n^3)}$**, counting calls:
  - lemma: $a \ge b > 0$ → $a \bmod b < \frac{a}{2}$:

    $$
    a \bmod b \begin{cases} < b \le \frac{a}{2} & b \le \frac{a}{2}\\ = a - b < \frac{a}{2} & b > \frac{a}{2} \end{cases}
    $$

  - the calls:

    $$
    \begin{aligned}
    (a, b) \to (b, a \bmod b) \to\ & (a \bmod b,\ b \bmod (a \bmod b))\\
    \implies\ & \text{both arguments at least halve} && \text{(lemma)}\\
    \implies\ & \le 2n \text{ calls} && (\ge 1 \text{ bit per 2 calls})\\
    \implies\ & 2n \cdot O(n^2) = O(n^3) && \text{(a division per call)}
    \end{aligned}
    $$

> [!NOTE]
>
> **Q. Compute $\boldsymbol{\gcd(210, 588)}$ two different ways: by finding the factorization of each number, and by using Euclid's algorithm.** *(DPV 1.18)*
>
> **42** both ways:
>
> - factoring: $210 = 2 \cdot 3 \cdot 5 \cdot 7$, $588 = 2^2 \cdot 3 \cdot 7^2$ → common factors $2 \cdot 3 \cdot 7 = 42$
> - Euclid:
>
> $$
> \begin{aligned}
> \gcd(588, 210) &= \gcd(210, 168) &&588 = 2 \cdot 210 + 168\\
> &= \gcd(168, 42) &&210 = 1 \cdot 168 + 42\\
> &= \gcd(42, 0) = 42 &&168 = 4 \cdot 42 + 0
> \end{aligned}
> $$

### 4.2 Extended Euclid and Inverses

- ==**Extended Euclid**==: Euclid that also returns integers $x$, $y$ with $ax + by = d = \gcd(a, b)$.

```python
def extended_euclid(a, b):              # a >= b >= 0: (x, y, d), a*x + b*y = d = gcd(a, b)
    if b == 0:
        return 1, 0, a                  # a*1 + 0*0 = a
    x1, y1, d = extended_euclid(b, a % b)   # b*x1 + (a mod b)*y1 = d
    return y1, x1 - (a // b) * y1, d    # a mod b = a - (a // b)*b


def inverse(a, N):                      # a^{-1} mod N, None if gcd(a, N) > 1
    x, y, d = extended_euclid(N, a % N) # N*x + a*y = d
    return y % N if d == 1 else None    # a*y = 1 - N*x ≡ 1 (mod N)
```

- **Correct**, by induction on $b$:
  - IH for the call on $(b, a \bmod b)$, as $a \bmod b < b$: $\gcd(b, a \bmod b) = bx' + (a \bmod b)\,y'$

**Case $\boldsymbol{b = 0}$**: returns $(1, 0, a)$, as $a \cdot 1 + 0 \cdot 0 = a = \gcd(a, 0)$.

**Case $\boldsymbol{b > 0}$**

$$
\begin{aligned}
d = \gcd(a, b) =\ & \gcd(b, a \bmod b) && \text{(Euclid's rule)}\\
=\ & bx' + (a \bmod b)\,y' && \text{(IH)}\\
=\ & bx' + (a - \lfloor \frac{a}{b} \rfloor b)\,y' && (a \bmod b = a - \lfloor \frac{a}{b} \rfloor b)\\
=\ & a\,y' + b\,(x' - \lfloor \frac{a}{b} \rfloor y')\\
\implies\ & x = y',\ y = x' - \lfloor \frac{a}{b} \rfloor y'
\end{aligned}
$$

- **$\boldsymbol{O(n^3)}$**: Euclid's $\le 2n$ calls, each with one more $O(n^2)$ multiplication, $\lfloor \frac{a}{b} \rfloor y'$.
  - the coefficients stay $n$-bit: $\lvert x \rvert \le b$, $\lvert y \rvert \le a$
- Trace of `inverse(11, 25)`, i.e. `extended_euclid(25, 11)`:
  - calls go down as in Euclid, returns go up
  - each return is the **back-substitution by hand**, the identity of the row below with $a \bmod b = a - \lfloor \frac{a}{b} \rfloor b$ substituted:

| call | $\boldsymbol{a}$ | $\boldsymbol{b}$ | $\boldsymbol{\lfloor \frac{a}{b} \rfloor}$ | $\boldsymbol{a \bmod b}$ | returns $\boldsymbol{(x, y)}$ | $\boldsymbol{ax + by = 1}$ |
|---|---|---|---|---|---|---|
| 1 | 25 | 11 | 2 | 3 | $(4, -9)$ | $4 \cdot 25 - 9 \cdot 11$ |
| 2 | 11 | 3 | 3 | 2 | $(-1, 4)$ | $-11 + 4 \cdot 3$ |
| 3 | 3 | 2 | 1 | 1 | $(1, -1)$ | $3 - 2$ |
| 4 | 2 | 1 | 2 | 0 | $(0, 1)$ | $0 \cdot 2 + 1$ |
| 5 | 1 | 0 | — | — | $(1, 0)$ | $1$ |

- **$\boldsymbol{11^{-1} \bmod 25}$**:

  $$
  \begin{aligned}
  25 \cdot 4 + 11 \cdot (-9) = 1 \implies\ & 11 \cdot (-9) \equiv 1\\
  \implies\ & \boldsymbol{11^{-1} \equiv -9 \equiv 16 \pmod{25}}
  \end{aligned}
  $$

> The pair isn't unique: $(x + bt, y - at)$ works too.
>
> - DPV's back-substitution ends at $t = 1$, $15 \cdot 25 - 34 \cdot 11 = 1$, and $-34 \equiv 16$: the same inverse

> [!NOTE]
>
> **Q. Find the inverse of: $\boldsymbol{20 \bmod 79}$, $\boldsymbol{3 \bmod 62}$, $\boldsymbol{21 \bmod 91}$, $\boldsymbol{5 \bmod 23}$.** *(DPV 1.20)*
>
> By hand, Euclid down, then back up:
>
> - $20^{-1} \bmod 79 = 4$: $79 = 3 \cdot 20 + 19$, $20 = 1 \cdot 19 + 1$ → $1 = 20 - 19 = 20 - (79 - 3 \cdot 20) = 4 \cdot 20 - 79$
> - $3^{-1} \bmod 62 = 21$: $62 = 20 \cdot 3 + 2$, $3 = 1 \cdot 2 + 1$ → $1 = 3 - 2 = 3 - (62 - 20 \cdot 3) = 21 \cdot 3 - 62$
> - $21^{-1} \bmod 91$: ❌ none: $91 = 4 \cdot 21 + 7$, $21 = 3 \cdot 7$ → $\gcd(21, 91) = 7$
> - $5^{-1} \bmod 23 = 14$: $23 = 4 \cdot 5 + 3$, $5 = 1 \cdot 3 + 2$, $3 = 1 \cdot 2 + 1$ → $1 = 3 - 2 = 2 \cdot 3 - 5 = 2 \cdot 23 - 9 \cdot 5$ → $-9 \equiv 14$

> [!NOTE]
>
> **Q. Prove or disprove: If $\boldsymbol{a}$ has an inverse modulo $\boldsymbol{b}$, then $\boldsymbol{b}$ has an inverse modulo $\boldsymbol{a}$.** *(DPV 1.22)*
>
> ✅, by the modular division theorem, once mod $b$ and once mod $a$, as $\gcd$ is symmetric:
>
> $$
> a^{-1} \bmod b \text{ exists} \iff \gcd(a, b) = 1 \iff b^{-1} \bmod a \text{ exists}
> $$

> [!NOTE]
>
> **Q. Determine necessary and sufficient conditions on $\boldsymbol{x}$ and $\boldsymbol{c}$ so that the following holds: for any $\boldsymbol{a}$, $\boldsymbol{b}$, if $\boldsymbol{ax \equiv bx \bmod c}$, then $\boldsymbol{a \equiv b \bmod c}$.** *(DPV 1.15)*
>
> **$\boldsymbol{\gcd(x, c) = 1}$**:
>
> **Case $\boldsymbol{\Leftarrow}$**
>
> $$
> \begin{aligned}
> \gcd(x, c) = 1 \implies\ & x^{-1} \bmod c \text{ exists}\\
> \implies\ & a \equiv axx^{-1} \equiv bxx^{-1} \equiv b && \text{(multiply both sides by } x^{-1})
> \end{aligned}
> $$
>
> **Case $\boldsymbol{\Rightarrow}$**, by contrapositive
>
> $$
> \begin{aligned}
> d = \gcd(x, c) > 1 \implies\ & a = \tfrac{c}{d},\ b = 0 \text{ give } ax = c \cdot \tfrac{x}{d} \equiv 0 = bx\\
> \text{but } 0 < \tfrac{c}{d} < c \implies\ & a \not\equiv b
> \end{aligned}
> $$

## 5. Modular Exponentiation

> [!NOTE]
>
> **Q. In cryptosystems: compute $\boldsymbol{x^y \bmod N}$ for values of $\boldsymbol{x}$, $\boldsymbol{y}$, and $\boldsymbol{N}$ that are several hundred bits long. Can this be done quickly?** *(slide question)*
>
> ✅, in **$\boldsymbol{O(n^3)}$**, but only the third idea works:
>
> 1. ❌ **compute $\boldsymbol{x^y}$, then reduce**: $x^y$ is too long to write down
>    - for 20-bit $x$, $y$, $x^y \ge (2^{19})^{2^{19}} = 2^{19 \cdot 524288}$, about **$\boldsymbol{10^7}$ bits**
> 2. ❌ **multiply by $\boldsymbol{x}$ repeatedly, reducing mod $\boldsymbol{N}$**: $x \bmod N \to x^2 \bmod N \to \cdots \to x^y \bmod N$
>    - keeps every number within $n$ bits
>    - but takes **$\boldsymbol{y - 1}$ multiplications**, $\approx 2^{500}$ for a 500-bit $y$: exponential in $n$
> 3. ✅ **repeated squaring**: numbers within $n$ bits and only $n$ calls → **$\boldsymbol{O(n^3)}$**

- ==**Repeated squaring**==: use **the recursion that computes $\boldsymbol{x^y}$, but do it mod $\boldsymbol{N}$**, with $z = x^{\lfloor y/2 \rfloor} \bmod N$:

$$
x^y = \begin{cases} (x^{\lfloor y/2 \rfloor})^2 & y \text{ even}\\ x \cdot (x^{\lfloor y/2 \rfloor})^2 & y \text{ odd} \end{cases}
\qquad\Longrightarrow\qquad
x^y \bmod N = \begin{cases} z^2 \bmod N & y \text{ even}\\ x z^2 \bmod N & y \text{ odd} \end{cases}
$$

```python
def mod_exp(x, y, N):                   # x^y mod N
    if y == 0:
        return 1
    z = mod_exp(x, y // 2, N)           # ONE recursive call: z = x^(y // 2) mod N < N
    if y % 2 == 0:
        return z * z % N                # (x^(y // 2))^2
    return x * z * z % N                # x * (x^(y // 2))^2
```

- **Correct**, by induction on $y$:

  $$
  \begin{aligned}
  \text{IH: } z \equiv x^{\lfloor y/2 \rfloor} \implies\ & z^2 \equiv (x^{\lfloor y/2 \rfloor})^2 && \text{(substitution rule)}\\
  \implies\ & \text{returns } x^y \bmod N && \text{(the rule)}
  \end{aligned}
  $$

- **$\boldsymbol{O(n^3)}$**:
  - $y$ loses one bit per call → **$\boldsymbol{n}$ calls**
  - each call: $z < N$ → 1 or 2 multiplications of $n$-bit numbers and a division by $N$, $\Theta(n^2)$
  - **one** recursive call, squared: computing $x^{\lfloor y/2 \rfloor} \cdot x^{\lfloor y/2 \rfloor}$ by two calls makes $2^n$ calls

$$
\begin{aligned}
T(n, n) =\ & T(n, n - 1) + \Theta(n^2)\\
=\ & n \cdot \Theta(n^2) = O(n^3) && \text{(expansion)}
\end{aligned}
$$

- Unrolled: square repeatedly, $x \to x^2 \to x^4 \to \cdots \to x^{2^{\lfloor \log y \rfloor}} \pmod N$, then multiply the powers at the **1-bits of $\boldsymbol{y}$**: $x^{25} = x^{11001_2} = x^{16} \cdot x^8 \cdot x^1$.

> Recursive multiplication does the same with doubling: $x \cdot 25 = x \cdot 16 + x \cdot 8 + x \cdot 1$.

> Python's `pow(x, y, N)` computes $x^y \bmod N$ by repeated squaring.

> [!NOTE]
>
> **Q. Recursive exponentiation without mod: each call halves $\boldsymbol{y}$, but squaring doubles the bit-length $\boldsymbol{s_k}$ of the running result, $\boldsymbol{O(s_k^2)}$ per squaring. Which describes $\boldsymbol{T(n)}$: A. $\boldsymbol{T(n-1) + O(n)}$, B. $\boldsymbol{T(n-1) + O(n^2)}$, C. $\boldsymbol{2T(n-1) + O(n^2)}$, D. $\boldsymbol{T(n-1) + O(s_k^2)}$ with $\boldsymbol{s_k \approx n2^k}$?** *(pre-lecture)*
>
> **D**: $T(n) = \sum_{k=1}^{n} O(n^2 4^k) = O(n^2 4^n)$, **exponential**: the output alone has $\approx n2^n$ bits.
>
> - B ❌: that is `mod_exp`, where $\bmod N$ keeps $s_k \le n$ → $O(n^3)$

> [!NOTE]
>
> **Q. Consider the problem of computing $\boldsymbol{x^y}$ for given integers $\boldsymbol{x}$ and $\boldsymbol{y}$: we want the whole answer, not modulo a third integer. We know two algorithms for doing this: the iterative algorithm which performs $\boldsymbol{y - 1}$ multiplications by $\boldsymbol{x}$; and the recursive algorithm based on the binary expansion of $\boldsymbol{y}$.**
>
> **Compare the time requirements of these two algorithms, assuming that the time to multiply an $\boldsymbol{n}$-bit number by an $\boldsymbol{m}$-bit number is $\boldsymbol{O(mn)}$.** *(DPV 1.17)*
>
> **The same order, $\boldsymbol{O(n^2y^2)}$**, for an $n$-bit $x$:
>
> - iterative: the $i$-th multiplication takes $x^i$ ($\approx in$ bits) times $x$:
>
>   $$
>   \sum_{i=1}^{y-1} O(in \cdot n) = O(n^2y^2)
>   $$
>
> - recursive: the squarings, the last one dominating:
>
>   $$
>   \sum_{j=1}^{\lfloor \log y \rfloor} O\big((\frac{ny}{2^j})^2\big) = O(n^2y^2)
>   $$
>
> → without the reduction mod $N$, repeated squaring gains nothing
>
> → for an $n$-bit $y$, $y < 2^n$: $O(n^2y^2) = O(n^2 4^n)$
