# Lec 13.0: Coping with NP-Completeness

## Exam Facts

### Ways to Cope

- **NP-completeness is not a death certificate**: special cases may be polynomial, and exhaustive search is often fast on typical instances.
- ==**Exact**== = always a correct answer: for an optimization problem, an optimal solution.
- Exact **and polynomial on every instance** is too much to ask for: such an algorithm would prove P = NP.

| Way to cope | For | Returns | Guarantee | Time |
|---|---|---|---|---|
| **backtracking** | search problems | a solution, or "none exists" | exact | exponential in the worst case |
| **branch and bound** | optimization | the optimum | exact | exponential in the worst case |
| **approximation algorithm** | optimization | a solution within a factor of $OPT$ | the factor | polynomial |
| **local search** | optimization | a **local** optimum | none in general | moves can be exponentially many |
| **simulated annealing** | optimization | the best solution seen | none in finite time | the steps it is given |

### Backtracking

- ==**Backtracking**==: exhaustive search for a **search problem**. It rejects part of the solution space after looking at a small part of the problem, and stops at the first solution.
  - ==**subproblem**==: the problem with part of the solution fixed. Expanding it gives its **children**: it has a solution $\iff$ one of them has
  - ==**active**==: created, not discarded, and not yet expanded
  
- **`backtrack(P_0)`**:

  ```text
  active = {P0}
  while active is not empty:
      choose a subproblem P in active and remove it
      expand it into smaller subproblems P1, ..., Pk
      for each Pi:
          if test(Pi) succeeds: halt and return this solution
          if test(Pi) fails: discard Pi
          otherwise: add Pi to active
  return "no solution"
  ```

  - the subproblems form a **tree** with root $P_0$: a failed child takes its whole subtree with it, the saving over trying every solution
  
- **For SAT**, with $n$ variables and $m$ clauses:
  - **subproblem**: the clauses left after fixing some variables
    - a **true** literal removes its clause, a **false** literal is deleted from its clause
    
  - **choose**: a subproblem with a **smallest clause**. Ties: the lowest in the tree, then the one created first
  
  - **expand**: on the first variable of the first such clause, value 0 first
  
  - **test**:
  
    $$
    \text{test}(P_i) = \begin{cases}
    \text{succeed} & \text{no clause is left: every clause has a true literal}\\
    \text{fail} & \text{an empty clause } (\,)\text{: all its literals are false, a dead end}\\
    \text{uncertain} & \text{otherwise}
    \end{cases}
    $$
  
  - **why a smallest clause**: a singleton $(z)$ leaves one child only, as $z = 0$ fails at once
  
  - **cost**: $O(2^n)$ subproblems in the worst case, as the tree has depth $\le n$ with 2 children per subproblem
  
    ![image-20261223190800571](assets/image-20261223190800571.png)
  
