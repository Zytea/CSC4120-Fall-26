# Lec 9.1: Greedy Algorithms and Minimum Spanning Trees

## Exam Facts

- $G = (V, E)$ undirected, connected, $n = \lvert V \rvert$, $m = \lvert E \rvert$, edge weights $w(e)$.
- **Greedy**: always take the piece with the most immediate benefit, never undo.
  - correct $\iff$ the pieces chosen so far always lie in **one optimal solution**
  - proof by **exchange**: swap a piece of an optimal solution for the greedy piece, and it gets no worse
  - coins 1, 3, 4, pay 6: greedy $4 + 1 + 1$, optimal $3 + 3$
- **Spanning tree** $T$: ==connected, acyclic, covers $V$ → **$\boldsymbol{n - 1}$ edges**.==

  - any 2 of: connected, acyclic, $n - 1$ edges → the third
  - **exchange**, $e \notin T$: $T + e$ has **one cycle**, and taking out any edge $e'$ of it gives a spanning tree:

    $$
    T' = T + e - e', \qquad w(T') = w(T) + w(e) - w(e')
    $$

  - $e \in T$: $T - e$ has **2 parts**, and any edge between them joins them into a spanning tree
- **MST**: a spanning tree of least weight:

  $$
  w(T) = \sum_{e \in T} w(e)
  $$

  - no exchange makes an MST $T$ lighter:
    - $e \notin T$ is a heaviest edge of the cycle of $T + e$
    - $e \in T$ is a lightest edge between the 2 parts of $T - e$

| $e$ is … | lightest across some cut: **cut property** | heaviest on some cycle: **cycle property** |
|---|---|---|
| with ties | $\iff$ in **some** MST | $\iff$ **some** MST avoids it |
| the **unique** one | $\iff$ in **every** MST | $\iff$ in **no** MST |

- **Only the order of the weights matters**: Kruskal and Prim only compare weights.
  - $w < 0$ ✅
  - $w + c$, $cw$ with $c > 0$, $2^w$, $w^2$ with all $w \ge 0$: same order → **same MSTs**
  - $-w$: reversed order → a **maximum** spanning tree
- **Distinct weights → a unique MST**, not conversely.
- **MST vs shortest-path tree (SPT)**: least total weight vs least length of each path from $s$.
  - $w + 1$: a spanning tree gains $n - 1$, a path its number of edges → same MSTs, **shortest paths may change**
  - the path between $u$ and $v$ in an MST: its heaviest edge is the lightest possible among all paths from $u$ to $v$

| Question | Method |
|---|---|
| is $e = \{u, v\}$ in some MST? | BFS from $u$ along edges **lighter than** $e$, $O(n + m)$: $v$ not reached |
| is $e$ in every MST? | BFS from $u$ in $G - e$ along edges **no heavier than** $e$: $v$ not reached |
| is $T$ the only MST? | each $e \notin T$ is the **unique** heaviest edge of the cycle of $T + e$ |
| maximum spanning tree | Kruskal, heaviest first |
| $m = n$ | take out a heaviest edge of the one cycle: $O(n)$ |
| spanning tree with the lightest possible heaviest edge | every MST |
| an algorithm in a given time | a pipeline of basic algorithms, each phase in that time<br>$O(n + m)$ → BFS, DFS. $O(m \log n)$ → sort, `kruskal`, `prim` |

- **One $\boldsymbol{w(e)}$ changes**, $T$ the old MST:

  $$
  T_{\text{new}} = \begin{cases} T & e \in T \text{ gets lighter, or } e \notin T \text{ gets heavier}\\ T + e - f & e \notin T \text{ gets lighter}\\ T - e + g & e \in T \text{ gets heavier} \end{cases}
  $$

  - $f$: a heaviest edge of the cycle of $T + e$, by a DFS in $T$: **$\boldsymbol{O(n)}$**
  - $g$: a lightest edge between the 2 parts of $T - e$, by a scan of $E$: **$\boldsymbol{O(n + m)}$**
- **Greedy MST**: $X = \emptyset$, then $n - 1$ times add a lightest edge across a cut that respects $X$.
  - **safe**: $X \subseteq$ some MST
  - **respects**: no edge of $X$ crosses the cut
  - **cut property**, the slides' cutting lemma 2:

    $$
    X \text{ safe},\ \text{a cut respects } X,\ e \text{ lightest across it} \implies X \cup \{e\} \text{ safe}
    $$

  - **cycle property**: take out a heaviest edge of a cycle → the edges left still hold an MST

| | `kruskal(G)` | `prim(G, s)` |
|---|---|---|
| steps | `makeset(v)` for each $v \in V$<br>for each $\{u, v\}$, lightest first:<br>&emsp;if $\text{find}(u) \ne \text{find}(v)$:<br>&emsp;&emsp;add $\{u, v\}$ to $X$, `union(u, v)` | $\text{key}[s] = 0$, other keys $\infty$, $Q = V$<br>while $Q \ne \emptyset$:<br>&emsp;$u = \text{extract\_min}(Q)$<br>&emsp;for each $\{u, v\}$ with $v \in Q$:<br>&emsp;&emsp;if $w(u, v) < \text{key}[v]$:<br>&emsp;&emsp;&emsp;$\text{key}[v] = w(u, v)$, $\pi[v] = u$ |
| $X$ | a forest | the edges $\{\pi[v], v\}$: one tree on $S = V \setminus Q$ |
| cut | a component of $X$ \| the rest | $(S, V \setminus S)$ |
| structure | union-find | priority queue $Q$ on $\text{key}$ |
| invariant | $\text{find}(u) = \text{find}(v)$ $\iff$ $\{u, v\}$ closes a cycle in $X$ | $\text{key}[v] = \min_{u \in S,\ \{u, v\} \in E} w(u, v)$ |
| cost | sort $\Theta(m \log n)$ + $2m$ calls of `find` $O(m \log n)$ → **$\boldsymbol{\Theta(m \log n)}$** | binary heap **$\boldsymbol{O((n + m)\log n)}$** |
| other costs | edges sortable in $O(m)$ → $O(m \log^* n)$ with path compression | array $O(n^2)$, Fibonacci heap $O(m + n\log n)$ |
| $m = \Theta(n^2)$ | $\Theta(n^2 \log n)$ | the array: $O(n^2)$ |

- **Union-find**: disjoint sets, each a tree **named by its root**.
  - $\pi[x]$ = the parent of $x$, and $\pi[x] = x$ at a root
  - $\text{rank}[x]$ = the height of the subtree of $x$. With path compression only $\ge$ it: `find` changes no rank

| Operation | Steps | Cost |
|---|---|---|
| `makeset(x)` | $\pi[x] = x$, $\text{rank}[x] = 0$ | $O(1)$ |
| `find(x)` | while $x \ne \pi[x]$: $x = \pi[x]$<br>return $x$ | $O(\log n)$ |
| `union(x, y)`, **by rank** | $r_x = \text{find}(x)$, $r_y = \text{find}(y)$<br>if $r_x \ne r_y$:<br>$\begin{cases} \pi[r_y] = r_x & \text{rank}[r_x] > \text{rank}[r_y]\\ \pi[r_x] = r_y & \text{rank}[r_x] < \text{rank}[r_y]\\ \pi[r_x] = r_y,\ \text{rank}[r_y] = \text{rank}[r_y] + 1 & \text{rank}[r_x] = \text{rank}[r_y] \end{cases}$ | $O(\log n)$ |
| `find(x)`, **path compression** | if $x \ne \pi[x]$: $\pi[x] = \text{find}(\pi[x])$<br>return $\pi[x]$ | amortized $O(\log^* n)$ |

- equal ranks: either root becomes the child, as the question says

| Rank property | Statement |
|---|---|
| 1 | $\text{rank}[x] < \text{rank}[\pi[x]]$, $x$ not a root |
| 2 | a root of rank $k$ has $\ge 2^k$ nodes |
| 3 | $\le \frac{n}{2^k}$ nodes have rank $k$ → **rank, depth $\boldsymbol{\le \log_2 n}$** |

| Union by rank | one `find` | $q$ calls of `find`, `union` on $n$ elements |
|---|---|---|
| alone | $O(\log n)$ | $O(n + q \log n)$ |
| + path compression | $O(\log n)$, amortized **$\boldsymbol{O(\log^* n)}$** | $O(n + q \log^* n)$ |

