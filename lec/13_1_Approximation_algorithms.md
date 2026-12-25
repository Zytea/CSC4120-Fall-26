# Lec 13.1: Approximation Algorithms

## Exam Facts

### Approximation Ratio

- ==**Approximation ratio**== $a \ge 1$ of an algorithm $A$: on **every** instance $I$,

  $$
  \begin{cases}
  OPT(I) \le A(I) \le a\, OPT(I) & \text{minimization}\\
  \frac{1}{a}\, OPT(I) \le A(I) \le OPT(I) & \text{maximization}
  \end{cases}
  $$

  - ==**$\boldsymbol{a}$-approximation**== = an algorithm with ratio $a$
  - a maximization with $A(I) \ge c\, OPT(I)$ is also called a $c$-approximation, e.g. $c = \frac12$ or $1 - \varepsilon$
  - the ratio is only an **upper bound**: an algorithm with ratio 2 also has ratio 3, and may never reach 2
  - a ratio $a$ is ==**tight**== for $A$: $A$ has no smaller ratio
- **To prove a ratio**: $OPT$ is unknown → compare $A$ with a **bound $\boldsymbol{X}$ that $\boldsymbol{OPT}$ cannot pass**.

  $$
  \begin{aligned}
  \text{minimization, a lower bound:}\quad & X \le OPT,\ \ A \le aX \implies A \le a\, OPT\\
  \text{maximization, an upper bound:}\quad & X \ge OPT,\ \ A \ge \frac{X}{a} \implies A \ge \frac{OPT}{a}
  \end{aligned}
  $$

- **To disprove a ratio**: one instance where $A$ misses it.
  - one instance never proves a ratio: an instance with $A = 2\, OPT$ only rules out every ratio below 2
- ==**Approximation scheme**== $A_\varepsilon$: for **every** $\varepsilon > 0$ a $(1 + \varepsilon)$-approximation (minimization) or a $(1 - \varepsilon)$-approximation (maximization).
  - ==**PTAS**== (polynomial-time approximation scheme): polynomial in the input size $n$ for each fixed $\varepsilon$, e.g. $O(n^{1/\varepsilon})$
  - ==**FPTAS**== (fully polynomial-time): polynomial in $n$ **and** $\frac{1}{\varepsilon}$, e.g. $O(\frac{n^2}{\varepsilon})$
  - a better guarantee costs time: a smaller $\varepsilon$ means a longer run
- ==**Strongly NP-hard**== (optional): still NP-complete when all numbers are $\le p(n)$, a polynomial in the input size $n$ → **no FPTAS** unless P = NP.
  - integer costs and $OPT \le p(n)$ → an FPTAS would be exact, in time polynomial in $n$ and $p(n)$:

    $$
    \varepsilon = \frac{1}{p(n) + 1} \implies A_\varepsilon \le (1 + \varepsilon)\, OPT < OPT + 1 \implies A_\varepsilon = OPT
    $$

  - knapsack is not strongly NP-hard: with values $\le p(n)$ their sum is $V \le n\, p(n)$, so its $\Theta(nV)$ DP is polynomial
- **The course's algorithms**, each proved with its bound on $OPT$. $A$ = the value of the algorithm's solution.
  - knapsack maximizes but needs a **lower** bound: its proof bounds the loss $OPT - A_\varepsilon$ by $\varepsilon$ times the largest value

| Problem | Algorithm | Bound on $OPT$ | Guarantee | Time |
|---|---|---|---|---|
| Max cut | local search | $OPT \le$ total weight | $A \ge \frac{OPT}{2}$ | pseudo-polynomial |
| Max cut | random cut | $OPT \le$ total weight | $E[A] \ge \frac{OPT}{2}$ | $O(\lvert V \rvert)$ |
| Vertex cover | matching algorithm | $OPT \ge$ a matching's size | $A \le 2\, OPT$ | $O(\lvert V \rvert + \lvert E \rvert)$ |
| Bin packing | First Fit | $OPT \ge$ total size | $A < 2\, OPT$ | $O(n^2)$ |
| Metric TSP | tree walk | $OPT \ge$ MST weight | $A \le 2\, OPT$ | $O(\lvert E \rvert \log \lvert V \rvert)$ |
| 0/1 knapsack | FPTAS $A_\varepsilon$ | $OPT \ge$ largest value | $A_\varepsilon \ge (1 - \varepsilon)\, OPT$ | $O(\frac{n^3}{\varepsilon})$ |

### Max Cut

- ==**Max cut**==: split $V$ into $S$ and $V \setminus S$ with the largest weight $w(S)$ of edges across. Weights $\ge 0$, total $W$.
- **Bound**: $OPT \le W$, as a cut holds each edge at most once.
- ==**Local search**==: start with any $S$, then move one vertex to the other side while $w(S)$ grows.
  - **ratio 2**, at the end of every run:
    1. each vertex has at least half of its edge weight across, else moving it raises $w(S)$
    2. sum over the vertices, each edge counted at both ends, then use the bound:

       $$
       2\,(W - w(S)) \le 2\, w(S) \implies w(S) \ge \frac W2 \ge \frac{OPT}{2}
       $$

  - **number of moves**: with integer weights each move raises $w(S)$ by at least 1, and $w(S) \le W$

    $$
    \text{moves} \le \begin{cases} \lvert E \rvert & \text{unit weights: polynomial}\\ W & \text{integer weights: pseudo-polynomial} \end{cases}
    $$

    - $W$ is exponential in the number of digits, and some instances do take exponentially many moves

- ==**Random cut**==, $O(\lvert V \rvert)$: put each vertex on a random side, independently, with probability $\frac12$ each.
  - an edge is cut with probability $\frac12$: its 2 ends land in 4 equally likely ways, and 2 of them split it
  - by linearity of expectation, which needs no independence between the edges:

    $$
    E[w(S)] = \sum_{e \in E} w(e) \Pr[e \text{ is cut}] = \frac W2 \ge \frac{OPT}{2}
    $$

  - only **in expectation**, over the algorithm's random sides: a run may put every vertex on one side and cut nothing

### Vertex Cover

- ==**Vertex cover**==: a set of vertices that touches every edge. Find a smallest one, of size $OPT$.
- ==**Matching**==: a set of edges, no 2 sharing a vertex.
  
  - ==**maximal**==: no edge can be added
  - ==**maximum**==: the most edges
  - ==**perfect**==: every vertex is matched
  
  <img src="assets/lec13.1-matchings.png" alt="three matchings drawn thick: M1, M2 on the same graph, M3 on another" style="zoom:30%;" />
  
  - $M_1$ (2 edges) is maximal but not maximum, $M_2$ (3 edges) is maximum, $M_3$ is perfect
- **Bound**: every vertex cover has **at least $\boldsymbol{\lvert M \rvert}$ vertices**, for every matching $M$.
  - a cover holds an endpoint of each edge of $M$, and no 2 edges of $M$ share a vertex
- **The matching algorithm** $A$, $O(\lvert V \rvert + \lvert E \rvert)$:
  1. scan the edges, keep each edge with no endpoint taken yet, return the kept edges as a maximal matching $M$
  2. return both endpoints of every edge of $M$

  ```python
  def vertex_cover_matching(edges):    # edges = [(u, v), ...]
      cover = set()
      for u, v in edges:
          if u not in cover and v not in cover:    # (u, v) joins the maximal matching
              cover.add(u)
              cover.add(v)
      return cover
  ```

  - **a cover**: an edge with no endpoint taken could be added to $M$, but $M$ is maximal
  - **ratio 2**, by the bound:

    $$
    \lvert M \rvert \le OPT \implies A = 2\lvert M \rvert \le 2\, OPT
    $$

  > Tight: on a single edge $A$ returns 2 vertices, and 1 covers it.
  >
  > One endpoint per edge of $M$ is no cover: on the path $a$–$b$–$c$–$d$ with $M = \{bc\}$, $b$ alone leaves $cd$ uncovered.

