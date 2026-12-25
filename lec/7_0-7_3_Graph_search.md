# Lec 7.0–7.3: Graphs, BFS, DFS, Topological Sort, SCCs

## Exam Facts

- $G = (V, E)$, $n = \lvert V \rvert$, $m = \lvert E \rvert$, simple graphs: **$\boldsymbol{m \le n^2}$ directed, $\boldsymbol{m \le \frac{n(n-1)}{2}}$ undirected**.

| | Adjacency list | Adjacency matrix |
|---|---|---|
| space | $\Theta((n + m)\log n)$ bits | $\Theta(n^2)$ bits |
| add an edge | $O(1)$ | $O(1)$ |
| remove an edge | $O(\deg u)$ | $O(1)$ |
| $(u, v) \in E$? | $O(\deg u)$ | $O(1)$ |
| visit $\text{Adj}[u]$ | $O(\deg u)$ | $\Theta(n)$ |
| BFS, DFS | **$\boldsymbol{O(n + m)}$** | **$\boldsymbol{O(n^2)}$** |

- **Graph search**: nodes wait in a container until explored, and the container sets the order:

| Search | Container | Explores | Computes | Fits when |
|---|---|---|---|---|
| BFS | queue, FIFO | in discovery order:<br>level by level | $\text{level}[v] = \delta(s, v)$, $\pi$: shortest-path tree<br>every edge: $\text{level}[v] \le \text{level}[u] + 1$ | fewest-edge paths<br>2-coloring |
| DFS | stack, LIFO:<br>explicit, or the recursion's | the latest pushed first:<br>deepest first | interval $I(u) = [\text{pre}[u], \text{post}[u]]$ = when $u$ is gray<br>any two: **nested or disjoint** | cycle detection, topological order<br>SCCs |

- **DFS colors**: white = undiscovered, gray = discovered, not finished = the root-to-current path, black = finished.
- **Edge types** of $u \to v$, by where $v$ sits in the search forest, **set by the run** (root and neighbor order):

| Type | $u \to v$ | DFS: $v$ when $u$ scans it | DFS intervals | DFS directed | DFS undirected | BFS directed | BFS undirected |
|---|---|---|---|---|---|---|---|
| **tree** | discovers $v$: $\pi[v] = u$ | white | $I(v) \subset I(u)$ | ✅ | ✅ | ✅ | ✅ |
| **forward** | non-tree, $v$ a descendant of $u$ | black, discovered after $u$ | $I(v) \subset I(u)$ | ✅ | ❌ | ❌ | ❌ |
| **back** | $v$ an ancestor of $u$ | gray | $I(u) \subset I(v)$ | ✅ | ✅ | ✅ | ❌ |
| **cross** | neither | black, discovered before $u$ | disjoint: $I(v)$, then $I(u)$ | ✅ | ❌ | ✅ | ✅ |

- DFS: **$\boldsymbol{\text{post}[u] > \text{post}[v]}$ on every edge except back edges**.
- Directed BFS: no back edge $\nRightarrow$ acyclic, as cross edges can close a cycle.

- **White path**: $v$ becomes a descendant of $u$ $\iff$ at time $\text{pre}[u]$ a path $u \rightsquigarrow v$ of white nodes exists.
- **SCCs**: $G^{SCC}$ is a DAG, and an edge $C \to C' \implies \text{post}(C) > \text{post}(C')$, with $\text{post}(C) = \max_{v \in C} \text{post}[v]$.
  - the largest post lies in a **source SCC**
  - the smallest post need **not** lie in a sink SCC → the 1st DFS runs on $G^T$
- **Problems**, each $O(n + m)$:

| Problem | Method | Result |
|---|---|---|
| Euler tour / path | degrees + one BFS/DFS | tour ✅ $\iff$ all edges in one connected component, all degrees even<br>path ✅ $\iff$ all edges in one connected component, 0 or 2 odd degrees (the ends)<br>directed tour: in-degree = out-degree at every node, all edges in one SCC |
| bipartite | BFS, color $\text{level} \bmod 2$ | ✅ $\iff$ no edge inside a color |
| cycle | undirected: BFS or DFS<br>directed: DFS | ✅ $\iff$ a non-tree edge<br>✅ $\iff$ a back edge |
| $v$ on a cycle | BFS from $v$ | ✅ $\iff$ a discovered $u$ has $(u, v) \in E$ |
| topological order | DFS | decreasing post<br>DAG: $(u, v) \in E \implies \text{post}[u] > \text{post}[v]$ |
| fewest semesters | topological order<br>$\text{sem}[v] = 1 + \max_{(w, v) \in E} \text{sem}[w]$ | $\max_{v \in V} \text{sem}[v]$ |
| SCCs | Kosaraju: DFS on $G^T$<br>DFS on $G$, roots by decreasing post | each tree = one SCC |
| a vertex reaching all | DFS: $r$ = largest post<br>BFS from $r$ | ✅ $\iff$ $r$ reaches all |
| 2SAT | SCCs of the implication graph $G_I$ | unsatisfiable $\iff$ some $x$, $\bar x$ share an SCC |

- **Trace**: one column per node in the order discovered, one row per array asked: $\text{level}$, $\pi$, $\text{pre}$, $\text{post}$, the stack after each pop.

## 1. Graphs

- ==**Graph**== $G = (V, E)$, $E \subseteq V \times V$: **directed** $(u, v)$ or **undirected** $\{u, v\}$.
  - $n = \lvert V \rvert$, $m = \lvert E \rvert$
  - $\deg u$ = edge ends at $u$ (a loop counts 2); directed: **out-degree** = edges out of $u$, **in-degree** = edges into $u$
  - simple graphs: $m \le n^2$ directed (ordered pairs), $m \le \frac{n(n-1)}{2}$ undirected (pairs of distinct vertices)
  - a **multigraph** repeats edges, e.g. Konigsberg: $n = 4$, $m = 7$
- ==**path**==: $v_0 \to v_1 \to \dots \to v_k$ along edges; ==**cycle**==: a path with $v_k = v_0$, no edge used twice
- $u \rightsquigarrow v$: some path goes from $u$ to $v$, $u$ **reaches** $v$; "a path $u \rightsquigarrow v$" names one
- ==**connected**== (undirected): a path between any 2 vertices
- Models **state transitions**: vertex = state, edge = move → solving = a path to the goal.

> [!NOTE]
>
> **Q. Consider the transition function (it maps states to sets of states)**
>
> $$
> x' = \begin{cases} (x + 3) \bmod 11 & x = 2k,\ k \ge 0\\ (x + 2) \bmod 11 & x = 2k + 1,\ k \ge 0\\ x - 1 & x > 1 \end{cases}
> $$
>
> **A. Is 10 reachable from 0?**
>
> ❌: no state maps to 10: $+3$ needs $x = 7$, odd, $+2$ needs $x = 8$, even, $-1$ needs $x = 11$, not a state.
>
> **B. Which is the minimum number of steps needed to reach 4?** *(slide question)*
>
> ==3==, BFS from 0, each $x$ going to **every** value its applicable rules give:
>
> <img src="assets/g7-state-bfs.svg" alt="States 0 to 10 on a circle with every move; BFS tree from 0 in blue, levels 0 to 5 on the nodes; path 0, 3, 5, 4 in red; 10 unreached" />
>
> | Node | 0 | 3 | 5 | 2 | 7 | 4 | 1 | 9 | 6 | 8 |
> |---|---|---|---|---|---|---|---|---|---|---|
> | level | 0 | 1 | 2 | 2 | 3 | 3 | 3 | 4 | 4 | 5 |
>
> → $0 \to 3 \to 5 \to 4$

