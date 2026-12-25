# Exercises: HW5's Amortized Analysis, HW6–HW8, the 2021 Midterm's Problem 7, and Related Courses

Questions and answers as in the lecture notes, in the order of each paper.

## HW5 (2024 HW5): Amortized Analysis

> [!NOTE]
>
> **Q. Amortized analysis.** *(HW5, 2024 HW5)*
>
> **(a) For the case table doubling and halving, using the charging method (i.e., define the amortized cost by assigning appropriate additional cost to past operations) prove that the amortized cost both of insertions and deletions is $\boldsymbol{O(1)}$. Table doubling occurs when the number of stored elements $\boldsymbol{n}$ becomes $\boldsymbol{n = m}$, in which case $\boldsymbol{m \to 2n}$ with cost $\boldsymbol{\Theta(m)}$. Table halving occurs when the table becomes $\boldsymbol{\frac{1}{4}}$ full, i.e., $\boldsymbol{n = \frac{m}{4}}$, in which case $\boldsymbol{m \to 2n}$, incurring cost $\boldsymbol{\Theta(m)}$. Hint: the case of insertions is proved in the slides. Use the same idea to prove the case of deletions.**
>
> - **after every resize the table is half full**: a doubling at $n = m$ builds $2m$ slots, a halving at $n = \frac{m}{4}$ builds $\frac{m}{2}$ slots
> - let $m$ = the size the last resize built, so $n = \frac{m}{2}$ right after it:
>   - the next doubling (at $n = m$) needs $\ge \frac{m}{2}$ inserts since then
>   - the next halving (at $n = \frac{m}{4}$) needs $\ge \frac{m}{4}$ deletes since then
> - start, an empty 1-slot table: the 1st doubling (at $n = 1$) costs $2c$, charged to its 1 insert
> - **charge** each resize to those operations, each charged at most once (by the next resize), with a resize costing $c$ per new slot:
>
> $$
> \text{doubling: } \frac{2cm}{\frac{m}{2}} = 4c \qquad \text{halving: } \frac{\frac{cm}{2}}{\frac{m}{4}} = 2c
> $$
>
> - → insert **$\boldsymbol{\le c_0 + 4c}$**, delete **$\boldsymbol{\le c_0 + 2c}$**: both $O(1)$ amortized
>
> **(b) For the case of $\boldsymbol{2-3}$ trees use the charging method to prove that we can use amortized costs of $\boldsymbol{O(\log(n))}$ for insertion and $\boldsymbol{\emptyset}$ for deletions, where $\boldsymbol{n}$ is the size of the set of keys in the tree at the time of the insertion.**
>
> - an insert from $n - 1$ to $n$ keys, or a delete from $n$ to $n - 1$: one root-to-leaf path in a tree of $\le n$ keys, $\le c_2 \log n$
> - **rule**: a delete from size $n$ to $n - 1$ charges **the latest insert from $\boldsymbol{n - 1}$ to $\boldsymbol{n}$**
> - **each insert is charged at most once**: after a delete from $n$ charges it, the size is $n - 1$; a later delete from $n$ needs a newer insert from $n - 1$ to $n$, which is then the latest
> - an insert from $n - 1$ to $n$ is charged by at most one delete, from the **same size $\boldsymbol{n}$**; a delete charges its whole cost:
>
> $$
> \begin{aligned}
> a_{\text{insert}} &\le c_2 \log n + c_2 \log n = 2c_2 \log n && (\text{own path} + \text{one delete})\\
> a_{\text{delete}} &= c(t) - c(t) = 0 && (\text{whole cost charged})
> \end{aligned}
> $$
>
> - → insert **$\boldsymbol{O(\log n)}$**, delete **$\boldsymbol{\emptyset}$**
>
> ❌ charging the same key's insert: insert $x$ at size 1, $N - 1$ more keys, delete $x$ → $\Theta(\log N)$ on an insert priced for size 1, a constant
>
> ❌ 2024 student solution, charging the latest insert of all: $N$ inserts, $N$ deletes → it is charged $N$ times

## HW6 (2024 HW6)

### Problem 1

> [!NOTE]
>
> **Q. A cycle is a path of edges from a node to itself. You are given a directed graph $\boldsymbol{G = (V, E)}$, and a special vertex $\boldsymbol{v}$. Give an algorithm based on BFS that determines in $\boldsymbol{O(V + E)}$ time whether $\boldsymbol{v}$ is part of a cycle.** *(HW6, 2024 HW6)*
>
> **BFS from $\boldsymbol{v}$: $\boldsymbol{v}$ is on a cycle $\boldsymbol{\iff}$ some discovered $\boldsymbol{u}$ has an edge $\boldsymbol{u \to v}$**, as a cycle through $v$ = a path $v \rightsquigarrow u$ + the edge $u \to v$.
>
> <img src="../lec/assets/g7-hw6-cycle-through-v.svg" alt="BFS path from v to u, then the edge u to v closes a cycle" />
>
> - $O(n + m)$: the BFS + one check per edge