- ==**Independent set**==: a set of vertices, no 2 adjacent.

  $$
  S \text{ is a vertex cover} \iff V \setminus S \text{ is independent} \qquad OPT_{IS} = \lvert V \rvert - OPT_{VC}
  $$

  - both sides say that no edge has its 2 ends outside $S$

  > The ratio does not carry over: on a single edge $A$ takes both endpoints, so $V \setminus S$ is empty: 0 against 1.

### Bin Packing

- ==**Bin packing**==: $n$ items of sizes $0 < a_i \le 1$, the fewest bins of capacity 1.
  - **NP-hard**: Partition reduces to it. For $k_1, \dots, k_n$ of sum $M$, take the items $k_i$ and bins of capacity $\frac M2$: 2 bins suffice $\iff$ both end exactly full $\iff$ a partition exists
- **Bound**: a bin holds at most 1, so $OPT$ bins hold at most $OPT$ in total.

  $$
  \sum_{i=1}^{n} a_i \le OPT
  $$

  > Not an equality, even rounded up: 0.6, 0.6, 0.6 sum to 1.8, but no 2 items share a bin.

- ==**First Fit**==, $O(n^2)$: for $i = 1, \dots, n$, put item $i$ into the lowest-indexed bin with room. $FF$ = its number of bins.
  - at most $n$ bins are checked per item → $O(n^2)$
- The slides' example, 0.3, 0.5, 0.8, 0.2, 0.4: 3 bins, optimal, as the sizes add up to $2.2 > 2$.

<img src="assets/g13-first-fit.svg" alt="First Fit: B1 holds 0.3, 0.5, 0.2; B2 holds 0.8; B3 holds 0.4" style="zoom:80%;" />

| item | $\boldsymbol{B_1}$ | $\boldsymbol{B_2}$ | $\boldsymbol{B_3}$ | why |
|---|---|---|---|---|
| 0.3 | 0.3 | | | new bin |
| 0.5 | 0.8 | | | fits $B_1$ |
| 0.8 | 0.8 | 0.8 | | $B_1$ would hold 1.6 |
| 0.2 | 1.0 | 0.8 | | fits $B_1$ |
| 0.4 | 1.0 | 0.8 | 0.4 | $B_1$ 1.4, $B_2$ 1.2 |

- **$\boldsymbol{FF < 2\, OPT}$**: First Fit ends with $m = FF$ bins of loads $C(B_1), \dots, C(B_m)$. $m = 1$ is optimal, so let $m \ge 2$.
  1. any 2 bins $B_i$, $B_j$ with $i < j$ hold more than 1 together: the first item $x$ of $B_j$ did not fit in $B_i$

     $$
     C(B_i) + C(B_j) \ge C(B_i) + x > 1
     $$

     <img src="assets/g131q-ff-c.svg" alt="Bin B_i with its load and the item x drawn dashed on top, passing the capacity. Bin B_j holds x as its first item" />

  2. add step 1 for the $m$ pairs $(B_1, B_2), (B_2, B_3), \dots, (B_{m-1}, B_m), (B_m, B_1)$: every bin is counted twice

     $$
     2 \sum_{i=1}^{m} C(B_i) > m
     $$

  3. by the bound, as the loads add up to the sizes:

     $$
     OPT \ge \sum_{i=1}^{n} a_i = \sum_{i=1}^{m} C(B_i) > \frac{m}{2}
     $$

  > First Fit is not optimal: 0.2, 0.1, 0.9, 0.8 uses 3 bins, and 2 suffice.
  >
  > Nor after sorting in decreasing order: 0.4, 0.4, 0.3, 0.3, 0.3, 0.3 uses 3 bins, and 2 suffice.

### Metric TSP

- ==**Metric TSP**==: a shortest ==**tour**== (a cycle through every city exactly once) in a complete graph $G = (V, E)$ whose distances obey the ==**triangle inequality**==.

  $$
  w(a, c) \le w(a, b) + w(b, c)
  $$

  - ==**general TSP**==: the distances need not obey it
  - **NP-hard**: Hamiltonian cycle on a graph $G_0 = (V, E_0)$ reduces to it, with weight 1 on $E_0$ and 2 on the other pairs
    - metric: every weight is $\le 2$, every path of 2 edges is $\ge 2$
    - $G_0$ has a Hamiltonian cycle $\iff$ $OPT = \lvert V \rvert$
- **Bound**: $MST \le OPT$, as an optimal tour minus an edge is a spanning tree.
- **The tree walk**, $O(\lvert E \rvert \log \lvert V \rvert)$:
  1. `prim` on $G$, return an MST $T$: $O(\lvert E \rvert \log \lvert V \rvert)$
  2. DFS on $T$ from a root, return the ==**full walk**==, down and back every edge: length $2\, MST$, $O(\lvert V \rvert)$
  3. keep only the first visit of each city, the ==**preorder**== of $T$ (==**shortcuts**==), return the tour $H$: $O(\lvert V \rvert)$

<img src="assets/lec13.1-tsp-mst.png" alt="(a) OPT, (b) the MST, (c) the full walk 2 MST, (d) the tour H after shortcuts" style="zoom:35%;" />

- In the picture: (a) an optimal tour = a red spanning path + the green edge, (b) the MST, (c) its full walk, (d) the tour after shortcuts.
  - the full walk a-b-c-b-h-b-a-d-e-f-e-g-e-d-a becomes the tour a-b-c-h-d-e-f-g-a
- **$\boldsymbol{H \le 2\, OPT}$**:

  $$
  \begin{aligned}
  OPT &\ge MST && (\text{an optimal tour minus an edge is a spanning tree})\\
  2\, MST &\ge H && (\text{a shortcut never lengthens: triangle inequality})\\
  \implies 2\, OPT &\ge H
  \end{aligned}
  $$

  > $H \le 2\, OPT$ needs the triangle inequality: cities 1, 2, 3, 4 around a square, sides 1, 1, 1 and $w(4, 1) = \infty$, diagonals 2. The walk from city 1 gives the tour 1, 2, 3, 4, closed by the side $\infty$, against 6 for 1, 2, 4, 3.
  >
  > The tree walk is not optimal: the same square with $w(4, 1) = 2$ (metric). The walk from city 2, to city 1 first, gives the tour 2, 1, 3, 4 of length 6, against 5 for 1, 2, 3, 4.

> Christofides' algorithm, ratio 1.5 (optional, not in the course material):
>
> 1. `prim` on $G$, return an MST $T$
> 2. min-weight perfect matching on the odd-degree nodes of $T$ (set $O$, an even number), return it as $M$
> 3. Eulerian tour of $T + M$, a closed walk that uses every edge exactly once (all degrees are even), then shortcuts, return $H$
>
> An optimal tour shortcut to $O$ has length $\le OPT$, and its alternate edges are 2 perfect matchings $M_1$, $M_2$ on $O$:
>
> $$
> \begin{aligned}
> 2\, w(M) &\le w(M_1) + w(M_2) \le OPT && (M \text{ is minimum})\\
> H &\le MST + w(M) \le OPT + \frac{OPT}{2} && (MST \le OPT)
> \end{aligned}
> $$

### Knapsack FPTAS

- **0/1 knapsack**: items $1, \dots, n$, item $i$ of size $s_i$ and value $v_i$, a sack of size $S$, all positive integers. Choose items, each at most once, of total size $\le S$ and maximum total value.
  - the DP by value: $M[i, v]$ = the least size of a set of the items $1, \dots, i$ of value $\ge v$. It takes $\Theta(nV)$, $V$ = the sum of all values
    - **pseudo-polynomial**: $V$ is exponential in the number of digits
  - idea: make the values small, and leave the sizes alone