### 1.1 Representations

- 4 representations:
  1. ==**adjacency lists**==: $\text{Adj}[u]$ = the list of $u$'s neighbors
     - weighted: each list node also stores the edge's weight, e.g. $\text{Adj}[0] = (3{:}15,\ 4{:}20)$
  2. ==**incidence lists**==: per vertex, the list of its edges
  3. ==**adjacency matrix**==: $n \times n$, $A[u][v] = 1 \iff (u, v) \in E$
  4. ==**implicit**==: nothing stored, a function $\text{Adj}(u)$ computes $u$'s neighbors when asked, e.g. a puzzle's moves

<img src="assets/lec7.1-representations.png" alt="An undirected graph on v1..v5 and its adjacency list, adjacency matrix, incidence matrix" style="zoom:30%;" />

One undirected graph: adjacency list, adjacency matrix, and incidence matrix, the matrix form of incidence lists ($n \times m$: a row per vertex, a column per edge, 1 where the vertex is an end of the edge).

- undirected: each edge is stored at both ends, and $A$ is symmetric
- space:
  - lists: $n$ list heads + one node per edge (2 if undirected), each holding a $\log n$-bit name → $\Theta((n + m)\log n)$ bits
  - matrix: $n^2$ entries of 1 bit → $\Theta(n^2)$ bits
  - → **the matrix is smaller only for $\boldsymbol{m}$ near $\boldsymbol{n^2}$**

> [!NOTE]
>
> **Q. How to represent directed graphs?** *(slide question)*
>
> - list: $\text{Adj}[u] = \{v : (u, v) \in E\}$, out-neighbors only
> - matrix: $n \times n$, $A[u][v] = 1 \iff (u, v) \in E$, symmetric only if every edge has its reverse

> [!NOTE]
>
> **Q. An Eulerian tour in an undirected graph is a cycle that is allowed to pass through each vertex multiple times, but must use each edge exactly once.**
>
> **Euler formulated the relevant information as a graph with four nodes (denoting land masses) and seven edges (denoting bridges), as shown here.**
>
> <img src="assets/hw6-konigsberg.png" alt="Konigsberg graph: Northern bank, Small island, Big island, Southern bank; each bank has 1 edge to the small island and 2 to the big island, 1 edge joins the islands" style="zoom:30%;" />
>
> **Notice an unusual feature of this problem: multiple edges between certain pairs of nodes.**
>
> **(a) Show that an undirected graph has an Eulerian tour if and only if all its vertices have even degree. Conclude that there is no Eulerian tour of the Konigsberg bridges.**
>
> The graph must be **connected**, isolated vertices aside: 2 disjoint triangles have all degrees even, yet no tour. Then:
>
> - **tour** $\iff$ **all degrees even**
> - **path** $\iff$ **0 or 2 odd degrees**, the 2 odd ones being its ends
>   - ==**Eulerian path**==: uses each edge exactly once, may end at another vertex
>   - why: add an edge between the 2 odd ones → all even → tour → delete that edge
>
> **Tour $\boldsymbol{\implies}$ even**: each pass through $v$ = 1 edge in + 1 edge out, the start included (first out + last in).
>
> **Even $\boldsymbol{\implies}$ tour**:
>
> 1. **all even → the edges split into cycles**: remove a cycle (one exists: degrees $\ge 2$) → each degree drops by 0 or 2, still even → repeat
> 2. **connected → the cycles splice into one tour**: a cycle $C$ meets the tour so far $C^*$ at $v$ → follow $C^*$ to $v$, go around $C$, finish $C^*$ (**8**-shape)
>
> <img src="assets/csc3001-euler-splice.png" alt="A partial tour C* and a cycle C meeting at v" style="zoom:30%;" />
>
> - Konigsberg: degrees 3, 3, 3, 5 → **no tour** (4 odd: no path either)
>
> ❌ 2024 HW6 student solution: big island degree 3, it is $2 + 2 + 1 = 5$.
>
> **(c) Can you give an analog of part (a) for directed graphs?** *(HW6, DPV 3.26, 2024 HW6)*
>
> **in-degree = out-degree** at every vertex, and every vertex with an edge reaches every other (one SCC): (a)'s proof, as a pass = 1 edge in + 1 edge out, and removing a directed cycle lowers both by 1.

## 2. Breadth-First Search

- **BFS** from $s$ explores in **layers**, $L_{i-1}$ = the frontier:

  $$
  L_0 = \{s\}, \qquad L_i = \Big\{v \notin \bigcup_{j=0}^{i-1} L_j : (u, v) \in E,\ u \in L_{i-1}\Big\}
  $$

  - $v \in L_i$: $\text{level}[v] = i$, $\pi[v]$ = the $u$ whose scan discovers $v$
- Colors: **white** = undiscovered, **gray** = discovered, waiting in the queue, **black** = dequeued, its edges scanned.
- 2 implementations, the same $\text{level}$ and $\pi$:

```python
from collections import deque

def bfs(G, s):                          # queue
    level, parent = {s: 0}, {s: None}   # discovered = has a level
    Q = deque([s])
    while Q:
        u = Q.popleft()                 # FIFO: in discovery order
        for v in G[u]:
            if v not in level:          # white: discover v
                level[v], parent[v] = level[u] + 1, u
                Q.append(v)
    return level, parent

def bfs_frontier(G, s):                 # one layer per round
    level, parent = {s: 0}, {s: None}
    frontier, i = [s], 1                # frontier = L_{i-1}
    while frontier:
        nxt = []                        # builds L_i
        for u in frontier:
            for v in G[u]:
                if v not in level:
                    level[v], parent[v] = i, u
                    nxt.append(v)
        frontier, i = nxt, i + 1
    return level, parent
```

<img src="assets/lec7.0-bfs-run.png" alt="BFS from F, one panel per dequeue, the queue under each panel" style="zoom:30%;" />

BFS from $F$, one panel per dequeue, starting with the initial queue $\{F\}$ (the slide repeats $\{A, C, S\}$): under it the queue $Q$, front first; yellow = discovered, bold arrows = $\pi$, the last panel = the BFS tree.

- ==**$\boldsymbol{\delta(s, v)}$**== = the fewest edges on a path $s \rightsquigarrow v$, not the least weight.
- **$\boldsymbol{\text{level}[v] = \delta(s, v)}$**: by induction, $L_d$ = the nodes at distance $d$.
  - $v$ at distance $d$ → $u$, the node before it on a shortest path, is at $d - 1$, in $L_{d-1}$ → $v$ joins $L_d$ (earlier layers: distances $< d$)

  <img src="assets/g7-bfs-layers.svg" alt="BFS layers L0 to Ld; a shortest path s ... u v, u at distance d-1 and v at distance d" />
- → the $\pi$ edges form the ==**BFS tree**==, a **shortest-path tree**: following $\pi$ from $v$ to $s$ drops one level per edge, $\delta(s, v)$ edges in all.
- **$\boldsymbol{O(n + m)}$**: each vertex enters the queue once, each list is scanned once.

### 2.1 Edge Types

