# Lec 5.0: Hashing

## Exam Facts

- **Hash table**: $n$ keys from $U$ in $m$ slots, $N = \lvert U \rvert \gg n$, with the load factor
  $$
  \alpha = \frac{n}{m}
  $$

| Operation | Chaining | Open addressing, uniform hashing |
|---|---|---|
| `insert(k)` | $O(1)$ | $\le \frac{1}{1 - \alpha}$ probes on average |
| `delete(k)`, $k$ found | $O(1)$ | $O(1)$: mark the slot `DELETED` |
| `search(k)` | $\Theta(1 + \alpha)$ on average | $\le \frac{1}{1 - \alpha}$ probes on average |
| minimum | $\Theta(n + m)$: no order | $\Theta(m)$: no order |

- ==**Chaining**:== expected keys in slot $h(k)$, with $S$ the $n$ stored keys.

| Model | $\boldsymbol{k \notin S}$ | $\boldsymbol{k \in S}$ | `search(k)` |
|---|---|---|---|
| SUHA | $= \frac{n}{m}$ | $= 1 + \frac{n - 1}{m}$ | $\Theta(1 + \alpha)$ |
| universal $H$ | $\le \frac{n}{m}$ | $\le 1 + \frac{n - 1}{m}$ | $O(1 + \alpha)$ |

- **Hash function** $h: U \to \{0, \dots, m - 1\}$:
  - **usable** iff it is deterministic and in range
  - **good** iff it is also $O(1)$ and spreads the keys

| Method | $\boldsymbol{h(k)}$ | Rule |
|---|---|---|
| division | $k \bmod m$ | $f \mid k,\ f \mid m \implies f \mid h(k)$<br>take $m$ prime, far from $2^p$ and $10^p$ |
| mid-square | the middle $r$ bits of $k^2$ | most bits of $k$ count |
| multiplication | $\lfloor m(kA \bmod 1) \rfloor$, $A = \frac{\sqrt{5} - 1}{2}$ | approximates SUHA |
| strings | the base-128 number, hashed | radix $2^p$, $m = 2^p - 1$<br>$\implies$ anagrams collide |

- **Worst case**: every $h$ sends at least $\lceil \frac{N}{m} \rceil$ keys of $U$ to one slot.

| Model | Fixed | Random | Good when |
|---|---|---|---|
| SUHA | $h$ | the key, uniform on $U$ | $\Pr_k[h(k) = i] = \frac{1}{m}\ \ \forall i$ |
| universal $H$ | the keys | $h$, uniform on $H$ | $\Pr_h[h(k_1) = h(k_2)] \le \frac{1}{m}\ \ \forall k_1 \ne k_2$ |

- **SUHA and universal hashing are not equivalent**:
  - a SUHA $h$ is fixed → an adversary names 2 keys of one slot, which always collide
  - a universal $H$ bounds only pairs → slots may stay unused, and a fixed key may never reach some slot

- ==**Balls into bins**== under SUHA, $n$ keys into $m$ slots:
  $$
  E[\text{keys in a slot}] = \frac{n}{m} \qquad E[\text{empty slots}] = m\Big(1 - \frac{1}{m}\Big)^n \approx me^{-n/m}
  $$
  
- **Open addressing**: probe $h(k, 0), \dots, h(k, m - 1)$ until an empty slot, which needs $\alpha < 1$.