- **$\boldsymbol{A_\varepsilon}$**, $O(\frac{n^3}{\varepsilon})$:
  1. drop the items with $s_i > S$, $v_{\max}$ = the largest value left
  2. count the values in units of $K$, rounded down:

     $$
     K = \frac{\varepsilon\, v_{\max}}{n} \qquad \hat v_i = \Big\lfloor \frac{v_i}{K} \Big\rfloor \qquad \hat V = \sum_{i:\, s_i \le S} \hat v_i
     $$

  3. the DP by value on the $\hat v_i$, $O(n \hat V)$, return its set $\hat I$
- **Time**: $\hat V$ no longer depends on how large the values are, as $v_i \le v_{\max}$.

  $$
  \hat v_i \le \frac{v_{\max}}{K} = \frac{n}{\varepsilon} \implies \hat V \le n \cdot \frac{n}{\varepsilon} \implies O(n \hat V) = O\Big(\frac{n^3}{\varepsilon}\Big)
  $$

- **$\boldsymbol{\hat I}$ fits the sack**: only the values change, never the sizes.

  > Rounded sizes can overfill: sizes 3, 3 with $S = 4$ and unit 2 round down to 1, 1 with $S = 2$. Both fit, but $3 + 3 > 4$.

- **$\boldsymbol{A_\varepsilon \ge (1 - \varepsilon)\, OPT}$** (the proof is not in the course material), for an optimal set $I^*$:

  $$
  \begin{aligned}
  A_\varepsilon = \sum_{i \in \hat I} v_i &\ge K \sum_{i \in \hat I} \hat v_i && (\text{rounding down})\\
  &\ge K \sum_{i \in I^*} \hat v_i && (\hat I \text{ is best for the } \hat v_i)\\
  &\ge \sum_{i \in I^*} (v_i - K) && (\text{an item loses less than } K)\\
  &\ge OPT - nK = OPT - \varepsilon\, v_{\max} && (\text{at most } n \text{ items})\\
  &\ge (1 - \varepsilon)\, OPT && (v_{\max} \le OPT)
  \end{aligned}
  $$

  - $v_{\max} \le OPT$: the item of value $v_{\max}$ fits alone

  > Not optimal: sizes 6, 4, 4, 3, values 100, 56, 49, 40, $S = 8$, $\varepsilon = 0.5$.
  >
  > $$
  > K = \frac{0.5 \cdot 100}{4} = 12.5 \qquad \hat v_i = 8,\ 4,\ 3,\ 3
  > $$
  >
  > $A_\varepsilon$ takes item 1 alone, of rounded value 8: 100, against 105 for items 2 and 3, of rounded value 7.

> The slides write the sack size $S$ as $B$, the sizes $s_i$ as $w_i$, the table $M[i, v]$ of the DP by value as $W[i, v]$, and the sets $I^*$, $\hat I$ as $S^*$, $\hat S$.

### Limits of Approximation

- **NP-complete problems are not equally hard to approximate.** If P $\ne$ NP, the best ratio of a polynomial algorithm is:
  1. **no finite ratio**: general TSP
  2. about $\ln n$: set cover, by its greedy algorithm
  3. a constant: vertex cover, bin packing, metric TSP
  4. arbitrarily close to 1: knapsack
- **A reduction keeps the YES / NO answers, not the ratios**: general TSP reduces to vertex cover, as both are NP-complete, yet vertex cover has ratio 2 and general TSP none.
- **General TSP has no finite ratio $\boldsymbol{a}$**, unless P = NP: a polynomial $A$ with ratio $a$ would decide Hamiltonian cycle (HC).
  1. $G = (V, E)$, $n = \lvert V \rvert$. $G'$ = the complete graph on $V$ with the weights

     $$
     w(u, v) = \begin{cases}
     1 & (u, v) \in E\\
     1 + C & (u, v) \notin E
     \end{cases}
     \qquad C = 2an
     $$

  2. HC = YES: the cycle is a tour of $n$ edges of weight 1.

     $$
     OPT = n \implies A \le a\, OPT = an
     $$

  3. HC = NO: every tour uses an edge outside $E$.

     $$
     A \ge OPT \ge n + C > 2an
     $$

  4. → **$\boldsymbol{A \le an \iff}$ HC = YES**: running $A$ on $G'$ decides HC in polynomial time

<img src="assets/lec13.1-tsp-gap.png" alt="G and G prime with weights 1 and 1 + 2an; the ranges of OPT and A for HC = YES and HC = NO" style="zoom:22%;" />

- $a$ may grow with $n$: for $a = 2^n$, $C$ still has $O(n)$ bits → **not even a ratio $\boldsymbol{2^n}$**.
- $G'$ is **not metric**, so metric TSP keeps its ratio 2: for $(u, v) \notin E$ with $(u, x), (x, v) \in E$,

  $$
  w(u, v) = 1 + C > 2 = w(u, x) + w(x, v)
  $$

## 1. Approximation Ratio

### 1.1 True or False

> [!NOTE]
>
> **Q. The approximation ratio. $\boldsymbol{A}$ is a polynomial algorithm for a minimization problem, with cost $\boldsymbol{A(I)}$ on the instance $\boldsymbol{I}$. True or false?** *(slides, pre-lecture)*
>
> **(a) Ratio 2 means $\boldsymbol{A(I) \le 2\, OPT(I)}$ on every instance $\boldsymbol{I}$.**
>
> ✅: this is the definition.
>
> **(b) An algorithm with ratio 2 also has ratio 3.**
>
> ✅: ratio 3 promises less:
>
> $$
> A(I) \le 2\, OPT(I) \le 3\, OPT(I)
> $$
>
> **(c) Ratio 2 means $\boldsymbol{A(I) = 2\, OPT(I)}$ on some instance.**
>
> ❌: the ratio is only an upper bound. First Fit has ratio 2 and never reaches it:
>
> $$
> FF < 2\, OPT
> $$
>
> **(d) One instance with $\boldsymbol{A = 2\, OPT}$ proves the ratio 2.**
>
> ❌: it only rules out every smaller ratio. The ratio itself must hold on every instance.
>
> **(e) One instance with $\boldsymbol{A > 2\, OPT}$ disproves the ratio 2.**
>
> ✅: the ratio must hold on every instance.
>
> **(f) $\boldsymbol{OPT}$ is unknown, so compare $\boldsymbol{A}$ with an upper bound $\boldsymbol{X \ge OPT}$.**
>
> ❌: a minimization needs a **lower** bound on $OPT$:
>
> $$
> X \le OPT,\ \ A \le aX \implies A \le a\, OPT
> $$
>
> **(g) For a maximization, $\boldsymbol{A \ge \frac12 OPT}$ on every instance is ratio 2.**
>
> ✅: the definition with $a = 2$, also called a $\frac12$-approximation.
>
> **(h) For a maximization, compare $\boldsymbol{A}$ with an upper bound $\boldsymbol{X \ge OPT}$.**
>
> ✅: a maximization needs an upper bound on $OPT$:
>
> $$
> X \ge OPT,\ \ A \ge \frac{X}{a} \implies A \ge \frac{OPT}{a}
> $$

