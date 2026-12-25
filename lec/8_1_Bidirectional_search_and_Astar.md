# Lec 8.1, 8.3: Bidirectional Search and A*

## Exam Facts

- **One target** $t$, $w \ge 0$: Dijkstra from $s$ vs 2 speedups:

| Method | Fits when | Rule | Stop → $\boldsymbol{\delta(s, t)}$ | Extracts |
|---|---|---|---|---|
| Dijkstra | always | least $d[v]$ | $t$ extracted: $d[t]$ | all $v$ with $\delta(s, v) < \delta(s, t)$, plus some ties<br>$\approx b^d$ |
| bidirectional | $G^T$ at hand | in turn: least $d_s[v]$ on $G$<br>least $d_t[v]$ on $G^T$ | some node in $S_s \cap S_t$:<br>$\min_{v \in S_s}(d_s[v] + d_t[v])$ | $\approx 2b^{d/2}$ |
| A* | consistent $h \approx \delta(\cdot, t)$ | least $f[v] = g[v] + h(v)$<br>relax **into $\boldsymbol{S}$ too**: an improved node returns to $Q$ | $t$ extracted: $g[t]$ | all $v$ with $\delta(s, v) + h(v) < \delta(s, t) + h(t)$, plus some ties |

- $b^d$: $b$ branches per node, unit weights, $d = \delta(s, t)$
- worst case of each method: $O((n + m)\log n)$
- bidirectional: **the meeting node may not lie on a shortest path**
- **A\* = Dijkstra on $\boldsymbol{w'}$** for consistent $h$ ($w' \ge 0$), step by step, $g'[v]$ = Dijkstra's estimate on $w'$ $= f[v] - h(s)$:
$$
  w'(u, v) = w(u, v) + h(v) - h(u) \implies w'(p) = w(p) + h(v_k) - h(v_0)
$$

→ **same shortest paths**, $\forall h$