- **The slides' run**, on DPV's formula:
  $$
  \phi = (w \lor x \lor y \lor z) \land (w \lor \bar x) \land (x \lor \bar y) \land (y \lor \bar z) \land (z \lor \bar w) \land (\bar w \lor \bar z
  $$

<img src="assets/lec13.0-backtrack-tree.png" alt="DPV Fig 9.1: the backtracking tree of phi" style="zoom:28%;" />

- In the tree:
  - $P_2$: $w = 1$ leaves $(x \lor \bar y), (y \lor \bar z), (z), (\bar z)$
  - every leaf holds an empty clause → $\phi$ is **unsatisfiable**
  - the active set, ties broken lowest in the tree:

    $$
    \{P_0\} \to \{P_1, P_2\} \to \{P_2, P_3\} \to \{P_2, P_5\} \to \{P_2\} \to \emptyset
    $$

- **2SAT is polynomial**, $O(n^2 m)$: a false literal leaves a singleton, which **forces** the next value.
  1. **free choice**: no singleton is left → branch on a variable, 2 values
  2. **forced moves**: a singleton $(\ell)$ → branch on $\ell$, and the child with $\ell$ false fails at once
  3. they end with $(\,)$ → this value of the free choice fails
  4. or with no singleton → only clauses of the input are left, satisfiable $\iff$ the input is → the other value need not be tried
  - $\le n$ free choices, 2 values each, $\le n$ forced moves per value, $O(m)$ per test

  > 3SAT: a false literal leaves 2 literals, so nothing is forced.

- **A vertex cover of size $\boldsymbol{\le k}$** in a graph $G$ with $n$ vertices and $m$ edges, $O(2^k m)$: every cover holds $u$ or $v$ of an edge $(u, v)$.
  - **expand** on an edge $(u, v)$ into $G - u$ and $G - v$, each with $k - 1$. $G - u$ = $G$ without $u$ and its edges
    $$
    VC(G,k)=VC(G-u,k-1)\vee VC(G-v,k-1)
    $$
  
  - **test**: succeed $\iff$ no edge is left. Fail $\iff$ an edge is left and $k = 0$
  
  - depth $\le k$, 2 children per subproblem, $O(m)$ work in each → polynomial for $k = O(\log n)$

### Branch and Bound

- ==**Branch and bound**==: backtracking for an **optimization problem**. A subproblem is discarded when a quick **lower bound** shows that it holds nothing cheaper than the best solution found.
  
  - ==**partial solution**==: a subproblem of an optimization problem. Its value = the minimum cost over its completions
  - ==**lower bound**== of a partial solution: a number $\le$ its value that is quick to compute
  - $\text{bestsofar}$ = the cost of the best complete solution found so far
- **`branch_and_bound(P_0)`**, for a minimization problem:

  ```text
  active = {P0}, bestsofar = infinity
  while active is not empty:
      choose a partial solution P in active and remove it
      expand it into smaller subproblems P1, ..., Pk
      for each Pi:
          if Pi is a complete solution: bestsofar = min(bestsofar, cost(Pi))
          else if lowerbound(Pi) < bestsofar: add Pi to active
          else: discard Pi
  return bestsofar
  ```

- **Exact**: a discarded child has value $\ge \text{lowerbound} \ge \text{bestsofar}$, so it holds nothing cheaper than a solution already found.

<img src="assets/lec13.0-bb-regions.png" alt="the domain of f split into regions (a) to (e) with lower bounds" style="zoom:50%;" />

- In the picture, region (e) holds a solution of cost 10:
  - (b), with $f \ge 20$, and (d), with $f \ge 12$, are discarded
  - only (a), with $f \ge 5$, and (c), with $f \ge -1$, can beat it
- **What keeps it exact**:
  - a **weaker lower bound**: still exact, it only discards less
  - the code tests a child **once**, when it is created: a kept child is still expanded after $\text{bestsofar}$ drops. DPV's run does this
  - testing it **again when it is chosen** is also exact, and discards more. The pre-lecture and HW11's solution do this

  > A **lower bound is not a cost**: the subproblem may hold no solution that cheap.
  >
  > Not exact: testing with the cost of one completion. That is an **upper** bound on the child's best solution, so a child that holds a cheaper one may be discarded.

- **Maximization**: an **upper bound**, $\text{bestsofar} = -\infty$ at the start, kept $\iff$ $\text{upperbound} > \text{bestsofar}$.

### Branch and Bound for TSP

- ==**Tour**== = Hamiltonian cycle (the slides' **simple tour**). $OPT$ = the length of a shortest tour (the slides' **TSP tour**) of $n$ cities with distances $\ge 0$.
- **`branch_and_bound` on tours**:
  - **subproblem**: a path $a \dots b$ from the start $a$, with vertex set $S$
    - $OPT(a \dots b)$ = the length of a shortest tour that contains the path $a \dots b$
    - $w$ = length, $MST(X)$ = the weight of an MST of the cities $X$
  - **choose**: depth first
  - **expand**: by one more edge, in alphabetical order
  - **test**:

    $$
    \text{test}(P_i) = \begin{cases}
    \text{new bestsofar} & \text{a complete, cheaper tour}\\
    \text{discarded} & \text{lowerbound} \ge \text{bestsofar}\\
    \text{kept} & \text{lowerbound} < \text{bestsofar}
    \end{cases}
    $$

  - **cost**: $O(n!)$ paths in the worst case, each an order of some of the other $n - 1$ cities, and $O(n^2)$ per lower bound (Prim on $V \setminus S$)
- **$\boldsymbol{OPT \ge MST(V)}$**: deleting an edge $e$ of a shortest tour leaves a spanning tree, a path.

  $$
  OPT \ge OPT - w(e) \ge MST(V)
  $$

<img src="assets/lec13.0-mst-bound.png" alt="OPT, OPT minus an edge, and the MST" style="zoom:35%;" />

- **Lower bound for TSP**, $LB(a \dots b)$ = the path + the lightest edge from each end to $V \setminus S$ + an MST of $V \setminus S$:

  $$
  \begin{aligned}
  LB(a \dots b) &= w(a \dots b) + \min_{v \in V \setminus S} w(a, v) + \min_{v \in V \setminus S} w(b, v) + MST(V \setminus S)\\
  &\le OPT(a \dots b)
  \end{aligned}
  $$

  ![image-20261223192741958](assets/image-20261223192741958.png)

  1. the tour leaves $b$ for some $c \in V \setminus S$, runs a path $c \dots d$ through all of $V \setminus S$, and returns from $d$ to $a$:
     $$
     OPT(a \dots b) = w(a \dots b) + w(b, c) + w(c \dots d) + w(d, a)
     $$
  
  2. each part is priced as cheaply as possible, separately:
  
     $$
     \begin{aligned}
     w(b, c) &\ge \min_{v \in V \setminus S} w(b, v) && (c \in V \setminus S)\\
     w(c \dots d) &\ge MST(V \setminus S) && (\text{a path through all of } V \setminus S)\\
     w(d, a) &\ge \min_{v \in V \setminus S} w(a, v) && (d \in V \setminus S)
     \end{aligned}
     $$

<img src="assets/lec13.0-lower-bound.png" alt="the partial path a to b in S, its completion through V minus S, and the MST of V minus S" style="zoom:45%;" />

> The slides write "2 lightest edges of cut" for the 2 middle terms. HW11's solution takes one edge at each end, as here.
>
> The 2 lightest edges of the whole cut $(S, V \setminus S)$ are also a lower bound, never larger for $b \ne a$. The slides' example: path 10, $MST(V \setminus S) = 20$, cut edges 2 and 4 at $a$ and 8 at $b$. The slides' 36 against 40 here:
>
> $$
> 10 + 2 + 4 + 20 = 36 \;<\; 10 + 2 + 8 + 20 = 40
> $$

- **DPV's run**: start at A, children in alphabetical order, depth first. A box holds the bound, red = discarded.

<img src="assets/g13-bb-dpv.svg" alt="DPV Fig 9.2: the graph with its optimal tour, and the branch and bound tree" style="zoom:85%;" />

- In the tree:
  - the root's children:

    $$
    \begin{aligned}
    LB(AB) &= 2 + 1 + 1 + 6 = 10 && (AF,\ BC,\ MST(\{C, \dots, H\}))\\
    LB(AF) &= 1 + 1 + 1 + 5 = 8 && (AH,\ FE,\ MST \text{ of the rest})\\
    LB(AH) &= 1 + 1 + 1 + 5 = 8 && (AF,\ HG,\ MST \text{ of the rest})
    \end{aligned}
    $$

  - the first complete tour, A-B-C-D-E-F-G-H-A, costs 11 → $\text{bestsofar} = 11$: the first tour is not the optimum
  - ✅ **A-F-E-B-C-D-G-H-A, cost 8**
  - **28** partial solutions are considered, against $7! = 5040$ orders
  - A-H was kept while $\text{bestsofar} = \infty$, so it is still expanded
    - tested again when chosen: A-B-C-H ($14 \ge 11$) and A-H ($8 \ge 8$) are discarded: 25 partial solutions, the same optimum

> DPV's figure prints 12 for A-F-E-D and 14 for A-H-C: both are 13. The slides print 10 for A-H: it is 8.

### Local Search

- ==**Local search**==: start at any solution and **move to a cheaper neighbor** until there is none.

  ```text
  local_search(s):                  # s = any initial solution
      while some s' in the neighborhood of s has cost(s') < cost(s):
          s = s'
      return s
  ```

  - ==**neighborhood**== of $s$: the solutions one move away. Choosing it is the design decision
  - ==**local optimum**==: a solution with no cheaper neighbor
  - every $s$ is a feasible solution
- **It always stops**: every move strictly lowers the cost, so no solution comes back, and there are finitely many solutions.
- **It returns a local optimum**, with no guarantee in general.
  - the result depends on the start and on the neighbors chosen
  - it often works well: on the slides, 3-change from a random tour ends after 3 moves
  - an **exact** local search always returns an optimal solution

| Problem | One move | # of moves | A local optimum |
|---|---|---|---|
| TSP, 2-change | 2 non-adjacent tour edges replaced | can be exponential | has no approximation ratio |
| TSP, 3-change | up to 3 tour edges replaced | can be exponential | is a 2-change local optimum too |
| graph partitioning | a vertex of $A$ and one of $B$ swap sides | $\le m$ | may not be optimal |
| min cut | one vertex switches sides | $\le m$ | may not be optimal |
| **MST** | an edge swap $T + e - e'$ | $\le (n - 1)m$ | is **always an MST** |

- In the table, $n$ = # of vertices, $m$ = # of edges, and $T + e - e'$ = the spanning tree $T$ plus an edge $e$, minus another edge $e'$ of the cycle that $e$ closes.
  - graph partitioning, min cut: every move removes at least 1 crossing edge, and there are at most $m$
  - MST, no cheaper swap left: every $e \notin T$ is a heaviest edge of the cycle of $T + e$ → $T$ is an MST (cycle property)
  - MST, # of moves: rank the edges by weight, $1, \dots, m$. A swap lowers the sum of the ranks in $T$, at most $(n - 1)m$, by $\ge 1$

- **2-change** for TSP on $n$ cities:
  - **2 tours never differ in exactly 1 edge**: their $n - 1$ shared edges form a path through all $n$ cities, and only one edge closes it → the smallest move changes **2 edges**
  - **$\boldsymbol{\frac{n(n-3)}{2}}$ neighbors**: 2 non-adjacent edges out of $n$, each pair reconnected in exactly one other way

    $$
    \binom{n}{2} - n = \frac{n(n - 3)}{2} = O(n^2)
    $$

<img src="assets/lec13.0-2change.png" alt="a 2-change: two tour edges replaced by two others" style="zoom:45%;" />

> Not exact: 5 cities, every distance 1 except $bd = cd = ce = 2$. The tour $abcde$ costs 6 and has no cheaper neighbor, yet $acbed$ costs 5.

- **3-change**: up to 3 edges replaced, $O(n^3)$ neighbors, every 2-change among them.
  - every 3-change local optimum is a 2-change local optimum
  - a 2-change local optimum can still improve by a 3-change
  - larger neighborhoods: **better local optima, more time per move**
    - all tours as neighbors: exact, but one move scans $\frac{(n-1)!}{2}$ tours

<img src="assets/lec13.0-3change.png" alt="a 2-change local optimum, improved by a 3-change" style="zoom:45%;" />

> 3-change is not exact either: 6 cities, every distance 1 except $ad = be = cf = bd = ce = cd = 2$. The tour $abcdef$ costs 7 with no cheaper 3-change neighbor, yet $acbfde$ costs 6.

- ==**Graph partitioning**==: split $V$ into 2 halves $A$, $B$ with as few crossing edges as possible. NP-hard.
  - the slides' graph of 8 vertices: a move swaps one vertex of $A$ with one of $B$, so $4 \times 4 = 16$ neighbors
  - local search **stops at a local optimum, cut = 4**, where all 16 swaps are worse
  - the optimum, cut = 3, needs **first going up** to cut = 5 (swap the vertices 4 ↔ 5), then one more swap (3 ↔ 6)

<img src="assets/lec13.0-partition.png" alt="graph partitioning: cut 8, local optimum 4, up to 5, optimum 3" style="zoom:22%;" />

- **To do better** than one local optimum:
  1. **many random starts**: if each reaches a good local optimum with probability $p$, independently, $O(\frac 1p)$ starts likely find one

     $$
     \Pr[\text{all } k \text{ starts miss}] = (1 - p)^k \le e^{-pk}
     $$

     - larger instances: the ratio of bad to good local optima often grows, sometimes exponentially → a few restarts are not enough

  2. **a larger neighborhood**: more time per move
  3. **uphill moves**: simulated annealing

### Simulated Annealing

- ==**Simulated annealing**==: local search that **sometimes moves uphill**, to leave bad local optima. $T$ = the ==**temperature**==, lowered gradually.

  ```text
  simulated_annealing(s):           # s = any initial solution
      repeat for the steps given:
          s' = a random solution in the neighborhood of s
          delta = cost(s') - cost(s)
          
          if delta < 0: s = s'
          else: s = s' with probability e^(-delta/T)
          
          lower T a little
      return the best s seen
  ```
  
  $$
  \Pr[\text{move to } s'] = \begin{cases}
  1 & \Delta < 0\\
  e^{-\Delta / T} & \Delta \ge 0
  \end{cases}
  \qquad \Delta = \text{cost}(s') - \text{cost}(s)
  $$
  
  - a neighbor that is worse by more is accepted less often
  - the **best solution seen** is returned, not the last one: the last moves may have gone uphill

<img src="assets/lec13.0-annealing.png" alt="a cost landscape: uphill moves escape two local optima on the way to the global minimum" style="zoom:45%;" />

- In the picture, uphill moves escape 2 local optima on the way to the global minimum.
- **The temperature**:

  $$
  \begin{cases}
  T \text{ very large} & \text{almost every move is accepted: a random walk}\\
  T \text{ near } 0 & \text{almost never uphill: local search}
  \end{cases}
  $$

  - cooled too fast: **frozen in a bad local optimum**
  - cooled too slowly: many steps wasted
- **Theorem**, with $f(x)$ = the cost of the solution $x$:
  - fixed $T$, $t \to \infty$ steps, every solution with equally many neighbors: the current solution is $x$ with probability

    $$
    \pi_T(x) \propto e^{-\frac{f(x)}{T}}
    $$

    - a cheaper solution is more likely
  - cooled slowly enough, with a constant $C$ large enough (it grows with the depth of the deepest local minimum) → the **global optimum with probability 1**:

    $$
    T(t) \to 0, \quad T(t) \ge \frac{C}{\log(1 + t)} \implies \Pr[\text{the current solution is optimal}] \to 1
    $$

## 1. Coping with NP-Completeness

### 1.1 True or False

> [!NOTE]
>
> **Q. An NP-complete problem. $\boldsymbol{\Pi}$ is NP-complete, and you have to solve it. True or false?** *(slides, Stanford online, Berkeley CS170)*
>
> **(a) There is no point in trying to solve the instances of $\boldsymbol{\Pi}$ that matter to you.**
>
> ❌: NP-completeness is not a death certificate: special cases may be polynomial, and exhaustive search is often fast on typical instances.
>
> **(b) Thousands of scientists have also failed to find a polynomial algorithm for $\boldsymbol{\Pi}$.**
>
> ✅: a polynomial algorithm for $\Pi$ would solve every problem in NP, and none is known.
>
> **(c) Do not aim at an algorithm that is exact and polynomial on every instance.**
>
> ✅: it would prove $\text{P} = \text{NP}$.
>
> **(d) Backtracking solves every problem in NP in polynomial time.**
>
> ❌: it is exact, but exponential in the worst case.
>
> **(e) DP only gives exact algorithms, so it is no use for $\boldsymbol{\Pi}$.**
>
> ❌: knapsack is NP-complete, yet its DP is exact in pseudo-polynomial time, and on rounded values it gives an approximation within any factor $1 - \varepsilon$.
>
> **(f) An approximation algorithm is polynomial and within a guaranteed factor of $\boldsymbol{OPT}$.**
>
> ✅: this is its definition.
>
> **(g) Local search gives the same kind of guarantee.**
>
> ❌: it returns a **local** optimum, with no guarantee in general.

## 2. Backtracking

### 2.1 True or False

> [!NOTE]
>
> **Q. Backtracking for SAT. Choose a subproblem with a smallest clause, expand it on a variable of that clause, value 0 first. $\boldsymbol{n}$ variables, $\boldsymbol{m}$ clauses. True or false?** *(slides, DPV 9.1)*
>
> **(a) Setting $\boldsymbol{x = 1}$ removes every clause that contains $\boldsymbol{\bar x}$.**
>
> ❌: it removes the clauses that contain $x$, and deletes $\bar x$ from the others.
>
> **(b) A subproblem with an empty clause fails.**
>
> ✅: all the literals of that clause are false.
>
> **(c) A subproblem with no clause left succeeds.**
>
> ✅: every clause got a true literal.
>
> **(d) Backtracking tests all $\boldsymbol{2^n}$ assignments of every formula.**
>
> ❌: a failed child takes its whole subtree with it. With a clause $(x_1 \lor x_2)$, the subproblem $x_1 = x_2 = 0$ fails at once: a quarter of the assignments is never tested.
>
> **(e) In the worst case it creates $\boldsymbol{O(2^n)}$ subproblems.**
>
> ✅: the tree has depth at most $n$, with 2 children per subproblem.
>
> **(f) A singleton clause $\boldsymbol{(z)}$ is a good clause to expand on.**
>
> ✅: the child $z = 0$ fails at once, so only one child is left.
>
> **(g) On 2SAT this rule makes it polynomial.**
>
> ✅: a false literal leaves a singleton clause, which forces the next value, and once no singleton is left the other value need not be tried: $O(n^2 m)$.
>
> **(h) On 3SAT it is polynomial for the same reason.**
>
> ❌: a false literal leaves a clause of 2 literals: nothing is forced.

> [!NOTE]
>
> **Q. A vertex cover of size at most $\boldsymbol{k}$. $\boldsymbol{G}$ has $\boldsymbol{n}$ vertices and $\boldsymbol{m}$ edges. $\boldsymbol{G - u}$ = $\boldsymbol{G}$ without the vertex $\boldsymbol{u}$ and its edges. True or false?** *(Stanford online)*
>
> **(a) For an edge $\boldsymbol{(u, v)}$, every vertex cover holds $\boldsymbol{u}$ or $\boldsymbol{v}$.**
>
> ✅: else the edge $(u, v)$ is not covered.
>
> **(b) $\boldsymbol{G}$ has a cover of size $\boldsymbol{\le k}$ $\boldsymbol{\iff}$ $\boldsymbol{G - u}$ or $\boldsymbol{G - v}$ has a cover of size $\boldsymbol{\le k - 1}$.**
>
> ✅: by (a) a cover holds $u$ or $v$. Take it, and the other $\le k - 1$ vertices cover the edges that are left.
>
> <img src="assets/g130q-vc-b.svg" alt="The path a, u, v, b with k = 2. Taking u leaves the edge vb, taking v leaves the edge au: each needs 1 more vertex" />
>
> **(c) Backtracking on (b) takes $\boldsymbol{O(2^k m)}$.**
>
> ✅: the tree has depth at most $k$ with 2 children per subproblem, and $O(m)$ work in each.
>
> **(d) For $\boldsymbol{k = \Theta(\log n)}$ this is polynomial.**
>
> ✅: the factor $2^k$ is then polynomial in $n$:
>
> $$
> k \le c \log_2 n \implies 2^k \le n^c
> $$
>
> **(e) Alice tries every set of $\boldsymbol{k}$ vertices instead. Polynomial for $\boldsymbol{k = \Theta(\log n)}$.**
>
> ❌: she tries $\binom nk$ sets, which is not polynomial for a logarithmic $k$:
>
> $$
> \binom nk \ge \Big(\frac nk\Big)^k = n^{\Theta(\log n)} \qquad (k = \Theta(\log n))
> $$
>
> **(f) Her search is polynomial for a constant $\boldsymbol{k}$.**
>
> ✅: $O(n^k)$ sets, $O(m)$ to check each.
>
> **(g) The same branching finds an independent set of size $\boldsymbol{\ge k}$ in $\boldsymbol{O(2^k m)}$.**
>
> ❌: an independent set misses $u$ or $v$, but leaving a vertex out does not lower $k$: the depth can reach $n$. No polynomial algorithm is known for a logarithmic $k$.
>
> **(h) For a constant $\boldsymbol{k}$, an independent set of size $\boldsymbol{\ge k}$ is found in polynomial time.**
>
> ✅: try every set of $k$ vertices: $O(n^k)$ sets, $O(k^2)$ to check each.

### 2.2 Short Answers

> [!NOTE]
>
> **Q. Draw the computation tree when doing backtracking as in Fig. 9.1 in DPV, for the formula**
>
> $$
> \phi = (\bar w \lor x \lor y \lor z) \land (\bar w \lor \bar x) \land (x \lor y) \land (y \lor \bar z) \land (z \lor w) \land (w \lor \bar z)
> $$
>
> **Is $\boldsymbol{\phi}$ satisfiable? Repeat the construction as in Fig. 9.1 following the algorithm below the figure of DPV.** *(HW11, 2024 HW11)*
>
> ✅ satisfiable: **$\boldsymbol{w = 1}$, $\boldsymbol{x = 0}$, $\boldsymbol{y = 1}$**, $z$ either value.
>
> <img src="assets/g13-backtrack-hw11.svg" alt="backtracking tree of the HW11 formula" style="zoom:80%;" />
>
> - $P_0$: every clause has 2 or more literals → branch on $w$, from $(\bar w \lor \bar x)$.
> - $P_1$ ($w = 0$): singletons $(z)$, $(\bar z)$ → branch on $z$: both children hold $(\,)$.
> - $P_2$ ($w = 1$): singleton $(\bar x)$ → branch on $x$: $x = 1$ fails at once.
> - $P_5$ ($x = 0$): singleton $(y)$ → $y = 0$ fails, $y = 1$ leaves no clause: **succeed**.

> [!NOTE]
>
> **Q. In the backtracking algorithm for SAT, suppose that we always choose a subproblem (CNF formula) that has a clause that is as small as possible; and we expand it along a variable that appears in this small clause. Show that this is a polynomial-time algorithm in the special case in which the input formula has only clauses with two literals (that is, it is an instance of 2SAT).** *(DPV 9.1)*
>
> A false literal leaves a singleton clause, the smallest one, so it **forces** the next branch.
>
> - $n$ variables, $m$ clauses, $F$: a subproblem with 2-literal clauses only, such as the input
>
> 1. **free choice**: branch on a variable of $F$, 2 values
> 2. **forced moves**: a singleton $(\ell)$ → the next branch is on $\ell$, and the child with $\ell$ false holds $(\,)$: it fails at once
> 3. they end with $(\,)$ → this value fails, or with no singleton → every clause is satisfied or untouched, the untouched ones are $F' \subseteq F$:
>
>    $$
>    \begin{aligned}
>    F \text{ satisfiable} &\implies F' \text{ satisfiable} && (F' \subseteq F)\\
>    F' \text{ satisfiable} &\implies F \text{ satisfiable} && (\text{add the values fixed so far})
>    \end{aligned}
>    $$
>
>    → the other value need not be tried, only $F'$ stays active.
>
> Each choice and each move fixes a new variable → at most $n$ free choices, 2 values each, $n$ forced moves per value, each test $O(m)$:
>
> $$
> O(n \cdot 2n \cdot m) = O(n^2 m)
> $$
>
> > DPV's search as printed keeps the other value active. On an unsatisfiable formula it can then redo the same part under both values of every free choice, exponentially often.

## 3. Branch and Bound

### 3.1 True or False

> [!NOTE]
>
> **Q. Branch and bound. Minimization. $\boldsymbol{\text{bestsofar}}$ = the cost of the best complete solution found so far. True or false?** *(slides, pre-lecture)*
>
> **(a) A subproblem with lower bound 15 holds a tour of cost 15.**
>
> ❌: the bound only says that none of its tours is cheaper. In the 5 cities of the short answers below, A-D has bound 15 and its best tour costs 16.
>
> **(b) The first complete tour found is the optimum.**
>
> ❌: DPV's run finds a tour of cost 11 first, and the optimum is 8.
>
> **(c) A subproblem with lower bound = bestsofar must still be expanded.**
>
> ❌: it holds nothing cheaper than the solution already found, so discarding it is safe.
>
> **(d) A weaker lower bound may give a wrong optimum.**
>
> ❌: still exact: a discarded child still holds nothing better than bestsofar. A weaker bound only discards less.
>
> **(e) Alice tests with the cost of one completion of the path, e.g. nearest neighbor. Still exact.**
>
> ❌: that is an **upper** bound on the child's best tour: a child that holds a cheaper tour may be discarded.
>
> **(f) Bob tests a subproblem again when it is chosen. Still exact.**
>
> ✅: he discards more, but never a subproblem that holds something cheaper than bestsofar. DPV's run: 25 partial solutions instead of 28.
>
> **(g) For maximization: an upper bound, and a child is kept $\boldsymbol{\iff}$ upperbound > bestsofar.**
>
> ✅: the mirror image.
>
> **(h) Branch and bound is polynomial.**
>
> ❌: exponential in the worst case.

> [!NOTE]
>
> **Q. The lower bound for TSP. A path $\boldsymbol{a \dots b}$ from the start $\boldsymbol{a}$, with vertex set $\boldsymbol{S \ne V}$, in a graph with $\boldsymbol{n}$ vertices. True or false?** *(slides, Berkeley CS170)*
>
> **(a) A shortest tour never costs less than an MST of all the cities, for distances $\boldsymbol{\ge 0}$.**
>
> ✅: the tour minus an edge is a spanning tree.
>
> **(b) With positive distances the MST is strictly lighter.**
>
> ✅: the deleted edge $e$ has $w(e) > 0$:
>
> $$
> MST \le OPT - w(e) < OPT
> $$
>
> **(c) Every tour that contains the path leaves $\boldsymbol{b}$ to a vertex outside $\boldsymbol{S}$, and returns to $\boldsymbol{a}$ from one.**
>
> ✅: it must still visit all of $V \setminus S$, and the path already uses the other edges at its inner vertices.
>
> **(d) Its part inside $\boldsymbol{V \setminus S}$ costs at least $\boldsymbol{MST(V \setminus S)}$.**
>
> ✅: a path through all of $V \setminus S$ is a spanning tree of $V \setminus S$.
>
> **(e) The lightest edge from $\boldsymbol{a}$ to $\boldsymbol{V \setminus S}$ and the lightest from $\boldsymbol{b}$ to $\boldsymbol{V \setminus S}$ may be added.**
>
> ✅: the tour uses one such edge at each end, and each costs at least the lightest one.
>
> **(f) Alice adds the 2 lightest edges of the whole cut $\boldsymbol{(S, V \setminus S)}$ instead. A lower bound.**
>
> ✅: the tour crosses the cut twice. But for $b \ne a$ this bound is never larger than (e): the slides' example gives 36 against 40.
>
> **(g) Bob uses $\boldsymbol{MST(V)}$ for every subproblem. A lower bound.**
>
> ✅: but it is the same number for every subproblem, so it tells none apart.
>
> $$
> OPT(a \dots b) \ge OPT \ge MST(V)
> $$
>
> **(h) Carol uses $\boldsymbol{w(a \dots b) + MST(V)}$. A lower bound.**
>
> ❌: the path is counted twice. $K_4$ with every distance 1 and a path of 2 edges: $2 + 3 = 5$, but the tour costs 4.
>
> <img src="assets/g130q-lb-h.svg" alt="K_4 with unit distances: the path a, b, c of cost 2, and the tour a, b, c, d of cost 4" />
>
> **(i) The bound of (e) costs $\boldsymbol{O(n^2)}$.**
>
> ✅: Prim on $V \setminus S$.

### 3.2 Short Answers

> [!NOTE]
>
> **Q. Use branch and bound as in Figure 9.2 in DPV to find a solution for TSP for the graph where the thick lines have length 2 and the thin lines length 1.** *(HW11, 2024 HW11)*
>
> <img src="assets/hw11-tsp-graph.png" alt="HW11 graph on A, B, C, D, E, G: thick edges weigh 2, thin edges 1" style="zoom:45%;" />
>
> ✅ **A-B-G-D-E-C-A, cost 6**: all its 6 edges are thin, and no tour of 6 edges costs less.
>
> Start at A, children in alphabetical order, depth first:
>
> <img src="assets/g13-bb-hw11.svg" alt="branch and bound tree of the HW11 graph" style="zoom:85%;" />
>
> $$
> \begin{aligned}
> LB(AB) &= 1 + 1 + 1 + 3 = 6 && (AC,\ BG,\ MST\ CE, ED, DG)\\
> LB(AC) &= 1 + 1 + 1 + 3 = 6 && (AB,\ CE,\ MST\ BG, GD, DE)\\
> LB(AG) &= 2 + 1 + 1 + 4 = 8 && (AB,\ GB,\ MST\ CE, ED, BC)
> \end{aligned}
> $$
>
> - Tours in the order found: A-B-C-D-E-G-A **10**, A-B-C-E-D-G-A **8**, A-B-G-D-E-C-A **6**.
> - A-C and A-G were kept while $\text{bestsofar} = \infty$: they are expanded, and every child has a bound $\ge 6$.
>
> > The official solution writes a bound as path + 2 edges + MST: $1 + 2 + 3 = 6$ for A-B. It prints 7 for A-B-C and 5 for A-B-G-D, which are 8 and 6.
> >
> > It skips A-B-C-E-D, so its tour of cost 8 is A-B-G-E-D-C-A.
> >
> > It tests A-C (6) and A-G (8) again when they are chosen, and does not expand them.

> [!NOTE]
>
> **Q. Five cities with the road costs below. A tour starts at A, visits every city once and returns to A.** *(pre-lecture)*
>
> <img src="assets/g13-prelec-cities.svg" alt="five cities A to E with their road costs" style="zoom:80%;" />
>
> **(a) Is there a tour costing at most 16? Next we expand A-B, giving A-B-C, A-B-D and A-B-E. Which of them can be discarded already?**
>
> A-B-E already costs more than 16, and more roads only add cost → **discard**:
>
> $$
> 10 + 7 = 17 > 16
> $$
>
> A-B-C (14) and A-B-D (16) stay uncertain.
>
> ✅ A-D-B-C-E-A, found once every path from A-B and A-C exceeds 16:
>
> $$
> 2 + 6 + 4 + 3 + 1 = 16
> $$
>
> **(b) A-C-E-D costs exactly 16. Does the test succeed?**
>
> ❌: B is still missing, and then the way back to A. The full tour A-C-E-D-B-A costs 32.
>
> **(c) Now the cheapest tour. You have travelled A-D. Any way of finishing must leave D, connect B, C and E, and go home to A, each priced as cheaply as possible:**
>
> $$
> LB = \underbrace{2}_{A\text{-}D} + \underbrace{5}_{D\text{-}E} + \underbrace{7}_{B\text{-}C,\ C\text{-}E} + \underbrace{1}_{E\text{-}A} = 15
> $$
>
> **Is there necessarily a tour starting A-D that costs exactly 15?**
>
> ❌: a **lower bound** only says that no tour starting A-D costs less than 15. Here E is used 3 times, which no tour can do. The best is A-D-B-C-E-A, cost 16.
>
> **(d) Branch and bound has found the full tours 29 and 24. A-B-D has lower bound 25. What do we do with it?**
>
> **Discard** it when it is chosen: its lower bound $25 \ge \text{bestsofar} = 24$. The same holds for A-B-E (31).
>
> **(e) After A-D-B-C-E-A (16), A-E has lower bound 16 and was never explored. Must we explore it?**
>
> ❌: its lower bound $16 \ge \text{bestsofar} = 16$ → discard it when it is chosen. The cheapest tour costs **16**, found without checking all 24 orders.

## 4. Local Search

### 4.1 True or False

> [!NOTE]
>
> **Q. 2-change local search for TSP. $\boldsymbol{n}$ cities, all distances given. A move goes to a cheaper 2-change neighbor. The search stops when there is none. True or false?** *(slides, Stanford online)*
>
> **(a) 2 tours can differ in exactly 1 edge.**
>
> ❌: their $n - 1$ shared edges form a path through all the cities, and only one edge closes it.
>
> <img src="assets/g130q-ls-a.svg" alt="4 cities: the path a, b, c, d and the one edge da that closes it into a tour" />
>
> **(b) A tour has $\boldsymbol{\frac{n(n-3)}{2}}$ 2-change neighbors.**
>
> ✅: one new tour for each pair of non-adjacent tour edges:
>
> $$
> \binom n2 - n = \frac{n(n - 3)}{2}
> $$
>
> **(c) The search always stops.**
>
> ✅: every move lowers the cost, and there are finitely many tours.
>
> **(d) It stops at a shortest tour.**
>
> ❌: at a **local** optimum. 5 cities, every distance 1 except $bd = cd = ce = 2$: $abcde$ costs 6 with no cheaper neighbor, yet $acbed$ costs 5.
>
> <img src="assets/g130q-ls-d.svg" alt="5 cities, the distances bd, cd, ce are 2 and all others 1: the tour abcde of cost 6 and the tour acbed of cost 5" />
>
> **(e) It stops after polynomially many moves.**
>
> ❌: 2-change can take exponentially many moves.

> [!NOTE]
>
> **Q. Better local optima. 2-change local search for TSP stopped at a tour that is not a shortest one. True or false?** *(slides, pre-lecture, Stanford online, DPV 9.10)*
>
> **(a) Another start can end at a cheaper tour.**
>
> ✅: the 6 cities of the short answer below: from ABEFDC it ends at 28, from ABCDEF at 26.
>
> **(b) From the same start, another choice among the cheaper neighbors can end elsewhere.**
>
> ✅: ACFBDE (30) has the cheaper neighbors AEDBCF (26) and ADBFCE (28), and both are local optima.
>
> **(c) Alice runs it from 2 starts and keeps the cheaper tour. Exact.**
>
> ❌: from ABEFDC and from ADECBF it ends at 28 both times.
>
> **(d) $\boldsymbol{k}$ random starts, each good with probability $\boldsymbol{p}$, all miss with probability $\boldsymbol{\le e^{-pk}}$.**
>
> ✅: the starts are independent, so the probabilities of missing multiply:
>
> $$
> \Pr[\text{all } k \text{ miss}] = (1 - p)^k \le e^{-pk} \qquad (1 - p \le e^{-p})
> $$
>
> **(e) Bob uses 3-change. His local optima are 2-change local optima.**
>
> ✅: every 2-change is a 3-change.
>
> **(f) Bob's search can leave a 2-change local optimum.**
>
> ✅: ADBFCE (28) has the 3-change neighbor AEDBCF (26).
>
> <img src="assets/g130q-ls-f.svg" alt="From ADBFCE the edges AD, BF, CE of total 15 go out and the edges FA, ED, BC of total 13 come in: the tour AEDBCF of cost 26" />
>
> **(g) Bob's search is exact.**
>
> ❌: 6 cities, every distance 1 except $ad = be = cf = bd = ce = cd = 2$: $abcdef$ costs 7 with no cheaper 3-change neighbor, yet $acbfde$ costs 6.
>
> **(h) Carol takes all tours as the neighborhood. Exact, with polynomial-time moves.**
>
> ❌: exact, but a single move scans all $\frac{(n-1)!}{2}$ tours.

> [!NOTE]
>
> **Q. Minimum cut by local search. Start from any cut $\boldsymbol{(A, B)}$ with both sides nonempty. A move switches one vertex to the other side if this strictly lowers the number of crossing edges. $\boldsymbol{m}$ edges. True or false?** *(Stanford online)*
>
> **(a) It stops after at most $\boldsymbol{m}$ moves.**
>
> ✅: every move removes at least 1 crossing edge, and there are at most $m$.
>
> **(b) It returns a minimum cut.**
>
> ❌: below, no single switch lowers the 3 crossing edges, yet the cut around $z$ has 1.
>
> <img src="assets/g130q-mc-b.svg" alt="2 triangles joined by 3 disjoint edges, and z hanging off the first: a local optimum with 3 crossing edges, while the cut around z has 1" />
>
> **(c) It returns a cut with at most twice the minimum number of crossing edges.**
>
> ❌: the graph of (b): 3 against 1.
>
> **(d) A polynomial bound on its moves would imply $\boldsymbol{\text{P} = \text{NP}}$.**
>
> ❌: (a) is such a bound, and a minimum cut is found in polynomial time anyway, by max flow.
>
> **(e) Swapping a vertex of $\boldsymbol{A}$ with one of $\boldsymbol{B}$ instead, it solves graph partitioning exactly.**
>
> ❌: the slides' graph: it stops at 4 crossing edges, and the optimum is 3.

### 4.2 Short Answers

> [!NOTE]
>
> **Q. Six cities, A to F, with these costs. Start with a full tour. A 2-change removes two roads and adds two others so that it is a tour again. The neighborhood is all 9 tours one 2-change away. Move to the cheapest neighbor if it is cheaper than the current tour, otherwise stop.** *(pre-lecture, (c) DPV 9.10(a))*
>
> | | A | B | C | D | E | F |
> |---|---|---|---|---|---|---|
> | A | 0 | 15 | 13 | 7 | 2 | 3 |
> | B | 15 | 0 | 7 | 6 | 3 | 1 |
> | C | 13 | 7 | 0 | 14 | 7 | 5 |
> | D | 7 | 6 | 14 | 0 | 3 | 8 |
> | E | 2 | 3 | 7 | 3 | 0 | 15 |
> | F | 3 | 1 | 5 | 8 | 15 | 0 |
>
> **(a) The first start runs ABEFDC (68) → ACDFBE (41) → ADCFBE (32) → ADBFCE (28). No neighbor of ADBFCE is cheaper than 28. What does local search do now?**
>
> It **stops**: ADBFCE has no cheaper neighbor, a **local optimum**.
>
> **(b) Was 28 the cheapest tour?**
>
> ❌: from ABCDEF (57) it runs to AEDCBF (30), then AEDBCF (26). **The result depends on the start**, so run it from many starts.
>
> **(c) Let us call a local search algorithm exact when it always produces the optimum solution. Show that the 2-change local search algorithm for the TSP is not exact.**
>
> ADBFCE is a 2-change local optimum of cost 28, but AEDBCF costs 26.

> [!NOTE]
>
> **Q. Local search for minimum spanning trees. Consider the set of all spanning trees (not just minimum ones) of a weighted, connected, undirected graph $\boldsymbol{G = (V, E)}$. Adding an edge $\boldsymbol{e}$ to a spanning tree $\boldsymbol{T}$ creates an unique cycle, and subsequently removing any other edge $\boldsymbol{e' \ne e}$ from this cycle gives back a different spanning tree $\boldsymbol{T'}$. We will say that $\boldsymbol{T}$ and $\boldsymbol{T'}$ differ by a single edge swap $\boldsymbol{(e, e')}$ and that they are neighbors.** *(DPV 9.5)*
>
> **(a) Show that it is possible to move from any spanning tree $\boldsymbol{T}$ to any other spanning tree $\boldsymbol{T'}$ by performing a series of edge-swaps, that is, by moving from neighbor to neighbor. At most how many edge-swaps are needed?**
>
> - $n = \lvert V \rvert$, $m = \lvert E \rvert$
>
> Take $e \in T' - T$. The cycle of $T + e$ has an edge $e' \notin T'$, as $T'$ holds no cycle. The swap $(e, e')$ lowers $\lvert T' - T \rvert$ by 1 → at most
>
> $$
> \lvert T' - T \rvert \le n - 1 \text{ swaps}
> $$
>
> **(b) Show that if $\boldsymbol{T'}$ is an MST, then it is possible to choose these swaps so that the costs of the spanning trees encountered along the way are nonincreasing.**
>
> 1. take $e' \in T - T'$: a heaviest edge of the cycle of $T' + e'$, as no swap makes the MST $T'$ lighter
> 2. that cycle crosses back between the 2 parts of $T - e'$ at an edge $e \in T' - T$, with $w(e) \le w(e')$
> 3. $T + e - e'$ is a spanning tree, no heavier, one edge closer to $T'$
>
> <img src="assets/g13-mst-swap-b.svg" alt="T minus e' splits T in 2 parts; the cycle of T' + e' crosses back at e in T'" style="zoom:80%;" />
>
> **(c) Consider the following local search algorithm which is given as input an undirected graph $\boldsymbol{G}$.**
>
> ```text
> Let T be any spanning tree of G
> while there is an edge-swap (e, e') which reduces cost(T):
>     T = T + e - e'
> return T
> ```
>
> **Show that this procedure always returns a minimum spanning tree. At most how many iterations does it take?**
>
> 1. at the end no swap reduces the cost → every $e \notin T$ is a heaviest edge of the cycle of $T + e$
> 2. these edges are not needed (cycle property, Lec 9.1) → an MST lies in $T$ → $T$ is an MST
>
> Rank the edges by weight, $1, \dots, m$. A swap trades an edge for a strictly lighter one → the sum of the ranks in $T$, at most $(n - 1)m$, drops by $\ge 1$ → at most
>
> $$
> (n - 1)m \text{ iterations}
> $$

## 5. Simulated Annealing

### 5.1 True or False

> [!NOTE]
>
> **Q. Simulated annealing. $\boldsymbol{\Delta = \text{cost}(s') - \text{cost}(s)}$ for a random neighbor $\boldsymbol{s'}$ of the current solution $\boldsymbol{s}$, at temperature $\boldsymbol{T}$. True or false?** *(slides, pre-lecture)*
>
> **(a) A cheaper neighbor is always accepted.**
>
> ✅: $\Delta < 0$ is accepted with probability 1.
>
> **(b) A worse neighbor is never accepted.**
>
> ❌: it is accepted with probability $e^{-\Delta / T}$.
>
> **(c) At the same $\boldsymbol{T}$, a neighbor that is worse by more is accepted less often.**
>
> ✅: $e^{-\Delta / T}$ falls as $\Delta$ grows.
>
> **(d) With $\boldsymbol{T}$ very large it behaves like local search.**
>
> ❌: almost every move is accepted: a random walk. Local search is $T$ near 0.
>
> **(e) It returns the solution it ends at.**
>
> ❌: the best solution seen: the last moves may have gone uphill.
>
> **(f) Cooling faster only saves time.**
>
> ❌: cooled too fast, it freezes in a bad local optimum.
>
> **(g) With $\boldsymbol{T(t) \ge \frac{C}{\log(1 + t)}}$ and $\boldsymbol{T(t) \to 0}$ it is at an optimal solution with probability $\boldsymbol{\to 1}$.**
>
> ✅: the slides' theorem, for $C$ large enough.
>
> **(h) At a fixed $\boldsymbol{T}$, after many steps, the current solution is more likely a cheaper one than a dearer one.**
>
> ✅: a lower cost $f(x)$ gets a larger probability, when every solution has equally many neighbors:
>
> $$
> \pi_T(x) \propto e^{-\frac{f(x)}{T}}
> $$

### 5.2 Short Answers

> [!NOTE]
>
> **Q. The six cities again: ADBFCE (28) is a local optimum, all its 9 neighbors cost more:**
>
> | ACFBDE | ADBECF | ADFBCE | ADCFBE | AECDBF | ABFCED | ADBCFE | ABDFCE | ACEFBD |
> |---|---|---|---|---|---|---|---|---|
> | 30 | 31 | 32 | 32 | 33 | 38 | 42 | 43 | 49 |
>
> **Suppose we are allowed to move to a worse one.** *(pre-lecture)*
>
> **(a) Which neighbor might be worth moving to, and why can you not tell from this list alone?**
>
> ACFBDE (30): its neighbor AEDBCF costs 26. The list shows only the costs of the 9 neighbors, not what lies beyond them.
>
> <img src="assets/g13-local-search.svg" alt="ADBFCE 28, a climb to ACFBDE 30, then down to AEDBCF 26" style="zoom:90%;" />
>
> Climbing 2, then dropping 4, ends 2 below the local optimum. No such run is guaranteed → annealing **returns the best tour seen**.
>
> **(b) What happens when $\boldsymbol{T}$ is very large, and when $\boldsymbol{T}$ is close to 0?**
>
> - $T$ very large: almost every move is accepted, a random walk
> - $T$ near 0: almost never uphill, local search
>
> **(c) What goes wrong if we cool too fast, or too slowly?**
>
> Too fast: **frozen in a bad local optimum**. Too slowly: **many steps wasted** on wandering.