> [!NOTE]
>
> **Q. Approximation schemes. $\boldsymbol{A_\varepsilon}$ takes an instance of size $\boldsymbol{n}$ and a value $\boldsymbol{\varepsilon > 0}$. True or false?** *(slides, Berkeley CS170, MIT 6.046)*
>
> **(a) An approximation scheme for a minimization is a $\boldsymbol{(1 + \varepsilon)}$-approximation for every $\boldsymbol{\varepsilon > 0}$.**
>
> ✅: this is the definition.
>
> **(b) Time $\boldsymbol{O(n^{1/\varepsilon})}$: a PTAS.**
>
> ✅: polynomial in $n$ for each fixed $\varepsilon$.
>
> **(c) Time $\boldsymbol{O(n^{1/\varepsilon})}$: an FPTAS.**
>
> ❌: it is not polynomial in $\frac1\varepsilon$.
>
> **(d) Time $\boldsymbol{O(\frac{n^2}{\varepsilon})}$: an FPTAS.**
>
> ✅: polynomial in $n$ and in $\frac1\varepsilon$.
>
> **(e) Knapsack can be approximated to a factor of $\boldsymbol{1 + 10^{-6}}$ in polynomial time.**
>
> ✅: run its FPTAS with a tiny $\varepsilon$. The time $O(10^7 n^3)$ is still polynomial:
>
> $$
> \varepsilon = 10^{-7}: \qquad \frac{OPT}{A_\varepsilon} \le \frac{1}{1 - \varepsilon} < 1 + 10^{-6}
> $$
>
> **(f) With $\boldsymbol{\varepsilon}$ small enough, knapsack's FPTAS is an exact polynomial algorithm.**
>
> ❌: the guarantee forces the optimum only when $\varepsilon\, OPT < 1$, and then the time is pseudo-polynomial:
>
> $$
> O\Big(\frac{n^3}{\varepsilon}\Big) = O(n^3\, OPT)
> $$
>
> **(g) Some minimization problem has no polynomial exact algorithm if P $\boldsymbol{\ne}$ NP, but a polynomial $\boldsymbol{(1 + \varepsilon)}$-approximation for every constant $\boldsymbol{\varepsilon}$.**
>
> ✅: split $n$ numbers into 2 sides and minimize the larger side. An exact algorithm would decide Partition. For the ratio, fill one side up to half of the sum with knapsack's $A_\varepsilon$.

## 2. Bounds on OPT: Max Cut

### 2.1 True or False

> [!NOTE]
>
> **Q. Max cut. Split $\boldsymbol{V}$ into $\boldsymbol{S}$ and $\boldsymbol{V \setminus S}$ to maximize $\boldsymbol{w(S)}$, the total weight of the edges across. Weights $\boldsymbol{\ge 0}$, total $\boldsymbol{W}$. True or false?** *(DPV 9.9, MIT 6.046)*
>
> **(a) $\boldsymbol{OPT \le W}$.**
>
> ✅: a cut holds each edge at most once.
>
> **(b) Alice puts each vertex on a random side, independently, probability $\boldsymbol{\frac12}$ each. An edge is cut with probability $\boldsymbol{\frac12}$.**
>
> ✅: its 2 ends land in 4 equally likely ways, and 2 of them split the edge.
>
> <img src="assets/g131q-mc-b.svg" alt="The 4 placements of the ends u, v of an edge on the 2 sides: both left, u left and v right, v left and u right, both right. The edge is cut in the 2 middle ones" />
>
> **(c) $\boldsymbol{E[w(S)] = \frac W2}$ needs the edges to be cut independently.**
>
> ❌: linearity of expectation needs no independence:
>
> $$
> E[w(S)] = \sum_{e \in E} w(e) \Pr[e \text{ is cut}] = \frac W2
> $$
>
> **(d) Alice's cut is at least $\boldsymbol{\frac{OPT}{2}}$ on every run.**
>
> ❌: only in expectation. If every vertex lands on the same side, nothing is cut.
>
> **(e) Bob moves one vertex across while $\boldsymbol{w(S)}$ grows. At the end every vertex has at least half of its edge weight across.**
>
> ✅: else moving that vertex across raises $w(S)$.
>
> <img src="assets/g131q-mc-e.svg" alt="v has edges of weight 1 to a and b on its own side and an edge of weight 1 across to c: the cut is 1. After v moves across, the cut is 2" />
>
> **(f) Bob's cut is at least $\boldsymbol{\frac W2 \ge \frac{OPT}{2}}$ on every run.**
>
> ✅: sum (e) over the vertices, each edge counted at both ends, then (a):
>
> $$
> 2\,(W - w(S)) \le 2\, w(S) \implies w(S) \ge \frac W2 \ge \frac{OPT}{2}
> $$
>
> **(g) Bob's search is polynomial for integer weights.**
>
> ❌: each move raises $w(S)$ by at least 1, so there are at most $W$ moves: polynomial for unit weights only. $W$ is exponential in the number of digits, and some instances take exponentially many moves.

### 2.2 Short Answers

> [!NOTE]
>
> **Q. In the MAXIMUM CUT problem we are given an undirected graph $\boldsymbol{G = (V, E)}$ with a weight $\boldsymbol{w(e)}$ on each edge, and we wish to separate the vertices into two sets $\boldsymbol{S}$ and $\boldsymbol{V - S}$ so that the total weight of the edges between the two sets is as large as possible.**
>
> **For each $\boldsymbol{S \subseteq V}$ define $\boldsymbol{w(S)}$ to be the sum of all $\boldsymbol{w(e)}$ over all edges $\boldsymbol{\{u, v\}}$ such that $\boldsymbol{\lvert S \cap \{u, v\} \rvert = 1}$. Obviously, MAX CUT is about maximizing $\boldsymbol{w(S)}$ over all subsets of $\boldsymbol{V}$.**
>
> **Consider the following local search algorithm for MAX CUT:** *(DPV 9.9)*
>
> ```text
>     start with any S ⊆ V
>     while there is a subset S' ⊆ V such that ||S'| - |S|| = 1 and w(S') > w(S) do:
>         set S = S'
> ```
>
> > $\lvert \lvert S' \rvert - \lvert S \rvert \rvert = 1$ is meant as: one vertex switches sides.
>
> **(a) Show that this is an approximation algorithm for MAX CUT with ratio 2.**
>
> 1. **$\boldsymbol{OPT \le W}$**, the total weight: a cut holds each edge at most once (weights $\ge 0$)
> 2. at the end each vertex has at least half of its edge weight across, else moving it raises $w(S)$
> 3. sum over the vertices, each edge counted at both ends:
>
>    $$
>    2\,(W - w(S)) \le 2\, w(S) \implies OPT \le W \le 2\, w(S)
>    $$
>
> **(b) But is it a polynomial-time algorithm?**
>
> ✅ for unit weights, ❌ in general:
>
> - one iteration tries the $\lvert V \rvert$ moves, one vertex switching sides each, in polynomial time
> - integer weights: each move raises $w(S)$ by $\ge 1$, and $w(S) \le W$:
>
>   $$
>   \text{moves} \le W \begin{cases}
>   = \lvert E \rvert \text{: polynomial} & \text{unit weights}\\
>   \le 2^{b}\, \lvert E \rvert \text{: }\textbf{pseudo-polynomial} & b\text{-bit weights}
>   \end{cases}
>   $$
>
> - some instances take exponentially many moves

## 3. Vertex Cover

### 3.1 True or False

