# Lec 5.1–5.2: Universal Hash Families, Rabin–Karp, Table Doubling, Cryptography

## Exam Facts

**Hashing**

- **Universal family** $H$: with $h$ drawn uniformly from $H$, independently of the keys, every pair of different keys collides with probability at most $\frac{1}{m}$:
  $$
  \Pr_h[h(k_1) = h(k_2)] \le \frac{1}{m} \qquad \forall k_1 \ne k_2
  $$

| Family | Needs | Random choice | Collision |
|---|---|---|---|
| fully random: all functions $U \to \{0, \dots, m - 1\}$ | any $m$ | a table of $\lvert U \rvert$ values: $\lvert U \rvert \log m$ bits | exactly $\frac{1}{m}$ |
| matrix: $h(x) = Hx \bmod q$ | $u$-bit keys, any $q \ge 2$, $m = q^b$ | $H$: $b$ rows, $u$ columns, entries in $\{0, \dots, q - 1\}$ | exactly $\frac{1}{m}$ |
| dot product, the 1-row case: $h_a(x) = \sum_{i=1}^{u} a_i x_i \bmod m$ | $m$ prime, digits $x_i < m$ | $a_1, \dots, a_u \in \{0, \dots, m - 1\}$ | exactly $\frac{1}{m}$ |
| $h_{a,b}(k) = ((ak + b) \bmod p) \bmod m$ | $p \ge \lvert U \rvert$ prime, $m < p$ | $a \in \{1, \dots, p - 1\}$<br>$b \in \{0, \dots, p - 1\}$ | $\le \frac{1}{m}$ |

- **String matching**, text $T[1..n]$, pattern $P[1..m]$, here $m$ the pattern length:
  - naive:

    $$
    (n - m + 1)\,m = \Theta(nm) \qquad (m \le cn,\ c < 1)
    $$

  - **Rabin–Karp**: compare each window, a base-$B$ number $x$, with $P$ through its residue mod a large prime $q$:

    $$
    h(x) = x \bmod q \qquad h(x) \ne h(P) \implies x \ne P
    $$

  - each hit is verified in $\Theta(m)$, and one shift updates the residue in $O(1)$, as mod $q$ commutes with $+$, $-$, $\times$:

    $$
    h(x') = \big((h(x) - d_1 \cdot (B^{m-1} \bmod q)) \cdot B + d_{m+1}\big) \bmod q
    $$

  - with $v$ valid hits and $q > m$, under SUHA ($h$ fixed, the windows random):

    $$
    E[\text{time}] = m + (n - m) + \frac{m(n - m)}{q} + mv < 2n + mv = O(n + mv)
    $$

  - worst case $\Theta((n - m + 1)m)$: every shift a valid hit
- **Table doubling**: rehash all keys into $m' = 2m$ slots, at cost $cm'$.

  $$
  \text{double when } \begin{cases} \alpha = 1 \text{ after the insert} & \text{no cap}\\ \frac{n + 1}{m} > \alpha_{\max} & \text{a cap } \alpha_{\max} < 1 \end{cases}
  $$

  - **amortized insert: $\boldsymbol{c_0 + 4c = O(1)}$**

**Cryptography**

- A **cryptographic hash function** maps a message of any size to a fixed-size digest and is **one-way**, i.e. pre-image resistant.

| Resistance | Hard to find | Needed by |
|---|---|---|
| 1. pre-image | given $z$: a $k$ with $h(k) = z$ | password storage |
| 2. second pre-image | given $k$: a $k' \ne k$ with $h(k') = h(k)$ | file modification detector |
| 3. collision | any $k \ne k'$ with $h(k) = h(k')$ | digital signatures |

- **3. $\boldsymbol{\Rightarrow}$ 2.**: a second pre-image is a collision.
- **Number theory**:
  1. **factoring is hard**: no polynomial non-quantum algorithm is known
  2. **primality testing is easy**, by Fermat's test
  3. ==a random $n$-bit number is prime with probability about $\frac{1}{n}$==: $O(n)$ tries
