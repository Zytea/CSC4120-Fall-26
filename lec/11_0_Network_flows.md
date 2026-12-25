# Lec 11.0, 11.1, 11.3: Network Flows, Min Cuts, Bipartite Matching

## Exam Facts

### Flow Network

- ==**Flow network**==: a directed graph $G = (V, E)$ with $n = \lvert V \rvert$ nodes and $m = \lvert E \rvert$ edges.
  - each edge $e$ has an **integer capacity** $c_e \ge 0$
  - one ==**source**== $s$: **no edge enters** it
  - one ==**sink**== $t$: **no edge leaves** it
  - every node has an edge, so $O(n + m) = O(m)$
  - integer capacities, no edge into $s$ or out of $t$, an edge at every node: these assumptions can all be removed
- ==**$\boldsymbol{s}$–$\boldsymbol{t}$ flow**== $f$: $f(e)$ = the amount carried on the edge $e$. It obeys 2 constraints:

  $$
  \begin{aligned}
  \textbf{capacity:}\quad & 0 \le f(e) \le c_e && \forall e \in E\\
  \textbf{balance:}\quad & f^{\text{in}}(v) = f^{\text{out}}(v) && \forall v \notin \{s, t\}
  \end{aligned}
  $$

  - $f^{\text{in}}(v)$, $f^{\text{out}}(v)$ = the total flow on the edges into $v$, out of $v$
  - balance: whatever flows into $v$ flows out of it
- ==**Value**== of $f$: the amount that leaves $s$. It is also the amount that reaches $t$ (cut theorem below, $A = V \setminus \{t\}$).

  $$
  v(f) = f^{\text{out}}(s) = f^{\text{in}}(t)
  $$

- **Max-flow problem**: given a flow network, find a flow of **maximum value**.

### Ford–Fulkerson

- **Idea**: push flow along an $s$–$t$ path with spare capacity, and **erase** flow already sent where it blocks a better route. The residual graph records both moves.
- ==**Residual graph $\boldsymbol{G_f}$**== of a flow $f$: the nodes of $G$, and for each edge $e = (u, v)$ of $G$:

| Edge of $G_f$ | Residual capacity | It exists when | Meaning |
|---|---|---|---|
| **forward** $(u, v)$ | $c_e - f(e)$ | $f(e) < c_e$ | **spare capacity**: more can be sent on $e$ |
| **backward** $(v, u)$ | $f(e)$ | $f(e) > 0$ | flow on $e$ that can be **erased** |

- Opposite edges $(u, v)$ and $(v, u)$ of $G$ both give a residual edge from $v$ to $u$. Their capacities add up:

  $$
  c_{vu} - f(v, u) + f(u, v)
  $$

- ==**Augmenting path**== $P$: a simple $s$–$t$ path in $G_f$. Its ==**bottleneck**== $b$ = the smallest residual capacity on $P$.
- **`augment(f, P)`**: for each edge $(u, v)$ of $P$

  $$
  \begin{cases} f(u, v) = f(u, v) + b & (u, v) \text{ forward}\\ f(v, u) = f(v, u) - b & (u, v) \text{ backward} \end{cases}
  $$

  - the result is **still a flow**, of value **$\boldsymbol{v(f) + b}$**:
    1. **capacity**: a forward edge gains $b \le c_e - f(e)$, a backward edge loses $b \le f(e)$
    2. **balance**: at each inner node $v$ of $P$, $f^{\text{in}}(v) - f^{\text{out}}(v)$ stays 0
       - the edge of $P$ into $v$ raises it by $b$: $b$ more in (forward) or $b$ less out (backward)
       - the edge of $P$ out of $v$ lowers it by $b$: $b$ more out (forward) or $b$ less in (backward)
    3. **value**: the first edge of $P$ leaves $s$ and is forward, as no edge enters $s$

  <img src="assets/g11-augment-signs.svg" alt="Path s to t in G: forward edges +b, edges traversed backward -b" />

- **Ford–Fulkerson**:
  1. $f = 0$
  2. while $G_f$ has an $s$–$t$ path $P$: `augment(f, P)`. One pass of this loop is a ==**round**== (an augmentation)
  3. return $f$

<img src="assets/g11-ff-steps.svg" alt="Ford-Fulkerson on s, u, v, t: push 20 along s u v t, then 10 along s v u t over the backward edge, value 30, residual graph with nothing leaving s" />

| Round | Path in $G_f$ | Residual capacities | $b$ | $v(f)$ |
|---|---|---|---|---|
| 1 | $s \to u \to v \to t$ | 20, 30, 20 | 20 | 20 |
| 2 | $s \to v \to u \to t$ | 10, 20 (backward), 10 | 10 | **30** |
| 3 | none: no edge leaves $s$ | | | stop |

- Round 2 **erases** 10 of the 20 on $u \to v$, over the backward edge $(v, u)$. Without backward edges the flow is stuck at 20.
- **What Ford–Fulkerson guarantees**:
  - **correct**: it stops when $G_f$ has no $s$–$t$ path, and then $f$ is a max flow (max-flow = min-cut)
  - **cost**, integer capacities: **$\boldsymbol{O(m \cdot v(f^*)) \subseteq O(mC)}$**, $f^*$ = a max flow, $C$ = the total capacity out of $s$

    $$
    v(f^*) \le C = \sum_{e \text{ out of } s} c_e
    $$

    1. every $f(e)$ stays an **integer**: it starts at 0, and integers are added or subtracted
    2. so each round adds $b \ge 1$ to $v(f)$ → **at most $\boldsymbol{v(f^*)}$ rounds**
    3. a round is one BFS or DFS in $G_f$, which has at most $2m$ edges: $O(m)$
  - ==**pseudo-polynomial**==: polynomial in the value $C$, exponential in its number of bits
  - **integrality**: integer capacities → the max flow it returns is an **integer on every edge**, by step 1 of the cost. Other max flows may be fractional
  - rational capacities: it still stops, as a common denominator turns them into integers. Irrational capacities: it may **never stop**
- ==**Edmonds–Karp**==: Ford–Fulkerson with a **shortest** augmenting path, found by BFS. **$\boldsymbol{O(nm^2)}$**, polynomial for any capacities.
  1. **levels** = the BFS distances from $s$ in $G_f$. They never decrease: a round only adds reversed path edges, which go from a level $i + 1$ to the level $i$
  2. each round removes from $G_f$ the path edge $(u, v)$ whose residual capacity is the bottleneck, with $u$ at level $i$ and $v$ at level $i + 1$
  3. $(u, v)$ returns only when $(v, u)$ is on a shortest path: $v$ at a level $\ge i + 1$, so $u$ at a level $\ge i + 2$
  4. levels are $< n$ → an edge is removed at most $\frac n2$ times, and $G_f$ has at most $2m$ edges:

     $$
     \#\text{ rounds} \le 2m \cdot \frac n2 = nm, \quad \text{each } O(m)
     $$

  <img src="assets/g11-ek-levels.svg" alt="u at level i, v at level i+1; later v at level at least i+1 and u at level at least i+2" />

| Other polynomial algorithms | Idea | Time |
|---|---|---|
| capacity scaling | only paths with a large bottleneck | $O(m^2 \log C)$ |
| Dinic | blocking flows in BFS level graphs | $O(n^2 m)$ |
| preflow-push | push excess locally, no augmenting paths | $O(n^2 m)$, $O(n^3)$ with FIFO |
| Orlin | fastest known bound without $C$ | $O(nm)$ |

### Cuts

- ==**$\boldsymbol{s}$–$\boldsymbol{t}$ cut**== $(A, B)$: a split of the nodes into 2 sides, with $s \in A$ and $t \in B = V \setminus A$.
- ==**Capacity**== of a cut: the total capacity of the edges **leaving $\boldsymbol{A}$**. The edges entering $A$ do **not** count.

  $$
  \text{capacity}(A, B) = \sum_{e \text{ leaving } A} c_e
  $$

  <img src="assets/lec11.3-cut-capacity.png" alt="Edges A to B of capacity 10, 3, 12, B to A of 2, 9: capacity 25" style="zoom:50%;" />

  $$
  \text{capacity}(A, B) = 10 + 3 + 12 = 25 \qquad (2 \text{ and } 9 \text{ enter } A)
  $$

  - in an undirected graph every edge across the cut counts
- **Cut theorem**: for every flow $f$ and **every** cut $(A, B)$, $v(f)$ = the flow $f^{\text{out}}(A)$ leaving $A$ minus the flow $f^{\text{in}}(A)$ entering $A$.

  $$
  \begin{aligned}
  v(f) &= f^{\text{out}}(s) - f^{\text{in}}(s) && (\text{no edge enters } s)\\
  &= \sum_{v \in A}\big(f^{\text{out}}(v) - f^{\text{in}}(v)\big) && (\text{balance: } 0 \text{ for } v \ne s)\\
  &= f^{\text{out}}(A) - f^{\text{in}}(A) && (\text{an edge inside } A \text{: once } +, \text{ once } -)
  \end{aligned}
  $$

  <img src="assets/lec11.3-cut-flow.png" alt="Flows A to B 11, 6, 8, B to A 4, 7: value 14" style="zoom:50%;" />

  $$
  v(f) = (11 + 6 + 8) - (4 + 7) = 14
  $$

- **Weak duality**: **every flow $\boldsymbol{\le}$ every cut**, as every unit must cross from $A$ to $B$.

  $$
  \begin{aligned}
  v(f) &= f^{\text{out}}(A) - f^{\text{in}}(A) && (\text{cut theorem})\\
  &\le f^{\text{out}}(A) && (f^{\text{in}}(A) \ge 0)\\
  &\le \text{capacity}(A, B) && (\text{capacity constraints})
  \end{aligned}
  $$

  - **equality** $\iff$ every edge leaving $A$ is ==**saturated**==, $f(e) = c_e$, and every edge entering $A$ is ==**empty**==, $f(e) = 0$

### Max-Flow = Min-Cut