> [!NOTE]
>
> **Q. Vertex cover by a maximal matching. $\boldsymbol{M}$ is a matching of $\boldsymbol{G}$, $\boldsymbol{OPT}$ the size of a minimum vertex cover. $\boldsymbol{A}$ returns all the endpoints of a maximal matching. True or false?** *(slides, pre-lecture, Berkeley CS170, MIT 6.046)*
>
> **(a) Every vertex cover has at least $\boldsymbol{\lvert M \rvert}$ vertices.**
>
> ✅: a cover holds an endpoint of each edge of $M$, and no 2 edges of $M$ share a vertex.
>
> <img src="assets/g131q-vc-a.svg" alt="A 6-cycle with the matching ab, cd, ef drawn thick, and the cover a, c, e: one cover vertex on each thick edge" />
>
> **(b) Some graph with 12 nodes has a vertex cover of size 5 and a matching of size 6.**
>
> ❌: by (a) every cover has at least 6 vertices.
>
> **(c) The endpoints of a maximal matching form a vertex cover.**
>
> ✅: an edge with no endpoint taken could be added to $M$.
>
> <img src="assets/g131q-vc-c.svg" alt="The matching ab, cd with its 4 endpoints taken. The edge ef has no endpoint taken, so it could join the matching" />
>
> **(d) The endpoints of a maximum matching form a minimum vertex cover.**
>
> ❌: a single edge: 2 endpoints, and 1 vertex covers it.
>
> <img src="assets/g131q-vc-d.svg" alt="A single edge ab: both endpoints against the one vertex a" />
>
> **(e) Alice returns one endpoint of each edge of $\boldsymbol{M}$: a cover of size $\boldsymbol{\lvert M \rvert}$.**
>
> ❌: on the path $a, b, c, d$ with $M$ = the edge $bc$, the vertex $b$ alone leaves the edge $cd$ uncovered.
>
> <img src="assets/g131q-vc-e.svg" alt="The path a, b, c, d with the matching edge bc. Taking b alone leaves the edge cd uncovered" />
>
> **(f) $\boldsymbol{A}$ returns at most $\boldsymbol{2\, OPT}$ vertices.**
>
> ✅: by (a), for the set $S$ that $A$ returns:
>
> $$
> \lvert S \rvert = 2 \lvert M \rvert \le 2\, OPT
> $$
>
> **(g) $\boldsymbol{A}$ has a ratio below 2.**
>
> ❌: the single edge of (d): 2 against 1.
>
> **(h) Bob repeatedly takes a vertex of maximum degree and deletes its edges. A 2-approximation.**
>
> ❌: not even optimal: below he takes $c$ first and returns 4 vertices, and $a_1, a_2, a_3$ suffice. This is greedy set cover with the edges as elements: on bad graphs its ratio grows like $\ln n$.
>
> <img src="assets/g131q-vc-h.svg" alt="A center c joined to a_1, a_2, a_3, each a_i joined to a leaf b_i. Bob takes c and then one endpoint of each of the 3 edges left: 4 vertices. The cover a_1, a_2, a_3 has 3" />
>
> **(i) The proof of (f) shows that no polynomial algorithm beats ratio 2.**
>
> ❌: it analyzes $A$ only.

> [!NOTE]
>
> **Q. From a vertex cover to an independent set. $\boldsymbol{S}$ = the cover returned by $\boldsymbol{A}$, at most twice the minimum. Carol outputs $\boldsymbol{V \setminus S}$. $\boldsymbol{n}$ vertices. True or false?** *(Berkeley CS170)*
>
> **(a) $\boldsymbol{S}$ is a vertex cover $\boldsymbol{\iff}$ $\boldsymbol{V \setminus S}$ is independent.**
>
> ✅: both say that no edge has its 2 ends outside $S$.
>
> <img src="assets/g131q-is-a.svg" alt="The path a, b, c: the cover b in blue, the independent set a, c in orange" />
>
> **(b) $\boldsymbol{OPT_{IS} = n - OPT_{VC}}$.**
>
> ✅: by (a) the complement of a minimum cover is a maximum independent set.
>
> **(c) Carol's set is independent.**
>
> ✅: by (a), as $S$ is a cover.
>
> **(d) Carol's set has at least $\boldsymbol{\frac12 OPT_{IS}}$ vertices.**
>
> ❌: a single edge: $A$ takes both endpoints, so Carol returns nothing, and 1 vertex is independent.
>
> <img src="assets/g131q-is-d.svg" alt="A single edge ab: the cover of A takes both a and b, and a alone is an independent set" />
>
> **(e) If $\boldsymbol{OPT_{VC} \le \frac n3}$, Carol's set has at least $\boldsymbol{\frac13 OPT_{IS}}$ vertices.**
>
> ✅: the cover is small, so its complement is large:
>
> $$
> \lvert S \rvert \le 2\, OPT_{VC} \le \frac{2n}{3} \implies \lvert V \setminus S \rvert \ge \frac n3 \ge \frac13\, OPT_{IS}
> $$
>
> **(f) A reduction between 2 problems carries an approximation ratio over.**
>
> ❌: (a) turns one problem into the other, and (d) loses the ratio 2.

### 3.2 Short Answers

> [!NOTE]
>
> **Q. min vertex cover?** *(slide question)*
>
> <img src="assets/lec13.1-k5.png" alt="the complete graph K5" style="zoom:35%;" />
>
> **4**: any 2 vertices are joined, so a cover leaves out at most 1 vertex, and any 4 vertices cover all 10 edges.

> [!NOTE]
>
> **Q. Alg $\boldsymbol{A}$: Find a maximal matching $\boldsymbol{M \subseteq E}$, return $\boldsymbol{S = \{}$all endpoints of edges in $\boldsymbol{M\}}$.** *(slide question, pre-lecture)*
>
> **(a) Is $\boldsymbol{S}$ a vertex cover?**
>
> ✅: an edge with no endpoint in $S$ could be added to $M$, but $M$ is maximal.
>
> **(b) Why is $\boldsymbol{OPT \le \lvert S \rvert \le 2\, OPT}$?**
>
> Left: by (a) $S$ is a cover, and no cover is smaller than $OPT$.
>
> Right: a cover holds an endpoint of each edge of $M$, and no 2 edges of $M$ share a vertex:
>
> $$
> \lvert M \rvert \le OPT \implies \lvert S \rvert = 2\lvert M \rvert \le 2\, OPT
> $$
>
> <img src="assets/lec13.1-vc-matching.png" alt="a maximal matching M of 3 thick edges, its 6 endpoints in red" style="zoom:25%;" />

> [!NOTE]
>
> **Q. A vertex cover is a set of vertices that touches every edge. We want the smallest one.** *(pre-lecture)*
>
> <img src="assets/g13-vc-prelec-q.svg" alt="graph 1: triangle a, b, c; graph 2: star with center c and leaves 1, 2, 3" style="zoom:90%;" />
>
> **(a) What is the smallest vertex cover of each graph?**
>
> - triangle: 2, since one vertex leaves the opposite edge uncovered
> - star: 1, the center, which touches all 3 edges
>
> **(b) Algorithm A: repeatedly pick an edge that shares no vertex with the edges picked so far, until no such edge is left. Output all endpoints of the picked edges. Run A on both graphs. Is its output a vertex cover?**
>
> ✅ both: the triangle gives $\{a, b\}$, the star $\{c, 1\}$. A is always valid and polynomial.
>
> **(c) On each graph, how does the size of A's output compare with the smallest cover?**
>
> <img src="assets/g13-vc-prelec.svg" alt="A's picks in bold, outputs in red: triangle 2 vs 2, star 2 vs 1, 6-cycle 4 vs 3" style="zoom:90%;" />
>
> Triangle: 2 against 2, ratio 1. Star: 2 against 1, ratio 2.
>
> 6-cycle: 4 against 3, ratio $\frac43$.
>
> - A picks 1–2 and 4–5 and returns $\{1, 2, 4, 5\}$
> - the matching 1–2, 3–4, 5–6 gives $OPT \ge 3$, and $\{1, 3, 5\}$ covers → $OPT = 3$
>
> **(d) A is an $\boldsymbol{a}$-approximation if for every graph, A's output size $\boldsymbol{\le a \times}$ (smallest cover size), with $\boldsymbol{a \ge 1}$. What is the smallest $\boldsymbol{a}$ that works for the two graphs we tried?**
>
> $a = 2$, the larger ratio: the star rules out any ratio below 2 for A.
>
> Ratio 2 itself needs A's output $\le 2\, OPT$ on **every** graph.
>
> **(e) Does our proof show that no algorithm can beat ratio 2?**
>
> ❌: it analyzes A only.
>
> - the best possible ratio is a hard research question
> - no polynomial algorithm goes below about 1.36 unless P = NP

> [!NOTE]
>
> **Q. Given an undirected graph $\boldsymbol{G = (V, E)}$ in which each node has degree $\boldsymbol{\le d}$, show how to efficiently find an independent set whose size is at least $\boldsymbol{\frac{1}{d + 1}}$ times that of the largest independent set.** *(DPV 9.4)*
>
> Scan the vertices: keep $v$ if no neighbor of $v$ is kept yet, return the kept vertices as set $I$. $O(\lvert V \rvert + \lvert E \rvert)$.
>
> - $I$ is independent: a vertex with a kept neighbor is not kept.
> - Of the $n = \lvert V \rvert$ vertices, each kept one rules out only its $\le d$ neighbors:
>
>   $$
>   \lvert I \rvert \ge \frac{n}{d + 1} \ge \frac{OPT}{d + 1} \qquad (OPT \le n)
>   $$