### Problem 2

> [!NOTE]
>
> **Q. We are given a directed graph $\boldsymbol{G = (V, E)}$. We like to find out in time $\boldsymbol{O(\lvert V \rvert + \lvert E \rvert)}$ if there is a vertex $\boldsymbol{v \in V}$ that has the property that starting from $\boldsymbol{v}$ we can reach all the other vertices in $\boldsymbol{V}$.** *(HW6, 2024 HW6)*
>
> 1. DFS$(G)$: $r$ = the vertex of largest post
> 2. BFS from $r$: reaches all $n$ → $r$ works, else no vertex does
>
> <img src="../lec/assets/g7-hw6-reach-all.svg" alt="The SCC C_v holding v and r is the only source SCC and reaches all other SCCs" />
>
> - why: $v$ reaches all → its SCC $C_v$ reaches every SCC → $C_v$ is the only source SCC → $r$, in a source SCC, is in $C_v$ → $r$ reaches $v$, hence all
>
> - $O(n + m)$: one DFS and one BFS
>
> ❌ 2024 HW6 student solution: it accepts any source SCC, but every DAG has a source: it must be the only one.

### Problem 3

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
> <img src="../lec/assets/g7-bipartite-odd-cycle.svg" alt="Lowest common ancestor a, tree paths to u and v, edge u-v inside a color: an odd cycle" />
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

### Problem 4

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

### Problem 5

> [!NOTE]
>
> **Q. An Eulerian tour in an undirected graph is a cycle that is allowed to pass through each vertex multiple times, but must use each edge exactly once.**
>
> **Euler formulated the relevant information as a graph with four nodes (denoting land masses) and seven edges (denoting bridges), as shown here.**
>
> <img src="../lec/assets/hw6-konigsberg.png" alt="Konigsberg graph: Northern bank, Small island, Big island, Southern bank; each bank has 1 edge to the small island and 2 to the big island, 1 edge joins the islands" style="zoom:30%;" />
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
> <img src="../lec/assets/csc3001-euler-splice.png" alt="A partial tour C* and a cycle C meeting at v" style="zoom:30%;" />
>
> - Konigsberg: degrees 3, 3, 3, 5 → **no tour** (4 odd: no path either)
>
> ❌ 2024 HW6 student solution: big island degree 3, it is $2 + 2 + 1 = 5$.
>
> **(c) Can you give an analog of part (a) for directed graphs?** *(HW6, DPV 3.26, 2024 HW6)*
>
> **in-degree = out-degree** at every vertex, and every vertex with an edge reaches every other (one SCC): (a)'s proof, as a pass = 1 edge in + 1 edge out, and removing a directed cycle lowers both by 1.

### Problem 6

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
>   <img src="../lec/assets/g7-2sat-gi.svg" alt="G_I of the given instance" />
>
> - (b) (10 edges): $x_1 \to \{x_2, \bar x_2\}$, $\bar x_1 \to \{x_2, \bar x_2\}$, $x_2 \to \{x_1, \bar x_1\}$, $\bar x_2 \to \{x_1, \bar x_1\}$, $\bar x_3 \to x_4$, $\bar x_4 \to x_3$
>
>   <img src="../lec/assets/g7-2sat-gi-b.svg" alt="G_I of the (b) instance: x1, x2 and their negations form a 4-cycle of two-way edges; not x3 to x4, not x4 to x3" />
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
> <img src="../lec/assets/g7-2sat-mirror.svg" alt="Clause (alpha or beta) gives the edges not-alpha to beta and not-beta to alpha" />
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

## HW7 (2024 HW7)

### Problem 1

> [!NOTE]
>
> **Q. Consider the following directed graph with negative edges: $\boldsymbol{V = \{A, B, C, D\}}$, $\boldsymbol{w_{AB} = 5}$, $\boldsymbol{w_{AC} = 3}$, $\boldsymbol{w_{AD} = 2}$, $\boldsymbol{w_{BC} = -10}$, $\boldsymbol{w_{CD} = -2}$, starting node $\boldsymbol{= A}$. Show the resulting iteration table (one row per iteration $\boldsymbol{0, 1, 2, \dots}$), with the value of the shortest distance for each node and the set of nodes in $\boldsymbol{Q}$. What is the problem and why it happens?** *(HW7, 2024 HW7)*
>
> <img src="../lec/assets/hw7-p1-graph.png" alt="A to B 5, A to C 3, A to D 2, B to C -10, C to D -2" style="zoom:30%;" />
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

### Problem 2

