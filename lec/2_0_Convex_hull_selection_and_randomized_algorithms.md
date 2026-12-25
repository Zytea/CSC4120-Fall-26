# Lec 2.0: Convex Hull, Selection, Randomized Algorithms

## Exam Facts

- **Convex hull** $CH(S)$: the smallest convex polygon containing the $n$ points, output as its boundary points **clockwise**:
  1. **brute force $\boldsymbol{O(n^3)}$**:
     - a pair is a hull edge $\iff$ all other points lie on **one side** of its line
     - $O(n^2)$ pairs $\times$ $O(n)$ side tests
  2. **D&C**: sort by $x$ once, halve, merge by the **upper and lower tangents** in $\Theta(n)$:

     $$
     T(n) = 2T(\frac{n}{2}) + \Theta(n) = \Theta(n \log n)
     $$

     - upper tangent = **max $\boldsymbol{y(i, j)}$**, the crossing of $a_ib_j$ with the separating line $L$:
       - from $(a_1, b_1)$, move $b_j$ **clockwise** or $a_i$ **counterclockwise** while $y$ increases
     - lower tangent: the mirror image
     - hull = $A$ clockwise from $a_l$ to $a_u$, then $B$ clockwise from $b_u$ to $b_l$
- **Selection** `select(S, i)`: the element of **rank $\boldsymbol{i}$** (the $i$-th smallest):
  - lower median $i = \lfloor \frac{n+1}{2} \rfloor$, upper median $i = \lceil \frac{n+1}{2} \rceil$
  - `partition(S, x)` $= [B, x, A]$ in $\Theta(n)$
  - **$\boldsymbol{k = |B| + 1}$** is the rank of $x$:

    $$
    \operatorname{select}(S, i) = \begin{cases} x & k = i\\ \operatorname{select}(B, i) & k > i\\ \operatorname{select}(A, i - k) & k < i \end{cases}
    $$

  - cost by pivot rule:

| Pivot rule | Recurrence | $\boldsymbol{T(n)}$ |
|---|---|---|
| any, worst: always the min or max | $T(n - 1) + \Theta(n)$ | $\Theta(n^2)$ |
| kept side $\le \rho n$, $\rho < 1$ | $T(\rho n) + cn \le \frac{cn}{1 - \rho}$ | $\Theta(n)$ |
| **median of medians**, columns of 5 | $T(\frac n5) + T(\frac{7n}{10}) + c_0 n$<br>as $\frac15 + \frac{7}{10} = \frac{9}{10} < 1$ | **$\boldsymbol{\Theta(n)}$ worst case** |
| columns of odd $k$ | $T(\frac nk) + T(\frac{(3k-1)n}{4k}) + \Theta(n)$ | $\begin{cases}\Theta(n) & \frac{3k+3}{4k} < 1 \iff k \ge 5\\ O(n\log n) & k = 3\end{cases}$ |
| random, retry until good (**Las Vegas**) | $\bar T(\frac{3n}{4}) + 2cn$ | $\Theta(n)$ expected |
| random, $\le 200$ tries (**Monte Carlo**) | $T(\frac{3n}{4}) + 200cn$ | $\Theta(n)$ always<br>a round fails w.p. $\le \frac{1}{100}$ |

- Median of medians: $\ge \frac{3n}{10}$ sure elements on each side → $\lvert A \rvert, \lvert B \rvert \le \frac{7n}{10}$
- **$\boldsymbol{k}$-th smallest of two sorted lists** $a$, $b$ (sizes $m$, $n$), $O(\log m + \log n)$:
  - compare $a[\lfloor \frac{k}{2} \rfloor]$ with $b[\lceil \frac{k}{2} \rceil]$, past the end $+\infty$
  - drop the smaller one and everything before it in its list: they rank below $k$ → $k$ halves
- **Randomized algorithms** flip coins → **on the same input**, different running times and outputs:

| | Las Vegas | Monte Carlo |
|---|---|---|
| always correct | ✅ | ❌: correct w.p. $\ge p_0 > 0$, **independent of $\boldsymbol{n}$** |
| bounded running time | ❌: **expected polynomial** | ✅: polynomial |
| converting | stop after $c\,E[T]$ steps → Monte Carlo<br>fails w.p. $\le \frac1c$ (Markov) | answer **check**able → repeat until correct → Las Vegas |
| examples | `random_select(s, i)`, randomized quicksort | `random_select(s, i, 200)`, Freivalds |

