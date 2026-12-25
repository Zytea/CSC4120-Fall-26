# Lec 4.2: van Emde Boas Trees

## Exam Facts

- ==**vEB tree**==: a set $S$ of $n$ elements of $U = \{0, 1, \ldots, u - 1\}$
  - **`insert`, `delete`, `find`, `predecessor`, `successor` in $\boldsymbol{O(\log\log u)}$**, `min`, `max` in $O(1)$
  - `predecessor(x)` $= \max\{y \in S : y < x\}$, `successor(x)` $= \min\{y \in S : y > x\}$
    - balanced BST (AVL): $O(\log n)$
    - a hash table has no fast `successor`
  - $u = n^{O(1)}$ or $u = n^{\log^{O(1)} n}$ → **$\boldsymbol{O(\log\log n)}$**
  - routing: a packet to $x$ takes the port of the largest stored range start $\le x$ = `predecessor(x + 1)`
- **Where $\boldsymbol{\log\log u}$ comes from**: **one** problem of size $\sqrt u$ + $O(1)$ work:

  $$
  T(u) = T(\sqrt u) + O(1) = O(\log\log u)
  $$

  - $u = 2^k$ has $k = \log u$ bits, halved at each level → $\log k = \log\log u$ levels ($u = 2^{32}$: 5)
  - more calls cost more, $\log_2 3 \approx 1.585$ → **reduce to one recursion**:

    $$
    aT(\sqrt u) + O(1) = \begin{cases}\Theta(\log\log u) & a = 1\\ \Theta(\log u) & a = 2\\ \Theta(\log^{\log_2 3} u) & a = 3\end{cases}
    $$

- **Improvements**, step by step, the last one adding `delete` in $O(\log\log u)$:

| Step | `insert` | `successor` |
|---|---|---|
| 1) bit vector | $O(1)$ | $O(u)$ |
| 2) $\sqrt u$ clusters + summary bit vector | $O(1)$ | $O(\sqrt u)$ |
| 3) recurse | $O(\log u)$ | $O(\log^{\log_2 3} u)$ |
| 4) `min`, `max` in every structure | $O(\log u)$ | $O(\log\log u)$ |
| 5) `min` not stored recursively | $O(\log\log u)$ | $O(\log\log u)$ |

- ==**vEB($\boldsymbol{u}$)**==: header ($u$, `min`, `max`) + `summary` + `cluster[i]`, $0 \le i < \sqrt u$: **$\boldsymbol{\sqrt u + 1}$ vEB($\boldsymbol{\sqrt u}$)s**
  
  - vEB(2): header only
  - $x=i\sqrt u+j \to (i, j)$, e.g. $9 = 10\,|\,01 \to (2, 1)$:
    - `high(x)` $= \lfloor \frac{x}{\sqrt u} \rfloor$ = the top half of the bits
    - `low(x)` $= x \bmod \sqrt u$ = the bottom half
    - `index(i, j)` $= i\sqrt u + j$
  - **`V.min` is stored only in the header, at every level**:
    - no cluster holds it
    - the **summary sees only the deep part** (the clusters)
  - `V.max` is also in its cluster unless `max = min`
  - space **$\boldsymbol{\Theta(u)}$**: $u - 1$ vEB(2)s
  - **$\boldsymbol{\Omega(\log\log u)}$ is a lower bound** even for `successor` alone, with no `insert` or `delete`
    - for space $O(n\log^{O(1)} n)$ and $u = n^{\log^{O(1)} n}$
- **Operations**, one deep call per level:
  - `insert(x)`, after swapping $x$ with `min` if $x <$ `min`, $h = \operatorname{high}(x)$, $\ell = \operatorname{low}(x)$:

    $$
    \operatorname{insert}(x) = \begin{cases} \text{min} = \text{max} = x,\ O(1) & V \text{ empty}\\ \operatorname{insert}(\text{summary}, h), \text{ then } O(1) \text{ into cluster}[h] & \text{cluster}[h] \text{ empty}\\ \operatorname{insert}(\text{cluster}[h], \ell) & \text{otherwise} \end{cases}
    $$

  - `successor`, `predecessor`, $h = \operatorname{high}(x)$, $\ell = \operatorname{low}(x)$:

    $$
    \operatorname{succ}(x) = \begin{cases} \text{min} & x < \text{min}\\ \operatorname{index}\big(h, \operatorname{succ}(\text{cluster}[h], \ell)\big) & \ell < \text{cluster}[h].\text{max}\\ \operatorname{index}(i, \text{cluster}[i].\text{min}) & i = \operatorname{succ}(\text{summary}, h) \ne \text{None}\\ \text{None} & \text{otherwise} \end{cases}
    $$

    $$
    \operatorname{pred}(x) = \begin{cases} \text{max} & x > \text{max}\\ \operatorname{index}\big(h, \operatorname{pred}(\text{cluster}[h], \ell)\big) & \ell > \text{cluster}[h].\text{min}\\ \operatorname{index}(i, \text{cluster}[i].\text{max}) & i = \operatorname{pred}(\text{summary}, h) \ne \text{None}\\ \text{min} & \text{no such } i,\ \text{min} < x\\ \text{None} & \text{otherwise} \end{cases}
    $$

    - the predecessor's extra case is `min`, which no cluster holds

  - `delete(x)`, where $x =$ `min` $\ne$ `max` is first replaced by the deep part's min, which becomes `min`:
    $$
    \begin{gathered}
    \operatorname{delete}(x) = \begin{cases} \text{min} = \text{max} = \text{None},\ O(1) & V = \{x\}\\ O(1) \text{ from cluster}[h], \text{ then } \operatorname{delete}(\text{summary}, h) & \text{cluster}[h] = \{\ell\}\\ \operatorname{delete}(\text{cluster}[h], \ell) & \text{otherwise} \end{cases}\\
    x = \text{max} \;\Rightarrow\; \text{max} = \begin{cases} \text{the max of the last nonempty cluster} & \text{summary nonempty}\\ \text{min} & \text{otherwise} \end{cases}
    \end{gathered}
    $$
  
- **Drawing a state**:
  1. header $\min S$, $\max S$
  2. split $S \setminus \{\min S\}$ by `high` into the clusters
  3. summary = the nonempty clusters
  4. repeat inside every vEB(4)

  → a cluster is **empty although its range meets $\boldsymbol{S}$** when it held only `V.min`