> [!NOTE]
>
> **Q. In the following modified Dijkstra's algorithm each vertex $\boldsymbol{v}$ will be pushed back to the priority queue $\boldsymbol{Q}$ each time it is successfully relaxed, i.e., $\boldsymbol{v.d > u.d + w(u, v)}$, unless we are certain that it was there already, i.e., $\boldsymbol{v.d = \infty}$. This guarantees that each time a vertex $\boldsymbol{v}$ is found to have a shorter path than before, the algorithm will re-examine the shortest paths through its neighbours (this will happen when $\boldsymbol{v}$ will be eventually enter $\boldsymbol{S}$ and this can happen even if it was in $\boldsymbol{S}$ previously). One can check that this algorithm can solve the single-source shortest path in a graph with negative weighted edges as long as there are no negative cycles.**
>
> **Use the modified Dijkstra's algorithm to answer the following questions: In this scenario, traversal order refers to the order of nodes extracted by EXTRACT-MIN(Q).**
>
> <img src="../lec/assets/hw7-graph.png" alt="Directed graph A to G: A-B 4, A-C 17, B-D 4, C-D -13, D-E 2, D-F 8, E-G 2, F-G -6" style="zoom:30%;" />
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

### Problem 3

> [!NOTE]
>
> **Q. Use Bellman-Ford algorithm to answer the following questions for the following graph.**
>
> <img src="../lec/assets/hw7-graph.png" alt="Directed graph A to G: A-B 4, A-C 17, B-D 4, C-D -13, D-E 2, D-F 8, E-G 2, F-G -6" style="zoom:30%;" />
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

### Problem 4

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

### Problem 5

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

### Problem 6

> [!NOTE]
>
> **Q. You are given a directed graph with (possibly negative) weighted edges, in which the shortest path between any two vertices is guaranteed to have at most $\boldsymbol{k}$ edges. Give an algorithm that finds the shortest path between two vertices $\boldsymbol{u}$ and $\boldsymbol{v}$ in $\boldsymbol{O(k\lvert E \rvert)}$ time.** *(HW7, 2024 HW7, DPV 4.10)*
>
> - Bellman–Ford from $u$, **$\boldsymbol{k}$ rounds**: every shortest path has $\le k$ edges, so $d = \delta$ after round $k$, and $\pi$ gives the path
> - $\Theta(n + km) = O(k\lvert E \rvert)$, as $n \le 2m$ when every node lies on an edge

### Problem 7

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

### Problem 8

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

## HW8 (2024 HW8)

### Problem 1

> [!NOTE]
>
> **Q. Let $\boldsymbol{G = (V, E)}$ be an undirected graph and assume that all its edge weights are distinct. Prove that $\boldsymbol{G}$ has a unique minimum spanning tree.** *(HW8, 2024 HW8, DPV 5.6)*
>
> Suppose 2 MSTs $T_1 \ne T_2$, and let $e$ be the lightest edge in one but not the other, say $e \in T_1 - T_2$:
>
> - $T_2 + e$ has a cycle, with an edge $f \notin T_1$ ($T_1$ has no cycle) → $f \in T_2 - T_1$ → $w(f) > w(e)$ (distinct, $e$ the lightest difference)
> - → $T_2 + e - f$ is a spanning tree lighter than $T_2$: impossible
>
> ❌ 2024 HW8's student proof takes any $e_1 \in T_1 - T_2$ and any $e_2 \in T_2 - T_1$ with $w(e_1) < w(e_2)$, and swaps them in $T_2$: the cycle of $T_2 + e_1$ need not hold $e_2$.

### Problem 2

> [!NOTE]
>
> **Q. You are given a weighted graph $\boldsymbol{G = (V, E)}$ where all edge weights are positive and distinct, and a starting node $\boldsymbol{s}$. Bob claims that it is possible for a tree of shortest paths from $\boldsymbol{s}$ and a minimum spanning tree in $\boldsymbol{G}$ not to share any edges. If it is true, give an example. If not, give a proof.** *(HW8, 2024 HW8, DPV 5.8)*
>
> ❌: $e = \{s, v\}$, the lightest edge at $s$, is in both.
>
> <img src="../lec/assets/g91-dpv58.svg" alt="The lightest edge at s, s-v; any other path to v leaves s by a heavier edge" />
>
> - MST: the cut $(\{s\}, V \setminus \{s\})$ is crossed exactly by the edges at $s$ → $e$ its unique lightest → in every MST
> - SPT: any other path to $v$ leaves $s$ by a heavier edge, then adds more ($w > 0$) → the edge $sv$ alone is the only shortest path to $v$ → in every SPT

### Problem 3

