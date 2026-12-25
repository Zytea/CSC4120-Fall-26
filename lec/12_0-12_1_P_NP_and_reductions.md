# Lec 12.0–12.1: P, NP and Reductions

## Exam Facts

### NP and Certificates

- ==**Decision problem**==: the answer is YES or NO. The classes hold decision problems.
- ==**Input size**== $N$ = the number of **bits** of the input.
  - a number $S$ takes $\log S$ bits → Knapsack's $\Theta(nS)$ is exponential in $N$: ==**pseudo-polynomial**==, not polynomial
- ==**P**==: the problems **solved** in polynomial time, $O(N^a)$ for a constant $a$.
- ==**NP**==: the problems whose **YES** answers have a ==**certificate**==: a solution that proves the YES and is **checked** in polynomial time.
  - NP = **nondeterministic polynomial**: guess a solution, then check it in polynomial time
  - ==**search problem**== = a problem in NP (the slides' and DPV's name)
  - **only a YES needs a certificate**: none is known for a NO of Partition or TSP
- **To show $\boldsymbol{Q \in \textbf{NP}}$**:
  1. name the certificate: a solution
  2. check it in polynomial time

  > Hamiltonian path or cycle: the certificate is the sequence of the $n$ vertices.
  >
  > Check in $O(n)$: every vertex exactly once, consecutive vertices joined by an edge, and for a cycle the last and the first too.

- **$\boldsymbol{\text{P} \subseteq \text{NP}}$**: to check a YES, solve the problem in polynomial time. No certificate is needed.

### The Problems

- Each is a decision problem **in NP**: its certificate is the object after "some".

| Problem | Input | YES $\iff$ |
|---|---|---|
| **SAT** | a Boolean formula in ==**CNF**==: an AND of ==**clauses**==, each an OR of ==**literals**== $x_i$, $\bar x_i$ | some values of the variables make it TRUE |
| **3-SAT** | SAT with at most 3 literals per clause | the same |
| **K-GIS** (independent set) | a graph $G$, an integer $K$ | some $K$ nodes are ==**independent**==: no 2 adjacent |
| **$\boldsymbol{k}$-Clique** | $G$, $k$ | some $k$ vertices are pairwise adjacent |
| **Vertex cover** | $G$, a budget $b$ | some $b$ vertices touch every edge |
| **Set cover** | a set $X$, subsets $S_i$, an integer $k$ | some $k$ or fewer subsets have union $X$ |
| **HamPath**, **HamCycle** (Rudrata path, cycle) | $G$, directed or undirected | some path, some cycle visits every vertex **exactly once** |
| **TSP** | distances between $n$ cities, a budget $b$ | some tour through all cities has length $\le b$ |
| **$\boldsymbol{k}$-coloring** | $G$ | some coloring with at most $k$ colors gives adjacent vertices distinct colors |
| **Subset sum** | integers $k_1, \dots, k_n$, a target $D$ | some subset sums to exactly $D$ |
| **Partition** | integers with sum $M$ | some subset sums to $\frac M2$ |
| **Knapsack** | items $(s_i, v_i)$, a size $S$, a goal $V$ | some items of total size $\le S$ have value $\ge V$ |
| **3D matching** | $n$ boys, $n$ girls, $n$ pets, triples (boy, girl, pet) that get along | some $n$ of the triples are disjoint |
| **ZOE** (zero-one equations) | a 0-1 matrix $A$ | some 0-1 vector $x$ has $Ax = \mathbf 1$ |
| **ILP** (integer linear programming) | a matrix $A$, a vector $b$ | some nonnegative integer vector $x$ has $Ax \le b$ |

### Decision, Search, Optimization

| Version | Returns | TSP |
|---|---|---|
| ==**decision**== | YES / NO | is there a tour of length $\le b$? |
| ==**search**== | a solution | a tour of length $\le b$ |
| ==**optimization**== | a best solution | a shortest tour (TSP-OPT) |

> The slides call the YES / NO version the **search version**: their search problem is a decision problem. In HW11 (DPV), search returns a solution.

- **The decision version is enough**: the versions are equally hard, so the classes need only decision problems.
  - optimization → decision: compare the optimum with $b$, one step. So a hard decision version means a hard optimization version
  - decision → optimization: polynomially many calls of a decision procedure $D$ give the optimum and a solution
- **The optimum** (the length of a shortest tour): binary search on the budget $b \in [0, W]$, $W$ = the sum of all distances.
  - $O(\log W)$ calls, and $\log W$ is at most the number of input bits

  > Trying $b = 0, 1, 2, \dots$ takes up to $W$ calls: exponential in the bits of $W$.

- **A solution** (Rudrata path), $\lvert E \rvert + 1$ calls:
  1. $D(G)$: if NO, return "no path"
  2. for each edge $e$: if $D(G - e)$ = YES, delete $e$ from $G$ for good
  3. return the edges left
  - why: $D(G)$ stays YES, so a Rudrata path $p$ is left. Each edge $e \notin p$ was deleted, as $G - e$ still had $p$

  > Testing every edge on the whole $G$ fails: in a triangle each $D(G - e)$ is YES, so no edge looks needed.

- **A solution** (SAT, a formula $\phi$ on $x_1, \dots, x_n$), $n + 1$ calls:
  1. $D(\phi)$: if NO, return "unsatisfiable"
  2. for $i = 1, \dots, n$: fix $x_i = 1$ if the formula stays satisfiable, else fix $x_i = 0$

### Reductions

- ==**p-reduction**== $P \le_p Q$: an algorithm for $Q$ solves $P$, with polynomially many calls and polynomial extra work.
  - usually **one call**: $A$ translates an input $X$ of $P$ into an input $Y$ of $Q$ with **$\boldsymbol{X}$ YES $\boldsymbol{\iff}$ $\boldsymbol{Y}$ YES**, and $A^{-1}$ turns the answer for $Y$ into the answer for $X$

<img src="assets/g12-reduction.svg" alt="Input X of P goes through A to an input Y of Q, the algorithm for Q answers Q(Y), A inverse turns it into P(X)" />

> Italic $P$, $Q$ are problems. Upright $\text{P}$ is the class.

- **A one-call reduction needs 3 things**:
  1. the translation takes **polynomial** time: a $Y$ of exponential size is no reduction
  2. $X$ YES $\implies$ $Y$ YES
  3. $Y$ YES $\implies$ $X$ YES: without it, sending every $X$ to one fixed YES input would do
- **$\boldsymbol{P \le_p Q}$ means: $\boldsymbol{Q}$ is at least as hard as $\boldsymbol{P}$.**

  $$
  \begin{aligned}
  P \le_p Q,\ Q \in \text{P} &\implies P \in \text{P} && (\text{design algorithms})\\
  P \le_p Q,\ P \notin \text{P} &\implies Q \notin \text{P} && (\text{establish intractability})\\
  P \le_p Q,\ Q \le_p R &\implies P \le_p R && (\text{chain})
  \end{aligned}
  $$

  - line 1: translate the input, then run the polynomial algorithm of $Q$. Line 2 is its contrapositive. Line 3: 2 polynomial translations in a row are polynomial
  - ==**hard**== = believed to have no polynomial algorithm, not proved. ==**Easy**== = in P
  - $P$ easy or $Q$ hard says **nothing** about the other

    > 2-coloring $\le_p$ 3-SAT, yet 2-coloring is in P.

  - **to show that $\boldsymbol{Q}$ is hard: reduce a known hard problem to $\boldsymbol{Q}$**, the hard one on the left
  - $P \le_p Q$ and $Q \le_p P$: ==**equivalent**==, $P \cong_p Q$

- **Partition $\boldsymbol{\le_p}$ Knapsack**, 1 call and $O(n)$ extra work, for integers $k_1, \dots, k_n$ of sum $M$:
  
  1. if $M$ is odd, return NO
  2. Knapsack on the input below, return its answer
  
     $$
     s_i = v_i = k_i \quad (i = 1, \dots, n), \qquad S = V = \frac M2
     $$
  
  - why: a set $I$ of items has size = value, so it fits and reaches the goal $\iff$ it sums to $\frac M2$
  
    $$
    \sum_{i \in I} k_i \le \frac M2 \ \text{ and } \ \sum_{i \in I} k_i \ge \frac M2 \iff \sum_{i \in I} k_i = \frac M2
    $$
  
  - so if Partition is hard, Knapsack is hard

### The Classes

| Class | Definition | Examples |
|---|---|---|
| **P** | solved in polynomial time $O(N^a)$ | shortest path, sorting, 2-coloring |
| **NP** | a YES answer has a certificate that is checked in polynomial time | all of P, SAT, HamCycle, TSP, Knapsack |
| ==**EXP**== | solved in exponential time $O(2^{N^a})$ | all of NP, $n \times n$ checkers |
| ==**NP-hard**== | **every** problem in NP p-reduces to it | the NP-complete problems, HALTING |
| ==**NP-complete**== | in NP **and** NP-hard: a hardest problem of NP | every problem under The Problems, $k$-coloring for $k \ge 3$ |
| ==**unsolvable**== | no algorithm stops on every input with the correct YES / NO | HALTING |

$$
\text{P} \subseteq \text{NP} \subseteq \text{EXP}, \qquad \text{NP-complete} = \text{NP} \cap \text{NP-hard}
$$

<img src="assets/g12-classes.svg" alt="Left: P inside NP inside EXP inside the solvable problems, HALTING outside. Right: NP-complete is the part of NP inside NP-hard, HALTING is NP-hard but outside NP" />

- **$\boldsymbol{\text{NP} \subseteq \text{EXP}}$**: try all certificates. There are $2^{p(N)}$ of them for a polynomial $p$, each checked in polynomial time.
  
  - so every problem in NP is ==**solvable**== (decidable): some algorithm stops on every input with the correct YES / NO