- The $\pi$ edges of a search form its ==**search forest**==, one tree per root.
  - ==**ancestor**== of $u$: a node on the tree path from the root to $u$, $u$ included; $u$ is then its ==**descendant**==
  - undirected: each tree is one ==**connected component**==, a maximal connected vertex set → each new root starts the next component, $O(n + m)$
- An edge $u \to v$ is typed when $u$ scans it:
  1. ==**tree**==: it discovers $v$, $\pi[v] = u$
  2. ==**back**==: $v$ is an ancestor of $u$
  3. ==**forward**==: not a tree edge, $v$ is a descendant of $u$
  4. ==**cross**==: neither, $u$ and $v$ in different branches or trees
- **The type depends on the run**: another root or neighbor order → another forest → other types.
- Undirected: an edge is typed once, from the end that scans it first, so $\{u, \pi[u]\}$ stays a tree edge.
- **BFS, every edge $\boldsymbol{u \to v}$: $\boldsymbol{\text{level}[v] \le \text{level}[u] + 1}$**: by the end of $u$'s scan, $v$ is in a layer $\le \text{level}[u] + 1$.
  - → **no forward edges**: a descendant other than a child is $\ge 2$ levels below $u$
  - directed: **tree, back, cross**, e.g. an edge into $s$ is a back edge
  - undirected: also $\text{level}[u] \le \text{level}[v] + 1$ → **no back edges** either, as an ancestor other than $\pi[u]$ is $\ge 2$ levels above $u$ → **tree, cross**
- **Cycles**:
  - undirected: a non-tree edge $\{u, v\}$ + the tree paths from $u$, $v$ to their lowest common ancestor = a cycle → **cycle $\boldsymbol{\iff}$ a non-tree edge**
  - directed: a non-tree edge only means $v$ was discovered earlier, e.g. BFS from $s$, $a$ first: the cross edge $b \to c$ closes no cycle

  <img src="assets/g7-bfs-reached-before.svg" alt="BFS from s, a first: tree edges s to a, s to b, a to c; the cross edge b to c closes no cycle" />

> [!NOTE]
>
> **Q. [3 points] There is no edge in an undirected graph that jumps more than one level of any BFS tree of the graph.**
>
> **True or false?** *(BFS/DFS questions reading, slide question)*
>
> ✅: by the end of $u$'s scan, its neighbor $v$ is in a layer $\le \text{level}[u] + 1$, and the same from $v$'s side:
>
> $$
> \text{level}[v] \le \text{level}[u] + 1, \qquad \text{level}[u] \le \text{level}[v] + 1
> $$
>
> <img src="assets/g7-bfs-no-jump.svg" alt="BFS tree s; a, b; c, d: an edge s-d would jump from L0 to L2, impossible" />
>
> → only **tree and cross** edges: no ancestor or descendant other than $\pi[u]$ or a child is within 1 level

> [!NOTE]
>
> **Q. [3 points] For a directed graph, the absence of back edges with respect to a BFS tree implies that the graph is acyclic.**
>
> **True or false?** *(BFS/DFS questions reading, pre-lecture)*
>
> ❌: $E = \{s \to a, s \to b, a \to c, c \to b, b \to a\}$, BFS from $s$:
>
> <img src="assets/g7-bfs-directed-cycle.svg" alt="s to a, s to b, a to c, c to b, b to a: BFS tree and the cycle a, c, b" />
>
> | Node | $s$ | $a$ | $b$ | $c$ |
> |---|---|---|---|---|
> | $\pi$ | | $s$ | $s$ | $a$ |
>
> - $b \to a$: $a$ is $b$'s sibling → **cross**
> - $c \to b$: $b$ is in another branch → **cross**
> - no back edge, yet $a \to c \to b \to a$ is a cycle

> [!NOTE]
>
> **Q. [3 points] BFS takes $\boldsymbol{O(V + E)}$ time irrespective of whether the graph is presented with an adjacency list or with an adjacency matrix.**
>
> **True or false?** *(BFS/DFS questions reading)*
>
> ❌: on a sparse graph, e.g. a path, $m = n - 1$: BFS reaches all $n$ vertices and scans a whole row of $n$ entries for each → $\Theta(n^2)$, not $O(n + m) = O(n)$.

> [!NOTE]
>
> **Q. A bipartite graph is a graph $\boldsymbol{G = (V, E)}$ whose vertices can be partitioned into two sets ($\boldsymbol{V = V_1 \cup V_2}$ and $\boldsymbol{V_1 \cap V_2 = \emptyset}$) such that there are no edges between vertices in the same set (for instance, if $\boldsymbol{u, v \in V_1}$, then there is no edge between $\boldsymbol{u}$ and $\boldsymbol{v}$).**
>
> **(a) Give a linear-time algorithm to determine whether an undirected graph is bipartite.** *(HW6, DPV 3.7, 2024 HW6)*
>
> 1. BFS from each undiscovered vertex, color = level parity
> 2. check every edge: **bipartite $\boldsymbol{\iff}$ no edge inside a color**
>
> - why: an edge inside a color closes an odd cycle (b); none → the 2 colors are the 2 sides
> - $O(n + m)$: the BFS + one check per edge
>
> **(b) There are many other ways to formulate this property. For instance, an undirected graph is bipartite if and only if it can be colored with just two colors. Prove the following formulation: an undirected graph is bipartite if and only if it contains no cycles of odd length.**
>
> **Bipartite $\boldsymbol{\implies}$ no odd cycle**: around a cycle the side switches at every edge → back at the start after an even number.
>
> **No odd cycle $\boldsymbol{\implies}$ bipartite**: color by BFS level parity. An edge $\{u, v\}$ inside a color + the tree paths from $u$, $v$ up to their lowest common ancestor $a$ = a cycle of odd length ($\text{level}[u]$, $\text{level}[v]$ same parity) → impossible:
>
> <img src="assets/g7-bipartite-odd-cycle.svg" alt="Lowest common ancestor a, tree paths to u and v, edge u-v inside a color: an odd cycle" />
>
> $$
> (\text{level}[u] - \text{level}[a]) + (\text{level}[v] - \text{level}[a]) + 1
> $$
>
> **(c) At most how many colors are needed to color in an undirected graph with exactly one odd-length cycle?**
>
> ==3==:
>
> - 2 colors fail on the odd cycle
> - remove one of its edges $\{u, v\}$ → no odd cycle → 2 colors by (b), then give $v$ a 3rd color

## 3. Depth-First Search

- **DFS**: like a maze, go to an undiscovered neighbor until stuck, then **backtrack**.
- Colors: **white** = undiscovered, **gray** = discovered, not finished, **black** = finished.
- One clock: $\text{pre}[v]$ at discovery, $\text{post}[v]$ at finish, CLRS $v.d$, $v.f$.
- 2 implementations of the same search: recursion, or an explicit stack.

### 3.1 Recursion

```python
def dfs(G):
    color = {u: "white" for u in G}
    pre, post, parent, clock = {}, {}, {}, 0

    def dfs_visit(u):
        nonlocal clock
        clock += 1
        pre[u], color[u] = clock, "gray"
        for v in G[u]:      # gray v: back, black v: fwd/cross
            if color[v] == "white":         # tree edge
                parent[v] = u
                dfs_visit(v)
        clock += 1
        post[u], color[u] = clock, "black"

    for u in G:                     # each white root: a tree
        if color[u] == "white":
            dfs_visit(u)
    return pre, post, parent
```