| Question | Method |
|---|---|
| $T(u)$ of a recursion on $\sqrt u$ | $S(k) = T(2^k)$, $k = \log u$: $S(k) = aS(\frac k2) + O(1)$<br>→ $T(u) = \begin{cases}\Theta(\log\log u) & a = 1\\ \Theta(\log u) & a = 2\\ \Theta(\log^{\log_2 3} u) & a = 3\end{cases}$ |
| routing: which exit for address $x$? | the largest stored start $\le x$ = `predecessor(x + 1)`: $O(\log\log u)$ |
| $(i, j)$ of $x$ | the top and the bottom half of the bits: $14 = 11\,\vert\,10$ → $(3, 2)$<br>$x = i\sqrt u + j$ |
| successor or predecessor of $x$ | `min` first if $x <$ `min`<br>then, with $h = \operatorname{high}(x)$, $\ell = \operatorname{low}(x)$:<br>$\begin{cases}\operatorname{succ}(\text{cluster}[h], \ell) & \ell < \text{cluster}[h].\text{max}\\ \operatorname{succ}(\text{summary}, h)\text{, then that cluster's min} & \text{otherwise}\end{cases}$<br>`pred` mirrored, with `min` as its last case<br>one deep call, $O(\log\log u)$ |
| trace `insert(x)` | swap $x$ with `min` if smaller<br>then, with $h = \operatorname{high}(x)$, $\ell = \operatorname{low}(x)$:<br>$\begin{cases}\operatorname{insert}(\text{summary}, h)\text{, then } O(1) \text{ into cluster}[h] & \text{cluster}[h] \text{ empty}\\ \operatorname{insert}(\text{cluster}[h], \ell) & \text{otherwise}\end{cases}$<br>one deep call, $O(\log\log u)$ |
| trace `delete(x)` | $x$ = `min` → the deep part's min moves up and is deleted instead<br>then, with $h = \operatorname{high}(x)$, $\ell = \operatorname{low}(x)$:<br>$\begin{cases}O(1) \text{ from cluster}[h]\text{, then } \operatorname{delete}(\text{summary}, h) & \text{cluster}[h] = \{\ell\}\\ \operatorname{delete}(\text{cluster}[h], \ell) & \text{otherwise}\end{cases}$<br>then fix `max`<br>one deep call, $O(\log\log u)$ |
| draw the vEB(16) storing $S$ | header $\min S$, $\max S$<br>then $S \setminus \{\min S\}$ by `high` into the clusters<br>summary = the nonempty clusters<br>repeat inside each vEB(4) |
| space | $N(u) = (\sqrt u + 1)N(\sqrt u)$ → $u - 1$ vEB(2)s: $\Theta(u)$ |

## 1. The Problem

- ==**Problem**==: maintain a set $S$ of $n$ elements of the universe $U = \{0, 1, \ldots, u - 1\}$ under:
  - `insert(x)`, `delete(x)`
  - ==**`predecessor(x)`**== $= \max\{y \in S : y < x\}$
  - ==**`successor(x)`**== $= \min\{y \in S : y > x\}$

```text
          4  5                     11        14
──────────●──●──────────○──────────●─────────●───────────►
                        7 ────────►
```

$S = \{4, 5, 11, 14\}$: `predecessor(7)` $= 5$ and `successor(7)` $= 11$, though $7 \notin S$.

- Goal: **$\boldsymbol{O(\log\log u)}$ per operation**, by divide and conquer on the universe:

| Operation | Balanced BST (AVL) | Hash table | vEB tree |
|---|---|---|---|
| `insert(x)`, `delete(x)` | $O(\log n)$ | $O(1)$ expected | $O(\log\log u)$ |
| `find(x)` | $O(\log n)$ | $O(1)$ expected | $O(\log\log u)$ |
| `min()`, `max()` | $O(\log n)$ | $O(n)$ | $O(1)$ |
| `extract_min()` | $O(\log n)$ | $O(n)$ | $O(\log\log u)$ |
| `predecessor(x)`, `successor(x)` | $O(\log n)$ | $O(n)$: keys in no order | $O(\log\log u)$ |
| space | $\Theta(n)$ | $\Theta(n)$ | $\Theta(u)$ |

- ➕
  - **exponentially faster** than balanced search trees: $\log n = 2^{\log\log n}$
  - **more interesting queries** than hash tables: `predecessor`, `successor`
- ➖
  - keys must be integers from a **bounded universe** $\{0, \ldots, u - 1\}$
  - space $\Theta(u)$, even when $n \ll u$
- If $u = n^{O(1)}$, or even $u = n^{\log^{O(1)} n}$: **$\boldsymbol{O(\log\log n)}$ per operation**:

  $$
  \begin{aligned}
  u = n^{(\log n)^c} \implies\ & \log u = (\log n)^{c+1}\\
  \implies\ & \log\log u = (c + 1)\log\log n
  \end{aligned}
  $$

### 1.1 Application: Routing Tables

- An IPv4 address is a 32-bit number, so $u = 2^{32}$: $172.16.254.1 \to 172 \cdot 256^3 + 16 \cdot 256^2 + 254 \cdot 256 + 1 = 2886794753$.
- A ==**routing table**== maps ranges of addresses to output ports.
  - it **stores only the first address of each range**, with its port
- A packet to $x$ takes the port of the **largest stored start $\boldsymbol{\le x}$** = `predecessor(x + 1)`.
- Route changes are `insert` and `delete`.

> [!NOTE]
>
> **Q. 16 addresses (0–15), 3 exits, 4 blocks. Stored: 0 → exit 1, 5 → exit 2, 9 → exit 3, 12 → exit 1. A packet arrives for address 7. Which exit does it take, and which stored number told you?** *(pre-lecture)*
>
> **Exit 2**, told by the start **5**: the largest stored start $\le 7$ = `predecessor(8)`.

## 2. Where $O(\log\log u)$ Comes From

- Reduce a problem of size $u$ to **one** problem of size $\sqrt u$, plus $O(1)$ work:

$$
T(u) = T(\sqrt u) + O(1) = O(\log\log u)
$$

- For numbers below $u$ we need ==**$\boldsymbol{k = \log u}$**== bits, and $\sqrt u = 2^{k/2}$ needs $\frac{k}{2}$: a "binary search" on the bits.
- Change of variables $u = 2^k$, $S(k) = T(2^k)$: $k$ halves, $\log k$ times until $k = 1$ ($u = 2$):

$$
\begin{aligned}
S(k) =\ & S(\frac{k}{2}) + O(1)\\
=\ & \Theta(\log k) && \text{(master theorem, case 2)}\\
=\ & \Theta(\log\log u)
\end{aligned}
$$

> [!NOTE]
>
> **Q. For $\boldsymbol{u = 2^{32}}$ (32-bit numbers), how many levels of recursion until the problem has only 1 bit left?** *(pre-lecture)*
>
> **5**: $32 \to 16 \to 8 \to 4 \to 2 \to 1$ bits, $\log_2 32 = \log\log 2^{32}$ levels.

## 3. From a Bit Vector to the vEB Structure

### 3.1 Bit Vector

- ==**Bit vector**==: $V[x] = 1$ iff $x \in S$, $u$ bits.
  - `insert`, `delete`: set or clear one bit: **$\boldsymbol{O(1)}$**
  - `predecessor`, `successor`: scan to the previous or next 1: **$\boldsymbol{O(u)}$**

```text
x    0  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15
V    0  1  0  0  0  0  0  0  0  1  1  0  0  0  0  1      S = {1, 9, 10, 15}
```

> [!NOTE]
>
> **Q. Find Successor(2) using this array. How many slots did you have to check — and in the worst case, how many might you check for an array with $\boldsymbol{u}$ slots?** *(pre-lecture)*
>
> **9**, after the 7 slots 3, …, 9 → **$\boldsymbol{O(u)}$** in the worst case, a long run of zeros.

### 3.2 Clusters and `V.summary`

- Split the universe into $\sqrt u$ ==**clusters**== of size $\sqrt u$: `V.cluster[i]` covers $i\sqrt u, \ldots, (i + 1)\sqrt u - 1$.
- ==**`V.summary`**==: a bit vector of size $\sqrt u$, `V.summary[i]` $= 1$ iff `V.cluster[i]` is **nonempty**.

```text
x          0  1  2  3 │  4  5  6  7 │  8  9 10 11 │ 12 13 14 15
V          0  1  0  0 │  0  0  0  0 │  0  1  1  0 │  0  0  0  1
          cluster[0]  │ cluster[1]  │ cluster[2]  │ cluster[3]
summary       1       │     0       │     1       │     1
```

- `insert(x)`: set $x$'s bit and its cluster's summary bit: **$\boldsymbol{O(1)}$**.

> [!NOTE]
>
> **Q. We now do Insert(5). What changes in the picture?** *(pre-lecture)*
>
> $5 = 01\,|\,01$ → cluster 1, position 1:
>
> 1. cluster 1: $0000 \to 0100$
> 2. the summary: cluster 1 was empty, so bit 1 is set: $1011 \to 1111$

- `successor(x)`, **$\boldsymbol{O(\sqrt u)}$**:
  1. look after $x$ inside its own cluster: $O(\sqrt u)$
  2. if nothing there, the next 1 of the summary is the next nonempty cluster $i$: $O(\sqrt u)$
  3. the first 1 of `cluster[i]`: $O(\sqrt u)$

> [!NOTE]
>
> **Q. Using the clusters and the summary, find Successor(2). Which small arrays do you look at, and in what order?** *(pre-lecture)*
>
> **9**, after three looks into arrays of size $\sqrt u$:
>
> 1. $x$'s own cluster: $2 = (0, 2)$, nothing after position 2 in cluster 0
> 2. the summary: the next nonempty cluster after 0 is **2**, so cluster 1 is never scanned
> 3. that cluster: its first 1 is at position 1 → $4 \cdot 2 + 1 = 9$

- **`V.summary`, like every `V.cluster[i]`, is a same type data structure of size $\boldsymbol{\sqrt u}$**

  → recurse, and **maintain both** (data + summary)

### 3.3 The vEB Template

- ==**vEB($\boldsymbol{u}$)**==: for each cluster we keep a "template" with information **about** the cluster:
  - for $u$ with $\sqrt u$ an integer at every level: $u = 2, 4, 16, 256, 2^{16}, 2^{32}$
  - header: $u$, `min`, `max` (the smallest and largest element held), **initially `min = max = None`**
  - `summary`: a vEB($\sqrt u$) holding the numbers of the nonempty clusters
  - `cluster[i]`, $0 \le i < \sqrt u$: a vEB($\sqrt u$) each

  → **$\boldsymbol{\sqrt u + 1}$ substructures of size $\boldsymbol{\sqrt u}$, one of them the summary**
- ==**vEB(2)**==, the base case: **header only**, since `min`, `max` describe every subset of $\{0, 1\}$:

| Subset | $\boldsymbol{\varnothing}$ | $\boldsymbol{\{0\}}$ | $\boldsymbol{\{1\}}$ | $\boldsymbol{\{0, 1\}}$ |
|---|---|---|---|---|
| `min`, `max` | None, None | 0, 0 | 1, 1 | 0, 1 |

```text
vEB(16)                      header: u = 16, min, max
├─ summary        vEB(4)     header: u = 4, min, max
│  ├─ summary        vEB(2)  header only: u = 2, min, max
│  ├─ cluster[0]     vEB(2)
│  └─ cluster[1]     vEB(2)
└─ cluster[0..3]  4 vEB(4)s, each built like the summary
```

A vEB(16) holds 5 vEB(4)s and 15 vEB(2)s.

> Any other $u$: $\lceil\sqrt u\rceil$ clusters of size $\lceil\sqrt u\rceil$, enough since $\lceil\sqrt u\rceil^2 \ge u$.

### 3.4 high, low, index

- **Moving from a cluster to its sub-clusters**: $x \to (i, j)$, ==$0 \le i, j < \sqrt u$==, with $x = i\sqrt u + j$ and $V[x]$ = `V.cluster[i][j]`:
  - ==**`high(x)`**== $= \lfloor \frac{x}{\sqrt u} \rfloor = i$: its cluster
  - ==**`low(x)`**== $= x \bmod \sqrt u = j$: its position in that cluster
  - ==**`index(i, j)`**== $= i\sqrt u + j$: back from $(i, j)$ to $x$
- $u = 2^k$: **`high(x)` = the top $\boldsymbol{\frac{k}{2}}$ bits of $\boldsymbol{x}$, `low(x)` = the bottom $\boldsymbol{\frac{k}{2}}$ bits**, found by halving the bit string:
  - $u = 16$: $9 = 10\,|\,01 \to (2, 1)$

> [!NOTE]
>
> **Q. Which cluster and which position does the number 14 correspond to?** *(pre-lecture)*
>
> $14 = 11\,|\,10$ → **cluster 3, position 2**: $4 \cdot 3 + 2 = 14$.

```python
from math import isqrt

class VEBTree:                                 # vEB(u), any u >= 2
    def __init__(self, u):
        self.u, self.min, self.max = u, None, None   # header; None: empty
        if u > 2:                                    # vEB(2): header only
            self.s = isqrt(u - 1) + 1                # ⌈√u⌉, = √u for u = 4, 16, 256, ...
            self.summary = VEBTree(self.s)           # numbers of the nonempty clusters
            self.cluster = [VEBTree(self.s) for _ in range(self.s)]

    def high(self, x): return x // self.s            # cluster of x
    def low(self, x): return x % self.s              # position of x in it
    def index(self, i, j): return i * self.s + j     # (i, j) → x
```

> [!NOTE]
>
> **Q. Look at the running time of your VEB functions. What sub-functions called are costly (include the python built-in functions)? Try to improve the implementation. Explain your idea and use cProfile to identify it. You can modify other lines of the class. (Hint: consider some built-in math functions).** *(2024 PA2)*
>
> The given helpers recompute $\lceil\sqrt u\rceil$ at **every call**, at every level of every operation:
>
> ```python
>     def high(self, x):                       # sqrt + ceil + floor per call
>         return math.floor(x / math.ceil(math.sqrt(self.u)))
>
>     def low(self, x):                        # sqrt + ceil per call
>         return x % math.ceil(math.sqrt(self.u))
>
>     def index(self, high, low):              # sqrt + ceil per call
>         return high * math.ceil(math.sqrt(self.u)) + low
> ```
>
> - **Costly**: `math.sqrt` and `math.ceil`, called 1,115,654 times each in the notebook's run
>   - mostly from `high` (438,405 calls), `low` (490,404) and `index` (156,645)
> - **Fix**: compute $\lceil\sqrt u\rceil$ **once per structure**, in `__init__` (`self.s` above)
>   - use it in all three: the same answers
> - with $\sqrt u$ rounded up to a power of two, $2^h$, the three become bit operations:
>
>   ```python
>   self.h = ((u - 1).bit_length() + 1) // 2     # in __init__: u = 10000 → h = 7, s = 128
>   self.s = 1 << self.h
>
>   def high(self, x): return x >> self.h        # top bits
>   def low(self, x): return x & (self.s - 1)    # bottom h bits
>   def index(self, i, j): return (i << self.h) | j
>   ```
>
> - the notebook's bit version, cumtime:
>   - `VEB_insert`: 0.738 s → 0.322 s
>   - `VEB_successor`: 0.508 s → 0.263 s
> - but its $h$ = `u.bit_length() // 2` is too small for some $u$:
>   - $u = 5$ gets 2 clusters of size 2, too few for 5 values

## 4. One Recursive Call per Level

### 4.1 Recurse: Two or Three Calls

- `V.summary` and the clusters are vEB($\sqrt u$)s, so the operations recurse.
- $a \ge 2$ calls, $k = \log u$:

  $$
  \begin{aligned}
  S(k) = T(2^k) =\ & aS(\frac{k}{2}) + O(1) && (f = O(1) = O(k^{\log_2 a - \varepsilon}))\\
  =\ & \Theta(k^{\log_2 a}) && \text{(master theorem, case 1)}
  \end{aligned}
  $$

- `insert(x)`, **2 calls** → $T(u) = 2T(\sqrt u) + O(1) = \Theta(\log u)$:
  1. insert `low(x)` into `V.cluster[high(x)]`: $T(\sqrt u)$
  2. insert `high(x)` into `V.summary`: $T(\sqrt u)$
- `successor(x)`, **up to 3 calls** → $T(u) \le 3T(\sqrt u) + O(1) = O(\log^{\log_2 3} u)$:
  1. successor of `low(x)` in `V.cluster[high(x)]`: $T(\sqrt u)$
  2. none → $i$ = successor of `high(x)` in `V.summary`, the next nonempty cluster: $T(\sqrt u)$
  3. successor of $-\infty$ in `V.cluster[i]`, its first element: $T(\sqrt u)$
- Both miss $O(\log\log u)$: **need to reduce to one recursion!**

### 4.2 Store min and max of Every Structure

- Every structure keeps its `min` and `max`.
- `insert` maintains them with **$\boldsymbol{O(1)}$ overhead**: `if x < V.min: V.min = x`, `if x > V.max: V.max = x`.
- `successor(x)` now makes **one** call, $T(u) = T(\sqrt u) + O(1) = O(\log\log u)$, with $h = \operatorname{high}(x)$, $\ell = \operatorname{low}(x)$:

  $$
  \operatorname{succ}(x) = \begin{cases} \operatorname{index}\big(h, \operatorname{succ}(\text{cluster}[h], \ell)\big) & \ell < \text{cluster}[h].\text{max}\\ \operatorname{index}(i, \text{cluster}[i].\text{min}),\ i = \operatorname{succ}(\text{summary}, h) & \text{otherwise} \end{cases}
  $$

```text
low(x) < max:   cluster[high(x)]   ├── x ─────●── max ──┤   recurse in this cluster
low(x) ≥ max:   cluster[high(x)]   ├── ●── max ─── x ───┤   nothing after x here
                summary            next 1 after high(x): i
                cluster[i]         ├─ min ───●──────────┤   answer index(i, min)
```

- **But `insert` still makes two recursive calls**, cluster and summary: $O(\log u)$.
  - **Observation 1**: the 2nd insert, into the summary, is needed **only if `V.cluster[high(x)]` is empty**.
  - **Observation 2**: the 1st insert into an empty cluster can be avoided:
    - **store the value in the cluster's `min` variable, in its header**
    - **outside** the "deep" part of the structure

    → whenever both calls happen, the cluster insert costs $O(1)$

### 4.3 Don't Store min Recursively

- Convention: **at all times, the `min` is stored only in the header**, the ==**shallow part**==, and in no cluster.
- ==**Deep part**==: **everything else**: the clusters, and the summary that describes them.
- ==**vEB invariant**==, at every level:
  - `V.min` $= \min S$, `V.max` $= \max S$ (None if $S = \varnothing$)
  - `V.cluster[i]` holds $\{\operatorname{low}(y) : y \in S \setminus \{\min S\},\ \operatorname{high}(y) = i\}$
  - `V.summary` holds the $i$ with `V.cluster[i]` nonempty: information about the **"deep part"** only
    - it **does not see `V.min`**, stored "outside"

```text
                cluster 0   cluster 1   cluster 2   cluster 3
actual data       0000        0000        0100        1001      S = {9, 12, 15}
deep part         0000        0000        0000        1001      9 is not stored in cluster[2]
summary            0           0           0           1        V.min = 9, V.max = 15
after insert(11):
deep part         0000        0000        0001        1001      11 = (2, 3)
summary            0           0           1           1
```

- ==**Lazy updates**==: **insert(x)** keeps `min` **outside** the deep structure:

  $$
  \operatorname{insert}(x) = \begin{cases} \text{min} = \text{max} = x\text{, stored in the cluster template} & \text{empty}\\ \text{min} = x\text{, then insert } y \text{ in the deep part} & x < \text{min} = y\\ \text{insert } x \text{ in the deep part} & x > \text{min} \end{cases}
  $$

  → **the first insertion into an empty cluster is not deep**, all the other ones are deep (may need recursion)

## 5. Operations

### 5.1 Insert

- Idea: the smaller of $x$ and `V.min` stays in the header, the other goes into the deep part.

$$
\operatorname{insert}(x) = \begin{cases} \text{min} = \text{max} = x,\ O(1) & V \text{ empty}\\ \operatorname{insert}(\text{summary}, h), \text{ then } O(1) \text{ into cluster}[h] & \text{cluster}[h] \text{ empty}\\ \operatorname{insert}(\text{cluster}[h], \ell) & \text{otherwise} \end{cases}
$$

```python
def veb_insert(V, x):                    # x not in V
    if V.min is None:                    # empty case: O(1), shallow
        V.min = V.max = x
        return
    if x < V.min:
        x, V.min = V.min, x              # this x must be actually inserted
    if x > V.max:
        V.max = x
    if V.u > 2:                          # vEB(2): min, max are the whole state
        i, j = V.high(x), V.low(x)
        if V.cluster[i].min is None:     # cluster i was empty
            veb_insert(V.summary, i)     # the deep call
        veb_insert(V.cluster[i], j)      # then this one is the O(1) empty case
```

- $i = \operatorname{high}(x)$, $j = \operatorname{low}(x)$, for $x$ after the swap: the element for the deep part
- **Claim: `veb_insert` keeps the vEB invariant, with one deep call per level**:
  $$
  T(u) = T(\sqrt u) + O(1) = O(\log\log u)
  $$

*Proof.*

**Case 1**
$$
\begin{aligned}
\text{cluster}[i] \text{ empty} \implies\ & i \text{ enters the summary} && \text{(the deep call)}\\
\implies\ & j \text{ enters cluster}[i] \text{ in } O(1) && \text{(its first line)}
\end{aligned}
$$

**Case 2**
$$
\begin{aligned}
\text{cluster}[i] \text{ nonempty} \implies\ & i \text{ is in the summary already}\\
\implies\ & j \text{ enters cluster}[i] && \text{(the deep call)}
\end{aligned}
$$

> [!NOTE]
>
> **Q. Why we first take care of summary before inserting?** *(slide question)*
>
> - The summary needs `high(x)` iff `V.cluster[high(x)]` is empty **before** $x$ enters it.
> - After `veb_insert(V.cluster[i], j)` the cluster is never empty → the emptiness test must run first.
> - And then the cluster insert is the $O(1)$ empty case, the first line of `veb_insert`.

### 5.2 Insertion Examples

Each table shows the 5 vEB(4)s of `V`:

- the elements of $S$ each holds
- its own `min`, `max` and those of its vEB(2)s, as low values
- a changed cell as before → **after**

**`insert(V, 1)`, $\boldsymbol{S = \{9, 15\}}$**:

1. $1 <$ `V.min` $= 9$ → swap: `V.min = 1`, and **$\boldsymbol{x = 9}$ must be actually inserted**.
2. $9 = (2, 1)$ and `cluster[2]` is empty, since 9 was `V.min`, in the header → **update my summary**:
   - `veb_insert(V.summary, 2)`, **deep**: $2 <$ its min 3 → swap, then insert 3 into its deep part
3. `veb_insert(V.cluster[2], 1)`: empty case, **shallow**.

`V`: `min` 9 → **1**, `max` 15

| | `summary` | `cluster[0]` | `cluster[1]` | `cluster[2]` | `cluster[3]` |
|---|---|---|---|---|---|
| holds, from $S$ | clusters 3 → **clusters 2, 3** | none | none | none → **9** | 15 |
| vEB(4) `min`, `max` | 3, 3 → **2, 3** | empty | empty | empty → **1, 1** | 3, 3 |
| its `summary` | empty → **1, 1** | empty | empty | empty | empty |
| its `cluster[0]` | empty | empty | empty | empty | empty |
| its `cluster[1]` | empty → **1, 1** | empty | empty | empty | empty |

**`insert(V, 11)`, $\boldsymbol{S = \{9, 10, 15\}}$**:

1. $11 = (2, 3)$ and `cluster[2]` already holds 10 → **no update for my summary**.
2. `veb_insert(V.cluster[2], 3)`, **deep**:
   - $3 >$ its min 2, so its max becomes 3
   - $3 = (1, 1)$ goes to its empty `cluster[1]` → its summary gets 1, then its `cluster[1]` gets 1 in $O(1)$

`V`: `min` 9, `max` 15

| | `summary` | `cluster[0]` | `cluster[1]` | `cluster[2]` | `cluster[3]` |
|---|---|---|---|---|---|
| holds, from $S$ | clusters 2, 3 | none | none | 10 → **10, 11** | 15 |
| vEB(4) `min`, `max` | 2, 3 | empty | empty | 2, 2 → **2, 3** | 3, 3 |
| its `summary` | 1, 1 | empty | empty | empty → **1, 1** | empty |
| its `cluster[0]` | empty | empty | empty | empty | empty |
| its `cluster[1]` | 1, 1 | empty | empty | empty → **1, 1** | empty |

**`insert(V, 11)`, $\boldsymbol{S = \{9, 15\}}$**:

1. $11 = (2, 3)$ and `cluster[2]` is **empty**: 9 is `V.min`, in the header → **update my summary**:
   - **deep**, the same summary change as for `insert(V, 1)`
2. `veb_insert(V.cluster[2], 3)`: empty case, **shallow**: `cluster[2]` goes from empty to **3, 3**.

### 5.3 Queries

- Idea: one $O(1)$ look at the `max` of $x$'s cluster decides which single call to make.

```python
def veb_successor(V, x):                 # min{y in V : y > x}, None if none
    if V.u == 2:
        return 1 if x == 0 and V.max == 1 else None
    if V.min is not None and x < V.min:
        return V.min                     # V.min is in no cluster
    i, j = V.high(x), V.low(x)
    c = V.cluster[i]
    if c.max is not None and j < c.max:  # the answer is in x's cluster
        return V.index(i, veb_successor(c, j))
    i = veb_successor(V.summary, i)      # next nonempty cluster
    if i is None:
        return None
    return V.index(i, V.cluster[i].min)  # its min: O(1)
```

- `veb_successor`'s branches, with $h = \operatorname{high}(x)$, $\ell = \operatorname{low}(x)$, an empty cluster's `max` being None:

$$
\operatorname{succ}(x) = \begin{cases} \text{min} & x < \text{min}\\ \operatorname{index}\big(h, \operatorname{succ}(\text{cluster}[h], \ell)\big) & \ell < \text{cluster}[h].\text{max}\\ \operatorname{index}(i, \text{cluster}[i].\text{min}) & i = \operatorname{succ}(\text{summary}, h) \ne \text{None}\\ \text{None} & \text{otherwise} \end{cases}
$$

$$
\operatorname{pred}(x) = \begin{cases} \text{max} & x > \text{max}\\ \operatorname{index}\big(h, \operatorname{pred}(\text{cluster}[h], \ell)\big) & \ell > \text{cluster}[h].\text{min}\\ \operatorname{index}(i, \text{cluster}[i].\text{max}) & i = \operatorname{pred}(\text{summary}, h) \ne \text{None}\\ \text{min} & \text{no such } i,\ \text{min} < x\\ \text{None} & \text{otherwise} \end{cases}
$$

- **Claim: `veb_successor` is correct, with one recursive call**: $T(u) = T(\sqrt u) + O(1) = O(\log\log u)$.

*Proof.*

**Case 1**
$$
\begin{aligned}
x < \text{min} \implies\ & \text{the answer is min} && (\text{min} = \min S)\\
\implies\ & O(1)\text{, no call}
\end{aligned}
$$

**Case 2**
$$
\begin{aligned}
\ell < \text{cluster}[h].\text{max} \iff\ & \text{some } y > x \text{ in cluster}[h]\\
\implies\ & \text{the answer is there} && \text{(later clusters: larger } y)\\
\implies\ & \operatorname{succ}(\text{cluster}[h], \ell) && \text{(one call)}
\end{aligned}
$$

**Case 3**
$$
\begin{aligned}
\ell \ge \text{cluster}[h].\text{max} \iff\ & \text{no } y > x \text{ in cluster}[h]\\
\implies\ & \text{answer: the next nonempty cluster's min}\\
\implies\ & \text{its number } i = \operatorname{succ}(\text{summary}, h) && \text{(one call)}\\
\implies\ & \text{cluster}[i].\text{min in } O(1) && \text{(or None)}
\end{aligned}
$$

> [!NOTE]
>
> **Q. Implement insert and predecessor.** *(2024 PA2)*
>
> **`insert`**: `veb_insert`.
>
> **`predecessor`**: the mirror image of `veb_successor`, **plus one case**: no earlier nonempty cluster.
>
> Then the answer can still be `V.min`, which neither the clusters nor the summary see.
>
> One call per path: $O(\log\log u)$.
>
> ```python
>     def veb_predecessor(V, x):               # max{y in V : y < x}, None if none
>         if V.u == 2:
>             return 0 if x == 1 and V.min == 0 else None
>         if V.max is not None and x > V.max:
>             return V.max
>         i, j = V.high(x), V.low(x)
>         c = V.cluster[i]
>         if c.min is not None and j > c.min:  # the answer is in x's cluster
>             return V.index(i, veb_predecessor(c, j))
>         i = veb_predecessor(V.summary, i)    # previous nonempty cluster
>         if i is None:                        # none: only V.min can be left
>             return V.min if V.min is not None and x > V.min else None
>         return V.index(i, V.cluster[i].max)
> ```

> Example on $S = \{1, 9, 15\}$, the state after `insert(V, 1)`:
>
> - `predecessor(9)` $= 1$:
>   1. $9 = (2, 1)$, `low(9)` $= 1 \not>$ `cluster[2].min` $= 1$
>   2. predecessor of 2 in the summary: None
>   3. the extra case: $9 >$ `V.min` $= 1$ → 1
> - `successor(1)` $= 9$:
>   1. $1 = (0, 1)$ and `cluster[0]` is empty (`max` None)
>   2. successor of 0 in the summary $= 2$
>   3. its min, in $O(1)$: `index(2, cluster[2].min)` = `index(2, 1)` $= 9$

- `find(x)`, one call per level too, down to a vEB(2), which is just `min`, `max`:

  $$
  x \in V \iff x \in \{\text{min}, \text{max}\} \text{ or } \operatorname{low}(x) \in \text{cluster}[\operatorname{high}(x)]
  $$

- `min()`, `max()`: read the header, **$\boldsymbol{O(1)}$**.
- `extract_min()` = `min()` + `delete(min)`: $O(\log\log u)$.

### 5.4 Delete

where $x =$ `min` $\ne$ `max` is first replaced by the deep part's min, which becomes `min`:
$$
\begin{gathered}
\operatorname{delete}(x) = \begin{cases} \text{min} = \text{max} = \text{None},\ O(1) & V = \{x\}\\ O(1) \text{ from cluster}[h], \text{ then } \operatorname{delete}(\text{summary}, h) & \text{cluster}[h] = \{\ell\}\\ \operatorname{delete}(\text{cluster}[h], \ell) & \text{otherwise} \end{cases}\\
x = \text{max} \;\Rightarrow\; \text{max} = \begin{cases} \text{the max of the last nonempty cluster} & \text{summary nonempty}\\ \text{min} & \text{otherwise} \end{cases}
\end{gathered}
$$

- **a) Find what to delete, set it to $\boldsymbol{x}$**:
  $$
  \begin{cases} \text{min} = \text{max} = \text{None, return: a shallow delete} & V = \{x\}\\ \text{min} = x = \operatorname{index}(i, \text{cluster}[i].\text{min}),\ i = \text{summary.min} & x = \text{min} \ne \text{max} \end{cases}
  $$
  
- **b) Do the deletion of $\boldsymbol{x}$ from the deep part**:
  - delete `low(x)` from `cluster[high(x)]`
  - **if** that cluster is now empty, **delete** `high(x)` from the summary
