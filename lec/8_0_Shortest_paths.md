# Lec 8.0, 8.2: Shortest Paths, Bellman–Ford, DAGs, Dijkstra

## Exam Facts

- $G = (V, E)$, $n = \lvert V \rvert$, $m = \lvert E \rvert$, source $s$, $\delta(v) = \delta(s, v)$:

  $$
  w(p) = \sum_{i=1}^{k} w(v_{i-1}, v_i), \qquad \delta(s, v) = \begin{cases} \min_{p:\, s \rightsquigarrow v} w(p) & s \rightsquigarrow v\\ \infty & \text{no path} \end{cases}
  $$

- **Sub-paths of shortest paths are shortest** → last edge $(u, t)$ of a shortest path: $\delta(t) = \delta(u) + w(u, t)$:

  $$
  \text{Bellman: } \delta(s) = 0, \qquad \delta(t) = \min_{(u, t) \in E} \big(\delta(u) + w(u, t)\big)
  $$

  - $\delta$ = the **largest** solution, the **only** one if all cycles $> 0$
- Negative cycle reachable → $\delta = -\infty$ past it; none → some shortest path has **$\boldsymbol{\le n - 1}$ edges**.
- **Relax** $(u, v)$, from $d[s] = 0$, other $d = \infty$:

  $$
  d[v] = \min\big(d[v],\ d[u] + w(u, v)\big), \qquad \pi[v] = u \text{ if } d[v] \text{ drops}
  $$

  - $d \ge \delta$ always; no negative cycle: **no relax can succeed $\boldsymbol{\iff d = \delta}$**, $\pi$ = an SPT
- **Every algorithm relaxes each shortest path's edges in path order**; only the order differs:

| Algorithm | Fits when | Order covering every shortest path | Cost |
|---|---|---|---|
| Bellman–Ford | any $w$ | all $m$ edges $\times$ $(n - 1)$ rounds: round $k$ reaches the $k$-th edge of every shortest path<br>round $n$: some relax still succeeds $\iff$ a reachable negative cycle | **$\boldsymbol{\Theta(nm)}$** |
| DAG | no cycle | topological order: every path's nodes in path order, $m$ relaxes | **$\boldsymbol{\Theta(n + m)}$** |
| Dijkstra | **$\boldsymbol{w \ge 0}$** | the least $d$ in $Q$ next: nodes in increasing $\delta$, $m$ relaxes | **$\boldsymbol{\Theta(n^2)}$** array<br>**$\boldsymbol{\Theta((n + m)\log n)}$** heap |
| modified Dijkstra | no negative cycle | Dijkstra's, plus a node whose $d$ drops<br>goes back into $Q$, even from $S$ | no bound like Dijkstra's $n$ extractions:<br>a node can re-enter $Q$ many times |
| UCS | $w \ge 0$, one goal | Dijkstra's on paths: $H$ holds one entry per path<br>a node can be in $H$ several times, no decrease_key<br>stop when a path to the goal is popped | $O\big(b^{1 + \lfloor C^*/\varepsilon \rfloor}\big)$, $\varepsilon = \min w > 0$ |

- **Trace**: one row per Bellman–Ford round or Dijkstra extraction, with every $d$, and $\pi$ in parentheses if asked, plus a last column only for what the row can't show.
- **Dijkstra**, $w \ge 0$: **$\boldsymbol{v \in S \implies d[v] = \delta(v)}$**, nodes enter $S$ by increasing $\delta$.
- Dijkstra's cost by $Q$:

| $Q$ | insert $\boldsymbol{\times n}$ | extract_min $\boldsymbol{\times n}$ | decrease_key $\boldsymbol{\times m}$ | Dijkstra | Fits when |
|---|---|---|---|---|---|
| array | $\Theta(1)$ | $\Theta(n)$ | $\Theta(1)$ | **$\boldsymbol{\Theta(n^2)}$** | dense |
| binary heap | $\Theta(\log n)$ | $\Theta(\log n)$ | $\Theta(\log n)$ | **$\boldsymbol{\Theta((n + m)\log n)}$** | sparse |
| Fibonacci heap | $\Theta(1)$ | $\Theta(\log n)$ amortized | $\Theta(1)$ amortized | **$\boldsymbol{\Theta(n \log n + m)}$** | best bound |

| Problem | Method | Result |
|---|---|---|
| paths of $\le k$ edges | Bellman–Ford, $k$ rounds | $O(km)$ |
| is $T$ an SPT from $s$? | $d_T(u)$ = weight of $T$'s path $s \rightsquigarrow u$, one DFS of $T$<br>$w(u, v) + d_T(u) \ge d_T(v)$ $\forall (u, v) \in E$ | $\Theta(n + m)$ |
| lengths in $\{1, \dots, k\}$ | length $\ell$ → $\ell$ unit edges, BFS | $O(n + km)$ |
| most reliable route | Dijkstra, $w = -\ln q(e)$, $q(e)$ = P(open) | $O((n + m)\log n)$ |
| Dijkstra, a negative edge | "the rest of a shortest path weighs $\ge 0$" can fail | **may be wrong**, though it terminates |
| negative $w$ only out of $s$ | no negative cycle → a simple shortest path's part<br>after its first $Q$ node has no edge out of $s$ → weighs $\ge 0$ | ✅ correct<br>❌ with a negative cycle, which passes through $s$ |

## 1. Shortest Paths

- $\delta(u, v)$ = the least $w(p)$ over paths $p: u \rightsquigarrow v$, $\infty$ if none; $\delta(v) = \delta(s, v)$:

  $$
  w(p) = \sum_{i=1}^{k} w(v_{i-1}, v_i)
  $$

  - all $w = 1$: BFS distance; shortest paths **to** $t$: from $t$ on $G^T$
- **Sub-paths of shortest paths are shortest**:

  $$
  v_j \text{ on a shortest path } v_0 \rightsquigarrow v_n \implies \delta(v_0, v_n) = \delta(v_0, v_j) + \delta(v_j, v_n)
  $$

<img src="assets/lec8.0-subpaths.png" alt="A shortest path v0 ... vi ... vj ... vn in parts a, b, c; a detour from vi to vj shorter than b by epsilon would shorten the whole path" style="zoom:30%;" />