- **Gray = the call stack = the root-to-current path**: deeper adds one, backtracking removes one.
- **$\boldsymbol{O(n + m)}$**: each vertex discovered once, each list scanned once.
- each non-root has one parent → the $\pi$ edges form a **forest**, set by the vertex and neighbor order.

<img src="assets/lec7.3-dfs-run-1.png" alt="DFS run, times 0 to 9" style="zoom:25%;" />

<img src="assets/lec7.3-dfs-run-2.png" alt="DFS run, times 10 to 19" style="zoom:25%;" />

<img src="assets/lec7.3-dfs-run-3.png" alt="DFS run, times 19 to 22" style="zoom:25%;" />

DFS run, one panel per tick (time 20 not drawn): gray = on the current path, black = finished, with its finish time $f$; a node turns black only when all its children are black, then DFS backtracks to its parent.

### 3.2 Stack

- BFS's loop with a **stack**, except that a node is marked when **popped**, not when pushed: the latest pushed node is explored first, LIFO.
- **A node is discovered (gets its pre) when popped**; until then each discovered in-neighbor pushes a copy of it: the latest pusher is the deepest one, and its copy is on top.

```python
def dfs_stack(G, s):
    discovered, parent, order = set(), {s: None}, []
    S = [s]
    while S:
        u = S.pop()                     # LIFO: the latest pushed
        if u in discovered:             # an older copy
            continue
        discovered.add(u)
        order.append(u)                 # = increasing pre
        for v in reversed(G[u]):        # G[u][0] ends on top
            if v not in discovered:
                parent[v] = u           # the latest pusher is the parent
                S.append(v)
    return order, parent
```

- $O(n + m)$: each list is scanned once, at most $m$ pushes.
- `dfs_stack` gives the visit order (pre) and $\pi$ only; post needs the recursion.
- Marking at push, as BFS and the slides' GraphSearch do, is **not** DFS: on a triangle $s, a, b$ it makes $a$, $b$ both children of $s$, though an undirected DFS has no cross edges; on a tree, as in the trace below, both agree.

  <img src="assets/g7-stack-trap.svg" alt="Triangle s, a, b: marking at push gives tree edges s-a, s-b and a cross edge a-b; DFS gives the path s, a, b and the back edge b-s" />

- Trace, edges $0 \to 1, 2$, $1 \to 3, 4, 5$, $2 \to 6$, the stack after each pop, its top on the left:

  <img src="assets/g7-stack-tree.svg" alt="Tree 0 to 1, 2; 1 to 3, 4, 5; 2 to 6" />

| Pop | 0 | 1 | 3 | 4 | 5 | 2 | 6 |
|---|---|---|---|---|---|---|---|
| stack | 1, 2 | 3, 4, 5, 2 | 4, 5, 2 | 5, 2 | 2 | 6 | $\emptyset$ |

### 3.3 Edge Types in DFS

<img src="assets/lec7.3-dfs-edge-types.png" alt="DFS forest with pre/post times, edges typed B, F, C, and the nested intervals" style="zoom:30%;" />

CLRS's run: pre/post in each node, tree edges shaded, B, F, C = back, forward, cross, and the intervals nested like parentheses.

- ==**Interval**== $I(u) = [\text{pre}[u], \text{post}[u]]$: the time $u$ is gray, from its discovery to its finish.
- **Nested or disjoint**, for any $u$, $v$, $u$ discovered first:
  - $v$ discovered while $u$ is gray → $v$'s call runs inside $u$'s → **nested**, $v$ a descendant of $u$:

    $$
    I(v) \subset I(u)
    $$

  - $v$ discovered after $u$ finished → **disjoint**: $I(u)$, then $I(v)$
- **When $u$ scans $u \to v$, $v$'s color tells the type**, as gray = on the current path = an ancestor of $u$:
  1. white → **tree**: $I(v) \subset I(u)$
  2. gray → **back**: $I(u) \subset I(v)$
  3. black, discovered after $u$ → **forward**: $I(v) \subset I(u)$, $v$ found and finished inside $u$'s call
  4. black, discovered before $u$ → **cross**: $I(v)$ ended before $I(u)$ began
- **$\boldsymbol{\text{post}[u] > \text{post}[v]}$ on every edge except back edges**: $v$ finishes inside $u$'s call (tree, forward) or before it starts (cross), while a back edge's $v$ is gray and finishes after $u$.

> [!NOTE]
>
> **Q. Edges $\boldsymbol{A \to B}$, $\boldsymbol{B \to C}$, $\boldsymbol{C \to A}$, $\boldsymbol{A \to C}$, $\boldsymbol{A \to D}$, $\boldsymbol{D \to C}$, $\boldsymbol{D \to E}$, DFS from $\boldsymbol{A}$, neighbors alphabetically: classify $\boldsymbol{C \to A}$, $\boldsymbol{A \to C}$, $\boldsymbol{D \to C}$.** *(pre-lecture)*
>
> <img src="assets/g7-dfs-edge-types-prelec.svg" alt="A to B, B to C, C to A, A to C, A to D, D to C, D to E with pre/post intervals and edge types" />
>
> | Node | $A$ | $B$ | $C$ | $D$ | $E$ |
> |---|---|---|---|---|---|
> | pre | 1 | 2 | 3 | 6 | 7 |
> | post | 10 | 5 | 4 | 9 | 8 |
>
> - $C \to A$: $A$ gray → **back**
> - $A \to C$: $C$ black, $I(C) = [3, 4] \subset I(A) = [1, 10]$ → **forward**
> - $D \to C$: $C$ black, $I(C) = [3, 4]$ ends before $I(D) = [6, 9]$ → **cross**

> [!NOTE]
>
> **Q. Can we have forward and cross edges if $\boldsymbol{G}$ is undirected?** *(slide question, pre-lecture)*
>
> ❌: only tree and back.
>
> - non-tree $\{u, v\}$, $u$ an ancestor: $v$ scans it first, while $u$ is gray → **back**, never forward
> - cross: $v$ finished before $u$ starts → but $v$ would have found $u$ white along this edge → tree

### 3.4 White-Path Theorem

- **Claim**: $v$ becomes a descendant of $u$ $\iff$ at time $\text{pre}[u]$ a path $u \rightsquigarrow v$ of white nodes exists.

- **⟹**: the tree path $u \rightsquigarrow v$ is discovered after $\text{pre}[u]$ → white at $\text{pre}[u]$.
- **⟸**: suppose not; $t$ = the first node of the white path that is not a descendant, $s$ = the one before it, a descendant
  - $t$ is white at $\text{pre}[u]$ → found after $\text{pre}[u]$; 
  - $s$ scans $(s, t)$ before $\text{post}[s] \le \text{post}[u]$ ($s = u$ possible) → $t$ is found while $u$ is gray → a descendant after all

<img src="assets/g7-white-path.svg" alt="At pre[u] a white path u to v; proof: s below u scans s to t before u finishes" />

> [!NOTE]
>
> **Q. [3 points] The depth of any DFS tree rooted at a vertex is at least as much as the depth of any BFS tree rooted at the same vertex.**
>
> **True or false?** *(BFS/DFS questions reading)*
>
> ✅: a DFS and a BFS started at the same vertex $s$ both hold exactly the nodes reachable from $s$, and a tree path is a path of $G$:
>
> $$
> \text{depth}_{\text{BFS}}(v) = \delta(s, v) \le \text{depth}_{\text{DFS}}(v) \quad \forall v
> $$
>
> → maximum over $v$: the DFS tree is at least as deep as the BFS tree