- ==**Tractable**== = in P. ==**Intractable**== = **proved** not in P.
  - counting from 1 to $m$: the input has $N = \log m$ bits, the output $2^N$ numbers → intractable
  - **only exponential algorithms so far** is no proof: no polynomial algorithm is known, and none is ruled out
    - Knapsack: $\Theta(nS)$
    - HamPath, HamCycle, TSP: $O(n^2 2^n)$, the DP of TSP
- ==**HALTING**==: given a program $P$ and an input $X$, does $P$ stop on $X$? It is **unsolvable**:
  
  1. suppose an algorithm $H$ solves it on all inputs. A program is a sequence of bits, so it can be an input:
  
     $$
     H(P, X) = \begin{cases} 1 & P \text{ on input } X \text{ terminates}\\ 0 & P \text{ on input } X \text{ runs forever} \end{cases}
     $$
  
  2. then this program exists:
  
     $$
     A(P) = \begin{cases} \text{loop forever} & H(P, P) = 1\\ \text{stop} & H(P, P) = 0 \end{cases}
     $$
  
  3. run $A$ on itself:
  
     $$
     A(A) \text{ stops} \iff H(A, A) = 0 \iff A(A) \text{ runs forever}
     $$
  
  4. a contradiction → no such $H$ exists
  
  > Running $P$ on $X$ and watching is no algorithm: when $P$ runs forever, it never answers NO.
  
- **HALTING is NP-hard and not in NP**:
  
  - **NP-hard**: 3-SAT is NP-hard, and 3-SAT $\le_p$ HALTING, built in $O(\lvert \phi \rvert)$. Take the program that tries all $2^n$ assignments of $\phi$, stops at one that satisfies it, and loops forever if none does: it halts $\iff$ $\phi$ is satisfiable
  - **not in NP**: every problem in NP is solvable
- **P vs NP** is open: neither $=$ nor $\ne$ is proved.
  - $\text{P} = \text{NP}$ $\iff$ **some NP-complete problem is in P**: every problem in NP reduces to it
  - $\text{P} = \text{NP}$ $\implies$ every problem in NP is NP-complete: each problem in NP is then solved directly in polynomial time, so it reduces to any other problem with no call
  - $\text{P} \ne \text{NP}$ $\implies$ no NP-complete problem reduces to a problem in P: 3-SAT $\le_p$ 2-coloring would put 3-SAT in P

### NP-Completeness Proofs

![image-20261223164326490](assets/image-20261223164326490.png)

- **Cook–Levin theorem**: SAT and 3-SAT are NP-complete. Every other proof reduces from a known NP-complete problem.
- **$\boldsymbol{Q}$ is NP-complete**, a proof in 2 parts:
  
  1. **$\boldsymbol{Q \in \textbf{NP}}$**: name the certificate, a solution, and check it in polynomial time
  2. **$\boldsymbol{Q}$ is NP-hard**: choose a known NP-complete $P'$ and show $P' \le_p Q$ with one call: the 3 things of a one-call reduction
  - why part 2 is enough: every $R$ in NP has $R \le_p P' \le_p Q$ (chain)
- **The known reductions**: an arrow $P \to Q$ means $P \le_p Q$.

<img src="assets/lec12.1-map.png" alt="DPV's reductions: all of NP to SAT to 3SAT; 3SAT to independent set and 3D matching; independent set to vertex cover and clique; 3D matching to ZOE to subset sum, ILP, Rudrata cycle; Rudrata cycle to TSP" style="zoom:20%;" />

### SAT, Independent Set, Clique, Vertex Cover

- **SAT $\boldsymbol{\le_p}$ 3-SAT**: a clause with $k > 3$ literals becomes $k - 2$ clauses, with the new variables $y_1, \dots, y_{k-3}$.

  $$
  (a_1 \vee a_2 \vee \dots \vee a_k) \to (a_1 \vee a_2 \vee y_1)(\bar y_1 \vee a_3 \vee y_2) \cdots (\bar y_{k-3} \vee a_{k-1} \vee a_k)
  $$

  1. some $a_i$ true → these values satisfy all the new clauses, for $1 \le j \le k - 3$:

     $$
     y_j = \begin{cases} 1 & j \le i - 2\\ 0 & j \ge i - 1 \end{cases}
     $$

  2. every $a_i$ false → no values do: the first clause forces $y_1 = 1$, each next clause forces the next $y_j = 1$, and then the last clause is false
  3. the formula grows linearly
  
- **3-SAT $\boldsymbol{\le_p}$ 3-SAT with $\boldsymbol{2^j}$ clauses**, $j$ any integer: add the clauses $(z_1), (z_2), \dots$ on new variables up to the next power of 2, from $m$ clauses to fewer than $2m$.
  - all $z_i = 1$ satisfies the new clauses, so the new formula is satisfiable $\iff$ the old one is
  
- **3-SAT $\boldsymbol{\le_p}$ K-GIS**: the graph of a formula $\phi$ with $m$ clauses, at most $3m$ nodes.
  
  1. a node for every literal of every clause
  
  2. an edge between any 2 literals of one clause, and between every $x_i$ and every $\bar x_i$
  
  3. $K = m$
  
     ​	![image-20261223165337606](assets/image-20261223165337606.png)
  
  $$
  \phi = (x_1 \vee \bar x_2 \vee \bar x_3) \wedge (\bar x_1 \vee x_2 \vee x_3) \wedge (\bar x_1 \vee x_2 \vee \bar x_3) \wedge (x_1 \vee \bar x_2 \vee x_3)
  $$
  
  - the 4 circled nodes are independent, and $x_1 = 1$, $x_2 = 1$, $x_3 = 0$ makes $\phi$ TRUE
  - **$\boldsymbol{\phi}$ is satisfiable $\boldsymbol{\iff}$ the graph has $\boldsymbol{m}$ independent nodes**:
    1. $\phi$ TRUE → choose one true literal in each clause: no 2 in one clause, and never $x_i$ with $\bar x_i$
    2. $m$ independent nodes → at most one per clause, so exactly one per clause. Make these literals true: $x_i$ and $\bar x_i$ are never both chosen
  
  > Both kinds of edges are needed. Without the edges $x_i$–$\bar x_i$: the unsatisfiable $(x)(\bar x)$ gives 2 independent nodes. Without the edges inside a clause: the unsatisfiable $(x)(\bar x)(y \vee z)$ gives 3.
  
- **Independent set, clique, vertex cover**: for a set $S$ of vertices of $G = (V, E)$,

  $$
  \begin{aligned}
  S \text{ is independent in } G &\iff S \text{ is a clique in } \bar G\\
  &\iff V \setminus S \text{ is a vertex cover of } G
  \end{aligned}
  $$

  - ==**complement**== $\bar G$: the same vertices, exactly the edges not in $E$. So 2 vertices are not adjacent in $G$ $\iff$ they are adjacent in $\bar G$
  - no edge has both ends in $S$ $\iff$ every edge has an end in $V \setminus S$

  <img src="assets/lec12.1-complement.png" alt="A graph G and its complement; the three circled vertices form an independent set of the complement and a clique of G" style="zoom:25%;" />

  - in the picture, the 3 circled vertices are independent in $\bar G$, so a clique of $G$
  - **K-GIS $\boldsymbol{\le_p}$ $\boldsymbol{k}$-Clique**: the instance $(\bar G, K)$, built in $O(n^2)$
  - **K-GIS $\boldsymbol{\le_p}$ Vertex cover**: the instance $(G, \lvert V \rvert - K)$, the same graph
  - a maximum independent set and a minimum vertex cover have $\lvert V \rvert$ vertices together

  > The path $a - b - c$: $\{b\}$ is a vertex cover, and $\{a, c\}$ is independent in $G$, a clique only in $\bar G$.
  >
  > A triangle: a largest independent set has 1 vertex, and it is no vertex cover.

- **Clique $\boldsymbol{\le_p}$ CIS** (a clique **and** an independent set, both of size $k \ge 2$): $G'$ = $G$ + $k$ isolated vertices, at most $2\lvert V \rvert$ vertices in all.
  - the new vertices are the independent set
  - a clique of size $\ge 2$ holds no isolated vertex, so it lies in $G$

  > The same $G$ fails: $K_2$ has a 2-clique and no 2 independent vertices.

### Hamiltonian Path, Hamiltonian Cycle, TSP

- **Setting**: graphs are undirected with $n \ge 3$ vertices, except in DHC. $HP$, $HC$ = a procedure that decides Hamiltonian path, Hamiltonian cycle.
- **A Hamiltonian cycle minus one edge is a Hamiltonian path**, not the reverse: the same graph serves neither reduction.

  > The path $a - b - c$ has a Hamiltonian path and no cycle: $HC(G)$ = NO and $HP(G)$ = YES.

- **HamCycle $\boldsymbol{\le_p}$ TSP**, $O(n^2)$: the complete graph on $V$ with the weights below. Ask for a tour of cost $\le 0$.

  $$
  w(u, v) = \begin{cases} 0 & (u, v) \in E\\ 1 & (u, v) \notin E \end{cases}
  $$

  1. a Hamiltonian cycle of $G$ uses only edges of $E$: cost 0
  2. all weights are $\ge 0$ → a tour of cost $\le 0$ uses only edges of weight 0, which are in $E$

  <img src="assets/lec12.1-hc-tsp.png" alt="Graph G, and the complete graph G' with weight 0 on the edges of G and 1 on the dashed others" style="zoom:25%;" />

- **HamPath $\boldsymbol{\le_p}$ HamCycle**, one call: $G'$ = $G$ + a new vertex $x$ joined to every vertex, so $n + 1$ vertices and $\lvert E \rvert + n$ edges.
  1. a path $v_1 \dots v_n$ of $G$ closes into the cycle $x\, v_1 \dots v_n\, x$ of $G'$
  2. a Hamiltonian cycle of $G'$ minus $x$ is a Hamiltonian path of $G$

  <img src="assets/g12-hp-universal.svg" alt="A path in G closes into a cycle through the new vertex x joined to all vertices" />