| Probing | $\boldsymbol{h(k, i)}$ | Weakness |
|---|---|---|
| linear | $(h'(k) + i) \bmod m$ | primary clustering |
| quadratic | $(h'(k) + c_1 i + c_2 i^2) \bmod m$ | secondary clustering<br>may miss free slots |
| double | $(h_1(k) + i\,h_2(k)) \bmod m$ | needs $\gcd(h_2(k), m) = 1$ |

- **Cuckoo**: key $k$ sits in $T[h_1(k)]$ or $T[h_2(k)]$.
  - lookup: **$\boldsymbol{\le 2}$ probes**, even in the worst case
  - insert succeeds with high probability while **$\boldsymbol{\alpha < \frac{1}{2}}$**

| Question | Method |
|---|---|
| empty slots $Y$ as $n \to \infty$ | $E[Y] = m(1 - \frac{1}{m})^n \approx me^{-n/m}$<br>$E[Y] \to 0 \implies \Pr[Y \ge 1] \le E[Y] \to 0$<br>always $Y \ge m - n$ |
| insert position | the first empty slot of $h(k, 0), h(k, 1), \dots$ |
| unsuccessful search, open addressing | $E = \frac{m + 1}{m - n + 1}$, between $\frac{1}{2(1 - \alpha)}$ and $\frac{1}{1 - \alpha}$ |
| ==open addressing vs chaining, same $\alpha$== | unsuccessful search: $1 + \frac{n}{m - n + 1} > 1 + \alpha$<br>insert collides: $\alpha > 1 - (1 - \frac{1}{m})^n$<br>both for $n \ge 2$ |
| a chain of exactly $L$ among $n$ keys, $L > \frac{n}{2}$ | $\binom{n}{L} \cdot m \cdot \frac{1}{m^L}(1 - \frac{1}{m})^{n-L}$ |
| a collision among $n$ inserts | $1 - \prod_{j=1}^{n-1} \frac{m - j}{m}$ |

## 1. Hash Functions

- **Goal**: store $n$ distinct keys from $U$, $N = \lvert U \rvert$, e.g. $n = 100$ keys from $U = \{0, \dots, 999999\}$.
  - `insert(k)`, `delete(k)`: **$\boldsymbol{O(1)}$**
  - `search(k)`: **$\boldsymbol{O(1)}$ on average**
  - `delete(k)` already knows where $k$ is: a search found it
- Python's `dict` (items: key, value) and `set` (items: keys) are hash tables.
- A ==**hash function**== maps data of any size to fixed-size values.
  - e.g. MD5 maps any data to 16 bytes
  - it turns large keys into small ones: the slots $\{0, \dots, m - 1\}$
  - **usable** iff **deterministic** and **in range**: `search(k)` recomputes the slot `insert(k)` used
  - **good** iff also **$\boldsymbol{O(1)}$** to compute and **spreading the keys**
- The ==**division method**==:

  $$
  h(k) = k \bmod m
  $$

  - take $m$ **prime**, far from a power of 2 or 10

> [!NOTE]
>
> **Q. Hash functions: any function that maps data of arbitrary size to fixed-size values.**
>
> **Trivial example: $\boldsymbol{h(k) = k \bmod 10}$, so $\boldsymbol{h(103498817) = 7}$.** *(slide question)*
>
> **(a) Is the identity function a hash function?**
>
> ❌ for a large $U$: $h(k) = k$ keeps the key's size, so the table needs $N$ slots.
>
> **(b) Is this a "good" hash function?**
>
> ❌ unless the keys are uniformly random: $k \bmod 10$ keeps only the last digit, so keys sharing a factor with 10 crowd into few slots.

> [!NOTE]
>
> **Q. The simplest hash function is $\boldsymbol{k \bmod m}$. Take keys 0 to 99 and a table with $\boldsymbol{m = 10}$ slots, written in rows of 10: the column of a key is its slot, $\boldsymbol{k \bmod 10}$.** *(pre-lecture)*
>
> **(a) How many of the 100 keys land in each slot?**
>
> **10 each**, one per row. With any number of keys, the slot counts differ by at most 1.
>
> **(b) Real keys are often regular, for example multiples of some number. Take only the keys 0, 6, 12, 18, …, 54 (multiples of 6), still with $\boldsymbol{m = 10}$. Which slots never get a key?**
>
> **All the odd slots**:
>
> $$
> k \bmod 10 = 0, 6, 2, 8, 4, 0, 6, 2, 8, 4
> $$
>
> **(c) Why are only the even slots used?**
>
> $k$ and $m = 10$ share the factor 2, and a common factor of $k$ and $m$ divides the slot:
>
> $$
> f \mid k,\ f \mid m \implies f \mid k - qm = k \bmod m
> $$
>
> **(d) Same keys (multiples of 6), but now $\boldsymbol{m = 7}$. Which slots are used now? And which numbers can divide 7?**
>
> **All 7 slots**; only 1 and 7 divide 7.
>
> $$
> k \bmod 7 = 0, 6, 5, 4, 3, 2, 1, 0, 6, 5
> $$

- The ==**mid-square method**== takes the middle $r$ bits of $k^2$, so $h(k) \in \{0, \dots, 2^r - 1\}$.
  - **most bits of $\boldsymbol{k}$ affect the middle of $\boldsymbol{k^2}$**

    → it ==**mixes well**==: changing one bit of $k$ changes $h(k)$ a lot, unpredictably
  - in base 10 with $m = 100$:

    $$
    4567^2 = 20857489 \implies h(4567) = 57
    $$

- **ASCII** codes 128 characters in 7 bits: A, B, …, Z are 65, 66, …, 90.
- A string is read as a **base-128 number**:

  $$
  \text{'ABC'} = 65 \cdot 128^2 + 66 \cdot 128 + 67 = 1073475
  $$

> [!NOTE]
>
> **Q. Consider the hash function $\boldsymbol{h(k) = k \bmod m}$, where $\boldsymbol{m = 2^p - 1}$ and $\boldsymbol{k}$ is a character string interpreted in radix (base) $\boldsymbol{2^p}$. Show that if we can derive string $\boldsymbol{x}$ from string $\boldsymbol{y}$ by permuting its characters, then $\boldsymbol{x}$ and $\boldsymbol{y}$ hash to the same value.** *(HW5, 2024 HW5)*
>
> With $x = d_{\ell-1} \dots d_1 d_0$, characters $0 \le d_i < 2^p$:
>
> $$
> \begin{aligned}
> h(x) &= \Big(\sum_{i=0}^{\ell-1} d_i\,(2^p)^i\Big) \bmod (2^p - 1)\\
> &= \Big(\sum_{i=0}^{\ell-1} d_i\Big) \bmod (2^p - 1) && (2^p \equiv 1 \pmod{2^p - 1})\\
> &= h(y) && \text{(same characters, same sum)}
> \end{aligned}
> $$

> [!NOTE]
>
> **Q. A word is read as a base-128 number, $\boldsymbol{\text{ABC} = 65 \cdot 128^2 + 66 \cdot 128 + 67}$, and hashed mod the prime table size $\boldsymbol{m = 127}$.** *(pre-lecture)*
>
> **(a) What is $\boldsymbol{128 \bmod 127}$?**
>
> **1**, since $128 = 127 + 1$.
>
> **(b) What does that make of the hashes of ABC and BCA?**
>
> **Equal**:
>
> $$
> \begin{aligned}
> 128^i &\equiv 1^i = 1 \pmod{127}\\
> h(\text{ABC}) = h(\text{BCA}) &= (65 + 66 + 67) \bmod 127 = 198 \bmod 127 = 71
> \end{aligned}
> $$

## 2. Hash Tables and Chaining

- A ==**hash table**== $T$ of $m$ slots stores key $k$ in slot $h(k)$.
- A ==**collision**==:

  $$
  h(k_1) = h(k_2), \qquad k_1 \ne k_2
  $$

  → a slot cannot be one bit saying "present"
- ==**Chaining**==: slot $i$ holds a linked list, the ==**chain**==, of the keys with $h(k) = i$.
  - `insert(k)`: add $k$ to its chain, **$\boldsymbol{O(1)}$**
  - `delete(k)`: unlink $k$ from its doubly linked chain, **$\boldsymbol{O(1)}$**
  - `search(k)`: scan chain $h(k)$, **$\boldsymbol{O(1 + \textbf{its length})}$**, the longest chain in the worst case
- The ==**load factor**== is the average number of keys per slot:

  $$
  \alpha = \frac{n}{m}
  $$

```text
keys of U        T
k1 ──┐         0 │ /
k4 ──┴── h ──► 1 │ k1 ⇄ k4      collision: h(k1) = h(k4)
k3 ───── h ──► 2 │ k3
               3 │ /
```

/ marks an empty slot.

> [!NOTE]
>
> **Q. For each of the proposed hash functions given, determine whether they can be implemented and used as actual hash functions for a hash table with $\boldsymbol{N}$ slots. Indicate the reason.** *(HW5, 2024 HW5)*
>
> **(a) $\boldsymbol{h(k) = 0}$**
>
> ✅: deterministic and in range.
>
> → useless: every key collides in slot 0, so `search` takes $\Theta(n)$
>
> - the 2024 student solution answers No for the speed, but speed decides "good", not "usable"
>
> **(b) $\boldsymbol{h(k) =}$ `random(0, N)` (where `random(0, N)` gives a uniformly generated random number from $\boldsymbol{0}$ to $\boldsymbol{N - 1}$).**
>
> ❌: not deterministic, so `search(k)` finds $k$ only with probability $\frac{1}{N}$.
>
> **(c) $\boldsymbol{h(k) = k \bmod N}$.**
>
> ✅, the division method: deterministic, $O(1)$, and it spreads $U$ almost evenly over the slots.
>
> **(d) $\boldsymbol{h(k) = k \bmod (N - 2)}$ (Assume $\boldsymbol{N \ge 3}$).**
>
> ✅, but slots $N - 2$ and $N - 1$ stay empty: a table of $N - 2$ slots.
>
> **(e) $\boldsymbol{h(k) = f(k)}$ (where $\boldsymbol{f(N)}$ is a deterministic function that runs in $\boldsymbol{\Theta(N^2)}$ time and returns a value from $\boldsymbol{0}$ to $\boldsymbol{N - 1}$).**
>
> ✅, but impractical: every operation costs $\Theta(N^2)$, more than scanning all $N$ slots.

## 3. Models of Randomness

### 3.1 Worst Case

- $N_i$: the number of keys of $U$ that $h$ sends to slot $i$
- **Claim**: if $N > m$, every $h$ has a slot with at least $\lceil \frac{N}{m} \rceil$ keys of $U$.

*Proof.*

$$
\begin{aligned}
\frac{1}{m}\sum_{i=0}^{m-1} N_i =\ & \frac{N}{m} && \text{(the slots share the } N \text{ keys)}\\
\implies\ & \max_{0 \le i \le m-1} N_i \ge \frac{N}{m} && \text{(the max is at least the mean)}\\
\implies\ & \max_{0 \le i \le m-1} N_i \ge \Big\lceil \frac{N}{m} \Big\rceil && (N_i \text{ an integer})
\end{aligned}
$$

- e.g. $N = 10^6$ and $m = 1000$: at least 1000 keys collide.
- ==**Hashing game**==: an adversary who knows a fixed $h$ picks $n$ keys of one slot, possible while $\lceil \frac{N}{m} \rceil \ge n$.

  → one chain: $\Theta(n)$ per search
- **Remedy**: draw $h$ uniformly from a large set $H$, independently of the keys.

  → the adversary knows $H$ but not $h$, so for any keys a bad $h$ is improbable

### 3.2 Model 1: Simple Uniform Hashing

- **$\boldsymbol{h}$ is fixed**, designed by us, and **the keys are chosen by nature**: each key is drawn uniformly from $U$, independently of the others.
- $h$ is good if a random key lands in each slot with probability $\frac{1}{m}$, the ==**simple uniform hashing assumption (SUHA)**==:

  $$
  \Pr_k[h(k) = i] = \frac{1}{m} \qquad \forall i \in \{0, \dots, m - 1\}
  $$

  → **each slot receives exactly $\boldsymbol{\frac{\lvert U \rvert}{m}}$ keys of $\boldsymbol{U}$**
- Theoretical construction, the last 2 bits of $k$:

  $$
  h(k) = k \bmod 2^2,\ k \in \{0, \dots, 2^{10} - 1\} \implies 2^8 \text{ keys per slot}
  $$

- Practical construction, the ==**multiplication method**==, which simulations suggest approximates SUHA:

  $$
  h(k) = \lfloor m(kA \bmod 1) \rfloor, \qquad m = 2^p, \qquad A = \frac{\sqrt{5} - 1}{2} \approx 0.618
  $$

### 3.3 Model 2: Universal Hashing

- **The keys are fixed**, even by an opponent, and **$\boldsymbol{h}$ is redrawn** before each experiment, uniformly from a set $H$ designed by us.
- $H$ is a ==**universal**== family if every pair of keys collides under at most a $\frac{1}{m}$ share of $H$:

  $$
  \lvert \{h \in H : h(k_1) = h(k_2)\} \rvert \le \frac{\lvert H \rvert}{m} \qquad \forall k_1 \ne k_2
  $$

  - with $h$ uniform on $H$, a probability is a share of $H$, so the condition reads

    $$
    \Pr_h[h(k_1) = h(k_2)] = \frac{\lvert \{h \in H : h(k_1) = h(k_2)\} \rvert}{\lvert H \rvert} \le \frac{1}{m}
    $$

- A ==**fully random**== $h$ is drawn uniformly from all $m^N$ functions $U \to \{0, \dots, m - 1\}$. Over the draw of $h$:
  - the slot $h(k)$ of each fixed key $k$ is equally likely to be any slot, while SUHA fixes $h$ and draws the key:

    $$
    \Pr_h[h(k) = i] = \frac{1}{m} \qquad \forall k \in U,\ i \in \{0, \dots, m - 1\}
    $$

  - the slots of two keys are independent:

    $$
    \Pr_h[h(k_2) = j \mid h(k_1) = i] = \Pr_h[h(k_2) = j] \qquad \forall k_1 \ne k_2
    $$

  - so two keys collide with probability exactly $\frac{1}{m}$:

    $$
    \Pr_h[h(k_1) = h(k_2)] = \sum_{i=0}^{m-1} \Pr_h[h(k_1) = i]\,\Pr_h[h(k_2) = i] = m \cdot \frac{1}{m^2} = \frac{1}{m}
    $$

- $m^N$ functions are too many to store: $2^{2^{64}}$ for 64-bit keys and 2 slots.
- A universal $H$ can be far smaller: it keeps **only the collision bound**, all that the expected search cost uses.
  - over the draw of $h$, a fixed key may never land in some slot, and the slots of two keys may be dependent

> [!NOTE]
>
> **Q. Suppose a "function" is just a table that gives each key a slot. With keys $\boldsymbol{a, b, c}$ and slots 0 and 1, here are all possibilities:** *(pre-lecture)*
>
> | $\boldsymbol{h}$ | $\boldsymbol{f_1}$ | $\boldsymbol{f_2}$ | $\boldsymbol{f_3}$ | $\boldsymbol{f_4}$ | $\boldsymbol{f_5}$ | $\boldsymbol{f_6}$ | $\boldsymbol{f_7}$ | $\boldsymbol{f_8}$ |
> |---|---|---|---|---|---|---|---|---|
> | $h(a)$ | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 |
> | $h(b)$ | 0 | 0 | 1 | 1 | 0 | 0 | 1 | 1 |
> | $h(c)$ | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 1 |
>
> **(a) How many functions are there?**
>
> Each of the 3 keys chooses one of the 2 slots:
>
> $$
> 2 \cdot 2 \cdot 2 = 8
> $$
>
> **(b) What fraction of the 8 functions have $\boldsymbol{h(a) = 0}$?**
>
> **4 of 8**, $f_1$ to $f_4$:
>
> $$
> \Pr_h[h(a) = 0] = \frac{4}{8} = \frac{1}{2}
> $$
>
> **(c) Among the four functions with $\boldsymbol{h(a) = 0}$ ($\boldsymbol{f_1}$ to $\boldsymbol{f_4}$), what fraction have $\boldsymbol{h(b) = 0}$?**
>
> **2 of 4**, $f_1$ and $f_2$:
>
> $$
> \Pr_h[h(b) = 0 \mid h(a) = 0] = \frac{2}{4} = \frac{1}{2}
> $$
>
> **(d) How many functions are there for 4 keys and 2 slots?**
>
> $$
> 2 \cdot 2 \cdot 2 \cdot 2 = 16
> $$

> [!NOTE]
>
> **Q. We can design universal hash function families $\boldsymbol{H}$ such that the collision for any 2 keys probability is $\boldsymbol{< \frac{1}{m}}$. For such a construction we use $\boldsymbol{U = \{1, 2, 3, 4\}}$ and $\boldsymbol{m = 2}$.**
>
> **Consider the three functions $\boldsymbol{h_1, h_2, h_3}$ defined below.**
>
> | key | 1 | 2 | 3 | 4 |
> |---|---|---|---|---|
> | $h_1$ | 1 | 1 | 2 | 2 |
> | $h_2$ | 1 | 2 | 1 | 2 |
> | $h_3$ | 1 | 2 | 2 | 1 |
>
> **$\boldsymbol{\mathcal{R} = \{1, 2\}}$: the range of the functions, the $\boldsymbol{m = 2}$ slots.** *(slide exercise, pre-lecture)*
>
> **(a) Define $\boldsymbol{\mathcal{H} = \{h_1, h_2, h_3\}}$. Collision Probability. Check that the collision probability is $\boldsymbol{\frac{1}{3} < \frac{1}{2}}$. So, this is a universal hash function family with collision probability $\boldsymbol{< \frac{1}{\lvert \mathcal{R} \rvert}}$.**
>
> | Function | Colliding pairs |
> |---|---|
> | $h_1$ | $\{1, 2\}$, $\{3, 4\}$ |
> | $h_2$ | $\{1, 3\}$, $\{2, 4\}$ |
> | $h_3$ | $\{1, 4\}$, $\{2, 3\}$ |
>
> Each of the 6 pairs collides under exactly 1 of the 3 functions:
>
> $$
> \Pr_h[\text{collision}] = \frac{1}{3} < \frac{1}{2} = \frac{1}{\lvert \mathcal{R} \rvert}
> $$
>
> **(b) Suppose we keep only $\boldsymbol{h_1}$ and $\boldsymbol{h_2}$. What is the worst collision probability over all pairs?**
>
> **$\boldsymbol{\frac{1}{2}}$**: $\{1, 2\}$, $\{3, 4\}$, $\{1, 3\}$, $\{2, 4\}$ each collide under 1 of the 2 functions, and $\{1, 4\}$, $\{2, 3\}$ under neither.


### 3.4 SUHA vs Universal vs Perfect Hashing

| | SUHA | Universal hashing | Perfect hashing |
|---|---|---|---|
| fixed | $h$ | the keys, even an adversary's | the keys, known first |
| random | the key, uniform on $U$ | $h$, uniform on $H$ | nothing at lookup time |
| condition | each slot: $\Pr_k[h(k) = i] = \frac{1}{m}$ | each pair: $\Pr_h[h(k_1) = h(k_2)] \le \frac{1}{m}$ | no two keys collide |
| slots | all equally likely | some may stay unused | at most one key each |
| assumes about the keys | uniformly random | nothing | known in advance |
| analysis | intuition | rigorous, with $H$ built provably | worst case |

- **Not equivalent**, in either direction:
  - a SUHA $h$ is fixed, so 2 keys of one slot collide every time, and an adversary names them
  - a universal $H$ may leave slots unused, which SUHA forbids

> [!NOTE]
>
> **Q. True or False. For each of the following questions, circle either T (True) or F (False). Add a simple 2-line explanation that justifies your answer.** *(2021 midterm)*
>
> **(c) Given a hash table of size $\boldsymbol{n}$ with $\boldsymbol{n}$ elements, using chaining, the minimum element can always be found in $\boldsymbol{O(1)}$ time.**
>
> ❌: a hash table keeps **no order**, so finding the minimum scans every slot and chain: $\Theta(n)$.
>
> **(g) Consider a family of hash functions consisting of the single hash function $\boldsymbol{h(k) = k - 99}$, $\boldsymbol{k = 0, 1, \dots, 99}$. Suppose that the set of keys $\boldsymbol{U = \{0, \dots, 10\}}$. Is this family of hash functions universal?**
>
> ✅: $h$ is one-to-one on $U$, so no pair collides:
>
> $$
> \lvert \{h' \in H : h'(k_1) = h'(k_2)\} \rvert = 0 \le \frac{\lvert H \rvert}{m} \qquad \forall k_1 \ne k_2
> $$
>
> **(h) Consider the hash function defined earlier, a hash table of size $\boldsymbol{m = 100}$, and keys from $\boldsymbol{U = \{0, \dots, 10\}}$. Does this hash function satisfy the simple uniform hashing assumption?**
>
> ❌: reading the slot $k - 99 < 0$ as $99 - k$, the 11 keys reach only 11 of the 100 slots:
>
> $$
> \Pr_k[\text{slot } i] = \begin{cases} \frac{1}{11} & i = 89, \dots, 99\\ 0 \ne \frac{1}{100} & i = 0, \dots, 88 \end{cases}
> $$

> [!NOTE]
>
> **Q. Take 2-bit keys $\boldsymbol{b_1 b_2}$ (00, 01, 10, 11) and 2 slots. Define two fixed functions: $\boldsymbol{h_1(k) = b_1}$ (the slot is the first bit) and $\boldsymbol{h_2(k) = b_2}$ (the slot is the second bit). Let $\boldsymbol{H = \{h_1, h_2\}}$ be the set containing them. After someone names two keys, we pick one function from $\boldsymbol{H}$ at random, each with probability $\boldsymbol{\frac{1}{2}}$.** *(pre-lecture)*
>
> | key | 00 | 01 | 10 | 11 |
> |---|---|---|---|---|
> | $h_1(k)$ | 0 | 0 | 1 | 1 |
> | $h_2(k)$ | 0 | 1 | 0 | 1 |
>
> **(a) For the keys 00 and 01, under how many of the two functions do they collide?**
>
> **1 of 2**, only $h_1$:
>
> $$
> h_1(00) = h_1(01) = 0 \qquad h_2(00) = 0 \ne 1 = h_2(01)
> $$
>
> **(b) Over the draw of $\boldsymbol{h}$ from $\boldsymbol{H}$, how often does key 00 land in slot 1?**
>
> **Never**: both functions send 00 to slot 0.
>
> $$
> \Pr_h[h(00) = 1] = \frac{0}{2} = 0
> $$
>
> **(c) Someone names the keys 00 and 01. How often do they collide under $\boldsymbol{h_1}$, and how often under $\boldsymbol{h_2}$?**
>
> **Always** under $h_1$, **never** under $h_2$: a fixed function gives the same slots every time.

## 4. Balls into Bins

- Under SUHA, the $n$ keys are drawn uniformly and independently from $U$, which $h$ spreads evenly.

  → hashing them = throwing $n$ balls into $m$ bins
- $x_i$: the number of keys in slot $i$

  $$
  \begin{aligned}
  \sum_{i=0}^{m-1} x_i = n \implies\ & \sum_{i=0}^{m-1} E[x_i] = n && \text{(linearity)}\\
  \implies\ & E[x_i] = \frac{n}{m} = \alpha && \text{(symmetry)}
  \end{aligned}
  $$

- $Y$: the number of empty slots, a sum of indicators:

  $$
  Y = \sum_{i=0}^{m-1} y_i, \qquad y_i = \mathbf 1\{\text{slot } i \text{ stays empty}\}
  $$

  $$
  \begin{aligned}
  E[y_i] =\ & \Big(1 - \frac{1}{m}\Big)^n && (n \text{ independent misses})\\
  \implies E[Y] =\ & m\Big(1 - \frac{1}{m}\Big)^n \approx me^{-n/m} && \text{(linearity)}
  \end{aligned}
  $$

- With $n = m$, **about 37% of the slots stay empty**:

  $$
  \frac{E[Y]}{m} = \Big(1 - \frac{1}{m}\Big)^m \approx \frac{1}{e} \approx 0.37
  $$

> [!NOTE]
>
> **Q. (a) Consider a hash table of size $\boldsymbol{m = \sqrt{n}}$. Then under the uniform hashing assumption, as $\boldsymbol{n \to \infty}$, the number of empty slots tends to (i) a constant, (ii) zero, or (iii) infinity? Why?** *(HW5, 2024 HW5)*
>
> **(ii) zero**, reading the assumption as SUHA (balls into bins):
>
> $$
> \begin{aligned}
> E[Y] &= \sqrt{n}\,\Big(1 - \frac{1}{\sqrt{n}}\Big)^n \le \sqrt{n}\,e^{-\sqrt{n}} \to 0 && (1 - x \le e^{-x})\\
> \Pr[Y \ge 1] &\le E[Y] \to 0 && (Y \text{ a nonnegative integer})
> \end{aligned}
> $$
>
> **(b) If $\boldsymbol{m = cn}$, $\boldsymbol{c > 0}$, then as $\boldsymbol{n \to \infty}$, the number of empty slots tends to (i) a constant, (ii) zero, or (iii) infinity? Why?**
>
> **(iii) infinity**:
>
> $$
> E[Y] = cn\,\Big[\Big(1 - \frac{1}{cn}\Big)^{cn}\Big]^{1/c} \approx cn\,e^{-1/c} \to \infty
> $$
>
> **(c) If $\boldsymbol{m = n^a}$, $\boldsymbol{a > 1}$, then as $\boldsymbol{n \to \infty}$, the number of empty slots tends to (i) a constant, (ii) zero, or (iii) infinity? Why?**
>
> **(iii) infinity**:
>
> $$
> Y \ge n^a - n \to \infty \qquad (n \text{ keys fill at most } n \text{ slots})
> $$

## 5. Search Time with Chaining

- `search(k)` computes $h(k)$ in $O(1)$, then scans the chain of slot $h(k)$, so **its average cost is at most the expected length of that chain**, with $S$ the $n$ stored keys:
  - $t$: the number of keys in slot $h(k)$
  - $s$: the number of keys other than $k$ there

  $$
  \text{keys checked} \begin{cases} = t & k \notin S\\ \le 1 + s & k \in S \end{cases}
  $$

- Each stored key $k' \ne k$ lands in slot $h(k)$ with probability:

  $$
  \Pr[h(k') = h(k)] \begin{cases} = \frac{1}{m} & \text{SUHA: } k' \text{ random}\\ \le \frac{1}{m} & \text{universal } H\text{: } h \text{ random} \end{cases}
  $$

- So, with $=$ under SUHA and $\le$ under universal hashing:

  $$
  \begin{aligned}
  E[t] &= \sum_{k' \in S} \Pr[h(k') = h(k)] = \frac{n}{m} && (k \notin S)\\
  E[1 + s] &= 1 + \sum_{k' \in S - \{k\}} \Pr[h(k') = h(k)] = 1 + \frac{n - 1}{m} && (k \in S)
  \end{aligned}
  $$

  → `search(k)` takes **$\boldsymbol{\Theta(1 + \alpha)}$ under SUHA**, $O(1 + \alpha)$ under universal hashing, so **$\boldsymbol{O(1)}$ if $\boldsymbol{n = cm}$**

## 6. Open Addressing

### 6.1 Probing

- ==**Open addressing**== keeps all keys in the table, which can fill up, so it needs **$\boldsymbol{\alpha < 1}$**.
  - no pointers: a search examines only table slots
- ==**Probing**==: follow a sequence of slots up to the first empty one, ideally a different, random-looking sequence per key:

  $$
  h: U \times \{0, \dots, m - 1\} \to \{0, \dots, m - 1\}
  $$

  - e.g. key 5 probes $67, 1003, 21, \dots, 206$: a permutation of the $m$ slots
- ==**Uniform hashing**==, the ideal: each key's sequence is a uniformly random one of the $m!$ permutations.

```python
DELETED = object()                      # marks a deleted key

def insert(t, k):                       # t: m slots, None = empty
    for i in range(len(t)):
        j = h(k, i)
        if t[j] is None or t[j] is DELETED:
            t[j] = k
            return j
    raise OverflowError("hash table overflow")

def search(t, k):
    for i in range(len(t)):
        j = h(k, i)
        if t[j] is None:                # k would have been put here
            return None
        if t[j] == k:
            return j
    return None
```

- `delete(k)` marks its slot `DELETED`, **never empty**.
  - an empty slot would stop a later `search` before the keys that probed past it

### 6.2 Linear, Quadratic, Double Hashing

- Three probe sequences, with ordinary hash functions $h'$, $h_1$, $h_2$:

  $$
  \begin{aligned}
  \text{linear: } & h(k, i) = (h'(k) + i) \bmod m\\
  \text{quadratic: } & h(k, i) = (h'(k) + c_1 i + c_2 i^2) \bmod m\\
  \text{double: } & h(k, i) = (h_1(k) + i\,h_2(k)) \bmod m
  \end{aligned}
  $$

- ==**Linear probing**== suffers ==**primary clustering**==: a key that hashes into a run of full slots lands at its end, so **runs grow**.
- Example: $m = 11$, $h'(k) = k \bmod 11$, insert 28, 47, 20, 36, 43, 23, 25, 54.

| $\boldsymbol{k}$ | 28 | 47 | 20 | 36 | 43 | 23 | 25 | 54 |
|---|---|---|---|---|---|---|---|---|
| probes | 6 | 3 | 9 | 3, 4 | 10 | 1 | 3, 4, 5 | 10, 0 |

```text
slot   0   1   2   3   4   5   6   7   8   9  10
key   54  23   ·  47  36  25  28   ·   ·  20  43
```

Slots 3–6 form one run: any key hashing to 3, 4, 5 or 6 now lands at 7.

- ==**Quadratic probing**== suffers ==**secondary clustering**==: keys with the same $h'(k)$ follow the same sequence.
  - it **may miss free slots**: with $m = 7$, $h'(k) = 6$, $c_1 = 0$, $c_2 = 1$, slots 2, 4, 5 are never probed

    $$
    (6 + i^2) \bmod 7 = 6, 0, 3, 1, 1, 3, 0 \qquad (i = 0, \dots, 6)
    $$

- Example: $m = 7$, $h'(k) = k \bmod 7$, $c_1 = 0$, $c_2 = 1$, insert 76, 40, 48, 5, 55.

| $\boldsymbol{k}$ | 76 | 40 | 48 | 5 | 55 |
|---|---|---|---|---|---|
| probes | 6 | 5 | 6, 0 | 5, 6, 2 | 6, 0, 3 |

```text
slot   0   1   2   3   4   5   6
key   48   ·   5  55   ·  40  76
```

- ==**Double hashing**== needs $h_2(k)$ nonzero and coprime to $m$, so that the probes cover every slot.

> [!NOTE]
>
> **Q. Consider the hash table in the picture with some keys already inserted.** *(Hashing III tutorial)*
>
> ```text
> slot   0   1   2   3   4   5   6   7   8   9  10  11  12      m = 13
> key    ·  79   ·   ·  69  98   ·  72   ·   ·   ·  50   ·
> ```
>
> **A. Linear probing $\boldsymbol{h(k, i) = (h'(k) + i) \bmod m}$**
>
> **Where will you insert $\boldsymbol{k = 17}$ when $\boldsymbol{h'(k) = k \bmod 13}$?**
>
> 1. location 2
> 2. **location 6**
> 3. location 10
>
> $$
> h(17, i) = (4 + i) \bmod 13 = 4\ (69),\ 5\ (98),\ \boldsymbol{6}\ (\text{empty})
> $$
>
> **B. Quadratic probing $\boldsymbol{h(k, i) = (h'(k) + c_1 i + c_2 i^2) \bmod m}$**
>
> **Where will you insert $\boldsymbol{k = 17}$ when $\boldsymbol{h'(k) = k \bmod 13}$, $\boldsymbol{c_1 = 2}$, $\boldsymbol{c_2 = 1}$?**
>
> 1. location 2
> 2. location 6
> 3. **location 12**
>
> $$
> h(17, i) = (4 + 2i + i^2) \bmod 13 = 4\ (69),\ 7\ (72),\ \boldsymbol{12}\ (\text{empty})
> $$
>
> **C. Double hashing $\boldsymbol{h(k, i) = (h_1(k) + i \, h_2(k)) \bmod m}$**
>
> **Where will you insert $\boldsymbol{k = 14}$ when $\boldsymbol{h_1(k) = k \bmod 13}$, $\boldsymbol{h_2(k) = 1 + (k \bmod 11)}$?**
>
> 1. location 2
> 2. **location 9**
> 3. location 10
>
> $$
> \begin{aligned}
> h_1(14) = 1,\ h_2(14) = 4 \implies\ & h(14, i) = (1 + 4i) \bmod 13\\
> =\ & 1\ (79),\ 5\ (98),\ \boldsymbol{9}\ (\text{empty})
> \end{aligned}
> $$

### 6.3 Expected Number of Probes

- Uniform hashing, $\alpha = \frac{n}{m} < 1$: an unsuccessful `search(k)` probes full slots until the first empty one, so it probes a given full slot iff that slot comes first among itself and the $m - n$ empty slots:

  $$
  \begin{aligned}
  & \Pr[\text{a given full slot is probed}] = \frac{1}{m - n + 1} && \text{(symmetry)}\\
  \implies\ & E[\text{probes}] = 1 + \frac{n}{m - n + 1} = \frac{m + 1}{m - n + 1} && \text{(linearity, +1 empty slot)}
  \end{aligned}
  $$

- From $m - n < m - n + 1 \le 2(m - n)$:

  $$
  \frac{1}{2(1 - \alpha)} \le 1 + \frac{n}{2(m - n)} \le E[\text{probes}] < 1 + \frac{n}{m - n} = \frac{1}{1 - \alpha}
  $$

  → **$\boldsymbol{\Theta(\frac{1}{1 - \alpha})}$ probes**, which explodes as $\alpha \to 1$

> [!NOTE]
>
> **Q. Assume uniform hashing with load factor $\boldsymbol{\alpha = \frac{n}{m}}$. An unsuccessful $\boldsymbol{\textbf{search}(k)}$ keeps checking the slots $\boldsymbol{h(k, i)}$, $\boldsymbol{i = 0, 1, \dots}$, until it finds an empty slot: at most $\boldsymbol{\frac{1}{1 - \alpha}}$ attempts on average.**
>
> **Average time for $\boldsymbol{\textbf{insert}(k)}$?** *(Hashing III tutorial)*
>
> **$\boldsymbol{\le \frac{1}{1 - \alpha}}$ probes**: `insert(k)` probes exactly like an unsuccessful `search(k)` and writes $k$ into the first empty slot.

### 6.4 Cuckoo Hashing

- ==**Cuckoo hashing**== uses 2 hash functions, $h_1(k) \ne h_2(k)$: **key $\boldsymbol{k}$ sits in $\boldsymbol{T[h_1(k)]}$ or in $\boldsymbol{T[h_2(k)]}$**.
- **Lookup**: at most 2 slots, **$\boldsymbol{O(1)}$** even in the worst case.
- **Insert**: a free slot of $k$'s own, else bump the key in $T[h_1(k)]$ to its other slot, and so on.

```python
def lookup(t, k):                       # at most 2 probes, even in the worst case
    return t[h1(k)] == k or t[h2(k)] == k

def insert(t, k, max_loop=20):
    for j in (h1(k), h2(k)):
        if t[j] is None:                # a free slot of its own
            t[j] = k
            return
    j = h1(k)
    for _ in range(max_loop):
        k, t[j] = t[j], k               # store k, pick up the key that was there
        if k is None:
            return
        j = h2(k) if j == h1(k) else h1(k)   # the bumped key goes to its other slot
    rehash(t, k)                        # a loop: new hash functions or a doubled table
```

- Insertion takes **constant time on average**, and succeeds with high probability while **$\boldsymbol{\alpha < \frac{1}{2}}$**.

Example, `insert(X)`:

| key | A | B | C | H | P | W | X |
|---|---|---|---|---|---|---|---|
| $h_1$ | 0 | 3 | 1 | 4 | 5 | 7 | 0 |
| $h_2$ | 3 | 8 | 2 | 7 | 8 | 4 | 4 |

```text
slot      0   1   2   3   4   5   6   7   8   9
before    A   C   ·   B   H   P   ·   W   ·   ·
after X   X   C   ·   A   H   P   ·   W   B   ·
```

1. slots 0 (A) and 4 (H) are full, so X takes slot 0 and bumps A
2. A moves to its other slot 3 and bumps B
3. B moves to its other slot 8, which is empty

- H (slots 4, 7) and W (slots 7, 4) fill both slots they can use: a third key with slots 4 and 7 bumps them forever → rehash.

### 6.5 Open Addressing vs Chaining

> [!NOTE]
>
> **Q. Comparing open addressing to traditional chaining implementations, are the following statements true under the same loading factor? Indicate the reason.** *(HW5, 2024 HW5)*
>
> **(a) In open addressing it takes on the average less time to do an unsuccessful search.**
>
> ❌: open addressing probes more once $n \ge 2$:
>
> $$
> \underbrace{1 + \frac{n}{m - n + 1}}_{\text{open addressing}} > \underbrace{1 + \frac{n}{m}}_{\text{chaining}} = 1 + \alpha \qquad (m - n + 1 < m)
> $$
>
> **(b) In open addressing insertions and deletions are faster.**
>
> ❌:
>
> - `insert`: chaining $O(1)$, open addressing up to $\frac{1}{1 - \alpha}$ probes on average
> - `delete`: both $O(1)$ once $k$ is found, but a `DELETED` mark slows later searches through its slot
>
> **(c) In open addressing we save storage space since we don't need pointers, so we can, for the same storage cost, build larger hash tables.**
>
> ✅: no pointers, so the same memory holds more slots, a lower $\alpha$ and fewer probes.
>
> **(d) Collisions (i.e., that when we insert a key we don't find an empty slot) are equally probable (under same loading factor, assuming the uniform hashing assumption)**
>
> ❌: open addressing collides more.
>
> - open addressing: the first probe hits one of the $n$ full slots, probability exactly $\alpha$
> - chaining, by Bernoulli's $(1 - x)^n > 1 - nx$ for $n \ge 2$:
>
> $$
> \begin{aligned}
> \Pr[\text{the new key's slot is nonempty}] &= 1 - \Big(1 - \frac{1}{m}\Big)^n\\
> &< 1 - \Big(1 - \frac{n}{m}\Big) = \alpha
> \end{aligned}
> $$

> [!NOTE]
>
> **Q. Collision Resolution Assume simple uniform hashing in the entire problem.** *(HW5, 2024 HW5)*
>
> **(a) Consider a hash table with $\boldsymbol{m}$ slots that uses chaining for collision resolution. The table is initially empty. What is the probability that, after 4 keys are inserted, there is a chain of size exactly 3?**
>
> $$
> \Pr = \underbrace{\binom{4}{3}}_{\text{which 3 keys}} \cdot \underbrace{m}_{\text{their slot}} \cdot \underbrace{\frac{1}{m^3}}_{\text{all 3 there}} \cdot \underbrace{\frac{m - 1}{m}}_{\text{the 4th elsewhere}} = \frac{4(m - 1)}{m^3}
> $$
>
> The cases are disjoint: 4 keys cannot form two chains of exactly 3.
>
> **(b) Consider a hash table with $\boldsymbol{m}$ slots that uses open addressing with linear probing. The table is initially empty. A key $\boldsymbol{k_1}$ is inserted into the table, followed by key $\boldsymbol{k_2}$, and then key $\boldsymbol{k_3}$. What is the probability that the total number of probes while inserting these keys is at least 4?**
>
> The total is 3 only if $k_2$ misses $k_1$'s slot and $k_3$ misses both full slots:
>
> $$
> \Pr[\ge 4] = 1 - \frac{m - 1}{m} \cdot \frac{m - 2}{m} = \frac{3m - 2}{m^2}
> $$
>
> **(c) Suppose you have a hash table where the load-factor $\boldsymbol{a}$ is related to the number $\boldsymbol{n}$ of elements in the table by the following formula: $\boldsymbol{a = 1 - \frac{1}{\sqrt{n}}}$. If you resolve collisions by open addressing, what is the expected time for an unsuccessful search in terms of $\boldsymbol{n}$?**
>
> **$\boldsymbol{\Theta(\sqrt{n})}$**, reading the assumption as uniform hashing, with $m = \frac{n}{a}$ and $n(1 - a) = \sqrt{n}$:
>
> $$
> E[\text{probes}] = \frac{m + 1}{m - n + 1} = \frac{n + a}{n(1 - a) + a} = \frac{n + a}{\sqrt{n} + a} = \Theta(\sqrt{n})
> $$