A shorter $v_i \rightsquigarrow v_j$ (green, $b - \varepsilon$) would shorten $a + b + c$.

- → last edge $(u, t)$ of a shortest path: $\delta(t) = \delta(u) + w(u, t)$; any edge: $\delta(t) \le \delta(u) + w(u, t)$ (triangle inequality)

## 2. Negative Weights and Cycles

<img src="assets/lec8.0-negative-cycle.png" alt="A +3 cycle and a -3 cycle" style="zoom:30%;" />

$c \to d \to c$: $6 - 3 = +3$ per lap, never repeated. $e \to f \to e$: $3 - 6 = -3$ per lap → $e$, $f$, $g$ at $-\infty$.

- ==**Negative cycle**==: a cycle $C$ with $w(C) < 0$; each lap lowers a path's weight by $\lvert w(C) \rvert$, so:

  $$
  \delta(v) = -\infty \iff \text{some path } s \rightsquigarrow v \text{ passes through a negative cycle}
  $$

- **For $\boldsymbol{\delta}$ to exist, negative edges matter only through negative cycles**; an algorithm can still fail on a negative edge with no negative cycle (Dijkstra).
- With no negative cycle, cutting a cycle $C$ out of a path never adds weight, as $w(C) \ge 0$:
  - a shortest path can be taken **simple**: $\le n$ nodes, so $\le n - 1$ edges
  - finitely many simple paths → $\delta(v)$ is attained, finite $\iff s \rightsquigarrow v$
  - but there can be exponentially many simple paths, so listing them is no algorithm

## 3. Bellman Equations and Shortest-Path Trees

- ==**Bellman equations**==, no negative cycle:

  $$
  \delta(s) = 0, \qquad \delta(t) = \min_{(u, t) \in E} \big(\delta(u) + w(u, t)\big) \quad \forall t \ne s
  $$

  - min at the last edge of a shortest path; other edges give $\ge$
  - $\delta$ = the **largest** solution, the **only** one if all cycles weigh $> 0$

> The slide's bare "unique" fails with a zero cycle: $s \to a$ 1, $a \to b$ 0, $b \to a$ 0 also solves with $\delta'(a) = \delta'(b) = \frac{1}{2}$.
>
> <img src="assets/g80-unique-fails.svg" alt="s to a 1, a to b 0, b to a 0: a zero cycle" />

- ==**Shortest-path tree (SPT)**==: a tree rooted at $s$ on the reachable nodes, its path to each $v$ shortest; stored as $\pi$, not unique.

> [!NOTE]
>
> **Q. Positive weights. The shortest distances satisfy the Bellman equations, and each $\boldsymbol{t.\pi}$ is a minimizing $\boldsymbol{u}$:**
>$$
> \delta(t) = \min_{(u, t) \in E} \{\delta(u) + w(u, t)\}, \qquad \delta(s) = 0
> $$
> 
>**Solve the Bellman equations for $\boldsymbol{\delta(t)}$, $\boldsymbol{\forall t}$; follow pointers $\boldsymbol{t.\pi}$ backwards to $\boldsymbol{s}$. This defines an SPT. Why?** *(slide question)*
> 
>- $\pi[t]$ attains the min → every pointer edge is tight: $\delta(t) = \delta(\pi[t]) + w(\pi[t], t)$
> - $w > 0$ → $\delta(\pi[t]) < \delta(t)$: walking back along $\pi$, $\delta$ strictly drops, so no node repeats and the walk ends at $s$, the only node without $\pi$ → a tree rooted at $s$
> - a pointer path $s = v_0, \dots, v_k = t$ telescopes to $\delta(t)$ → shortest:
> 
>  $$
>   \sum_{i=1}^{k} w(v_{i-1}, v_i) = \sum_{i=1}^{k} \big(\delta(v_i) - \delta(v_{i-1})\big) = \delta(t) - \delta(s) = \delta(t)
>   $$

## 4. Relaxation