> [!NOTE]
>
> **Q. Suppose the symbols a, b, c, d, e occur with frequencies $\boldsymbol{\frac12, \frac14, \frac18, \frac{1}{16}, \frac{1}{16}}$, respectively.** *(HW8, 2024 HW8, DPV 5.14)*
>
> **(a) What is the Huffman encoding of the alphabet?**
>
> Frequencies $\times 16$:
>
> <img src="../lec/assets/g92-huffman-dpv514.svg" alt="Huffman on d 1, e 1, c 2, b 4, a 8: merges 2, 4, 8, 16; codes a 0, b 10, c 110, d 1110, e 1111; cost 30" />
>
> | # | Merge | Queue after, smallest first | Cost so far |
> |---|---|---|---|
> | 0 | | d 1, e 1, c 2, b 4, a 8 | 0 |
> | 1 | d 1 + e 1 = **de 2** | c 2, de 2, b 4, a 8 | 2 |
> | 2 | c 2 + de 2 = **cde 4** | b 4, cde 4, a 8 | 6 |
> | 3 | b 4 + cde 4 = **bcde 8** | a 8, bcde 8 | 14 |
> | 4 | a 8 + bcde 8 = **all 16** | all 16 | **30** |
>
> → a 0, b 10, c 110, d 1110, e 1111
>
> **(b) If this encoding is applied to a file consisting of 1,000,000 characters with the given frequencies, what is the length of the encoded file in bits?**
>
> $$
> \begin{aligned}
> 10^6 \sum_{i \in \{a, b, c, d, e\}} p_i \ell_i &= 10^6 \Big(\frac12 \cdot 1 + \frac14 \cdot 2 + \frac18 \cdot 3 + \frac{1}{16} \cdot 4 + \frac{1}{16} \cdot 4\Big)\\
> &= 10^6 \cdot \frac{30}{16} = 1{,}875{,}000
> \end{aligned}
> $$
>
> $= 10^6 H(p)$: all $p_i$ are powers of 2, so Huffman meets the bound.

### Problem 4

> [!NOTE]
>
> **Q. Give the state of the disjoint-sets data structure after the following sequence of operations, starting from singleton sets $\boldsymbol{\{1\}, \dots, \{8\}}$. Use path compression. In case of ties, always make the lower numbered root point to the higher numbered one.**
>
> **`union(1, 2)`, `union(3, 4)`, `union(5, 6)`, `union(7, 8)`, `union(1, 4)`, `union(6, 7)`, `union(4, 5)`, `find(1)`** *(HW8, 2024 HW8, DPV 5.11)*
>
> <img src="../lec/assets/g91-dpv511-steps.svg" alt="Union-find forests after each step: singletons; 2, 4, 6, 8 roots of rank 1; 2 under 4; 6 under 8; find(5) compresses 5 to 8, 4 under 8 rank 3; find(1) compresses 1, 2 to 8" />
>
> | Step | Roots, ranks | $\pi[1], \dots, \pi[8]$ after |
> |---|---|---|
> | first 4 unions | ties at 0 → 2, 4, 6, 8 rank 1 | 2 2 4 4 6 6 8 8 |
> | `union(1, 4)` | 2, 4: tie at 1 → 4 rank 2 | 2 4 4 4 6 6 8 8 |
> | `union(6, 7)` | 6, 8: tie at 1 → 8 rank 2 | 2 4 4 4 6 8 8 8 |
> | `union(4, 5)` | find(5) climbs $5 \to 6 \to 8$ and compresses: $\pi[5] = 8$; roots 4, 8: tie at 2 → 8 rank 3 | 2 4 4 8 8 8 8 8 |
> | `find(1)` | root 8, the path $1 \to 2 \to 4 \to 8$ compressed | 8 8 4 8 8 8 8 8 |
>
> → $\text{rank}[2, 4, 6, 8] = 1, 2, 1, 3$.

### Problem 5