> [!NOTE]
>
> **Q. [3 points] An undirected graph is said to be *Hamiltonian* if it has a cycle containing all the vertices. Any DFS tree on a Hamiltonian graph must have depth $\boldsymbol{V - 1}$.**
>
> **True or false?** *(BFS/DFS questions reading)*
>
> ❌: cycle $1\text{–}2\text{–}3\text{–}4\text{–}5\text{–}1$ + chord $\{1, 3\}$, DFS from 1, 3 first:
>
> <img src="assets/g7-hamiltonian.svg" alt="Cycle 1-2-3-4-5-1 with chord 1-3; DFS tree from 1, 3 first" />
>
> | Node | 1 | 3 | 2 | 4 | 5 |
> |---|---|---|---|---|---|
> | $\pi$ | | 1 | 3 | 3 | 4 |
>
> → depth 3, at node 5, $< V - 1 = 4$

> [!NOTE]
>
> **Q. A depth-first search of a directed graph always produces the same number of tree edges (i.e. independent of the order in which the vertices are provided and independent of the order of the adjacency lists). Explain:** *(BFS/DFS questions reading)*
>
> ❌: each non-root node has one parent edge, and the trees depend on the order:
>
> $$
> \#\text{tree edges} = n - \#\text{trees}
> $$
>
> - $E = \{u \to v\}$: root $u$ first → 1 tree edge, root $v$ first → 0
>
> <img src="assets/g7-tree-edges.svg" alt="u to v" />

> [!NOTE]
>
> **Q. Both DFS and BFS require $\boldsymbol{\Omega(V)}$ storage for their operation. (That is, for working storage, above and beyond the storage needed to represent the input.) Explain:** *(BFS/DFS questions reading)*
>
> ✅: a mark per vertex, $\Theta(n)$ at least; the queue holds up to $n$ nodes, the recursion up to $n$ calls, the explicit stack up to $m$ copies.

> [!NOTE]
>
> **Q. Give a counterexample to the conjecture that if there is a path from $\boldsymbol{u}$ to $\boldsymbol{v}$ in a directed graph $\boldsymbol{G}$, and if $\boldsymbol{d[u] < d[v]}$ in a depth-first search of $\boldsymbol{G}$, then $\boldsymbol{v}$ is a descendant of $\boldsymbol{u}$ in the depth-first forest produced.**
>
> **Give a counterexample to the conjecture that if there is a path from $\boldsymbol{u}$ to $\boldsymbol{v}$ in a directed graph $\boldsymbol{G}$, then any depth-first search must result in $\boldsymbol{d[v] < f[u]}$.** *(BFS/DFS questions reading)*
>
> $E = \{s \to u, u \to s, s \to v\}$, path $u \to s \to v$, DFS from $s$, $u$ first:
>
> <img src="assets/g7-dfs-conjecture.svg" alt="s to u, u to s, s to v with pre/post intervals" />
>
> | Node | $s$ | $u$ | $v$ |
> |---|---|---|---|
> | pre | 1 | 2 | 4 |
> | post | 6 | 3 | 5 |
>
> - $I(s) = [1, 6]$, $I(u) = [2, 3]$, $I(v) = [4, 5]$: $I(u)$ and $I(v)$ disjoint → $v$ not below $u$
> - 1st: $u$ discovered first ($d[u] = 2 < d[v] = 4$), yet $\pi[v] = s$
> - 2nd: $I(v)$ starts after $I(u)$ ends: $d[v] = 4 > f[u] = 3$
>
> ❌ the reading's table: $I(v) = [2, 3]$ before $I(u) = [4, 5]$, which refutes neither conjecture.

## 4. Cycles and Topological Sort

### 4.1 Cycle Detection

- **Claim: $\boldsymbol{G}$ has a cycle $\boldsymbol{\iff}$ a DFS of $\boldsymbol{G}$ finds a back edge.**

- **Back edge ⟹ cycle**: back edge $u \to v$, $v$ an ancestor → tree path $v \rightsquigarrow u$ + $u \to v$.
- **Cycle ⟹ back edge** (directed): cycle $v_0 \to v_1 \to \dots \to v_k \to v_0$, $v_0$ its first node discovered → the rest is white → all become descendants of $v_0$ (white path) → $v_k$ scans $v_k \to v_0$ while $v_0$ is gray: back.
  - undirected: $v_1$, $v_k$ are not both children of $v_0$: if $v_1$ is one, the white path $v_1 \to \dots \to v_k$ puts $v_k$ below $v_1$ → one of $\{v_0, v_1\}$, $\{v_0, v_k\}$ is non-tree, hence back

<img src="assets/g7-cycle-back-edge.svg" alt="Cycle v0 to vk; v0 found first; the edge vk to v0 is a back edge" />

> [!NOTE]
>
> **Q. A cycle is a path of edges from a node to itself. You are given a directed graph $\boldsymbol{G = (V, E)}$, and a special vertex $\boldsymbol{v}$. Give an algorithm based on BFS that determines in $\boldsymbol{O(V + E)}$ time whether $\boldsymbol{v}$ is part of a cycle.** *(HW6, 2024 HW6)*
>
> **BFS from $\boldsymbol{v}$: $\boldsymbol{v}$ is on a cycle $\boldsymbol{\iff}$ some discovered $\boldsymbol{u}$ has an edge $\boldsymbol{u \to v}$**, as a cycle through $v$ = a path $v \rightsquigarrow u$ + the edge $u \to v$.
>
> <img src="assets/g7-hw6-cycle-through-v.svg" alt="BFS path from v to u, then the edge u to v closes a cycle" />
>
> - $O(n + m)$: the BFS + one check per edge

> [!NOTE]
>
> **Q. Suppose we do a DFS on a directed graph $\boldsymbol{G}$. If we remove all of the back edges found, the resulting graph is now acyclic. Explain:** *(BFS/DFS questions reading)*
>
> ✅: every edge left (tree, forward, cross) goes from a larger post to a smaller one → post drops along every path → no path returns to its start.
>
> $$
> u \to v \text{ tree, forward or cross} \implies \text{post}[u] > \text{post}[v]
> $$

> [!NOTE]
>
> **Q. If a directed graph $\boldsymbol{G}$ is cyclic but can be made acyclic by removing one edge, then a depth-first search in $\boldsymbol{G}$ will encounter exactly one back edge.**
>
> **True or false?** *(BFS/DFS questions reading)*
>
> ❌: $E = \{a \to b, b \to c, b \to a, c \to a\}$, DFS from $a$:
>
> <img src="assets/g7-one-back-edge.svg" alt="a to b, b to c, back edges b to a and c to a" />
>
> | Node | $a$ | $b$ | $c$ |
> |---|---|---|---|
> | pre | 1 | 2 | 3 |
> | post | 6 | 5 | 4 |
>
> - back edges $b \to a$, $c \to a$: $a$ gray
> - removing $a \to b$ alone breaks both cycles

### 4.2 Topological Sort