- **Probability tools**, for independent trials with success probability $p$ and a random variable $\tau \ge 0$:

  $$
  \begin{aligned}
  & E[\#\text{trials until success}] = \frac1p\\
  & P(\tau \ge a) \le \frac{E[\tau]}{a} && \text{(Markov)}\\
  & P(r \text{ runs all fail}) = (1 - p)^r \le \varepsilon \iff r \ge \frac{\log\varepsilon}{\log(1 - p)}
  \end{aligned}
  $$

  - a random pivot:

| Event | Probability |
|---|---|
| **good**: middle half → both sides $\le \frac{3n}{4}$ | $\frac12$ → **2 tries** on average<br>$P(\tau > 100) \le \frac{1}{50}$ |
| both sides $\ge \alpha n$ ($\alpha < \frac12$) | **$\boldsymbol{1 - 2\alpha}$** |
| the median's side $\le \alpha n$ ($\alpha > \frac12$) | **$\boldsymbol{2\alpha - 1}$** |

- **Freivalds**:
  - random $r \in \{0, 1\}^n$, "yes" $\iff A(Br) = Cr \pmod 2$, in **$\boldsymbol{\Theta(n^2)}$**:

    $$
    P(\text{"yes"}) = \begin{cases} 1 & AB = C\\ \le \frac12 & AB \ne C\text{: } D = AB - C \ne 0 \Rightarrow P(Dr = 0) \le \frac12 \end{cases}
    $$

  - $k$ independent tests → a wrong "yes" w.p. **$\boldsymbol{\le (\frac12)^k}$**
- **Polynomial check** $pq = r$ (degrees $n$, $n$, $2n$):
  - random $x \in \{1, \dots, 4n\}$, compare $p(x)q(x)$ with $r(x)$ by Horner's rule in $O(n)$
  - $r - pq \ne 0$ has $\le 2n$ roots → wrong "yes" w.p. **$\boldsymbol{\le \frac12}$**
- **Quicksort**: partition, sort **both** sides, nothing to combine
  - sorts in place
  - cost by pivot and input:

| Pivot, input | Recurrence | $\boldsymbol{T(n)}$ |
|---|---|---|
| 1st element, sorted input (worst) | $T(n - 1) + \Theta(n)$ | $\Theta(n^2)$ |
| median (best) | $2T(\frac{n}{2}) + \Theta(n)$ | $\Theta(n \log n)$ |
| fixed split $\alpha : (1 - \alpha)$ | $T(\alpha n) + T((1 - \alpha)n) + \Theta(n)$ | $\Theta(n \log n)$ |
| split off a constant $d$ | $T(n - d) + T(d) + kn$ | $\Theta(n^2)$ |
| random pivot, any input | $\bar T(n) = \frac2n \sum_{k=0}^{n-1} \bar T(k) + \Theta(n)$ | $\Theta(n \log n)$ expected |
| 1st element, random input order | the same | $\Theta(n \log n)$ average |

- Random pivot: **no input is bad** → an adversary **cannot hurt us**
  - the worst case $\Theta(n^2)$ comes from bad coin flips only
- **Comparisons**: $z_i < z_j$ are compared iff the first pivot from $\{z_i, \dots, z_j\}$ is one of them, w.p. $\frac{2}{j - i + 1}$:

  $$
  \begin{gathered}
  E[\#\text{comparisons}] = \sum_{1 \le i < j \le n}\frac{2}{j - i + 1} < 2nH_n = O(n\log n)\\
  H_n = 1 + \frac12 + \dots + \frac1n \le 1 + \ln n
  \end{gathered}
  $$

- **Recursion depth** $d$:

  $$
  d = \begin{cases} \log_2 n & \text{median pivots}\\ n - 1 & \text{min or max pivots} \end{cases}
  $$

  - every split within $\alpha : (1 - \alpha)$ → leaves at depths $\log_{1/\alpha} n$ to $\log_{1/(1 - \alpha)} n$
- **Multiplication**, D&C on halves:

| Product | Plain | Half-size products | Recurrence | $\boldsymbol{T(n)}$ |
|---|---|---|---|---|
| $n$-bit integers | $O(n^2)$ | 3: **Gauss's trick** | $3T(\frac{n}{2}) + O(n)$ | $O(n^{\log_2 3}) \approx O(n^{1.59})$ |
| $n \times n$ matrices | $O(n^3)$ | 7: **Strassen** | $7T(\frac{n}{2}) + O(n^2)$ | $O(n^{\log_2 7}) \approx O(n^{2.81})$ |

| Question | Method |
|---|---|
| convex hull with a slower merge, e.g. $\Theta(n^2)$ | the master theorem again: $2T(\frac{n}{2}) + \Theta(n^2) = \Theta(n^2)$, not $n^2\log n$ |
| element of rank $i$ | partition around $x$, $k = \lvert B \rvert + 1$:<br>$\operatorname{select}(S, i) = \begin{cases} x & k = i\\ \operatorname{select}(B, i) & k > i\\ \operatorname{select}(A, i - k) & k < i \end{cases}$<br>$\Theta(n)$ expected with a random pivot |
| trace a selection by hand | one row per call:<br>the pivot, $B$, its rank $k = \lvert B \rvert + 1$, the rank sought next |
| selection in $O(n)$ worst case | median of medians: $\ge \frac{3n}{10}$ sure per side<br>→ $T(\frac n5) + T(\frac{7n}{10}) + c_0n \le 10c_0n$ |
| another column size or pivot rule | two calls, fractions:<br>$b_1 = \frac1k$: the medians<br>$b_2$: the kept side, from the sure elements<br>$s = b_1 + b_2$: $T(n) = \begin{cases}\Theta(n) & s < 1\\ \Theta(n\log n) & s = 1\\ \Theta(n^p),\ b_1^p + b_2^p = 1 & s > 1\end{cases}$ |
| weighted median, or a search for one element | the median as pivot, keep the half holding the answer:<br>$T(\frac{n}{2}) + O(n) = O(n)$ |
| all elements of ranks $i$ to $j$ | `select` ranks $i$ and $j$, then one scan: $O(n)$<br>sorting them too costs $\Omega\big((j - i)\log(j - i)\big)$<br>$O(n)$ only for $j - i = O(\frac{n}{\log n})$ |
| expected # tries until a success of probability $p$ | $\frac1p$: a good pivot ($p = \frac12$) takes 2 tries |
| probability that a run exceeds $a$ times its mean | Markov: $P(\tau \ge aE[\tau]) \le \frac1a$ |
| error after $k$ independent tests | (one test's error)$^k$ |
| # runs to succeed w.p. $\ge 1 - \varepsilon$ | the least $r$ with $(1 - p)^r \le \varepsilon$: $r \ge \frac{\log\varepsilon}{\log(1 - p)}$ |
| Las Vegas or Monte Carlo? | $\begin{cases}\text{Las Vegas} & \text{always correct, random time}\\ \text{Monte Carlo} & \text{bounded time, may err}\end{cases}$ |
| Las Vegas → Monte Carlo | stop after $c\,E[T]$ steps: fails w.p. $\le \frac1c$ (Markov) |
| Monte Carlo → Las Vegas | rerun until the answer passes a check:<br>$\frac{1}{p_0}$ runs on average<br>$p_0$ = a run's chance of a correct answer |
| check $pq = r$ or $AB = C$ | $pq = r$: a random point $x$ by Horner, $O(n)$<br>$AB = C$: a random $r \in \{0, 1\}^n$, $A(Br)$ vs $Cr$, $\Theta(n^2)$<br>a wrong "yes" w.p. $\le \frac12$, $\le (\frac12)^k$ after $k$ tests |
| quicksort with a given pivot rule | $T(n) = \begin{cases}\Theta(n\log n) & \text{a constant fraction on each side}\\ \Theta(n^2) & \text{a constant number of elements on one side}\end{cases}$ |
| expected # comparisons of quicksort | indicators $X_{ij}$: $z_i$, $z_j$ compared w.p. $\frac{2}{j - i + 1}$ → $< 2nH_n = O(n\log n)$ |
| match keys and locks | randomized quicksort on both sets:<br>a random lock vs all keys<br>then its key vs all locks<br>→ the quicksort recurrence: $\Theta(n\log n)$ expected |
| recursive multiplication, $n$-bit $x$ times $m$-bit $y$ | one bit of $y$ per call:<br>$T(n, m) = T(n, m - 1) + O(n) = O(nm)$<br>$y$ the shorter number |
| D&C multiplication | $a$ half-size products plus the combine:<br>$O(n)$ for integers, $O(n^2)$ for matrices<br>→ case 1: $\Theta(n^{\log_2 a})$ |
| Gauss's trick by hand, or for a new product $x \odot y$ | $P_1 = x_L \odot y_L$, $P_2 = x_R \odot y_R$<br>$P_3 = (x_L + x_R) \odot (y_L + y_R)$<br>middle term $P_3 - P_1 - P_2$:<br>$3T(\frac n2) + O(n) = O(n^{\log_2 3})$ |
| squaring vs multiplying matrices | blocks don't commute → no $5T(\frac{n}{2})$<br>$AB + BA = (A + B)^2 - A^2 - B^2$<br>on $2n \times 2n$ blocks holding $X$, $Y$ gives $XY$:<br>$M(n) \le 3S(2n) + O(n^2)$<br>so multiplying is no harder than squaring |

## 1. Convex Hull

### 1.1 Problem and Brute Force

- Input: $n$ points $S = \{(x_i, y_i) \mid i = 1, \dots, n\}$, for convenience with
  1. all $x$-coordinates different
  2. all $y$-coordinates different
  3. no three points on a line
- ==**Convex hull**== $CH(S)$: the smallest convex polygon containing all points of $S$.
- Output: $CH(S)$ as the **sequence of its boundary points** in **clockwise order**.

<img src="assets/lec2.0-hull-definition.png" alt="Left: a set of points in the plane; right: its convex hull, the polygon through the outermost points" style="zoom:40%;" />

Left: the input points; right: their convex hull.

- ==**Brute force**==: a segment (pair of points) is a hull edge $\iff$ **all other points lie on the same side** of its line.
  - side test in $O(1)$: the sign of this expression places $(x, y)$ relative to the line through $(x_1, y_1)$, $(x_2, y_2)$:

    $$
    (x_2 - x_1)(y - y_1) - (y_2 - y_1)(x - x_1)
    $$

  - $O(n^2)$ pairs $\times$ $O(n)$ tests per pair → **$\boldsymbol{O(n^3)}$**

<img src="assets/lec2.0-hull-brute-force.png" alt="Lines through pairs of points: blue lines with all other points on one side are hull edges, red lines with points on both sides are not" style="zoom:30%;" />

Blue: all other points on one side → hull edge; red: points on both sides → not an edge.

### 1.2 Divide and Conquer

1. **sort the points by $\boldsymbol{x}$ once**, at the beginning: $O(n \log n)$ → the total stays $\Theta(n \log n)$
2. divide by $x$ into the left half $A$ and the right half $B$
3. conquer: $CH(A)$, $CH(B)$ recursively
4. combine: merge them into $CH(A \cup B)$ through the **upper and lower tangents**, in $\Theta(n)$

$$
\begin{aligned}
T(n) &= 2T(\frac{n}{2}) + \Theta(n)\\
&= \Theta(n \log n) && \text{(master theorem, case 2: } f = \Theta(n^{\log_2 2}))
\end{aligned}
$$

### 1.3 Merge by Upper and Lower Tangents

- Setup:
  - $a_1$: max $x$ in $A$, $b_1$: min $x$ in $B$
  - each hull's points numbered **clockwise**, from $a_1$ and from $b_1$
  - $L$: the vertical line separating $A$ and $B$
  - ==**$\boldsymbol{y(i, j)}$**==: the $y$-coordinate where segment $(a_i, b_j)$ crosses $L$
- ==**Upper (lower) tangent**==: segment $a_i b_j$ with all points on or below (above) its line → an edge of $CH(A \cup B)$.
- **Claim: the upper (lower) tangent maximizes (minimizes) $\boldsymbol{y(i, j)}$.**

*Proof*, for the upper tangent $(a_u, b_u)$:

$$
\begin{aligned}
& \text{all points on or below the line } a_ub_u\\
\implies\ & \text{every segment } a_ib_j \text{ on or below it}\\
\implies\ & y(i, j) \le y(u, u) \text{ for all } i, j
\end{aligned}
$$

- **Search**:
  - upper tangent $(a_u, b_u)$:
    1. start with $(a_1, b_1)$
    2. while $y(i, j)$ increases, move one step: $b_j$ **clockwise** or $a_i$ **counterclockwise**
    3. no step increases $y(i, j)$ → upper tangent
  - lower tangent $(a_l, b_l)$: the mirror image, $b_j$ counterclockwise or $a_i$ clockwise while $y(i, j)$ decreases
- **$\boldsymbol{CH(A \cup B)}$ = points of $\boldsymbol{A}$ clockwise from $\boldsymbol{a_l}$ to $\boldsymbol{a_u}$, then points of $\boldsymbol{B}$ clockwise from $\boldsymbol{b_u}$ to $\boldsymbol{b_l}$.**
- **$\boldsymbol{\Theta(n)}$**: $a_i$ and $b_j$ each move one way only, at most once around their hull, $O(1)$ per step.

<img src="assets/lec2.0-hull-merge.png" alt="Merging CH(A) and CH(B): the vertical line L between them, the crossings y(1,1) and y(1,2) on L, and the upper tangent a4-b2 and lower tangent a3-b5 in red" style="zoom:40%;" />

The dots on $L$ are crossings $y(i, j)$; red: the two tangents.

> Example:
>
> - upper: $(a_1, b_1) \to (a_1, b_2) \to (a_5, b_2) \to (a_4, b_2)$
> - lower: $(a_1, b_1) \to (a_1, b_5) \to (a_2, b_5) \to (a_3, b_5)$
> - hull: $a_3, a_4, b_2, b_4, b_5$, so $a_1, a_2, a_5, b_1$ drop out

```python
def get_y(L, a, b):                    # y where segment ab crosses the line x = L
    return a[1] + (b[1] - a[1]) * (L - a[0]) / (b[0] - a[0])

def walk(p, s, t):                     # p[s], p[s+1], ..., p[t], cyclically
    return [p[(s + d) % len(p)] for d in range((t - s) % len(p) + 1)]

def merge(a, b):                       # CH(A), CH(B) clockwise, A left of B
    na, nb = len(a), len(b)
    i1 = max(range(na), key=lambda i: a[i][0])   # a_1: max x in A
    j1 = min(range(nb), key=lambda j: b[j][0])   # b_1: min x in B
    L = (a[i1][0] + b[j1][0]) / 2                # separating vertical line
    y = lambda i, j: get_y(L, a[i], b[j])
    i, j = i1, j1                                # upper tangent: max y(i, j)
    while True:
        if y(i, (j + 1) % nb) > y(i, j):   j = (j + 1) % nb   # b_j clockwise
        elif y((i - 1) % na, j) > y(i, j): i = (i - 1) % na   # a_i counterclockwise
        else: break
    iu, ju = i, j
    i, j = i1, j1                                # lower tangent: min y(i, j)
    while True:
        if y(i, (j - 1) % nb) < y(i, j):   j = (j - 1) % nb   # b_j counterclockwise
        elif y((i + 1) % na, j) < y(i, j): i = (i + 1) % na   # a_i clockwise
        else: break
    return walk(a, i, iu) + walk(b, ju, j)       # a_l → a_u, then b_u → b_l

def convex_hull_recursion(p):          # p sorted by x: call with sorted(points), once
    if len(p) <= 2: return p
    return merge(convex_hull_recursion(p[:len(p) // 2]), convex_hull_recursion(p[len(p) // 2:]))
```

## 2. Selection

### 2.1 Rank and Order Statistics

- $S$: an array of $n$ numbers, **all distinct** (for simplicity).
- ==**$\boldsymbol{i}$-th order statistic**== of $S$: sort $S = s_{(1)}, s_{(2)}, \dots, s_{(n)}$ and pick **$\boldsymbol{s_{(i)}}$**.
  - the **$\boldsymbol{i}$-th smallest** = the element of ==**rank $\boldsymbol{i}$**==
- Special cases:
  1. $i = 1$: minimum
  2. $i = n$: maximum
  3. $i = \lfloor \frac{n+1}{2} \rfloor$: ==**lower median**==, e.g. 4 in $1, 2, \dots, 8$
  4. $i = \lceil \frac{n+1}{2} \rceil$: ==**upper median**==, e.g. 5 in $1, 2, \dots, 8$
     - for odd $n$ the same element as the lower median (4 in $1, 2, \dots, 7$)
- ==**Selection**==: `select(S, i)` = **the $\boldsymbol{i}$-th smallest element of a list $\boldsymbol{S}$**.
- Sorting first costs $\Theta(n \log n)$, more than needed: the order of the other elements is irrelevant.

  → goal **$\boldsymbol{\Theta(n)}$**

> [!NOTE]
>
> **Q. A running group of the 5 smallest seen so far finds the 5th smallest in $\boldsymbol{\Theta(n)}$. Can we use the same trick to find the median?** *(pre-lecture)*
>
> ❌: the group must hold $k = \frac{n}{2}$ elements, a size growing with $n$ → $O(k)$ per element → $O(nk) = \Theta(n^2)$, worse than sorting.

### 2.2 Partition

- $S$: an unsorted list of $n$ **distinct** numbers, ==**pivot**== $x \in S$.
- ==**Partition**==: `partition(S, x)` $= [B, x, A]$:
  - $B$: unsorted list of the numbers $< x$
  - $A$: unsorted list of the numbers $> x$
- One scan: **$\boldsymbol{\Theta(n)}$**.
- **$\boldsymbol{k = |B| + 1}$ is the rank of $\boldsymbol{x}$.**

```text
    k − 1 elements              n − k elements
┌────────────────────┬──────┬────────────────────┐
│     B: all < x     │  x   │     A: all > x     │
└────────────────────┴──────┴────────────────────┘
                      rank k
```

> Example: $S = [7, 21, 2, 78, 5, 8, 9, 3]$, $x = 8$ → $B = [7, 2, 5, 3]$, $A = [21, 78, 9]$:
>
> - $x$ is the 5th smallest
> - the 7th smallest must be in $A$, as its 2nd smallest ($7 - 5 = 2$): 21

> Duplicates (DPV): split around $v$ into $S_L$ ($< v$), $S_v$ ($= v$), $S_R$ ($> v$):
>
> $$
> \operatorname{select}(S, i) = \begin{cases}\operatorname{select}(S_L, i) & i \le |S_L|\\ v & |S_L| < i \le |S_L| + |S_v|\\ \operatorname{select}(S_R,\ i - |S_L| - |S_v|) & i > |S_L| + |S_v|\end{cases}
> $$

### 2.3 D&C Selection

- **Idea**: partition around a pivot, then recurse into **only the side** holding rank $i$:

```python
def select(s, i, pick):                # element of rank i (1-based) in s, distinct elements
    x = pick(s)                        # pivot rule: first, random, median of medians
    B = [y for y in s if y < x]        # partition(s, x) = [B, x, A]: Θ(n)
    A = [y for y in s if y > x]
    k = len(B) + 1                     # rank of x
    if k == i: return x
    if k > i:  return select(B, i, pick)        # rank i lies among the k − 1 in B
    return select(A, i - k, pick)               # B and x are the k smallest
```

- **Correct**, by where rank $i$ lies:

  $$
  \text{rank } i \text{ of } S = \begin{cases} x & k = i\\ \text{rank } i \text{ of } B & k > i\text{: the } i \text{ smallest are all in } B\\ \text{rank } i - k \text{ of } A & k < i\text{: } B \text{ and } x \text{ are the } k \text{ smallest}\end{cases}
  $$
- **Cost**, with the answer in the larger side:

  $$
  T(n) = T(\max(|B|, |A|)) + \Theta(n)
  $$

  - **worst case**, the pivot always the min or the max:

    $$
    T(n) = T(n - 1) + \Theta(n) = \Theta(n^2)
    $$

  - "typical lucky" case, $\max(|B|, |A|) \le 0.9n$:

    $$
    T(n) \le T(0.9n) + \Theta(n) = T(\frac{n}{1.11}) + \Theta(n)
    $$

- **Kept side $\boldsymbol{\le \rho n}$ for a fixed $\boldsymbol{\rho < 1}$ → $\boldsymbol{T(n) = \Theta(n)}$**: one call per level, costs shrinking geometrically:

  $$
  T(n) \le cn + c\rho n + c\rho^2 n + \cdots + T(1) \le \frac{cn}{1 - \rho} = \Theta(n)
  $$

- Can we enforce this?
  1. **deterministically**: median of medians
  2. with **high probability**: random pivots

> [!NOTE]
>
> **Q. `QuickSelect(A, k)` returns the $\boldsymbol{k}$-th smallest element of $\boldsymbol{A}$, always pivoting on the first element of the current array.** *(Berkeley CS170 HW2)*
>
> **(a) Trace `QuickSelect(A, 6)` on $\boldsymbol{A = [12, 78, 13, 1, 97, 45, 48, 26, 85, 100, 78]}$.**
>
> **48**:
>
> | Pivot | $\boldsymbol{B}$ (smaller) | Rank of pivot | Next |
> |---|---|---|---|
> | 12 | $[1]$ | 2 | $6 > 2$: rank $6 - 2 = 4$ in $[78, 13, 97, 45, 48, 26, 85, 100, 78]$ |
> | 78 | $[13, 45, 48, 26]$ | 5 | $4 < 5$: rank 4 in $B$ |
> | 13 | $[\,]$ | 1 | rank $4 - 1 = 3$ in $[45, 48, 26]$ |
> | 45 | $[26]$ | 2 | rank $3 - 2 = 1$ in $[48]$ |
> | 48 | $[\,]$ | 1 | $= 1$: **48** |
>
> **(b) What is its worst-case running time? Give an input that attains it.**
>
> **$\boldsymbol{\Theta(n^2)}$**, attained by $k = \frac n2$ on $1, 2, \dots, \frac n2 - 1, n, n - 1, \dots, \frac n2$:
>
> - pivots on the increasing part: each the min of what is left
> - then on the decreasing part: each the max of what is left
> - one element removed per call
>
> $$
> T(n) = T(n - 1) + \Theta(n) = \Theta(n^2)
> $$

### 2.4 Median of Medians: $\Theta(n)$ Worst Case

- Pivot rule, picking $x$ **cleverly**:
  1. divide $S$ into $\frac{n}{5}$ columns of 5
  2. sort each column, larger elements on top: $O(1)$ per column → $\Theta(n)$
  3. $M$ = the set of column medians, $|M| = \frac{n}{5}$
  4. $x$ = `select(M, |M|/2)`: the ==**median of medians**==, in $T(\frac{n}{5})$
- **Lemma: $\boldsymbol{|A|, |B| \le \frac{7n}{10}}$**, up to floors, which never change the answer.

```text
 ?   ?   ?   A   A   A   A     ↑ larger
 ?   ?   ?   A   A   A   A
 B   B   B   x   A   A   A     ← medians
 B   B   B   B   ?   ?   ?
 B   B   B   B   ?   ?   ?
└─────────┘     └─────────┘
medians < x     medians > x
```

Columns drawn sorted by their medians (the algorithm never sorts them): A = surely $> x$, B = surely $< x$, ? = unknown.

*Proof*, counting the sure elements:

- each column with a median $\ge x$ has **3 elements $\boldsymbol{\ge x}$**: its median and the 2 above it

$$
\begin{aligned}
x = \text{median of } M \implies\ & \ge \frac{n}{10} \text{ columns with a median} \ge x && (\text{half of the } \tfrac n5)\\
\implies\ & \ge 3 \cdot \frac{n}{10} = \frac{3n}{10} \text{ elements} \ge x\\
\implies\ & |B| \le n - \frac{3n}{10} = \frac{7n}{10}\\
\text{symmetrically:}\ & |A| \le \frac{7n}{10}
\end{aligned}
$$

> The slides state $\frac14 n < |A|, |B| < \frac34 n$ for $n > 200$: the same count, rounded.

```python
def median_of_medians(s):              # pivot rule: Θ(n) + T(n/5)
    if len(s) <= 5:
        return sorted(s)[(len(s) - 1) // 2]
    medians = [sorted(s[j:j + 5])[2] for j in range(0, len(s) - 4, 5)]  # full columns
    return select(medians, (len(medians) + 1) // 2, median_of_medians)
```

- `select(s, i, median_of_medians)`: each call costs:
  - $\Theta(n)$: columns, partition
  - $T(\frac{n}{5})$: pivot
  - $T(\frac{7n}{10})$: the kept side

  $$
  T(n) \le T\Big(\frac n5\Big) + T\Big(\frac{7n}{10}\Big) + c_0 n, \qquad \frac15 + \frac{7}{10} = \frac{9}{10} < 1
  $$

- **Lemma** (**prove by induction or using the recursion tree**): this recurrence $\Rightarrow$ $T(n) \le cn$ for all $n$, for some constant $c$.
  - partition alone reads all $n$ elements → **$\boldsymbol{T(n) = \Theta(n)}$**

*Proof* by induction on $n$:

- assume $T(k) \le ck$ for $k < n$ (IH)
- $c$ large enough for the small cases

$$
\begin{aligned}
T(n) &\le \frac{cn}{5} + \frac{7cn}{10} + c_0 n && \text{(IH)}\\
&= cn - \Big(\frac{c}{10} - c_0\Big)n\\
&\le cn && (\text{choose } c \ge 10c_0)
\end{aligned}
$$

> The slides run this induction on $T(\frac n5) + T(\frac{3n}{4}) + c_0 n$ for $n > 200$: $\frac15 + \frac34 = \frac{19}{20}$, so $c \ge 20c_0$.

- Recursion tree: a node of size $m$ has children of sizes $\frac m5$ and $\frac{7m}{10}$:

  $$
  \begin{aligned}
  \text{cost of level } j + 1 &\le \frac{9}{10} \cdot \text{cost of level } j && (\tfrac15 + \tfrac{7}{10} = \tfrac{9}{10})\\
  T(n) &\le c_0 n \sum_{j \ge 0} \Big(\frac{9}{10}\Big)^j = 10c_0 n
  \end{aligned}
  $$

> [!NOTE]
>
> **Q. Median of medians with other group sizes:** *(CMU 15-451 notes, Stanford online theory problems, MIT 6.046 Quiz 1)*
>
> - **What happens with $\boldsymbol{\frac{n}{k}}$ groups of an odd size $\boldsymbol{k}$?**
>
>   - at least half of the $\frac nk$ columns have a median $\ge x$, each with $\frac{k+1}{2}$ elements $\ge x$
>   - symmetrically below $x$
>
>   $$
>   \begin{aligned}
>   \#\{\ge x\},\ \#\{\le x\} &\ge \frac{n}{2k} \cdot \frac{k+1}{2} = \frac{(k+1)n}{4k}\\
>   \text{kept side} &\le n - \frac{(k+1)n}{4k} = \frac{(3k - 1)n}{4k}\\
>   T(n) &\le T\Big(\frac nk\Big) + T\Big(\frac{(3k - 1)n}{4k}\Big) + O(n)\\
>   \frac1k + \frac{3k - 1}{4k} &= \frac{3k + 3}{4k} < 1 \iff k > 3
>   \end{aligned}
>   $$
>
> - **Is it still $\boldsymbol{O(n)}$ with groups of 7?**
>
>   ✅: $\frac17 + \frac57 = \frac67 < 1$ → $\Theta(n)$
>
> - **With $\boldsymbol{\frac{n}{3}}$ groups of 3?**
>
>   ❌:
>
>   $$
>   \begin{aligned}
>   \frac13 + \frac23 = 1 \implies\ & \text{every level costs } \Theta(n)\\
>   \implies\ & O(n\log n) \text{ only, not linear}
>   \end{aligned}
>   $$

### 2.5 Selection in Two Sorted Lists

> [!NOTE]
>
> **Q. (DPV 2.22) You are given two sorted lists of size $\boldsymbol{m}$ and $\boldsymbol{n}$. Give an $\boldsymbol{O(\log m + \log n)}$ time algorithm for computing the $\boldsymbol{k}$th smallest element in the union of the two lists.** *(HW2, 2024 HW2)*
>
> - **Idea**: compare $a[\lfloor \frac{k}{2} \rfloor]$ with $b[\lceil \frac{k}{2} \rceil]$, two positions summing to $k$ (past the end: $+\infty$).
>   - the smaller one and everything before it in its list rank below $k$ → drop them, and $k$ halves
>
> ```python
> def kth_smallest(a, b, k):             # a, b sorted; 1 <= k <= len(a) + len(b)
>     INF = float('inf')
>     la = lb = 0                        # a[la:], b[lb:] still in play
>     while True:
>         if la == len(a): return b[lb + k - 1]
>         if lb == len(b): return a[la + k - 1]
>         if k == 1: return min(a[la], b[lb])
>         i, j = k // 2, k - k // 2      # i + j = k
>         x = a[la + i - 1] if la + i <= len(a) else INF   # past the end: +inf
>         y = b[lb + j - 1] if lb + j <= len(b) else INF
>         if x > y: lb, k = lb + j, k - j    # drop b's first j
>         else:     la, k = la + i, k - i    # drop a's first i
> ```
>
> - **Correct**, by ranks in the merged order, ties: $a$ first:
>   - $x$: $a$'s $i$-th remaining element, $y$: $b$'s $j$-th, $i + j = k$
>   - dropping $d$ elements that rank below the target lowers its rank by $d$
>
>   **Case 1**
>
>   $$
>   \begin{aligned}
>   x \le y \implies\ & \text{before } x\text{: only } a\text{'s first } i - 1,\ b\text{'s first } j - 1 && (b\text{'s rest} \ge y \ge x)\\
>   \implies\ & \operatorname{rank}(x) \le (i - 1) + (j - 1) + 1 = k - 1\\
>   \implies\ & \text{drop } a\text{'s first } i
>   \end{aligned}
>   $$
>
>   **Case 2**
>
>   $$
>   \begin{aligned}
>   x > y \implies\ & \text{before } y\text{: only } a\text{'s first } i - 1,\ b\text{'s first } j - 1 && (a\text{'s rest} \ge x > y)\\
>   \implies\ & \operatorname{rank}(y) \le k - 1\\
>   \implies\ & \text{drop } b\text{'s first } j
>   \end{aligned}
>   $$
>
> - **Cost**:
>
>   $$
>   \begin{aligned}
>   \text{time} &= O(\log k) && (O(1) \text{ per step, } k \to \lfloor \tfrac{k}{2} \rfloor \text{ or } \lceil \tfrac{k}{2} \rceil)\\
>   &\subseteq O(\log(m + n)) && (k \le m + n)\\
>   &\subseteq O(\log m + \log n) && (\log(m + n) \le 1 + \log m + \log n)
>   \end{aligned}
>   $$

### 2.6 Using Linear-Time Selection

> [!NOTE]
>
> **Q. Summarize observations $\boldsymbol{x_1, \dots, x_n \in \mathbb R}$ by one number: their median $\boldsymbol{\mu_1}$ or their mean $\boldsymbol{\mu_2}$.** *(DPV 2.21)*
>
> **(a) Show that the median minimizes $\boldsymbol{\sum_{i=1}^{n} \lvert x_i - \mu \rvert}$. Assume $\boldsymbol{n}$ odd. Hint: for any $\boldsymbol{\mu \ne \mu_1}$, moving $\boldsymbol{\mu}$ slightly to the left or to the right decreases the sum.**
>
> For $\mu \ne \mu_1$, move $\mu$ by a small $\varepsilon$ toward $\mu_1$:
>
> - the $\ge \frac{n+1}{2}$ points beyond $\mu$ on that side get $\varepsilon$ closer
> - the $\le \frac{n-1}{2}$ others get $\varepsilon$ farther
>
> $$
> \begin{aligned}
> \text{the sum changes by} \le\ & -\frac{n+1}{2}\varepsilon + \frac{n-1}{2}\varepsilon = -\varepsilon\\
> \implies\ & \text{only } \mu_1 \text{ can be the minimum}
> \end{aligned}
> $$
>
> **(b) Show that the mean minimizes $\boldsymbol{\sum_{i=1}^{n} (x_i - \mu)^2}$, e.g. by proving the identity below for every $\boldsymbol{\mu \in \mathbb R}$.**
>
> $$
> \sum_{i=1}^{n} (x_i - \mu)^2 = \sum_{i=1}^{n} (x_i - \mu_2)^2 + n(\mu - \mu_2)^2
> $$
>
> $$
> \begin{aligned}
> \sum_{i=1}^{n} (x_i - \mu)^2 &= \sum_{i=1}^{n} \big((x_i - \mu_2) + (\mu_2 - \mu)\big)^2\\
> &= \sum_{i=1}^{n} (x_i - \mu_2)^2 + 2(\mu_2 - \mu)\sum_{i=1}^{n} (x_i - \mu_2) + n(\mu_2 - \mu)^2\\
> &= \sum_{i=1}^{n} (x_i - \mu_2)^2 + n(\mu - \mu_2)^2
> \end{aligned}
> $$
>
> - the cross term is $0$, as $\sum_{i=1}^{n} x_i = n\mu_2$
> - $n(\mu - \mu_2)^2 \ge 0$, zero only at $\mu = \mu_2$ → the minimum
>
> **(c) $\boldsymbol{\mu_\infty}$ minimizes $\boldsymbol{\max_{1 \le i \le n} \lvert x_i - \mu \rvert}$. Show that it can be computed in $\boldsymbol{O(n)}$.**
>
> - $a = \min_{1 \le i \le n} x_i$, $b = \max_{1 \le i \le n} x_i$: one scan finds them, $O(n)$
>
> $$
> \begin{aligned}
> & \max_{1 \le i \le n} \lvert x_i - \mu \rvert = \max(\mu - a,\ b - \mu) && \text{(farthest: the min or the max)}\\
> \implies\ & \mu_\infty = \frac{a + b}{2} && \text{(smallest where the two are equal)}
> \end{aligned}
> $$

> [!NOTE]
>
> **Q. Distinct $\boldsymbol{x_1, \dots, x_n}$ have positive weights $\boldsymbol{w_1, \dots, w_n}$ with $\boldsymbol{\sum_{i=1}^{n} w_i = W}$.**
>
> **A weighted median is an $\boldsymbol{x_k}$ such that the $\boldsymbol{x_i < x_k}$ weigh at most $\boldsymbol{\frac W2}$ in total, and so do the $\boldsymbol{x_i > x_k}$. There are at most two.**
>
> **Compute all weighted medians in $\boldsymbol{O(n)}$ worst-case time.** *(Stanford online theory problems)*
>
> - $L$, $R$: the weight already dropped below and above
> - **Idea**: the median as pivot, keeping the half that holds the answer:
>   1. $m$ = the median of $S$ by `select`, partition $S$ into $S_<$, $S_>$
>   2. $W_L = L + w(S_<)$, $W_R = R + w(S_>)$, then:
>
>      $$
>      \begin{cases} m \text{ is a weighted median} & W_L \le \frac W2,\ W_R \le \frac W2\\ \text{recurse on } S_< \text{ with } R \leftarrow W_R + w_m & W_L > \frac W2\\ \text{recurse on } S_> \text{ with } L \leftarrow W_L + w_m & W_R > \frac W2 \end{cases}
>      $$
> - **Correct**:
>
>   $$
>   \begin{aligned}
>   W_L > \frac W2 \implies\ & \text{every element} \ge m \text{ has more than } \frac W2 \text{ below it}\\
>   \implies\ & \text{none of them is a weighted median}
>   \end{aligned}
>   $$
>
> - **Cost**, half of the elements dropped per round:
>
>   $$
>   T(n) = T(\frac{n}{2}) + O(n) = O(n)
>   $$
>
> - **The second**, if any, is a neighbor of the first in sorted order: its predecessor or successor
>   - each found by one scan and tested in $O(n)$

> [!NOTE]
>
> **Q. $\boldsymbol{A}$ holds $\boldsymbol{n}$ distinct comparable elements, and $\boldsymbol{\operatorname{rank}(a) = \lvert \{e \in A : e \le a\} \rvert}$. Let $\boldsymbol{1 \le i < j \le n}$.** *(CMU 15-451 notes, Stanford CS161 HW4)*
>
> **(a) Output every element whose rank lies in $\boldsymbol{[i, j]}$, in $\boldsymbol{O(n)}$.**
>
> 1. $x_i$ = `select(A, i)`, $x_j$ = `select(A, j)`: $O(n)$ each, worst case
> 2. one scan outputs every $e$ with $x_i \le e \le x_j$, unsorted: $O(n)$
>
> **(b) Can you return the elements strictly between the $\boldsymbol{i}$-th and the $\boldsymbol{j}$-th smallest, in sorted order, in deterministic worst-case $\boldsymbol{O(n)}$?**
>
> (a), then sort the $m = j - i - 1$ elements it outputs:
>
> $$
> O(n + m\log m)
> $$
>
> - ❌ in general:
>   - add sentinels $-\infty$ and $+\infty$, then take $i = 1$, $j = n + 2$
>
>   $$
>   \begin{aligned}
>   \text{(b) in } O(n) \implies\ & \text{any } n \text{ elements sorted with } O(n) \text{ comparisons}\\
>   \implies\ & \text{below the } \Omega(n\log n) \text{ lower bound for comparison sorting}
>   \end{aligned}
>   $$
>
> - ✅ when $j - i = O(\frac{n}{\log n})$: $m\log m = O\big(\frac{n}{\log n} \cdot \log n\big) = O(n)$

## 3. Randomized Selection

- ==**Randomized (probabilistic) algorithm**==: one that **flips coins**:
  - decisions based on the outcome of flipping multifaceted coins, e.g. choose $r \in \{1, \dots, k\}$ w.p. $\frac1k$

  → **on the same input**, different executions may have **different running times and different outputs**

- **We can build much simpler algorithms that are efficient, but we lose certainty.**

### 3.1 Good Pivots

- Which $x$ make partition balanced, $\max(|A|, |B|) \le \frac34 n$? Those in the **middle half**:

```text
S in increasing order:
┌────────────┬────────────────────────┬────────────┐
│    bad     │          good          │    bad     │
└────────────┴────────────────────────┴────────────┘
     n/4                2n/4               n/4
```

- Choosing any of these $\frac n2$ elements as $x$ is OK → a uniformly random $x$ is **good w.p. $\boldsymbol{p = \frac12}$**.
- Independent trials, each a success w.p. $p$, and $\tau$ = # trials until the first success:

  $$
  \begin{aligned}
  E[\tau] =\ & p \cdot 1 && (\text{the first trial succeeds: } \tau = 1)\\
  & + (1 - p)(1 + E[\tau]) && \text{(it fails: one trial used, the same situation again)}\\
  \implies\ & E[\tau] = \frac1p
  \end{aligned}
  $$

- $p = \frac12$ → **2 trials on average**, like a fair coin tossed until heads.

> [!NOTE]
>
> **Q. Partition around a pivot chosen uniformly at random, the elements distinct.** *(Stanford online quiz 2, Stanford online quiz 3, Stanford online final)*
>
> **(a) For a constant $\boldsymbol{0 < \alpha < \frac12}$: with what probability are both sides at least $\boldsymbol{\alpha}$ times the original size?**
>
> **$\boldsymbol{1 - 2\alpha}$**: the pivot's rank must avoid the lowest $\alpha n$ and the highest $\alpha n$.
>
> **(b) Randomized selection looks for the median, and $\boldsymbol{\frac12 < \alpha < 1}$ is a constant. With what probability is the subarray holding the median at most $\boldsymbol{\alpha}$ times the original size after the first partition?**
>
> **$\boldsymbol{2\alpha - 1}$**:
>
> $$
> \begin{aligned}
> \text{median's side} \le \alpha n \iff\ & \text{larger side} \le \alpha n && \text{(it holds the median)}\\
> \iff\ & \text{pivot's rank} \in [(1 - \alpha)n,\ \alpha n]\\
> \implies\ & P = \frac{(2\alpha - 1)n}{n} = 2\alpha - 1
> \end{aligned}
> $$
>
> **(c) For a constant $\boldsymbol{0 < \alpha < 1}$, every call of randomized selection throws out at least a $\boldsymbol{1 - \alpha}$ fraction of the remaining elements before it recurses. At most how many recursive calls are made?**
>
> $$
> \begin{aligned}
> 1 \le\ & \text{size after } t \text{ calls} && \text{(each call has at least 1)}\\
> \le\ & \alpha^t n && (\text{each call keeps} \le \alpha \text{ of it})\\
> \implies\ & t \le \log_{1/\alpha} n = -\frac{\log n}{\log\alpha}
> \end{aligned}
> $$

### 3.2 Las Vegas: Retry Until Balanced

- Repeat picking a random pivot $x$ until `partition(S, x)` is "**adequately**" balanced: both $|A|, |B| \le \frac34 n$.
- Then recurse as before.

```python
import random
def random_select(s, i, max_tries=None):        # None: Las Vegas; 200: Monte Carlo
    tries = 0
    while True:                                 # random pivots until balanced
        x = random.choice(s)
        B = [y for y in s if y < x]
        A = [y for y in s if y > x]
        tries += 1
        if max(len(B), len(A)) <= 3 * len(s) / 4: break   # good: prob >= 1/2
        if tries == max_tries: return None                 # Monte Carlo: failure
    k = len(B) + 1
    if k == i: return x
    if k > i:  return random_select(B, i, max_tries)
    return random_select(A, i - k, max_tries)
```

- ==**$\boldsymbol{\bar T(n)}$**==: the average time for the **worst-case input**, averaged over the coin flips.
- Each trial is one partition, costing $cn$, and the kept side has $\le \frac{3n}{4}$ elements:

  $$
  \begin{aligned}
  \bar T(n) =\ & \bar T\Big(\frac{3n}{4}\Big) + E[\#\text{trials}] \cdot cn\\
  =\ & \bar T\Big(\frac{3n}{4}\Big) + 2cn && (E[\#\text{trials}] = 2)\\
  \implies\ & \bar T(n) \le 8cn = \Theta(n) && \Big(2cn \cdot \frac{1}{1 - \frac34}\Big)
  \end{aligned}
  $$

- **Always solves the problem**, with average time $O(n)$.
- **But no guarantee on actual time!**

### 3.3 Monte Carlo: At Most 200 Tries

- Try **at most 200** random $x$ until both $|A|, |B| \le \frac34 n$ (`random_select(s, i, 200)`), then:

  $$
  \begin{cases}\text{recurse as before} & \text{a good } x \text{ found}\\ \textbf{stop and declare failure} & \text{200 bad tries}\end{cases}
  $$

- When successful, the worst-case time:

  $$
  T(n) = T\Big(\frac{3n}{4}\Big) + 200 \cdot cn = \Theta(n)
  $$

- **Always terminates within $\boldsymbol{O(n)}$, but finds a solution with some probability**, computed by Markov's inequality.

### 3.4 Markov's Inequality

- ==**Markov's inequality**==, for a random variable $\tau \ge 0$ and $a > 0$:

  $$
  P(\tau \ge a) \le \frac{E[\tau]}{a}, \qquad P\big(\tau \ge a E[\tau]\big) \le \frac1a
  $$

  - it bounds how likely $\tau$ is to be much larger than its average, knowing only $E[\tau]$

*Proof.*

$$
\begin{aligned}
& a \cdot \mathbf 1\{\tau \ge a\} \le \tau && \text{(every outcome, as } \tau \ge 0)\\
\implies\ & a P(\tau \ge a) \le E[\tau] && \text{(take expectations)}
\end{aligned}
$$

> [!NOTE]
>
> **Q. In the randomized alg for Selection, $\boldsymbol{\tau}$ = # steps to succeed, $\boldsymbol{E[\tau] = 2}$.** *(slide question)*
>
> - **What is the probability that I will need more than 100 steps?**
>
>   $$
>   P(\tau > 100) = P(\tau > 50E[\tau]) \le \frac{1}{50}
>   $$
>
> - **With at most 200 tries per round: what is the prob of success of any round? The prob. an event that takes on average 2 steps to take $\boldsymbol{100 \times 2}$ steps?**
>
>   $$
>   \begin{aligned}
>   P(\text{a round fails}) =\ & P(\tau > 200)\\
>   =\ & P(\tau > 100E[\tau]) \le \frac{1}{100} && \text{(Markov)}\\
>   \implies\ & \textbf{success w.p. } \boldsymbol{\ge \frac{99}{100}}
>   \end{aligned}
>   $$

## 4. Randomized Matrix Checking

### 4.1 Testing $D = 0$ with a Random Vector

- **Testing equality of binary matrices using randomization**, with **arithmetic mod 2**:
  - $0 + 0 = 0$, $0 + 1 = 1$, $1 + 1 = 0$
  - **$\boldsymbol{-1 \equiv 1 \pmod 2}$** → replacing $-1$ by $+1$ gives the same result: $1 - 1 + 1 \equiv 1 + 1 + 1 \equiv 1$
  
- Test for an $n \times n$ binary $D$:
  1. pick a **random** binary vector $r$: $P(r_j = 1) = P(r_j = 0) = \frac12$, independently
  2. declare "$D = 0$" iff $Dr = 0$: $\Theta(n^2)$, never wrong when $D = 0$
  
- **$\boldsymbol{D \ne 0}$ → $\boldsymbol{P(Dr = 0) \le \frac12}$**.

*Proof.*

$$
\begin{aligned}
D \ne 0 \implies\ & \text{some row } d_i \ne 0, \text{ with } m \ge 1 \text{ ones} && (\text{every } -1 \text{ replaced by } +1)\\
\implies\ & (Dr)_i = \sum_{j:\, d_{ij} = 1} r_j \bmod 2 && (\text{a sum of } m \text{ fair bits})\\
\implies\ & P\big((Dr)_i = 0\big) = \frac12\\
\implies\ & P(Dr = 0) \le \frac12 && (Dr = 0 \text{ needs } (Dr)_i = 0)
\end{aligned}
$$

> [!NOTE]
>
> **Q. we sum mod 2 a fixed number (the # of 1s in the $\boldsymbol{i}$th row) of numbers that are 0 or 1 with prob $\boldsymbol{\frac12}$ (the elements of $\boldsymbol{r}$). Check that the result is 0 or 1 with equal prob.** *(slide exercise)*
>
> - $r_1, \dots, r_m$: $m \ge 1$ independent fair bits, $\text{sum} = r_1 + \dots + r_m \bmod 2$
> - fix $r_1, \dots, r_{m-1}$, and let $s = r_1 + \dots + r_{m-1} \bmod 2$
>
> $$
> \begin{aligned}
> \text{sum} \equiv s + r_m \equiv 0 \iff\ & r_m = s\\
> \implies\ & P(\text{sum} \equiv 0) = P(r_m = s) = \frac12 && (\text{for every } s)\\
> \implies\ & P(\text{sum} \equiv 1) = \frac12
> \end{aligned}
> $$

- In general, with the rank taken mod 2:

  $$
  P(Dr = 0) = 2^{-\operatorname{rank}(D)} \le \frac12
  $$

> The slides state $\frac14$ for any two nonzero rows and $(\frac12)^k$ for $k$ nonzero rows:
>
> - true only for rows linearly independent mod 2
> - two equal nonzero rows are caught or missed together, $P(Dr = 0) = \frac12$

### 4.2 Freivalds' Algorithm

- **Checking matrix multiplication**: binary $n \times n$ matrices $A, B, C$, **arithmetic ops mod 2**: is $AB = C$ (yes or no)?
  - computing $AB$ costs:
    1. $O(n^3)$ by the definition
    2. $O(n^{\log_2 7})$ by Strassen
    3. $O(n^{2.376})$ by Coppersmith–Winograd
  - testing $X = Y$ by $Xr = Yr \pmod 2$ is testing $Dr = 0$ for $D = X - Y$:
    - it **fails** when $X \ne Y$ but $Xr = Yr$, w.p. $\le \frac12$
- ==**Freivalds' algorithm**== (slides: "Frievald's"):
  1. choose a random binary vector $r$
  2. if **$\boldsymbol{A(Br) = Cr \pmod 2}$**, output "yes", else "no"
- **$\boldsymbol{\Theta(n^2)}$**: 3 matrix–vector products $Br$, $A(Br)$, $Cr$, never the product $AB$.
- **One-sided error**:
  - **if $\boldsymbol{AB \ne C}$, then $\boldsymbol{P(A(Br) \ne Cr) \ge \frac12}$**, since $A(Br) - Cr = Dr$ for $D = AB - C \ne 0$
  - "no": always right, $r$ witnesses $AB \ne C$
  - "yes": wrong w.p. $\le \frac12$
- **$\boldsymbol{k}$ tests, "yes" only if all say "yes"**: $\Theta(kn^2)$ time, $P(\text{error}) \le (\frac12)^k$.

```python
import numpy as np
def freivalds(A, B, C, k=10):          # is AB = C (mod 2)? k independent tests
    n = len(A)
    for _ in range(k):
        r = np.random.randint(0, 2, n)               # random binary vector
        if np.any(A @ (B @ r) % 2 != C @ r % 2):     # 3 matrix-vector products: Θ(n²)
            return False               # "no": always right
    return True                        # "yes": wrong w.p. <= (1/2)^k
```

> [!NOTE]
>
> **Q. Given the coefficients of $\boldsymbol{p}$ and $\boldsymbol{q}$ (degree $\boldsymbol{n}$) and of $\boldsymbol{r}$ (degree $\boldsymbol{2n}$), test whether $\boldsymbol{p \cdot q = r}$.** *(MIT 6.046 Quiz 1)*
>
> **(a) Give an $\boldsymbol{O(n)}$ randomized test that always says YES if $\boldsymbol{p \cdot q = r}$, and says NO with probability $\boldsymbol{\ge \frac12}$ otherwise.**
>
> Pick $x$ uniformly from $\{1, \dots, 4n\}$, and answer YES iff $p(x)q(x) = r(x)$.
>
> - each value in $O(n)$ by Horner's rule, e.g. $p(x) = p_0 + x\big(p_1 + \cdots + x(p_{n-1} + x\,p_n)\big)$: $n$ multiplications, $n$ additions
>
> **(b) Prove the first property.**
>
> Equal polynomials agree at every point.
>
> **(c) Prove the second. Hint: a nonzero polynomial of degree $\boldsymbol{d}$ has at most $\boldsymbol{d}$ roots.**
>
> $$
> \begin{aligned}
> s = r - pq \ne 0 \implies\ & \text{at most } 2n \text{ roots} && (\text{degree} \le 2n)\\
> \implies\ & P(s(x) = 0) \le \frac{2n}{4n} = \frac12 && (4n \text{ choices of } x)
> \end{aligned}
> $$
>
> **(d) Make the error at most $\boldsymbol{\varepsilon}$, and give the running time in terms of $\boldsymbol{n}$ and $\boldsymbol{\frac1\varepsilon}$.**
>
> Repeat $m = \lceil \log_2 \frac1\varepsilon \rceil$ times with independent $x$'s, and answer YES only if every test says YES:
>
> $$
> P(\text{wrong YES}) \le 2^{-m} \le \varepsilon, \qquad \text{time } O\Big(n\log\frac1\varepsilon\Big)
> $$
>
> Freivalds' idea for polynomials: a random point instead of a random vector, one-sided error, amplified by repetition.

## 5. Monte Carlo and Las Vegas

### 5.1 Two Types of Randomized Algorithms

| | ==**Monte Carlo**== | ==**Las Vegas**== |
|---|---|---|
| bounded running time | ✅ fixed max # steps: runs in **polynomial time** | ❌ no guarantee on the max # steps: runs in **expected polynomial** time |
| always correct | ❌ might not find the answer: $P[\text{correct}] \ge p_0 > 0$, **independent of $\boldsymbol{n}$** | ✅ always finds the answer |
| how to use | answer **check**able → **repeat if necessary until you find a correct answer** | stop it after a multiple of $E[T]$ → Monte Carlo |
| examples | `finding_a_mc`, `random_select(s, i, 200)`, `freivalds` | `finding_a_lv`, `random_select(s, i)`, randomized quicksort |

> Freivalds' algorithm is Monte Carlo with one-sided error: only its "no" is certain
>
> → repeating $k$ times, not checking, makes the error small

### 5.2 Finding an 'a'

- Input: an array of $n \ge 2$ elements, half 'a's and half 'b's.
- Output: the location of an 'a'.
- Each uniformly random pick is an 'a' w.p. $\frac12$:

```python
def finding_a_mc(arr, k):              # Monte Carlo: try k times
    for _ in range(k):
        i = random.randrange(len(arr))
        if arr[i] == 'a': return i
    return None                        # nil
def finding_a_lv(arr):                 # Las Vegas: until an 'a' is found
    while True:
        i = random.randrange(len(arr))
        if arr[i] == 'a': return i
```

- `finding_a_mc`: **$\boldsymbol{T(n) \le k}$**, $P[\text{success}] = 1 - (\frac12)^k$ ($> \frac12$ for $k \ge 2$).
- `finding_a_lv`: always succeeds, **$\boldsymbol{E[T(n)] = 2}$**, but $T(n)$ has no bound: $P(T(n) > t) = (\frac12)^t$ for every $t$.

### 5.3 Converting Between Las Vegas and Monte Carlo

- Markov for the running time $T$ with **$\boldsymbol{a = 3E[T]}$**:

  $$
  P(T \ge 3E[T]) \le \frac{E[T]}{3E[T]} = \frac13
  $$

- Example: a Las Vegas algorithm A1 with $E[T] \le n^2$:
  - A1 finds the correct answer within $3n^2$ steps w.p. $\ge \frac23$:

    $$
    P(T \ge 3n^2) \le \frac{E[T]}{3n^2} \le \frac{n^2}{3n^2} = \frac13
    $$

  - A2 = stop A1 if nothing is found after $3n^2$ steps → **A2 is Monte Carlo**:
    - always terminates
    - right answer w.p. $\ge \frac23$
- In general, stopping after $c \cdot E[T]$ steps fails w.p. $\le \frac1c$.
- Monte Carlo → Las Vegas, for checkable answers: rerun until an answer checks out, $\frac{1}{p_0}$ runs on average.

> [!NOTE]
>
> **Q. A randomized algorithm succeeds with probability $\boldsymbol{p}$, $\boldsymbol{0 < p < 1}$, and $\boldsymbol{0 < \varepsilon < 1}$ is small. How many independent runs ensure that at least one succeeds with probability at least $\boldsymbol{1 - \varepsilon}$?** *(Stanford online final)*
>
> All $r$ runs fail w.p. $(1 - p)^r$:
>
> $$
> (1 - p)^r \le \varepsilon \iff r \ge \frac{\log\varepsilon}{\log(1 - p)}
> $$
>
> - any log base: both logs are negative
> - $\ln(1 - p) \le -p$ → $r = \frac1p\ln\frac1\varepsilon$ runs suffice

> [!NOTE]
>
> **Q. A Las Vegas algorithm is always correct, with a random running time. A Monte Carlo algorithm is wrong with some probability.**
>
> **A population $\boldsymbol{P}$ of $\boldsymbol{n}$ dogwalkers has a strict majority of experienced ones. `is_experienced(P, p)` has every other walker rate $\boldsymbol{p}$ by `walk_and_rate`, $\boldsymbol{O(1)}$ each, and returns True iff at least $\boldsymbol{\frac{n-1}{2}}$ rate $\boldsymbol{p}$ experienced: it is correct and costs $\boldsymbol{\Theta(n)}$.**
>
> ```python
>     def find_experienced_1(P):
>         while True:
>             p = random.choice(P)
>             if is_experienced(P, p): return p
>     def find_experienced_2(P):
>         for _ in range(100):
>             p = random.choice(P)
>             if is_experienced(P, p): return p
>         return P[0]
>     def find_experienced_3(P):
>         random.shuffle(P)                  # Θ(n)
>         for p in P:
>             if is_experienced(P, p): return p
> ```
>
> **For each algorithm: Monte Carlo or Las Vegas? Its expected and worst-case running times, and the tightest bound on the probability that it returns an experienced walker?** *(Stanford CS161 HW3)*
>
> | Alg | Type | Expected | Worst case | $\boldsymbol{P(\textbf{experienced})}$ |
> |---|---|---|---|---|
> | 1 | Las Vegas | $\Theta(n)$: success w.p. $> \frac12$ per try → $< 2$ tries | unbounded | $1$ |
> | 2 | Monte Carlo | $\Theta(n)$ | $\Theta(n)$: $\le 100$ tests | $\ge 1 - 2^{-100}$ |
> | 3 | Las Vegas | $\Theta(n)$: the first experienced walker is at position $\frac{n+1}{e+1} < 2$ on average | $\Theta(n^2)$: up to $n - e + 1 \approx \frac n2$ tests | $1$ |
>
> - $e$ = # experienced $> \frac n2$ → a random walker is experienced w.p. $\frac en > \frac12$
> - Algorithm 2 = Algorithm 1 stopped after 100 tries: Las Vegas → Monte Carlo

## 6. Quicksort

### 6.1 Algorithm and Partition

- ==**Quicksort**==: D&C, sorts **in place** (like insertion sort, unlike mergesort):
  1. Divide: pick as pivot **some** element $x$ of the array, partition around it: $[B, x, A]$
     - e.g. the **1st element** for **basic quicksort**
  2. Conquer: recursively sort $B$ and $A$
  3. Combine: trivial
- **Key: linear-time partitioning**, in place:
  - `partition(s, low, high)` rearranges `s[low..high]` into $[B, x, A]$ around $x$ = `s[low]`
  - it returns $x$'s final index:

```python
def partition(s, low, high):           # pivot x = s[low]; rearranges s[low..high]
    x, i = s[low], low
    for j in range(low + 1, high + 1):
        if s[j] <= x:                  # grow the "≤ x" part
            i += 1
            s[i], s[j] = s[j], s[i]
    s[low], s[i] = s[i], s[low]        # x to its final position i
    return i

def quick_sort(s, low, high, randomized=False):  # sorts s[low..high]: quick_sort(s, 0, n - 1)
    if low < high:
        if randomized:                 # pivot: a uniformly random element
            r = random.randint(low, high)
            s[low], s[r] = s[r], s[low]
        q = partition(s, low, high)    # s[low..q-1] ≤ s[q] < s[q+1..high]
        quick_sort(s, low, q - 1, randomized)
        quick_sort(s, q + 1, high, randomized)
```

- **Invariant** of the scan, $O(n)$ for $n$ elements:

```text
   low      low+1..i       i+1..j−1       j..high
┌───────┬──────────────┬──────────────┬──────────────┐
│   x   │     ≤ x      │     > x      │  unscanned   │
└───────┴──────────────┴──────────────┴──────────────┘
```

- Trace on $[6, 10, 13, 5, 8, 3, 2, 11]$, $x = 6$:

```text
          s[0..7]                   i   step
           6 10 13  5  8  3  2 11   0   start, x = 6
j = 3      6  5 13 10  8  3  2 11   1   5 ≤ 6: swap s[1], s[3]
j = 5      6  5  3 10  8 13  2 11   2   3 ≤ 6: swap s[2], s[5]
j = 6      6  5  3  2  8 13 10 11   3   2 ≤ 6: swap s[3], s[6]
end        2  5  3  6  8 13 10 11   3   swap s[0], s[3] → q = 3
```

$j = 1, 2, 4, 7$: $s[j] > 6$, no swap.

Result: $B = [2, 5, 3]$, $x = 6$, $A = [8, 13, 10, 11]$.

- Quicksort splits as selection does (partition, $\Theta(n)$), but recurses on **both** sides.
  - mergesort is the opposite: a trivial split, then a $\Theta(n)$ merge

> In practice, a great general-purpose sort:
>
> - typically over twice as fast as mergesort
> - it benefits from **code tuning** and behaves well with caching and virtual memory

### 6.2 Worst, Best and Lucky Cases

- **Worst case**: extreme imbalance, one side gets all $n - 1$ elements (**arithmetic series**):

  $$
  T(n) = \Theta(n) + T(n - 1) + T(0) = \Theta(n^2)
  $$

  - e.g. the 1st-element pivot on a **sorted or reverse-sorted** input

- **Best case** (**for intuition only!**): **fully balanced**, $x$ = median, as mergesort:

  $$
  T(n) = 2T(\frac{n}{2}) + \Theta(n) = \Theta(n \log n)
  $$

  - forced on every input by the exact median, `select(s, (n + 1) // 2, median_of_medians)`
    - it costs only $\Theta(n)$ → worst case $\Theta(n \log n)$
- **With some luck**: bounded imbalance, still $\Theta(n \log n)$:

> [!NOTE]
>
> **Q. What if the split is always $\boldsymbol{\frac{1}{10} : \frac{9}{10}}$?**
>
> **$\boldsymbol{T(n) = T(\frac{1}{10}n) + T(\frac{9}{10}n) + \Theta(n)}$**
>
> **What is the solution to this recurrence?** *(quicksort tutorial)*
>
> **$\boldsymbol{\Theta(n \log n)}$**, by the recursion tree:
>
> - the child sizes add up to $\frac{n}{10} + \frac{9n}{10} = n$ → every complete level costs $cn$
> - $\log_{10} n$ levels on the shortest path, $\log_{10/9} n$ on the longest
>
> $$
> \begin{aligned}
> & cn\log_{10} n \le T(n) \le cn\log_{10/9} n + O(n)\\
> \implies\ & T(n) = \Theta(n \log n)\text{: Lucky!}
> \end{aligned}
> $$
>
> - any fixed split $\alpha : (1 - \alpha)$, $0 < \alpha < 1$: $\Theta(n \log n)$, only the base of the log changes

> [!NOTE]
>
> **Q. The recursion depth of quicksort is the maximum number of successive recursive calls before it hits a base case, i.e. the number of the last level of its recursion tree.**
>
> **It is random, set by the pivots.** *(Stanford online quiz 2)*
>
> **(a) Suppose every call on $\boldsymbol{k}$ elements passes each of its two recursive calls between $\boldsymbol{\alpha k}$ and $\boldsymbol{(1 - \alpha)k}$ elements, for a constant $\boldsymbol{0 < \alpha < \frac12}$. Which levels of the recursion tree can hold leaves? Give the range of depths $\boldsymbol{d}$.**
>
> - fewest levels: always following the smaller side, $\alpha^d n = 1$
> - most levels: always following the larger side, $(1 - \alpha)^d n = 1$
>
> $$
> \begin{aligned}
> & \log_{1/\alpha} n \le d \le \log_{1/(1 - \alpha)} n\\
> \iff\ & -\frac{\log n}{\log\alpha} \le d \le -\frac{\log n}{\log(1 - \alpha)}
> \end{aligned}
> $$
>
> **(b) What are its minimum and maximum possible values?**
>
> **$\boldsymbol{\Theta(\log n)}$ and $\boldsymbol{\Theta(n)}$**:
>
> - minimum: every pivot the median → halves, as in mergesort: $\log_2 n$ levels
> - maximum: every pivot the min or the max → one element fewer per level: $n - 1$ levels

> [!NOTE]
>
> **Q. Suppose we alternate lucky, unlucky, lucky, unlucky, lucky, ….**
>
> **$\boldsymbol{L(n) = 2U(\frac{n}{2}) + \Theta(n)}$ lucky**
>
> **$\boldsymbol{U(n) = L(n - 1) + \Theta(n)}$ unlucky**
>
> **How can we make sure we are usually lucky?** *(quicksort tutorial)*
>
> - solving, by substituting $U$:
>
>   $$
>   \begin{aligned}
>   L(n) &= 2\big(L(\frac{n}{2} - 1) + \Theta(\frac{n}{2})\big) + \Theta(n)\\
>        &= 2L(\frac{n}{2} - 1) + \Theta(n)\\
>        &= \Theta(n \log n) && \text{(master theorem, case 2: Lucky!)}
>   \end{aligned}
>   $$
>
> - an unlucky split between lucky ones costs only a constant factor
> - **usually lucky: partition around a random element** → randomized quicksort

> [!NOTE]
>
> **Q. Plot a recursion tree and compute an asymptotically tight solution to the recurrence relation**
>
> **$\boldsymbol{T(n) \le T(n - d) + T(d) + kn}$ for sufficiently large $\boldsymbol{n}$, $\boldsymbol{O(1)}$ for sufficiently small $\boldsymbol{n}$,**
>
> **where $\boldsymbol{d \ge 1}$ and $\boldsymbol{k > 0}$ are constants.** *(DDA6050 A1)*
>
> - recursion tree: a path of $\lfloor \frac{n}{d} \rfloor$ levels, each with a constant leaf $T(d)$:
>
> ```text
> kn
> ├── T(d) = O(1)
> └── k(n − d)
>     ├── T(d) = O(1)
>     └── k(n − 2d)
>         ├── T(d) = O(1)
>         └── ⋯
>             └── T(n mod d) = O(1)
> ```
>
> $$
> \begin{aligned}
> T(n) &\le \sum_{j=0}^{\lfloor n/d \rfloor - 1} k(n - jd) + \Big\lfloor \frac nd \Big\rfloor T(d) + T(n \bmod d) && \text{(sum of the levels)}\\
>      &\le kn \cdot \frac nd + O(n) = O(n^2) && (k, d \text{ constants})
> \end{aligned}
> $$
>
> - tight, with equality:
>
>   $$
>   \begin{aligned}
>   T(n) \ge\ & \Big\lfloor \frac{n}{2d} \Big\rfloor \cdot \frac{kn}{2} && \text{(the first } \lfloor \tfrac{n}{2d} \rfloor \text{ levels cost} \ge \tfrac{kn}{2} \text{ each)}\\
>   =\ & \Omega(n^2)\\
>   \implies\ & \boldsymbol{T(n) = \Theta(n^2)} && (\text{with } O(n^2))
>   \end{aligned}
>   $$
>
> - quicksort splitting off a **constant** $d$ elements: still $\Theta(n^2)$
> - $\Theta(n \log n)$ needs a constant **fraction** on each side

### 6.3 Randomized Quicksort

- ==**Randomized quicksort**==: **partition around a random element** (`quick_sort(s, 0, n - 1, randomized=True)`):
  1. running time **independent of the input order**
  2. **no assumptions** about the input distribution
  3. **no specific input** elicits the worst-case behavior
  4. the worst case, still $\Theta(n^2)$, is determined **only by the random-number generator**
- $\bar T(n) = E[T(n)]$: the expected time, where $T(n)$ = the random running time on an input of size $n$.
- ==**Indicator random variables**==, one per split $k = 0, \dots, n - 1$:
  - $X_k = \mathbf 1\{\text{partition generates a } k : (n - k - 1) \text{ split}\}$
  - $E[X_k] = P(X_k = 1) = \frac1n$: the pivot's rank is uniform, all splits equally likely (distinct elements)
  - exactly one $X_k = 1$, so

    $$
    T(n) = \sum_{k=0}^{n-1} X_k\big(T(k) + T(n-k-1) + \Theta(n)\big)
    $$

$$
\begin{aligned}
E[T(n)] &= \sum_{k=0}^{n-1} E\big[X_k\big(T(k) + T(n-k-1) + \Theta(n)\big)\big] && \text{(linearity)}\\
        &= \sum_{k=0}^{n-1} E[X_k]\, E\big[T(k) + T(n-k-1) + \Theta(n)\big] && (X_k \text{ independent})\\
        &= \frac1n\sum_{k=0}^{n-1} E[T(k)] + \frac1n\sum_{k=0}^{n-1} E[T(n-k-1)] + \Theta(n) && (E[X_k] = \tfrac1n)\\
        &= \frac2n\sum_{k=0}^{n-1} E[T(k)] + \Theta(n) && \text{(equal sums)}\\
        &= \frac2n\sum_{k=2}^{n-1} E[T(k)] + \Theta(n) && (k = 0, 1 \text{ into } \Theta(n))
\end{aligned}
$$

- **Prove $\boldsymbol{E[T(n)] \le an\log n}$** for a constant $a > 0$, by substitution, with the fact

  $$
  \sum_{k=2}^{n-1} k\log k \le \frac12 n^2\log n - \frac18 n^2
  $$

  1. base: choose $a$ large enough that $an\log n$ dominates $E[T(n)]$ for small $n \ge 2$
  2. step, assuming $E[T(k)] \le ak\log k$ for $2 \le k < n$ (IH):

     $$
     \begin{aligned}
     E[T(n)] &\le \frac2n\sum_{k=2}^{n-1} ak\log k + \Theta(n) && \text{(IH)}\\
             &\le \frac{2a}{n}\Big(\frac12 n^2\log n - \frac18 n^2\Big) + \Theta(n) && \text{(fact)}\\
             &= an\log n - \Big(\frac{an}{4} - \Theta(n)\Big) && \text{(desired − residual)}\\
             &\le an\log n && \text{(if } \tfrac{an}{4} \text{ dominates the } \Theta(n))
     \end{aligned}
     $$

- Every run costs at least the best case, $\Omega(n \log n)$ → **$\boldsymbol{\bar T(n) = \Theta(n \log n)}$**.

> [!NOTE]
>
> **Q. Use fact: $\boldsymbol{\sum_{k=2}^{n-1} k\log k \le \frac12 n^2\log n - \frac18 n^2}$ (exercise).** *(quicksort tutorial)*
>
> Split at $m = \lceil \frac{n}{2} \rceil$; the $k = 1$ term is 0:
>
> $$
> \begin{aligned}
> \sum_{k=1}^{n-1} k\log k &\le \sum_{k=1}^{m-1} k(\log n - 1) + \sum_{k=m}^{n-1} k\log n && (k < \tfrac n2\text{: } \log k \le \log n - 1)\\
>                          &= \log n\sum_{k=1}^{n-1} k - \sum_{k=1}^{m-1} k\\
>                          &\le \frac{n(n-1)}{2}\log n - \frac12 \cdot \frac n2\Big(\frac n2 - 1\Big) && (m \ge \tfrac n2)\\
>                          &= \frac12 n^2\log n - \frac18 n^2 - \Big(\frac12 n\log n - \frac n4\Big)\\
>                          &\le \frac12 n^2\log n - \frac18 n^2 && (n \ge 2 \Rightarrow \tfrac12 n\log n \ge \tfrac n4)
> \end{aligned}
> $$

> Retrying the random pivot until it is good (middle half, 2 tries on average):
>
> - each level of the recursion tree costs $\le 2cn$ on average
> - depth $\le \log_{4/3} n$ → $O(n \log n)$ too

> [!NOTE]
>
> **Q. Randomized quicksort, with $\boldsymbol{X}$ = the number of comparisons.** *(TAMU CSCE 411 final)*
>
> **(1) The expected running time is given by the sum below. Show that $\boldsymbol{E[X] = O(n\log n)}$, explaining each step.**
>
> $$
> E[X] = \sum_{i=1}^{n-1}\sum_{k=1}^{n-i}\frac{2}{k+1}
> $$
>
> $$
> \begin{aligned}
> E[X] &< \sum_{i=1}^{n-1}\sum_{k=1}^{n}\frac{2}{k} && \text{(more terms, each larger)}\\
>      &= 2(n - 1)H_n && (H_n = 1 + \tfrac12 + \dots + \tfrac1n)\\
>      &= O(n\log n) && (H_n \le 1 + \ln n)
> \end{aligned}
> $$
>
> - the sum itself, with $X_{ij} = \mathbf 1\{z_i, z_j \text{ compared}\}$:
>   - compared at most once: one of them is the pivot, and a pivot joins neither side
>
>   $$
>   \begin{aligned}
>   E[X] &= E\Big[\sum_{1 \le i < j \le n} X_{ij}\Big]\\
>   &= \sum_{1 \le i < j \le n} P(z_i, z_j \text{ compared}) && \text{(linearity of expectation)}\\
>   &= \sum_{i=1}^{n-1}\sum_{j=i+1}^{n}\frac{2}{j - i + 1} && \text{(2)}\\
>   &= \sum_{i=1}^{n-1}\sum_{k=1}^{n-i}\frac{2}{k+1} && (k = j - i)
>   \end{aligned}
>   $$
>
> **(2) $\boldsymbol{z_i}$ is the $\boldsymbol{i}$-th smallest element of the input, and $\boldsymbol{Z_{ij} = \{z_i, z_{i+1}, \dots, z_j\}}$. The first pivot selected from $\boldsymbol{Z_{ij}}$ decides whether $\boldsymbol{z_i}$ and $\boldsymbol{z_j}$ are compared. Why?**
>
> - $p$: the first pivot from $Z_{ij}$
> - before $p$, every pivot is $< z_i$ or $> z_j$: all of $Z_{ij}$ stays in one subarray, uncompared
>
> **Case 1**
>
> $$
> \begin{aligned}
> p = z_i \text{ or } z_j \implies\ & p \text{ is compared with every element of its subarray}\\
> \implies\ & z_i, z_j \text{ compared}
> \end{aligned}
> $$
>
> **Case 2**
>
> $$
> \begin{aligned}
> p = z_k,\ i < k < j \implies\ & z_i \text{ and } z_j \text{ go to different sides}\\
> \implies\ & z_i, z_j \text{ never compared}
> \end{aligned}
> $$
>
> - each of the $j - i + 1$ elements of $Z_{ij}$ is equally likely to be $p$:
>
>   $$
>   P(z_i, z_j \text{ compared}) = P(p = z_i \text{ or } z_j) = \frac{2}{j - i + 1}
>   $$

> [!NOTE]
>
> **Q. $\boldsymbol{n}$ keys and $\boldsymbol{n}$ locks, each of a unique size, are jumbled together in one array of $\boldsymbol{2n}$ items. Every key opens exactly one lock.**
>
> **You can't compare two keys, nor two locks: you can only insert a key into a lock and see whether it is too small, too big, or a perfect fit. Match every key to its lock.** *(Berkeley CS170 2025 HW2)*
>
> **(a) A lock has $\boldsymbol{r}$ keys too small for it. Using $\boldsymbol{O(n)}$ key–lock comparisons, reduce the problem to matching $\boldsymbol{r}$ keys with their $\boldsymbol{r}$ locks and $\boldsymbol{n - r - 1}$ keys with their $\boldsymbol{n - r - 1}$ locks.**
>
> Partition twice, as quicksort does: $2n - 1$ comparisons.
>
> 1. try every key in the lock ($n$): its matching key $k$, the $r$ keys too small, the $n - r - 1$ too big
> 2. try $k$ in every other lock ($n - 1$): the $r$ locks smaller than $k$, the $n - r - 1$ bigger
>
> A small key fits only a small lock → two independent subproblems.
>
> **(b) Using (a), design a randomized algorithm that takes the array and returns the $\boldsymbol{n}$ matching key–lock pairs. Show that its expected running time $\boldsymbol{A(n)}$ satisfies the recurrence below.**
>
> $$
> A(n) = \frac1n\sum_{r=0}^{n-1}\big(A(r) + A(n - r - 1)\big) + (2n - 1)
> $$
>
> Randomized quicksort on both sets: pick the lock uniformly at random, apply (a), recurse on both subproblems.
>
> $$
> \begin{aligned}
> A(n) &= (2n - 1) + E\big[A(r) + A(n - r - 1)\big] && \text{((a), then both subproblems)}\\
> &= \frac1n\sum_{r=0}^{n-1}\big(A(r) + A(n - r - 1)\big) + (2n - 1) && (\text{each } r \text{ w.p. } \tfrac1n)
> \end{aligned}
> $$

### 6.4 Expected Time vs Average-Case Complexity

> [!NOTE]
>
> **Q. How much time it takes?** *(slide question)*
>
> - Worst case: ==$\Theta(n^2)$==, best case: ==$\Theta(n \log n)$==, average case: ==$\Theta(n \log n)$==
> - **Average w.r.t. what? What is random?**
>
>   - $x$ random → the algorithm's coin flips
>   - $x$ fixed → the input order
>
> - **How about the average execution time if $\boldsymbol{x}$ is selected with uniform prob?**
>
>   The **algorithm's coin flips** are random, the input fixed:
>
>   $$
>   \begin{aligned}
>   & \text{the expected time } \bar T(n) \text{ does not depend on the order of elements}\\
>   \implies\ & \boldsymbol{\bar T(n) = \Theta(n \log n)} \textbf{ for all inputs of size } \boldsymbol{n}\\
>   \implies\ & \textbf{random selection of } \boldsymbol{x} \textbf{ makes no input worse}\\
>   \implies\ & \textbf{an adversary choosing the elements of the array cannot hurt us}\\
>   & \text{(it cannot increase the average time)}
>   \end{aligned}
>   $$
>
> - **Does it make a difference if I always choose $\boldsymbol{x}$ to be the 1st element?**
>
>   ✅: a deterministic algorithm → only the **input** can be random:
>
>   - all $n!$ orders equally likely → the same analysis gives $\Theta(n \log n)$
>     - the **average complexity** of quicksort, our first average-case analysis
>   - but bad inputs exist: an adversary picks a sorted array → $\Theta(n^2)$ on every run

### 6.5 Quickselect

> [!NOTE]
>
> **Q. Given an unsorted array, we want to find the median of this array.** *(DDA6050 A1)*
>
> **(a). Adapt the algorithm of the quick sort (which randomly selects a pivot) and find an efficient approach to solve the above task. "Efficient" is in the sense that you do not need to sort the whole array in most cases.**
>
> - ==**Quickselect**==: partition around a random pivot as randomized quicksort does, then continue **only in the side holding rank $\boldsymbol{i}$**:
>   - $i = \lfloor \frac{n+1}{2} \rfloor$
>   - for even $n$, the mean of ranks $\frac n2$ and $\frac n2 + 1$ if that median is wanted
>
> ```python
> def quickselect(s, i):                 # element of rank i (1-based), in place
>     low, high = 0, len(s) - 1
>     while True:                        # the tail recursion as a loop
>         r = random.randint(low, high)  # random pivot
>         s[low], s[r] = s[r], s[low]
>         q = partition(s, low, high)
>         k = q - low + 1                # rank of the pivot in s[low..high]
>         if k == i: return s[q]
>         if k > i: high = q - 1         # keep B
>         else: low, i = q + 1, i - k    # keep A: k elements dropped below
> ```
>
> **(b). Analyze the time complexity of the best, average and worst case and auxiliary space.**
>
> - **best $\boldsymbol{\Theta(n)}$**: the first pivot is the median, one partition
> - **worst $\boldsymbol{\Theta(n^2)}$**: every pivot is the min or max of what is left: $n + (n - 1) + \dots + \frac n2 = \Theta(n^2)$
> - **average $\boldsymbol{\Theta(n)}$**:
>   - a pivot is good w.p. $\frac12$ → on average 2 partitions shrink the array to $\le \frac{3n}{4}$
>   - the expectation of a sum is the sum of the expectations
>
>   $$
>   E[T(n)] \le E\Big[T\Big(\frac{3n}{4}\Big)\Big] + 2cn \le 8cn
>   $$
>
> - **auxiliary space $\boldsymbol{O(1)}$**: `partition` works in place, and the loop replaces the recursion
>   - written recursively: the stack is up to $n$ deep → $O(n)$ in the worst case

> [!NOTE]
>
> **Q. True or false?** *(MIT 6.046 Quiz 1, MIT 6.046 final)*
>
> **(a) If divide-and-conquer convex hull merged in $\boldsymbol{\Theta(n^2)}$ (for instance, a $\boldsymbol{\Theta(n^2)}$ way to find the two tangents), it would run in $\boldsymbol{\Theta(n^2\log n)}$.**
>
> ❌:
>
> $$
> \begin{aligned}
> T(n) &= 2T(\frac{n}{2}) + \Theta(n^2)\\
> &= \Theta(n^2) && (\text{master theorem, case 3: } n^2 \text{ above } n^{\log_2 2} = n)
> \end{aligned}
> $$
>
> - regularity: $2(\frac n2)^2 = \frac12 n^2$
> - the level costs shrink geometrically, $n^2, \frac{n^2}{2}, \frac{n^2}{4}, \dots, n$ → the root's merge dominates, no $\log n$ factor
>
> **(b) Quicksort that uses linear-time median finding to run in worst-case $\boldsymbol{O(n\log n)}$ needs $\boldsymbol{\Theta(n)}$ auxiliary space.**
>
> ❌: $O(\log n)$ suffices.
>
> - the exact median halves every call → quicksort's recursion is $\log_2 n$ deep
> - median of medians can run in place: the group medians swapped into one block
>   - its own recursion: $O(\log n)$ deep
>
> **(c) An algorithm succeeds iff both of its two steps succeed. If the steps succeed with probabilities $\boldsymbol{p_1}$ and $\boldsymbol{p_2}$, the algorithm succeeds with probability $\boldsymbol{p_1p_2}$.**
>
> ❌, unless the steps are independent: in general,
>
> $$
> \max(0,\ p_1 + p_2 - 1) \le P(\text{both succeed}) \le \min(p_1, p_2)
> $$
>
> **(d) To run in expected $\boldsymbol{\Theta(n\log n)}$, "paranoid" quicksort, which redraws the pivot until the split is good, must require both sides to hold at least $\boldsymbol{\frac14}$ of the elements.**
>
> ❌: any constant fraction $\alpha < \frac12$ works.
>
> - a random pivot leaves both sides $\ge \alpha n$ w.p. $1 - 2\alpha$ → $\frac{1}{1 - 2\alpha}$ tries on average, a constant
>
>   $$
>   T(n) \le T(\alpha n) + T\big((1 - \alpha)n\big) + O(n) = \Theta(n\log n)
>   $$

## 7. Integer and Matrix Multiplication

### 7.1 Integer Multiplication

- Multiply two $n$-bit numbers $x$, $y$: input size $n$ = the # bits.
- **The usual way**: add $n$ shifted copies of $x$, one per bit of $y$, $O(n)$ each → **$\boldsymbol{O(n^2)}$**.
- **Recursion** on the bits of $y$:
  - $x \cdot \lfloor \frac{y}{2} \rfloor$: $n$ bits $\times$ $(n - 1)$ bits
  - $\times 2$ (a left shift) and $+x$: $O(n)$

  $$
  x \cdot y = \begin{cases} 2\big(x \cdot \lfloor \frac{y}{2} \rfloor\big) & y \text{ even}\\ x + 2\big(x \cdot \lfloor \frac{y}{2} \rfloor\big) & y \text{ odd} \end{cases}
  \qquad T(n) = T(n-1) + O(n) = O(n^2)
  $$

> [!NOTE]
>
> **Q. Recursive multiplication: each call halves $\boldsymbol{y}$, with at most one $\boldsymbol{n}$-bit addition per level. Which recurrence correctly describes $\boldsymbol{T(n)}$: A. $\boldsymbol{T(n-1) + O(1)}$, B. $\boldsymbol{T(n-1) + O(n)}$, C. $\boldsymbol{2T(n-1) + O(n)}$, D. $\boldsymbol{T(\frac{n}{2}) + O(n)}$?** *(pre-lecture)*
>
> **B**:
>
> - halving $y$ removes only **one bit** → size $n - 1$, not $\frac{n}{2}$: D ❌
> - one recursive call per level: C ❌
> - one $O(n)$ addition per level, not $O(1)$: A ❌

> [!NOTE]
>
> **Q. How long does the recursive multiplication algorithm (page 24) take to multiply an $\boldsymbol{n}$-bit number by an $\boldsymbol{m}$-bit number? Justify your answer.** *(DPV 1.7)*
>
> **$\boldsymbol{O(nm)}$**, recursing on the $m$-bit number $y$:
>
> - $m$ calls, one per bit of $y$
> - each: a shift and $\le 1$ addition on numbers of $\le n + m$ bits, $O(n + m)$
>   - $m$ such calls: $O(m(n + m))$
> - with the shorter number as $y$, $m \le n$: $O(n)$ per call
>
> $$
> \begin{aligned}
> & T(n, m) = T(n, m - 1) + O(n),\quad T(n, 1) = O(n)\\
> \implies\ & T(n, m) = O(nm)
> \end{aligned}
> $$

- **Smart**: D&C on halves of $\frac n2$ bits.
  - additions and multiplications by powers of 2 (left shifts) cost $O(n)$

  $$
  \begin{gathered}
  x = 2^{n/2}x_L + x_R, \quad y = 2^{n/2}y_L + y_R\\
  \Rightarrow\; xy = 2^n x_L y_L + 2^{n/2}(x_L y_R + x_R y_L) + x_R y_R
  \end{gathered}
  $$

  - 4 products of $\frac n2$ bits: no gain (master theorem, case 1: $f = O(n^{2 - \varepsilon})$):

    $$
    T(n) = 4T(\frac{n}{2}) + O(n) = O(n^2)
    $$

- ==**Gauss's trick**== (Karatsuba's algorithm): **3 multiplications of $\boldsymbol{\frac n2}$-bit numbers**, $x_L y_L$, $x_R y_R$, $(x_L + x_R)(y_L + y_R)$:

  $$
  x_L y_R + x_R y_L = (x_L + x_R)(y_L + y_R) - x_L y_L - x_R y_R
  $$

  $$
  \begin{gathered}
  T(n) = 3T(\frac{n}{2}) + O(n) = O(n^{\log_2 3}) \approx O(n^{1.59})\\
  \text{master theorem, case 1: } f = O(n^{\log_2 3 - \varepsilon})
  \end{gathered}
  $$

- **The number of subproblems drives the running time**: $4^{\log_2 n} = n^2$ leaves → $3^{\log_2 n} = n^{\log_2 3}$.

```python
def multiply(x, y):                    # integers >= 0, n bits
    n = max(x.bit_length(), y.bit_length())
    if n <= 1:
        return x * y                   # 1-bit product
    m = n // 2
    xl, xr = x >> m, x & ((1 << m) - 1)          # x = xl·2^m + xr
    yl, yr = y >> m, y & ((1 << m) - 1)
    p1 = multiply(xl, yl)
    p2 = multiply(xr, yr)
    p3 = multiply(xl + xr, yl + yr)              # 3 products, not 4
    return (p1 << 2 * m) + ((p3 - p1 - p2) << m) + p2   # shifts, adds: O(n)
```

> $x_L + x_R$ may have $\frac n2 + 1$ bits: precisely $T(n) \le 3T(\frac n2 + 1) + O(n)$, the same big-$O$.

> [!NOTE]
>
> **Q. Use the divide-and-conquer integer multiplication algorithm to multiply the two binary integers $\boldsymbol{10011011}$ and $\boldsymbol{10111010}$.** *(DPV 2.1)*
>
> $x = 10011011_2 = 155$, $y = 10111010_2 = 186$; split at 4 bits:
>
> $$
> x_L = 1001_2 = 9, \quad x_R = 1011_2 = 11, \qquad y_L = 1011_2 = 11, \quad y_R = 1010_2 = 10
> $$
>
> The 3 recursive products, each computed the same way on 4- or 5-bit numbers:
>
> $$
> \begin{gathered}
> P_1 = x_Ly_L = 99, \qquad P_2 = x_Ry_R = 110\\
> P_3 = (x_L + x_R)(y_L + y_R) = 20 \cdot 21 = 420
> \end{gathered}
> $$
>
> $$
> \begin{aligned}
> xy &= 2^8P_1 + 2^4(P_3 - P_1 - P_2) + P_2\\
>    &= 25344 + 3376 + 110 = 28830 = 111000010011110_2
> \end{aligned}
> $$
>
> - one level down, e.g. $P_1 = 9 \cdot 11$, split at 2 bits:
>
>   $$
>   \begin{gathered}
>   9 = 10|01_2,\ 11 = 10|11_2: \quad 2 \cdot 2 = 4, \quad 1 \cdot 3 = 3, \quad (2 + 1)(2 + 3) = 15\\
>   \Rightarrow\; 2^4 \cdot 4 + 2^2(15 - 4 - 3) + 3 = 99
>   \end{gathered}
>   $$

> [!NOTE]
>
> **Q. Define $\boldsymbol{x \odot y = x^2 + xy + y^2}$. Compute $\boldsymbol{x \odot y}$ for two $\boldsymbol{n}$-digit numbers in $\boldsymbol{O(n^{\log_2 3})}$ time, without computing $\boldsymbol{x^2}$, $\boldsymbol{xy}$ or $\boldsymbol{y^2}$ separately.** *(Stanford CS161 2026 HW1)*
>
> With $x = a \cdot 10^{n/2} + b$ and $y = c \cdot 10^{n/2} + d$, Gauss's trick for $\odot$:
>
> $$
> x \odot y = (a \odot c)\,10^{n} + \big[(a + b) \odot (c + d) - a \odot c - b \odot d\big]\,10^{n/2} + b \odot d
> $$
>
> - the bracket is the middle coefficient $2ab + ad + bc + 2cd$
> - 3 recursive $\odot$'s on $\frac n2$-digit numbers + $O(n)$ additions and shifts:
>
>   $$
>   T(n) = 3T(\frac{n}{2}) + O(n) = O(n^{\log_2 3})
>   $$

### 7.2 Matrix Multiplication: Strassen

- $Z = XY$ for $n \times n$ $X, Y$: row $i$ of $X$ times column $j$ of $Y$ → $n^2$ entries $\times$ $O(n)$ → **$\boldsymbol{O(n^3)}$**:

  $$
  Z_{ij} = \sum_{k=1}^n X_{ik} Y_{kj}
  $$

- **Recursion**, blockwise with $\frac n2 \times \frac n2$ blocks, which multiply like entries, order kept ($XY \ne YX$ in general):

  $$
  XY = \begin{bmatrix} A & B\\ C & D \end{bmatrix}\begin{bmatrix} E & F\\ G & H \end{bmatrix} = \begin{bmatrix} AE + BG & AF + BH\\ CE + DG & CF + DH \end{bmatrix}
  $$

  - 8 products + $O(n^2)$ additions: no gain (master theorem, case 1: $f = O(n^{3 - \varepsilon})$):

    $$
    T(n) = 8T(\frac{n}{2}) + O(n^2) = O(n^3)
    $$

- ==**Strassen**==: **7 products** suffice:

  $$
  XY = \begin{bmatrix} P_5 + P_4 - P_2 + P_6 & P_1 + P_2\\ P_3 + P_4 & P_1 + P_5 - P_3 - P_7 \end{bmatrix}
  $$

  $$
  \begin{aligned}
  P_1 &= A(F - H) & P_5 &= (A + D)(E + H)\\
  P_2 &= (A + B)H & P_6 &= (B - D)(G + H)\\
  P_3 &= (C + D)E & P_7 &= (A - C)(E + F)\\
  P_4 &= D(G - E)
  \end{aligned}
  $$

  $$
  \begin{gathered}
  T(n) = 7T(\frac{n}{2}) + O(n^2) = O(n^{\log_2 7}) \approx O(n^{2.81})\\
  \text{master theorem, case 1: } f = O(n^{\log_2 7 - \varepsilon})
  \end{gathered}
  $$

> [!NOTE]
>
> **Q. The square of a matrix $\boldsymbol{A}$ is its product with itself, $\boldsymbol{AA}$.** *(DPV 2.27, Berkeley CS170 HW2)*
>
> **(a) Show that five multiplications suffice to square a $\boldsymbol{2 \times 2}$ matrix.**
>
> $$
> \begin{bmatrix} a & b\\ c & d \end{bmatrix}^2 = \begin{bmatrix} a^2 + bc & b(a + d)\\ c(a + d) & bc + d^2 \end{bmatrix}: \qquad a^2,\ d^2,\ bc,\ b(a + d),\ c(a + d)
> $$
>
> **(b) What is wrong with this algorithm for squaring an $\boldsymbol{n \times n}$ matrix: "divide and conquer as in Strassen's algorithm, but with 5 subproblems of size $\boldsymbol{\frac n2}$ instead of 7, thanks to (a), so the same analysis gives $\boldsymbol{O(n^{\log_2 5})}$"?**
>
> (a) relies on $bc = cb$ and $ab + bd = b(a + d)$, which fail for matrix blocks:
>
> $$
> \begin{bmatrix} A & B\\ C & D \end{bmatrix}^2 = \begin{bmatrix} A^2 + BC & AB + BD\\ CA + DC & CB + D^2 \end{bmatrix}
> $$
>
> - $BC \ne CB$ and $AB + BD \ne B(A + D)$ in general
> - the subproblems $BC$, $CB$, $AB$, … multiply two **different** matrices: they are not squarings → no $5T(\frac{n}{2})$
>
> **(c) Squaring is no easier than multiplying: if $\boldsymbol{n \times n}$ matrices can be squared in $\boldsymbol{S(n) = O(n^c)}$, any two $\boldsymbol{n \times n}$ matrices can be multiplied in $\boldsymbol{O(n^c)}$.**
>
> **i. Show that $\boldsymbol{AB + BA}$ takes $\boldsymbol{3S(n) + O(n^2)}$.**
>
> $$
> AB + BA = (A + B)^2 - A^2 - B^2
> $$
>
> **ii. For $\boldsymbol{X}$, $\boldsymbol{Y}$ of size $\boldsymbol{n \times n}$, let $\boldsymbol{A = \begin{bmatrix} \boldsymbol{X} & \boldsymbol{0}\\ \boldsymbol{0} & \boldsymbol{0} \end{bmatrix}}$ and $\boldsymbol{B = \begin{bmatrix} \boldsymbol{0} & \boldsymbol{Y}\\ \boldsymbol{0} & \boldsymbol{0} \end{bmatrix}}$. What is $\boldsymbol{AB + BA}$?**
>
> $$
> AB + BA = \begin{bmatrix} 0 & XY\\ 0 & 0 \end{bmatrix} \qquad (BA = 0)
> $$
>
> **iii. Conclude that $\boldsymbol{XY}$ takes $\boldsymbol{3S(2n) + O(n^2) = O(n^c)}$.**
>
> Read $XY$ off the top-right block of i. on $2n \times 2n$ matrices: $3S(2n) = O((2n)^c) = O(n^c)$.
>
> - one squaring also suffices:
>
>   $$
>   \begin{bmatrix} 0 & X\\ Y & 0 \end{bmatrix}^2 = \begin{bmatrix} XY & 0\\ 0 & YX \end{bmatrix} \;\Rightarrow\; XY \text{ in } S(2n) + O(n^2)
>   $$