- **c) Update `V.max`**, if $x$ was `V.max`:

  $$
  \text{max} = \begin{cases} \operatorname{index}(i, \text{cluster}[i].\text{max}),\ i = \text{summary.max} & \text{the deep part is nonempty}\\ \text{min} & \text{otherwise} \end{cases}
  $$

```python
def veb_delete(V, x):                    # x in V
    if V.min == V.max:                   # x is the only element: O(1)
        V.min = V.max = None
        return
    if V.u == 2:                         # V = {0, 1}: keep the other one
        V.min = V.max = 1 - x
        return
    if x == V.min:                       # a) the new min leaves the deep part
        i = V.summary.min
        x = V.min = V.index(i, V.cluster[i].min)
    i = V.high(x)                        # b) delete x from the deep part
    veb_delete(V.cluster[i], V.low(x))
    if V.cluster[i].min is None:         # cluster i is empty now
        veb_delete(V.summary, i)         # second call
    if x == V.max:                       # c) update V.max
        if V.summary.max is None:
            V.max = V.min                # just min now
        else:
            i = V.summary.max
            V.max = V.index(i, V.cluster[i].max)
```

- $x$ after a): the element that leaves the deep part
  - if the old $x$ was `V.min`: the new min, the deep part's smallest, which moves to the header