- ==**DAG**==: a directed graph with no cycle (directed acyclic graph).
- ==**Topological order**==: a linear order of all of $V$ with $u$ before $v$ $\forall (u, v) \in E$, an edge = a precondition.
- **$\boldsymbol{G}$ is a DAG $\boldsymbol{\iff}$ it has one**, found by **any** DFS: list the nodes by **decreasing post**, $O(n + m)$.
  - ⟸: every edge points right → a path only moves right → no cycle
  - prepend each node at its finish: no sort
  - another DFS → maybe another order
- **Claim: DAG $\boldsymbol{\implies \text{post}[u] > \text{post}[v]}$ $\boldsymbol{\forall (u, v) \in E}$**, any DFS.
  - a back edge closes a cycle → a DAG has none
  - every other edge has $\text{post}[u] > \text{post}[v]$: $v$ finishes inside $u$'s call (tree, forward) or before it starts (cross)

- ==**Sink**==: no out-edges; ==**source**==: no in-edges.
- In a topological order the last node is a sink, the first a source; removing either leaves a DAG whose new last (first) node is a sink (source).
  - → a 2nd algorithm: repeatedly output a source and delete it, keeping in-degrees, $O(n + m)$; it gets stuck exactly when a cycle remains

<img src="assets/lec7.3-topological-sort.png" alt="DAG on 1..6 with DFS times and its topological order 1, 4, 2, 3, 5, 6" style="zoom:30%;" />

DFS times on the left, decreasing post on the right: every edge points right.

> [!NOTE]
>
> **Q. DFS on the DAG with edges $\boldsymbol{1 \to 2}$, $\boldsymbol{1 \to 4}$, $\boldsymbol{2 \to 3}$, $\boldsymbol{4 \to 2}$, $\boldsymbol{4 \to 5}$, $\boldsymbol{4 \to 6}$, $\boldsymbol{5 \to 6}$ gives (pre, post) $\boldsymbol{1\,(1, 12)}$, $\boldsymbol{4\,(2, 11)}$, $\boldsymbol{5\,(3, 6)}$, $\boldsymbol{6\,(4, 5)}$, $\boldsymbol{2\,(7, 10)}$, $\boldsymbol{3\,(8, 9)}$ and the order $\boldsymbol{1, 4, 2, 3, 5, 6}$. In what sequence did this DFS visit the nodes?** *(slide question)*
>
> <img src="assets/g7-dag-dfs-times.svg" alt="DAG 1 to 4, 1 to 2, 2 to 3, 4 to 2, 4 to 5, 4 to 6, 5 to 6 with (pre, post): 1 (1, 12), 4 (2, 11), 5 (3, 6), 6 (4, 5), 2 (7, 10), 3 (8, 9)" />
>
> ==1, 4, 5, 6, 2, 3==, by increasing pre:
>
> | Node | 1 | 4 | 5 | 6 | 2 | 3 |
> |---|---|---|---|---|---|---|
> | pre | 1 | 2 | 3 | 4 | 7 | 8 |
> | post | 12 | 11 | 6 | 5 | 10 | 9 |
>
> - the order $1, 4, 2, 3, 5, 6$ alone does not fix it: the run $1, 4, 6, 5, 2, 3$ gives it too; the pre times do

> [!NOTE]
>
> **Q. Suppose a CS curriculum consists of $\boldsymbol{n}$ courses, all of them mandatory. The prerequisite graph $\boldsymbol{G}$ has a node for each course, and an edge from course $\boldsymbol{v}$ to course $\boldsymbol{w}$ if and only if $\boldsymbol{v}$ is a prerequisite for $\boldsymbol{w}$. Find an algorithm that works directly with this graph representation, and computes the minimum number of semesters necessary to complete the curriculum (assume that a student can take any number of courses in one semester). The running time of your algorithm should be linear.**
>
> **Assume that you are also given the 'reverse' edges: for each course $\boldsymbol{v}$, the courses $\boldsymbol{w}$ that are its prerequisites.** *(HW6, DPV 3.16, 2024 HW6)*
>
> **Answer = the most courses on one prerequisite chain** ($G$ is a DAG: no circular prerequisites): in topological order (decreasing post), with the reverse edges:
>
> $$
> \text{sem}[v] = 1 + \max_{(w, v) \in E} \text{sem}[w], \quad \max_{\emptyset} = 0, \qquad \text{answer } \max_{v \in V} \text{sem}[v]
> $$
>
> - a chain of $k$ courses needs $k$ semesters, one after another
> - taking each $v$ in semester $\text{sem}[v]$ works: every prerequisite $w$ has $\text{sem}[w] < \text{sem}[v]$
> - $O(n + m)$: the DFS + each reverse list once

## 5. Strongly Connected Components

- ==**SCC**==: a **maximal** $C \subseteq V$ with $u \rightsquigarrow v$ $\forall u, v \in C$, no vertex addable.
  - the SCCs partition $V$
- ==**$\boldsymbol{G^{SCC}}$**==: one node per SCC, an edge $C \to C'$ if some edge of $G$ goes from $C$ to $C'$.
  - **a DAG**, as a cycle through 2 SCCs would merge them
  - ==**source SCC**==: no edge enters it; ==**sink SCC**==: no edge leaves it

<img src="assets/lec7.2-scc-graph.png" alt="Directed graph on A..L, SCCs circled: A, D, BE, CF, GHIJKL" style="zoom:30%;" />

The circled SCCs collapse to $G^{SCC}$: $A \to BE$, $BE \to D$, $BE \to CF$, $BE \to GHIJKL$, $CF \to GHIJKL$, topological order $A < BE < D < CF < GHIJKL$.

- **Claim: edge $\boldsymbol{C \to C'}$ between SCCs $\boldsymbol{\implies \text{post}(C) > \text{post}(C')}$**, with $\text{post}(C) = \max_{v \in C} \text{post}[v]$.

<img src="assets/g7-scc-claim.svg" alt="SCCs C and C' with an edge C to C'; case 1 DFS enters C first at x, case 2 enters C' first at y" />