- ==**Relax**== $(u, v)$ (DPV's `update`; slides $\hat\delta(v)$, $v.d$): **succeeds** $\iff d[u] + w(u, v) < d[v]$:

  $$
  d[v] = \min\big(d[v],\ d[u] + w(u, v)\big), \qquad \pi[v] = u \text{ if } d[v] \text{ drops}
  $$

  - start: $d[s] = 0$; $d[v] = \infty$, $\pi[v] = \text{nil}$ for $v \ne s$
  - $d[v]$ = a real path's weight → ==**safe**==: $d \ge \delta$
- ==**Path relaxation**==: relax a shortest path's edges in order, others mixed in → $d = \delta$ along it, as each prefix is shortest.
- No negative cycle: **no relax can succeed $\boldsymbol{\iff d = \delta}$**, then $\pi$ = an SPT.

> [!NOTE]
>
> **Q. Relaxing $\boldsymbol{(u, v)}$ succeeds when $\boldsymbol{d[u] + w(u, v) < d[v]}$, and then sets $\boldsymbol{d[v] = d[u] + w(u, v)}$. Graph: $\boldsymbol{0 \to a}$ 1, $\boldsymbol{0 \to b}$ 3, $\boldsymbol{a \to b}$ 1, $\boldsymbol{b \to a}$ 1, from node 0.**
>
> <img src="assets/g80-relax-question.svg" alt="0 to a 1, 0 to b 3, a to b 1, b to a 1" />
>
> **Algorithm: Keep relaxing edges successfully until no more possible. $\boldsymbol{\implies}$ Shortest path tree**
>
> **is this a good algorithm?** *(slide question)*
>
> | Order | $(d[a], d[b])$ after each success |
> |---|---|
> | $0a, ab$ | $(1, \infty)$, $(1, 2)$ |
> | $0b, ba, 0a, ab$ | $(\infty, 3)$, $(4, 3)$, $(1, 3)$, $(1, 2)$ |
>
> - ✅ correct: it stops only when no relax can succeed, so $d = \delta$: $d[a] = 1$, $d[b] = 2$, SPT $0 \to a \to b$
> - ❌ good: the number of successful relaxes depends on the order, 2 or 4 here, and the algorithm leaves the order open → fix one: Bellman–Ford

## 5. Bellman–Ford

> [!NOTE]
>
> **Q. If we knew an SPT, we have solved our problem of finding $\boldsymbol{\delta(.)}$. It gives us the order of solving the Bellman equations: on each level going away from $\boldsymbol{s}$. How to use this interesting observation?**
>
> **Iterative algorithm: we start with some safe estimate $\boldsymbol{\hat\delta(.) = \infty}$ of $\boldsymbol{\delta(.)}$ and keep improving it by relaxations until we get to the actual $\boldsymbol{\delta(.)}$. Do until nothing changes: Relax one all edges in this graph (in any order). What will happen at the end?** *(slide question)*
>
> Round $k$ relaxes the $k$-th edge of every shortest path → **after round $\boldsymbol{k}$, every node with a $\boldsymbol{\le k}$-edge shortest path has $\boldsymbol{d = \delta}$**, any order within the round:
>
> <img src="assets/lec8.0-bf-rounds-spt.png" alt="An SPT s, a, b, c, d, e, g: after round 0 only s is right, after round 1 level 1, after round 4 all" style="zoom:25%;" />
>
> - some shortest path has $\le n - 1$ edges → after **$\boldsymbol{n - 1}$ rounds** $d = \delta$; then nothing changes, unless a negative cycle is reachable

```python
import math

def bellman_ford(G, s):                 # G[u] = [(v, w(u, v)), ...]
    d = {u: math.inf for u in G}
    parent = {u: None for u in G}
    d[s] = 0
    for _ in range(len(G) - 1):         # n - 1 rounds
        for u in G:
            for v, w in G[u]:
                if d[u] + w < d[v]:     # relax (u, v)
                    d[v], parent[v] = d[u] + w, u
    for u in G:                         # round n
        for v, w in G[u]:
            if d[u] + w < d[v]:         # a relax still succeeds: a negative cycle
                return None
    return d, parent
```

- **Cost**:

  $$
  \begin{aligned}
  T &= \Theta(n) + (n - 1) \cdot \Theta(m) + \Theta(m) = \Theta(nm) && (\text{start};\ n - 1 \text{ rounds};\ \text{round } n)\\
  &= \Theta(n^3) \text{ dense},\ \Theta(n^2) \text{ sparse} && (m = \Theta(n^2),\ \Theta(n))
  \end{aligned}
  $$

- Stop early after a round in which no relax succeeds: then $d = \delta$ and no negative cycle is reachable.

<img src="assets/lec8.0-bellman-ford-run.png" alt="Bellman-Ford on CLRS's 5-node graph, one panel per round" style="zoom:30%;" />

Bellman–Ford from $s$, the start and then one panel per round, each round relaxing $(t, x), (t, y), (t, z), (x, t), (y, x), (y, z), (z, x), (z, s), (s, t), (s, y)$ in this order: numbers = $d$, shaded edges = $\pi$, the last panel is final.

- **In place**: each edge sees the updates made earlier in its round → the order changes the intermediate rows, never the final $d$ when no negative cycle is reachable.
- **Synchronous**, as in the slides' Example 2 (the node-0 exercise below): row $k$ is computed from row $k - 1$ only:

  $$
  d_k[v] = \min\Big(d_{k-1}[v],\ \min_{(u, v) \in E} \big(d_{k-1}[u] + w(u, v)\big)\Big)
  $$

  → $d_k[v]$ = the least weight of a path with $\le k$ edges

> [!NOTE]
>
> **Q. We got an algorithm! (a) Start with a safe estimate of shortest distances for all nodes. (b) Perform $\boldsymbol{\lvert V \rvert - 1}$ times "relax all edges of $\boldsymbol{G}$": to compute $\boldsymbol{\delta(u)}$ for all nodes $\boldsymbol{u \in V}$.**
>
> **OK! but only if no negative cycles (since then, unique shortest distances). How to test for negative cycles?** *(slide question)*
>
> Round $n$: some $d[u] + w(u, v) < d[v]$ $\iff$ a negative cycle is reachable from $s$.
>
> - no reachable negative cycle → $d = \delta$ after $n - 1$ rounds → no relax succeeds (triangle inequality)
> - no relax succeeds → sum $d[v] \le d[u] + w(u, v)$ around a reachable cycle $C$: each node appears once as $u$, once as $v$, and its $d$ is finite (reachable → a path of $\le n - 1$ edges → $d < \infty$ after $n - 1$ rounds) → the $d$'s cancel → $w(C) \ge 0$
>
>   $$
>   \sum_{(u, v) \in C} d[v] \le \sum_{(u, v) \in C} d[u] + w(C) \implies 0 \le w(C)
>   $$

> [!NOTE]
>
> **Q. Find the shortest path from node 0.** *(slide exercise, Example 2)*
>
> <img src="assets/lec8.0-example2.png" alt="Graph on nodes 0 to 6" style="zoom:30%;" />
>
> | Round | node 1 | 2 | 3 | 4 | 5 | 6 |
> |---|---|---|---|---|---|---|
> | 1 | 6 (0) | 5 (0) | 5 (0) | $\infty$ | $\infty$ | $\infty$ |
> | 2 | 3 (2) | 3 (3) | 5 | 5 (1) | 4 (3) | $\infty$ |
> | 3 | 1 (2) | 3 | 5 | 2 (1) | 4 | 7 (5) |
> | 4 | 1 | 3 | 5 | 0 (1) | 4 | 5 (4) |
> | 5 | 1 | 3 | 5 | 0 | 4 | 3 (4) |
> | 6 | 1 | 3 | 5 | 0 | 4 | 3 |
>
> Synchronous rows. SPT: $0 \to 3 \to 2 \to 1 \to 4 \to 6$, $3 \to 5$.

> [!NOTE]
>
> **Q. Use Bellman-Ford algorithm to answer the following questions for the following graph.**
>
> <img src="assets/hw7-graph.png" alt="Directed graph A to G: A-B 4, A-C 17, B-D 4, C-D -13, D-E 2, D-F 8, E-G 2, F-G -6" style="zoom:30%;" />
>
> **Show the iteration table and resulting shortest-path tree, assuming the order of edges relaxed at each iteration = A-B, B-D, A-C, C-D, D-E, E-G, D-F, F-G.** *(HW7, 2024 HW7)*
>
> | Round | $B$ | $C$ | $D$ | $E$ | $F$ | $G$ | In the round |
> |---|---|---|---|---|---|---|---|
> | 1 | 4 ($A$) | 17 ($A$) | 4 ($C$) | 6 ($D$) | 12 ($D$) | 6 ($F$) | $D$: 8 by B-D, 4 by C-D; $G$: 8 by E-G, 6 by F-G |
> | 2 | 4 | 17 | 4 | 6 | 12 | 6 | no change, nor in 3–6 |
>
> SPT: $A \to B, C$, $C \to D$, $D \to E, F$, $F \to G$.
>
> ❌ 2024 student table: synchronous, not the given order.

> [!NOTE]
>
> **Q. You are given a directed graph with (possibly negative) weighted edges, in which the shortest path between any two vertices is guaranteed to have at most $\boldsymbol{k}$ edges. Give an algorithm that finds the shortest path between two vertices $\boldsymbol{u}$ and $\boldsymbol{v}$ in $\boldsymbol{O(k\lvert E \rvert)}$ time.** *(HW7, 2024 HW7, DPV 4.10)*
>
> - Bellman–Ford from $u$, **$\boldsymbol{k}$ rounds**: every shortest path has $\le k$ edges, so $d = \delta$ after round $k$, and $\pi$ gives the path
> - $\Theta(n + km) = O(k\lvert E \rvert)$, as $n \le 2m$ when every node lies on an edge

> [!NOTE]
>
> **Q. You are given a directed graph $\boldsymbol{G = (V, E)}$ with (possibly negative) weighted edges, along with a specific node $\boldsymbol{s \in V}$ and a tree $\boldsymbol{T = (V, E')}$, $\boldsymbol{E' \subseteq E}$. Give an algorithm that checks whether $\boldsymbol{T}$ is a shortest-path tree for $\boldsymbol{G}$ with starting point $\boldsymbol{s}$. Your algorithm should run in linear time.**
>
> **Hint: Let $\boldsymbol{d_T(u, v)}$ be the distance between $\boldsymbol{u}$ and $\boldsymbol{v}$ along the edges of $\boldsymbol{T}$. Explain how it can be computed it in linear time. Then, consider the following test: for any edge $\boldsymbol{(u, v) = e \in E - E'}$, i.e., every $\boldsymbol{e}$ not belonging to the tree, check that $\boldsymbol{w(u, v) + d_T(s, u) \ge d_T(s, v)}$. Prove that this will succeed for all $\boldsymbol{e \in E - E'}$ if and only if $\boldsymbol{T}$ is a correct shortest path tree from $\boldsymbol{s}$. How to prove that? Consider a run of the Bellman-Ford algorithm for shortest paths starting at $\boldsymbol{s}$. Consider the first update $\boldsymbol{(u, v)}$ causing the distance of $\boldsymbol{v}$ to drop below $\boldsymbol{d_T(s, v)}$. Show that this edge $\boldsymbol{(u, v)}$ will not pass the test defined above.** *(HW7, 2024 HW7, DPV 4.7)*
>
> 1. one traversal of $T$ from $s$: $d_T(v) = d_T(\text{parent}) + w(\text{parent}, v)$, $\Theta(n)$
> 2. check $d_T(v) \le d_T(u) + w(u, v)$ on every edge $(u, v)$ (tree edges hold with equality), $\Theta(m)$
> 3. **$T$ is an SPT $\iff$ $T$ reaches every node and every edge passes**: $\boldsymbol{\Theta(n + m)}$
>
> - **⟹**: $d_T = \delta$, and $\delta$ satisfies the triangle inequality.
> - **⟸**: add the checks along any path $s = v_0, \dots, v_k = v$ → $d_T(v) \le w(\text{path})$ → $d_T(v) \le \delta(v)$; and $d_T(v)$ is the weight of $T$'s path → $d_T(v) \ge \delta(v)$ → $d_T = \delta$:
>
>   $$
>   d_T(v) \le d_T(v_{k-1}) + w(v_{k-1}, v) \le \dots \le d_T(s) + \sum_{i=1}^{k} w(v_{i-1}, v_i) = w(\text{path})
>   $$
>
> ❌ 2024 student: $O(\lvert V \rvert)$, but the test reads $E - E'$.

## 6. DAG Shortest Paths

> [!NOTE]
>
> **Q. Only relaxations along the shortest-path tree $\boldsymbol{\to}$ shortest distance. But cannot guess the shortest-path tree… unless we solve the whole problem first! Hmmm… how to avoid $\boldsymbol{V \times E}$ relaxations?**
>
> **Some special case where we can guess the sequence of the relaxations and relax each edge only once?** *(slide question)*
>
> Relax each edge $(u, v)$ **once, after $\boldsymbol{d[u] = \delta(u)}$ is final**:
>
> - DAG: **topological order** (decreasing post) has every path in path order → path relaxation
>   - never uses $w \ge 0$ → **any $\boldsymbol{w}$**; **$\boldsymbol{\Theta(n + m)}$**: the DFS + each edge once
>   - longest paths in a DAG: negate every $w$, then the same run
>
> - all $w \ge 0$: nodes by **increasing $\boldsymbol{\delta}$**, Dijkstra

```python
def dag_shortest_paths(G, s, order):    # order: topological, by decreasing post
    d = {u: math.inf for u in G}
    parent = {u: None for u in G}
    d[s] = 0
    for u in order:                     # d[u] is final when u's turn comes
        for v, w in G[u]:
            if d[u] + w < d[v]:         # relax (u, v), once
                d[v], parent[v] = d[u] + w, u
    return d, parent
```

## 7. Dijkstra's Algorithm

- Dijkstra simulates **alarm clocks**: a signal leaves $s$, takes time $w \ge 0$ per edge, and reaches the nodes in increasing $\delta$.
- ==**Closed set $\boldsymbol{S}$**==: the nodes already extracted; with $w \ge 0$, $v \in S \implies d[v] = \delta(v)$, false with a negative edge.
- ==**Open set $\boldsymbol{Q}$**== $= V - S$: a min-priority queue on $d$, with $d = \infty$ where no alarm is set.
- Start with the initialization, $S = \emptyset$, $Q = V$, then repeat until $Q = \emptyset$: the next alarm = extract_min $u$, move $u$ into $S$, relax $u$'s out-edges.
  - the extracted $d$ never drops: when $u$ leaves $Q$, every key in $Q$ is $\ge d[u]$, and relaxing sets keys $d[u] + w \ge d[u]$
  - $n$ inserts, $n$ extractions, and $\le m$ decrease_keys, as each node leaves $Q$ once and relaxes each out-edge once:

    $$
    \begin{aligned}
    T &= n \cdot T_{\text{insert}} + n \cdot T_{\text{extract\_min}} + m \cdot T_{\text{decrease\_key}}\\
    T_{\text{array}} &= \Theta(n + n^2 + m) = \Theta(n^2) && (m \le n^2)
    \end{aligned}
    $$

  - the binary heap's $\Theta((n + m)\log n)$ beats the array's $\Theta(n^2)$ once $m < \frac{n^2}{\log n}$ (sparse); the array wins at $m = \Theta(n^2)$ (dense)
- With all $w = 1$, Dijkstra = BFS.
- Dijkstra extracts every node with $\delta < \delta(t)$ before $t$ → wasteful for one target $t$; stopping when $t$ is extracted is UCS.

```python
import heapq

def dijkstra(G, s):                     # every w(u, v) >= 0
    d = {u: math.inf for u in G}
    parent = {u: None for u in G}
    d[s] = 0
    H = [(0, s)]                        # Q: a min-heap of (d[v], v)
    while H:
        du, u = heapq.heappop(H)        # extract_min
        if du > d[u]:                   # an old key of u: skip
            continue
        for v, w in G[u]:               # u enters S: d[u] = δ(u) if all w >= 0
            if du + w < d[v]:           # relax: a new key instead of decrease_key
                d[v], parent[v] = du + w, u
                heapq.heappush(H, (d[v], v))
    return d, parent
```

- Python's `heapq` has no decrease_key: a relax pushes a new key, and the old one is skipped when popped → $\le m + 1$ entries, still $\Theta((n + m)\log n)$, as $\log m \le 2\log n$.
- With $w \ge 0$, $d[u]$ never drops after $u$'s first valid pop → each node is scanned once.

<img src="assets/lec8.2-dijkstra-run.png" alt="Dijkstra on CLRS's 5-node graph s, t, x, y, z, one panel per extraction" style="zoom:30%;" />

Dijkstra from $s$, the start (a) and then one panel per extraction: black = $S$ (final), white = $Q$, gray = the next extract_min (least $d$ in $Q$), numbers = $d$, shaded edges = $\pi$. Each step: extract the least $d$, relax its out-edges, repeat.

### 7.1 Correctness

<img src="assets/lec8.2-dijkstra-proof.png" alt="Two cases of the proof" style="zoom:30%;" />

The figure's $\delta(t) = 9 < d[t] = 10$ is impossible, whether the path goes via $z' \in S$ or via $v \in Q$.

- **Claim: extracted $\boldsymbol{t}$ has $\boldsymbol{d[t] = \delta(t)}$**, by induction:
  - $p$ = a shortest path to $t$, $v$ = its first node in $Q$: the node before $v$ is in $S$ and relaxed into $v$ → $d[v] = \delta(v)$ (sub-path)
  - rest of $p$ $\ge 0$ → $\delta(v) \le \delta(t)$; $t$ least in $Q$ → $d[t] \le d[v]$:

$$
\delta(t) \le d[t] \le d[v] = \delta(v) \le \delta(t)
$$

- **$\boldsymbol{w \ge 0}$ used once**: $\delta(v) \le \delta(t)$.

> [!NOTE]
>
> **Q. Edges $\boldsymbol{s \to a}$ 6, $\boldsymbol{s \to b}$ 2, $\boldsymbol{b \to a}$ 3, $\boldsymbol{b \to c}$ 9, $\boldsymbol{a \to c}$ 2, $\boldsymbol{a \to d}$ 8, $\boldsymbol{c \to d}$ 1. Bellman–Ford repeats $\boldsymbol{n - 1 = 4}$ rounds of "relax every edge, in the fixed order": $\boldsymbol{c \to d}$, $\boldsymbol{a \to c}$, $\boldsymbol{a \to d}$, $\boldsymbol{b \to a}$, $\boldsymbol{b \to c}$, $\boldsymbol{s \to a}$, $\boldsymbol{s \to b}$, starting from $\boldsymbol{d[s] = 0}$ and $\boldsymbol{d[v] = \infty}$ for the other nodes.** *(pre-lecture)*
>
> <img src="assets/prelec8.1-graph.png" alt="s to a 6, s to b 2, b to a 3, b to c 9, a to c 2, a to d 8, c to d 1" style="zoom:45%;" />
>
> **(a) After round 1, which $\boldsymbol{d}$ values changed, and what are their new values?**
>
> Only $d[a]$ and $d[b]$, by the last two edges: the first 5 start at nodes with $d = \infty$.
>
> $$
> d[a] = 0 + 6 = 6 \qquad d[b] = 0 + 2 = 2 \qquad (\pi = s)
> $$
>
> **The rounds, in the same edge order, with each new value's $\boldsymbol{\pi}$ in parentheses:**
>
> | Round | $a$ | $b$ | $c$ | $d$ |
> |---|---|---|---|---|
> | 1 | 6 ($s$) | 2 ($s$) | $\infty$ | $\infty$ |
> | 2 | 5 ($b$) | 2 | 8 ($a$) | 14 ($a$) |
> | 3 | 5 | 2 | 7 ($a$) | 9 ($c$) |
> | 4 | 5 | 2 | 7 | 8 ($c$) |
>
> **(b) Following $\boldsymbol{\pi}$ backwards from $\boldsymbol{d}$, what path do you get from $\boldsymbol{s}$ to $\boldsymbol{d}$, and what is its total weight?**
>
> Path $s, b, a, c, d$, weight $2 + 3 + 2 + 1 = 8 = d[d]$.
>
> **(c) In which round did each of $\boldsymbol{b}$, $\boldsymbol{a}$, $\boldsymbol{c}$ and $\boldsymbol{d}$ first get its final value?**
>
> $b$: round 1, $a$: 2, $c$: 3, $d$: 4.
>
> **(d) Suppose we add one more edge to the graph: $\boldsymbol{d \to b}$ with weight $\boldsymbol{-12}$. What does $\boldsymbol{\text{relax}(d, b)}$ do now?**
>
> It lowers $d[b]$ to $-4$, even after the last round:
>
> $$
> d[d] + w(d, b) = 8 - 12 = -4 < 2 = d[b]
> $$
>
> Then $a$, $c$, $d$ drop, and $d \to b$ lowers $b$ again, forever: the cycle $b, a, c, d, b$ is negative.
>
> $$
> w(b, a) + w(a, c) + w(c, d) + w(d, b) = 3 + 2 + 1 - 12 = -6 < 0
> $$
>
> **(e) Run Dijkstra from $\boldsymbol{s}$ on the same graph, without $\boldsymbol{d \to b}$. In what order did the nodes enter $\boldsymbol{S}$, and what do you notice about their distances?**
>
> | Extract | $s$ | $a$ | $b$ | $c$ | $d$ | $S$ | $Q$ |
> |---|---|---|---|---|---|---|---|
> | | 0 | $\infty$ | $\infty$ | $\infty$ | $\infty$ | $\emptyset$ | $s, a, b, c, d$ |
> | $s$ | 0 | **6** ($s$) | **2** ($s$) | $\infty$ | $\infty$ | $s$ | $a, b, c, d$ |
> | $b$ | 0 | **5** ($b$) | 2 | **11** ($b$) | $\infty$ | $s, b$ | $a, c, d$ |
> | $a$ | 0 | 5 | 2 | **7** ($a$) | **13** ($a$) | $s, b, a$ | $c, d$ |
> | $c$ | 0 | 5 | 2 | 7 | **8** ($c$) | $s, b, a, c$ | $d$ |
> | $d$ | 0 | 5 | 2 | 7 | 8 | $s, b, a, c, d$ | $\emptyset$ |
>
> $s, b, a, c, d$, at distances $0, 2, 5, 7, 8$: **in increasing distance from $\boldsymbol{s}$**.
>
> **(f) How many relaxations did Dijkstra perform in total, and how many did Bellman–Ford perform in its four rounds?**
>
> Dijkstra relaxes the out-edges of each extracted node once, Bellman–Ford all 7 edges per round:
>
> $$
> \text{Dijkstra: } 2 + 2 + 2 + 1 + 0 = 7 \qquad \text{Bellman–Ford: } 4 \cdot 7 = 28
> $$

> [!NOTE]
>
> **Q. Suppose the graph $\boldsymbol{G = (V, E)}$ has edges of length $\boldsymbol{\in \{1, 2\}}$. Propose an algorithm that runs in $\boldsymbol{O(\lvert V \rvert + \lvert E \rvert)}$ for creating the shortest path tree.**
>
> **Bonus question (10 pt): what would the complexity of using this algorithm be as a function of $\boldsymbol{n, m, k}$ when the edge lengths are $\boldsymbol{\in \{1, 2, \dots, k\}}$?** *(2021 midterm)*
>
> 1. split each length-2 edge into two unit edges through a new node
> 2. BFS from $s$ on the new graph: $\text{level}[v]$ = its number of unit edges from $s$ (7_0) $= \delta(v)$ for original $v$:
>    - a path of length $L$ in $G$ is a path of $L$ unit edges in the new graph
>    - a new node has one in-edge and one out-edge, so every path of the new graph between original nodes runs through whole split edges: a path of $G$ of the same length
> 3. read the SPT off the BFS pointers: $\pi[v] = u$ if $v$'s BFS parent is $u$ or the new node of $(u, v)$; new nodes are dropped (one that is a BFS leaf leaves no edge)
>
> - $\le n + m$ nodes, $\le 2m$ edges: $\Theta(n + m)$
> - **bonus**: length $\ell$ → $\ell$ unit edges, $\le n + (k - 1)m$ nodes, $\le km$ edges: **$\boldsymbol{O(n + km)}$**

> [!NOTE]
>
> **Q. Consider a graph $\boldsymbol{G}$ in which its vertices $\boldsymbol{V}$ represent cities, and the edges $\boldsymbol{E}$ represent roads that connect cities. A delivery company is planning a route from a particular city $\boldsymbol{u}$ to another city $\boldsymbol{v}$. This company knows the probability $\boldsymbol{p(e) \in [0, 1]}$ that a given road $\boldsymbol{e \in E}$ is closed (blocked). A route connecting two cities is a sequence of roads and it is closed if any of its roads is closed. Alternatively, a route is open if all its roads are open.** *(HW7, 2024 HW7)*
>
> **(a) Use Dijkstra's algorithm to find a route with minimum probability of being closed. Assume that road closures are independent.**
>
> **Hint: Transform the problem so that the optimization problem becomes one of finding shortest paths for appropriately defined positive weights on the edges.**
>
> - $q(e) = 1 - p(e)$ = the probability that road $e$ is open → a route $r$ is open with probability $\prod_{e \in r} q(e)$ (independence) → least closed = largest $\prod_{e \in r} q(e)$ = smallest $\sum_{e \in r} -\ln q(e)$:
>
>   $$
>   P(r \text{ closed}) = 1 - \prod_{e \in r} q(e), \qquad w(e) = -\ln q(e) \ge 0
>   $$
>
> - drop $e$ if $p(e) = 1$
> - Dijkstra from $u$: the $\pi$ path to $v$, $P(\text{closed}) = 1 - e^{-\delta(u, v)}$
>
> **(b) Make appropriate changes to Dijkstra's algorithm to compute paths with the largest product of edge weights and use this algorithm to solve the problem.**
>
> - $o[y]$ = the largest open-probability of a route $u \rightsquigarrow y$ found so far (the official solution's name); start with $o[u] = 1$ and every other $o = 0$, use extract_max, and relax by:
>
>   $$
>   o[y] = \max\big(o[y],\ o[x] \cdot q(x, y)\big), \qquad \pi[y] = x \text{ if } o[y] \text{ rises}
>   $$
>
> - correct: with $D = -\ln o$, extract_max on $o$ is extract_min on $D$, and each relax is Dijkstra's on $w = -\ln q \ge 0$:
>
>   $$
>   o[x] \cdot q(x, y) > o[y] \iff D[x] + w(x, y) < D[y]
>   $$
>
>   → (b) runs (a)'s Dijkstra step by step: answer $1 - o[v]$
>
> - (a), (b): $O((n + m)\log n)$
>
> ❌ 2024 student `Product-Relax` keeps `v.d > u.d * w(u, v)`: the smallest product.

## 8. Dijkstra with Negative Weights

- A negative edge can lower $d[u]$, $u \in S$ → **$\boldsymbol{S}$ not final**.
- ==**Modified Dijkstra**==: a node whose $d$ strictly drops **goes (back) into $\boldsymbol{Q}$**, even from $S$; stop when $Q = \emptyset$:
  - ==no negative cycle → it stops, with $d = \delta$; a negative cycle → it never stops==
  - a node can be extracted many times → no bound like Dijkstra's $n$ extractions
  - the code above, run with negative weights, already is it: it skips only old keys, so a node improved after its extraction is pushed, popped and scanned again

> [!NOTE]
>
> **Q. Dijkstra with negative weights, from $\boldsymbol{s}$: $\boldsymbol{t}$ is extracted with $\boldsymbol{d[t] = 2}$, while $\boldsymbol{v}$ is still in $\boldsymbol{Q}$.**
>
> <img src="assets/lec8.2-negative-weights.png" alt="s to u 1, s to v 3, v to u -3, u to t 1, from s with d = 0" style="zoom:30%;" />
>
> **stop here?**
>
> **Let's continue the alg until all nodes are in $\boldsymbol{S}$.** *(slide question)*
>
> | Extract | $s$ | $u$ | $v$ | $t$ | $S$ | $Q$, **back in** |
> |---|---|---|---|---|---|---|
> | | 0 | $\infty$ | $\infty$ | $\infty$ | $\emptyset$ | $s, u, v, t$ |
> | $s$ | 0 | **1** | **3** | $\infty$ | $s$ | $u, v, t$ |
> | $u$ | 0 | 1 | 3 | **2** | $s, u$ | $v, t$ |
> | $t$ | 0 | 1 | 3 | 2 | $s, u, t$ | $v$ |
> | $v$ | 0 | **0** | 3 | 2 | $s, t, v$ | **$\boldsymbol{u}$** |
> | $u$ | 0 | 0 | 3 | **1** | $s, u, v$ | **$\boldsymbol{t}$** |
> | $t$ | 0 | 0 | 3 | 1 | $s, u, v, t$ | $\emptyset$ |
>
> ❌ stop at $t = 2$: $v \in Q$ still lowers $u \in S$ from 1 to $3 - 3 = 0$ through the edge $v \to u$ of weight $-3$ → $\delta(t) = 0 + 1 = 1$.

> [!NOTE]
>
> **Q. Consider the following directed graph with negative edges: $\boldsymbol{V = \{A, B, C, D\}}$, $\boldsymbol{w_{AB} = 5}$, $\boldsymbol{w_{AC} = 3}$, $\boldsymbol{w_{AD} = 2}$, $\boldsymbol{w_{BC} = -10}$, $\boldsymbol{w_{CD} = -2}$, starting node $\boldsymbol{= A}$. Show the resulting iteration table (one row per iteration $\boldsymbol{0, 1, 2, \dots}$), with the value of the shortest distance for each node and the set of nodes in $\boldsymbol{Q}$. What is the problem and why it happens?** *(HW7, 2024 HW7)*
>
> <img src="assets/hw7-p1-graph.png" alt="A to B 5, A to C 3, A to D 2, B to C -10, C to D -2" style="zoom:30%;" />
>
> | Extract | $B$ | $C$ | $D$ | $Q$ after |
> |---|---|---|---|---|
> | init | $\infty$ | $\infty$ | $\infty$ | $A, B, C, D$ |
> | $A$ 0 | 5 | 3 | 2 | $B, C, D$ |
> | $D$ 2 | 5 | 3 | 2 | $B, C$ |
> | $C$ 3 | 5 | 3 | 1 | $B$ |
> | $B$ 5 | 5 | $-5$ | 1 | $\emptyset$ |
>
> - problem: $D = 1$, yet $\delta(D) = 5 - 10 - 2 = -7$
> - why: $C \in S$ at 3 before $B$ lowers it to $-5$ → $C \to D$ never relaxed again
>
> ❌ 2024 student table: $D = 1$ at iteration 2, but $C \to D$ acts at 3.

> [!NOTE]
>
> **Q. In the following modified Dijkstra's algorithm each vertex $\boldsymbol{v}$ will be pushed back to the priority queue $\boldsymbol{Q}$ each time it is successfully relaxed, i.e., $\boldsymbol{v.d > u.d + w(u, v)}$, unless we are certain that it was there already, i.e., $\boldsymbol{v.d = \infty}$. This guarantees that each time a vertex $\boldsymbol{v}$ is found to have a shorter path than before, the algorithm will re-examine the shortest paths through its neighbours (this will happen when $\boldsymbol{v}$ will be eventually enter $\boldsymbol{S}$ and this can happen even if it was in $\boldsymbol{S}$ previously). One can check that this algorithm can solve the single-source shortest path in a graph with negative weighted edges as long as there are no negative cycles.**
>
> **Use the modified Dijkstra's algorithm to answer the following questions: In this scenario, traversal order refers to the order of nodes extracted by EXTRACT-MIN(Q).**
>
> <img src="assets/hw7-graph.png" alt="Directed graph A to G: A-B 4, A-C 17, B-D 4, C-D -13, D-E 2, D-F 8, E-G 2, F-G -6" style="zoom:30%;" />
>
> **(a) List the traversal order of the first seven vertices, starting from A.**
>
> **(b) List the next six.** *(HW7, 2024 HW7)*
>
> | # | Extract | $A$ | $B$ | $C$ | $D$ | $E$ | $F$ | $G$ | $S$ | $Q$, **back in** |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 0 | | 0 | $\infty$ | $\infty$ | $\infty$ | $\infty$ | $\infty$ | $\infty$ | $\emptyset$ | $A, B, C, D, E, F, G$ |
> | 1 | $A$ | 0 | **4** | **17** | $\infty$ | $\infty$ | $\infty$ | $\infty$ | $A$ | $B, C, D, E, F, G$ |
> | 2 | $B$ | 0 | 4 | 17 | **8** | $\infty$ | $\infty$ | $\infty$ | $A, B$ | $C, D, E, F, G$ |
> | 3 | $D$ | 0 | 4 | 17 | 8 | **10** | **16** | $\infty$ | $A, B, D$ | $C, E, F, G$ |
> | 4 | $E$ | 0 | 4 | 17 | 8 | 10 | 16 | **12** | $A, B, D, E$ | $C, F, G$ |
> | 5 | $G$ | 0 | 4 | 17 | 8 | 10 | 16 | 12 | $A, B, D, E, G$ | $C, F$ |
> | 6 | $F$ | 0 | 4 | 17 | 8 | 10 | 16 | **10** | $A, B, D, E, F$ | $C$, **$\boldsymbol{G}$** |
> | 7 | $G$ | 0 | 4 | 17 | 8 | 10 | 16 | 10 | $A, B, D, E, F, G$ | $C$ |
> | 8 | $C$ | 0 | 4 | 17 | **4** | 10 | 16 | 10 | $A, B, C, E, F, G$ | **$\boldsymbol{D}$** |
> | 9 | $D$ | 0 | 4 | 17 | 4 | **6** | **12** | 10 | $A, B, C, D, G$ | **$\boldsymbol{E}$**, **$\boldsymbol{F}$** |
> | 10 | $E$ | 0 | 4 | 17 | 4 | 6 | 12 | **8** | $A, B, C, D, E$ | $F$, **$\boldsymbol{G}$** |
> | 11 | $G$ | 0 | 4 | 17 | 4 | 6 | 12 | 8 | $A, B, C, D, E, G$ | $F$ |
> | 12 | $F$ | 0 | 4 | 17 | 4 | 6 | 12 | **6** | $A, B, C, D, E, F$ | **$\boldsymbol{G}$** |
> | 13 | $G$ | 0 | 4 | 17 | 4 | 6 | 12 | 6 | all | $\emptyset$ |
>
> - **(a)** $A, B, D, E, G, F, G$
> - **(b)** $C, D, E, G, F, G$

> [!NOTE]
>
> **Q. Consider a directed graph in which the only edges with negative weights are those that leave the initial node $\boldsymbol{s}$ and all other edges are positive. Can Dijkstra's algorithm, started at $\boldsymbol{s}$, fail on such a graph? Prove your answer.** *(HW7, 2024 HW7, DPV 4.9)*
>
> - ✅ it can fail, but only with a negative cycle: every negative edge leaves $s$, so the cycle passes through $s$, and then $\delta = -\infty$
> - ❌ it cannot fail with no negative cycle:
>
> Dijkstra's proof still works: its only use of $w \ge 0$ is $\delta(v) \le \delta(t)$, the part $v \rightsquigarrow t$ of a simple shortest path weighing $\ge 0$; that part does not contain $s$ ($p$ is simple and starts at $s$, and $v \ne s$), so it has no edge out of $s$, and all its edges are positive.
>
> ❌ 2024 student: "the above graph contains a negative weight cycle", with no graph and no proof.

## 9. Uniform Cost Search

- **UCS** = Dijkstra toward **one goal**, growing **paths**: `H` = a min-heap of paths by cost, repeat:
  
  1. pop the cheapest path; its ==**leaf**== is its last node: **the leaf is the goal → return it**
  2. add the leaf to `Expanded`
  3. push its extension to each neighbor not in `Expanded`
  
- $O\big(b^{1 + \lfloor C^*/\varepsilon \rfloor}\big)$, $b$ = the most neighbors of a node, $C^*$ = the least cost of a path from the start to the goal, $\varepsilon$ = the least $w$, $> 0$:
  - a popped path costs $\le C^*$ → has $\le \lfloor \frac{C^*}{\varepsilon} \rfloor$ edges → a pushed one has $\le L = 1 + \lfloor \frac{C^*}{\varepsilon} \rfloor$ edges
  - paths of $\le L$ edges from the start:

    $$
    \sum_{i=0}^{L} b^i = O(b^L)
    $$

> [!NOTE]
>
> **Q. We want to find least cost path from start state $\boldsymbol{S}$ to goal state $\boldsymbol{G}$. Costs are given on the edges. We will use Uniform Cost Search (UCS).**
>
> **How do we know that we should not look any further?** *(UCS tutorial)*
>
> <img src="assets/g80-ucs.svg" alt="Undirected: S-A 1, S-G 12, A-B 3, A-C 1, B-D 3, C-D 1, C-G 2, D-G 3" />
>
> | Pop | `H` after | `Expanded` |
> |---|---|---|
> | S 0 | SA 1, SG 12 | S |
> | SA 1 | SAC 2, SAB 4, SG 12 | S, A |
> | SAC 2 | SACD 3, SAB 4, SACG 4, SG 12 | S, A, C |
> | SACD 3 | SAB 4, SACG 4, SACDB 6, SACDG 6, SG 12 | S, A, C, D |
> | SAB 4, a tie | SACG 4, SACDB 6, SACDG 6, SG 12 | S, A, C, D, B |
> | SACG 4 | goal popped: **return SACG, cost 4** | |
>
> - SG 12 found first, but unlike BFS a path counts only **when popped**
> - stop when the cheapest path in `H` ends at $G$, as every other path costs $\ge$ it and extending only adds cost, or when `H` is empty