- $\log^* n$: the number of times $\log_2$ is applied to $n$ until the value is $\le 1$:

  $$
  \log^* 2 = 1, \qquad \log^* 4 = 2, \qquad \log^* 16 = 3, \qquad \log^* 65536 = 4, \qquad \log^* 2^{65536} = 5
  $$

- **Counterexamples** to try first, with weights 1, 2, 3 and $\infty$ for an arbitrarily heavy edge: a triangle (1, 2, 3 or 1, 1, 1), a bridge, a path with equal weights, a negative weight.

## 1. Greedy Algorithms

> [!NOTE]
>
> **Q. Making change. Pay the amount $\boldsymbol{A}$ with the fewest coins. Greedy: hand over the largest coin that is not more than what is still owed, and repeat. True or false?** *(pre-lecture, CLRS coin changing)*
>
> **(a) Coins 1, 3, 4: greedy pays $\boldsymbol{A = 6}$ with the fewest coins.**
>
> ❌: greedy pays $4 + 1 + 1$, 3 coins, and $3 + 3$ is 2 coins.
>
> **(b) With a coin 1, greedy always pays $\boldsymbol{A}$ exactly.**
>
> ✅: while something is still owed, the coin 1 fits.
>
> **(c) Coins $\boldsymbol{1, c, c^2, \dots, c^k}$, $\boldsymbol{c \ge 2}$: greedy is optimal for every $\boldsymbol{A}$.**
>
> ✅: $c$ coins $c^i$ can be exchanged for one coin $c^{i+1}$, so an optimal answer has at most $c - 1$ coins of each value below $c^k$. Those pay less than $c^k$:
>
> $$
> (c - 1)(1 + c + \dots + c^{k-1}) = c^k - 1
> $$
>
> → the coins $c^k$ pay all of $A$ but a rest below $c^k$: as many as greedy takes. The same holds for $c^{k-1}$ on the rest, and so on.
>
> **(d) Alice, for any coins: try each coin as the first one, then greedy, and keep the best. The fewest coins.**
>
> ❌: coins 1, 4, 5, $A = 12$: her best is $5 + 5 + 1 + 1$, 4 coins, and $4 + 4 + 4$ is 3 coins.
>
> **(e) For any coins $\boldsymbol{c_1, \dots, c_k}$, dynamic programming finds the fewest coins in $\boldsymbol{O(Ak)}$.**
>
> ✅: $C(a)$ = the fewest coins for the amount $a$, by the first coin paid:
>
> $$
> C(0) = 0, \qquad C(a) = 1 + \min_{i:\ c_i \le a} C(a - c_i)
> $$
>
> → $A$ values, $k$ coins tried for each.

## 2. Spanning Trees, Cuts and Cycles

- **Greedy MST**: $X = \emptyset$, then $n - 1$ times add a lightest edge across a cut that respects $X$.
  - **safe**: $X \subseteq$ some MST
  - **respects**: no edge of $X$ crosses the cut

### 2.1 Proofs

- **Exchange**: $T$ a spanning tree, $e = \{u, v\} \notin T$.

  <img src="assets/g91p-swap.svg" alt="T = ab 3, bc 2, cd 4, af 2 of weight 11, and e = fd 3: T + e has the cycle a, b, c, d, f; taking out cd leaves a spanning tree of weight 10" />

  1. $T$ has one path from $u$ to $v$ → $T + e$ has one cycle: that path + $e$
  2. take out any edge $e'$ of the cycle: still connected, $n - 1$ edges → a spanning tree

- **Cut property**: $X \subseteq$ an MST $T$, a cut respects $X$, $e = \{u, v\}$ a lightest edge across it → $X \cup \{e\}$ safe.

  <img src="assets/g91p-cut.svg" alt="Cut (S, V - S) with u, x in S and v, y outside: T holds e' = xy across the cut, e = uv is not in T; T' = T + e - e' is a spanning tree" />

  1. $e \in T$: done
  2. $e \notin T$: the path in $T$ from $u$ to $v$ crosses the cut at an edge $e' \in T$, and $e' \notin X$ as the cut respects $X$
  3. $T' = T + e - e'$ is a spanning tree, no heavier → an MST that holds $X \cup \{e\}$:

  $$
  w(T') = w(T) + w(e) - w(e') \le w(T)
  $$