- **Fermat**, $p$ prime, $p \nmid a$:

  $$
  a^{p-1} \equiv 1 \pmod p \implies a^y \equiv a^{y \bmod (p - 1)}, \qquad a^{p-2} \equiv a^{-1} \pmod p
  $$

  $$
  \Pr[\text{Fermat's test passes}] \begin{cases} = 1 & N \text{ prime}\\ = \frac{\varphi(N)}{N - 1} & N \text{ Carmichael}\\ < \frac{1}{2} & \text{other composite } N \end{cases}
  $$

- **RSA**, keys made by the receiver, $e$ coprime to $\varphi(N)$:

  $$
  \begin{gathered}
  N = pq, \qquad \varphi(N) = (p - 1)(q - 1), \qquad d = e^{-1} \bmod \varphi(N)\\
  \text{encrypt } y = x^e \bmod N, \qquad \text{decrypt } x = y^d \bmod N
  \end{gathered}
  $$

| For $n$-bit $p$, $q$ | Done with | Undone with |
|---|---|---|
| encryption | the receiver's **public** $(N, e)$: $O(n^2)$, $e = 3$ | the receiver's **private** $(N, d)$: $O(n^3)$ |
| digital signature on $h(L)$ | the sender's **private** key: $O(n^3)$ | the sender's **public** key: $O(n^2)$ |

- **SSL**: the CA-signed certificate gives the server's public key → the browser encrypts a session key with it → symmetric encryption.

| Question | Method |
|---|---|
| prove $H$ universal | $x_1 \ne y_1$, fix $a_2, \dots, a_r$ $\implies$ exactly one $a_1$ collides $\implies \frac{1}{m}$<br>needs $m$ prime and digits $< m$ |
| disprove universality | one pair colliding under $> \frac{\lvert H \rvert}{m}$ functions |
| random bits to choose $h \in H$ | $\log_2 \lvert H \rvert$ |
| doubling trace, open addressing | $\frac{n + 1}{m} > \alpha_{\max} \implies m \leftarrow 2m$, reinsert every key<br>then probe $(k \bmod m + i) \bmod m$ |
| corrupted lines, hash tree | consecutive: $\le 1 + 2\lceil \log n \rceil$ hashes<br>$W$ lines: $\le 1 + 2W\lceil \log n \rceil$ hashes |
| RSA by hand | $1 = s\varphi + te \implies d = t \bmod \varphi$ (extended Euclid)<br>$y^d = \prod_{j:\, d_j = 1} y^{2^j} \bmod N$ (repeated squaring) |
| RSA with a prime modulus $p$ | anyone computes $d = e^{-1} \bmod (p - 1)$: insecure |

## 1. Universal Hash Families

- A **universal** family $H$ bounds every pair's collision probability by $\frac{1}{m}$, with $h$ drawn uniformly from $H$.
- The fully random family, all functions $U \to \{0, \dots, m - 1\}$, is universal, but one function is a table of $\lvert U \rvert \log m$ bits.

  → we want **provably universal families whose members are a few numbers**

### 1.1 Matrix Method and Dot Product: $h(x) = Hx \bmod q$

- A key $x$ is a column of $u$ digits in $\{0, \dots, q - 1\}$. $H$ is a random matrix with $b$ rows and $u$ columns, its entries drawn uniformly and independently from $\{0, \dots, q - 1\}$:

  $$
  h(x) = Hx \bmod q \in \{0, \dots, q - 1\}^b \qquad m = q^b \text{ slots}
  $$

  - e.g. $q = 2$, $b = 3$, $u = 4$:

    $$
    \underbrace{\begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 1 & 1 \\ 1 & 1 & 1 & 0 \end{pmatrix}}_{H:\ 3 \times 4}
    \underbrace{\begin{pmatrix} 1 \\ 0 \\ 1 \\ 0 \end{pmatrix}}_{x:\ 4 \times 1}
    =
    \underbrace{\begin{pmatrix} 1 \\ 1 \\ 0 \end{pmatrix}}_{h(x):\ 3 \times 1}
    \pmod 2
    $$

- **Claim: $\boldsymbol{\Pr_H[h(x) = h(y)] = \frac{1}{m}}$ for keys $\boldsymbol{x \ne y}$ whose difference $\boldsymbol{z = x - y}$ has a digit $\boldsymbol{z_i}$ invertible mod $\boldsymbol{q}$.**

*Proof.* Fix every column of $H$ but column $i$:

$$
\begin{aligned}
h(x) = h(y) \iff\ & Hz \equiv 0 \pmod q\\
\iff\ & H_{\cdot,i} \equiv -z_i^{-1} \sum_{j \ne i} z_j H_{\cdot,j} \equiv c \pmod q && (c \text{ fixed})\\
\Pr_H[h(x) = h(y)] =\ & \frac{1}{q^b} = \frac{1}{m} && (H_{\cdot,i} \text{ uniform})
\end{aligned}
$$

- An invertible $z_i$ exists in two cases, the slides' two methods:

| Keys | Modulus $q$ | Some $z_i$ is invertible since | Method |
|---|---|---|---|
| bits | any $q \ge 2$ | $z_i = \pm 1$ | ==**matrix method**==, $q = 2$: $m = 2^b$ |
| digits $< q$ | prime | every $z_i \ne 0$ is | ==**dot product mod a prime**==, $b = 1$: $m = q$ |

- In the dot product, $H$ is the single row of weights $a = (a_1, \dots, a_u)$. For 4-byte keys, **a prime slightly above 255, $\boldsymbol{m = 257}$**:

  $$
  h_a(x) = \Big(\sum_{i=1}^{4} a_i x_i\Big) \bmod 257
  $$

- One function is the $bu$ entries of $H$: a few numbers, not a table over $U$.

> [!IMPORTANT]
>
> **Digits $\boldsymbol{\ge 2}$ need $\boldsymbol{q}$ prime**: the proof divides by $z_i$, which needs $\gcd(z_i, q) = 1$.

> [!NOTE]
>
> **Q. Example 1: The matrix method.**
>
> **Keys are $\boldsymbol{u}$-bits long, $\boldsymbol{\lvert U \rvert = 2^u}$, the table size $\boldsymbol{m = 2^b}$, i.e., $\boldsymbol{h(x)}$ is $\boldsymbol{b}$ bits long. What we will do is pick $\boldsymbol{H}$ to be a random $\boldsymbol{b}$-by-$\boldsymbol{u}$ 0/1 matrix, and define $\boldsymbol{h(x) = Hx}$, where we do addition mod 2 (i.e., $\boldsymbol{1 + 1 = 0}$).**
>
> **Claim: for $\boldsymbol{x \ne y}$, $\boldsymbol{\textbf{Prob}_h[h(x) = h(y)] \le \frac{1}{m} = \frac{1}{2^b}}$. Do it yourselves!** *(slide exercise)*
>
> $x$ and $y$ differ in some bit $i$, where $z_i = 1$. Fixing every other column, $h(x) = h(y)$ exactly when column $i$ equals a fixed vector $c$:
>
> $$
> \Pr_H[H_{\cdot,i} = c] = \frac{1}{2^b} = \frac{1}{m}
> $$

> [!NOTE]
>
> **Q. Keys are 3 bits long, $\boldsymbol{b_1 b_2 b_3}$, and there are $\boldsymbol{m = 2}$ slots.** *(pre-lecture)*
>
> **(a) A natural idea: draw one of three functions at random: $\boldsymbol{h_1(k) = b_1}$, $\boldsymbol{h_2(k) = b_2}$, $\boldsymbol{h_3(k) = b_3}$ (the slot is just that bit). Under how many of the three functions do the keys 000 and 001 collide?**
>
> **2 of 3**, $h_1$ and $h_2$: the keys differ only in $b_3$.
>
> **(b) Use all the bits. Pick weights $\boldsymbol{a_1, a_2, a_3}$, each 0 or 1, giving 8 weight vectors. The slot of a key is $\boldsymbol{h_a(k) = (a_1 b_1 + a_2 b_2 + a_3 b_3) \bmod 2}$. Each weight vector is one fixed function, and we draw one of the 8 at random. For how many of the 8 weight vectors do the keys 000 and 001 collide?**
>
> **4 of 8**, those with $a_3 = 0$:
>
> $$
> h_a(000) = 0, \quad h_a(001) = a_3 \implies \text{collide} \iff a_3 = 0
> $$
>
> **(c) Now take the keys 011 and 101. For how many of the 8 weight vectors do they collide?**
>
> **4 of 8**, those with $a_1 = a_2$:
>
> $$
> \begin{aligned}
> & h_a(011) = (a_2 + a_3) \bmod 2, \quad h_a(101) = (a_1 + a_3) \bmod 2\\
> \implies\ & \text{collide} \iff a_1 = a_2
> \end{aligned}
> $$
>
> $a_1 = a_2$ in 2 ways, times 2 values of $a_3$.
>
> **(d) In both pairs the collision probability was exactly $\boldsymbol{\frac{1}{2}}$. What do you think the two pairs have in common that makes this happen?**
>
> Two different keys differ in at least one bit $i$. Whatever the other weights are, exactly one of the 2 values of $a_i$ makes the two sums equal, so exactly half of the weight vectors collide.


> [!NOTE]
>
> **Q. Suppose we use $\boldsymbol{m = 5}$ slots, and keys are written with digits from 0 to 4. We choose each weight from 0 to 4 and take the slot to be the weighted sum of the digits mod 5.**
>
> **The one-line argument for $\boldsymbol{m = 2}$: two different keys differ in some digit $\boldsymbol{i}$, and whatever the other weights are, exactly one value of $\boldsymbol{a_i}$ makes the two sums equal.**
>
> **Does the same one-line argument still work, so that every pair of different keys has collision probability exactly $\boldsymbol{\frac{1}{m}}$?** *(pre-lecture)*
>
> ✅: at a digit $i$ with $x_i \ne y_i$, $x_i - y_i \in \{\pm 1, \dots, \pm 4\}$ is invertible mod the prime 5, so exactly one of the 5 values of $a_i$ makes the sums equal:
>
> $$
> \Pr_a[h_a(x) = h_a(y)] = \frac{1}{5} = \frac{1}{m}
> $$

> [!NOTE]
>
> **Q. Let $\boldsymbol{[m]}$ denote the set $\boldsymbol{\{0, 1, \dots, m - 1\}}$. For each of the following families of hash functions, say whether or not it is universal, and determine how many random bits are needed to choose a function from the family.** *(DPV 1.29)*
>
> **(a) $\boldsymbol{H = \{h_{a_1,a_2} : a_1, a_2 \in [m]\}}$, where $\boldsymbol{m}$ is a fixed prime and $\boldsymbol{h_{a_1,a_2}(x_1, x_2) = a_1x_1 + a_2x_2 \bmod m}$. Notice that each of these functions has signature $\boldsymbol{h_{a_1,a_2} : [m]^2 \to [m]}$, that is, it maps a pair of integers in $\boldsymbol{[m]}$ to a single integer in $\boldsymbol{[m]}$.**
>
> ✅, the dot product mod a prime with 2 digits:
>
> $$
> \Pr = \frac{1}{m} \qquad \log_2 \lvert H \rvert = \log_2 m^2 = 2\log_2 m \text{ bits}
> $$
>
> **(b) $\boldsymbol{H}$ is as before, except that now $\boldsymbol{m = 2^k}$ is some fixed power of 2.**
>
> ❌, e.g. $x = (2^{k-1}, 0)$ and $y = (0, 0)$, for $k \ge 2$:
>
> $$
> \begin{aligned}
> x, y \text{ collide} \iff\ & 2^{k-1}a_1 \equiv 0 \pmod{2^k}\\
> \iff\ & a_1 \text{ even}\\
> \implies\ & \Pr = \frac{1}{2} > \frac{1}{m}
> \end{aligned}
> $$
>
> $$
> \log_2 \lvert H \rvert = \log_2 (2^k)^2 = 2k \text{ bits}
> $$
>
> **(c) $\boldsymbol{H}$ is the set of all functions $\boldsymbol{f : [m] \to [m - 1]}$.**
>
> ✅, the fully random family on $m - 1$ slots:
>
> $$
> \Pr = \frac{1}{m - 1} \qquad \log_2 \lvert H \rvert = \log_2 (m - 1)^m = m\log_2(m - 1) \text{ bits}
> $$

### 1.2 $((ak + b) \bmod p) \bmod m$

- $p$ is a large prime with $\lvert U \rvert \le p \le 2\lvert U \rvert$, and the table size is $m < p$.
- $(a, b)$ is drawn **uniformly** from $\{1, \dots, p - 1\} \times \{0, \dots, p - 1\}$ for each experiment:

  $$
  h_{a,b}(k) = \big((ak + b) \bmod p\big) \bmod m
  $$

- **Claim: $\boldsymbol{\Pr_{a,b}[h_{a,b}(k) = h_{a,b}(l)] \le \frac{1}{m}}$ for all $\boldsymbol{k \ne l}$.**

*Proof*, with $r = (ak + b) \bmod p$ and $s = (al + b) \bmod p$.

**Step 1: $\boldsymbol{r \ne s}$**

$$
r - s \equiv a(k - l) \not\equiv 0 \pmod p \qquad (a \not\equiv 0,\ k - l \not\equiv 0,\ p \text{ prime})
$$

**Step 2: $\boldsymbol{(r, s)}$ is uniform over the pairs of distinct values**

- each pair $r \ne s$ gives exactly one $(a, b)$:

  $$
  a = (r - s)(k - l)^{-1} \bmod p, \qquad b = (r - ak) \bmod p
  $$

- a bijection between the $(p - 1)p$ choices of $(a, b)$ and the $(p - 1)p$ pairs $r \ne s$

  → $r$ is uniform, then $s$ is uniform on the other $p - 1$ values

**Step 3: collision $\boldsymbol{\iff r \equiv s \pmod m}$**

- $s$ must land on a ●, a value $\equiv r \pmod m$:

```text
0     m     2m    3m    4m    5m            p
├──●──┼──●──┼──●──┼──●──┼──●──┼─── ··· ──●──┤
   ▲                 ▲                   ▲
r mod m              r                   s: a collision iff s is a ●
```

> [!NOTE]
>
> **Q. For $\boldsymbol{h_{a,b}}$ and keys $\boldsymbol{k \ne l}$: $\boldsymbol{r = (ak + b) \bmod p}$, $\boldsymbol{s = (al + b) \bmod p}$. The resulting pair $\boldsymbol{(r, s)}$ is equally likely to be any pair of distinct values in $\boldsymbol{\{0, \dots, p - 1\}}$, and $\boldsymbol{m < p}$ is the table size.**
>
> **What is the probability of a collision when we do $\boldsymbol{r \bmod m}$ and $\boldsymbol{s \bmod m}$?** *(Hashing III tutorial)*
>
> **$\boldsymbol{\le \frac{1}{m}}$**: $s$ is uniform on the $p - 1$ values other than $r$, and the ●s among them lie below $r$ or above it:
>$$
> \begin{aligned}
> \#\{\text{●s other than } r\} &= \Big\lfloor \frac{r}{m} \Big\rfloor + \Big\lfloor \frac{p - 1 - r}{m} \Big\rfloor \le \Big\lfloor \frac{p - 1}{m} \Big\rfloor\\
> \Pr[r \equiv s \pmod m] &\le \frac{1}{p - 1}\Big\lfloor \frac{p - 1}{m} \Big\rfloor \le \frac{1}{m}
> \end{aligned}
> $$

## 2. String Matching: Rabin–Karp

- ==**String matching**==: given a text $T[1..n]$ and a pattern $P[1..m]$, return every shift $s$ with

  $$
  T[s + 1 .. s + m] = P[1 .. m], \qquad 0 \le s \le n - m
  $$

- Here **$\boldsymbol{n}$ is the text length and $\boldsymbol{m}$ the pattern length**.

> [!NOTE]
>
> **Q. Problem: Find occurrences of "using algorithms" in a large text.**
>
> **Text = array $\boldsymbol{T[1..n]}$, pattern = array $\boldsymbol{P[1..m]}$ = "using algorithms". Return all positions $\boldsymbol{s}$ such that $\boldsymbol{T[s + 1..s + m] = P[1..m]}$, $\boldsymbol{0 \le s \le n - m}$.**
>
> **Question: what is the complexity of the naïve algorithm to do that?**
>
> 1. $\Theta(n)$
> 2. **$\boldsymbol{\Theta(nm)}$**
> 3. $\Theta(n+m)$ *(slide question)*
>
> **2.**: $n - m + 1$ shifts, up to $m$ comparisons each:
>
> $$
> (n - m + 1)\, m = \Theta(nm) \qquad (m \le cn,\ c < 1)
> $$
>
> The input $T = a^n$, $P = a^m$ compares all $m$ characters at every shift.

### 2.1 Rolling Hash: $x \bmod q$

- The window $T[s + 1 .. s + m]$ is an **$\boldsymbol{m}$-digit number $\boldsymbol{x}$ in base $\boldsymbol{B}$**, its digits $d_i$ the character codes, and sliding it one step is arithmetic:

  $$
  \begin{aligned}
  x &= d_1 B^{m-1} + d_2 B^{m-2} + \dots + d_m\\
  x' &= d_2 B^{m-1} + \dots + d_m B + d_{m+1} = (x - d_1 B^{m-1}) \cdot B + d_{m+1}
  \end{aligned}
  $$

- Comparing $m$-digit numbers costs $\Theta(m)$, so compare their residues mod a large prime $q$, the slides' hash:

  $$
  h(x) = x \bmod q \qquad h(x) \ne h(P) \implies x \ne P
  $$

  → equal residues only suggest a match
- Reduction mod $q$ commutes with $+$, $-$ and $\times$:

  $$
  (a \pm b) \bmod q = \big((a \bmod q) \pm (b \bmod q)\big) \bmod q, \quad \text{the same for } \times
  $$

  → the slide formula carries over to residues:

  $$
  h(x') = \big((h(x) - d_1 \cdot (B^{m-1} \bmod q)) \cdot B + d_{m+1}\big) \bmod q
  $$

- $B^{m-1} \bmod q$ is computed once, so each slide is **$\boldsymbol{O(1)}$**, whatever $m$ and $n$.
  - this needs $h(x) = x \bmod q$: a hash that does not respect $+$, $-$, $\times$ is recomputed in $\Theta(m)$ per window

> Example: text `2 3 5 9 4`, $m = 3$, $B = 10$, $q = 7$, $B^{m-1} \bmod q = 2$:
>
> $$
> \begin{aligned}
> h(235) = 4 \implies h(359) &= \big((4 - 2 \cdot 2) \cdot 10 + 9\big) \bmod 7 = 2\\
> h(594) &= \big((2 - 3 \cdot 2) \cdot 10 + 4\big) \bmod 7 = -36 \bmod 7 = 6
> \end{aligned}
> $$
>
> A **negative** intermediate gets multiples of $q$ added until it lies in $[0, q - 1]$.

### 2.2 Rabin–Karp Algorithm

- On a ==**hit**==, $h(x) = h(P)$, **verify the match in time $\boldsymbol{m}$**, so no ==**false positive**== is reported.
- **Under SUHA**, a random window $\ne P$ hits with probability **$\boldsymbol{\frac{1}{q}}$**, with $q > m$ acting as the table size.
- With $v$ valid hits, each $O(1)$ step counted as 1:

  $$
  \begin{aligned}
  E[\text{time}] =\ & \underbrace{m}_{\text{first hashes}} + \underbrace{(n - m)}_{\text{slides}} + \underbrace{\frac{m}{q}(n - m)}_{\text{false positives}} + \underbrace{mv}_{\text{valid hits}}\\
  <\ & 2n + mv = O(n + mv) && (\tfrac{m}{q} < 1)
  \end{aligned}
  $$

  → **==$\boldsymbol{O(n)}$ when $\boldsymbol{v = O(1)}$==**
- **Worst case $\boldsymbol{\Theta((n - m + 1)m)}$**: every shift a valid hit.

The course's `rabin_karp_matcher`, as a generator of the valid shifts:

```python
def rabin_karp_matcher(txt, pat, q, B=256):
    n, m = len(txt), len(pat)
    if m > n:
        return
    high = pow(B, m - 1, q)                      # B^(m-1) mod q, computed once
    p = t = 0
    for i in range(m):                           # first hashes: Theta(m)
        p = (p * B + ord(pat[i])) % q
        t = (t * B + ord(txt[i])) % q
    for s in range(n - m + 1):
        if p == t and txt[s:s + m] == pat:       # hit -> verify: Theta(m)
            yield s
        if s < n - m:                            # roll, O(1); % q lands in [0, q)
            t = ((t - ord(txt[s]) * high) * B + ord(txt[s + m])) % q
```

```python
>>> list(rabin_karp_matcher("CSC4120 Design and analysis is the greatest course ever", "greatest course", 17))
[35]
```

> [!NOTE]
>
> **Q. The Secret Key of the Ancient Ruins** *(DDA6050 A4)*
>
> **As an explorer, you find yourself in ancient ruins, where you encounter a beautifully carved stone pillar inscribed with ancient text, named "T". Legend has it that "T" conceals the key to a mysterious treasure. Your task is to decipher the secret and find this mystical key.**
>
> **The key must satisfy the following conditions:**
>
> 1. **The key is a prefix of "T".**
> 2. **The key is also a suffix of "T".**
> 3. **In addition to conditions 1 and 2, the key must appear at least once more somewhere in the middle of "T", i.e., the key is also present in "T", but not as either a prefix of "T" or a suffix of "T" (Note that the key is the longest one).**
>
> **Input Format: A single string "T", consisting of lowercase letters only, with a length in the range [1, 1000000].**
>
> **Output Format: Print the key "T". If no such key exists, print "Just a legend" (without quotes).**
>
> **Input Example1: `fixprefixsuffix`. Output Example1: `fix`. Input Example2: `abcdabc`. Output Example2: `Just a legend`.**
>
> 1. the ==**borders**==, lengths $1 \le L < n$ with
>
>    $$
>    T[1..L] = T[n - L + 1..n]
>    $$
>
>    found by a prefix hash and a suffix hash that each gain one character per step
> 2. binary search over the borders for the longest $L$ whose $T[1..L]$ occurs in $T[2..n - 1]$, by Rabin–Karp
>
> ```python
>     def secret_key(T, q=(1 << 61) - 1, B=256):
>         n = len(T)
>         borders, hp, hs, w = [], 0, 0, 1           # hp = h(T[:L]), hs = h(T[n-L:]), w = B^(L-1) mod q
>         for L in range(1, n):
>             hp = (hp * B + ord(T[L - 1])) % q      # the prefix gains a digit on the right
>             hs = (ord(T[n - L]) * w + hs) % q      # the suffix gains a digit on the left
>             w = w * B % q
>             if hp == hs:
>                 borders.append(L)                  # ascending lengths
>         def inside(L):                             # T[:L] at a shift 1 <= s <= n - L - 1?
>             return next(rabin_karp_matcher(T[1:n - 1], T[:L], q, B), None) is not None
>         lo, hi = 0, len(borders)                   # invariant: borders[:lo] inside, borders[hi:] not
>         while lo < hi:
>             mid = (lo + hi) // 2
>             if inside(borders[mid]):
>                 lo = mid + 1
>             else:
>                 hi = mid
>         return T[:borders[lo - 1]] if lo else "Just a legend"
> ```
>
> - **binary search is valid**: if border $L$ occurs inside at shift $s$, every shorter border occurs there too, being a prefix of $T[1..L]$
> - **cost $\boldsymbol{O(n \log n)}$ expected**: $O(n)$ for the borders, then $\le \log n$ scans of $O(n)$ each
> - a false border needs equal hashes of unequal strings: under SUHA (the text random), each of the fewer than $n$ border tests fails with probability $\frac{1}{q}$, at most $\frac{n}{q}$ in all, negligible for $q = 2^{61} - 1$

## 3. Table Doubling

- Inserting keys raises $\alpha = \frac{n}{m}$ until $\alpha = 1$.
- ==**Table doubling**==:
  1. allocate a new table **twice the size**, $m' = 2m$
  2. **rehash every key** into it, since $h$ depends on the table size

  → now $\alpha = \frac{1}{2}$, and a search stays $O(1)$ on average
- The table doubles when:

  $$
  \text{double when } \begin{cases} \alpha = 1 \text{ after the insert} & \text{no cap}\\ \frac{n + 1}{m} > \alpha_{\max} & \text{a cap } \alpha_{\max} < 1 \end{cases}
  $$

- From $m = 1$, the table doubles when $n = 1, 2, 4, 8, \dots$, and insert $n$ costs:

  $$
  c(\text{insert } n) = \begin{cases} c_0 + 2^{i+1}c & n = 2^i\text{: it doubles to } 2^{i+1} \text{ slots}\\ c_0 & \text{otherwise} \end{cases}
  $$

  → **the cost of an insert depends on the state of the data structure**, and is unbounded

> [!NOTE]
>
> **Q. Let $\boldsymbol{H}$ be an open address hash table, initialized with 4 slots. Assume that the load factor cannot exceed 0.75, and assume that re-hashing is done by doubling.**
>
> **During each insertion of a new element into $\boldsymbol{H}$, suppose that the hash function used to generate a probe sequence is obtained via linear probing, based on the auxiliary hash function $\boldsymbol{h(k) = k \bmod m}$, where $\boldsymbol{m}$ equals the number of slots in the hash table.**
>
> **Draw the final open address hash table obtained after inserting into $\boldsymbol{H}$ the following integers 12, 43, 13, 88, 23, 26, 11, 5 in this given order.** *(HW5, 2024 HW5)*
>
> Before inserting $k$: if $\frac{n + 1}{m} > 0.75$, double $m$ and reinsert every key with the new $m$.
>
> ```text
> slot                    0  1  2  3
> insert 12, 43, 13      12 13  · 43   α = 3/4
>
> 88: 4/4 > 0.75 → double to m = 8, rehash 12 → 4, 13 → 5, 43 → 3
> slot                    0  1  2  3  4  5  6  7
> insert 88, 23, 26      88  · 26 43 12 13  · 23   α = 6/8
>
> 11: 7/8 > 0.75 → double to m = 16, rehash 88 → 8, 26 → 10, 43 → 11, 12 → 12, 13 → 13, 23 → 7
> slot                    0  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15
> insert 11, 5            ·  ·  ·  ·  ·  5  · 23 88  · 26 43 12 13 11  ·   α = 8/16
> 11: slots 11, 12, 13 taken → 14
> ```
>
> **Final table, $\boldsymbol{m = 16}$**, the other 8 slots empty:
>
> | slot | 5 | 7 | 8 | 10 | 11 | 12 | 13 | 14 |
> |---|---|---|---|---|---|---|---|---|
> | key | 5 | 23 | 88 | 26 | 43 | 12 | 13 | 11 |

> [!NOTE]
>
> **Q. At the time I double the hash table to become $\boldsymbol{m'}$ we incur cost $\boldsymbol{\Theta(m') = cm'}$, while a normal insertion costs $\boldsymbol{c_0}$. Insertion can have arbitrary large actual cost that depends on the state of the data structure.** *(slide question, pre-lecture)*
>
> **(a) We charge every insertion the same fixed amount $\boldsymbol{p}$, whatever the size of the table. If an insertion costs less than $\boldsymbol{p}$, the unspent money stays in the bank. If it costs more, the difference is taken from the bank. The bank must never go negative. Take $\boldsymbol{c = c_0 = 1}$. Then the costs of insertions 1, 2, 3, 4, 5, 6, 7, 8 are 3, 5, 1, 9, 1, 1, 1, 17. Try $\boldsymbol{p = 4}$. After which insertion does the bank first go negative?**
>
> **After insertion 4**:
>
> | insertion | 1 | 2 | 3 | 4 |
> |---|---|---|---|---|
> | cost | 3 | 5 | 1 | 9 |
> | bank after, at $p = 4$ | 1 | 0 | 3 | **−2** |
>
> **(b) Does it make sense to assign a fixed cost $\boldsymbol{O(1)}$ per insert operation? That is: the same fixed amount for every insertion, with unspent money staying in the bank, so that the bank never goes negative however many insertions we do.**
>
> ✅: insert has an **$\boldsymbol{O(1)}$ amortized cost**, $p = c_0 + 4c$, which is 5 for $c = c_0 = 1$. The first $n$ inserts, with $2^i \le n < 2^{i+1}$, include the doublings at $1, 2, 4, \dots, 2^i$:
>
> $$
> \begin{aligned}
> \text{cost of inserts } 1, \dots, n &= c_0 n + c\,(2 + 4 + \dots + 2^{i+1})\\
> &= c_0 n + (2^{i+2} - 2)\,c < (c_0 + 4c)\,n = pn && (2^{i+2} \le 4n)
> \end{aligned}
> $$
>
> - the average cost per insert is below $c_0 + 4c$: **the average is a special case of the amortized cost**

## 4. Cryptographic Hash Functions

- A ==**cryptographic hash function**== (CHF) maps a message of any size to a fixed-size ==**message digest**==.
- It is a ==**one-way function**==: **practically infeasible to invert**, i.e. property 1 below.
- Uses:
  1. **security**: digital signatures, message authentication codes (MACs)
  2. **ordinary hashing**: hash tables, ==**fingerprinting**== of duplicate data or files, **checksums** against corruption
- What a CHF $h$ makes "difficult or infeasible":

| Property | Given | Find |
|---|---|---|
| 1. ==**Pre-image resistance**== | a hash value $z$ | $k$ with $h(k) = z$ |
| 2. ==**Second pre-image resistance**== | a key $k$ | $k' \ne k$ with $h(k') = h(k)$ |
| 3. ==**Collision resistance**== | nothing | $k \ne k'$ with $h(k) = h(k')$ |

- **3. $\boldsymbol{\Rightarrow}$ 2.**: a second pre-image is a collision.
- An application needs the property that matches what the attacker is given:

| Application | Needs | The attacker |
|---|---|---|
| **password storage**: keep $h(\text{PW})$ only | 1. | sees only $h(\text{PW})$ |
| **file modification detector**: keep $h(F)$ | 2. | must change the given $F$ |
| **digital signature** on $h(M)$ | 3. | picks $x \ne x'$ with $h(x) = h(x')$<br>gets $x$ signed, claims $x'$ |