- $i = \operatorname{high}(x)$, $j = \operatorname{low}(x)$
- **Claim: `veb_delete` keeps the vEB invariant, with one deep call per level**: $T(u) = T(\sqrt u) + O(1) = O(\log\log u)$.

*Proof.*

**Case 1**
$$
\begin{aligned}
\text{cluster}[i] = \{j\} \implies\ & \operatorname{delete}(\text{cluster}[i], j)\text{: } O(1) && \text{(shallow)}\\
\implies\ & \text{cluster}[i] \text{ empty: } \operatorname{delete}(\text{summary}, i) && \text{(deep)}
\end{aligned}
$$

**Case 2**
$$
\begin{aligned}
\text{cluster}[i] \ne \{j\} \implies\ & \operatorname{delete}(\text{cluster}[i], j) && \text{(deep)}\\
\implies\ & \text{cluster}[i] \text{ nonempty: the summary keeps } i
\end{aligned}
$$

> Example: `delete(V, 1)` on $S = \{1, 9, 15\}$ gives back the state before `insert(V, 1)`:
>
> 1. a) 1 = `V.min`, `summary.min` $= 2$, `cluster[2].min` $= 1$
>    - new `V.min` = `index(2, 1)` $= 9$, deleted from the deep part
> 2. b) 1 is the only element of `cluster[2]`: $O(1)$, now empty
>    - delete 2 from the summary, the one deep call: the summary's min 2 is replaced by 3
> 3. c) $9 \ne$ `V.max` $= 15$: max unchanged