- **Theorem**: the **maximum value of a flow = the minimum capacity of a cut**. For a flow $f$, these 3 statements are equivalent:
  1. $f$ is a **max flow**
  2. $G_f$ has **no $\boldsymbol{s}$–$\boldsymbol{t}$ path**
  3. $v(f) = \text{capacity}(A, B)$ for **some cut** $(A, B)$
- **Proof**:
  - **$\boldsymbol{1 \Rightarrow 2}$**: an $s$–$t$ path in $G_f$ would raise the value by its bottleneck $b > 0$.
  - **$\boldsymbol{2 \Rightarrow 3}$**: take $A^*$ = the nodes reachable from $s$ in $G_f$, and $B^*$ = the other nodes. Then $t \in B^*$, so $(A^*, B^*)$ is a cut.
    - an edge $(u, v)$ from $A^*$ to $B^*$ is **saturated**: otherwise $G_f$ has the forward edge $(u, v)$, and $v$ is reachable
    - an edge $(v, u)$ from $B^*$ to $A^*$ is **empty**: otherwise $G_f$ has the backward edge $(u, v)$, and $v$ is reachable
    - so by the cut theorem:

      $$
      v(f) = f^{\text{out}}(A^*) - f^{\text{in}}(A^*) = \text{capacity}(A^*, B^*) - 0
      $$

  - **$\boldsymbol{3 \Rightarrow 1}$**: by weak duality no flow has a value above $\text{capacity}(A, B) = v(f)$. And no cut has a capacity below $v(f)$, so $(A, B)$ is a **min cut**.

<img src="assets/lec11.3-min-cut.png" alt="A* green, B* red: blue edges A* to B* saturated, red edges B* to A* empty" style="zoom:50%;" />

- **What the proof gives**:
  - **is $\boldsymbol{f}$ a max flow?** BFS from $s$ in $G_f$, $O(n + m)$: $t$ is not reached $\iff$ $f$ is a max flow
  - **a min cut** from a max flow $f^*$: BFS from $s$ in $G_{f^*}$, return the nodes reached as $A^*$, the others as $B^*$, $O(n + m)$
  - Ford–Fulkerson is **correct**: it stops at statement 2
  - the theorem holds for **any real capacities** $c_e \ge 0$: Edmonds–Karp always stops
- **Every max flow against every min cut $\boldsymbol{(A, B)}$**: $v(f) = \text{capacity}(A, B)$, so weak duality holds with equality.
  - every edge leaving $A$ is **saturated**
  - every edge entering $A$ is **empty**

  > Only across a **min** cut: on $s \to a \to t$ with capacities 2, 1 the max flow leaves $s \to a$ unsaturated.

- **The max flow value is a sum of capacities**: those of the edges leaving $A$ in a min cut.
  - every capacity $\times\, k$ → every cut $\times\, k$ → the value $\times\, k$
  - a common factor of all the capacities divides the value
  - every capacity $+ 1$ → a cut of $j$ edges gains $j$ → the value can rise by more than 1, and another cut can become the minimum
- **The max flow and the min cut need not be unique**, even with distinct capacities.

  > $s \to a \to t$ with capacities 1, 1: the cuts $\{s\}$ and $\{s, a\}$ both have capacity 1.
  >
  > Distinct capacities $s \to a$ 1, $a \to t$ 2, $a \to b$ 3, $b \to t$ 4: the unit that reaches $a$ goes on to $t$ or through $b$, 2 max flows.
  >
  > Distinct capacities $s \to a$ 3, $a \to b$ 2, $b \to t$ 4, $a \to t$ 1: the cuts $\{s\}$ and $\{s, a\}$ both have capacity 3.

### Bottleneck and Critical Edges

- ==**Bottleneck edge**==: **raising** its capacity raises the max flow. ==**Critical edge**==: **lowering** its capacity lowers the max flow.
- **Setting**: capacities $\ge 1$, $f^*$ = a max flow. 2 BFS in $G_{f^*}$, $O(n + m)$:
  - $R_s$ = the nodes reachable from $s$: the side $A^*$ of a min cut
  - $R_t$ = the nodes that reach $t$: BFS from $t$ over the reversed edges

| Edge $(u, v)$ | $\iff$ | In $G_{f^*}$ |
|---|---|---|
| **bottleneck**: $c_{uv} + 1$ → max flow ↑ | it leaves $A$ in **every** min cut $(A, B)$ | $u \in R_s$ and $v \in R_t$ |
| **critical**: $c_{uv} - 1$ → max flow ↓ | it leaves $A$ in **some** min cut $(A, B)$ | any edge leaving $R_s$ is one, as $(R_s, V \setminus R_s)$ is a min cut |

- **Why the min cuts**: $c_{uv} \pm 1$ changes by 1 exactly the cuts with $u \in A$, $v \in B$.
  - $+ 1$: the smallest cut grows $\iff$ **every** min cut is one of them
  - $- 1$: the smallest cut shrinks $\iff$ **some** min cut is one of them
- **Why $\boldsymbol{u \in R_s}$ and $\boldsymbol{v \in R_t}$**: after $c_{uv} + 1$, $f^*$ is still a flow, and only the edge $(u, v)$ can be new in $G_{f^*}$.
  
  - the max flow rises $\iff$ $G_{f^*}$ now has an $s$–$t$ path $\iff$ $s \rightsquigarrow u \to v \rightsquigarrow t$
  
  <img src="assets/g110q-bot-c.svg" alt="s reaches u inside R_s, v reaches t inside R_t: the new residual edge from u to v closes an s to t path" />
  
- **Bottleneck $\boldsymbol{\implies}$ critical $\boldsymbol{\implies}$ saturated by every max flow**: an edge that leaves $A$ in every min cut leaves $A$ in some min cut, and every max flow saturates that cut's edges.

  > Critical but not bottleneck: both edges of $s \to a \to t$ with capacities 1, 1.
  >
  > Saturated by **one** max flow is not enough to be critical: with unit edges $s \to a$, $a \to b$, $b \to t$, $a \to t$, the max flow along $s \to a \to b \to t$ saturates $a \to b$. Without $a \to b$ the max flow is still 1.

- **One capacity changes by 1** → every cut changes by at most 1 → the max flow value changes by **at most 1**. So an integer max flow $f$ is repaired in $O(n + m)$:
  - **$\boldsymbol{c_{uv} + 1}$**: one more round of Ford–Fulkerson
  - **$\boldsymbol{c_{uv} - 1}$**, with $(u, v)$ saturated (else $f$ stays a max flow):
    1. over the edges with $f \ge 1$: subtract 1 along a cycle $v \rightsquigarrow u \to v$ if $v$ reaches $u$, else along a path $s \rightsquigarrow u \to v \rightsquigarrow t$
    2. one more round

### Reductions to Max Flow