> [!NOTE]
>
> **Q. Remote Error Correction** *(2024 PA3)*
>
> **Prof. Costas was isolated in Xi'an. He was planning to work on the homework during the isolation. Unfortunately, his computer broke and corrupted the latest copy of the homework file. A few lines of the file were affected. Prof. Costas could just ask Mingjie, who was in Shenzhen, to send him the latest copy of the file. But the hotel he stayed has very slow and pricey Internet access.**
>
> **Help Prof. Costas recover the file and prepare homework on time! Design an interactive protocol for detecting and correcting corrupted lines that uses little communication.**
>
> **First, Prof. Costas and Mingjie need a good hash function that can compute a hash value for any contiguous subset of lines of a file.**
>
> **1. Implement a division hash in the function `hash_function`. You can use built-in function `hash()` (or any other function) to calculate the hash code of a string, but you should make your `hash_function` a division hash.**
>
> ```python
>     P = 1_000_000_007                                  # prime divisor
>
>     def hash_function(s):                              # division hash: (s in base 256) mod P
>         k = 0
>         for ch in s:
>             k = (k * 256 + ord(ch)) % P                # Horner, reduced at every step
>         return k
> ```
>
> - the built-in `hash()` of a `str` is salted per process, so the two machines would disagree
>
> **2. Implement the function `compute_node_value`. It computes all useful hash values for binary comparison (to be explained later), and store them in corresponding table (`HashCorruptedFile[][]` and `HashOriginalFile[][]`). It only calculates `HashCorruptedFile[0, n]`, `HashCorruptedFile[0, n/2]`, `HashCorruptedFile[0, n/4]`, `HashCorruptedFile[n/2, n]`, `HashCorruptedFile[n/4, n/2]` ... etc.**
>
> ```python
>     def compute_node_value(table, words, i, j):        # hash of lines i..j
>         if i == j:
>             table[i][j] = hash_function(words[i])
>         else:                                          # a range = its two halves' hashes, hashed
>             mid = (i + j) // 2
>             left = compute_node_value(table, words, i, mid)
>             right = compute_node_value(table, words, mid + 1, j)
>             table[i][j] = hash_function(f"{left},{right}")
>         return table[i][j]
> ```
>
> - the ranges form a binary tree of $2n - 1$ nodes: $O(n)$ hashes per side, no communication
>
> **Now Prof. Costas and Mingjie have your hash function. They want to find the corrupted lines. Mingjie came up with a naive algorithm to compare both files line by line (and he wrote the codes in `naive_check_hash`). They could send and compare the hash value of each line. But Prof. Costas is unsatisfied with the communication cost $\boldsymbol{\Theta(n)}$. Help them design an efficient algorithm!**
>
> **3. Suppose the two copies of the file differ in some number of consecutive lines. Let $\boldsymbol{n}$ be the total number of lines in the file. How can Prof. Costas and Mingjie use binary search to find the start and end of the corruption by exchanging only $\boldsymbol{O(\log n)}$ hash values? Describe your idea below.**
>
> Corrupted lines $s..e$; equal root hashes mean no corruption.
>
> 1. **start $\boldsymbol{s}$**: walk down from the root, comparing at each node $[i, j] \ni s$ the left half:
>
>    $$
>    \text{next} = \begin{cases} [i, mid] & \text{the left halves differ: } s \le mid\\ [mid + 1, j] & \text{they are equal: } s > mid \end{cases}
>    $$
>
> 2. **end $\boldsymbol{e}$**: walk down comparing the right half of each node $[i, j] \ni e$:
>
>    $$
>    \text{next} = \begin{cases} [mid + 1, j] & \text{the right halves differ: } e > mid\\ [i, mid] & \text{they are equal: } e \le mid \end{cases}
>    $$
>
> 3. one hash per level, $\lceil \log n \rceil$ levels per walk:
>
>    $$
>    \le 1 + 2\lceil \log n \rceil = O(\log n) \text{ hashes}
>    $$
>
> 4. Mingjie sends lines $s..e$
>
> **4. Let $\boldsymbol{W}$ ($\boldsymbol{W \ll n}$) be the number of corrupted lines (not necessarily consecutive). What can they do to find all corrupted lines by exchanging only $\boldsymbol{O(W \cdot \log n)}$ hash values? Describe your idea below.**
>
> Descend into **every half whose hashes differ**; a single line that differs is corrupted.
>
> $$
> \begin{aligned}
> & \text{a node is compared} \implies \text{its parent is corrupted}\\
> \implies\ & \le 2W \text{ nodes per level} && (\le W \text{ such parents})\\
> \implies\ & 1 + 2W\lceil \log n \rceil = O(W \log n) \text{ hashes}
> \end{aligned}
> $$
>
> **5. Implement `binary_check_hash`. This function simulates the interactive protocol (and is the implementation of your idea in 4). It should call the function `compare` to compare two hash values, print `"[binary_check_hash] found damaged content at line xx"` as `naive_check_hash` does whenever a corrupted line is found, and call the function `send_words` to retrieve the original line from the server.**
>
> ```python
>     def binary_check_hash(left, right):                # descend only into ranges whose hashes differ
>         if compare(HashCorruptedFile[left][right], HashOriginalFile[left][right]):
>             return                                     # equal hashes: lines left..right intact
>         if left == right:
>             print("[binary_check_hash] found damaged content at line", left)
>             send_word()                                # the template's send_word: fetch the original line
>             return
>         mid = (left + right) // 2
>         binary_check_hash(left, mid)
>         binary_check_hash(mid + 1, right)
> ```
>
> A corrupted range is missed only if its two hashes collide: probability about $\frac{1}{P}$ per comparison.