- **HamPath $\boldsymbol{\le_p}$ HamCycle**, the slides' way, at most $\binom n2 - \lvert E \rvert + 1$ calls: $G'_{u,v}$ = $G$ + the new edge $(u, v)$.
  1. if $HC(G)$ = YES, return YES
  2. else call $HC(G'_{u,v})$ for every $(u, v) \notin E$, return YES if some call says YES, else NO
  - a path $v_1 \dots v_n$ of $G$ closes into a cycle of $G'_{v_1, v_n}$
  - $HC(G)$ = NO → a cycle of $G'_{u,v}$ uses $(u, v)$ → without it, a Hamiltonian path of $G$

  <img src="assets/lec12.1-hp-hc.png" alt="Graph G with the path v1 v2 v3 v4, graph G' with the new edge v1 v4 closing a cycle" style="zoom:25%;" />

- **HamCycle $\boldsymbol{\le_p}$ HamPath**, at most $\lvert E \rvert + 1$ calls, each on $n + 2$ vertices: for an edge $(u, v) \in E$, $G'_{u,v}$ = $G$ + a leaf $u'$ at $u$ + a leaf $v'$ at $v$.
  1. if $HP(G)$ = NO, return NO
  2. else call $HP(G'_{u,v})$ for each $(u, v) \in E$, return YES if some call says YES, else NO
  - the leaves have degree 1 → they are the 2 ends of every Hamiltonian path of $G'_{u,v}$:

    $$
    G'_{u,v} \text{ has a Hamiltonian path } u'\, u \dots v\, v' \iff (u, v) \text{ is on a Hamiltonian cycle of } G
    $$

    - $\implies$: the edge $(u, v)$ closes $u \dots v$ into a Hamiltonian cycle of $G$
    - $\impliedby$: the cycle minus $(u, v)$ is a Hamiltonian path $u \dots v$ of $G$
  - one edge is not enough: a Hamiltonian cycle may miss the edge picked

  <img src="assets/lec12.1-hc-hp.png" alt="Graph G with a Hamiltonian cycle through v1 v4, graph G' with the leaves v1' and v4'" style="zoom:25%;" />

  - in the picture, the cycle through $(v_1, v_4)$ becomes the path $v_1'\, v_1 \dots v_4\, v_4'$
- **DHC $\boldsymbol{\le_p}$ UHC** (directed to undirected HamCycle): $n$ vertices and $m$ arcs → $3n$ vertices and $2n + m$ edges.
  1. a vertex $v$ becomes the path $v_{\text{in}} - v_{\text{mid}} - v_{\text{out}}$
  2. an arc $u \to v$ becomes the edge $u_{\text{out}} - v_{\text{in}}$
  - $v_{\text{mid}}$ has only 2 neighbors → a Hamiltonian cycle walks every $v$ from in to out, or every $v$ from out to in: it follows the arcs

  > Just dropping the arrows fails: the arcs $1 \to 2$, $2 \to 3$, $3 \to 4$, $1 \to 4$ have no directed Hamiltonian cycle, yet they become the undirected cycle $1\,2\,3\,4$.

### Coloring

- ==**Complete graph**== $K_n$: every 2 vertices are joined. It needs $n$ colors, so $K_4$ is not 3-colorable.
- **The gadget is an OR**: $x$, $y$ are joined to 2 corners of a triangle, its third corner and $z$ to 2 corners of a second one, whose third corner is the **output**, joined to F and N of a triangle T, F, N.

  <img src="assets/lec12.1-gadget.png" alt="The gadget graph: x and y feed a triangle, its third node and z feed a second triangle, whose third node is joined to F and N" style="zoom:25%;" />

  - a triangle with inputs $p, q \in \{\text{T}, \text{F}\}$ joined to 2 of its corners:

    $$
    \text{third corner} = \begin{cases} \text{F, forced} & p = q = \text{F}\\ \text{T, possible} & p = \text{T or } q = \text{T} \end{cases}
    $$

    - $p = q = \text{F}$: the 2 corners avoid F, so they take T and N
    - a T input: its corner takes F, the other corner N, the third corner T
  - the output is joined to F and N, so it must be T:

    $$
    \text{the gadget has a 3-coloring} \iff x, y, z \text{ are not all F} \iff (x \vee y \vee z) \text{ is True}
    $$

  <img src="assets/lec12.1-gadget-colored.png" alt="Left: x, y, z all F force the output to F, which is joined to F, so no 3-coloring. Right: x = T, and the output gets T" style="zoom:25%;" />

  - left: 3 inputs F force the output to F, a clash with its neighbor F. Right: with $x$ = T the output takes T
- **3-SAT $\boldsymbol{\le_p}$ 3-coloring**: the graph $G$ of a formula with $n$ variables and $m$ clauses.
  1. a triangle T, F, N
  2. for each variable: the ==**literal vertices**== $x_i$ and $\bar x_i$, joined to each other and to N
  3. for each clause $(x \vee y \vee z)$: a gadget whose input vertices are its 3 literal vertices, its output joined to F and N
     - a clause with fewer literals repeats one: $(x \vee y \vee y)$

  $$
  3 + 2n + 6m \text{ vertices}, \qquad 3 + 3n + 12m \text{ edges}
  $$

  <img src="assets/g12-3sat-3col.svg" alt="The graph for the clause (x1 or not x2 or x3): three literal pairs, the gadget fed by x1, not x2, x3, its output joined to F and N" />

  - **the formula is satisfiable $\boldsymbol{\iff}$ $\boldsymbol{G}$ is 3-colorable**:
    1. a 3-coloring → call the triangle's colors T, F, N. Of $x_i$ and $\bar x_i$ one is T, the other F: values for the variables
    2. each output is T → its 3 literals are not all F → every clause is satisfied
    3. satisfying values → color the true literals T, the false ones F. Every gadget has a T input, so it is colored with output T
- **3-coloring $\boldsymbol{\le_p}$ $\boldsymbol{k}$-coloring**, $k > 3$: $G'$ = $G$ + a clique $K_{k-3}$ joined to every vertex of $G$, $k - 3$ new vertices.
  - the clique takes $k - 3$ colors, and no vertex of $G$ may reuse them → 3 colors are left for $G$

  > $K_{k-3}$ must be joined to $G$. With $k = 8$: a separate $K_5$, or 5 isolated vertices, reuse the colors of $G$, so for $G = K_4$, $G'$ is 8-colorable and $G$ is not 3-colorable.

### Generalization and Special Cases

- ==**Generalization**== $Q$ of $P$ ($P$ = a ==**special case**== of $Q$): an input of $P$ is already an input of $Q$, so $P \le_p Q$ with no translation.
  - a special case of $Q$ is NP-hard → **$\boldsymbol{Q}$ is NP-hard**

| NP-complete special case | Its generalizations |
|---|---|
| HamPath (Rudrata path) | Longest path: a ==**simple**== path (no vertex twice) of length $g = n - 1$ |
| Clique | Subgraph isomorphism with pattern $H = K_k$ |
| Clique | Dense subgraph with $a = k$ vertices and $b = \frac{k(k-1)}{2}$ edges |
| Independent set | Sparse subgraph with $a = k$ vertices and $b = 0$ edges |
| SAT | MAX SAT with $g$ = # of clauses to satisfy = the total # of clauses |
| Vertex cover | Set cover with $X = E$, $S_v$ = the edges at $v$ |

- **2-spanning tree $\boldsymbol{\le_p}$ $\boldsymbol{k}$-spanning tree** (a spanning tree with every degree $\le k$): add $k - 2$ leaves at every vertex, $(k - 2)\lvert V \rvert$ new vertices.
  - a spanning tree with every degree $\le 2$ is a **Hamiltonian path**
  - the leaves take $k - 2$ of each degree → 2 are left in $G$
- **The converse fails**: a special case or a relative of an NP-hard problem **may be in P**.

| NP-complete | In P | Why in P |
|---|---|---|
| 3-coloring | 2-coloring | bipartite test by BFS |
| 3-coloring | $(n - 1)$-coloring | YES $\iff$ $G \ne K_n$, $O(n^2)$ |
| Clique | fixed size $k$ | try all $\binom{\lvert V \rvert}{k} \le \lvert V \rvert^k$ sets |
| Clique | Clique-3: every degree $\le 3$ | a clique has $\le 4$ vertices: try all, $O(\lvert V \rvert^4)$ |
| Vertex cover | vertex cover of a tree | DP, $O(n)$ |
| HamPath (Rudrata path) | ==**Eulerian path**==: every **edge** exactly once | all edges in one component, 0 or 2 odd-degree vertices |
| Longest path | longest path in a DAG | DP in topological order |
| Longest path | shortest path | Dijkstra, Bellman–Ford |
| TSP | MST | Kruskal, Prim |
| 3D matching | bipartite matching | max flow |

## 1. NP and Certificates

### 1.1 True or False

> [!NOTE]
>
> **Q. Certificates. A decision problem is in NP when every YES input has a certificate that is checked in polynomial time. True or false?** *(slides, pre-lecture)*
>
> **(a) TSP with a budget $\boldsymbol{b}$ is in NP.**
>
> ✅: the certificate is the tour. Check that it visits every city once and that its $n$ lengths add up to at most $b$.
>
> **(b) Partition: a NO answer has a short certificate too.**
>
> ❌: none is known. NP only asks for a certificate of a YES. A NO is checked by solving the problem.
>
> **(c) Every problem in P is in NP.**
>
> ✅: no certificate is needed: to check a YES, solve the problem in polynomial time.
>
> **(d) NP stands for "not polynomial".**
>
> ❌: **nondeterministic polynomial**: guess a solution, then check it in polynomial time.
>
> **(e) Every problem in NP is solvable.**
>
> ✅: try every possible certificate: $O(2^{p(N)})$ time for a polynomial $p$.
>
> **(f) HALTING is in NP.**
>
> ❌: by (e) it would be solvable, and HALTING is unsolvable.
>
> **(g) Knapsack's $\boldsymbol{\Theta(nS)}$ DP puts Knapsack in P.**
>
> ❌: **pseudo-polynomial**: $S$ takes only $\log S$ bits, so $nS$ is exponential in the input size.

### 1.2 Short Answers

> [!NOTE]
>
> **Q. Partition: can you split the jobs between two machines so that both finish at the same time? That means finding a subset of jobs summing to exactly $\boldsymbol{\frac S2}$, where $\boldsymbol{S}$ is their sum. From the Knapsack lecture you know a dynamic program for this. It fills a table of about $\boldsymbol{n \times \frac S2}$ entries, so it runs in $\boldsymbol{O(nS)}$ time.** *(pre-lecture)*
>
> **(a) We look at a growing family: $\boldsymbol{n}$ jobs, each duration written with $\boldsymbol{n}$ bits. The input has $\boldsymbol{N = n^2}$ bits.**
>
> **In the worst case, roughly how many steps does the $\boldsymbol{O(nS)}$ algorithm take on such an input, as a function of $\boldsymbol{n}$? Is that polynomial in the input size $\boldsymbol{N}$?**
>
> ❌, **pseudo-polynomial**: exponential in the bits of $S$. Each duration is below $2^n$, so it takes about $n^2 2^n$ steps:
>
> $$
> S \approx n\, 2^n \implies nS \approx n^2\, 2^n = N \cdot 2^{\sqrt N}
> $$
>
> $$
> \frac{N \cdot 2^{\sqrt N}}{N^k} = 2^{\sqrt N - (k - 1)\log_2 N} \to \infty \quad \text{for every } k
> $$
>
> **(b) Jobs 3, 1, 1, 2, 2, 1. A colleague says: "YES, put jobs 3 and 2 on one machine." How many steps does it take you to check this claim, as a function of $\boldsymbol{n}$?**
>
> About $n$ steps: add the chosen jobs. The subset is a **certificate** for YES.
>
> **(c) Jobs 3, 3, 3, 1, with $\boldsymbol{S = 10}$ and target 5. A colleague says: "NO, it's impossible." What short piece of evidence could your colleague hand you so that you can verify "NO" as quickly as you verified the YES?**
>
> None is known in general: only **YES** has a **certificate** checked in polynomial time. NO is checked by solving the problem, e.g. all $2^n$ subsets.
>
> > These jobs have one, remainders mod 3:
> >
> > $$
> > (\text{subset sum}) \bmod 3 \in \{0, 1\}, \qquad 5 \bmod 3 = 2
> > $$
>
> **(d) Is Partition decidable? If yes, describe an algorithm that always finishes, and say roughly how many steps it needs in the worst case.**
>
> ✅: list all $2^n$ subsets and compare each sum with $\frac S2$: about $n 2^n$ steps, and it always finishes.
>
> **(e) Your boss asks for a tool called HALTING. You give it any program $\boldsymbol{P}$ and an input $\boldsymbol{X}$. It must answer YES if $\boldsymbol{P}$ eventually stops on $\boldsymbol{X}$, and NO if $\boldsymbol{P}$ runs forever.**
>
> **Why isn't "just run $\boldsymbol{P}$ on $\boldsymbol{X}$ and watch what happens" an algorithm for HALTING?**
>
> An algorithm must **stop on every input** with YES or NO. If $P$ runs forever, the watching never stops, so it never answers NO.

> [!NOTE]
>
> **Q. Show that for any problem $\boldsymbol{\Pi}$ in NP, there is an algorithm which solves $\boldsymbol{\Pi}$ in time $\boldsymbol{O(2^{p(n)})}$, where $\boldsymbol{n}$ is the size of the input instance and $\boldsymbol{p(n)}$ is a polynomial (which may depend on $\boldsymbol{\Pi}$).** *(DPV 8.17, MIT 6.006 Fall 2011 final)*
>
> A certificate is checked in polynomial time $r(n)$, so it has at most $q(n)$ bits for a polynomial $q$.
>
> 1. run the check on every bit string of length $\le q(n)$
> 2. some call accepts $\iff$ YES
>
> Fewer than $2^{q(n) + 1}$ calls of time $r(n)$, at most $2^{r(n)}$:
>
> $$
> 2^{q(n) + 1} \cdot r(n) \le 2^{p(n)} \quad \text{with } p(n) = q(n) + r(n) + 1
> $$
>
> → $\text{NP} \subseteq \text{EXP}$

## 2. Decision, Search, Optimization

### 2.1 True or False

> [!NOTE]
>
> **Q. From YES / NO to a solution. $\boldsymbol{D}$ = a polynomial procedure that only answers YES / NO: for TSP with a budget $\boldsymbol{b}$ in (a) to (c), for Rudrata path in (d) to (f), for SAT in (g). $\boldsymbol{W}$ = the sum of all distances. True or false?** *(HW11, DPV 8.1, DPV 8.2)*
>
> **(a) A polynomial algorithm for TSP-OPT, which returns a shortest tour, gives one for TSP with a budget.**
>
> ✅: compare the length of the shortest tour with $b$.
>
> **(b) Alice asks $\boldsymbol{D}$ for $\boldsymbol{b = 0, 1, 2, \dots}$ until YES. Polynomially many calls.**
>
> ❌: up to $W$ calls, and $W$ is exponential in its number of bits, $\log W$.
>
> **(c) Binary search on $\boldsymbol{b \in [0, W]}$ finds the optimum with polynomially many calls.**
>
> ✅: $O(\log W)$ calls, and $\log W$ is at most the number of input bits.
>
> **(d) Bob keeps the edges $\boldsymbol{e}$ with $\boldsymbol{D(G - e)}$ = NO, each tested on the whole $\boldsymbol{G}$. A Rudrata path.**
>
> ❌: a triangle: without any one edge, the other 2 are still a Rudrata path. Every answer is YES, and he keeps no edge.
>
> <img src="assets/g12q-sea-d.svg" alt="A triangle 1, 2, 3 without the edge 12: the path 2, 3, 1 remains" />
>
> **(e) Delete each edge in turn, for good when the answer stays YES. The edges left are a Rudrata path.**
>
> ✅: $D(G)$ stays YES, so a Rudrata path $p$ is left. Each edge $e \notin p$ was deleted, as $G - e$ still had $p$. In the triangle of (d): 12 goes, then 23, 31 each answer NO and stay.
>
> **(f) That takes $\boldsymbol{\lvert E \rvert + 1}$ calls of $\boldsymbol{D}$.**
>
> ✅: one call to see whether a path exists at all, then one per edge.
>
> **(g) $\boldsymbol{D}$ for SAT gives satisfying values with $\boldsymbol{n + 1}$ calls.**
>
> ✅: one call for the formula, then one per variable in turn: fix $x_i = 1$ if the formula stays satisfiable, else $x_i = 0$.

### 2.2 Short Answers

> [!NOTE]
>
> **Q. Optimization versus search. Recall the traveling salesman problem:**
>
> **TSP. Input: A matrix of distances; a budget $\boldsymbol{b}$. Output: A tour which passes through all the cities and has length $\boldsymbol{\le b}$, if such a tour exists.**
>
> **The optimization version of this problem asks directly for the shortest tour.**
>
> **TSP-OPT. Input: A matrix of distances. Output: The shortest tour which passes through all the cities.**
>
> **Show that if TSP can be solved in polynomial time, then so can TSP-OPT.** *(HW11, DPV 8.1, 2024 HW11)*
>
> Integer distances $w(i, j) \ge 0$ between $n$ cities: every tour has a length between 0 and
>
> $$
> W = \sum_{1 \le i < j \le n} w(i, j)
> $$
>
> 1. binary search on $[0, W]$, return the smallest $b$ for which TSP gives a tour
> 2. TSP with budget $b$, return its tour
>
> - **Correct**: a tour of length $\le b$ exists $\iff$ $b \ge OPT$, the length of a shortest tour → the search returns $b = OPT$, and its tour is a shortest tour.
> - **Time**: $O(\log W)$ calls. $\log W$ is at most the number of bits of the input → polynomially many calls of a polynomial algorithm.

> [!NOTE]
>
> **Q. Search versus decision. Suppose you have a procedure which runs in polynomial time and tells you whether or not a graph has a Rudrata path (but does not return such a path). Show that you can use it to develop a polynomial-time algorithm for RUDRATA PATH (which returns the actual path, if it exists). Note that Rudrata path is same as Hamiltonian path.** *(HW11, DPV 8.2, 2024 HW11)*
>
> $D(G)$ = the procedure's answer on $G$.
>
> 1. if $D(G)$ = NO, return "no path"
> 2. for each edge $e$: if $D(G - e)$ = YES, delete $e$ from $G$ for good
> 3. return the edges left
>
> - **Correct**: step 2 keeps $D(G)$ = YES → a Rudrata path $p$ is left. Each edge $e \notin p$ was deleted, as $G - e$ still had $p$ → the edges left are exactly $p$.
> - **Time**: $\lvert E \rvert + 1$ calls of a polynomial procedure.

## 3. The Classes

### 3.1 True or False

> [!NOTE]
>
> **Q. The classes. True or false?** *(slide question, MIT 6.006, Berkeley CS170)*
>
> **(a) $\boldsymbol{\text{P} \subseteq \text{NP} \subseteq \text{EXP}}$.**
>
> ✅: a problem in P needs no certificate: to check a YES, solve it. A problem in NP is solved by trying all certificates, in exponential time.
>
> **(b) A problem with only exponential algorithms so far is intractable.**
>
> ❌: intractable means **proved** not polynomial. For TSP no polynomial algorithm is known, and none is ruled out.
>
> **(c) Every NP-hard problem is in NP.**
>
> ❌: HALTING is NP-hard and not even solvable.
>
> **(d) A polynomial algorithm for one problem in NP gives one for 3-SAT.**
>
> ❌: shortest path and 2-coloring are in NP and have one. It takes an **NP-complete** problem.
>
> **(e) A polynomial algorithm for one NP-complete problem gives $\boldsymbol{\text{P} = \text{NP}}$.**
>
> ✅: every problem in NP reduces to it.
>
> **(f) $\boldsymbol{\text{P} = \text{NP}}$ → every problem in NP is NP-complete.**
>
> ✅: every problem in NP is then solved directly in polynomial time, so it reduces to any other problem with no call.
>
> **(g) $\boldsymbol{\text{P} \ne \text{NP}}$ → every problem in NP reduces to every other problem in NP.**
>
> ❌: 3-SAT $\le_p$ 2-coloring would put 3-SAT in P.
>
> **(h) Every problem in P reduces to 3-SAT.**
>
> ✅: it is in NP, and 3-SAT is NP-hard.
>
> **(i) $\boldsymbol{\text{P} \ne \text{NP}}$ has been proved.**
>
> ❌: open: neither $=$ nor $\ne$ is proved.

### 3.2 Short Answers

> [!NOTE]
>
> **Q. Given a program $\boldsymbol{P}$ and input $\boldsymbol{X}$, does $\boldsymbol{P}$ halt or not on $\boldsymbol{X}$? $\boldsymbol{H(P, X)}$ = Yes or No.** *(slide exercise)*
>
> ```py
> def A(P):
>     if H(P, P):
>         while True:
>             pass
>     else:
>         return
> ```
>
> **(a) Is the Halting Problem NP-hard?**
>
> ```py
> def P(phi):
>     for assignment in all_assignments(phi):
>         if satisfies(phi, assignment):
>             return
> 
>     while True:
>         pass
> ```
>
> ✅: 3-SAT is NP-hard, and **3-SAT $\boldsymbol{\le_p}$ HALTING**:
>
> 1. write the program $P$ that takes a 3-SAT formula $\phi(x_1, \dots, x_n)$, checks all $2^n$ binary vectors, stops if one makes $\phi$ True, else loops forever
> 2. $H(P, \phi)$ = Yes $\iff$ $P$ halts with input $\phi$ $\iff$ $\phi$ is satisfiable
>
> 1 call. $P$ has a constant description → writing $P$ and $\phi$ takes polynomial time. The reduction never **runs** $P$.
>
> **(b) Is the Halting Problem in NP?**
>
> ❌: every problem in NP is solvable (try all certificates), HALTING is not. It is NP-hard but **not NP-complete**.

## 4. Reductions

### 4.1 True or False

> [!NOTE]
>
> **Q. The direction of a reduction. $\boldsymbol{P \le_p Q}$: an algorithm for $\boldsymbol{Q}$ solves $\boldsymbol{P}$, with polynomial extra work. True or false?** *(slides, pre-lecture, Berkeley CS170)*
>
> **(a) $\boldsymbol{P \le_p Q}$ and $\boldsymbol{Q \in \text{P}}$ → $\boldsymbol{P \in \text{P}}$.**
>
> ✅: translate the input, then run the polynomial algorithm of $Q$.
>
> **(b) $\boldsymbol{P \le_p Q}$ and $\boldsymbol{P \in \text{P}}$ → $\boldsymbol{Q \in \text{P}}$.**
>
> ❌: 2-coloring $\le_p$ HALTING, as HALTING is NP-hard. 2-coloring is in P, and HALTING is unsolvable.
>
> **(c) $\boldsymbol{P \le_p Q}$ and $\boldsymbol{P}$ NP-hard → $\boldsymbol{Q}$ NP-hard.**
>
> ✅: every $R$ in NP has $R \le_p P \le_p Q$.
>
> **(d) $\boldsymbol{P \le_p Q}$ and $\boldsymbol{Q}$ NP-hard → $\boldsymbol{P}$ NP-hard.**
>
> ❌: unless $\text{P} = \text{NP}$: 2-coloring $\le_p$ 3-SAT, and 2-coloring is in P.
>
> **(e) Partition is known to be hard. Alice shows Knapsack $\boldsymbol{\le_p}$ Partition: Knapsack is hard.**
>
> ❌: the direction: the known hard problem goes on the left, Partition $\le_p$ Knapsack.
>
> **(f) Bob: $\boldsymbol{s_i = v_i = k_i}$, $\boldsymbol{S = V = \frac M2}$, and NO for odd $\boldsymbol{M}$. This shows Partition $\boldsymbol{\le_p}$ Knapsack.**
>
> ✅: a set $I$ of items then has size = value:
>
> $$
> \sum_{i \in I} k_i \le \frac M2 \ \text{ and } \ \sum_{i \in I} k_i \ge \frac M2 \iff \sum_{i \in I} k_i = \frac M2
> $$
>
> **(g) It is enough that YES inputs go to YES inputs.**
>
> ❌: NO inputs must go to NO inputs too. Else send every input to one fixed YES input.
>
> **(h) 3-equicoloring: a 3-coloring of $\boldsymbol{3n}$ vertices with $\boldsymbol{n}$ per color. Carol reduces it to Clique: $\boldsymbol{G'}$ has a vertex per independent $\boldsymbol{n}$-subset of $\boldsymbol{V}$. Valid.**
>
> ❌: not polynomial: $G'$ can have exponentially many vertices.
>
> $$
> \binom{3n}{n} \ge 3^n
> $$
>
> **(i) To prove a search problem $\boldsymbol{X}$ NP-complete, 3-SAT $\boldsymbol{\le_p X}$ is enough.**
>
> ✅: a search problem is in NP, and 3-SAT $\le_p X$ makes $X$ NP-hard.

### 4.2 Short Answers

> [!NOTE]
>
> **Q. Partition, an assumed "hard" problem: given a set of $\boldsymbol{n}$ numbers $\boldsymbol{\{s_1, \dots, s_n\}}$ summing to $\boldsymbol{S}$, is there a subset of numbers summing to $\boldsymbol{\frac S2}$?**
>
> **Knapsack (decision version): can I fill a knapsack of size $\boldsymbol{B}$ with items from the set $\boldsymbol{(b_i, v_i)}$, $\boldsymbol{i = 1, \dots, n}$, and get value $\boldsymbol{\ge V}$?**
>
> **Suppose we have an algorithm for Knapsack. Want to use it to solve Partition. How?** *(slide question, pre-lecture)*
>
> **Partition $\boldsymbol{\le_p}$ Knapsack**, 1 call and $O(n)$ extra work:
>
> 1. if $S$ is odd, return NO
> 2. Knapsack on the input below, return its answer
>
> $$
> b_i = v_i = s_i \quad (i = 1, \dots, n), \qquad B = V = \frac S2
> $$
>
> A set $I$ of items has size = value, so Knapsack YES $\iff$ Partition YES:
>
> $$
> \sum_{i \in I} s_i \le \frac S2 \ \text{ and } \ \sum_{i \in I} s_i \ge \frac S2 \iff \sum_{i \in I} s_i = \frac S2
> $$

> [!NOTE]
>
> **Q. The famous Partition problem is believed to have no polynomial-time algorithm. Your boss's problem is Knapsack, and you just showed Partition $\boldsymbol{\le_p}$ Knapsack.** *(pre-lecture)*
>
> **(a) Can you now tell your boss, with good justification, that Knapsack is hard too? Why?**
>
> ✅: $P \le_p Q$ and $P$ hard $\implies$ $Q$ hard. A polynomial algorithm for Knapsack would also solve Partition.
>
> **(b) Partition is known to be NP-complete. Take ANY problem $\boldsymbol{X}$ in NP, say some scheduling or packing puzzle.**
>
> **Every such $\boldsymbol{X}$ reduces to Partition, and Partition reduces to Knapsack. Does $\boldsymbol{X}$ reduce to Knapsack? How would you do it?**
>
> ✅: translate $X$ into Partition, then into Knapsack. Two polynomial rewritings in a row are polynomial.
>
> → Knapsack is NP-hard. It is in NP, so it is NP-complete.
>
> **(c) Suppose tomorrow someone finds a polynomial-time algorithm for Knapsack. What follows for Partition, and what follows for every other problem in NP?**
>
> - Partition: in P, by Partition $\le_p$ Knapsack
> - every problem in NP: in P, by the chain of (b) → $\text{P} = \text{NP}$

## 5. SAT, Independent Set, Clique, Vertex Cover

### 5.1 True or False

> [!NOTE]
>
> **Q. 3-SAT to independent set. The graph of a formula $\boldsymbol{\phi}$ with $\boldsymbol{m}$ clauses: a node per literal of each clause, an edge between any 2 literals of one clause and between every $\boldsymbol{x_i}$ and every $\boldsymbol{\bar x_i}$. True or false?** *(slides)*
>
> **(a) $\boldsymbol{\phi}$ is satisfiable $\boldsymbol{\iff}$ the graph has $\boldsymbol{m}$ independent nodes.**
>
> ✅: $m$ independent nodes = one true literal per clause, never $x_i$ with $\bar x_i$.
>
> <img src="assets/g12q-sis-a.svg" alt="The graph of (x or y)(not x): the path y, x, not x; y and not x are independent, and x = 0, y = 1 satisfies the formula" />
>
> **(b) The edges between $\boldsymbol{x_i}$ and $\boldsymbol{\bar x_i}$ can be left out.**
>
> ❌: $(x)(\bar x)$ is unsatisfiable, yet its 2 nodes would be independent.
>
> <img src="assets/g12q-sis-b.svg" alt="The nodes x and not x with the edge between them left out: 2 independent nodes" />
>
> **(c) The edges inside a clause can be left out.**
>
> ❌: $(x)(\bar x)(y \vee z)$ is unsatisfiable, yet $x$, $y$, $z$ would be 3 independent nodes.
>
> <img src="assets/g12q-sis-c.svg" alt="x joined to not x; y and z with their edge left out: the independent nodes x, y, z" />
>
> **(d) $\boldsymbol{m}$ independent nodes hold exactly one node of each clause.**
>
> ✅: the nodes of one clause are pairwise joined, so at most one per clause, and there are $m$ clauses.
>
> **(e) The reduction is polynomial.**
>
> ✅: at most $3m$ nodes.
>
> **(f) So K-GIS is NP-complete.**
>
> ✅: in NP: check the $K$ nodes pair by pair. NP-hard: 3-SAT is, by Cook–Levin, and 3-SAT $\le_p$ K-GIS.

> [!NOTE]
>
> **Q. Independent set, clique, vertex cover. $\boldsymbol{G = (V, E)}$, and $\boldsymbol{\bar G}$ is its complement. True or false?** *(slides, Berkeley CS170)*
>
> **(a) $\boldsymbol{S}$ is independent in $\boldsymbol{G}$ $\boldsymbol{\iff}$ $\boldsymbol{S}$ is a clique in $\boldsymbol{\bar G}$.**
>
> ✅: 2 vertices are not adjacent in $G$ $\iff$ they are adjacent in $\bar G$.
>
> <img src="assets/g12q-ivc-a.svg" alt="G = the path a, b, c: S = {a, c} is independent. In the complement, a and c are joined" />
>
> **(b) $\boldsymbol{S}$ is independent $\boldsymbol{\iff}$ $\boldsymbol{V \setminus S}$ is a vertex cover.**
>
> ✅: no edge has both ends in $S$ $\iff$ every edge has an end in $V \setminus S$.
>
> <img src="assets/g12q-ivc-b.svg" alt="The same G: no edge inside S = {a, c}, and every edge has an end in {b}" />
>
> **(c) An independent set of size $\boldsymbol{K}$ exists $\boldsymbol{\iff}$ a vertex cover of size $\boldsymbol{\lvert V \rvert - K}$ exists.**
>
> ✅: by (b), with $S$ of size $K$ and $V \setminus S$ of size $\lvert V \rvert - K$.
>
> **(d) $\boldsymbol{C}$ is a vertex cover of $\boldsymbol{G}$ $\boldsymbol{\iff}$ $\boldsymbol{V \setminus C}$ is a clique of $\boldsymbol{G}$.**
>
> ❌: the path of (b): $C = \{b\}$ covers both edges, but $a$ and $c$ are not adjacent. $V \setminus C$ is independent in $G$, a clique only in $\bar G$.
>
> **(e) Every connected graph has a maximum independent set that is also a vertex cover.**
>
> ❌: a triangle: an independent set has 1 vertex, and it misses the opposite edge.
>
> <img src="assets/g12q-ivc-e.svg" alt="A triangle a, b, c: the independent set {c} misses the edge ab" />
>
> **(f) A maximum independent set and a minimum vertex cover have $\boldsymbol{\lvert V \rvert}$ vertices together.**
>
> ✅: by (b): the largest $S$ leaves the smallest $V \setminus S$.
>
> **(g) A polynomial algorithm for Vertex cover gives one for Clique.**
>
> ✅: by (a) and (b): $G$ has a $k$-clique $\iff$ $\bar G$ has $k$ independent vertices $\iff$ $\bar G$ has a vertex cover of size $\lvert V \rvert - k$.

> [!NOTE]
>
> **Q. Clique on graphs of degree at most 3. CLIQUE-3 asks whether a graph in which every vertex has degree $\boldsymbol{\le 3}$ has a clique of size $\boldsymbol{g}$. VC-3, vertex cover on such graphs, is NP-complete. True or false?** *(DPV 8.4, MIT 6.046)*
>
> **(a) CLIQUE-3 is in NP.**
>
> ✅: the certificate is the $g$ vertices: check every pair, $O(g^2)$.
>
> **(b) Alice: "CLIQUE-3 $\boldsymbol{\le_p}$ CLIQUE with the same $\boldsymbol{(G, g)}$, so CLIQUE-3 is NP-complete."**
>
> ❌: the direction: this shows that CLIQUE-3 is no harder than CLIQUE.
>
> **(c) Bob: "VC-3 $\boldsymbol{\le_p}$ CLIQUE-3: keep $\boldsymbol{G}$ and ask for a clique of size $\boldsymbol{\lvert V \rvert - b}$, as $\boldsymbol{V \setminus C}$ is a clique."**
>
> ❌: $V \setminus C$ is independent in $G$. It is a clique only in $\bar G$, whose degrees are not $\le 3$.
>
> **(d) A clique in such a graph has at most 4 vertices.**
>
> ✅: in a clique of size $g$ every vertex has $g - 1$ neighbors, so $g - 1 \le 3$.
>
> <img src="assets/g12q-cl3-d.svg" alt="A 4-clique: every vertex has degree 3" />
>
> **(e) CLIQUE-3 is solved in $\boldsymbol{O(\lvert V \rvert^4)}$.**
>
> ✅: $g > 4$: answer NO. Else try all sets of $g \le 4$ vertices: at most $\lvert V \rvert^4$ sets.
>
> **(f) So every special case of an NP-hard problem is NP-hard.**
>
> ❌: unless $\text{P} = \text{NP}$: CLIQUE-3 is in P.
>
> **(g) Independent set on graphs of degree $\boldsymbol{\le 3}$ is NP-complete.**
>
> ✅: in NP, and VC-3 reduces to it on the same graph: a vertex cover of size $b$ $\iff$ an independent set of size $\lvert V \rvert - b$.

> [!NOTE]
>
> **Q. A clique and an independent set. CIS asks whether $\boldsymbol{G}$ has a clique of size $\boldsymbol{k}$ and an independent set of size $\boldsymbol{k}$, for $\boldsymbol{2 \le k \le \lvert V \rvert}$. True or false?** *(DPV 8.14)*
>
> **(a) CIS is in NP.**
>
> ✅: the certificate is the 2 sets: check every pair, $O(k^2)$.
>
> **(b) Alice reduces CIS to CLIQUE to show that CIS is NP-hard.**
>
> ❌: the direction: CLIQUE $\le_p$ CIS.
>
> **(c) Bob: $\boldsymbol{G}$ has a $\boldsymbol{k}$-clique $\boldsymbol{\iff}$ $\boldsymbol{(G, k)}$ is a YES of CIS.**
>
> ❌: $G = K_2$, $k = 2$: a 2-clique, but no 2 vertices are independent.
>
> <img src="assets/g12q-cis-c.svg" alt="An edge: a 2-clique with no 2 independent vertices" />
>
> **(d) Carol: $\boldsymbol{G'}$ = $\boldsymbol{G}$ + $\boldsymbol{k}$ isolated vertices. $\boldsymbol{G}$ has a $\boldsymbol{k}$-clique $\boldsymbol{\iff}$ $\boldsymbol{(G', k)}$ is a YES of CIS.**
>
> ✅: the $k$ new vertices are an independent set. A clique of size $k \ge 2$ holds no isolated vertex, so it lies in $G$.
>
> <img src="assets/g12q-cis-d.svg" alt="G = an edge ab, plus 2 new isolated vertices u, v: the clique lies in G, the new vertices are independent" />
>
> **(e) $\boldsymbol{G'}$ is built in polynomial time.**
>
> ✅: at most $2 \lvert V \rvert$ vertices.
>
> **(f) So CIS is NP-complete.**
>
> ✅: in NP by (a), NP-hard by (d): CLIQUE is NP-complete.

### 5.2 Short Answers

> [!NOTE]
>
> **Q. $\boldsymbol{G}$ has 6 vertices and the edges $\boldsymbol{ab, bc, cd, de, ef, fa, bf, ce}$.**
>
> <img src="assets/g12-cast.svg" alt="Graph G: the triangles a, b, f and c, d, e, joined by the edges bc and fe" />
>
> **What is the size of the largest clique in $\boldsymbol{G}$, and of the largest independent set?** *(pre-lecture)*
>
> - Largest clique: 3, the triangles $\{a, b, f\}$ and $\{c, d, e\}$.
>   - a 4-clique needs 4 vertices of degree $\ge 3$: only $b$, $c$, $e$, $f$, and $b$, $e$ are not adjacent
> - Largest independent set: 2, e.g. $\{a, c\}$.
>   - the two triangles hold all 6 vertices, and an independent set takes at most one vertex of each

## 6. Hamiltonian Path, Hamiltonian Cycle, TSP

### 6.1 True or False

> [!NOTE]
>
> **Q. Hamiltonian path, Hamiltonian cycle, TSP. $\boldsymbol{HP}$, $\boldsymbol{HC}$ = a procedure that decides Hamiltonian path, Hamiltonian cycle. $\boldsymbol{G}$ is undirected with $\boldsymbol{n \ge 3}$ vertices. True or false?** *(slides)*
>
> **(a) A Hamiltonian cycle in $\boldsymbol{G}$ → a Hamiltonian path in $\boldsymbol{G}$.**
>
> ✅: delete one edge of the cycle.
>
> **(b) A Hamiltonian path in $\boldsymbol{G}$ → a Hamiltonian cycle in $\boldsymbol{G}$.**
>
> ❌: the path $a - b - c$ has a Hamiltonian path and no cycle at all.
>
> <img src="assets/g12q-ham-b.svg" alt="The path a, b, c" />
>
> **(c) Alice decides Hamiltonian path by returning $\boldsymbol{HC(G)}$.**
>
> ❌: the path of (b): $HC$ answers NO, yet a Hamiltonian path exists.
>
> **(d) Bob decides Hamiltonian path: he adds a vertex $\boldsymbol{x}$ joined to every vertex and returns $\boldsymbol{HC}$ of the new graph.**
>
> ✅: a Hamiltonian path closes into a cycle through $x$, and a Hamiltonian cycle minus $x$ is a Hamiltonian path of $G$.
>
> <img src="assets/g12q-ham-d.svg" alt="The path a, b, c and a new vertex x joined to a, b, c: the cycle x, a, b, c, x" />
>
> **(e) Carol decides Hamiltonian cycle by returning $\boldsymbol{HP(G)}$.**
>
> ❌: the path of (b): $HP$ answers YES, yet no cycle exists.
>
> **(f) Dan decides Hamiltonian cycle: he picks one edge $\boldsymbol{(u, v)}$, hangs a leaf at $\boldsymbol{u}$ and at $\boldsymbol{v}$, and returns $\boldsymbol{HP}$ of the new graph.**
>
> ❌: $HP$ answers YES $\iff$ a Hamiltonian cycle passes **through $\boldsymbol{(u, v)}$**. Below he picks the edge 13: NO, yet $G$ has a Hamiltonian cycle.
>
> <img src="assets/g12q-ham-f.svg" alt="The 4-cycle 1, 2, 3, 4 with the chord 13: its only Hamiltonian cycle is the 4-cycle. With leaves hung at 1 and 3 there is no Hamiltonian path" />
>
> **(g) He repeats it for every edge: YES if any call is YES. Correct.**
>
> ✅: a Hamiltonian cycle passes through some edge, and that call answers YES. $\lvert E \rvert$ calls, polynomially many.
>
> **(h) Weights 1 on $\boldsymbol{E}$ and 2 off $\boldsymbol{E}$: $\boldsymbol{G}$ has a Hamiltonian cycle $\boldsymbol{\iff}$ a tour of cost $\boldsymbol{\le n}$ exists.**
>
> ✅: a tour has $n$ edges of weight $\ge 1$: cost $n$ $\iff$ all its edges are in $E$.
>
> <img src="assets/g12q-ham-h.svg" alt="The graph of (f) completed: weight 1 on its 5 edges, weight 2 on the missing edge 24. The tour 1, 2, 3, 4 costs 4" />

### 6.2 Short Answers

> [!NOTE]
>
> **Q. DHC (directed Hamiltonian cycle) is known to be NP-complete. Show that UHC (undirected Hamiltonian cycle) is NP-complete.** *(pre-lecture)*
>
> **(a) To show that UHC is NP-complete, what TWO things must we prove?**
>
> - UHC $\in$ NP: the certificate is the sequence of vertices, checked in about $n$ steps.
> - UHC is NP-hard.
>
> **(b) DHC is known to be hard. To show that UHC is NP-hard, do we reduce DHC to UHC (DHC $\boldsymbol{\le_p}$ UHC) or UHC to DHC (UHC $\boldsymbol{\le_p}$ DHC)? Why?**
>
> **DHC $\boldsymbol{\le_p}$ UHC**, the known-hard problem on the left: a polynomial algorithm for UHC would then give one for DHC.
>
> **(c) $\boldsymbol{D_1}$ has the arcs $\boldsymbol{1 \to 2}$, $\boldsymbol{2 \to 3}$, $\boldsymbol{3 \to 4}$, $\boldsymbol{1 \to 4}$. $\boldsymbol{D_2}$ has the arcs $\boldsymbol{1 \to 2}$, $\boldsymbol{2 \to 3}$, $\boldsymbol{3 \to 4}$, $\boldsymbol{4 \to 1}$.**
>
> **The simplest translation: ignore the arrows, so each arc becomes an undirected edge. A "UHC box" means a hypothetical program that answers UHC instantly for any undirected graph.**
>
> <img src="assets/g12-d1-d2.svg" alt="D1 and D2 on 1, 2, 3, 4: both with the arcs 1 to 2, 2 to 3, 3 to 4, plus 1 to 4 in D1 and 4 to 1 in D2" />
>
> **What graph do $\boldsymbol{D_1}$ and $\boldsymbol{D_2}$ each become, what does the UHC box answer for it, and what are the correct answers for $\boldsymbol{D_1}$ and $\boldsymbol{D_2}$ (does each have a directed Hamiltonian cycle)?**
>
> - Both become the square $1 - 2 - 3 - 4 - 1$ → the box answers YES for both.
> - $D_2$: YES, $1 \to 2 \to 3 \to 4 \to 1$. $D_1$: NO, no arc leaves 4.
>
> → ignoring the arrows fails: an undirected cycle can walk an arc backwards.
>
> **(d) How would you split each vertex $\boldsymbol{v}$ into pieces so that arrows can be encoded?**
>
> $v$ becomes the path $v_{\text{in}} - v_{\text{mid}} - v_{\text{out}}$, an arc $u \to v$ becomes the edge $u_{\text{out}} - v_{\text{in}}$.
>
> <img src="assets/g12-dhc-uhc.svg" alt="A directed 4-cycle D, and G' where every vertex is a path in, mid, out and every arc joins an out to an in" />
>
> - $D$ YES $\implies$ $G'$ YES: walk each $v_{\text{in}} - v_{\text{mid}} - v_{\text{out}}$ in the order of $D$'s cycle, then the edge of the next arc
> - $G'$ YES $\implies$ $D$ YES: $v_{\text{mid}}$ has only 2 neighbors → every $v$ is walked from in to out (else read the cycle backwards), and the edge after each out is an arc of $D$, followed forward
> - $D_1$: no arc leaves 4 and none enters 1 → $4_{\text{out}}$ and $1_{\text{in}}$ have one neighbor each → $G'$ has no Hamiltonian cycle
> - without $v_{\text{mid}}$ the reduction fails:
>   - $D_3$ with the arcs $1 \to 2$, $2 \to 1$, $1 \to 3$, $3 \to 1$ has no directed Hamiltonian cycle
>   - splitting each $v$ into $v_{\text{in}} - v_{\text{out}}$ gives a Hamiltonian cycle that skips $1_{\text{in}} - 1_{\text{out}}$:
>
>     $$
>     1_{\text{out}}, 2_{\text{in}}, 2_{\text{out}}, 1_{\text{in}}, 3_{\text{out}}, 3_{\text{in}}, 1_{\text{out}}
>     $$
>
> **(e) If $\boldsymbol{D}$ has $\boldsymbol{n}$ vertices and $\boldsymbol{m}$ arcs, how many vertices and edges does $\boldsymbol{G'}$ have, and why can we build it quickly?**
>
> $$
> 3n \text{ vertices}, \qquad 2n + m \text{ edges}
> $$
>
> One pass over the vertices and arcs of $D$: $O(n + m)$.

## 7. Coloring

### 7.1 True or False

> [!NOTE]
>
> **Q. Coloring. 3-coloring is NP-complete. $\boldsymbol{G}$ has $\boldsymbol{n}$ vertices. True or false?** *(slides, HW11, Berkeley CS170)*
>
> **(a) 2-coloring is in P.**
>
> ✅: BFS, coloring each vertex by the parity of its level: YES $\iff$ no edge joins 2 vertices of one level.
>
> **(b) To show that 8-coloring is NP-hard, reduce 8-coloring to 3-coloring.**
>
> ❌: the direction: 3-coloring $\le_p$ 8-coloring.
>
> **(c) Alice: $\boldsymbol{G'}$ = $\boldsymbol{G}$ + 5 isolated vertices. $\boldsymbol{G}$ is 3-colorable $\boldsymbol{\iff}$ $\boldsymbol{G'}$ is 8-colorable.**
>
> ❌: $G = K_4$ is not 3-colorable, yet $G'$ is 8-colorable: 4 colors for $K_4$, any of them for the new vertices.
>
> <img src="assets/g12q-col-c.svg" alt="K_4 colored 1, 2, 3, 4 and 5 isolated vertices colored 1" />
>
> **(d) Bob: $\boldsymbol{G'}$ = $\boldsymbol{G}$ + a separate clique $\boldsymbol{K_5}$. The $\boldsymbol{\iff}$ of (c) holds.**
>
> ❌: $G = K_4$ again: $K_5$ reuses the colors of $K_4$, so $G'$ needs only 5 colors.
>
> <img src="assets/g12q-col-d.svg" alt="K_4 colored 1 to 4 and a separate K_5 colored 1 to 5" />
>
> **(e) Carol: $\boldsymbol{G'}$ = $\boldsymbol{G}$ + $\boldsymbol{K_5}$, every vertex of $\boldsymbol{G}$ joined to every vertex of $\boldsymbol{K_5}$. The $\boldsymbol{\iff}$ of (c) holds.**
>
> ✅: $K_5$ takes 5 colors, and every vertex of $G$ is joined to all of $K_5$: 3 colors are left for $G$.
>
> **(f) $\boldsymbol{(n - 1)}$-coloring is in P.**
>
> ✅: YES $\iff$ $G \ne K_n$: 2 non-adjacent vertices share a color, the other $n - 2$ get one each. Checking takes $O(n^2)$.
>
> **(g) So $\boldsymbol{k}$-coloring is in P for every fixed $\boldsymbol{k}$.**
>
> ❌: NP-complete for each fixed $k \ge 3$, by (e) with $K_{k-3}$. In (f), $k$ grows with $n$.
>
> **(h) In the gadget of 3-SAT $\boldsymbol{\le_p}$ 3-coloring, the inputs F, F, F allow no 3-coloring.**
>
> ✅: a triangle with 2 inputs F forces its third corner to F. Both triangles pass F on: the output is F, and it is joined to F.
>
> **(i) A 3-coloring of the formula's graph gives each variable one value.**
>
> ✅: $x_i$, $\bar x_i$ and N are pairwise joined: one literal is T, the other F.

### 7.2 Short Answers

> [!NOTE]
>
> **Q. Reduce the 3-coloring problem to the $\boldsymbol{k}$-coloring problem for any $\boldsymbol{k > 3}$. For example, show how to reduce the 3-coloring problem to the 8-coloring problem.**
>
> **Hint: We want to solve the 3-coloring problem on a specific graph $\boldsymbol{G}$ by being able to solve the 8-coloring problem on an arbitrary graph $\boldsymbol{G'}$.**
>
> **Given $\boldsymbol{G}$, how do we define $\boldsymbol{G'}$ s.t., if $\boldsymbol{G'}$ can be colored with 8 colors, then $\boldsymbol{G}$ can be colored by 3 colors?**
>
> **Construct $\boldsymbol{G'}$ by connecting appropriately the original graph $\boldsymbol{G}$ with a complete graph of size $\boldsymbol{k - 3}$ (i.e., a $\boldsymbol{K_5}$ clique if $\boldsymbol{k = 8}$). This new graph will need $\boldsymbol{k}$ colors if the original graph needs 3.** *(HW11, 2024 HW11)*
>
> <img src="assets/g12-kcoloring.svg" alt="G with 3 colors, a clique K_5 with 5 other colors, every vertex of G joined to every vertex of K_5" />
>
> 1. build $G'$ = $G$ + a new clique $K_{k-3}$ + an edge from every vertex of $G$ to every new vertex
> 2. $k$-coloring on $G'$, return its answer
>
> **Claim: $\boldsymbol{G}$ is 3-colorable $\boldsymbol{\iff}$ $\boldsymbol{G'}$ is $\boldsymbol{k}$-colorable.**
>
> - $\implies$: keep the 3 colors on $G$, give each new vertex its own new color.
> - $\impliedby$: in a $k$-coloring of $G'$ the clique takes $k - 3$ different colors. Every vertex of $G$ is adjacent to all of the clique, so $G$ uses only the 3 colors left.
> - 1 call. $G'$ is built in polynomial time:
>
>   $$
>   \lvert V' \rvert = \lvert V \rvert + (k - 3), \qquad \lvert E' \rvert = \lvert E \rvert + \binom{k-3}{2} + (k - 3)\lvert V \rvert
>   $$
>
> → 3-coloring $\le_p$ $k$-coloring: $k$-coloring is NP-hard. It is in NP, so it is NP-complete.

## 8. Generalization and Special Cases

### 8.1 True or False

> [!NOTE]
>
> **Q. Special cases and relatives. True or false?** *(P NP tutorial, MIT 6.046, Berkeley CS170)*
>
> **(a) $\boldsymbol{Q}$ generalizes an NP-complete $\boldsymbol{P}$, and $\boldsymbol{Q}$ is in NP → $\boldsymbol{Q}$ is NP-complete.**
>
> ✅: an input of $P$ is already an input of $Q$: $P \le_p Q$ with no translation.
>
> **(b) Every special case of an NP-hard problem is NP-hard.**
>
> ❌: unless $\text{P} = \text{NP}$: 2-coloring and CLIQUE-3 are in P.
>
> **(c) 3-SAT on formulas whose number of clauses is a power of 2 is NP-complete.**
>
> ✅: add the clauses $(z_1), (z_2), \dots$ on new variables up to the next power of 2: fewer than $2m$ clauses, and all $z_i = 1$ satisfies them.
>
> **(d) "Is there a spanning tree with every degree $\boldsymbol{\le 2}$?" is in P, like the MST.**
>
> ❌: unless $\text{P} = \text{NP}$: such a tree is a Hamiltonian path.
>
> <img src="assets/g12q-spc-d.svg" alt="A 4-cycle 1, 2, 3, 4: the spanning tree with degrees at most 2 is the Hamiltonian path 1, 2, 3, 4" />
>
> **(e) The longest simple path in an undirected graph is NP-hard.**
>
> ✅: it generalizes Hamiltonian path: is there a simple path with $n - 1$ edges?
>
> **(f) The longest path in a DAG is NP-hard.**
>
> ❌: unless $\text{P} = \text{NP}$: DP in topological order, $\Theta(\lvert V \rvert + \lvert E \rvert)$.
>
> **(g) A path through every edge exactly once is NP-hard to find.**
>
> ❌: unless $\text{P} = \text{NP}$: an **Eulerian path**. It exists $\iff$ all edges are in one component and 0 or 2 vertices have odd degree.
>
> **(h) Set cover generalizes vertex cover.**
>
> ✅: elements = the edges, $S_v$ = the edges at $v$: $k$ sets cover every element $\iff$ their $k$ vertices touch every edge.

### 8.2 Short Answers

> [!NOTE]
>
> **Q. The $\boldsymbol{k}$-SPANNING TREE problem. Input: An undirected graph $\boldsymbol{G = (V, E)}$. Output: A spanning tree of $\boldsymbol{G}$ in which each node has degree $\boldsymbol{\le k}$, if such a tree exists. Show that for any $\boldsymbol{k \ge 2}$:**
>
> **(Hint: Start with $\boldsymbol{k = 2}$ and consider the relation between this problem and RUDRATA PATH, i.e., Hamiltonian path.)** *(P NP tutorial, DPV 8.12)*
>
> **(a) $\boldsymbol{k}$-SPANNING TREE is a search problem, i.e., it is in NP.**
>
> Certificate: the tree. Check that its edges are in $E$, that it is connected with $\lvert V \rvert - 1$ edges, and that every degree is $\le k$: polynomial.
>
> **(b) $\boldsymbol{k}$-SPANNING TREE is NP-complete.**
>
> - $k = 2$: a 2-spanning tree = a simple path that visits all nodes = a Rudrata path → NP-complete.
> - $k > 2$: reduce 2-spanning tree to $k$-spanning tree. $G'$ = $G$ + $k - 2$ new leaves at each node of $G$.
>
> <img src="assets/g12-kspanning.svg" alt="G with a Hamiltonian path, G' with k-2 new leaves hanging at every node" />
>
> Every spanning tree $T'$ of $G'$ contains all the new edges, since each is the only edge of its leaf.
>
> So $T'$ = a spanning tree $T$ of $G$ + the new edges:
>
> $$
> \deg_{T'}(v) = \deg_T(v) + (k - 2) \le k \iff \deg_T(v) \le 2
> $$
>
> → $G'$ has a $k$-spanning tree $\iff$ $G$ has a 2-spanning tree, and $G'$ is built in polynomial time.

> [!NOTE]
>
> **Q. Prove by a generalization argument that the next problems are NP-complete (the proof that they are in NP is omitted).** *(P NP tutorial, DPV 8.10)*
>
> **(a) SUBGRAPH ISOMORPHISM: Given as input two undirected graphs $\boldsymbol{G}$ and $\boldsymbol{H}$, determine whether $\boldsymbol{H}$ is a subgraph of $\boldsymbol{G}$ (that is, whether by deleting certain vertices and edges of $\boldsymbol{G}$ we obtain a graph that is, up to renaming of vertices, identical to $\boldsymbol{H}$), and if so, return the corresponding mapping of $\boldsymbol{V(H)}$ into $\boldsymbol{V(G)}$.**
>
> Generalizes **CLIQUE**: $H = K_k$. $G$ contains a $k$-clique $\iff$ $H$ is a subgraph of $G$.
>
> **(b) LONGEST PATH: Given a graph $\boldsymbol{G}$ and an integer $\boldsymbol{g}$, find in $\boldsymbol{G}$ a simple path of length $\boldsymbol{g}$.**
>
> Generalizes **RUDRATA PATH**: unit lengths and $g = n - 1$. A simple path of length $n - 1$ has $n$ vertices, so it is a Rudrata path.
>
> **(c) MAX SAT: Given a CNF formula and an integer $\boldsymbol{g}$, find a truth assignment that satisfies at least $\boldsymbol{g}$ clauses.**
>
> Generalizes **SAT**: $g = m$, the number of clauses.
>
> **(d) DENSE SUBGRAPH: Given a graph and two integers $\boldsymbol{a}$ and $\boldsymbol{b}$, find a set of $\boldsymbol{a}$ vertices of $\boldsymbol{G}$ such that there are at least $\boldsymbol{b}$ edges between them.**
>
> Generalizes **CLIQUE**: $k$ vertices with $\binom k2$ edges between them have every pair joined.
>
> $$
> a = k, \qquad b = \binom k2 = \frac{k(k-1)}{2}
> $$
>
> **(e) SPARSE SUBGRAPH: Given a graph and two integers $\boldsymbol{a}$ and $\boldsymbol{b}$, find a set of $\boldsymbol{a}$ vertices of $\boldsymbol{G}$ such that there are at most $\boldsymbol{b}$ edges between them.**
>
> Generalizes **INDEPENDENT SET**: $a = k$, $b = 0$.
>
> **(f) SET COVER: Given a set $\boldsymbol{X}$, an integer $\boldsymbol{k}$, and a collection of subsets $\boldsymbol{S_i}$ of $\boldsymbol{X}$, the problem is to identify if there exists a collection of $\boldsymbol{k}$ or less subsets whose union is $\boldsymbol{X}$.**
>
> Generalizes **VERTEX COVER**: $X = E$, and $S_v$ = the edges incident to vertex $v$. $k$ or fewer subsets cover $X$ $\iff$ their vertices touch every edge.
>
> <img src="assets/g12-setcover-vc.svg" alt="A graph with vertices 1 to 7 and edges a to h; the vertex cover 1, 3, 5 is the set cover S1, S3, S5" />