## 6. Worked States

To draw the state storing $S$:

1. header: `V.min` $= \min S$, `V.max` $= \max S$
2. deep part $S \setminus \{\min S\}$: each $y$ → `(high(y), low(y))`, and `cluster[i]` gets the `low` values with `high` $= i$
3. summary: the $i$ of the nonempty clusters
4. repeat 1–3 inside every nonempty vEB(4), the summary included, down to the vEB(2)s: just `min`, `max`

> [!NOTE]
>
> **Q. Exercise: check your understanding of the VEB data structure on this example from CLRS.**
>
> **The vEB(16) storing $\boldsymbol{\{2, 3, 4, 5, 7, 14, 15\}}$, bit vector 0011 1101 0000 0011.**
>
> **vEB(2) is fully specified by min, max, and recursion stops.** *(slide exercise, vEB tutorial)*
>
> 1. `V.min` $= 2$
> 2. deep part $\{3, 4, 5, 7, 14, 15\}$ = $(0, 3), (1, 0), (1, 1), (1, 3), (3, 2), (3, 3)$
>    - `cluster[0]` $= \{3\}$, `cluster[1]` $= \{0, 1, 3\}$, `cluster[2]` empty, `cluster[3]` $= \{2, 3\}$
> 3. summary $\{0, 1, 3\}$
>
> `V`: `min` 2, `max` 15
>
> | | `summary` | `cluster[0]` | `cluster[1]` | `cluster[2]` | `cluster[3]` |
> |---|---|---|---|---|---|
> | holds, from $S$ | clusters 0, 1, 3 | 3 | 4, 5, 7 | none | 14, 15 |
> | vEB(4) `min`, `max` | 0, 3 | 3, 3 | 0, 3 | empty | 2, 3 |
> | its `summary` | 0, 1 | empty | 0, 1 | empty | 1, 1 |
> | its `cluster[0]` | 1, 1 | empty | 1, 1 | empty | empty |
> | its `cluster[1]` | 1, 1 | empty | 1, 1 | empty | 1, 1 |
>
> - `cluster[0]` holds only 3: 2 is `V.min`
> - the summary and `cluster[1]` both hold $\{0, 1, 3\}$: min 0 in the header, deep part $\{1, 3\} = (0, 1), (1, 1)$
>   - both vEB(2) clusters $\{1\}$, their summary $\{0, 1\}$
> - `cluster[3]` $= \{2, 3\}$: min 2 (= 14), deep part $\{3\} = (1, 1)$ (= 15)
>   - its `cluster[1]` $= \{1\}$, summary $\{1\}$