## 5. Public-Key Encryption and RSA

### 5.1 Factoring and Primality

- The ==**factoring problem**==: write a composite integer as a product of primes, e.g. $7084 = 2 \cdot 2 \cdot 7 \cdot 11 \cdot 23$.
  - for large integers, **no efficient (polynomial) non-quantum algorithm is known**, and none is proven impossible

  → **factoring is considered hard**
- ==**Primality testing**==, deciding whether a large $N$ is prime, is **easy**, by repeated Fermat tests.
- ==**Fermat's little theorem**==, for every $a \in \{1, \dots, N - 1\}$, and what it gives for exponents:

  $$
  \begin{aligned}
  N \text{ prime} \implies\ & a^{N-1} \equiv 1 \pmod N\\
  y = t(N - 1) + r \implies\ & a^y = (a^{N-1})^t a^r \equiv a^{y \bmod (N - 1)}\\
  a \cdot a^{N-2} = a^{N-1} \equiv 1 \implies\ & a^{N-2} \equiv a^{-1}
  \end{aligned}
  $$

> [!NOTE]
>
> **Q. Fermat's little theorem: if $\boldsymbol{N}$ prime, then for any $\boldsymbol{a \in \{1, \dots, N - 1\}}$, $\boldsymbol{a^{N-1} \equiv 1 \bmod N}$.**
>
> **Let's check it for $\boldsymbol{N = 7}$. $\boldsymbol{a^6 \equiv 1 \bmod 7}$ for $\boldsymbol{1 \le a \le 6}$? Suppose $\boldsymbol{a = 3}$.** *(slide question)*
>
> ✅ for every $a$:
>
> | $\boldsymbol{a}$ | $\boldsymbol{a^1}$ | $\boldsymbol{a^2}$ | $\boldsymbol{a^3}$ | $\boldsymbol{a^4}$ | $\boldsymbol{a^5}$ | $\boldsymbol{a^6}$ |
> |---|---|---|---|---|---|---|
> | 1 | 1 | 1 | 1 | 1 | 1 | **1** |
> | 2 | 2 | 4 | 1 | 2 | 4 | **1** |
> | 3 | 3 | 2 | 6 | 4 | 5 | **1** |
> | 4 | 4 | 2 | 1 | 4 | 2 | **1** |
> | 5 | 5 | 4 | 6 | 2 | 3 | **1** |
> | 6 | 6 | 1 | 6 | 1 | 6 | **1** |
>
> Each column is the previous one times $a$, mod 7.