- **Case 1**, DFS enters $C$ first, at $x$: all of $C \cup C'$ white and reachable from $x$ → all finish inside $x$'s call (white path) → $\text{post}(C') < \text{post}[x] = \text{post}(C)$, as $x$ finishes last in $C$ too.
- **Case 2**, DFS enters $C'$ first, at $y$: all of $C'$ finishes inside $y$'s call (white path), and $C'$ cannot reach $C$ (else one SCC) → $C$ is still white when $y$ finishes → $\text{post}(C) > \text{post}[y] = \text{post}(C')$.

- **Corollary: ==the largest post lies in a source SCC==**: an edge into its SCC would come from an SCC with an even larger post (claim).
  - also among the SCCs left after removals: the claim still holds for the edges left
- DFS from a **sink** SCC visits exactly it → its nodes turn black, as if taken out → repeat
- ==**$\boldsymbol{G^T}$**==: $G$ with every edge reversed → same SCCs, as every path reverses too, and a source SCC of $G^T$ = a sink SCC of $G$
- **Kosaraju**, 2 DFS, either order:
  - $O(n + m)$: build $G^T$ in one pass over the lists, then 2 DFS
  - roots by decreasing post: prepend each node at its finish, no sort

| 1st DFS, for post | 2nd DFS, roots by decreasing post | Its trees |
|---|---|---|
| $G^T$ | $G$ | the SCCs, sinks of $G$ first |
| $G$ | $G^T$ | the SCCs, sources of $G$ first: a topological order of $G^{SCC}$ |

<img src="assets/lec7.2-kosaraju-run.png" alt="Kosaraju on the A..L graph: DFS on the reverse graph for post values, then DFS on G from the highest post" style="zoom:25%;" />

Kosaraju on the $A..L$ graph: step 1, DFS on $G^T$ for post values; step 2, DFS on $G$, each new root = the highest post left → each tree is one circled SCC, sinks first.

> [!NOTE]
>
> **Q. Graph $\boldsymbol{G}$, edges $\boldsymbol{A \to D}$, $\boldsymbol{B \to E}$, $\boldsymbol{C \to F}$, $\boldsymbol{D \to G}$, $\boldsymbol{E \to H}$, $\boldsymbol{E \to I}$, $\boldsymbol{F \to I}$, $\boldsymbol{G \to A}$, $\boldsymbol{G \to B}$, $\boldsymbol{G \to C}$, $\boldsymbol{H \to B}$, $\boldsymbol{I \to C}$; DFS visits out-neighbors alphabetically, and its clock starts at 1. Two nodes "reach each other" if there is a path from the first to the second and a path from the second to the first.** *(pre-lecture)*
>
> <img src="assets/g7-scc-prelec.svg" alt="Triangles A-D-G, B-E-H, C-F-I; edges G to B, E to I, G to C" />
>
> **(a) Put two nodes in the same group if they reach each other. What groups do you get?**
>
> - $A \to D \to G \to A$ is a cycle → $A$, $D$, $G$ reach each other; likewise $B \to E \to H \to B$ and $C \to F \to I \to C$
> - the only edges between the triangles are $G \to B$, $G \to C$, $E \to I$, and none leads back
>
> → $S_1 = \{A, D, G\}$, $S_2 = \{B, E, H\}$, $S_3 = \{C, F, I\}$
>
> **(b) Name the SCCs $\boldsymbol{S_1 = \{A, D, G\}}$, $\boldsymbol{S_2 = \{B, E, H\}}$, $\boldsymbol{S_3 = \{C, F, I\}}$. Make a new graph whose nodes are $\boldsymbol{S_1, S_2, S_3}$, with an edge from one SCC to another if some edge of $\boldsymbol{G}$ goes from a node in the first to a node in the second. Which edges does the new graph have?**
>
> <img src="assets/g7-scc-collapsed.svg" alt="Collapsed graph: S1 to S2, S2 to S3, S1 to S3" />
>
> $S_1 \to S_2$ from $G \to B$, $S_2 \to S_3$ from $E \to I$, $S_1 \to S_3$ from $G \to C$: $S_1$ is the top, $S_3$ the bottom.
>
> **Call this new graph the collapsed graph, and an SCC "bottom" if no edge leaves it. Our algorithm needs a node in a bottom SCC: a DFS from it visits exactly that SCC.**
>
> **(c) Run DFS on $\boldsymbol{G}$ starting at $\boldsymbol{A}$. Fill in $\boldsymbol{d}$ and $\boldsymbol{f}$ for all nine nodes.**
>
> <img src="assets/g7-scc-dfs-g.svg" alt="DFS on G from A: tree edges A-D, D-G, G-B, B-E, E-H, E-I, I-C, C-F with their intervals; back edges G-A, H-B, F-I; cross edge G-C" />
>
> 1. $A$, $D$, $G$ discovered at 1, 2, 3; $G \to A$: $A$ gray, back
> 2. $G \to B$: $B$, $E$, $H$ at 4, 5, 6; $H \to B$: $B$ gray → $H$ finishes at 7
> 3. $E \to I$: $I$, $C$, $F$ at 8, 9, 10; $F \to I$: $I$ gray → $F$, $C$, $I$ finish at 11, 12, 13
> 4. $E$, $B$ finish at 14, 15; $G \to C$: $C$ black, cross → $G$, $D$, $A$ finish at 16, 17, 18
>
> | Node | A | D | G | B | E | H | I | C | F |
> |---|---|---|---|---|---|---|---|---|---|
> | $d = \text{pre}$ | 1 | 2 | 3 | 4 | 5 | 6 | 8 | 9 | 10 |
> | $f = \text{post}$ | 18 | 17 | 16 | 15 | 14 | 7 | 13 | 12 | 11 |
>
> **(d) Which node has the largest $\boldsymbol{f}$, and in which SCC does it lie? Is that SCC at the top (a source) or at the bottom of the collapsed graph?**
>
> **A**, $f = 18$, in $S_1$: the **top**.
>
> - why: an edge $C \to C'$ between SCCs gives $\text{post}(C) > \text{post}(C')$ → the SCC of the largest post has no edge entering it
>
> **(e) In the same run, which node has the smallest $\boldsymbol{f}$? Does it lie in the bottom SCC $\boldsymbol{S_3}$?**
>
> **H**, $f = 7$, in $S_2$: ❌, not the bottom.
>
> - why: $H$ finishes first only because its one out-edge leads to the gray $B$, and the DFS entered $S_2$ before $S_3$ → the smallest post can lie in any SCC
>
> **(f) All we are given is the list of edges, no picture. The finishing times seem to point to the top SCC, but our algorithm needs a node in a bottom SCC. Could we use this somehow to find a node in a bottom SCC?**
>
> ✅: run the DFS on $G^T$, every edge reversed:
>
> - same SCCs, but its collapsed graph is reversed → $S_3$ is the top of $G^T$
> - → the largest post of $G^T$ lies in $S_3$, the bottom of $G$: here $C$, post 18
>
> <img src="assets/g7-scc-dfs-gt.svg" alt="DFS on G transposed, roots alphabetical: intervals A [1,6], G [2,5], D [3,4], B [7,12], H [8,11], E [9,10], C [13,18], I [14,17], F [15,16]; C has the largest post" />
>
> Then **Kosaraju**: DFS on $G$, roots by decreasing post of $G^T$:
>
> <img src="assets/g7-scc-kosaraju.svg" alt="DFS on G from C finds S3, then from B finds S2, then from A finds S1" />
>
> 1. from $C$ (18): visits exactly $S_3$, the bottom → 1st SCC
> 2. next unvisited by post, $B$ (12): visits $S_2$; its edge $E \to I$ leads into the finished $S_3$ → 2nd SCC
> 3. then $A$ (6): $S_1$ → 3rd SCC

> [!NOTE]
>
> **Q. We are given a directed graph $\boldsymbol{G = (V, E)}$. We like to find out in time $\boldsymbol{O(\lvert V \rvert + \lvert E \rvert)}$ if there is a vertex $\boldsymbol{v \in V}$ that has the property that starting from $\boldsymbol{v}$ we can reach all the other vertices in $\boldsymbol{V}$.** *(HW6, 2024 HW6)*
>
> 1. DFS$(G)$: $r$ = the vertex of largest post
> 2. BFS from $r$: reaches all $n$ → $r$ works, else no vertex does
>
> <img src="assets/g7-hw6-reach-all.svg" alt="The SCC C_v holding v and r is the only source SCC and reaches all other SCCs" />
>
> - why: $v$ reaches all → its SCC $C_v$ reaches every SCC → $C_v$ is the only source SCC → $r$, in a source SCC, is in $C_v$ → $r$ reaches $v$, hence all
>
> - $O(n + m)$: one DFS and one BFS
>
> ❌ 2024 HW6 student solution: it accepts any source SCC, but every DAG has a source: it must be the only one.

> [!NOTE]
>
> **Q. In the 2SAT problem, you are given a set of clauses, where each clause is the disjunction (OR) of two literals (a literal is a Boolean variable or the negation of a Boolean variable). You are looking for a way to assign a value `true` or `false` to each of the variables so that *all* clauses are satisfied – that is, there is at least one true literal in each clause. For example, here's an instance of 2SAT:**
>
> $$
> (x_1 \vee \bar x_2) \wedge (\bar x_1 \vee \bar x_3) \wedge (x_1 \vee x_2) \wedge (\bar x_3 \vee x_4) \wedge (\bar x_1 \vee x_4)
> $$
>
> **This instance has a satisfying assignment: set $\boldsymbol{x_1}$, $\boldsymbol{x_2}$, $\boldsymbol{x_3}$, and $\boldsymbol{x_4}$ to `true`, `false`, `false`, and `true`, respectively.** *(HW6, DPV 3.28, 2024 HW6)*
>
> **(a) Are there other satisfying truth assignments of this 2SAT formula? If so, find them all.**
>
> ✅, one: `true`, `true`, `false`, `true`.
>
> - $(x_1 \vee \bar x_2)$, $(x_1 \vee x_2)$: one of $\bar x_2$, $x_2$ is false → $x_1$ true
> - then $(\bar x_1 \vee \bar x_3)$, $(\bar x_1 \vee x_4)$ → $x_3$ false, $x_4$ true → $(\bar x_3 \vee x_4)$ holds, $x_2$ free
>
> **(b) Give an instance of 2SAT with four variables, and with no satisfying assignment.**
>
> $$
> (x_1 \vee x_2) \wedge (\bar x_1 \vee x_2) \wedge (x_1 \vee \bar x_2) \wedge (\bar x_1 \vee \bar x_2) \wedge (x_3 \vee x_4)
> $$
>
> - each $(x_1, x_2)$ fails one of the first 4 clauses
>
> ❌ 2024 HW6 student instance: satisfiable, by $x_2 = x_3 =$ `true`.
>
> **The purpose of this problem is to lead you to a way of solving 2SAT efficiently by reducing it to the problem of finding the strongly connected components of a directed graph. Given an instance $\boldsymbol{I}$ of 2SAT with $\boldsymbol{n}$ variables and $\boldsymbol{m}$ clauses, construct a directed graph $\boldsymbol{G_I = (V, E)}$ as follows.**
>
> - **$\boldsymbol{G_I}$ has $\boldsymbol{2n}$ nodes, one for each variable and its negation.**
> - **$\boldsymbol{G_I}$ has $\boldsymbol{2m}$ edges: for each clause $\boldsymbol{(\alpha \vee \beta)}$ of $\boldsymbol{I}$ (where $\boldsymbol{\alpha, \beta}$ are literals), $\boldsymbol{G_I}$ has an edge from the negation of $\boldsymbol{\alpha}$ to $\boldsymbol{\beta}$, and one from the negation of $\boldsymbol{\beta}$ to $\boldsymbol{\alpha}$.**
>
> **Note that the clause $\boldsymbol{(\alpha \vee \beta)}$ is equivalent to either of the implications $\boldsymbol{\bar\alpha \Rightarrow \beta}$ or $\boldsymbol{\bar\beta \Rightarrow \alpha}$. In this sense, $\boldsymbol{G_I}$ records all implications in $\boldsymbol{I}$.**
>
> **(c) Carry out this construction for the instance of 2SAT given above, and for the instance you constructed in (b).**
>
> - given (10 edges): $x_1 \to \{\bar x_3, x_4\}$, $\bar x_1 \to \{x_2, \bar x_2\}$, $x_2 \to x_1$, $\bar x_2 \to x_1$, $x_3 \to \{\bar x_1, x_4\}$, $\bar x_4 \to \{\bar x_1, \bar x_3\}$
>
>   <img src="assets/g7-2sat-gi.svg" alt="G_I of the given instance" />
>
> - (b) (10 edges): $x_1 \to \{x_2, \bar x_2\}$, $\bar x_1 \to \{x_2, \bar x_2\}$, $x_2 \to \{x_1, \bar x_1\}$, $\bar x_2 \to \{x_1, \bar x_1\}$, $\bar x_3 \to x_4$, $\bar x_4 \to x_3$
>
>   <img src="assets/g7-2sat-gi-b.svg" alt="G_I of the (b) instance: x1, x2 and their negations form a 4-cycle of two-way edges; not x3 to x4, not x4 to x3" />
>
> **(d) Show that if $\boldsymbol{G_I}$ has a strongly connected component containing both $\boldsymbol{x}$ and $\boldsymbol{\bar x}$ for some variable $\boldsymbol{x}$, then $\boldsymbol{I}$ has no satisfying assignment.**
>
> An edge $a \to b$ comes from the clause $(\bar a \vee b)$: $a$ true forces $b$ true, and along a path the forcing chains.
>
> - $x \rightsquigarrow \bar x$: $x$ = `true` forces $\bar x$ = `true`, i.e. $x$ = `false` → `true` fails
> - $\bar x \rightsquigarrow x$: $x$ = `false` makes $\bar x$ true, which forces $x$ = `true` → `false` fails
>
> → $x$ and $\bar x$ in one SCC = both paths → no value of $x$ works
>
> **(e) Now show the converse of (d): namely, that if none of $\boldsymbol{G_I}$'s strongly connected components contain both a literal and its negation, then the instance $\boldsymbol{I}$ must be satisfiable. (*Hint:* Assign values to the variables as follows: repeatedly pick a sink strongly connected component of $\boldsymbol{G_I}$. Assign value `true` to all literals in the sink, assign `false` to their negations, and delete all of these. Show that this ends up discovering a satisfying assignment.)**
>
> **Mirror**: a clause gives 2 edges, each the other reversed with both ends negated → for every SCC $S$, its mirror $\bar S = \{\bar a : a \in S\}$ is an SCC too, and $S$ is a sink $\iff$ $\bar S$ is a source.
>
> <img src="assets/g7-2sat-mirror.svg" alt="Clause (alpha or beta) gives the edges not-alpha to beta and not-beta to alpha" />
>
> **The hint**: pick a sink $S$ → its literals true, $\bar S$'s false → delete both, the rest stays mirrored → repeat. ($\bar S \ne S$: no SCC holds $x$ and $\bar x$.)
>
> - **every edge from a true literal ends at a true literal**: when $a$ is made true, its SCC is a sink → an edge $a \to b$ stays inside it ($b$ made true now) or leads to a deleted sink ($b$ true)
>   - it cannot lead to a deleted mirror: that mirror was a source when deleted, while $a$ was still there
> - a false clause $(\alpha \vee \beta)$ would give the edge $\bar\alpha \to \beta$ from a true literal to a false one: impossible
>
> **(f) Conclude that there is a linear-time algorithm for solving 2SAT.**
>
> 1. build $G_I$: $2n$ nodes, $2m$ edges
> 2. its SCCs by Kosaraju, 1st DFS on $G_I^T$, 2nd on $G_I$
> 3. some $x$, $\bar x$ in one SCC → unsatisfiable (d)
> 4. else (e): this Kosaraju lists the SCCs sinks of $G_I$ first → take them in that order, making each SCC not yet assigned true and its mirror false
>
> - $O(n + m)$: every step is linear in $2n + 2m$