- **To model a problem as a flow**:
  1. **network**: specify the vertices, the edges and the capacities
  2. **solution → flow**: a solution of size $k$ gives a flow of value $k$
  3. **flow → solution**: an **integer** flow of value $k$ gives a solution of size $k$
  - so the max flow value = the best size, and the integer max flow that Ford–Fulkerson returns gives a best solution
  - time: Ford–Fulkerson on the built network, $O(m' \cdot v(f^*))$, $m'$ = its number of edges
- **$\boldsymbol{\infty}$** = any integer above the sum of the finite capacities.
  - a cut with an $\infty$ edge leaving $A$ is larger than every cut without one → if some cut has none, **no $\boldsymbol{\infty}$ edge leaves $\boldsymbol{A}$ in a min cut**
- **Many sources, many sinks**: a new source $S$ with an edge of capacity $\infty$ to each source, a new sink $Z$ with an edge of capacity $\infty$ from each sink.
  - the same max flow: $S$ sends each source what it ships, $Z$ takes from each sink what it receives
- **At most $\boldsymbol{c_v}$ through node $\boldsymbol{v}$**: split $v$ into $v_{\text{in}} \to v_{\text{out}}$ of capacity $c_v$. Edges into $v$ end at $v_{\text{in}}$, edges out of $v$ start at $v_{\text{out}}$.
  - all the flow through $v$ crosses the edge $v_{\text{in}} \to v_{\text{out}}$

  <img src="assets/g11-split.svg" alt="v becomes v_in, v_out joined by an edge of capacity c_v" />

- **Undirected edge $\boldsymbol{uv}$ of capacity $\boldsymbol{c}$**: $u \to v$ and $v \to u$ of capacity $c$ each.
  - flow on both directions cancels: $x$ one way and $y \le x$ back is $x - y$ one way
- **Disjoint $\boldsymbol{s}$–$\boldsymbol{t}$ paths**: ==**edge-disjoint**== paths share no edge, ==**node-disjoint**== paths share no node except $s$, $t$.
  - capacity 1 on every edge → **max flow = the max number of edge-disjoint paths**
    - $k$ disjoint paths → a flow of value $k$: 1 along each
    - an integer flow of value $k$ → $k$ disjoint paths: $k$ times, DFS from $s$ to $t$ over the edges with flow 1, then set the flow on the path to 0
  - = **the fewest edges whose removal leaves no $\boldsymbol{s}$–$\boldsymbol{t}$ path**
    - the $k$ edges leaving $A$ in a min cut meet every $s$–$t$ path
    - fewer than $k$ edges miss one of the $k$ disjoint paths
  - node-disjoint: also split every node $v \ne s, t$ with capacity 1

### Bipartite Matching

- **Problem**: an undirected bipartite graph $G$ with sides $L$, $R$. Find a **matching with the most edges**.
  - ==**matching**==: a set of edges $M$, each vertex on **at most one** of them
  - ==**perfect**== matching: every vertex is matched
- **Network $\boldsymbol{G'}$**:
  1. direct every edge from $L$ to $R$: $l \to r$ of capacity 1, or $\infty$
  2. add a source $s$ and an edge $s \to l$ of capacity 1 for each $l \in L$
  3. add a sink $t$ and an edge $r \to t$ of capacity 1 for each $r \in R$

<img src="assets/lec11.1-matching-network.png" alt="G with the matching 1-B, 3-A, 4-E, and G': s to each node of L with capacity 1, the edges from L to R with capacity infinity, each node of R to t with capacity 1, flow 1 along s 1 B t, s 3 A t, s 4 E t" style="zoom:40%;" />

- **Max matching = max flow of $\boldsymbol{G'}$**:
  - a matching $M$ → a flow of value $\lvert M \rvert$: 1 along $s \to l \to r \to t$ for each $lr \in M$
  - an **integer** flow $f$ → the edges $l \to r$ with flow 1 are a matching of size $v(f)$
    - a matching: at most 1 unit enters each $l$ and at most 1 leaves each $r$
    - of size $v(f)$: the flow crosses the cut $(\{s\} \cup L,\ R \cup \{t\})$ only on these edges
  - time: the max flow is at most $\frac n2$ → at most $\frac n2$ rounds of $O(m)$ → **$\boldsymbol{O(nm)}$**

  > A fractional max flow may give no matching: $L = \{1, 2\}$, $R = \{A, B\}$ with all 4 edges, flow $\frac12$ on each. Take an integer max flow.

- **By hand**: an ==**alternating path**== goes from an unmatched $l$ to an unmatched $r$, by edges $\notin M$ and $\in M$ in turn.
  1. BFS from all the unmatched $l$: to $R$ by edges $\notin M$, back to $L$ by edges $\in M$
  2. an unmatched $r$ is reached → swap the path's edges in and out of $M$: $\lvert M \rvert + 1$
  3. none is reached $\iff$ $M$ is **maximum**
  - why: the alternating paths are the augmenting paths of $G'$ for the flow of $M$, with capacity 1 on each $l \to r$

    $$
    \begin{aligned}
    s \to l \text{ in } G'_f &\iff l \text{ unmatched} & l \to r \text{ in } G'_f &\iff lr \notin M\\
    r \to t \text{ in } G'_f &\iff r \text{ unmatched} & r \to l \text{ in } G'_f &\iff lr \in M
    \end{aligned}
    $$

  > Greedy is not enough: on the edges $1A$, $1B$, $2A$ it may take $1A$ and stop, while $1B$, $2A$ is a matching of 2 edges.

- **Min vertex cover = max matching**, in a bipartite graph. ==**Vertex cover**==: a set of vertices that touches every edge.
  - give every edge $l \to r$ of $G'$ capacity $\infty$. A cut $(A, B)$ ↔ the vertex set $C = (L \cap B) \cup (R \cap A)$:
    1. the capacity is finite $\iff$ no edge $l \to r$ leaves $A$ $\iff$ every edge $lr$ has $l \in B$ or $r \in A$ $\iff$ $C$ is a cover
    2. the other edges leaving $A$ are $s \to l$ with $l \in B$ and $r \to t$ with $r \in A$: capacity 1 per vertex of $C$
  - so:

    $$
    \min \text{ vertex cover} = \min \text{ cut} = \max \text{ flow} = \max \text{ matching}
    $$

  > Not in every graph: a triangle has max matching 1 and min vertex cover 2.

- **One side with limits**: each job goes to 1 allowed person, and person $j$ takes at most $\ell_j$ jobs.
  - $G'$ with capacity $\ell_j$ on $s \to$ person $j$, 1 on person → allowed job, 1 on job → $t$
  - every job is assigned $\iff$ the max flow = the number of jobs

### Karger's Global Min Cut

- ==**Global min cut**== of an undirected connected graph: a split of the nodes into $S$ and $V \setminus S$, both non-empty, with the **fewest edges between** them. No $s$, $t$ are given.
  - by max flow, with capacity 1 both ways on every edge: a min $s$–$t$ cut for every pair $s, t$ → $O(n^2)$ max flows
    - one max flow is $O(nm)$: its value is at most $\deg(s) \le n - 1$, so at most $n - 1$ rounds of $O(m)$
    - a fixed $s$ is enough, as some $t$ lies on the other side: $n - 1$ max flows, $O(n^2 m)$
- ==**Contraction**== of an edge $ab$: $a$ and $b$ become one node. The edges between $a$ and $b$ are deleted, their other edges are kept, parallel ones too (a multigraph).
  - a cut of the contracted graph is a cut of $G$ with the same edges → a contraction **never lowers** the min cut size
- **Karger's algorithm**:
  1. while more than 2 nodes are left: contract an edge chosen **uniformly at random**
  2. return the edges between the 2 nodes left, a cut of $G$
  - $n - 2$ contractions of $O(n)$ → **$\boldsymbol{O(n^2)}$** per run
  - ==**Monte Carlo**==: the running time is fixed, the output **may be wrong**

<img src="assets/g11-karger.svg" alt="Graph A to G: contract FG, then one of the two edges D-FG, after 5 contractions ABC and DEFG joined by BE" />

- **One run finds a fixed min cut $\boldsymbol{K}$** with this probability, over the algorithm's random edges:

  $$
  \Pr[\text{output} = K] \ge \frac{2}{n(n - 1)}
  $$

  1. the output is $K$ $\iff$ **no edge of $\boldsymbol{K}$ is ever contracted**
  2. with $k$ nodes left, every node has degree $\ge \lvert K \rvert$, as its edges are a cut of $G$. The degrees sum to twice the number of edges → at least $\frac{k \lvert K \rvert}{2}$ edges are left

     <img src="assets/g11-karger-degree.svg" alt="A contracted node x stands for a set of vertices; its edges are the edges leaving that set" />

  3. so, while no edge of $K$ is contracted, the next edge is in $K$ with probability at most

     $$
     \frac{\lvert K \rvert}{\frac{k \lvert K \rvert}{2}} = \frac 2k
     $$

  4. multiply the chances of missing $K$ with $k = n, n - 1, \dots, 3$ nodes left:

     $$
     \prod_{k=3}^{n}\Big(1 - \frac 2k\Big) = \frac{n-2}{n} \cdot \frac{n-3}{n-1} \cdots \frac24 \cdot \frac13 = \frac{2}{n(n - 1)}
     $$

  > A cut chosen uniformly among the $2^{n-1} - 1$ cuts of the graph is $K$ with probability $\frac{1}{2^{n-1} - 1}$ only.

- **Repeat**: the best cut of $n(n - 1)\ln n$ independent runs, $O(n^4 \log n)$.

  $$
  \begin{aligned}
  \Pr[\text{no run outputs } K] &\le \Big(1 - \frac{2}{n(n - 1)}\Big)^{n(n - 1)\ln n} && (\text{independent runs})\\
  &\le e^{-2 \ln n} = \frac{1}{n^2} && (1 - x \le e^{-x})
  \end{aligned}
  $$

  > The slides give $\frac1n$ here: a weaker bound, also true.

- **At most $\boldsymbol{\frac{n(n - 1)}{2}}$ global min cuts**: the events "output $= K$" of different min cuts $K$ are disjoint, so their probabilities add up to at most 1.

  $$
  \#\text{ min cuts} \cdot \frac{2}{n(n - 1)} \le \sum_{K \text{ min cut}} \Pr[\text{output} = K] \le 1
  $$

  - the $n$-cycle has exactly that many: any 2 of its edges

## 1. Ford–Fulkerson

### 1.1 True or False

> [!NOTE]
>
> **Q. Ford–Fulkerson. Integer capacities. Each round pushes the bottleneck along an $\boldsymbol{s}$–$\boldsymbol{t}$ path of $\boldsymbol{G_f}$. True or false?** *(slides, flows tutorial, max flow reading, MIT 6.046, Berkeley CS170)*
>
> **(a) Alice pushes flow along $\boldsymbol{s}$–$\boldsymbol{t}$ paths of $\boldsymbol{G}$ with spare capacity, never erasing flow, until none is left. A max flow.**
>
> ❌: unit capacities: Alice sends 1 along $s \to u \to v \to t$. Now $s \to u$ and $v \to t$ are saturated, so no path of $G$ has spare capacity. The max flow is 2, and it needs the flow on $u \to v$ erased.
>
> <img src="assets/g110q-ff-a.svg" alt="Capacity 1 on s to u, s to v, u to v, u to t, v to t. Alice's flow of 1 along s u v t, and the max flow of 2 with nothing on u to v" />
>
> **(b) Once a round puts flow 1 on $\boldsymbol{(u, v)}$, every later round leaves at least 1 on it.**
>
> ❌: the network of (a). Round 1 sends 1 along $s \to u \to v \to t$. Round 2 takes $s \to v \to u \to t$ over the backward edge $(v, u)$, and the flow on $u \to v$ is 0 again.
>
> <img src="assets/g110q-ff-b.svg" alt="Round 1 puts flow 1 on s u v t. In the residual graph round 2 takes s, v, u, t over the backward edge from v to u" />
>
> **(c) It stops after at most $\boldsymbol{v(f^*)}$ rounds: $\boldsymbol{O((n + m) \cdot v(f^*))}$.**
>
> ✅: the flows stay integers, so each round adds at least 1 to $v(f)$. A round is one BFS or DFS, $O(n + m)$.
>
> **(d) So it runs in polynomial time.**
>
> ❌: **pseudo-polynomial**: $v(f^*)$ can be exponential in the number of bits of the capacities. Below, 2,000,000 rounds if every path uses the middle edge.
>
> <img src="assets/g110q-ff-d.svg" alt="s to u, s to v, u to t, v to t of capacity 1,000,000 and u to v of capacity 1" />
>
> **(e) The max flow it returns is an integer on every edge.**
>
> ✅: it starts from $f = 0$ and only adds or subtracts bottlenecks, which are integers (integrality).
>
> **(f) Every max flow of the network is an integer on every edge.**
>
> ❌: the unit that reaches $a$ may split: $\frac12$ along $a \to t$ and $\frac12$ along $a \to b \to t$ is a max flow too.
>
> <img src="assets/g110q-ff-f.svg" alt="s to a carries 1 of 1; a to t, a to b and b to t each carry one half of capacity 1" />
>
> → only **some** max flow is integer
>
> **(g) $\boldsymbol{F_1}$, $\boldsymbol{F_2}$ flows → $\boldsymbol{F(e) = 0.6F_1(e) + 0.4F_2(e)}$ is a flow.**
>
> ✅: both constraints survive the weighted average:
>
> $$
> 0 \le F(e) \le 0.6 c_e + 0.4 c_e = c_e, \qquad F^{\text{in}}(v) - F^{\text{out}}(v) = 0.6 \cdot 0 + 0.4 \cdot 0 = 0
> $$
>
> **(h) With rational capacities it still stops.**
>
> ✅: multiply every capacity by a common denominator $N$: integer capacities, so at most $N \cdot v(f^*)$ rounds.
>
> → irrational capacities: it may never stop

### 1.2 Short Answers

> [!NOTE]
>
> **Q. Suppose you want to ship natural gas from Alaska to Texas. There are pipes, each with a capacity. How can you send as much gas as possible?** *(slide question)*
>
> <img src="assets/lec11.0-gas-map.png" alt="Pipes: s to WA 2, s to OR 5, s to CA 10, WA to OR 7, OR to CA 8, OR to NV 3, CA to NV 3, NV to UT 1, NV to AZ 7, UT to NM 4, AZ to CO 3, NM to CO 8, CO to TX 12, CO to t 10, TX to t 10" style="zoom:25%;" />
>
> ![image-20261223134412872](assets/image-20261223134412872.png)
>
> **4**: send 3 along $s$, CA, NV, AZ, CO, $t$ and 1 along $s$, OR, NV, UT, NM, CO, $t$.
>
> Only the pipes NV–UT and AZ–CO leave $A = \{s, \text{WA}, \text{OR}, \text{CA}, \text{NV}, \text{AZ}\}$:
>
> $$
> \text{capacity}(A, B) = 1 + 3 = 4 \implies 4 \text{ is maximum}
> $$

> [!NOTE]
>
> **Q. Explain Ford-Fulkerson, show an example.** *(flows tutorial)*
>
> 1. $f = 0$
> 2. while $G_f$ has an $s$–$t$ path: push its bottleneck along it
> 3. no path left → $v(f)$ is the capacity of the cut $(A^*, B^*)$ → $f$ is a max flow
>
> <img src="assets/tut11-clrs-a-c.png" alt="CLRS run, steps a to c: residual network with the shaded augmenting path on the left, the new flow on the right" style="zoom:25%;" />
>
> <img src="assets/tut11-clrs-d-f.png" alt="CLRS run, steps d to f: value 23, the last residual network has no augmenting path" style="zoom:25%;" />
>
> Left: $G_f$ with the augmenting path shaded. Right: the new flow.
>
> | | Augmenting path | Residual capacities | $b$ | $v(f)$ |
> |---|---|---|---|---|
> | (a) | $s\, v_1\, v_3\, v_2\, v_4\, t$ | 16, 12, 9, 14, 4 | 4 | 4 |
> | (b) | $s\, v_2\, v_1\, v_3\, t$ | 13, 4, 8, 20 | 4 | 8 |
> | (c) | $s\, v_1\, v_2\, v_3\, t$ | 12, 4 (backward), 4 (backward), 16 | 4 | 12 |
> | (d) | $s\, v_2\, v_4\, v_3\, t$ | 9, 10, 7, 12 | 7 | 19 |
> | (e) | $s\, v_1\, v_3\, t$ | 8, 4, 5 | 4 | **23** |
> | (f) | none | | | stop |
>
> The edges $v_1 v_3$, $v_4 v_3$, $v_4 t$ leave $A^*$:
>
> $$
> A^* = \{s, v_1, v_2, v_4\}, \qquad \text{capacity}(A^*, B^*) = 12 + 7 + 4 = 23
> $$
>
> → 23 is maximum.
>
> > The slide's (e) and (f) swap two labels ❌: $s \to v_2$ has $13 - 11 = 2$ left, $v_2 \to s$ has 11.

> [!NOTE]
>
> **Q. Greedy routing in the pipes below sent 6 along $\boldsymbol{s\,a\,c\,d\,t}$, 4 along $\boldsymbol{s\,a\,d\,t}$ and 1 along $\boldsymbol{s\,b\,d\,t}$, and is stuck at 11 (flow / capacity).** *(pre-lecture)*
>
> <img src="assets/g11-gas-given.svg" alt="s to a 10/12, s to b 1/8, a to c 6/6, a to d 4/4, b to d 1/6, c to d 6/8, c to t 0/6, d to t 11/11" />
>
> **(a) Find a route from $\boldsymbol{s}$ to $\boldsymbol{t}$ in the residual graph, using $\boldsymbol{d \to c}$, and say how much gas it can carry. Is there any route after it?**
>
> <img src="assets/g11-gas-steps.svg" alt="The 11-flow, its residual graph with s b d c t, the 16-flow, its residual graph where s reaches only a and b" />
>
> - $c \to d$ carries 6 of 8: forward 2, backward $d \to c$ 6
> - $s \to b \to d \to c \to t$ carries $\min\{7, 5, 6, 6\} = 5$ → value **16**, $c \to d$ 1, $c \to t$ 5
> - ❌ no route after it: $s$ reaches only $a, b$ → 16 is the maximum
>
> **(b) What is the capacity of the cut with $\boldsymbol{A = \{s\}}$, with $\boldsymbol{A = \{s, a, b\}}$, with $\boldsymbol{A = \{s, b, c\}}$?**
>
> - $\{s\}$: $12 + 8 = 20$
> - $\{s, a, b\}$: $6 + 4 + 6 =$ **16**, the minimum
> - $\{s, b, c\}$: $12 + 6 + 8 + 6 = 32$, without $a \to c$, which goes from $B$ to $A$

## 2. Cuts

### 2.1 True or False

> [!NOTE]
>
> **Q. Cuts bound flows. $\boldsymbol{f}$ = an $\boldsymbol{s}$–$\boldsymbol{t}$ flow, $\boldsymbol{(A, B)}$ = an $\boldsymbol{s}$–$\boldsymbol{t}$ cut of a directed network. True or false?** *(slide question, slides, DPV 7.19)*
>
> **(a) $\boldsymbol{\text{capacity}(A, B)}$ adds the capacities of all the edges between $\boldsymbol{A}$ and $\boldsymbol{B}$.**
>
> ❌: only the edges that **leave** $A$ count. In an undirected graph every crossing edge counts.
>
> <img src="assets/g110q-cut-a.svg" alt="A = {s, a}, B = {b, t}: the edges s to b (3) and a to t (2) leave A, the edge b to a (1) enters A. Capacity 3 + 2 = 5" />
>
> **(b) $\boldsymbol{v(f) = f^{\text{out}}(A) - f^{\text{in}}(A)}$ for every cut.**
>
> ✅: cut theorem: add the balance constraints of the nodes of $A$.
>
> <img src="assets/g110q-cut-b.svg" alt="The same cut with a flow: 3 and 2 leave A, 1 enters A, and the value is 5 - 1 = 4" />
>
> **(c) $\boldsymbol{v(f) \le \text{capacity}(A, B)}$ for every flow and every cut.**
>
> ✅: weak duality, by (b):
>
> $$
> v(f) = f^{\text{out}}(A) - f^{\text{in}}(A) \le f^{\text{out}}(A) \le \text{capacity}(A, B)
> $$
>
> **(d) $\boldsymbol{v(f) = \text{capacity}(A, B)}$ → $\boldsymbol{f}$ is a max flow and $\boldsymbol{(A, B)}$ a min cut.**
>
> ✅: by (c) no flow is larger than this capacity, and no cut is smaller than this value.
>
> **(e) Whether a given flow $\boldsymbol{f}$ is maximum can be decided in $\boldsymbol{O(n + m)}$.**
>
> ✅: BFS from $s$ in $G_f$, $O(n + m)$: $t$ is not reached $\iff$ $f$ is maximum.
>
> **(f) Given a max flow $\boldsymbol{f^*}$, a min cut can be found in $\boldsymbol{O(n + m)}$.**
>
> ✅: BFS from $s$ in $G_{f^*}$, return the nodes reached as set $A^*$, the others as $B^*$.

> [!NOTE]
>
> **Q. Max flows and min cuts. Positive integer capacities. True or false?** *(K&T 7.4, MIT 6.046, Berkeley CS170)*
>
> **(a) A max flow saturates every edge out of $\boldsymbol{s}$.**
>
> ❌: $s \to a \to t$ with capacities 2, 1: the max flow is 1.
>
> <img src="assets/g110q-mm-a.svg" alt="s to a carries 1 of 2, a to t carries 1 of 1" />
>
> **(b) Every max flow saturates every edge leaving $\boldsymbol{A}$, for every min cut $\boldsymbol{(A, B)}$.**
>
> ✅: $v(f) = \text{capacity}(A, B)$, so both $\le$ of weak duality are equalities: every edge leaving $A$ is saturated, every edge entering $A$ is empty.
>
> <img src="assets/g110q-mm-b.svg" alt="Max flow 3 on s to a 3, a to b 2, b to t 4, a to t 1: the edges leaving {s} and leaving {s, a} are all full" />
>
> **(c) The min cut is unique.**
>
> ❌: $s \to a \to t$ with capacities 1, 1: $\{s\}$ and $\{s, a\}$ both have capacity 1.
>
> <img src="assets/g110q-mm-c.svg" alt="The path s, a, t with capacities 1 and 1 and its two cuts of capacity 1" />
>
> **(d) $\boldsymbol{(A, B)}$ a min cut. Raising the capacity of every edge that leaves $\boldsymbol{A}$ raises the max flow.**
>
> ❌: the network of (c) with the min cut $\{s\}$: raise $s \to a$ to 2, and the cut $\{s, a\}$ still has capacity 1.
>
> <img src="assets/g110q-mm-d.svg" alt="s to a raised to 2, a to t still 1: the cut {s, a} has capacity 1" />
>
> **(e) Distinct capacities → the max flow is unique.**
>
> ❌: capacities 1, 2, 3, 4: the unit that reaches $a$ goes on to $t$ or through $b$.
>
> <img src="assets/g110q-mm-e.svg" alt="s to a 1, a to t 2, a to b 3, b to t 4: one max flow sends the unit straight from a to t, another through b" />
>
> **(f) Distinct capacities → the min cut is unique.**
>
> ❌: the network of (b): its capacities 3, 2, 4, 1 are distinct, and $\{s\}$ and $\{s, a\}$ both have capacity 3.

> [!NOTE]
>
> **Q. The value is a sum of capacities. Max flow value = the capacity of a min cut. True or false?** *(Berkeley CS170, K&T 7.5)*
>
> **(a) Rational capacities → the max flow value is rational.**
>
> ✅: the value is the capacity of a min cut, a sum of capacities.
>
> **(b) Even capacities → an even value.**
>
> ✅: a sum of even numbers.
>
> **(c) Odd capacities → an odd value.**
>
> ❌: 2 paths with capacities 1: the value is $1 + 1 = 2$.
>
> <img src="assets/g110q-sum-c.svg" alt="Two paths s, a, t and s, b, t with unit capacities, each carrying 1" />
>
> **(d) Every capacity $\boldsymbol{\times\, k}$ → the value $\boldsymbol{\times\, k}$.**
>
> ✅: every cut's capacity is multiplied by $k$, so the smallest one too.
>
> **(e) Every capacity $\boldsymbol{+ 1}$ → the value rises by at most 1.**
>
> ❌: a cut with $j$ edges gains $j$. The network of (c) goes from 2 to 4.
>
> <img src="assets/g110q-sum-e.svg" alt="The two unit paths have max flow 2; with every capacity 2 the max flow is 4" />
>
> **(f) Every capacity $\boldsymbol{+ 1}$ → a min cut stays a min cut.**
>
> ❌: $\{s, a\}$ has 2 edges and goes from 2 to 4, while $\{s\}$ has 1 edge and goes from 2 to 3.
>
> <img src="assets/g110q-sum-f.svg" alt="s to a 2, a to b 1, b to t 1, a to t 1: the cut {s, a} has capacity 2. After adding 1 to every edge it has 4 and the cut {s} has 3" />
>
> **(g) Unit capacities, min cut $\boldsymbol{C}$: every capacity $\boldsymbol{+ 1}$ → the value rises by exactly $\boldsymbol{C}$.**
>
> ✅: every capacity doubles, so by (d) the value doubles: $C \to 2C$.

### 2.2 Short Answers

> [!NOTE]
>
> **Q. The cuts CUT-1 to CUT-4 below, with the capacities on the edges.** *(slide question)*
>
> <img src="assets/lec11.0-cuts.png" alt="Undirected graph from source A to sink H: CUT-1 crosses AB 6, AE 5; CUT-2 AB 6, ED 4, JF 6, JK 7; CUT-3 BC 5, FG 3, KL 2; CUT-4 CH 6, HL 6" style="zoom:40%;" />
>
> ![image-20261223135024532](assets/image-20261223135024532.png)
>
> **(a) What is the capacity of a cut?**
>
> Undirected: the sum over **all** edges that cross it.
>
> | CUT-1 | CUT-2 | CUT-3 | CUT-4 |
> |---|---|---|---|
> | $6 + 5 = 11$ | $6 + 4 + 6 + 7 = 23$ | $5 + 3 + 2 =$ **10** | $6 + 6 = 12$ |
>
> **(b) What about if edges are directed?**
>
> Only the edges from the source's side to the sink's side count.

## 3. Bottleneck and Critical Edges

### 3.1 True or False

> [!NOTE]
>
> **Q. Bottleneck edges. A bottleneck edge: raising its capacity raises the max flow. $\boldsymbol{f^*}$ = a max flow, $\boldsymbol{R_s}$ = the nodes reachable from $\boldsymbol{s}$ in $\boldsymbol{G_{f^*}}$, $\boldsymbol{R_t}$ = the nodes that reach $\boldsymbol{t}$ in $\boldsymbol{G_{f^*}}$. True or false?** *(HW10, DPV 7.17)*
>
> **(a) Every edge that $\boldsymbol{f^*}$ saturates is a bottleneck edge.**
>
> ❌: $s \to a \to t$ with capacities 1, 1: both edges are saturated, and raising one leaves the other saturated.
>
> <img src="assets/g110q-bot-a.svg" alt="The flow 1 on s, a, t fills both edges. In its residual graph R_s = {s} and R_t = {t}" />
>
> **(b) $\boldsymbol{(u, v)}$ is a bottleneck edge $\boldsymbol{\iff}$ it leaves $\boldsymbol{A}$ in every min cut $\boldsymbol{(A, B)}$.**
>
> ✅: $c_{uv} + 1$ adds 1 to exactly the cuts with $u \in A$, $v \in B$ → the smallest cut grows $\iff$ every min cut is one of them.
>
> **(c) $\boldsymbol{(u, v)}$ is a bottleneck edge $\boldsymbol{\iff}$ $\boldsymbol{u \in R_s}$ and $\boldsymbol{v \in R_t}$.**
>
> ✅: after $c_{uv} + 1$, only the edge $(u, v)$ can be new in $G_{f^*}$: the max flow rises $\iff$ an $s$–$t$ path $s \rightsquigarrow u \to v \rightsquigarrow t$ appears.
>
> **(d) Alice raises each edge by 1 in turn and reruns max flow. Correct.**
>
> ✅: correct but slow: $m$ max flows. By (c): 1 max flow and 2 searches of $O(n + m)$.
>
> **(e) Bob outputs the edges that leave $\boldsymbol{R_s}$. Correct.**
>
> ❌: the path of (a): $s \to a$ leaves $R_s = \{s\}$, but $a \notin R_t$, and raising $s \to a$ gains nothing.
>
> **(f) Every network with max flow $\boldsymbol{> 0}$ has a bottleneck edge.**
>
> ❌: the path of (a) has max flow 1 and no bottleneck edge.

> [!NOTE]
>
> **Q. Critical edges and the min cut. A critical edge: lowering its capacity lowers the max flow. Positive integer capacities. $\boldsymbol{f^*}$ = a max flow, $\boldsymbol{R_s}$ = the nodes reachable from $\boldsymbol{s}$ in $\boldsymbol{G_{f^*}}$, $\boldsymbol{R_t}$ = the nodes that reach $\boldsymbol{t}$ in $\boldsymbol{G_{f^*}}$. True or false?** *(DPV 7.21, DPV 7.22)*
>
> **(a) $\boldsymbol{(u, v)}$ is critical $\boldsymbol{\iff}$ it leaves $\boldsymbol{A}$ in some min cut $\boldsymbol{(A, B)}$.**
>
> ✅: $c_{uv} - 1$ takes 1 from exactly the cuts with $u \in A$, $v \in B$ → the smallest cut shrinks $\iff$ some min cut is one of them.
>
> **(b) Every edge that $\boldsymbol{f^*}$ saturates is critical.**
>
> ❌: $f^*$ saturates $a \to b$, but with $a \to b$ lowered to 0 the path $s \to a \to t$ still carries 1.
>
> <img src="assets/g110q-cri-b.svg" alt="s to a 1, a to b 1, b to t 1, a to t 1: the flow along s, a, b, t fills a to b; with a to b at capacity 0 the path s, a, t carries 1" />
>
> **(c) Every bottleneck edge is critical.**
>
> ✅: it leaves $A$ in every min cut, so in some min cut.
>
> **(d) Every network with max flow $\boldsymbol{> 0}$ has a critical edge: any edge leaving $\boldsymbol{R_s}$.**
>
> ✅: $(R_s, V \setminus R_s)$ is a min cut of capacity $> 0$, so some edge leaves it, and by (a) it is critical.
>
> **(e) One capacity $\boldsymbol{\pm 1}$ changes the max flow value by at most 1.**
>
> ✅: every cut changes by at most 1, so the smallest cut too.

### 3.2 Short Answers

> [!NOTE]
>
> **Q. Consider the following network (the numbers are edge capacities).** *(HW10, DPV 7.17, 2024 HW10)*
>
> <img src="assets/hw10-network.png" alt="S to A 7, S to B 6, A to C 4, A to D 2, B to C 2, B to D 3, C to T 9, D to T 5" style="zoom:30%;" />
>
> **(a) Find the maximum flow $\boldsymbol{f}$ and a minimum cut.**
>
> <img src="assets/g11-hw10-steps.svg" alt="Four augmentations: S A C T +4, S A D T +2, S B C T +2, S B D T +3, value 11, with the min cut S, A, B" />
>
> | | Path in $G_f$ | Residual capacities | $b$ | $v(f)$ |
> |---|---|---|---|---|
> | 1 | $S\,A\,C\,T$ | 7, 4, 9 | 4 | 4 |
> | 2 | $S\,A\,D\,T$ | 3, 2, 5 | 2 | 6 |
> | 3 | $S\,B\,C\,T$ | 6, 2, 5 | 2 | 8 |
> | 4 | $S\,B\,D\,T$ | 4, 3, 3 | 3 | **11** |
>
> - the max flow $f$ is the last drawing, of value **11**
> - a min cut is $\{S, A, B\}$, the set $A^*$, and $\{S, A, B, D\}$ is another one:
>
>   $$
>   \begin{aligned}
>   \text{capacity}(\{S, A, B\}, \{C, D, T\}) &= 4 + 2 + 2 + 3 = 11\\
>   \text{capacity}(\{S, A, B, D\}, \{C, T\}) &= 4 + 2 + 5 = 11
>   \end{aligned}
>   $$
>
> **(b) Draw the residual graph $\boldsymbol{G_f}$ (along with its edge capacities). In this residual network, mark the vertices reachable from $\boldsymbol{S}$ and the vertices from which $\boldsymbol{T}$ is reachable.**
>
> <img src="assets/g11-hw10-residual.svg" alt="Residual graph: S, A, B reachable from S, C and T reach T" />
>
> - reachable from $S$: $\{S, A, B\}$
> - $T$ is reachable from: $\{C, T\}$
>   - $D$ leads only to $A$, $B$, $S$
>
> **(c) An edge of a network is called a *bottleneck edge* if increasing its capacity results in an increase in the maximum flow. List all bottleneck edges in the above network.**
>
> The edges from $\{S, A, B\}$ to $\{C, T\}$: **$\boldsymbol{A \to C}$, $\boldsymbol{B \to C}$**.
>
> - $A \to D$ and $B \to D$ are saturated too, but so is $D \to T$ after them
> - $D \to T$ is saturated too, but so are $A \to D$ and $B \to D$ before it
>
> **(d) Give a very simple example (containing at most four nodes) of a network which has no bottleneck edges.**
>
> <img src="assets/g11-no-bottleneck.svg" alt="S to A 1, A to T 1" />
>
> Raising either edge alone leaves the other one saturated.
>
> **(e) Give an efficient algorithm to identify all bottleneck edges in a network. (*Hint:* Start by running the usual network flow algorithm, and then examine the residual graph.)**
>
> 1. max flow on the network, return $f$
> 2. BFS from $S$ in $G_f$, return the nodes reached as set $R_S$
> 3. BFS from $T$ in $G_f$ on reversed edges, return the nodes reached as set $R_T$
> 4. scan $E$, return every $(u, v)$ with $u \in R_S$, $v \in R_T$
>
> - Why: raising $c_{uv}$ puts $(u, v)$ into $G_f$, and an $S$–$T$ path uses it $\iff S \rightsquigarrow u$ and $v \rightsquigarrow T$.
> - Time: 1 max flow, then 2 BFS + 1 scan, $O(n + m)$ each.

> [!NOTE]
>
> **Q. An edge of a flow network is called critical if decreasing the capacity of this edge results in a decrease in the maximum flow. Give an efficient algorithm that finds a critical edge in a network.** *(DPV 7.21)*
>
> 1. max flow on the network, return $f^*$
> 2. BFS from $s$ in $G_{f^*}$, return the nodes reached as set $A^*$
> 3. scan $E$, return any edge $e$ leaving $A^*$ with $c_e > 0$
>
> - Why: lowering $c_e$ lowers the capacity of the min cut $(A^*, B^*)$, so it lowers the max flow.
> - No such edge: the max flow is 0, and no edge is critical.
> - Time: 1 max flow, then 1 BFS + 1 scan, $O(n + m)$ each.

> [!NOTE]
>
> **Q. Let $\boldsymbol{G = (V, E)}$ be a flow network with source $\boldsymbol{s \in V}$, sink $\boldsymbol{t \in V}$, and edge capacities for each edge $\boldsymbol{e \in E}$. All edge capacities are positive integers.**
>
> **We can represent a flow by a 1-indexed array $\boldsymbol{F}$, where $\boldsymbol{F[i]}$ is the flow through edge $\boldsymbol{E[i]}$ for $\boldsymbol{1 \le i \le \lvert E \rvert}$.** *(DPV 7.19, 7.22, Stanford CS161 HW8)*
>
> **(a) Given $\boldsymbol{G}$ and $\boldsymbol{F}$, design an $\boldsymbol{O(\lvert V \rvert + \lvert E \rvert)}$-time algorithm to determine if the flow $\boldsymbol{F}$ is a maximum flow in $\boldsymbol{G}$.**
>
> **(*Hint:* remember to check that $\boldsymbol{F}$ is a valid flow.)**
>
> 1. scan $E$, check $0 \le F(e) \le c_e$, balance at $v \ne s, t$
> 2. BFS from $s$ in $G_F$: $t$ is not reached $\iff$ maximum
>
> **(b) Suppose that the capacity of a single edge $\boldsymbol{e = (u, v) \in E}$ is increased by 1.**
>
> **Given $\boldsymbol{G}$, its maximum flow $\boldsymbol{F}$ before the update, and $\boldsymbol{e}$, design an $\boldsymbol{O(\lvert V \rvert + \lvert E \rvert)}$-time algorithm to update $\boldsymbol{F}$ so that it is still the maximum flow of $\boldsymbol{G}$ after the update to $\boldsymbol{e}$.**
>
> With $F$ integer, as Ford–Fulkerson returns it, positive flows and residual capacities are $\ge 1$.
>
> 1. BFS from $s$ in the new $G_F$, return the path to $t$ as $P$
> 2. if $P$ exists, augment by 1 along $P$
>
> One round is enough: every cut gains $\le 1$, so does the min cut.
>
> **(c) Suppose that the capacity of a single edge $\boldsymbol{e = (u, v) \in E}$ is decreased by 1.**
>
> **Given $\boldsymbol{G}$, its maximum flow $\boldsymbol{F}$ before the update, and $\boldsymbol{e}$, design an $\boldsymbol{O(\lvert V \rvert + \lvert E \rvert)}$-time algorithm to update $\boldsymbol{F}$ so that it is still the maximum flow of $\boldsymbol{G}$ after the update to $\boldsymbol{e}$.**
>
> 1. if $e$ was not saturated ($F(e) < c_e$), return $F$
> 2. BFS from $v$ and from $s$ over the edges with $F > 0$, return a cycle $v \rightsquigarrow u \to v$, else a path $s \rightsquigarrow u \to v \rightsquigarrow t$
> 3. subtract 1 from $F$ along it
> 4. the 2 steps of (b)
>
> <img src="assets/g11-cancel.svg" alt="Cancel one unit along a path s to u to v to t, or along a cycle through u to v" />
>
> - no cut grows → the new maximum is $\le v(F)$
> - step 1: $F$ is still a flow, of value $v(F)$ → maximum
> - step 3: a flow of value $\ge v(F) - 1$ is left → one round is enough
>
> Time of (a), (b), (c): each step is a scan, a BFS or a pass over one path → $O(\lvert V \rvert + \lvert E \rvert)$.

## 4. Edmonds–Karp

### 4.1 True or False

> [!NOTE]
>
> **Q. Shortest augmenting paths. True or false?** *(slides, Edmonds–Karp reading)*
>
> **(a) Edmonds–Karp is Ford–Fulkerson with BFS for the path.**
>
> ✅: BFS finds a **shortest** augmenting path, the one with the fewest edges.
>
> **(b) The bound on its number of rounds depends on the capacities.**
>
> ❌: at most $nm$ rounds, whatever the capacities.
>
> **(c) Every round removes at least one edge from $\boldsymbol{G_f}$.**
>
> ✅: the path edge whose residual capacity is the bottleneck.
>
> **(d) Total: $\boldsymbol{O(nm^2)}$, polynomial.**
>
> ✅: at most $nm$ rounds, each one BFS of $O(m)$.
>
> **(e) Ford–Fulkerson with DFS is polynomial too.**
>
> ❌: only $O(mC)$. Below, DFS may take the middle edge in every round: 2,000,000 rounds.
>
> <img src="assets/g110q-ff-d.svg" alt="s to u, s to v, u to t, v to t of capacity 1,000,000 and u to v of capacity 1" />
>
> **(f) Max-flow = min-cut also holds for irrational capacities.**
>
> ✅: Edmonds–Karp stops for any capacities, with no $s$–$t$ path left in $G_f$ → the flow equals the cut $(A^*, B^*)$.

## 5. Reductions to Max Flow

### 5.1 True or False

> [!NOTE]
>
> **Q. Bipartite matching. $\boldsymbol{G}$ bipartite with sides $\boldsymbol{L}$, $\boldsymbol{R}$. $\boldsymbol{G'}$: unit edges $\boldsymbol{s \to l}$, $\boldsymbol{l \to r}$ for each edge $\boldsymbol{lr}$, $\boldsymbol{r \to t}$. True or false?** *(slides, flows tutorial, DPV 7.23, DPV 7.24)*
>
> **(a) Alice adds any edge that shares no vertex with her matching, until none is left. Maximum.**
>
> ❌: edges $1A, 1B, 2A$: she may take $1A$, and then no edge fits. $1B, 2A$ is a matching of 2 edges.
>
> <img src="assets/g110q-mat-a.svg" alt="Edges 1A, 1B, 2A: Alice's matching 1A, and the maximum matching 1B, 2A" />
>
> **(b) Max matching = max flow of $\boldsymbol{G'}$.**
>
> ✅: a matching $M$ gives a flow of value $\lvert M \rvert$: 1 along $s \to l \to r \to t$ for each $lr \in M$. An integer max flow gives a matching: its edges $l \to r$ with flow 1.
>
> <img src="assets/g110q-mat-b.svg" alt="The network G' of the edges 1A, 1B, 2A with flow 1 along s, 1, B, t and s, 2, A, t" />
>
> **(c) The edges $\boldsymbol{l \to r}$ that carry flow in any max flow of $\boldsymbol{G'}$ form a matching.**
>
> ❌: $\frac12$ on every edge $l \to r$ below is a max flow, and its 4 edges are no matching. Take an **integer** max flow (integrality).
>
> <img src="assets/g110q-mat-c.svg" alt="G' of the complete bipartite graph on 1, 2 and A, B with flow one half on each of the 4 middle edges" />
>
> **(d) The edges $\boldsymbol{l \to r}$ must have capacity 1.**
>
> ❌: $\infty$ works too: the unit edges $s \to l$ and $r \to t$ already let only 1 unit through each vertex.
>
> **(e) Ford–Fulkerson on $\boldsymbol{G'}$ takes $\boldsymbol{O(nm)}$.**
>
> ✅: the value is at most $\frac n2$, so at most $\frac n2$ rounds of $O(m)$.
>
> **(f) $\boldsymbol{M}$ is maximum $\boldsymbol{\iff}$ there is no alternating path.**
>
> ✅: the alternating paths are the augmenting paths of $G'$ for the flow of $M$, and a flow is maximum $\iff$ it has no augmenting path.
>
> <img src="assets/g110q-mat-f.svg" alt="M = {1A}: the alternating path 2, A, 1, B. Flipping it gives the matching 2A, 1B" />
>
> **(g) Bipartite: min vertex cover = max matching.**
>
> ✅: both equal the min cut of $G'$ with $\infty$ on $l \to r$: a cut $(A, B)$ gives the cover $(L \cap B) \cup (R \cap A)$.
>
> <img src="assets/g110q-mat-g.svg" alt="Edges 1A, 1B, 2A: the matching 1B, 2A and the vertex cover {1, A}, both of size 2" />
>
> **(h) In every graph: min vertex cover = max matching.**
>
> ❌: a triangle: its max matching has 1 edge, its min vertex cover 2 nodes.
>
> <img src="assets/g110q-mat-h.svg" alt="A triangle with one matching edge and a vertex cover of 2 nodes" />

> [!NOTE]
>
> **Q. Building the network. True or false?** *(DPV 7.18, HW10, Stanford CS161, MIT 6.046)*
>
> **(a) Many sources and sinks: a new source $\boldsymbol{S}$ with an edge of capacity $\boldsymbol{\infty}$ to each source, an edge of capacity $\boldsymbol{\infty}$ from each sink to a new sink $\boldsymbol{Z}$. The same max flow.**
>
> ✅: a flow of the old network extends to the new one with the same value: $S$ sends each source what it ships, $Z$ takes from each sink what it gets. Deleting $S$ and $Z$ goes back.
>
> <img src="assets/g110q-net-a.svg" alt="A new source S with infinite edges to the sources s1, s2 of G, and infinite edges from the sinks t1, t2 to a new sink Z" />
>
> **(b) Bob gives these new edges capacity 1. The same max flow.**
>
> ❌: a source could then ship only 1.
>
> **(c) At most $\boldsymbol{c_v}$ may pass through node $\boldsymbol{v}$: Alice lowers every edge into $\boldsymbol{v}$ to capacity $\boldsymbol{c_v}$. Correct.**
>
> ❌: 2 edges into $v$ still carry $2 c_v$: below, $c_v = 1$ and 2 passes through $v$.
>
> <img src="assets/g110q-net-c.svg" alt="s to a 2, s to b 2, a to v and b to v lowered to 1, v to t 2: 1 + 1 = 2 passes through v" />
>
> **(d) She splits $\boldsymbol{v}$ into $\boldsymbol{v_{\text{in}} \to v_{\text{out}}}$ of capacity $\boldsymbol{c_v}$: edges into $\boldsymbol{v}$ end at $\boldsymbol{v_{\text{in}}}$, edges out start at $\boldsymbol{v_{\text{out}}}$. Correct.**
>
> ✅: all the flow through $v$ crosses the edge $v_{\text{in}} \to v_{\text{out}}$, at most $c_v$.
>
> <img src="assets/g110q-net-d.svg" alt="v split into v_in and v_out joined by an edge of capacity 1: only 1 passes" />
>
> **(e) An undirected edge $\boldsymbol{uv}$ of capacity $\boldsymbol{c}$ becomes $\boldsymbol{u \to v}$ and $\boldsymbol{v \to u}$ of capacity $\boldsymbol{c}$ each.**
>
> ✅: $x$ one way and $y \le x$ back is $x - y \le c$ one way: flow on both directions cancels.
>
> **(f) $\boldsymbol{\infty}$ can be any integer above the sum of the finite capacities.**
>
> ✅: a cut that such an edge leaves is then larger than a cut of finite edges only, so it is never a min cut.
>
> **(g) Day $\boldsymbol{i}$ needs 1 driver from the set $\boldsymbol{S_i}$, person $\boldsymbol{j}$ drives at most $\boldsymbol{\ell_j}$ of the $\boldsymbol{m}$ days. Edges $\boldsymbol{s \to p_j}$: $\boldsymbol{\ell_j}$, $\boldsymbol{p_j \to D_i}$: 1 if $\boldsymbol{j \in S_i}$, $\boldsymbol{D_i \to t}$: 1. An assignment exists $\boldsymbol{\iff}$ the max flow is $\boldsymbol{m}$.**
>
> ✅: an assignment gives a flow of value $m$: 1 along $s \to p_j \to D_i \to t$ for each day $i$. An integer flow of value $m$ gives an assignment: day $i$ gets its unit from one $p_j$ with $j \in S_i$, and $p_j$ sends at most $\ell_j$.
>
> <img src="assets/g110q-net-g.svg" alt="2 people with limits 2 and 1, 3 days: s to p1 2, s to p2 1, p1 to D1 and D2, p2 to D2 and D3, each day to t 1, with a flow of value 3" />

> [!NOTE]
>
> **Q. Disjoint paths. Directed $\boldsymbol{G}$ without parallel edges, every capacity 1. True or false?** *(Berkeley CS170, Stanford CS161)*
>
> **(a) Max flow = the max number of edge-disjoint $\boldsymbol{s}$–$\boldsymbol{t}$ paths.**
>
> ✅: $k$ disjoint paths give a flow of value $k$: 1 along each. An integer flow of value $k$ splits into $k$ paths, and an edge of capacity 1 is on at most one.
>
> <img src="assets/g110q-dis-a.svg" alt="Unit edges s to a, s to b, a to v, b to v, v to c, v to d, c to t, d to t: the paths s, a, v, c, t and s, b, v, d, t share no edge" />
>
> **(b) = the fewest edges whose removal leaves no $\boldsymbol{s}$–$\boldsymbol{t}$ path.**
>
> ✅: take the edges that leave $A$ in a min cut: there are $k$ of them, and every $s$–$t$ path uses one. Fewer than $k$ edges miss one of the $k$ disjoint paths.
>
> <img src="assets/g110q-dis-b.svg" alt="The same network: without the 2 edges out of s no s to t path is left" />
>
> **(c) Ford–Fulkerson takes $\boldsymbol{O(nm)}$ here.**
>
> ✅: the value is at most the number of edges out of $s$, at most $n - 1$: that many rounds of $O(m)$.
>
> **(d) $\boldsymbol{G}$ a DAG: every residual capacity stays 0 or 1.**
>
> ✅: every bottleneck is 1, so each $f(e)$ is 0 or 1, and a DAG has no pair $u \to v$, $v \to u$ whose residual capacities would add up.
>
> **(e) Undirected $\boldsymbol{G}$: each edge $\boldsymbol{uv}$ becomes $\boldsymbol{u \to v}$ and $\boldsymbol{v \to u}$. Still right.**
>
> ✅: flow both ways on an edge cancels, so each undirected edge is on at most 1 path.
>
> **(f) Alice wants node-disjoint paths and uses the same network. Correct.**
>
> ❌: the 2 paths below share no edge, but both pass through $v$.
>
> <img src="assets/g110q-dis-g.svg" alt="The paths s, a, v, c, t and s, b, v, d, t: edge-disjoint, both through v" />
>
> **(g) She splits every $\boldsymbol{v \ne s, t}$ into $\boldsymbol{v_{\text{in}} \to v_{\text{out}}}$ of capacity 1. Correct.**
>
> ✅: at most 1 unit, so at most 1 path, crosses $v_{\text{in}} \to v_{\text{out}}$.
>
> <img src="assets/g110q-dis-h.svg" alt="v split into v_in and v_out joined by an edge of capacity 1: one path s, a, v_in, v_out, c, t" />

### 5.2 Short Answers

> [!NOTE]
>
> **Q. Find a max cardinality matching of the bipartite graph below, starting from $\boldsymbol{M = \{1B, 3A, 4E\}}$.** *(slide example)*
>
> <img src="assets/g11-matching-given.svg" alt="Edges 1A, 1B, 2B, 3A, 3C, 3D, 4B, 4E, 5B, 5E with M = 1B, 3A, 4E" />
>
> <img src="assets/g11-matching-steps.svg" alt="M = 1B, 3A, 4E; residual graph with the augmenting path s 2 B 1 A 3 C t; the matching 1A, 2B, 3C, 4E; residual graph where s reaches 5, B, E, 2, 4" />
>
> 1. $s \to 2 \to B \to 1 \to A \to 3 \to C \to t$: erase $1B$, $3A$ and add $2B$, $1A$, $3C$
> 2. **$\boldsymbol{\{1A, 2B, 3C, 4E\}}$**, size 4
> 3. $t$ is unreachable → maximum

> [!NOTE]
>
> **Q. A vertex cover of an undirected graph $\boldsymbol{G = (V, E)}$ is a subset of the vertices which touches every edge—that is, a subset $\boldsymbol{S \subset V}$ such that for each edge $\boldsymbol{\{u, v\} \in E}$, one or both of $\boldsymbol{u, v}$ are in $\boldsymbol{S}$.**
>
> **Show that the problem of finding the minimum vertex cover in a bipartite graph reduces to maximum flow. (Hint: Can you relate this problem to the minimum cut in an appropriate network?)** *(DPV 7.23)*
>
> $G'$ with $\infty$ on every $l \to r$:
>
> - a cut $(A, B)$ of capacity $< \infty$ → the cover $S = (L \cap B) \cup (R \cap A)$
>   - no edge $l \to r$ leaves $A$ (capacity $\infty$), so every edge has $l \in B$ or $r \in A$
>   - $\lvert S \rvert$ = the cut's capacity, as its edges are $s \to l$, $l \in B$ and $r \to t$, $r \in A$
> - a cover $S$ → the cut $A = \{s\} \cup (L \setminus S) \cup (R \cap S)$ of capacity $\lvert S \rvert$
>   - no $l \to r$ leaves $A$: $l \notin S$ forces $r \in S$
>
> $$
> \min \text{ vertex cover} = \min \text{ cut} = \max \text{ flow} = \max \text{ matching}
> $$
>
> In the slide example:
>
> $$
> \begin{aligned}
> A^* &= \{s, 5, B, E, 2, 4\}\\
> S &= (L \cap B^*) \cup (R \cap A^*) = \{1, 3\} \cup \{B, E\}, \qquad \lvert S \rvert = 4 = \text{max matching}
> \end{aligned}
> $$

> [!NOTE]
>
> **Q. A cohort of $\boldsymbol{k}$ spies resident in a certain country needs escape routes in case of an emergency. They will be travelling using the railway system which we can think of as a directed graph $\boldsymbol{G = (V, E)}$ with $\boldsymbol{V}$ being the cities.**
>
> **Each spy $\boldsymbol{i}$ has a starting point $\boldsymbol{s_i \in V}$, all $\boldsymbol{s_i}$'s are distinct. Every spy needs to reach the consulate of a friendly nation; these consulates are in a known set of cities $\boldsymbol{T \subseteq V}$.**
>
> **In order to move undetected, the spies agree that at most $\boldsymbol{c}$ of them should ever pass through any one city. Our goal is to find a set of paths, one of each of the spies (or detect that the requirements cannot be met).**
>
> **Model this problem as a flow network. Specify the vertices, edges and capacities, and show that a maximum flow in your network can be transformed into an optimal solution for the original problem. You do not need to explain how to solve the max-flow instance itself.** *(HW10, 2024 HW10)*
>
> <img src="assets/g11-spies.svg" alt="Source S to each starting city's in-node (1), in to out (c), rail edges out to in (infinity), each consulate's out-node to the sink Z (infinity)" />
>
> **Network**
>
> - vertices: $v_{\text{in}}$, $v_{\text{out}}$ for each city $v$, a source $S$, a sink $Z$
> - city: $v_{\text{in}} \to v_{\text{out}}$ of capacity $c$
> - railway: $u_{\text{out}} \to v_{\text{in}}$ of capacity $\infty$ for each $(u, v) \in E$
> - start: $S \to (s_i)_{\text{in}}$ of capacity 1 for each spy $i$
> - end: $t_{\text{out}} \to Z$ of capacity $\infty$ for each $t \in T$
>
> **Claim: all $\boldsymbol{k}$ spies can escape $\boldsymbol{\iff}$ the max flow is $\boldsymbol{k}$.**
>
> - $\Rightarrow$: 1 unit along each spy's path, a flow of value $k$.
>   - a city lies on at most $c$ of the paths → $v_{\text{in}} \to v_{\text{out}}$ carries $\le c$
> - $\Leftarrow$: take an integer max flow of value $k$, so every $S \to (s_i)_{\text{in}}$ carries 1.
>   1. for $i = 1, \dots, k$: DFS from $s_i$ over edges with flow, return the path to $Z$ as spy $i$'s path
>   2. subtract 1 along it before the next spy
>   3. at most $c$ of the paths use $v_{\text{in}} \to v_{\text{out}}$ → at most $c$ spies pass through $v$
> - Max flow $< k$ → the requirements cannot be met.

> [!NOTE]
>
> **Q. There are many common variations of the maximum flow problem. Show that these two reduce to the original max-flow problem.** *(DPV 7.18)*
>
> **(a) There are many sources and many sinks, and we wish to maximize the total flow from all sources to all sinks.**
>
> A new source $S$ with an $\infty$ edge to every source, a new sink $Z$ with an $\infty$ edge from every sink:
>
> - every flow extends to the new network with the same value
> - every $S$–$Z$ flow, with $S$, $Z$ deleted, is a flow from the sources to the sinks of the same value
>
> **(b) Each vertex also has a capacity on the maximum flow that can enter it.**
>
> <img src="assets/g11-split.svg" alt="v becomes v_in, v_out joined by an edge of capacity c_v" />
>
> Split $v$: edges into $v$ end at $v_{\text{in}}$, edges out of $v$ start at $v_{\text{out}}$.
>
> New source $s_{\text{out}}$, new sink $t_{\text{out}}$: the flow into $t$ crosses $t_{\text{in}} \to t_{\text{out}}$.
>
> - a flow that obeys every node capacity → put $f^{\text{in}}(v)$ on $v_{\text{in}} \to v_{\text{out}}$: a flow of the new network of the same value
> - all flow through $v$ crosses $v_{\text{in}} \to v_{\text{out}}$ → $\le c_v$

## 6. Karger's Global Min Cut

### 6.1 True or False

> [!NOTE]
>
> **Q. Karger's algorithm. $\boldsymbol{G}$ connected, undirected, $\boldsymbol{n}$ nodes. $\boldsymbol{K}$ = a global min cut. Probabilities are over the algorithm's random edges. True or false?** *(Karger tutorial)*
>
> **(a) The output is always a cut of $\boldsymbol{G}$, with all its edges.**
>
> ✅: the 2 nodes left stand for 2 sets of vertices of $G$, and only edges inside a set were deleted.
>
> **(b) The output is always a min cut.**
>
> ❌: 2 triangles joined by the edge $cd$, the only min cut: once $cd$ is contracted, every cut left has at least 2 edges.
>
> <img src="assets/g11-karger-not-min.svg" alt="Two triangles a b c and d e f joined by the edge cd, the only min cut; after contracting cd, a smallest cut has 2 edges" />
>
> **(c) The output is $\boldsymbol{K}$ $\boldsymbol{\iff}$ no edge of $\boldsymbol{K}$ is ever contracted.**
>
> ✅: a contracted edge has both ends in one node, so it is not in the output. If no edge of $K$ is contracted, no node mixes the 2 sides of $K$, and the 2 nodes left are these sides.
>
> **(d) With $\boldsymbol{k}$ nodes left, the next edge is in $\boldsymbol{K}$ with probability $\boldsymbol{\le \frac 2k}$.**
>
> ✅: every node has degree $\ge \lvert K \rvert$, as its edges are a cut of $G$. The degrees sum to twice the number of edges → at least $\frac{k \lvert K \rvert}{2}$ edges are left:
>
> $$
> \Pr[\text{the next edge is in } K] \le \frac{\lvert K \rvert}{\frac{k \lvert K \rvert}{2}} = \frac 2k
> $$
>
> **(e) So one run outputs $\boldsymbol{K}$ with probability $\boldsymbol{\ge \frac{2}{n(n - 1)}}$.**
>
> ✅: multiply the chances of missing $K$ with $k = n, n - 1, \dots, 3$ nodes left:
>
> $$
> \frac{n-2}{n} \cdot \frac{n-3}{n-1} \cdots \frac24 \cdot \frac13 = \frac{2}{n(n - 1)}
> $$
>
> **(f) One run outputs a min cut with probability $\boldsymbol{\ge \frac12}$.**
>
> ❌: the 2 triangles of (b) have one min cut, the edge $cd$. A contraction deletes at least the edge it contracts, so at most 7, 6, 5, 4 edges are left when the 4 edges are chosen:
>
> $$
> \Pr[\text{output} = \{cd\}] \le \frac67 \cdot \frac56 \cdot \frac45 \cdot \frac34 = \frac37 < \frac12
> $$
>
> **(g) $\boldsymbol{n(n - 1)\ln n}$ independent runs all miss $\boldsymbol{K}$ with probability $\boldsymbol{\le \frac{1}{n^2}}$.**
>
> ✅: by (e) and the independence of the runs:
>
> $$
> \Pr[\text{every run misses } K] \le \Big(1 - \frac{2}{n(n - 1)}\Big)^{n(n - 1)\ln n} \le e^{-2 \ln n} = \frac{1}{n^2}
> $$
>
> **(h) Karger's algorithm is always correct, only its running time is random.**
>
> ❌: **Monte Carlo**: the time is fixed, $O(n^2)$ per run, and the output may not be a min cut.
>
> **(i) A cut chosen uniformly at random does as well.**
>
> ❌: a graph has $2^{n-1} - 1$ cuts, so a unique min cut comes out with probability
>
> $$
> \frac{1}{2^{n-1} - 1} \ll \frac{2}{n(n - 1)}
> $$

> [!NOTE]
>
> **Q. Counting min cuts. $\boldsymbol{G}$ connected with $\boldsymbol{n}$ nodes, $\boldsymbol{p = \frac{1}{\binom n2}}$, "output" = the cut that one run of Karger's algorithm returns. True or false?** *(Stanford online)*
>
> **(a) A tree has $\boldsymbol{n - 1}$ global min cuts.**
>
> ✅: each edge alone is a cut of size 1.
>
> <img src="assets/g110q-cnt-a.svg" alt="A path a, b, c, d: removing the edge bc alone cuts it in 2" />
>
> **(b) Every $\boldsymbol{G}$ has at most $\boldsymbol{\binom n2}$ global min cuts.**
>
> ✅: one run outputs one cut, and each min cut $K$ comes out with probability at least $p$:
>
> $$
> \#\text{min cuts} \cdot p \le \sum_{K} \Pr[\text{output} = K] \le 1
> $$
>
> **(c) Some $\boldsymbol{G}$ has exactly $\boldsymbol{\binom n2}$.**
>
> ✅: the $n$-cycle: any 2 of its $n$ edges form a min cut.
>
> <img src="assets/g110q-cnt-c.svg" alt="A 5-cycle: removing the edges ab and cd leaves the parts {b, c} and {d, e, a}" />
>
> **(d) For every $\boldsymbol{G}$ and every min cut $\boldsymbol{(A, B)}$: $\boldsymbol{\Pr[\text{output} = (A, B)] \le p}$.**
>
> ❌: a tree with $n > 2$ nodes: the output is the one edge that is never contracted, and each of the $n - 1$ edges is as likely:
>
> $$
> \Pr[\text{output} = \text{this edge}] = \frac{1}{n - 1} > \frac{2}{n(n - 1)} = p
> $$
>
> **(e) In the $\boldsymbol{n}$-cycle every min cut comes out with probability exactly $\boldsymbol{p}$.**
>
> ✅: its $\binom n2$ min cuts each have probability at least $p$, and these probabilities sum to at most 1.
>
> **(f) Directed graphs, a cut counting the edges that leave $\boldsymbol{A}$: also polynomially many min cuts.**
>
> ❌: edges $s \to v_i \to t$ for $1 \le i \le n - 2$, and $t \to s$. For any set $X$ of the $v_i$, only $t \to s$ leaves $A = \{t\} \cup X$: $2^{n-2}$ min cuts.
>
> <img src="assets/g11-dir-mincuts.svg" alt="n = 5: s to v1, v2, v3, each v to t, and t to s; with A = {t} or A = {t, v1, v3}, only t to s leaves A" />