> [!NOTE]
>
> **Q. Example 2: $\boldsymbol{\{1,4,5,8,9,10,11,14\}}$, 0100110011110010** (fill in the vEB(16) template) *(slide exercise, vEB tutorial)*
>
> 1. `V.min` $= 1$
> 2. deep part $\{4, 5, 8, 9, 10, 11, 14\}$
>    - `cluster[0]` empty, `cluster[1]` $= \{0, 1\}$, `cluster[2]` $= \{0, 1, 2, 3\}$, `cluster[3]` $= \{2\}$
> 3. summary $\{1, 2, 3\}$
>
> `V`: `min` 1, `max` 14
>
> | | `summary` | `cluster[0]` | `cluster[1]` | `cluster[2]` | `cluster[3]` |
> |---|---|---|---|---|---|
> | holds, from $S$ | clusters 1, 2, 3 | none | 4, 5 | 8, 9, 10, 11 | 14 |
> | vEB(4) `min`, `max` | 1, 3 | empty | 0, 1 | 0, 3 | 2, 2 |
> | its `summary` | 1, 1 | empty | 0, 0 | 0, 1 | empty |
> | its `cluster[0]` | empty | empty | 1, 1 | 1, 1 | empty |
> | its `cluster[1]` | 0, 1 | empty | empty | 0, 1 | empty |
>
> - `cluster[0]` is empty and the summary is $\{1, 2, 3\}$, not $\{0, 1, 2, 3\}$: 1 is `V.min`
> - the summary: min 1, deep part $\{2, 3\} = (1, 0), (1, 1)$
>   - its `cluster[1]` $= \{0, 1\}$, summary $\{1\}$
> - `cluster[1]` $= \{0, 1\}$: min 0 (= 4), deep part $\{1\} = (0, 1)$ (= 5)
>   - its `cluster[0]` $= \{1\}$, summary $\{0\}$
> - `cluster[2]` $= \{0, 1, 2, 3\}$: min 0 (= 8), deep part $(0, 1), (1, 0), (1, 1)$
>   - its `cluster[0]` $= \{1\}$, `cluster[1]` $= \{0, 1\}$, summary $\{0, 1\}$
> - `cluster[3]` $= \{2\}$: one element, header only