## 4. Bin Packing

### 4.1 True or False

> [!NOTE]
>
> **Q. First Fit. $\boldsymbol{n}$ items of sizes $\boldsymbol{0 < a_i \le 1}$, bins of capacity 1. First Fit puts each item into the lowest-indexed bin with room and uses $\boldsymbol{FF}$ bins. True or false?** *(slides, MIT 6.046)*
>
> **(a) $\boldsymbol{OPT \ge \sum_{i=1}^{n} a_i}$.**
>
> ✅: a bin holds at most 1, so $OPT$ bins hold at most $OPT$ in total.
>
> **(b) $\boldsymbol{OPT = \lceil \sum_{i=1}^{n} a_i \rceil}$.**
>
> ❌: 0.6, 0.6, 0.6: the sum is 1.8, but no 2 items share a bin.
>
> <img src="assets/g131q-ff-b.svg" alt="3 bins, each holding one item of size 0.6" />
>
> **(c) At the end, any 2 bins hold more than 1 together.**
>
> ✅: the first item of the later bin did not fit in the earlier one.
>
> **(d) At most 1 bin is at most half full.**
>
> ✅: by (c), 2 such bins would hold at most 1 together.
>
> **(e) $\boldsymbol{FF < 2\, OPT}$.**
>
> ✅: 1 bin is optimal. Else by (c) the $FF$ bins hold more than $\frac{FF}{2}$ in total, and by (a) that total is at most $OPT$.
>
> **(f) First Fit is optimal.**
>
> ❌: 0.2, 0.1, 0.9, 0.8 takes 3 bins, and 2 suffice.
>
> <img src="assets/g131q-ff-f.svg" alt="First Fit: bins 0.2 + 0.1, 0.9 and 0.8. Better: bins 0.2 + 0.8 and 0.1 + 0.9" />
>
> **(g) $\boldsymbol{FF \le OPT + 1}$.**
>
> ❌: 0.15, 0.15, 0.15, 0.3, 0.3, 0.3, 0.55, 0.55, 0.55 takes 5 bins, and 3 suffice.
>
> <img src="assets/g131q-ff-g.svg" alt="First Fit: bins 0.15 + 0.15 + 0.15 + 0.3, then 0.3 + 0.3, then three bins of 0.55. Better: three bins of 0.55 + 0.3 + 0.15" />
>
> **(h) Alice sorts the items in decreasing order first. Now optimal.**
>
> ❌: 0.4, 0.4, 0.3, 0.3, 0.3, 0.3 is already sorted and takes 3 bins, and 2 suffice.
>
> <img src="assets/g131q-ff-h.svg" alt="First Fit: bins 0.4 + 0.4, then 0.3 + 0.3 + 0.3, then 0.3. Better: two bins of 0.4 + 0.3 + 0.3" />
>
> **(i) 2 bins of capacity $\boldsymbol{\frac M2}$ hold $\boldsymbol{k_1, \dots, k_n}$ of sum $\boldsymbol{M}$ $\boldsymbol{\iff}$ Partition says YES.**
>
> ✅: the 2 bins have room for exactly $M$, so the items fit $\iff$ they split into 2 sides of sum $\frac M2$. So bin packing is NP-hard.

> [!NOTE]
>
> **Q. Jobs on machines. $\boldsymbol{n}$ jobs of lengths $\boldsymbol{t_i}$ on $\boldsymbol{m}$ identical machines, each job on one machine. Minimize the largest load $\boldsymbol{\max_j T_j}$. Greedy gives each job in turn to the least loaded machine. True or false?** *(MIT 6.046)*
>
> **(a) $\boldsymbol{OPT \ge \frac1m \sum_{i=1}^{n} t_i}$.**
>
> ✅: the largest load is at least the average load.
>
> **(b) $\boldsymbol{OPT \ge \max_i t_i}$.**
>
> ✅: some machine runs the longest job.
>
> **(c) $\boldsymbol{OPT}$ is the larger of these 2 bounds.**
>
> ❌: 3 jobs of length 2 on 2 machines: the bounds give 3, but one machine gets 2 jobs.
>
> <img src="assets/g131q-job-c.svg" alt="2 machines: the first runs 2 jobs of length 2, the second runs 1" />
>
> **(d) Just before its last job arrives, the machine that ends longest has at most the average load.**
>
> ✅: greedy gave it that job because it was the least loaded machine, and the least load is at most the average.
>
> **(e) Greedy ends within $\boldsymbol{2\, OPT}$.**
>
> ✅: on that machine, the load under its last job is at most $OPT$ by (d) and (a), and the last job is at most $OPT$ by (b):
>
> $$
> \max_j T_j \le \frac1m \sum_{i=1}^{n} t_i + \max_i t_i \le 2\, OPT
> $$
>
> <img src="assets/g131q-job-e.svg" alt="Jobs 1, 1, 1, 2 on 3 machines: the first machine ends with 1 + 2. Under its last job its load 1 is below the average load" />
>
> **(f) Greedy is optimal.**
>
> ❌: jobs 1, 1, 2 on 2 machines: 3 against 2.
>
> <img src="assets/g131q-job-f.svg" alt="Greedy: loads 1 + 2 and 1. Best: loads 1 + 1 and 2" />
>
> **(g) Alice sorts the jobs in decreasing order first. Now optimal.**
>
> ❌: jobs 3, 3, 2, 2, 2 on 2 machines: 7 against 6.
>
> <img src="assets/g131q-job-g.svg" alt="Greedy: loads 3 + 2 + 2 and 3 + 2. Best: loads 3 + 3 and 2 + 2 + 2" />
>
> **(h) With a min-heap of the $\boldsymbol{m}$ loads, greedy takes $\boldsymbol{O(n \log m)}$.**
>
> ✅: per job, `extract_min()` and `insert(x)`: $O(\log m)$ each.

## 5. Metric TSP

### 5.1 True or False

> [!NOTE]
>
> **Q. The tree walk. A complete graph with distances $\boldsymbol{\ge 0}$. $\boldsymbol{H}$ = the tour of the tree walk: an MST, its full walk from a root, first visits only. True or false?** *(slides, pre-lecture)*
>
> **(a) $\boldsymbol{MST \le OPT}$.**
>
> ✅: a shortest tour minus an edge is a spanning tree.
>
> **(b) The full walk has length $\boldsymbol{2\, MST}$.**
>
> ✅: it goes down and back every tree edge.
>
> **(c) With the triangle inequality, a shortcut never lengthens the walk.**
>
> ✅: one edge replaces a detour:
>
> $$
> w(a, c) \le w(a, b) + w(b, c)
> $$
>
> <img src="assets/g131q-tw-c.svg" alt="A triangle a, b, c: the walk goes from a to b to c, the shortcut goes straight from a to c" />
>
> **(d) So $\boldsymbol{H \le 2\, OPT}$ for metric TSP.**
>
> ✅: by (c), then (b), then (a):
>
> $$
> H \le 2\, MST \le 2\, OPT
> $$
>
> **(e) $\boldsymbol{H \le 2\, OPT}$ without the triangle inequality too.**
>
> ❌: 4 cities with sides 1, 1, 1, $\infty$ and diagonals 2: the walk from city 1 gives the tour 1, 2, 3, 4, closed by the side $\infty$, against 6 for 1, 2, 4, 3.
>
> <img src="assets/g131q-tw-e.svg" alt="A square with sides 1, 1, 1, infinity and diagonals 2: the tree-walk tour 1, 2, 3, 4 closes with the infinite side, and the tour 1, 2, 4, 3 has length 6" />
>
> **(f) For metric TSP, $\boldsymbol{H}$ is a shortest tour.**
>
> ❌: sides 1, 1, 1, 2 and diagonals 2 (metric): the walk from city 2, to city 1 first, gives the tour 2, 1, 3, 4 of length 6, against 5.
>
> <img src="assets/g131q-tw-f.svg" alt="A square with sides 1, 1, 1, 2 and diagonals 2: the tree-walk tour 2, 1, 3, 4 of length 6 and the tour 1, 2, 3, 4 of length 5" />
>
> **(g) Alice starts the walk at another root. Still $\boldsymbol{H \le 2\, OPT}$ for metric TSP.**
>
> ✅: every full walk of the MST has length $2\, MST$.
>
> **(h) With the triangle inequality, TSP is no longer NP-hard.**
>
> ❌: Hamiltonian cycle reduces to it: weight 1 on the edges of the given graph, 2 on the other pairs.