- ==**Fermat's test**== picks $a$ at random in $\{1, \dots, N - 1\}$:

  $$
  \text{test}(a) = \begin{cases} \text{pass: perhaps prime} & a^{N-1} \equiv 1 \pmod N\\ \text{fail: definitely composite} & \text{otherwise} \end{cases}
  $$

  $$
  \Pr[\text{pass}] \begin{cases} = 1 & N \text{ prime}\\ = \frac{\varphi(N)}{N - 1} & N \text{ a Carmichael number}\\ < \frac{1}{2} & \text{other composite } N \end{cases}
  $$

  - the very few ==**Carmichael numbers**==, such as $561 = 3 \cdot 11 \cdot 17$, pass for every $a$ coprime to $N$
  - $k$ independent tests: a non-Carmichael composite passes all with probability $< \frac{1}{2^k}$
  - one pass proves nothing, e.g. $341 = 11 \cdot 31$ passes for $a = 2$:

    $$
    2^{10} = 1024 = 3 \cdot 341 + 1 \implies 2^{340} = (2^{10})^{34} \equiv 1 \pmod{341}
    $$

- One test is one modular exponentiation: $O(n^3)$ for an $n$-bit $N$.

> [!NOTE]
>
> **Q. Calculate $\boldsymbol{2^{125} \bmod 127}$ using any method you choose. (Hint: 127 is prime.)** *(DPV 1.25)*
>
> **64**, since $125 = 127 - 2$:
>
> $$
> \begin{aligned}
> 2^{125} = 2^{127 - 2} &\equiv 2^{-1} \pmod{127} && (a^{N-2} \equiv a^{-1}\text{: Fermat})\\
> &\equiv 64 && (2 \cdot 64 = 128 \equiv 1)
> \end{aligned}
> $$