> [!NOTE]
>
> **Q. Show the state of the vEB tree that stores $\boldsymbol{\{0, 2, 5, 6, 11, 12, 15\}}$, when $\boldsymbol{u = 16}$.** *(HW4, 2024 HW4)*
>
> 1. `V.min` $= 0$
> 2. deep part $\{2, 5, 6, 11, 12, 15\}$ = $(0, 2), (1, 1), (1, 2), (2, 3), (3, 0), (3, 3)$
>    - `cluster[0]` $= \{2\}$, `cluster[1]` $= \{1, 2\}$, `cluster[2]` $= \{3\}$, `cluster[3]` $= \{0, 3\}$
> 3. summary $\{0, 1, 2, 3\}$
>
> `V`: `min` 0, `max` 15
>
> | | `summary` | `cluster[0]` | `cluster[1]` | `cluster[2]` | `cluster[3]` |
> |---|---|---|---|---|---|
> | holds, from $S$ | clusters 0, 1, 2, 3 | 2 | 5, 6 | 11 | 12, 15 |
> | vEB(4) `min`, `max` | 0, 3 | 2, 2 | 1, 2 | 3, 3 | 0, 3 |
> | its `summary` | 0, 1 | empty | 1, 1 | empty | 1, 1 |
> | its `cluster[0]` | 1, 1 | empty | empty | empty | empty |
> | its `cluster[1]` | 0, 1 | empty | 0, 0 | empty | 1, 1 |
>
> - `cluster[0]` holds only 2 (0 is `V.min`), yet the summary has 0: 2 is in the deep part
> - the summary: min 0, deep part $\{1, 2, 3\} = (0, 1), (1, 0), (1, 1)$
>   - its `cluster[0]` $= \{1\}$, `cluster[1]` $= \{0, 1\}$, summary $\{0, 1\}$
> - `cluster[1]` $= \{1, 2\}$: min 1 (= 5), deep part $\{2\} = (1, 0)$ (= 6)
>   - its `cluster[1]` $= \{0\}$, summary $\{1\}$
> - `cluster[3]` $= \{0, 3\}$: min 0 (= 12), deep part $\{3\} = (1, 1)$ (= 15)
>   - its `cluster[1]` $= \{1\}$, summary $\{1\}$
> - `cluster[0]` and `cluster[2]`: one element each, header only