> [!NOTE]
>
> **Q. Consider a distribution over $\boldsymbol{n}$ possible outcomes, with probabilities $\boldsymbol{p_1, p_2, \dots, p_n}$.** *(slide question, HW8, 2024 HW8, DPV 5.19)*
>
> **(a) Just for this part of the problem, assume that each $\boldsymbol{p_i}$ is a power of 2 (that is, of the form $\boldsymbol{\frac{1}{2^k}}$). Suppose a long sequence of $\boldsymbol{m}$ samples is drawn from the distribution and that for all $\boldsymbol{1 \le i \le n}$, the $\boldsymbol{i}$-th outcome occurs exactly $\boldsymbol{mp_i}$ times in the sequence. Show that if Huffman encoding is applied to this sequence, the resulting encoding will have length $\boldsymbol{\sum_{i=1}^{n} mp_i \log(\frac{1}{p_i})}$**
>
> - $k_i = \log_2 \frac{1}{p_i}$, $\ell_i$: depth of $i$ in Huffman's tree
> - **Claim: $\boldsymbol{\ell_i = k_i}$** → length $\sum_{i=1}^{n} m p_i k_i$
>
> *Proof.* Induction on $n$; $n = 1$: one leaf at depth $0 = k_1$. For $n \ge 2$, every $p_i < 1$, so $k_i \ge 1$; let $K = \max_{1 \le i \le n} k_i$:
>
> $$
> \begin{aligned}
> & \sum_{i=1}^{n} 2^{K - k_i} = 2^K && \Big(\sum_{i=1}^{n} 2^{-k_i} = 1,\ \times 2^K\Big)\\
> \implies\ & \#\{i : k_i = K\} \text{ even} && (2^K,\ 2^{K - k_i} \text{ for } k_i < K \text{: even})\\
> \implies\ & \ge 2 \text{ outcomes have the smallest } p_i = 2^{-K} && (\text{an even count} \ge 1)\\
> \implies\ & \text{Huffman merges two into } 2^{-(K-1)}\\
> \implies\ & \text{that node at depth } K - 1, \text{ others at } k_i && (\text{induction: } n - 1 \text{ powers of } 2)\\
> \implies\ & \ell_i = k_i\ \forall i && (\text{the two merged at depth } K)
> \end{aligned}
> $$
>
> **(b) Now consider arbitrary distributions – that is, the probabilities $\boldsymbol{p_i}$ are not restricted to powers of 2. The most commonly used measure of the *amount of randomness* in the distribution is the *entropy* $\boldsymbol{\sum_{i=1}^{n} p_i \log(\frac{1}{p_i})}$. For what distribution (over $\boldsymbol{n}$ outcomes) is the entropy the largest possible? The smallest possible?**
>
> Largest **uniform**, smallest **one $\boldsymbol{p_i = 1}$**:
>
> $$
> \begin{aligned}
> H(p) &\ge 0 = H(1, 0, \dots, 0) && (\text{every term} \ge 0)\\
> H(p) &\le \log_2 \sum_{i:\, p_i > 0} p_i \cdot \frac{1}{p_i} && (\text{Jensen: } \log_2 \text{ concave})\\
> &= \log_2 \lvert \{i : p_i > 0\} \rvert \le \log_2 n\\
> &= \sum_{i=1}^{n} \frac{1}{n} \log_2 n = H\Big(\frac{1}{n}, \dots, \frac{1}{n}\Big)
> \end{aligned}
> $$

## 2021 Midterm

### Problem 7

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

## Questions on BFS and DFS (Reading)

> [!NOTE]
>
> **Q. [3 points] For a directed graph, the absence of back edges with respect to a BFS tree implies that the graph is acyclic.**
>
> **True or false?** *(BFS/DFS questions reading, pre-lecture)*
>
> ❌: $E = \{s \to a, s \to b, a \to c, c \to b, b \to a\}$, BFS from $s$:
>
> <img src="../lec/assets/g7-bfs-directed-cycle.svg" alt="s to a, s to b, a to c, c to b, b to a: BFS tree and the cycle a, c, b" />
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
> <img src="../lec/assets/g7-bfs-no-jump.svg" alt="BFS tree s; a, b; c, d: an edge s-d would jump from L0 to L2, impossible" />
>
> → only **tree and cross** edges: no ancestor or descendant other than $\pi[u]$ or a child is within 1 level

> [!NOTE]
>
> **Q. [3 points] BFS takes $\boldsymbol{O(V + E)}$ time irrespective of whether the graph is presented with an adjacency list or with an adjacency matrix.**
>
> **True or false?** *(BFS/DFS questions reading)*
>
> ❌: on a sparse graph, e.g. a path, $m = n - 1$: BFS reaches all $n$ vertices and scans a whole row of $n$ entries for each → $\Theta(n^2)$, not $O(n + m) = O(n)$.

> [!NOTE]
>
> **Q. [3 points] An undirected graph is said to be *Hamiltonian* if it has a cycle containing all the vertices. Any DFS tree on a Hamiltonian graph must have depth $\boldsymbol{V - 1}$.**
>
> **True or false?** *(BFS/DFS questions reading)*
>
> ❌: cycle $1\text{–}2\text{–}3\text{–}4\text{–}5\text{–}1$ + chord $\{1, 3\}$, DFS from 1, 3 first:
>
> <img src="../lec/assets/g7-hamiltonian.svg" alt="Cycle 1-2-3-4-5-1 with chord 1-3; DFS tree from 1, 3 first" />
>
> | Node | 1 | 3 | 2 | 4 | 5 |
> |---|---|---|---|---|---|
> | $\pi$ | | 1 | 3 | 3 | 4 |
>
> → depth 3, at node 5, $< V - 1 = 4$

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
> <img src="../lec/assets/g7-tree-edges.svg" alt="u to v" />