> [!NOTE]
>
> **Q. Three tours. A 3-tour = 3 disjoint cycles that cover every vertex once, where a single vertex counts as a cycle. Its cost = the total length of its cycles. Metric distances. True or false?** *(Berkeley CS170)*
>
> **(a) Deleting 1 edge from each cycle of a 3-tour leaves a spanning forest of 3 trees.**
>
> ✅: each cycle becomes a path.
>
> <img src="assets/g131q-tt-a.svg" alt="A triangle, a square and the single vertex h. One edge of the triangle and one of the square are dashed: 3 paths remain" />
>
> **(b) An MST minus any 2 of its edges is a cheapest spanning forest of 3 trees.**
>
> ❌: minus its 2 **heaviest** edges: that is where Kruskal stands with 3 components left. Call this forest $F$.
>
> <img src="assets/g131q-tt-b.svg" alt="The path a, b, c, d with weights 1, 2, 3. Without the edges 1 and 2 the forest costs 3, without the edges 2 and 3 it costs 1" />
>
> **(c) $\boldsymbol{OPT \ge w(F)}$.**
>
> ✅: by (a) a cheapest 3-tour holds a spanning forest of 3 trees, and $F$ is a cheapest one.
>
> **(d) Alice returns the tree walk of each tree of $\boldsymbol{F}$. A 3-tour of cost $\boldsymbol{\le 2\, OPT}$.**
>
> ✅: each walk costs at most twice its tree, as shortcuts never lengthen:
>
> $$
> \text{cost} \le 2\, w(F) \le 2\, OPT
> $$

### 5.2 Short Answers

> [!NOTE]
>
> **Q. A van is based at city A and must visit six cities, A to F, and come back. The distance between two cities is the shortest driving distance on a grid, and it obeys the triangle inequality. A tour starts at A, visits every city exactly once, and returns to A. The table is the complete graph:** *(pre-lecture)*
>
> | | A | B | C | D | E | F |
> |---|---|---|---|---|---|---|
> | A | 0 | 3 | 4 | 6 | 5 | 9 |
> | B | 3 | 0 | 5 | 3 | 8 | 6 |
> | C | 4 | 5 | 0 | 2 | 3 | 5 |
> | D | 6 | 3 | 2 | 0 | 5 | 3 |
> | E | 5 | 8 | 3 | 5 | 0 | 4 |
> | F | 9 | 6 | 5 | 3 | 4 | 0 |
>
> **(a) Find the cheapest set of edges that connects all six cities (the minimum spanning tree, MST), and its total weight.**
>
> Kruskal: C–D of weight 2, then the weight-3 edges A–B, B–D, C–E, D–F, none closing a cycle.
>
> $$
> MST = 2 + 3 + 3 + 3 + 3 = 14
> $$
>
> **(b) Walk along the tree from A, going down every edge and back, the earlier letter first. Visiting the cities in that order and going directly to the next new city, what tour do you get, and how long is it?**
>
> The full walk A–B–D–C–E–C–D–F–D–B–A, of length 28, keeps its first visits: A–B–D–C–E–F–A.
>
> $$
> H = 3 + 3 + 2 + 3 + 4 + 9 = 24
> $$
>
> <img src="assets/g13-tsp-prelec.svg" alt="the MST of weight 14, the tree-walk tour of 24, the best tour of 20" style="zoom:85%;" />
>
> **(c) The best possible tour has length 20: A–B–D–F–E–C–A. Delete one edge from this best tour, say C–A. What object is left, and how does its weight compare with the MST's 14?**
>
> A spanning tree of weight $20 - 4 = 16 \ge 14$. Whichever edge is deleted: $MST \le OPT$.
>
> **(d) The full walk, down and back every edge, has length exactly $\boldsymbol{2 \times 14 = 28}$. Our tour has length 24. Why can't the tour ever be longer than the full walk?**
>
> The triangle inequality: a shortcut replaces a detour by one edge, e.g. E–F, 4, against E–C–D–F, $3 + 2 + 3 = 8$.
>
> $$
> MST = 14 \le OPT = 20 \le H = 24 \le 2\, MST = 28 \le 2\, OPT = 40
> $$