- ==**Generating a random $\boldsymbol{n}$-bit prime**== is **easy**: a random $n$-bit number is prime with probability about $\frac{1}{n}$, so **$\boldsymbol{O(n)}$ tries** on average.

### 5.2 Public-Key Encryption

- Each person has a ==**public key**==, published, and a ==**private key**==, kept secret.
- Each undoes the other:

  $$
  f_{\text{pub key}} = f_{\text{priv key}}^{-1}
  $$

```text
Bob (sender)      "Hello Alice!" ──► encrypt ──► 6EB69570 08E03CE4
                                        ▲                │
                               Alice's public key        │
─────────────────────────────────────────────────────────┼───────────
Alice (receiver)  "Hello Alice!" ◄── decrypt ◄───────────┘
                                        ▲
                               Alice's private key
```

Anyone can encrypt for Alice with her public key; only her private key decrypts.

### 5.3 RSA

- Messages are numbers **$\boldsymbol{x < N}$**: a longer message is cut into pieces.
- For $n$-bit numbers, both in $O(n^3)$:
  - extended Euclid finds $a^{-1} \bmod N$ when $\gcd(a, N) = 1$
  - repeated squaring finds $x^y \bmod N$
- **The receiver, Alice, makes her keys**:
  1. two large random primes $p$, $q$ of $n$ bits
  2. the modulus $N = pq$
  3. ==**Euler's totient**== $\varphi(N) = (p - 1)(q - 1)$
  4. a public exponent $e$ **coprime to $\boldsymbol{\varphi(N)}$**, small for fast encryption: **$\boldsymbol{e = 3}$**
     - retry $p$, $q$ until $\gcd(3, \varphi(N)) = 1$
  5. the private exponent **$\boldsymbol{d = e^{-1} \bmod \varphi(N)}$**, by extended Euclid
  6. publish the **public key** $(N, e)$, keep the **private key** $(N, d)$