- **Cycle property**: $e$ a heaviest edge of a cycle $C$ → some MST avoids $e$.

  <img src="assets/g91p-cycle.svg" alt="T holds e = uv; T - e has the 2 parts {u, x} and {v, y}, and the rest of the cycle crosses back at e' = xy; T - e + e' is a spanning tree" />

  1. $T$ an MST with $e$: $T - e$ has 2 parts, one at each end of $e$
  2. the rest of $C$ joins the 2 ends of $e$ → it has an edge $e'$ between the 2 parts, $w(e') \le w(e)$
  3. $T - e + e'$ is a spanning tree, no heavier → an MST without $e$
  4. $e$ the **unique** heaviest edge: $w(e') < w(e)$ → $T - e + e'$ is lighter than $T$: impossible → $e$ is in **no** MST

- **Distinct weights → a unique MST** *(HW8, DPV 5.6)*:

  <img src="assets/g91p-unique.svg" alt="Square ab 1, bc 2, cd 4, da 3: T_2 = ab, da, cd; e = bc is in T_1 only; the cycle of T_2 + e has e' = da, not in T_1 and heavier than e" />

  1. suppose 2 MSTs $T_1 \ne T_2$, and $e$ = the lightest edge in exactly one of them, say $e \in T_1$
  2. the cycle of $T_2 + e$ has an edge $e' \notin T_1$, as $T_1$ is acyclic → $e'$ is in $T_2$ only → $w(e') > w(e)$
  3. $T_2 + e - e'$ is a spanning tree lighter than $T_2$: impossible

### 2.2 True or False

> [!NOTE]
>
> **Q. Cycles and edge counts. $\boldsymbol{G}$ connected, no weights. True or false?** *(DPV 5.3, 5.4)*
>
> **(a) Some edge can be removed with $\boldsymbol{G}$ still connected $\boldsymbol{\iff}$ $\boldsymbol{G}$ has a cycle.**
>
> ✅:
>
> - $\Leftarrow$: remove an edge of the cycle: its ends stay joined by the rest of the cycle
> - $\Rightarrow$: the ends of the removed edge stay joined by a path, and that path + the edge is a cycle
>
> <img src="assets/g91q-cyc-a.svg" alt="Triangle a, b, c with the edge cd: without ab, a and b stay joined through c; without cd, d is cut off" />
>
> **(b) $\boldsymbol{G}$ has a cycle $\boldsymbol{\iff}$ $\boldsymbol{m \ge n}$.**
>
> ✅: $G$ is connected, so it has no cycle $\iff$ it is a tree $\iff$ $m = n - 1$.
>
> **(c) So (a) is decided in $\boldsymbol{O(n)}$, without reading all of $\boldsymbol{E}$.**
>
> ✅: count the entries of the adjacency lists, 2 per edge, and stop at $2n$.
>
> **(d) A graph with $\boldsymbol{n}$ nodes and $\boldsymbol{k}$ components has $\boldsymbol{\ge n - k}$ edges.**
>
> ✅: a component with $n_i$ nodes is connected, so it has $\ge n_i - 1$ edges:
>
> $$
> \sum_{i=1}^{k} (n_i - 1) = n - k
> $$
>
> **(e) A graph with $\boldsymbol{n}$ nodes and $\boldsymbol{n - k}$ edges has exactly $\boldsymbol{k}$ components.**
>
> ❌: only without cycles. A triangle + 1 lone node: $n = 4$ nodes, $n - 1 = 3$ edges, 2 components.
>
> <img src="assets/g91q-cyc-e.svg" alt="Triangle a, b, c and a lone node d" />

> [!NOTE]
>
> **Q. Lightest and heaviest edges. Weights may repeat unless stated. True or false?** *(DPV 5.9)*
>
> **(a) A lightest edge of $\boldsymbol{G}$ is in some MST.**
>
> ✅: it is a lightest edge across every cut that it crosses → cut property.
>
> **(b) If the lightest edge $\boldsymbol{e}$ of $\boldsymbol{G}$ is unique, it is in every MST.**
>
> ✅: it is the unique lightest edge across every cut that it crosses → cut property.
>
> **(c) If $\boldsymbol{m > n - 1}$ and the heaviest edge of $\boldsymbol{G}$ is unique, it is in no MST.**
>
> ❌: $cd$ is the unique heaviest edge, and the only edge at $d$ → every spanning tree has it.
>
> <img src="assets/g91q-edg-c.svg" alt="ab 1, bc 2, ac 3, cd 4: the MST ab, bc, cd" />
>
> **(d) For each node $\boldsymbol{v}$, a lightest edge at $\boldsymbol{v}$ is in some MST.**
>
> ✅: it is a lightest edge across the cut $(\{v\}, V \setminus \{v\})$ → cut property.
>
> <img src="assets/g91q-edg-d.svg" alt="Node v alone on one side of the cut, with va 2, vb 1, vc 3: vb is the lightest edge across" />
>
> **(e) Distinct weights: the edges of (d), one per node, form the MST.**
>
> ❌: each of them is in the MST, but 2 nodes can pick the same edge: $a$, $b$ pick $ab$ and $c$, $d$ pick $cd$ → 2 edges, and the MST has 3.
>
> <img src="assets/g91q-edg-e.svg" alt="Path ab 1, bc 3, cd 2: ab and cd are picked" />
>
> **(f) Distinct weights. Carol: add the edges of (d), merge each connected piece into one node, and repeat. This ends with the MST.**
>
> ✅: the lightest edge leaving a piece is the unique lightest edge across the cut (piece, rest) → in the MST.
>
> <img src="assets/g91q-edg-f.svg" alt="Path ab 1, bc 3, cd 2: round 1 adds ab and cd, round 2 adds bc" />
>
> → each round at least halves the number of pieces: $\le \log_2 n$ rounds of $O(m)$

> [!NOTE]
>
> **Q. Cut and cycle, both directions. Weights may repeat unless stated. True or false?** *(DPV 5.9, MIT 6.046, Stanford online, Berkeley CS170)*
>
> **(a) If $\boldsymbol{e}$ is the unique heaviest edge on some cycle, $\boldsymbol{e}$ is in no MST.**
>
> ✅: cycle property, with $e$ the unique heaviest edge.
>
> <img src="assets/g91q-cc-a.svg" alt="Triangle ab 1, bc 2, ac 3: ac is the unique heaviest edge, the MST is ab, bc" />
>
> **(b) If $\boldsymbol{e}$ is in no MST, $\boldsymbol{e}$ is the unique heaviest edge on some cycle.**
>
> ✅: the cycle of $T + e$, $T$ an MST. If another edge $e'$ of it were no lighter than $e$, $T + e - e'$ would be an MST with $e$.
>
> <img src="assets/g91q-cc-b.svg" alt="Square ab 1, bc 2, cd 3, da 4: T = ab, bc, cd, and e = da is the heaviest edge of the cycle" />
>
> **(c) If $\boldsymbol{e}$ is the unique lightest edge on some cycle, $\boldsymbol{e}$ is in every MST.**
>
> ❌: $uv$ is the unique lightest edge of the cycle $u, v, x$, but the unique heaviest edge of the cycle $u, v, y$ → in no MST.
>
> <img src="assets/g91q-cc-c.svg" alt="uv 2, vx 3, xu 3, vy 1, yu 1: an MST is xu, yu, vy" />
>
> **(d) If $\boldsymbol{e}$ is in some MST $\boldsymbol{T}$, $\boldsymbol{e}$ is a lightest edge across some cut.**
>
> ✅: the cut = the 2 parts of $T - e$. A lighter edge $e'$ across it would make $T - e + e'$ a lighter spanning tree.
>
> <img src="assets/g91q-cc-d.svg" alt="ab 1, bc 2, cd 1, ad 3, bd 3: T - bc has the parts {a, b} and {c, d}; between them bc 2, bd 3, ad 3" />
>
> **(e) Distinct weights: if $\boldsymbol{e}$ is not the lightest edge across a cut it crosses, $\boldsymbol{e}$ is in no MST.**
>
> ❌: the cut property needs one cut, not every cut: $bc$ is not the lightest edge across $(\{b\}, \{a, c\})$, but it is the only edge across $(\{c\}, \{a, b\})$ → in the MST.
>
> <img src="assets/g91q-cc-e.svg" alt="Path ab 1, bc 2 with the cuts ({b}, {a, c}) and ({c}, {a, b})" />
>
> **(f) $\boldsymbol{G}$ connected with exactly $\boldsymbol{n}$ edges: an MST can be found in $\boldsymbol{O(n)}$.**
>
> ✅: a spanning tree + 1 edge has one cycle: find it by a DFS in $O(n)$, and take out a heaviest edge of it (cycle property).
>
> <img src="assets/g91q-cc-f.svg" alt="5 nodes, 5 edges ab 3, bc 1, ac 2, cd 1, df 1: the cycle a, b, c loses ab" />

> [!NOTE]
>
> **Q. Is $\boldsymbol{e = \{u, v\}}$ in some MST, in every MST. Weights may repeat. True or false?**
>
> **(a) If some path from $\boldsymbol{u}$ to $\boldsymbol{v}$ has only edges lighter than $\boldsymbol{e}$, then $\boldsymbol{e}$ is in no MST.**
>
> ✅: that path + $e$ is a cycle, and $e$ is its unique heaviest edge → cycle property.
>
> <img src="assets/g91q-mem-a.svg" alt="e = uv 3, and the path u, x, y, v with edges 1, 2, 1" />
>
> **(b) If no such path exists, $\boldsymbol{e}$ is in some MST.**
>
> ✅: $S$ = the nodes reached from $u$ along edges lighter than $e$: $v \notin S$, and no edge lighter than $e$ leaves $S$ → $e$ is a lightest edge across $(S, V \setminus S)$ → cut property.
>
> <img src="assets/g91q-mem-b.svg" alt="e = uv 2, ux 1, xy 2, yv 1: S = {u, x}, and the edges across the cut are uv 2 and xy 2" />
>
> **(c) Alice: run Kruskal once. $\boldsymbol{e}$ is in some MST $\boldsymbol{\iff}$ the output holds $\boldsymbol{e}$.**
>
> ❌: ties. With weights 1, 1, 1 every edge is in some MST, and the output holds only 2 of them.
>
> <img src="assets/g91q-mem-c.svg" alt="Triangle with weights 1, 1, 1: Kruskal's output ab, bc" />
>
> **(d) Bob: BFS from $\boldsymbol{u}$ along the edges lighter than $\boldsymbol{e}$. $\boldsymbol{e}$ is in some MST $\boldsymbol{\iff}$ $\boldsymbol{v}$ is not reached.**
>
> ✅: (a) and (b). One BFS, no sorting: $O(n + m)$.
>
> **(e) Carol: $\boldsymbol{e}$ is in every MST $\boldsymbol{\iff}$ $\boldsymbol{G - e}$ is disconnected.**
>
> ❌: only $\Leftarrow$. $ab$ is in every MST, as the unique lightest edge, and $G - ab$ is connected.
>
> <img src="assets/g91q-mem-e.svg" alt="Triangle ab 1, bc 2, ac 3" />
>
> **(f) $\boldsymbol{e}$ is in every MST $\boldsymbol{\iff}$ every other path from $\boldsymbol{u}$ to $\boldsymbol{v}$ has an edge heavier than $\boldsymbol{e}$.**
>
> ✅: $S$ = the nodes reached from $u$ in $G - e$ along edges no heavier than $e$.
>
> - $v \in S$ → that path + $e$ is a cycle with $e$ a heaviest edge → **some** MST avoids $e$ (cycle property)
> - $v \notin S$ → $e$ is the unique lightest edge across $(S, V \setminus S)$ → in **every** MST (cut property)
>
> <img src="assets/g91q-mem-f.svg" alt="e = uv 2, ux 1, xy 3, yv 1: S = {u, x}, and the edges across the cut are uv 2 and xy 3" />

> [!NOTE]
>
> **Q. Unique MST. $\boldsymbol{T}$: an MST of $\boldsymbol{G}$. True or false?** *(Berkeley CS170, CLRS 23.1-6)*
>
> **(a) The MST is unique $\boldsymbol{\iff}$ the weights are distinct.**
>
> ❌: only $\Leftarrow$. Equal weights 1, 1, and only one spanning tree.
>
> <img src="assets/g91q-uni-a.svg" alt="Path ab 1, bc 1" />
>
> **(b) If every cut has a unique lightest edge across it, the MST is unique.**
>
> ✅: each $e \in T$ is the unique lightest edge between the 2 parts of $T - e$ → in every MST (cut property) → every MST is $T$.
>
> <img src="assets/g91q-uni-b.svg" alt="ab 1, bc 3, cd 2, ad 4: T - bc has the parts {a, b} and {c, d}; between them bc 3 and ad 4" />
>
> **(c) If the MST is unique, every cut has a unique lightest edge across it.**
>
> ❌: $ab$ and $bc$ tie across $(\{b\}, \{a, c\})$, and the MST is unique.
>
> <img src="assets/g91q-uni-c.svg" alt="Path ab 1, bc 1 with the cut ({b}, {a, c})" />
>
> **(d) $\boldsymbol{T}$ is the only MST $\boldsymbol{\iff}$ each $\boldsymbol{e \notin T}$ is heavier than all other edges on the cycle of $\boldsymbol{T + e}$.**
>
> ✅:
>
> - $\Leftarrow$: each $e \notin T$ is the unique heaviest edge of a cycle → in no MST (cycle property) → every MST lies in $T$
> - $\Rightarrow$: if $e$ ties with an edge $e'$ of the cycle, $T + e - e'$ is another MST
>
> <img src="assets/g91q-uni-d.svg" alt="Triangle ab 1, bc 2, ac 2: T = ab, bc, and e = ac ties with bc" />
>
> **(e) Bob tests (d) with one DFS in $\boldsymbol{T}$ per $\boldsymbol{e \notin T}$: $\boldsymbol{O(mn)}$.**
>
> ✅: $m - n + 1$ edges outside $T$, and a DFS in $T$ finds each cycle in $O(n)$.

### 2.3 Short Answers

> [!NOTE]
>
> **Q. $\boldsymbol{e = \{u, v\}}$ is an edge of $\boldsymbol{G}$, of weight $\boldsymbol{w_e}$. Weights may repeat.**
>
> **(a) Give an algorithm that decides whether $\boldsymbol{e}$ is in some MST of $\boldsymbol{G}$ without sorting the edges.**
>
> 1. BFS from $u$ along the edges lighter than $e$, return the nodes reached as set $S$
> 2. $v \notin S$ $\iff$ $e$ is in some MST
>
> **(b) Explain why it is correct.**
>
> - $v \in S$ → that path + $e$ is a cycle with $e$ the unique heaviest edge → in **no** MST (cycle property)
> - $v \notin S$ → $e$ is a lightest edge across $(S, V \setminus S)$ → in **some** MST (cut property)
>
> **(c) What is its running time?**
>
> One BFS: **$\boldsymbol{O(n + m)}$**.

## 3. Changing the Weights or the Graph

### 3.1 True or False

> [!NOTE]
>
> **Q. New weights $\boldsymbol{w'}$. $\boldsymbol{T}$: an MST for $\boldsymbol{w}$. True or false?** *(DPV 5.5, 5.7, Berkeley CS170, MIT 6.046)*
>
> **(a) $\boldsymbol{w' = w + 1}$: $\boldsymbol{T}$ is still an MST.**
>
> ✅: every spanning tree has $n - 1$ edges, so each one gains $n - 1$.
>
> **(b) $\boldsymbol{w' = w + 1}$: a shortest $\boldsymbol{s}$–$\boldsymbol{t}$ path is still shortest.**
>
> ❌: a path gains its number of edges: the path $s, x, y, t$ goes from 3 to 6, the edge $st$ from 4 to 5.
>
> <img src="assets/g91q-wts-b.svg" alt="Path s, x, y, t of three edges of weight 1, and the edge st of weight 4" />
>
> **(c) $\boldsymbol{w' = w^2}$, all $\boldsymbol{w > 0}$: $\boldsymbol{T}$ is still an MST.**
>
> ✅: Kruskal only compares weights, and squaring keeps the order of positive weights → the same runs, the same MSTs.
>
> **(d) $\boldsymbol{w' = w^2}$, weights of both signs: $\boldsymbol{T}$ is still an MST.**
>
> ❌: squaring reverses the order of negative weights: $T = \{ac, bc\}$ weighs 5 for $w^2$, and $\{ab, bc\}$ weighs 2.
>
> <img src="assets/g91q-wts-d.svg" alt="Triangle ac -2, bc 1, ab 1 with the MST ac, bc; squared 4, 1, 1 with the MST ab, bc" />
>
> **(e) $\boldsymbol{w' = 2^w}$, weights of both signs: $\boldsymbol{T}$ is still an MST.**
>
> ✅: $2^x$ is increasing for every $x$ → the same order.
>
> **(f) $\boldsymbol{w' = -w}$: $\boldsymbol{T}$ is a maximum spanning tree for $\boldsymbol{w'}$.**
>
> ✅: $w'(T) = -w(T)$: the least for $w$ is the greatest for $w'$.

> [!NOTE]
>
> **Q. One weight changes. $\boldsymbol{T}$: an MST. One edge $\boldsymbol{e = \{u, v\}}$ gets a new weight, all others stay. True or false?** *(DPV 5.22)*
>
> **(a) $\boldsymbol{e \in T}$ gets lighter: $\boldsymbol{T}$ stays an MST.**
>
> ✅: $T$ loses the whole decrease, and no spanning tree loses more.
>
> **(b) $\boldsymbol{e \notin T}$ gets lighter: $\boldsymbol{T}$ stays an MST.**
>
> ❌: $e$ may now be lighter than an edge of the cycle of $T + e$: $T = \{ab, bc\}$ weighs 3, and $T + ac - bc$ weighs 1.
>
> <img src="assets/g91q-chg-b.svg" alt="Triangle ab 1, bc 2, ac 3 with T = ab, bc; ac drops to 0: T + ac - bc weighs 1" />
>
> → the fix: add $e$, and take out a heaviest edge $f$ of the cycle of $T + e$ (cycle property)
>
> **(c) The fix of (b) costs $\boldsymbol{O(n)}$.**
>
> ✅: a DFS in $T$ finds the path from $u$ to $v$: $\le n - 1$ edges.
>
> **(d) $\boldsymbol{e \in T}$ gets heavier. Alice: replace $\boldsymbol{e}$ by the lightest edge outside $\boldsymbol{T}$ at $\boldsymbol{u}$ or at $\boldsymbol{v}$. An MST.**
>
> ❌: the lightest edge between the 2 parts of $T - e$ need not touch $u$ or $v$: with $w(e) = \infty$, Alice adds $uy$ and gets 5, $xy$ gives 4.
>
> <img src="assets/g91q-chg-d.svg" alt="ux 1, vy 1, xy 2, uy 3, and uv rises from 1 to infinity: T - uv has the parts {u, x} and {v, y}; Alice adds uy, weight 5; xy gives weight 4" />
>
> → the fix: take out $e$, and add a lightest edge $g$ between the 2 parts of $T - e$ (cut property)
>
> **(e) The fix of (d) costs $\boldsymbol{O(n + m)}$.**
>
> ✅: a DFS in $T - e$ labels the 2 parts, then one scan of $E$ finds the lightest edge between them.
>
> **(f) $\boldsymbol{e \notin T}$ gets heavier: $\boldsymbol{T}$ stays an MST.**
>
> ✅: $T$ keeps its weight, and no spanning tree gets lighter.

> [!NOTE]
>
> **Q. Subgraphs and new nodes. Distinct weights, $\boldsymbol{T}$: the MST of $\boldsymbol{G}$. True or false?** *(DPV 5.10, Stanford online, CLRS 23.2-7, 23.2-8)*
>
> **(a) $\boldsymbol{H}$: a connected subgraph of $\boldsymbol{G}$. The edges of $\boldsymbol{T}$ inside $\boldsymbol{H}$ form a spanning tree of $\boldsymbol{H}$.**
>
> ❌: $H$ = the edge $ac$ alone: no edge of $T = \{ab, bc\}$ is in $H$.
>
> <img src="assets/g91q-sub-a.svg" alt="Triangle ab 1, bc 2, ac 3 with T = ab, bc and H = the edge ac" />
>
> **(b) They all lie in the MST of $\boldsymbol{H}$.**
>
> ✅: an edge $e$ of $T$ is the lightest edge between the 2 parts of $T - e$, in $G$ and so in $H$ → in the MST of $H$ (cut property).
>
> <img src="assets/g91q-sub-b.svg" alt="ab 1, bc 2, cd 3, ad 4, ac 5 with T = ab, bc, cd; H = the triangle a, c, d; T - cd has the parts {a, b, c} and {d}; between them cd 3 and ad 4" />
>
> **(c) Alice: split $\boldsymbol{V}$ into halves $\boldsymbol{V_1}$, $\boldsymbol{V_2}$, take the MST of each half, and join them by the lightest edge across $\boldsymbol{(V_1, V_2)}$. This returns the MST.**
>
> ❌: the MST may cross between the halves more than once: Alice returns $\{ab, ac\}$ of weight 4, and the MST $\{ac, bc\}$ weighs 3.
>
> <img src="assets/g91q-sub-c.svg" alt="Triangle ab 3, ac 1, bc 2 with V_1 = {a, b}: Alice returns ab, ac; the MST is ac, bc" />
>
> **(d) A node $\boldsymbol{v}$ is added with its edges. The new MST lies in $\boldsymbol{T}$ + the edges at $\boldsymbol{v}$.**
>
> ✅: an old edge $e \notin T$ is still the unique heaviest edge of the cycle of $T + e$ → in no MST (cycle property).
>
> <img src="assets/g91q-sub-d.svg" alt="ab 1, bc 2, ac 3 with T = ab, bc; the new node v with vb 4, vc 5; ac stays out" />
>
> **(e) So the new MST is $\boldsymbol{T}$ + the lightest edge at $\boldsymbol{v}$.**
>
> ❌: 2 edges at $v$ can replace an edge of $T$: $T = \{ab\}$, the new MST is $\{va, vb\}$ of weight 3, and $T + va$ weighs 4.
>
> <img src="assets/g91q-sub-e.svg" alt="Edge ab 3, and the new node v with va 1, vb 2" />
>
> **(f) The new MST can be found in $\boldsymbol{O(n \log n)}$.**
>
> ✅: Kruskal on the edges of (d): at most $(n - 1) + n$ edges.

### 3.2 Short Answers

> [!NOTE]
>
> **Q. $\boldsymbol{T}$ is an MST of $\boldsymbol{G}$, given as adjacency lists. The weight of an edge $\boldsymbol{e = \{u, v\} \notin T}$ drops to $\boldsymbol{w_e}$.**
>
> **(a) Give an algorithm that updates $\boldsymbol{T}$ to an MST for the new weights.**
>
> 1. DFS on $T$ from $u$ to $v$ ($u \rightsquigarrow v$), return the heaviest edge $f$
> 2. if weight $f > e$, `swap(f, e)`
>
> **(b) Explain why the result is an MST.**
>
> 1. every other edge $h \notin T$ is still a heaviest edge of the cycle of $T + h$ → not needed (cycle property): an MST lies in $T + e$
> 2. $T + e$ has one cycle → take out a heaviest edge of it, $f$ or $e$ (cycle property)
>
> **(c) What is its running time?**
>
> One DFS in $T$: **$\boldsymbol{O(n)}$**.

## 4. Related Trees

> [!NOTE]
>
> **Q. MST and shortest paths. Positive weights. SPT: a shortest-path tree from a start node. True or false?** *(HW8, DPV 5.8, 5.9, Berkeley CS170)*
>
> **(a) The SPT that Dijkstra computes is an MST.**
>
> ❌: an SPT makes each path from the start node shortest, an MST makes the total least.
>
> <img src="assets/g91q-spt-a.svg" alt="AB 2, AC 3, BC 2, BD 3, CD 2: an SPT from A is AB, AC, BD of weight 8; the MST is AB, BC, CD of weight 6" />
>
> **(b) The shortest path between 2 nodes is part of some MST.**
>
> ❌: the shortest $A$–$C$ path is the edge $AC$, as $3 < 2 + 2$, and $AC$ is the unique heaviest edge of the cycle $A, B, C$ → in no MST.
>
> <img src="assets/g91q-spt-b.svg" alt="The same graph with the MST AB, BC, CD and the edge AC" />
>
> **(c) Distinct weights. Bob: an SPT from $\boldsymbol{s}$ and the MST can share no edge.**
>
> ❌: $e = \{s, x\}$, the lightest edge at $s$, is in both:
>
> - SPT: any other path from $s$ to $x$ starts with a heavier edge → $e$ is the shortest path to $x$
> - MST: $e$ is the unique lightest edge across the cut $(\{s\}, V \setminus \{s\})$
>
> <img src="assets/g91q-spt-c.svg" alt="sx 1, sy 3, xy 2: sx is the lightest edge at s" />
>
> **(d) If some $\boldsymbol{s}$–$\boldsymbol{t}$ path has all its edges lighter than $\boldsymbol{r}$, so has the $\boldsymbol{s}$–$\boldsymbol{t}$ path in every MST $\boldsymbol{T}$.**
>
> ✅: an edge $e$ of the path in $T$ is a lightest edge between the 2 parts of $T - e$, and the given path crosses between them at an edge $e'$: $w(e) \le w(e') < r$.
>
> <img src="assets/g91q-spt-d.svg" alt="sa 1, at 2, sb 3, bt 1 with T = sa, at, bt: T - at has the parts {s, a} and {b, t}, and the path s, b, t crosses at sb 3" />
>
> **(e) So among all $\boldsymbol{s}$–$\boldsymbol{t}$ paths, the path in $\boldsymbol{T}$ has the lightest possible heaviest edge.**
>
> ✅: by (d), no $s$–$t$ path has all its edges lighter than the heaviest edge of the path in $T$.

> [!NOTE]
>
> **Q. Bottleneck spanning tree. A *bottleneck spanning tree* is a spanning tree whose heaviest edge is as light as possible, and $\boldsymbol{b^*}$ is the weight of that edge. True or false?** *(Stanford online, CLRS 23-3)*
>
> **(a) Every MST is a bottleneck spanning tree.**
>
> ✅: the heaviest edge $e$ of an MST $T$ is a lightest edge between the 2 parts of $T - e$, and every spanning tree has an edge between them: one of weight $\ge w(e)$.
>
> <img src="assets/g91q-bot-a.svg" alt="ab 1, bc 2, cd 1, da 3 with T = ab, bc, cd: T - bc has the parts {a, b} and {c, d}; between them bc 2 and da 3" />
>
> **(b) Every bottleneck spanning tree is an MST.**
>
> ❌: $\{ab, ac, cd\}$ has the heaviest edge 4, like every spanning tree, and weighs 8. The MST weighs 7.
>
> <img src="assets/g91q-bot-b.svg" alt="ab 1, bc 2, ac 3, cd 4 with the spanning tree ab, ac, cd" />
>
> **(c) Alice: $\boldsymbol{b^*}$ is the heaviest of the $\boldsymbol{n - 1}$ lightest edges.**
>
> ❌: these edges may close a cycle: the 3 lightest are the triangle and miss $d$. Alice says 3, and $b^* = 4$.
>
> <img src="assets/g91q-bot-c.svg" alt="The same graph with the 3 lightest edges ab, bc, ac" />
>
> **(d) $\boldsymbol{b^*}$ = the least $\boldsymbol{b}$ such that the edges of weight $\boldsymbol{\le b}$ connect $\boldsymbol{G}$.**
>
> ✅: a spanning tree with all edges $\le b$ exists $\iff$ the edges of weight $\le b$ connect $G$.
>
> **(e) Bob: binary search for $\boldsymbol{b}$ in the sorted weights, one BFS per test: $\boldsymbol{O(m \log n)}$.**
>
> ✅: sort in $O(m \log n)$, then $O(\log m)$ tests of $O(n + m)$ each.

> [!NOTE]
>
> **Q. Given leaves. $\boldsymbol{U \subset V}$. Wanted: a lightest spanning tree in which every node of $\boldsymbol{U}$ is a leaf. Other nodes may be leaves too. True or false?** *(DPV 5.23)*
>
> **(a) The answer is always an MST of $\boldsymbol{G}$.**
>
> ❌: $U = \{u\}$: the only MST $\{au, ub\}$ has $u$ in the middle. The answer is $\{ab, au\}$.
>
> <img src="assets/g91q-lvs-a.svg" alt="Triangle au 1, ub 1, ab 2 with U = {u}: the MST au, ub of weight 2; the answer ab, au of weight 3" />
>
> **(b) Alice: compute an MST, and report "none" if a node of $\boldsymbol{U}$ is not a leaf in it. Correct.**
>
> ❌: the graph of (a): Alice reports "none", and $\{ab, au\}$ is valid.
>
> **(c) Removing $\boldsymbol{U}$ from a valid tree leaves a spanning tree of $\boldsymbol{G - U}$.**
>
> ✅: removing leaves keeps a tree connected and acyclic.
>
> **(d) Bob: an MST of $\boldsymbol{G - U}$, then each $\boldsymbol{u \in U}$ joined by its lightest edge to $\boldsymbol{V \setminus U}$. Correct.**
>
> ✅: by (c), a valid tree = a spanning tree of $G - U$ + one edge from each $u \in U$ to $V \setminus U$. The 2 choices are independent → take the lightest of each.
>
> <img src="assets/g91q-lvs-d.svg" alt="ab 1, bc 2, ac 3, and u with ub 2, uc 1: the MST ab, bc of G - U, then the edge uc" />
>
> **(e) Bob's method runs in $\boldsymbol{O(m \log n)}$.**
>
> ✅: one MST, then one scan of the edges at $U$.

## 5. Kruskal's Algorithm

| | `kruskal(G)` |
|---|---|
| steps | `makeset(v)` for each $v \in V$<br>for each $\{u, v\}$, lightest first:<br>&emsp;if $\text{find}(u) \ne \text{find}(v)$:<br>&emsp;&emsp;add $\{u, v\}$ to $X$, `union(u, v)` |
| $X$ | a forest |
| cut | a component of $X$ \| the rest |
| structure | union-find |
| invariant | $\text{find}(u) = \text{find}(v)$ $\iff$ $\{u, v\}$ closes a cycle in $X$ |

### 5.1 Proofs

- **Kruskal is correct**: $X$ = the edges added so far, $e = \{u, v\}$ = the next edge added, $C_u$ = the component of $u$ in $(V, X)$.

  <img src="assets/g91-kruskal-cut.svg" alt="Component C_u; e = uv leaves it; another crossing edge e' is not processed yet" />

  1. $e$ closes no cycle → $v \notin C_u$ → $e$ crosses the cut $(C_u, V \setminus C_u)$, which respects $X$
  2. a processed edge is in $X$ or inside one component → another edge $e'$ across the cut comes later: $w(e') \ge w(e)$
  3. → $e$ is a lightest edge across → $X \cup \{e\}$ safe (cut property), and the final $X$ is a spanning tree → an MST

- **Kruskal's cost**:

  $$
  \begin{aligned}
  n - 1 \le m < n^2 &\implies \log m = \Theta(\log n)\\
  \text{time} &= \underbrace{n \cdot O(1)}_{\texttt{makeset}} + \underbrace{\Theta(m \log m)}_{\text{sort}} + \underbrace{2m \cdot O(\log n)}_{\texttt{find}} + \underbrace{(n - 1) \cdot O(\log n)}_{\texttt{union}}\\
  &= \boldsymbol{\Theta(m \log n)}
  \end{aligned}
  $$

### 5.2 Code

```python
def kruskal(V, edges):                  # edges = [(w, u, v), ...]
    for x in V:
        makeset(x)                      # each node alone in its set

    X = []                              # the edges added so far: [(u, v, w), ...]
    for w, u, v in sorted(edges):       # lightest first
        if find(u) != find(v):          # 2 components: {u, v} closes no cycle
            X.append((u, v, w))
            union(u, v)
    return X
```

<img src="assets/g91-kruskal-steps.svg" alt="Kruskal on the example graph, one panel per edge examined: BC 1 add, CD 2 add, BD 2 skip, CF 3 add, DF 4 skip, EF 4 add, AD 4 add; 5 edges, weight 14" />

- one panel per edge examined, lightest first: $BC$ 1, $CD$ 2, $BD$ 2 ❌, $CF$ 3, $DF$ 4 ❌, $EF$ 4, $AD$ 4 → weight **14**

### 5.3 True or False

> [!NOTE]
>
> **Q. Other orders. Weights may repeat. True or false?** *(pre-lecture, DPV 5.7, MIT 6.046, Stanford online)*
>
> **(a) Take the edges in any order and add each one that closes no cycle: a spanning tree.**
>
> ✅: never a cycle, and connected at the end: an edge between 2 components would have been added.
>
> **(b) That spanning tree is an MST.**
>
> ❌: the order $ac$, $ab$, $bc$ keeps $ac$, $ab$ of weight 4, and the MST $\{ab, bc\}$ weighs 3.
>
> <img src="assets/g91q-ord-b.svg" alt="Triangle ab 1, bc 2, ac 3: ac and ab are kept" />
>
> **(c) Heaviest first, add each edge that closes no cycle: a maximum spanning tree.**
>
> ✅: this is Kruskal on $-w$, and an MST for $-w$ is a maximum spanning tree for $w$.
>
> **(d) Any order: add each edge, and when a cycle appears take out its heaviest edge. The edges left form an MST.**
>
> ✅: a heaviest edge of a cycle is not needed (cycle property): after each step, the edges kept + those still to come hold an MST.
>
> <img src="assets/g91q-ord-d.svg" alt="Triangle ab 1, bc 2, ac 3 in the order ac, bc, ab: ab closes the cycle, ac is taken out, and ab, bc are left" />

> [!NOTE]
>
> **Q. Kruskal's cost. Union by rank. True or false?** *(slides)*
>
> **(a) All the calls of `find` and `union` cost $\boldsymbol{O(m \log n)}$ in total.**
>
> ✅: $2m$ calls of `find` and $n - 1$ calls of `union`, $O(\log n)$ each.
>
> **(b) Kruskal may stop once it has added $\boldsymbol{n - 1}$ edges.**
>
> ✅: a spanning tree has $n - 1$ edges: every later edge closes a cycle.
>
> **(c) With path compression Kruskal runs in $\boldsymbol{O(m \log^* n)}$.**
>
> ❌: the sort still costs $\Theta(m \log n)$.
>
> **(d) Edges given sorted, with path compression: $\boldsymbol{O(m \log^* n)}$.**
>
> ✅: $n$ calls of `makeset` cost $\Theta(n)$, the calls of `find` and `union` cost $O(m \log^* n)$, and $n \le m + 1$.
>
> **(e) Integer weights in $\boldsymbol{\{1, \dots, m\}}$, with path compression: $\boldsymbol{O(m \log^* n)}$.**
>
> ✅: counting sort in $O(m)$, then (d).
>
> **(f) Testing "closes a cycle" by a DFS in $\boldsymbol{X}$ instead of union-find keeps $\boldsymbol{O(m \log n)}$.**
>
> ❌: a DFS in $X$ costs $O(n)$ → $O(mn)$ in total.

### 5.4 Short Answers

> [!NOTE]
>
> **Q. In this problem, we will develop a new algorithm for finding minimum spanning trees. It is based upon the following property: pick any cycle in the graph, and let $\boldsymbol{e}$ be the heaviest edge in that cycle. Then there is a minimum spanning tree that does not contain $\boldsymbol{e}$.** *(DPV 5.21)*
>
> - **The new MST algorithm. The input is some undirected graph $\boldsymbol{G = (V, E)}$ (in adjacency list format) with edge weights $\boldsymbol{\{w_e\}}$:**
>
>   ```text
>   sort the edges by weights
>   for each edge e in E, in decreasing order of w_e:
>       if e is part of a cycle of G:
>           G = G - e   (that is, remove e from G)
>   return G
>   ```
>
> **(a) Prove this property carefully.**
>
> <img src="assets/g91p-cycle.svg" alt="T holds e = uv; T - e has the 2 parts {u, x} and {v, y}, and the rest of the cycle crosses back at e' = xy; T - e + e' is a spanning tree" />
>
> 1. $T$ an MST with $e$: $T - e$ has 2 parts, one at each end of $e$
> 2. the rest of the cycle joins the 2 ends of $e$ → it has an edge $e'$ between the 2 parts, $w(e') \le w(e)$
> 3. $T - e + e'$ is a spanning tree, no heavier → an MST without $e$
>
> **(b) Prove that this algorithm is correct.**
>
> 1. decreasing order → each removed $e$ is a heaviest edge of its cycle → by (a) the graph left still holds an MST
> 2. the output is connected with no cycle → a spanning tree that holds an MST → it is that MST
>
> **(c) On each iteration, the algorithm must check whether there is a cycle containing a specific edge $\boldsymbol{e}$. Give a linear-time algorithm for this task, and justify its correctness.**
>
> BFS from $u$ in $G - e$ ($e = \{u, v\}$): $v$ is reached $\iff$ $e$ is on a cycle. $O(n + m)$.
>
> - a cycle through $e$ $\iff$ $e$ + a path $u \rightsquigarrow v$ that avoids $e$
>
> **(d) What is the overall time taken by this algorithm, in terms of $\boldsymbol{\lvert E \rvert}$? Explain your answer.**
>
> $$
> \underbrace{O(m \log m)}_{\text{sort}} + \underbrace{m \cdot O(n + m)}_{\text{one BFS per edge}} = \boldsymbol{O(m^2)} \qquad (n \le m + 1)
> $$

## 6. Union-Find

- **Union-find**: disjoint sets, each a tree **named by its root**.
  - $\pi[x]$ = the parent of $x$, and $\pi[x] = x$ at a root
  - $\text{rank}[x]$ = the height of the subtree of $x$. With path compression only $\ge$ it: `find` changes no rank

| Operation | Steps | Cost |
|---|---|---|
| `makeset(x)` | $\pi[x] = x$, $\text{rank}[x] = 0$ | $O(1)$ |
| `find(x)` | while $x \ne \pi[x]$: $x = \pi[x]$<br>return $x$ | $O(\log n)$ |
| `union(x, y)`, **by rank** | $r_x = \text{find}(x)$, $r_y = \text{find}(y)$<br>if $r_x \ne r_y$:<br>$\begin{cases} \pi[r_y] = r_x & \text{rank}[r_x] > \text{rank}[r_y]\\ \pi[r_x] = r_y & \text{rank}[r_x] < \text{rank}[r_y]\\ \pi[r_x] = r_y,\ \text{rank}[r_y] = \text{rank}[r_y] + 1 & \text{rank}[r_x] = \text{rank}[r_y] \end{cases}$ | $O(\log n)$ |
| `find(x)`, **path compression** | if $x \ne \pi[x]$: $\pi[x] = \text{find}(\pi[x])$<br>return $\pi[x]$ | amortized $O(\log^* n)$ |

- equal ranks: either root becomes the child, as the question says

### 6.1 Proofs

- **Rank property 1**:

  $$
  \text{rank}[x] < \text{rank}[\pi[x]]
  $$

  1. `union` puts the root $x$ under a root $p$ of higher rank, or of equal rank that then grows by 1 → $\text{rank}[x] < \text{rank}[p]$
  2. afterwards only ranks of roots grow → $\text{rank}[x]$ is fixed, and $\text{rank}[p]$ never drops

- **Rank property 2**: a root of rank $k$ has $\ge 2^k$ nodes. Induction on $k$:

  <img src="assets/g91-union-by-rank.svg" alt="Two roots of rank k-1, each over at least 2^(k-1) nodes; the tie makes a root of rank k over at least 2^k nodes" />

  1. rank $k$ only comes from a tie of 2 roots of rank $k - 1$
  2. each has $\ge 2^{k-1}$ nodes → together $\ge 2^k$

- **Rank property 3**:

  $$
  \#\{x : \text{rank}[x] = k\} \le \frac{n}{2^k}
  $$

  1. each such $x$ was a root of rank $k$ with $\ge 2^k$ nodes under it (property 2)
  2. these node sets are disjoint: a node's ancestors have strictly increasing ranks (property 1), so only one has rank $k$
  3. → $2^k$ nodes for each node of rank $k$, $n$ nodes in all

- **`find(x)` is $\boldsymbol{O(\log n)}$**:

  1. each step $x \to \pi[x]$ raises the rank by $\ge 1$ (property 1)
  2. a rank $k$ needs $2^k \le n$ nodes (property 2) → at most $\log_2 n$ steps

- **Path compression keeps properties 1–3**:

  1. `find` gives a node a new parent that was its ancestor: an even higher rank → property 1
  2. `find` changes no root, no rank and no set → `union` makes the same links as without compression → properties 2, 3

### 6.2 Example

`union(x, y)` by rank:

<img src="assets/g91-slide20-steps.svg" alt="Union by rank on A, C, D, F, G, H, one panel per union: union(H, C) puts C under H, rank 1; union(D, G) puts G under D, rank 1; union(C, G) ties H and D at rank 1, D under H, rank 2; union(F, A) puts A under F, rank 1; union(G, A) puts F under H" />

- the slides' example breaks a tie the other way: $\pi[r_y] = r_x$, and $\text{rank}[r_x]$ grows by 1

`find(x)` with path compression:

<img src="assets/g91-path-compression.svg" alt="Path compression: before; after find(I), I and F point at A; after find(K), K and G point at A" />

- `find(I)` follows $I \to F \to E \to A$ and sets $\pi[I] = \pi[F] = A$
- `find(K)` follows $K \to G \to E \to A$ and sets $\pi[K] = \pi[G] = A$

### 6.3 True or False

> [!NOTE]
>
> **Q. Ranks. Union by rank, $\boldsymbol{n}$ elements. True or false?** *(slides, pre-lecture)*
>
> **(a) A root of rank $\boldsymbol{k}$ has exactly $\boldsymbol{2^k}$ nodes.**
>
> ❌: at least $2^k$. A root of rank 1 takes a single node under it: 3 nodes, still rank 1.
>
> <img src="assets/g91q-rnk-a.svg" alt="x over y, rank 1 with 2 nodes; after union(x, z), x over y and z, rank 1 with 3 nodes" />
>
> **(b) With $\boldsymbol{n = 10^6}$ elements no rank exceeds 19.**
>
> ✅: a root of rank $k$ has $\ge 2^k$ nodes, so $2^k \le n$:
>
> $$
> 2^{19} \le 10^6 < 2^{20}
> $$
>
> **(c) So no call of `find` follows more than 19 parent pointers.**
>
> ✅: ranks grow along the path (property 1), from $\ge 0$ up to $\le 19$.
>
> **(d) Alice makes the root of higher rank the child of the other: `find` stays $\boldsymbol{O(\log n)}$.**
>
> ❌: `union(1, 2)`, `union(2, 3)`, …, `union(n - 1, n)`: each call makes the root of the chain the child of a single node → depth $n - 1$, and `find(1)` costs $\Theta(n)$.
>
> <img src="assets/g91q-rnk-d.svg" alt="The chain 1 to 2 to 3 to 4 to 5 after union(1, 2), union(2, 3), union(3, 4), union(4, 5)" />
>
> **(e) Bob makes the root of the tree with fewer nodes the child of the other: every depth is $\boldsymbol{\le \log_2 n}$.**
>
> ✅: the depth of a node grows by 1 only when its root becomes a child, and then its tree at least doubles in size: at most $\log_2 n$ times.
>
> **(f) Path compression lowers the ranks on the path.**
>
> ❌: `find` changes no rank: afterwards $\text{rank}[v] \ge$ the height of the subtree of $v$.

> [!NOTE]
>
> **Q. Costs. Union by rank, $\boldsymbol{n}$ elements. True or false?** *(DPV 5.12, Berkeley CS170, MIT 6.046)*
>
> **(a) Without path compression some call of `find` costs $\boldsymbol{\Theta(\log n)}$.**
>
> ✅: `union` the elements in pairs, then the pairs in pairs, and so on: every call is a tie → after $\log_2 n$ rounds node 1 is at depth $\log_2 n$, and `find(1)` follows $\log_2 n$ pointers.
>
> <img src="assets/g91-tf-rank-deep.svg" alt="n = 8: round 1 unions (1, 2), (3, 4), (5, 6), (7, 8); round 2 unions (2, 4), (6, 8); round 3 union (4, 8): node 1 at depth 3" />
>
> **(b) Without path compression some sequence of $\boldsymbol{q \ge 2n}$ operations costs $\boldsymbol{\Omega(q \log n)}$.**
>
> ✅: the $n - 1$ calls of `union` of (a), then the other calls, more than $\frac q2$, are `find(1)`: $\Theta(\log n)$ each.
>
> **(c) With path compression every single call of `find` costs $\boldsymbol{O(\log^* n)}$.**
>
> ❌: $O(\log^* n)$ is amortized: the first `find(1)` after the calls of (a) still follows $\log_2 n$ pointers.
>
> **(d) With path compression, $\boldsymbol{q}$ operations cost $\boldsymbol{O(n + q \log^* n)}$ in total.**
>
> ✅: $n$ calls of `makeset` of $O(1)$, then amortized $O(\log^* n)$ per call of `find` or `union`.

### 6.4 Short Answers

> [!NOTE]
>
> **Q. Give the state of the disjoint-sets data structure after the following sequence of operations, starting from singleton sets $\boldsymbol{\{1\}, \dots, \{8\}}$. Use path compression. In case of ties, always make the lower numbered root point to the higher numbered one.**
>
> **`union(1, 2)`, `union(3, 4)`, `union(5, 6)`, `union(7, 8)`, `union(1, 4)`, `union(6, 7)`, `union(4, 5)`, `find(1)`** *(HW8, DPV 5.11)*
>
> $$
> \begin{gathered}
> \pi[1], \dots, \pi[8] = 8, 8, 4, 8, 8, 8, 8, 8\\
> \text{rank}[2], \text{rank}[4], \text{rank}[6], \text{rank}[8] = 1, 2, 1, 3
> \end{gathered}
> $$
>
> <img src="assets/g91-dpv511-steps.svg" alt="Union-find forests after each step: singletons; 2, 4, 6, 8 roots of rank 1; 2 under 4; 6 under 8; find(5) compresses 5 to 8, 4 under 8 rank 3; find(1) compresses 1, 2 to 8" />
>
> | Step | Roots, ranks | $\pi[1], \dots, \pi[8]$ after |
> |---|---|---|
> | the first 4 calls | 4 ties at rank 0 → roots 2, 4, 6, 8 of rank 1 | 2 2 4 4 6 6 8 8 |
> | `union(1, 4)` | roots 2, 4: tie at rank 1 → $\pi[2] = 4$, $\text{rank}[4] = 2$ | 2 4 4 4 6 6 8 8 |
> | `union(6, 7)` | roots 6, 8: tie at rank 1 → $\pi[6] = 8$, $\text{rank}[8] = 2$ | 2 4 4 4 6 8 8 8 |
> | `union(4, 5)` | `find(5)` follows $5 \to 6 \to 8$ and sets $\pi[5] = 8$ | 2 4 4 4 8 8 8 8 |
> | | roots 4, 8: tie at rank 2 → $\pi[4] = 8$, $\text{rank}[8] = 3$ | 2 4 4 8 8 8 8 8 |
> | `find(1)` | it follows $1 \to 2 \to 4 \to 8$ and sets $\pi[1] = \pi[2] = 8$ | 8 8 4 8 8 8 8 8 |

> [!NOTE]
>
> **Q. For a set of variables $\boldsymbol{x_1, \dots, x_n}$, you are given some equality constraints, of the form "$\boldsymbol{x_i = x_j}$" and some disequality constraints, of the form "$\boldsymbol{x_i \ne x_j}$". Is it possible to satisfy all of them? Give an efficient algorithm that takes as input $\boldsymbol{m}$ constraints over $\boldsymbol{n}$ variables and decides whether the constraints can be satisfied.** *(DPV 5.25)*
>
> 1. `makeset(x_i)` for each variable $x_i$
> 2. for each constraint $x_i = x_j$: `union(x_i, x_j)`
> 3. for each constraint $x_i \ne x_j$: if $\text{find}(x_i) = \text{find}(x_j)$, return ❌
> 4. return ✅
>
> - why: the variables of one set are forced equal by a chain of equalities. If no disequality lies inside a set, give each set its own value: every constraint holds.
> - cost, with union by rank and path compression: $n$ calls of `makeset`, $\le m$ of `union`, $\le 2m$ of `find` → $O((n + m)\log^* n)$

## 7. Prim's Algorithm

| | `prim(G, s)` |
|---|---|
| steps | $\text{key}[s] = 0$, other keys $\infty$, $Q = V$<br>while $Q \ne \emptyset$:<br>&emsp;$u = \text{extract\_min}(Q)$<br>&emsp;for each $\{u, v\}$ with $v \in Q$:<br>&emsp;&emsp;if $w(u, v) < \text{key}[v]$:<br>&emsp;&emsp;&emsp;$\text{key}[v] = w(u, v)$, $\pi[v] = u$ |
| $X$ | the edges $\{\pi[v], v\}$: one tree on $S = V \setminus Q$ |
| cut | $(S, V \setminus S)$ |
| structure | priority queue $Q$ on $\text{key}$ |
| invariant | $\text{key}[v] = \min_{u \in S,\ \{u, v\} \in E} w(u, v)$ |

### 7.1 Proofs

- **Prim is a greedy MST**: $X$ is one tree on $S$ → the cut $(S, V \setminus S)$ respects $X$, and the least key is the least weight across it:

  $$
  \min_{v \notin S} \text{key}[v] = \min_{v \notin S}\ \min_{u \in S,\ \{u, v\} \in E} w(u, v)
  $$

  → the edge added is lightest across a cut that respects $X$ → $X$ stays safe (cut property).

- **Prim's cost**: $n$ calls of `extract_min` and at most $m$ calls of `decrease_key`.

  $$
  \text{time} = \begin{cases} O((n + m)\log n) & \text{binary heap: both } O(\log n)\\ O(n^2 + m) = O(n^2) & \text{array: } O(n) \text{ and } O(1)\\ O(m + n \log n) & \text{Fibonacci heap: } O(\log n) \text{ and } O(1) \text{ amortized} \end{cases}
  $$

| | Prim | Dijkstra |
|---|---|---|
| value of $v$ | one edge from $S$ | a path from $s$ |
| update from $u$ | $\text{key}[v] = \min(\text{key}[v], w(u, v))$ | $d[v] = \min(d[v], d[u] + w(u, v))$ |
| $\pi$ gives | an MST | an SPT |
| $w < 0$ | ✅ | ❌ |

### 7.2 Example

<img src="assets/g91-prim-steps.svg" alt="Prim from A, one panel per extraction: A, D (adds AD), B (DB), C (BC), F (CF), E (FE); keys with parents on the nodes not in S; MST weight 14" />

- one panel per extraction, from $A$, ties alphabetical: $A$, $D$, $B$, $C$, $F$, $E$ → edges $AD$ 4, $DB$ 2, $BC$ 1, $CF$ 3, $FE$ 4, weight **14**

### 7.3 True or False

> [!NOTE]
>
> **Q. Prim against Dijkstra and Kruskal. True or false?** *(DPV 5.9)*
>
> **(a) Prim works with negative weights.**
>
> ✅: it only compares weights, and the cut property holds for any weights.
>
> **(b) Prim from $\boldsymbol{s}$ returns an SPT from $\boldsymbol{s}$.**
>
> ❌: its key is one edge $w(u, v)$, not a path $d[u] + w(u, v)$: Prim takes $sa$, then $ab$, and the SPT is $\{sa, sb\}$.
>
> <img src="assets/g91q-prm-b.svg" alt="Triangle sa 2, sb 2, ab 1: Prim from s takes sa, ab, its path to b costs 3; the SPT sa, sb, path to b costs 2" />
>
> **(c) Prim's edges always form one tree, Kruskal's may form several.**
>
> ✅: Prim adds an edge leaving its tree, Kruskal any edge joining 2 components.
>
> <img src="assets/g91q-prm-c.svg" alt="Path ab 1, bc 3, cd 2 after 2 edges: Kruskal has ab and cd, Prim from a has ab and bc" />
>
> **(d) Prim adds its edges in nondecreasing weight.**
>
> ❌: Kruskal does. Prim from $a$ adds $ab$ 1, $bc$ 3, $cd$ 2.
>
> <img src="assets/g91q-prm-d.svg" alt="Path ab 1, bc 3, cd 2" />
>
> **(e) Dense graph, $\boldsymbol{m = \Theta(n^2)}$: the array beats the binary heap.**
>
> ✅: $O(n^2)$ against $O(n^2 \log n)$.