> [!NOTE]
>
> **Q. In the MINIMUM STEINER TREE problem, the input consists of: a complete graph $\boldsymbol{G = (V, E)}$ with distances $\boldsymbol{d_{uv}}$ between all pairs of nodes; and a distinguished set of terminal nodes $\boldsymbol{V' \subseteq V}$. The goal is to find a minimum-cost tree that includes the vertices $\boldsymbol{V'}$. This tree may or may not include nodes in $\boldsymbol{V - V'}$.**
>
> **Suppose the distances in the input are a metric. Show that an efficient ratio-2 approximation algorithm for MINIMUM STEINER TREE can be obtained by ignoring the nonterminal nodes and simply returning the minimum spanning tree on $\boldsymbol{V'}$. (Hint: Recall our approximation algorithm for the TSP.)** *(DPV 9.6)*
>
> - $T^*$: an optimal Steiner tree, of cost $OPT$
> - its full walk costs $2\, OPT$ and passes every terminal
> - shortcut to the terminals only → a tour $R$ of $V'$, $w(R) \le 2\, OPT$ (triangle inequality)
> - $R$ minus an edge is a spanning tree of $V'$:
>
>   $$
>   MST(V') \le w(R) \le 2\, OPT
>   $$
>
> `prim` on $V'$ with an array: $O(\lvert V' \rvert^2)$.

## 6. Knapsack FPTAS

### 6.1 True or False

> [!NOTE]
>
> **Q. Rounding the values. 0/1 knapsack: $\boldsymbol{n}$ items $\boldsymbol{(s_i, v_i)}$, a sack of size $\boldsymbol{S}$, $\boldsymbol{V = \sum_{i=1}^{n} v_i}$. The DP by value takes $\boldsymbol{\Theta(nV)}$. True or false?** *(slides, pre-lecture)*
>
> **(a) The DP by value is polynomial.**
>
> ❌: pseudo-polynomial: $V$ is exponential in the number of digits.
>
> **(b) Multiplying every value by 10 multiplies its table by 10.**
>
> ✅: $V$ becomes $10V$, while the input only grows by $n$ digits.
>
> **(c) Alice divides the values by $\boldsymbol{K}$ and rounds down. Her best set fits the sack.**
>
> ✅: only the values change, never the sizes.
>
> **(d) Bob rounds the sizes down the same way. His best set fits the sack.**
>
> ❌: sizes 3, 3 with $S = 4$ and unit 2 round to 1, 1 with $S = 2$. Both fit after rounding, but the real sizes add up to 6.
>
> **(e) With $\boldsymbol{K = \frac{\varepsilon v_{\max}}{n}}$, Alice's table has $\boldsymbol{O(\frac{n^3}{\varepsilon})}$ cells.**
>
> ✅: the table has $n \hat V$ cells:
>
> $$
> \hat V \le \frac{n^2}{\varepsilon} \implies n \hat V \le \frac{n^3}{\varepsilon}
> $$
>
> **(f) Alice's set is optimal for the original values.**
>
> ❌: sizes 6, 4, 4, 3, values 100, 56, 49, 40, $S = 8$, $\varepsilon = 0.5$: the values round to 8, 4, 3, 3, so she takes item 1 alone. That is 100, against 105 for items 2 and 3.
>
> **(g) Alice's set is worth at least $\boldsymbol{(1 - \varepsilon)\, OPT}$.**
>
> ✅: each of the at most $n$ items loses less than $K$:
>
> $$
> OPT - A_\varepsilon \le nK = \varepsilon\, v_{\max} \le \varepsilon\, OPT
> $$
>
> **(h) A smaller $\boldsymbol{\varepsilon}$ makes the table smaller.**
>
> ❌: larger: $O(\frac{n^3}{\varepsilon})$ cells. A better guarantee costs time.

### 6.2 Short Answers

> [!NOTE]
>
> **Q. A Knapsack instance, with weights in grams, values in cents, and capacity $\boldsymbol{B}$ = 8,000,000,000 g:** *(pre-lecture)*
>
> | item | weight (g) | value (cents) |
> |---|---|---|
> | 1 | 6,000,000,000 | 1,000,000,000 |
> | 2 | 4,000,000,000 | 560,000,000 |
> | 3 | 4,000,000,000 | 490,000,000 |
> | 4 | 3,000,000,000 | 400,000,000 |
>
> **The DP by value takes $\boldsymbol{O(n \cdot V)}$ time, $\boldsymbol{V = v_1 + \dots + v_n}$. The best set is $\boldsymbol{\{2, 3\}}$, with value 1,050,000,000.**
>
> **(a) Suppose we multiply every value by 10, so each value gets one more digit. How does the length of the input change, and by what factor does the number of subproblems change?**
>
> The input grows by 4 digits, while $n \times V$ is multiplied by 10: the time is **exponential in the number of digits**, pseudo-polynomial.
>
> **(b) The unit is $\boldsymbol{\frac{\varepsilon \times \textbf{largest value}}{n}}$. For $\boldsymbol{\varepsilon = 0.5}$, the largest value is 1,000,000,000 and $\boldsymbol{n = 4}$, so the unit is $\boldsymbol{\frac{0.5 \times 1{,}000{,}000{,}000}{4}}$ = 125,000,000 cents.**
>
> **What are the four rounded values, and how large is $\boldsymbol{n \times \hat V}$ now, where $\boldsymbol{\hat V}$ is their sum?**
>
> $$
> \begin{gathered}
> \frac{v_i}{125{,}000{,}000} = 8,\ 4.48,\ 3.92,\ 3.2\\
> \implies \hat v_i = 8,\ 4,\ 3,\ 3 \qquad (\text{rounded down})\\
> \hat V = 18 \qquad n \times \hat V = 4 \times 18 = 72
> \end{gathered}
> $$
>
> **(c) With the rounded values (8, 4, 3, 3), which set is best, and is it feasible for the original problem?**
>
> $\{1\}$, rounded value 8, against 7, 7 and 6 for $\{2, 3\}$, $\{2, 4\}$, $\{3, 4\}$. It fits: only the values were rounded, never the weights.
>
> **(d) What is its real value, and how does it compare with the optimum 1,050,000,000?**
>
> 1,000,000,000, 95 % of the optimum: **not optimal**. Each item loses less than one unit, so the loss is less than $4 \times$ 125,000,000 $= \varepsilon v_{\max} \le \varepsilon\, OPT$.
>
> **(e) Now take $\boldsymbol{\varepsilon = 0.1}$: the unit is 25,000,000 cents, and the rounded values are (40, 22, 19, 16). Which set wins now, and how does the sum of the rounded values compare with 18?**
>
> $\{2, 3\}$ with 41, the true optimum. $\hat V = 97$, about 5 times 18, as $\frac{1}{\varepsilon}$ is 5 times larger: **a smaller $\boldsymbol{\varepsilon}$ gives a better guarantee and a bigger table**.

## 7. Limits of Approximation

### 7.1 True or False

> [!NOTE]
>
> **Q. General TSP. $\boldsymbol{A}$ is a polynomial algorithm for TSP with ratio $\boldsymbol{a}$. From $\boldsymbol{G = (V, E)}$ with $\boldsymbol{n}$ vertices, $\boldsymbol{G'}$ is the complete graph on $\boldsymbol{V}$ with weight 1 on $\boldsymbol{E}$ and $\boldsymbol{1 + C}$ off $\boldsymbol{E}$, $\boldsymbol{C = 2an}$. True or false?** *(slides)*
>
> **(a) $\boldsymbol{G}$ has a Hamiltonian cycle $\boldsymbol{\implies}$ $\boldsymbol{OPT(G') = n}$.**
>
> ✅: the cycle is a tour of $n$ edges of weight 1, and no tour is cheaper.
>
> **(b) $\boldsymbol{G}$ has none $\boldsymbol{\implies}$ $\boldsymbol{OPT(G') \ge n + C}$.**
>
> ✅: every tour uses an edge off $E$:
>
> $$
> OPT(G') \ge (n - 1) + (1 + C) = n + C
> $$
>
> **(c) $\boldsymbol{A(G') \le an}$ $\boldsymbol{\iff}$ $\boldsymbol{G}$ has a Hamiltonian cycle.**
>
> ✅: the 2 cases cannot be confused:
>
> $$
> \begin{cases}
> A \le a\, OPT = an & G \text{ has a Hamiltonian cycle}\\
> A \ge OPT \ge n + C > an & G \text{ has none}
> \end{cases}
> $$
>
> **(d) So no polynomial algorithm has a constant ratio for general TSP, unless P = NP.**
>
> ✅: by (c) it would decide Hamiltonian cycle in polynomial time.
>
> **(e) A ratio $\boldsymbol{a = 2^n}$ is still possible.**
>
> ❌: the same proof works: $C = 2an$ still has $O(n)$ bits, so $G'$ is built in polynomial time.
>
> **(f) $\boldsymbol{G'}$ obeys the triangle inequality.**
>
> ❌: take a pair $(u, v) \notin E$ with a common neighbor $x$:
>
> $$
> w(u, v) = 1 + C > 2 = w(u, x) + w(x, v)
> $$
>
> <img src="assets/g131q-gt-f.svg" alt="G: the path u, x, v. G prime: the triangle with weights 1, 1 and 1 + C on the edge uv" />
>
> **(g) So metric TSP has no constant ratio either.**
>
> ❌: by (f) the proof does not apply to metric TSP: the tree walk has ratio 2.

> [!NOTE]
>
> **Q. How well problems can be approximated. Polynomial algorithms, P $\boldsymbol{\ne}$ NP. True or false?** *(slides, Berkeley CS170, MIT 6.046)*
>
> **(a) All NP-complete problems are equally hard to approximate.**
>
> ❌: general TSP has no ratio, vertex cover has ratio 2, knapsack has a $(1 - \varepsilon)$-approximation for every $\varepsilon$.
>
> **(b) Every NP-complete optimization problem has some constant ratio $\boldsymbol{b}$.**
>
> ❌: general TSP has none, and set cover only about $\ln n$.
>
> **(c) There is a 2-approximation for general TSP.**
>
> ❌: it would decide Hamiltonian cycle.
>
> **(d) $\boldsymbol{X \le_p Y}$ and $\boldsymbol{Y}$ has a 2-approximation $\boldsymbol{\implies}$ $\boldsymbol{X}$ has one.**
>
> ❌: a reduction keeps the YES / NO answers, not the ratios: general TSP reduces to vertex cover, as both are NP-complete, yet only vertex cover has a 2-approximation.
>
> **(e) Greedy set cover has a constant ratio.**
>
> ❌: its ratio is $\ln n + 1$, and some instances with an optimum of 2 sets take $\log_2 n$ sets.
>
> **(f) Vertex cover, bin packing and metric TSP have constant ratios.**
>
> ✅: 2, 2 and 2: the matching algorithm, First Fit, the tree walk.