> [!NOTE]
>
> **Q. Both DFS and BFS require $\boldsymbol{\Omega(V)}$ storage for their operation. (That is, for working storage, above and beyond the storage needed to represent the input.) Explain:** *(BFS/DFS questions reading)*
>
> ✅: a mark per vertex, $\Theta(n)$ at least; the queue holds up to $n$ nodes, the recursion up to $n$ calls, the explicit stack up to $m$ copies.

> [!NOTE]
>
> **Q. If a directed graph $\boldsymbol{G}$ is cyclic but can be made acyclic by removing one edge, then a depth-first search in $\boldsymbol{G}$ will encounter exactly one back edge.**
>
> **True or false?** *(BFS/DFS questions reading)*
>
> ❌: $E = \{a \to b, b \to c, b \to a, c \to a\}$, DFS from $a$:
>
> <img src="../lec/assets/g7-one-back-edge.svg" alt="a to b, b to c, back edges b to a and c to a" />
>
> | Node | $a$ | $b$ | $c$ |
> |---|---|---|---|
> | pre | 1 | 2 | 3 |
> | post | 6 | 5 | 4 |
>
> - back edges $b \to a$, $c \to a$: $a$ gray
> - removing $a \to b$ alone breaks both cycles

> [!NOTE]
>
> **Q. Give a counterexample to the conjecture that if there is a path from $\boldsymbol{u}$ to $\boldsymbol{v}$ in a directed graph $\boldsymbol{G}$, and if $\boldsymbol{d[u] < d[v]}$ in a depth-first search of $\boldsymbol{G}$, then $\boldsymbol{v}$ is a descendant of $\boldsymbol{u}$ in the depth-first forest produced.**
>
> **Give a counterexample to the conjecture that if there is a path from $\boldsymbol{u}$ to $\boldsymbol{v}$ in a directed graph $\boldsymbol{G}$, then any depth-first search must result in $\boldsymbol{d[v] < f[u]}$.** *(BFS/DFS questions reading)*
>
> $E = \{s \to u, u \to s, s \to v\}$, path $u \to s \to v$, DFS from $s$, $u$ first:
>
> <img src="../lec/assets/g7-dfs-conjecture.svg" alt="s to u, u to s, s to v with pre/post intervals" />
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

## DPV

### 5.5 (Stanford CS161 Quiz 1)