- With $e = 3$, $d$ is about as long as $N$:

  $$
  3d = 1 + k\,\varphi(N),\ 0 < d < \varphi(N) \implies k \in \{1, 2\} \implies d \approx \frac{\varphi(N)}{3} \text{ or } \frac{2\varphi(N)}{3}
  $$

- **Encrypt and decrypt**, for $n$-bit $p$, $q$:

  $$
  \begin{aligned}
  y &= x^e \bmod N && (e = 3\text{: 2 multiplications, } O(n^2))\\
  x &= y^d \bmod N && (d \text{ as long as } N\text{: repeated squaring, } O(n^3))
  \end{aligned}
  $$

- **Security**: $N$ does not reveal $p$, $q$, since **factoring is hard**, so $\varphi(N)$ and $d$ stay unknown.

> Example, $p = 5$, $q = 11$, so $N = 55$, and $e = 3$:
>
> $$
> \begin{aligned}
> \varphi(N) = 40,\ 1 = 40 - 13 \cdot 3 \implies\ & d = -13 \bmod 40 = 27\\
> x = 13 \implies\ & y = 13^3 \bmod 55 = 52\\
> \text{squaring} \implies\ & 52^2 \equiv 9,\ 52^4 \equiv 26,\ 52^8 \equiv 16,\ 52^{16} \equiv 36\\
> \implies\ & 52^{27} = 52^{16} \cdot 52^8 \cdot 52^2 \cdot 52\\
> \equiv\ & 36 \cdot 16 \cdot 9 \cdot 52 \equiv 26 \cdot 9 \cdot 52\\
> \equiv\ & 14 \cdot 52 \equiv 13
> \end{aligned}
> $$