## 7. Space and Lower Bound

- the substructures form a tree:
  - internal node: a vEB($u'$), $u' > 2$, with $\sqrt{u'} + 1 \ge 3$ children (its summary and clusters)
  - leaf: a vEB(2)
- $I$, $L$, $E$: the numbers of internal nodes, leaves and edges
- $L = N(u)$: the number of vEB(2)s in a vEB($u$), $N(2) = 1$
- each structure holds a header and one pointer per child: $O(1)$ per node and per edge
- **Claim: space $\boldsymbol{\Theta(u)}$**: a substructure for every part of the universe, the empty ones included.

*Proof.*

**Lower bound**

$$
\begin{aligned}
L = N(u) =\ & (\sqrt u + 1)\,N(\sqrt u) && (\sqrt u + 1 \text{ substructures})\\
=\ & (\sqrt u + 1)(\sqrt u - 1) && \text{(induction)}\\
=\ & u - 1\\
\implies\ & \text{space } \Omega(u)
\end{aligned}
$$

**Upper bound**

$$
\begin{aligned}
E =\ & I + L - 1 && \text{(a tree on } I + L \text{ nodes)}\\
E \ge\ & 3I && (\ge 3 \text{ children per internal node})\\
\implies I \le\ & \frac{L - 1}{2}\\
\implies \text{space} =\ & O(I + L + E) = O(u) && (O(1) \text{ per node and per edge})
\end{aligned}
$$

> - Only the nonempty clusters, kept in a hash table: $O(n\log\log u)$ space, randomized.
> - Also groups of $\Theta(\log\log u)$ consecutive elements in small BSTs:
>   - one element per group in the vEB tree: $O(n)$ space

- **$\boldsymbol{\Omega(\log\log u)}$ is also a lower bound** for even a simpler set of operations:
  - only `successor(x)`, no insertions or deletions
  - for $u = n^{\log^{O(1)} n}$ and $O(n\log^{O(1)} n)$ space