> [!NOTE]
>
> **Q. Consider an undirected graph $\boldsymbol{G = (V, E)}$ with nonnegative edge weights $\boldsymbol{w_e \ge 0}$. Suppose that you have computed a minimum spanning tree of $\boldsymbol{G}$, and that you have also computed shortest paths to all nodes from a particular node $\boldsymbol{s \in V}$. Now suppose each edge weight is increased by 1: the new weights are $\boldsymbol{w'_e = w_e + 1}$.** *(DPV 5.5, Stanford CS161 quiz 1)*
>
> **(a) Does the minimum spanning tree change? Give an example where it changes or prove it cannot change.**
>
> ❌: every spanning tree has $n - 1$ edges → all gain the same $n - 1$ → same order, same MSTs:
>
> $$
> w'(T) = \sum_{e \in T}(w_e + 1) = w(T) + (n - 1)
> $$
>
> **(b) Do the shortest paths change? Give an example where they change or prove they cannot change.**
>
> ✅: a path $P$ with $\lvert P \rvert$ edges gains $\lvert P \rvert$ → a path with more edges gains more and can stop being shortest:
>
> $$
> w'(P) = \sum_{e \in P}(w_e + 1) = w(P) + \lvert P \rvert
> $$
>
> <img src="../lec/assets/g91q-wts-b.svg" alt="Edge s-t of weight 4 vs a path of 3 edges of weight 1: 3 < 4 before, 6 > 5 after" />

### 5.9

> [!NOTE]
>
> **Q. The following statements may or may not be correct. In each case, either prove it (if it is correct) or give a counterexample (if it isn't correct). Always assume that the graph $\boldsymbol{G = (V, E)}$ is undirected. Do not assume that edge weights are distinct unless this is specifically stated.** *(DPV 5.9)*
>
> **(a) If graph $\boldsymbol{G}$ has more than $\boldsymbol{\lvert V \rvert - 1}$ edges, and there is a unique heaviest edge, then this edge cannot be part of a minimum spanning tree.**
>
> ❌: 4 edges $> 3$, $CD$ the unique heaviest, but $D$'s only edge → in every spanning tree.
>
> <img src="../lec/assets/g91-dpv59a.svg" alt="AB 1, BC 2, AC 3, CD 10" />
>
> **(b) If $\boldsymbol{G}$ has a cycle with a unique heaviest edge $\boldsymbol{e}$, then $\boldsymbol{e}$ cannot be part of any MST.**
>
> ✅: the cycle property.
>
> **(c) Let $\boldsymbol{e}$ be any edge of minimum weight in $\boldsymbol{G}$. Then $\boldsymbol{e}$ must be part of some MST.**
>
> ✅: lightest in $G$ → a lightest edge across any cut it crosses → in some MST (cutting lemma 1).
>
> **(d) If the lightest edge in a graph is unique, then it must be part of every MST.**
>
> ✅: it is the unique lightest edge across any cut it crosses → in every MST (unique lightest corollary).
>
> **(e) If $\boldsymbol{e}$ is part of some MST of $\boldsymbol{G}$, then it must be a lightest edge across some cut of $\boldsymbol{G}$.**
>
> ✅: with $T$ an MST holding $e$, the cut that $T - e$ leaves (MST edge corollary).
>
> **(f) If $\boldsymbol{G}$ has a cycle with a unique lightest edge $\boldsymbol{e}$, then $\boldsymbol{e}$ must be part of every MST.**
>
> ❌: $uv$ is the unique lightest on $uvx$, but the unique heaviest on $uvy$ → in no MST (cycle property).
>
> <img src="../lec/assets/g91-dpv59f.svg" alt="uv 5, vx 7, xu 6, vy 2, yu 1" />
>
> **(g) The shortest-path tree computed by Dijkstra's algorithm is necessarily an MST.**
>
> ❌: the shortest paths to $a$, $b$ are the direct edges ($2 < 2 + 1$) → SPT $\{sa, sb\}$, weight $4$ > an MST's $3$.
>
> <img src="../lec/assets/g91q-prm-b.svg" alt="sa 2, sb 2, ab 1" />
>
> **(h) The shortest path between two nodes is necessarily part of some MST.**
>
> ❌: the shortest $s$–$t$ path is $st$ ($3 < 2 + 2$), but $st$ is the unique heaviest on the cycle $sat$ → in no MST (cycle property).
>
> <img src="../lec/assets/g91-dpv59h.svg" alt="st 3, sa 2, at 2" />
>
> **(i) Prim's algorithm works correctly when there are negative edges.**
>
> ✅: the cutting lemmas never use the sign of $w$.
>
> **(j) (For any $\boldsymbol{r > 0}$, define an $\boldsymbol{r}$-path to be a path whose edges all have weight $\boldsymbol{< r}$.) If $\boldsymbol{G}$ contains an $\boldsymbol{r}$-path from node $\boldsymbol{s}$ to $\boldsymbol{t}$, then every MST of $\boldsymbol{G}$ must also contain an $\boldsymbol{r}$-path from node $\boldsymbol{s}$ to node $\boldsymbol{t}$.**
>
> ✅: suppose an MST $T$ has an edge $e$ with $w(e) \ge r$ on its $s$–$t$ path → removing $e$ splits $T$ into an $s$ part and a $t$ part → the $r$-path crosses between them at some $e'$, $w(e') < r \le w(e)$ → $T - e + e'$ lighter: impossible.
>
> <img src="../lec/assets/g91-dpv59j.svg" alt="T - e splits s from t; the r-path crosses at e' lighter than e" />

### 5.15

> [!NOTE]
>
> **Q. We use Huffman's algorithm to obtain an encoding of alphabet $\boldsymbol{\{a, b, c\}}$ with frequencies $\boldsymbol{f_a, f_b, f_c}$. In each of the following cases, either give an example of frequencies $\boldsymbol{(f_a, f_b, f_c)}$ that would yield the specified code, or explain why the code cannot possibly be obtained (no matter what the frequencies are).** *(DPV 5.15)*
>
> **(a) Code: $\boldsymbol{\{0, 10, 11\}}$**
>
> ✅: $(f_a, f_b, f_c) = (\frac12, \frac14, \frac14)$: Huffman merges $b, c$ into $\frac12$, then $a$ with $bc$ → $a$ 0, $b$ 10, $c$ 11
>
> <img src="../lec/assets/g92q-cod-c.svg" alt="Code tree of {0, 10, 11}: full, codewords at the leaves" />
>
> **(b) Code: $\boldsymbol{\{0, 1, 00\}}$**
>
> ❌: not prefix-free, $0$ is a prefix of $00$
>
> <img src="../lec/assets/g92q-cod-d.svg" alt="Code tree of {0, 1, 00}: codeword 0 sits above 00" />
>
> **(c) Code: $\boldsymbol{\{10, 01, 00\}}$**
>
> ❌: not full, the node at path $1$ has one child, $10$, but each Huffman merge gives its node 2 children
>
> <img src="../lec/assets/g92q-cod-e.svg" alt="Code tree of {10, 01, 00}: node 1 has one child" />

### 5.24

> [!NOTE]
>
> **Q. A binary counter of unspecified length supports two operations: increment (which increases its value by one) and reset (which sets its value back to zero). Show that, starting from an initially zero counter, any sequence of $\boldsymbol{n}$ increment and reset operations takes time $\boldsymbol{O(n)}$; that is, the amortized time per operation is $\boldsymbol{O(1)}$.** *(DPV 5.24)*
>
> - keep `top`, the index of the highest 1 bit: an increment whose carry passes it raises it by 1, in $O(1)$
> - `reset` clears bits $0, \dots, \text{top}$: $c = \text{top} + 1$
> - $\Phi = \#\text{1 bits} + \text{top} + 1 \ge 0$, $0$ for the zero counter ($\text{top} = -1$)
> - why both: carries flip 1 bits back (# 1 bits), `reset` clears bits $0, \dots, \text{top}$ even when few are 1 ($100\dots0$)
>
> | Operation | $\boldsymbol{c}$ | $\boldsymbol{\Delta\Phi}$ | $\boldsymbol{a}$ |
> |---|---|---|---|
> | `increment` | $1 + r$ | $\le (1 - r) + 1$ | $\le 3$ |
> | `reset` | $\text{top} + 1$ | $-(\#\text{1 bits} + \text{top} + 1)$ | $\le 0$ |
>
> $$
> \begin{aligned}
> \sum_{t=1}^{n} c(t) &\le \sum_{t=1}^{n} a(t) && (\Phi \ge 0 = \Phi(\text{zero counter}))\\
> &\le 3n = O(n) && (a \le 3)
> \end{aligned}
> $$

## DDA6050 Assignment 3

> [!NOTE]
>
> **Q. Amortized Analysis.** *(DDA6050 A3)*
>
> **(a) Assuming we possess two stacks capable of performing push and pop operations at a constant $\boldsymbol{O(1)}$ cost per operation, construct a queue with enqueue and dequeue operations in such a way that the amortized time for each queue operation remains within $\boldsymbol{O(1)}$. Also prove that the implemented queue indeed has the $\boldsymbol{O(1)}$ amortized time per operation. (10 marks)**
>
> - `enqueue(x)`: push $x$ on $S_1$
> - `dequeue()`: pop $S_2$, first moving all of $S_1$ onto $S_2$ when $S_2 = \emptyset$
>   - the move reverses $S_1$ → $S_2$ pops the oldest first
>   - $S_2$ is refilled only when empty → its items are older than all of $S_1$: FIFO
> - $\Phi = 2\lvert S_1 \rvert \ge 0$, $0$ for the empty queue: each item in $S_1$ owes a pop + a push
>
> | Operation | $\boldsymbol{c}$ | $\boldsymbol{\Delta\Phi}$ | $\boldsymbol{a}$ |
> |---|---|---|---|
> | `enqueue(x)` | $1$ | $+2$ | $3$ |
> | `dequeue()`, $S_2 \ne \emptyset$ | $1$ | $0$ | $1$ |
> | `dequeue()`, $S_2 = \emptyset$ | $2\lvert S_1 \rvert + 1$ | $-2\lvert S_1 \rvert$ | $1$ |
>
> $q$ operations from the empty queue:
>
> $$
> \begin{aligned}
> \sum_{t=1}^{q} c(t) &\le \sum_{t=1}^{q} a(t) && (\Phi \ge 0 = \Phi(\text{empty queue}))\\
> &\le 3q && (a \le 3)
> \end{aligned}
> $$
>
> → **$\boldsymbol{O(1)}$ amortized**
>
> **(b) Suppose that we run a program over a sequence of $\boldsymbol{n}$ days. On the $\boldsymbol{i}$-th day, if $\boldsymbol{\log_2(i)}$ is an integer, then this program costs $\boldsymbol{i}$ units of computation resources to examine the outputs obtained so far. Otherwise, it only costs 1 unit of computation resource this day. Compute the amortized computation cost per day. (10 marks)**
>
> **3 units per day** (aggregate), $k = \lfloor \log_2 n \rfloor$, $2^k \le n$:
>
> $$
> \begin{aligned}
> T(n) &= \underbrace{(1 + 2 + \dots + 2^k)}_{\text{days } 2^0, \dots, 2^k} + \underbrace{(n - k - 1)}_{\text{other days}}\\
> &= 2^{k+1} + n - k - 2 && (\text{geometric sum})\\
> &< 3n && (2^{k+1} \le 2n)
> \end{aligned}
> $$
>
> - $\frac{T(n)}{n} < 3$ for all $n$, and no smaller price works: at $n = 2^k$,
>
> $$
> \frac{T(2^k)}{2^k} = \frac{3 \cdot 2^k - k - 2}{2^k} = 3 - \frac{k + 2}{2^k} \to 3
> $$