### 5.4 Why Decryption Works

- $ed \equiv 1 \pmod{\varphi(N)}$ means, for some integer $k$:

  $$
  ed = 1 + k(p - 1)(q - 1) \qquad (*)
  $$

- **Claim**: $x^{ed} \equiv x \pmod N$ for every $x \in \{0, \dots, N - 1\}$.
- It is enough to prove it mod $p$ and mod $q$: two distinct primes dividing $x^{ed} - x$ make $pq = N$ divide it.

*Proof* mod $p$, the same mod $q$.

**Case 1: $\boldsymbol{p \nmid x}$**

$$
\begin{aligned}
x^{ed} &= x \cdot \big(x^{p-1}\big)^{k(q-1)} && (*)\\
&\equiv x \cdot 1 = x \pmod p && \text{(Fermat)}
\end{aligned}
$$

**Case 2: $\boldsymbol{p \mid x}$**

$$
x^{ed} \equiv 0 \equiv x \pmod p
$$

> [!NOTE]
>
> **Q. Suppose that instead of using a composite $\boldsymbol{N = pq}$ in the RSA cryptosystem, we simply use a prime modulus $\boldsymbol{p}$. As in RSA, we would have an encryption exponent $\boldsymbol{e}$, and the encryption of a message $\boldsymbol{m \bmod p}$ would be $\boldsymbol{m^e \bmod p}$. Prove that this new cryptosystem is not secure, by giving an efficient algorithm to decrypt: that is, an algorithm that given $\boldsymbol{p}$, $\boldsymbol{e}$, and $\boldsymbol{m^e \bmod p}$ as input, computes $\boldsymbol{m \bmod p}$. Justify the correctness and analyze the running time of your decryption algorithm.** *(DPV 1.42)*
>
> Anyone knows $\varphi(p) = p - 1$, the totient that $N = pq$ hides.
>
> 1. $d = e^{-1} \bmod (p - 1)$ by extended Euclid, defined since a valid $e$ has $\gcd(e, p - 1) = 1$
> 2. output $(m^e)^d \bmod p$ by repeated squaring
>
> **Correct**, with $ed = 1 + k(p - 1)$:
>
> $$
> m^{ed} = m \cdot (m^{p-1})^k \equiv \begin{cases} m \cdot 1 = m & p \nmid m\text{: Fermat}\\ 0 \equiv m & p \mid m \end{cases} \pmod p
> $$
>
> **Cost**: extended Euclid plus one modular exponentiation, $O(n^3)$ for an $n$-bit $p$.

## 6. Digital Signatures and SSL

### 6.1 Digital Signatures

- A CHF $h$, **known to everyone**, turns the letter $L$ into its digest $\text{MD} = h(L)$.
- A ==**digital signature**== is the **MD encrypted with the sender's private key**.

```text
Amy (sender)                                        Ben (receiver)
1. L ──h(·)──► MD ──encrypt: Amy's private key──► signature
2. L + signature ─────────────────────────────────► L + signature
3.                                                  signature ──decrypt: Amy's public key──► MD
4.                                                  L ──h(·)──► h(L) = MD ?
```

- Step 3: only Amy's private key makes a signature that her public key decrypts.

  → **it was produced by Amy**, and Ben has her MD
- Step 4: $h(L) = \text{MD}$ → **$\boldsymbol{L}$ is the original letter**:
  - second pre-image resistance (2.): nobody can find $L' \ne L$ with $h(L') = \text{MD}$
  - collision resistance (3.): nobody can find a pair $x \ne x'$ to get one signed and claim the other
- Signing uses the private key, $O(n^3)$, and checking the public key, $O(n^2)$: the reverse of encryption.

### 6.2 Secure Socket Layer (SSL)

```text
browser                                                         web server
   │ 1. "Hello": request a secure session ────────────────────────► │
   │ ◄─────────────────── 2. certificate: site info, CA, public key │
   │ 3. verify it; a one-time session key, ───────────────────────► │
   │    encrypted with the server's public key                      │  4. decrypt it with
   │                                                                │     the server's private key
   │ ◄═══════ 5. symmetric encryption with the session key ═══════► │
```

- Steps 2–3: a **Certification Authority** signs the certificate, so the browser holds **the server's actual public key**.
- Steps 3–4: **public-key encryption sets up a "common secret"**, the session key.
- Step 5: **symmetric encryption from then on**: one shared key, far faster than modular exponentiation.