| $\boldsymbol{h}$ | Condition | guaranteed $\boldsymbol{g[t] = \delta(s, t)}$ at the stop | no node goes back from $\boldsymbol{S}$ to $\boldsymbol{Q}$ |
|---|---|---|---|
| any | none | ❌ | ❌ |
| **admissible** | $h(v) \le \delta(v, t)$ $\forall v \in V$, $h(t) = 0$ | ✅ relaxing into $S$ (lecture's A\*)<br>❌ graph search, closed set never reopened | ❌: no bound on steps |
| **consistent** | $w'(u, v) \ge 0$ $\forall (u, v) \in E$ | ✅, graph search too | ✅: Dijkstra on $w' \ge 0$ |

- **consistent** + $h(t) = 0$ $\implies$ **admissible**
- **Dominance**: $h_2(v) \ge h_1(v)$ $\forall v$, both admissible → $h_2$ extracts **no more** nodes (shown for consistent $h$, ties aside)
  - $h \equiv 0$ gives Dijkstra, while $h = \delta(\cdot, t)$ extracts only shortest-path nodes
- **Potentials**, all consistent with $h(t) = 0$, where one landmark $l$ gives:

  $$
  h_l(u) = \max\{\delta(u, l) - \delta(t, l),\ \delta(l, t) - \delta(l, u)\}
  $$

| $\boldsymbol{h(u)}$ | Fits when | $\boldsymbol{w(u, v) \ge h(u) - h(v)}$ by |
|---|---|---|
| straight $d(u, t)$ | maps, $w(u, v) \ge d(u, v)$ | $d(u, t) \le d(u, v) + d(v, t)$ |
| Manhattan $\lvert x_u - x_t \rvert + \lvert y_u - y_t \rvert$ | grids, unit moves, no diagonals | a move changes $h$ by 1 |
| landmarks $\max_{l \in L} h_l(u)$ | any graph, $\delta$ to and from each $l$ precomputed | triangle inequality per term, then the max of consistent terms |
| a relaxed problem's exact cost | puzzles, with moves added | triangle inequality in the relaxed graph, which keeps every real edge |

| Problem | Method | Result |
|---|---|---|
| bidirectional, $s$ to $x$ | $\min_{v \in S_s}(d_s[v] + d_x[v])$ | **6**, at $t$ and $y$ |
| CS188 stop | stop when $G$ is extracted, not enqueued | **4**, not 5 |
| line graph, 3 keys | keys $g$, $g + h$ with $h$ = steps to $A$, to $M$ | $A$ extracted **9th, 5th, 7th** |
| A*, $h = 4, 3, 1, 0$ | trace by $f$ | returns **3** $> 2$, as $w'(u, t) = -2$ |
| CS188 gone wrong | relax into the closed set: reopen $C$ | **5**, or 6 without reopening |
| 8-puzzle | misplaced, Manhattan | **7**, **18** |

## 1. Single-Target Search

- Dijkstra: $u$ extracted → $d[u] = \delta(s, u)$ → stop at $t$.
- ==**$\boldsymbol{b}$-branching model**==: every node has $b$ children, every edge weight 1, $t$ at depth $d = \delta(s, t)$.
- $S$ still grows **in all directions**, $b^i$ nodes at depth $i$:

  $$
  \sum_{i=0}^{d} b^i = \frac{b^{d+1} - 1}{b - 1} = \Theta(b^d) \qquad (\text{geometric series, } b \ge 2)
  $$

- Worst case, no saving: all nodes extracted → $O((n + m)\log n)$ with a binary heap (Lec 8.0), for bidirectional (two Dijkstras) and A\* with consistent $h$ (Dijkstra on $w'$) too.

## 2. Bidirectional Dijkstra

- ==**Bidirectional Dijkstra**==: two Dijkstras, one extraction each in turn:
  - forward from $s$ on $G$: estimates $d_s[v]$, extracted set $S_s$; $d_s[v] = \delta(s, v)$ once $v \in S_s$
  - backward from $t$ on $G^T$, every edge reversed: estimates $d_t[v]$, extracted set $S_t$; $d_t[v] = \delta(v, t)$ once $v \in S_t$
- **Stop** once some node is in $S_s \cap S_t$, then:

  $$
  \delta(s, t) = \min_{v \in S_s} \big(d_s[v] + d_t[v]\big)
  $$

  - path: forward $\pi$ from the minimizing $v$ back to $s$, backward $\pi$ from $v$ on to $t$
- Two balls of radius $\frac{d}{2}$ instead of one of radius $d$:

  $$
  2b^{d/2} = 2\sqrt{b^d} \text{ nodes}
  $$

<img src="assets/lec8.3-bidir-run.png" alt="Bidirectional Dijkstra: forward from s and backward from t alternate; w is deleted from both queues, so the search stops" style="zoom:25%;" />

Forward from $s$ (top row, $d_f$ = $d_s$) and backward from $t$ (bottom row, $d_b$ = $d_t$) alternate; horizontal stripes = extracted forward, vertical = extracted backward, cross-hatched = both.

Once $w$ is cross-hatched, stop: over $S_s = \{s, u, w\}$ the least $d_s + d_t$ is at $u$, $3 + 6 = 9$, not at $w$, $5 + 5 = 10$ (the slide's $u'$ is on the same shortest path, but not in $S_s$).

- **Trap**: forward extracts $s, u, w$, backward $t, u', w$ → they meet at $w$ with $5 + 5 = 10$, but via $u$: $3 + 6 = 9 = \delta(s, t)$ → take the min over $S_s$.

<img src="assets/g81-bidir-trap.svg" alt="s-u-u'-t with weights 3, and s-w-t with weights 5" />

> [!NOTE]
>
> **Q. Run bi-directional Dijkstra to find the shortest path from $\boldsymbol{s}$ to $\boldsymbol{x}$.** *(slide exercise)*
>
> <img src="assets/lec8.3-bidir-exercise.png" alt="Weighted digraph on s, t, x, y, z" style="zoom:30%;" />
>
> Forward on $G$ ($d_s$) and backward on $G^T$ ($d_x$) alternate: F1, B1, F2, B2, F3, B3.
>
> <img src="assets/g81-bidir-steps.svg" alt="Bidirectional Dijkstra s to x, one panel per extraction F1 s, B1 x, F2 t, B2 z, F3 y, B3 y then stop; d_s in blue, d_x in orange; final path s, t, y, z, x of weight 6" />
>
> | Step | Extract | $s$ | $t$ | $x$ | $y$ | $z$ | $S_s$ | $Q_s$ |
> |---|---|---|---|---|---|---|---|---|
> | | | 0 | $\infty$ | $\infty$ | $\infty$ | $\infty$ | $\emptyset$ | $s, t, x, y, z$ |
> | F1 | $s$ | 0 | **1** | $\infty$ | **5** | $\infty$ | $s$ | $t, x, y, z$ |
> | F2 | $t$ | 0 | 1 | **11** | **3** | $\infty$ | $s, t$ | $x, y, z$ |
> | F3 | $y$ | 0 | 1 | **10** | 3 | **5** | $s, t, y$ | $x, z$ |
>
> | Step | Extract | $s$ | $t$ | $x$ | $y$ | $z$ | $S_x$ | $Q_x$ |
> |---|---|---|---|---|---|---|---|---|
> | | | $\infty$ | $\infty$ | 0 | $\infty$ | $\infty$ | $\emptyset$ | $s, t, x, y, z$ |
> | B1 | $x$ | $\infty$ | **10** | 0 | **7** | **1** | $x$ | $s, t, y, z$ |
> | B2 | $z$ | $\infty$ | 10 | 0 | **3** | 1 | $x, z$ | $s, t, y$ |
> | B3 | $y$ | **8** | **5** | 0 | 3 | 1 | $x, z, y$ | $s, t$ |
>
> B3 extracts $y$, already in $S_s$ → stop, min over $S_s = \{s, t, y\}$:
>
> $$
> \min_{v \in \{s, t, y\}} \big(d_s[v] + d_x[v]\big) = \min\{0 + 8,\ 1 + 5,\ 3 + 3\} = 6
> $$
>
> Path: $s \to t \to y$ by forward $\pi$, $y \to z \to x$ by backward $\pi$.

## 3. A*

- ==**A\***==: Dijkstra toward one target $t$, with a new key:
  - $g[v]$: **past cost**, the least $s \rightsquigarrow v$ through $S$ found so far
  - $h(v)$: **future cost** estimate of $\delta(v, t)$, a ==**potential**==
  - key $f[v] = g[v] + h(v)$: estimated cost of an $s \rightsquigarrow t$ path through $v$
- Closed set $S$ = extracted nodes, open set $Q$: extract the least $f$, relax its out-edges **into $\boldsymbol{S}$ too**, stop when $t$ is extracted and return $g[t]$.
- ==**Reopen**==: a node of $S$ whose $g$ strictly drops goes back to $Q$, as an extracted $v$ may have $g[v] > \delta(s, v)$, unlike Dijkstra's closed set.

> [!NOTE]
>
> **Q. Our searches are on the plane, with Euclidean (or Manhattan) distance. Dijkstra explores nodes in a "circular" way around $\boldsymbol{s}$: its priority $\boldsymbol{g(v)}$ is the lowest "past" cost, the cost to get to $\boldsymbol{v}$.**
>
> **A\* questions.** *(A\* tutorial)*
>
> **(a) Can we find the shortest path to $\boldsymbol{t}$ by exploring fewer nodes? Change the priority of exploring new nodes?**
>
> ✅: A\*, key $f[v] = g[v] + h(v)$ instead of $g[v]$.
>
> → $h = \delta(\cdot, t)$: $f[v] = \delta(s, t)$ exactly on shortest paths
>
> **(b) how do I know I found a shortest path?**
>
> When $t$ is extracted, if $h$ is admissible: $h(v) \le \delta(v, t)$ $\forall v \in V$ and $h(t) = 0$.
>
> **(c) Why bother if we know the destination in grid type graphs?**
>
> Obstacles: $t$'s position gives a direction, not the way around walls.

> [!NOTE]
>
> **Q. Start $\boldsymbol{S}$, goal $\boldsymbol{G}$. Edges $\boldsymbol{S \to A}$ 2, $\boldsymbol{A \to G}$ 2, $\boldsymbol{S \to B}$ 2, $\boldsymbol{B \to G}$ 3, $\boldsymbol{h}$: $\boldsymbol{S}$ 3, $\boldsymbol{A}$ 2, $\boldsymbol{B}$ 1, $\boldsymbol{G}$ 0.** *(CS188 reading)*
>
> <img src="assets/g81-cs188-stop.svg" alt="S to A 2, A to G 2, S to B 2, B to G 3; h = 3, 2, 1, 0" />
>
> **(a) When should A\* terminate?**
>
> When a goal is **extracted** from $Q$ (dequeued):
>
> Cells: $g, f$; bold: changed.
>
> | Step | Extract | $S$ | $A$ | $B$ | $G$ | Closed | $Q$, by $f$ |
> |---|---|---|---|---|---|---|---|
> | 0 | | 0, 3 | $\infty$ | $\infty$ | $\infty$ | $\emptyset$ | $S$ |
> | 1 | $S$ | 0, 3 | **2, 4** | **2, 3** | $\infty$ | $S$ | $B, A$ |
> | 2 | $B$ | 0, 3 | 2, 4 | 2, 3 | **5, 5** | $S, B$ | $A, G$ |
> | 3 | $A$ | 0, 3 | 2, 4 | 2, 3 | **4, 4** | $S, B, A$ | $G$ |
> | 4 | $G$: stop, **4** | 0, 3 | 2, 4 | 2, 3 | 4, 4 | $S, B, A, G$ | $\emptyset$ |
>
> **(b) Should we stop when we enqueue a goal?**
>
> ❌: step 2 enqueues $G$ with $g = 5$, before step 3 finds $S, A, G$ of weight 4.

> [!NOTE]
>
> **Q. A line of 9 nodes, in this left-to-right order: $\boldsymbol{-4, -3, -2, -1, s, 1, 2, 3, A}$. The source is $\boldsymbol{s}$ and the target is $\boldsymbol{A}$. Every edge joins neighbouring nodes, has weight 1, and can be used in both directions. $\boldsymbol{M}$ is the node 2, halfway between $\boldsymbol{s}$ and $\boldsymbol{A}$. Every run keeps going until every node is extracted. Tie rule: if two open nodes have the same key, the one further to the left is extracted first.**
>
> **Here $\boldsymbol{d(v)}$, the distance found so far, and $\boldsymbol{\text{key}(v) = d(v) + h(v)}$ are the lecture's $\boldsymbol{g}$ and $\boldsymbol{f}$: relax updates $\boldsymbol{d}$, and only the choice of the next node uses the key.** *(pre-lecture)*
>
> <img src="assets/g81-line-graph.svg" alt="Line -4, -3, -2, -1, s, 1, 2, 3, A; M = node 2" />
>
> **(a) Run 1: plain Dijkstra from $\boldsymbol{s}$, with $\boldsymbol{\text{key} = d}$. In what order are the nodes extracted?**
>
> $s, -1, 1, -2, 2, -3, 3, -4, A$: the key $d$ grows equally in both directions.
>
> **(b) How many nodes are extracted before $\boldsymbol{A}$, and how many of those lie to the left of $\boldsymbol{s}$, the wrong side?**
>
> **8** before $A$, **4** of them on the wrong side: $-1, -2, -3, -4$.
>
> **(c) Run 2: $\boldsymbol{\text{key} = d + h}$, with $\boldsymbol{h}$ = distance to $\boldsymbol{A}$. In what order are the nodes extracted?**
>$$
> \text{key}(1) = 1 + 3 = 4 \qquad \text{key}(-1) = 1 + 5 = 6
> $$
> 
>→ a step toward $A$ keeps the key, a step away adds 2:
> 
>$$
> (d + 1) + (h - 1) = d + h \qquad (d + 1) + (h + 1) = d + h + 2
> $$
> 
>→ $s, 1, 2, 3, A, -1, -2, -3, -4$
> 
>**(d) Is the shortest path tree different in the two runs?**
> 
>❌: in both runs each node's predecessor is its neighbour on the way to $s$, at $d$ = its steps from $s$.
> 
>**(e) Run 3: $\boldsymbol{\text{key} = d + h}$, with $\boldsymbol{h}$ = distance to $\boldsymbol{M}$. Compared with Run 1 (plain Dijkstra) and Run 2 ($\boldsymbol{h}$ = distance to $\boldsymbol{A}$), do you expect $\boldsymbol{A}$ to be extracted earlier or later than in each of them?**
> 
>**Later than in Run 2, earlier than in Run 1**: $s, 1, 2, -1, 3, -2, A, -3, -4$.
> 
>| Key | 2 | 4 | 6 | 8 | 10 |
> |---|---|---|---|---|---|
> | Extracted | $s, 1, 2$ | $-1, 3$ | $-2, A$ | $-3$ | $-4$ |
> 
>**(f) How many nodes are extracted before $\boldsymbol{A}$ in each of the three runs?**
> 
>**8, 4, 6**

## 4. Admissible and Consistent Potentials

- ==**Admissible**== $h$: it never overestimates the remaining distance, and $h(t) = 0$:

  $$
  h(v) \le \delta(v, t) \qquad \forall v \in V
  $$

- ==**Modifiezd weight**== of an edge (reduced weight; the pre-lecture's new weight):
  $$
  w'(u, v) = w(u, v) + h(v) - h(u)
  $$
  
- ==**Consistent**== $h$: the triangle inequality along every edge, i.e. no negative $w'$:
  $$
  h(u) \le w(u, v) + h(v) \iff w'(u, v) \ge 0 \qquad \forall (u, v) \in E
  $$

> [!NOTE]
>
> **Q. (a) Run $\boldsymbol{A^*}$ on the following graph and check that it will terminate with the wrong shortest path to $\boldsymbol{t}$. Use $\boldsymbol{h = 4, 3, 1, 0}$ for $\boldsymbol{s, u, v, t}$.** *(slide exercise, A\* tutorial)*
>
> <img src="assets/lec8.3-astar-exercise.png" alt="s to u 1, u to t 1, s to v 2, v to t 1; h(s) = 4, h(u) = 3, h(v) = 1, h(t) = 0" style="zoom:40%;" />
>
> Cells: $g, f$; bold: changed.
>
> | Step | Extract | $s$ | $u$ | $v$ | $t$ | Closed | $Q$, by $f$ |
> |---|---|---|---|---|---|---|---|
> | 0 | | 0, 4 | $\infty$ | $\infty$ | $\infty$ | $\emptyset$ | $s$ |
> | 1 | $s$ | 0, 4 | **1, 4** | **2, 3** | $\infty$ | $s$ | $v, u$ |
> | 2 | $v$ | 0, 4 | 1, 4 | 2, 3 | **3, 3** | $s, v$ | $t, u$ |
> | 3 | $t$: stop, **3** | 0, 4 | 1, 4 | 2, 3 | 3, 3 | $s, v, t$ | $u$ |
>
> $g[t] = 3$ via $v$, but $\delta(s, t) = 2$ via $u$.
>
> <img src="assets/lec8.3-astar-run.png" alt="A* run: extract s, then v (f = 3), then t (f = 3) before u (f = 4)" style="zoom:25%;" />
>
> **(b) Why?**
>
> $h$ is not admissible, $h(u) = 3 > \delta(u, t) = 1$, so not consistent either (consistent + $h(t) = 0$ $\implies$ admissible), and a modified weight is negative:
>
> $$
> w'(u, t) = w(u, t) + h(t) - h(u) = 1 + 0 - 3 = -2
> $$
>
> → Dijkstra with a negative weight; the runs agree here, as nothing reopens before $t$ comes out
>
> **(c) Other issues?**
>
> Nodes may go back from $S$ to $Q$ (reopen), so the running time has no guarantee → $h$ must be **consistent**, which with $h(t) = 0$ implies admissible.

- **Claim: admissible $\boldsymbol{h}$ → $\boldsymbol{t}$ is extracted with $\boldsymbol{g[t] = C^* = \delta(s, t)}$.**
  - suppose $t$ comes out with $g[t] > C^*$; on an optimal path, let $n$ be the first node without $g = \delta(s, \cdot)$ in $S$: its predecessor has it and relaxed the edge into $n$, so, sub-paths of shortest paths being shortest, $n \in Q$ with $g[n] = \delta(s, n)$
  - $h$ admissible, $h(t) = 0$:

    $$
    f[n] = \delta(s, n) + h(n) \le \delta(s, n) + \delta(n, t) = C^* < g[t] = f[t]
    $$

    → $n$ comes out before $t$: contradiction

<img src="assets/g81-astar-admissible.svg" alt="S extracted; on the optimal path, n is in Q with f(n) at most C*, less than f(t)" />

> Admissible is sufficient, not necessary: on the exercise graph $h = 4, 1, 1, 0$ is neither admissible nor consistent, $h(s) = 4 > \delta(s, t) = 2$, yet A\* extracts $s$ (0, 4), $u$ (1, 2), $t$ (2, 2) and returns 2.
>
> The tutorial's "Iff $h(v) \le \delta(v, \text{goal})$" states what admissible means, as its "Iff $w' \ge 0$" does for consistent.

- ==**Pathmax**==: with $h$ admissible, an $s \rightsquigarrow t$ path through $v$ reached from $u$ also passes $u$, so it costs $\ge g[u] + \delta(u, t) \ge f[u]$; keep that bound:

  $$
  f[v] = \max\big(g[v] + h(v),\ f[u]\big)
  $$

  → $f$ nondecreasing along every path, as with a consistent $h$

> [!NOTE]
>
> **Q. A\* Graph Search Gone Wrong?**
>
> **Graph search: tree search + set of expanded states ("closed set"). Before expanding a node, check to make sure its state has never been expanded before. If not new, skip it, if new add to closed set.**
>
> **Start $\boldsymbol{S}$, goal $\boldsymbol{G}$. Edges $\boldsymbol{S \to A}$ 1, $\boldsymbol{S \to B}$ 1, $\boldsymbol{A \to C}$ 1, $\boldsymbol{B \to C}$ 2, $\boldsymbol{C \to G}$ 3, $\boldsymbol{h}$: $\boldsymbol{S}$ 2, $\boldsymbol{A}$ 4, $\boldsymbol{B}$ 1, $\boldsymbol{C}$ 1, $\boldsymbol{G}$ 0.** *(CS188 reading)*
>
> <img src="assets/g81-cs188-gone-wrong.svg" alt="S to A 1, S to B 1, A to C 1, B to C 2, C to G 3; h = 2, 4, 1, 1, 0" />
>
> **(a) Can graph search wreck completeness? Why/why not?**
>
> - ==**Tree search**==: no record of expanded states, so a state is expanded once per path reaching it; **expand** = the lecture's extract + relax
> - ==**Complete**==: finds a path whenever one exists; ==**optimal**==: the path found is a shortest one
>
> ❌: it skips only states already expanded, so every reachable state is still expanded once.
>
> **(b) How about optimality?**
>
> ✅, it can: $h$ is admissible but not consistent, so $C$ is first expanded on the longer path, and graph search never expands it again.
>
> $$
> \begin{gathered}
> h = 2, 4, 1, 1, 0 \le \delta(\cdot, G) = 5, 4, 5, 3, 0 \qquad (S, A, B, C, G)\\
> w'(A, C) = w(A, C) + h(C) - h(A) = 1 + 1 - 4 = -2
> \end{gathered}
> $$
>
> Cells: $g, f$; bold: changed.
>
> | Step | Extract | $S$ | $A$ | $B$ | $C$ | $G$ | Closed | $Q$, by $f$ |
> |---|---|---|---|---|---|---|---|---|
> | 0 | | 0, 2 | $\infty$ | $\infty$ | $\infty$ | $\infty$ | $\emptyset$ | $S$ |
> | 1 | $S$ | 0, 2 | **1, 5** | **1, 2** | $\infty$ | $\infty$ | $S$ | $B, A$ |
> | 2 | $B$ | 0, 2 | 1, 5 | 1, 2 | **3, 4** | $\infty$ | $S, B$ | $C, A$ |
> | 3 | $C$ | 0, 2 | 1, 5 | 1, 2 | 3, 4 | **6, 6** | $S, B, C$ | $A, G$ |
> | 4 | $A$ | 0, 2 | 1, 5 | 1, 2 | **2, 3** | 6, 6 | $S, B, C, A$ | **$\boldsymbol{C}$**, $G$ |
> | 5 | $C$: closed, skipped | 0, 2 | 1, 5 | 1, 2 | 2, 3 | 6, 6 | $S, B, C, A$ | $G$ |
> | 6 | $G$: stop, **6** | 0, 2 | 1, 5 | 1, 2 | 2, 3 | 6, 6 | all | $\emptyset$ |
>
> The lecture's A\*, which relaxes into the closed set too, puts $C$ back into $Q$ at step 4 ($g$ drops from 3 to 2), extracts it again at step 5 and returns 5.

## 5. A* as Dijkstra on Modified Weights

- $w'$ is an **amortized cost**: the actual cost $w(u, v)$ plus the potential change $h(v) - h(u)$.
- Along a path the $h$ terms cancel, **any** $h$ → every $v_0 \rightsquigarrow v_k$ path shifts by the same $h(v_k) - h(v_0)$ → **same shortest paths**:

  $$
  w'(p) = \sum_{i=1}^{k} \big(w(v_{i-1}, v_i) + h(v_i) - h(v_{i-1})\big) = w(p) + h(v_k) - h(v_0)
  $$

<img src="assets/g81-reduced-weights.svg" alt="A path s to t; each edge's w' adds h(v) - h(u); the sum is w(p) + h(t) - h(s)" />

- **Consistent + $\boldsymbol{h(t) = 0}$ $\boldsymbol{\implies}$ admissible**: on a shortest path $p$ from $v$ to $t$, every $w' \ge 0$ → $0 \le w'(p) = \delta(v, t) + h(t) - h(v)$ → $h(v) \le \delta(v, t)$.
- **Consistent $\boldsymbol{h}$: A\* = Dijkstra on $\boldsymbol{w'}$, step by step**, with ==**$\boldsymbol{g'[v]}$**== = Dijkstra's estimate on $w'$: every path to $v$ shifts by $h(v) - h(s)$ → $g'[v] = f[v] - h(s)$ → the same least key, and each relax test shifts the same on both sides → the same run:
  $$
  g'[v] = g[v] + h(v) - h(s) = f[v] - h(s)
  $$
  
  - inconsistent $h$: A\* puts an improved node of $S$ back into $Q$, Dijkstra does not → the runs split at the first reopening; on the gone-wrong graph Dijkstra on $w'$ returns 6, A\* 5
  - any $h$: A\* = modified Dijkstra on $w'$
  
- With $h$ consistent, $w' \ge 0$: Dijkstra on $w'$, hence A\*, never reopens and extracts by increasing $w'$-distance $\delta'(s, v)$:

  $$
  \delta'(s, v) = \delta(s, v) + h(v) - h(s) \qquad (\text{telescoping})
  $$

  - extracted before $t$: every $v$ with $\delta'(s, v) < \delta'(s, t)$, plus some ties at $=$:

    $$
    \delta(s, v) + h(v) < \delta(s, t) + h(t) \qquad (h(t) = 0: \ \delta(s, v) + h(v) < \delta(s, t))
    $$

  - Run 3, $h(A) = 2$: keys $< 6$ give $s, 1, 2, -1, 3$, then the tie $-2$ → 6 before $A$
- ==**Dominance**==: $h_2$ dominates $h_1$ if $h_2(v) \ge h_1(v)$ $\forall v \in V$, both admissible.
  - both consistent, $h(t) = 0$: the sure set shrinks, so $h_2$ extracts **no more** nodes, ties aside:

    $$
    \{v : \delta(s, v) + h_2(v) < \delta(s, t)\} \subseteq \{v : \delta(s, v) + h_1(v) < \delta(s, t)\}
    $$

  - $h \equiv 0$: $f = g$, plain Dijkstra
  - $h = \delta(\cdot, t)$: $\delta(s, v) + \delta(v, t) < \delta(s, t)$ never holds → only ties, the nodes on shortest $s \rightsquigarrow t$ paths

> [!NOTE]
>
> **Q. The line $\boldsymbol{-4, -3, -2, -1, s, 1, 2, 3, A}$: every edge has weight 1 in both directions, the target is $\boldsymbol{A}$, $\boldsymbol{M}$ is the node 2, and ties go to the node further left. Give every edge a new weight $\boldsymbol{w'(u, v) = w(u, v) + h(v) - h(u)}$, the old weight plus the change of $\boldsymbol{h}$ along the edge, and run plain Dijkstra from $\boldsymbol{s}$ on the new weights, with key = the new distance $\boldsymbol{d'}$, the lecture's $\boldsymbol{g'}$.** *(pre-lecture)*
>
> <img src="assets/g81-line-reduced.svg" alt="The line -4 to A twice: h = distance to A, then h = distance to M; each edge's w' both ways, 0 toward the target of h, 2 away; d' above and h below each node" />
>
> **(a) Use $\boldsymbol{h}$ = distance to $\boldsymbol{A}$. What are the new weights of $\boldsymbol{s \to 1}$ and of $\boldsymbol{s \to -1}$?**
>
> $$
> w'(s, 1) = 1 + 3 - 4 = 0 \qquad w'(s, -1) = 1 + 5 - 4 = 2
> $$
>
> → every edge toward $A$ costs 0, every edge away from $A$ costs 2
>
> **(b) In what order are the nodes extracted, and how does it compare with Run 2 (key $\boldsymbol{d + h}$, same $\boldsymbol{h}$)?**
>
> $s, 1, 2, 3, A$ at $d' = 0$, then $-1, -2, -3, -4$ at $d' = 2, 4, 6, 8$: **Run 2's order**, as $h(s)$ is a constant:
>
> $$
> d'(v) = d(v) + h(v) - h(s) = \text{key}(v) - h(s) \qquad (\text{telescoping})
> $$
>
> **(c) Now use $\boldsymbol{h}$ = distance to $\boldsymbol{M}$. What are the new weights of $\boldsymbol{1 \to 2}$ and of $\boldsymbol{2 \to 3}$?**
>
> $$
> w'(1, 2) = 1 + 0 - 1 = 0 \qquad w'(2, 3) = 1 + 1 - 0 = 2
> $$
>
> → edges toward $M$ cost 0, edges away from $M$ cost 2
>
> **(d) Run plain Dijkstra on these new weights: in what order are the nodes extracted, and how does it compare with Run 3 (key $\boldsymbol{d + h}$, same $\boldsymbol{h}$)?**
>
> | $d'$ | 0 | 2 | 4 | 6 | 8 |
> |---|---|---|---|---|---|
> | Extracted | $s, 1, 2$ | $-1, 3$ | $-2, A$ | $-3$ | $-4$ |
>
> $s, 1, 2, -1, 3, -2, A, -3, -4$: **Run 3's order**.
>
> **(e) Consider two paths from $\boldsymbol{s}$ to $\boldsymbol{A}$. The direct path $\boldsymbol{s, 1, 2, 3, A}$ has old cost 4. The detour $\boldsymbol{s, -1, s, 1, 2, 3, A}$ goes one step to the left and comes back, so its old cost is 6. Use the new weights for $\boldsymbol{h}$ = distance to $\boldsymbol{A}$. What are the costs of these two paths under the new weights?**
>
> **0 and 2**, as the terms $h(v) - h(u)$ telescope along a path:
>
> $$
> w'(p) = w(p) + h(A) - h(s) = w(p) - 4 \implies 4 - 4 = 0, \quad 6 - 4 = 2
> $$
>
> **(f) Consider a grid where every edge has weight 1, $\boldsymbol{s}$ is in the middle and $\boldsymbol{A}$ is 5 steps to the east, in the same row. Roughly how many nodes does plain Dijkstra extract before $\boldsymbol{A}$, and how many does the key $\boldsymbol{d + h}$ ($\boldsymbol{h}$ = number of grid steps to $\boldsymbol{A}$) extract?**
>
> Dijkstra: **41 to 60** before $A$, the 41 nodes within 4 steps plus up to 19 of the 20 at exactly 5, with $4k$ nodes at distance $k \ge 1$:
>
> $$
> \lvert \{v : \delta(s, v) \le 4\} \rvert = 1 + \sum_{k=1}^{4} 4k = 1 + 4 \cdot 10 = 41
> $$
>
> Key $d + h$, with $s = (0, 0)$, $A = (5, 0)$ and $v = (x, y)$:
>
> $$
> d(v) + h(v) = \lvert x \rvert + \lvert x - 5 \rvert + 2\lvert y \rvert \ge 5 \qquad (= 5 \iff 0 \le x \le 5,\ y = 0)
> $$
>
> → only the row from $s$ to $A$ has key 5, every other node $\ge 7$: **5** before $A$ ($s$ and 4 row nodes), 6 with $A$.

## 6. Practical Potentials

### 6.1 Euclidean and Manhattan Distance

- ==**$\boldsymbol{d(u, v)}$**==: the straight-line (Euclidean) distance between the points $u$ and $v$ on the map.
- Maps, $h(u) = d(u, t)$: a road is $\ge$ its straight segment, $w(u, v) \ge d(u, v)$, then the triangle inequality → consistent:

<img src="assets/g81-euclid.svg" alt="Road u-v at least the straight segment; h(u) = d(u,t) at most d(u,v) + d(v,t)" />

- Grids, 4 moves of cost 1: ==**Manhattan distance**==

  $$
  h(u) = \lvert x_u - x_t \rvert + \lvert y_u - y_t \rvert
  $$

  - a move changes $h$ by exactly $1 = w(u, v)$ → $h(u) - h(v) \le w(u, v)$: consistent
  - diagonal moves of cost 1: one move lowers $h$ by 2 → it overestimates

> [!NOTE]
>
> **Q. How do you expect the A\* to work on this example? Grid, $\boldsymbol{h(v) = d(v, t)}$, the straight-line distance.** *(A\* tutorial)*
>
> <img src="assets/lec8.3-astar-wall.png" alt="s, t, a wall, and A*'s explored cells and path" style="zoom:30%;" />
>
> - moving toward $t$ keeps $f = g + h = h(s)$ → straight to the wall
> - at the wall every way raises $f$ → A\* extracts all cells with $\delta(s, v) + h(v) < \delta(s, t)$
> - past the wall's end, $f$ stays constant again → on to $t$ along a shortest path

### 6.2 Landmarks

- ==**Landmarks**==: a few nodes $L \subset V$ picked in advance; Dijkstra from each $l \in L$ on $G$ gives $\delta(l, \cdot)$, on $G^T$ gives $\delta(\cdot, l)$.
- ==**Landmark potential**==: one term per side of $l$, then the max over $L$:

  $$
  h_l(u) = \max\{\delta(u, l) - \delta(t, l),\ \delta(l, t) - \delta(l, u)\} \qquad h(u) = \max_{l \in L} h_l(u)
  $$

- Each term is $\le \delta(u, t)$ by the triangle inequality through $l$ → $h$ admissible, with $h(t) = 0$:

  $$
  \delta(u, l) \le \delta(u, t) + \delta(t, l) \qquad \delta(l, t) \le \delta(l, u) + \delta(u, t)
  $$

<img src="assets/g81-landmark.svg" alt="Landmark l, nodes u and t: delta(u,l) at most delta(u,t) + delta(t,l)" />

- **Tight**, $h_l(u) = \delta(u, t)$, for $l$ before $u$ or behind $t$:
  - $u$ on a shortest $l \rightsquigarrow t$ path: $\delta(l, t) - \delta(l, u) = \delta(u, t)$
  - $t$ on a shortest $u \rightsquigarrow l$ path: $\delta(u, l) - \delta(t, l) = \delta(u, t)$

> [!NOTE]
>
> **Q. We consider the case of speeding up the search for the shortest path to destination $\boldsymbol{t}$ using modified edge weight based on the potential function method.**
>
> **Prove that the potential computed using landmarks is always consistent (same as ‘admissible’, ‘feasible’).**
>
> **In particular, prove that property for the case of using a single landmark and then for the case of using multiple landmarks.** *(HW7, 2024 HW7)*
>
> - names in the question: **feasible** ==consistent==, every $w' \ge 0$; "same as 'admissible'" is loose, as consistent + $h(t) = 0$ $\implies$ admissible, not $\impliedby$
>
> $a_l(u) = \delta(u, l) - \delta(t, l)$ and $b_l(u) = \delta(l, t) - \delta(l, u)$, the two terms of $h_l$; $h = \max_{l \in L} h_l$. Take an edge $(u, v)$:
>
> - **one landmark**: the constant terms cancel, and the triangle inequality $\delta(u, l) \le w(u, v) + \delta(v, l)$ (resp. $\delta(l, v) \le \delta(l, u) + w(u, v)$) gives
>
>   $$
>   w(u, v) + a_l(v) - a_l(u) = w(u, v) + \delta(v, l) - \delta(u, l) \ge 0
>   $$
>
>   and for $b_l$:
>
>   $$
>   w(u, v) + b_l(v) - b_l(u) = w(u, v) + \delta(l, u) - \delta(l, v) \ge 0
>   $$
>
> - **max of consistent potentials is consistent**: $h = \max_i h_i$, every $h_i$ consistent; take $j$ with $h(u) = h_j(u)$, and $h(v) \ge h_j(v)$:
>
>   $$
>   w(u, v) + h(v) - h(u) \ge w(u, v) + h_j(v) - h_j(u) \ge 0
>   $$
>
> - → $a_l, b_l$ → $h_l$ → $h$ consistent; $h(t) = 0$ → admissible too
>
> ❌ 2024 student solution: it drops $b_l$; writes the condition with $\delta(u, v)$ for $w(u, v)$ (true, as $\delta(u, v) \le w(u, v)$, but that step is missing); derives the triangle inequality from the inequality to be proved ($\implies$ where $\impliedby$ is needed); and asserts the max step without proof.

### 6.3 Relaxed Problems

- ==**Relaxed problem**==: more moves allowed → its exact cost is $\delta$ on a graph with more edges:
  - **admissible**: $\le$ the real $\delta$, as every real path is a relaxed path
  - **consistent**: a real edge $(u, v)$ is a relaxed edge, so $h(u) \le w(u, v) + h(v)$ by the triangle inequality in the relaxed graph

> [!NOTE]
>
> **Q. E.g., for the 8-puzzle: $\boldsymbol{h_1(n)}$ = number of misplaced tiles, $\boldsymbol{h_2(n)}$ = total Manhattan distance (i.e., no. of squares from desired location of each tile)**
>
> ```text
>     Start    Goal
>     5 4 _    1 2 3
>     6 1 8    8 _ 4
>     7 3 2    7 6 5
> ```
>
> **$\boldsymbol{h_1(S) =}$** ==7==, **$\boldsymbol{h_2(S) =}$** ==18==
>
> **Why is it admissible?** *(A\* tutorial, AIMA reading, CS188 reading)*
>
> - $h_1$: every tile but 7 is misplaced
> - $h_2 = 2 + 3 + 3 + 2 + 4 + 2 + 0 + 2$, tiles 1 to 8
> - admissible: each is the exact cost of a relaxed puzzle, a tile may jump anywhere ($h_1$), or slide to any adjacent square even if occupied ($h_2$); every real solution is a relaxed one → $h \le$ the real cost
> - $h_2 \ge h_1$ in every state, as a misplaced tile is $\ge 1$ square away → $h_2$ dominates $h_1$
