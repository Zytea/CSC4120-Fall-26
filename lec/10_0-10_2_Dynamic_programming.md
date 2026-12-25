# Lec 10.0–10.2: Dynamic Programming

## Exam Facts

- **DP = recursion + memoization**: solve each subproblem **once**, keep its value in a table.

  $$
  \text{time} = (\#\text{ distinct subproblems}) \times (\text{time per subproblem})
  $$

  - the Fibonacci number $F_n$: the naive recursion takes $\Theta(\varphi^n)$, $\varphi \approx 1.618$, DP $\Theta(n)$
  - **top-down** (memoized): only the subproblems the goal needs
  - **bottom-up**, smaller to larger: the **same asymptotic time**, no recursion
    - it may keep only the entries still to be read, e.g. 2 rows for the LCS length
  - not always polynomial: TSP has up to $n 2^n$ subproblems
- **DP works when**:
  1. the solutions of smaller subproblems **combine** into the larger one's:
     - **optimal substructure**: an optimal solution contains optimal solutions of its subproblems
     - **independence**: the solution of one subproblem does not restrict the other
       - longest **simple** path ❌: its 2 pieces may share nodes
         - ✅ in a DAG, or by Bellman–Ford on $-w$ if no cycle has $w > 0$
  2. **no circular dependency**: the dependency graph is a **DAG**
     - dependency graph: an edge $v \to u$ when subproblem $v$ reads $u$. Causality graph: its reverse
     - not a tree: a shared subproblem has several in-edges
     - a cycle → add an index that **decreases**: $\le k$ edges, intermediate nodes in $\{1, \dots, m\}$, $k$ actions left
  3. **overlapping subproblems**: few distinct ones, each needed many times
- **A DP answer has 4 steps**:
  1. **Type**: the input, and what a solution does with it → its row in the type table gives the subproblem and the guess
  2. **Subproblem**: $DP[\text{part}]$ = the best value of the same problem on a part of the input
  3. **Guess** the decision its type names → the **recursion**: try every choice, keep the best

     $$
     DP[\text{part}] = \operatorname*{best}_{\text{choices}}\{\text{value of the choice} + DP[\text{what is left}]\}
     $$

     - **initial conditions**: the parts with nothing left to decide
  4. **Solution**: the entry of the whole input. **Order** (topological sort): smaller parts first. **Complexity**: # subproblems $\times$ operations per subproblem
  - the solution itself: store each entry's best choice, follow the choices back from the solution entry
  - **by hand**: one line per entry, with its candidates and the choice that wins
    - an entry that reads few others (0/1 knapsack: 2) → go **top-down** from the solution entry: only the entries it needs
- **The type gives the subproblem and the guess**:

| Type | Subproblem | Guess | Complexity | Problems |
|---|---|---|---|---|
| **sequence**, cut into pieces | prefix $1..j$ or suffix $i..n$ | the last or first piece | $n \times O(n)$ | rod, text, coin change, hotels, word split |
| **sequence**, elements chosen | prefix $1..j$ or suffix $i..n$ | its end element: in or out | $n \times O(1)$ | activities, restaurants |
| **sequence**, a choice limits the next | the best one **ending at** $j$ | the element before $j$ | $n \times O(n)$, contiguous: $n \times O(1)$ | contiguous sum, bridges |
| **2 sequences** | 2 prefixes $1..i$ and $1..j$ | the 2 last elements: matched, or 1 unused | $nm \times O(1)$ | LCS, edit distance, alignment |
| **interval**, split in 2 | substring $i..j$ | where it splits: $k$ | $n^2 \times O(n)$ | matrices, string cuts, BST, cloth |
| **interval**, ends removed | substring $i..j$ | what its 2 ends do | $n^2 \times O(1)$ | pots, palindrome |
| **knapsack** | prefix $1..i$ + the room left $X$ | item $i$: in or out | # items $\times$ sack size $\times\ O(1)$ | knapsack, subset sum, partition |
| **tree** | the subtree of $v$ | $v$: in or out. A path: the children it enters | $O(n)$ | coins on a tree, vertex cover, diameter |
| **graph**, paths | a node $v$, + a counter $k$ if cycles | the last edge $(u, v)$ | DAG $\lvert V \rvert + \lvert E \rvert$, counter $\lvert V \rvert \lvert E \rvert$ | DAG paths, $\le k$ edges |
| **graph**, all pairs | a pair $i, j$ + the nodes allowed $1..m$ | the path passes $m$ or not | $n^3 \times O(1)$ | Floyd–Warshall |
| **subset** | a set $S$ + its last element $j$ | the element before $j$ | $n 2^n \times O(n)$ | TSP, garage sale |
| **process**, move by move | the state: all that the rest depends on | the next move | # states $\times$ moves $\times$ outcomes of a move | teams, eggs, MDP |

- **A choice that limits the next one goes into the subproblem**:
  - the last element taken: the best one **ending at** $j$ (contiguous sum, bridges, common substring) → the solution is the best entry
  - the room left $X$ (knapsack), the transactions left (stock)
  - the last bit (no two consecutive 1s), the last column's pattern (pebbles), $v$ chosen or not (tree)
- **One value per subproblem may not be enough**: keep the largest and the smallest (products of any sign), the 2 shortest (second-shortest path).
- **Same types, other operations**:
  - an opponent or the worst case: the **worst** over what happens next, inside the best (pots, eggs)
  - counting: **sum** over disjoint cases
  - probability: **average** over what happens next. First to $n$ games, each game a fair coin, $P(i, j)$ = Pr of A winning the match from the score $i : j$, over the games left:

    $$
    P(i, j) = \frac12 P(i + 1, j) + \frac12 P(i, j + 1), \qquad P(n, j) = 1, \quad P(i, n) = 0
    $$

  - strongest path, strength = its weakest edge: $\max$ in place of $\min$, $\min$ in place of $+$
- **Sequence, cut into pieces**:
  - **rod cutting**: a rod of size $n$, a piece of size $i$ sells for $p_i$. Maximize the revenue of the pieces.
    - **subproblem**: $DP[j]$ = the max revenue from a rod of size $j$
    - **guess** the first piece, of size $i$ → a rod of size $j - i$ is left:

      $$
      DP[j] = \max_{1 \le i \le j}\{p_i + DP[j - i]\}, \qquad DP[0] = 0
      $$

    - **solution** $DP[n]$, **order** $j = 0, 1, \dots, n$, **complexity** $n \times O(n)$ = $\Theta(n^2)$
      - only the sizes $1, \dots, k$ sell → guess $i \le \min\{j, k\}$: $n \times O(k)$ = $O(nk)$, $O(n)$ for a constant $k$
  - **text justification**: words $0, \dots, n - 1$ of lengths $w_t$, in order, on lines of width $W$, one blank between 2 words of a line. Minimize the total cost of the lines:

    $$
    \begin{gathered}
    \text{line\_cost}(i, j - 1) = \begin{cases} (\text{blanks left})^2 & \text{blanks left} \ge 0\\ \infty & \text{blanks left} < 0 \end{cases}\\
    \text{blanks left} = W - \sum_{t=i}^{j-1} w_t - (j - 1 - i) \quad \text{for a line of the words } i, \dots, j - 1
    \end{gathered}
    $$

    - squared → the cost also drops when the blanks left are spread more evenly over the lines
    - **subproblem**: $DP[i]$ = the min cost of the words $i, \dots, n - 1$
    - **guess** the first line, the words $i, \dots, j - 1$ → the words $j, \dots, n - 1$ are left:

      $$
      DP[i] = \min_{i < j \le n}\{\text{line\_cost}(i, j - 1) + DP[j]\}, \qquad DP[n] = 0
      $$

    - **solution** $DP[0]$, **order** $i = n, n - 1, \dots, 0$, **complexity** $n \times O(n)$ = $O(n^2)$
- **Sequence, elements chosen**:
  - **activity scheduling**: activities $a_i = [s_i, f_i)$ of values $v_i$, sorted by start. Maximize the total value of compatible activities, their number when every $v_i = 1$.
    - **subproblem**: $DP[i]$ = the best value from $a_i, \dots, a_n$
    - **guess** $a_i$ in or out. In → $a_{p(i)}, \dots, a_n$ are left, $p(i)$ = the first activity that starts at or after $f_i$:

      $$
      \begin{gathered}
      DP[i] = \max\{v_i + DP[p(i)],\ DP[i + 1]\}, \qquad DP[n + 1] = 0\\
      p(i) = \begin{cases} \min\{k : s_k \ge f_i\} & \text{if there is one}\\ n + 1 & \text{else} \end{cases}
      \end{gathered}
      $$

    - **solution** $DP[1]$, **order** $i = n, \dots, 1$, **complexity** $n \times O(1)$ after the sort and a binary search per $p(i)$: $O(n \log n)$
      - sorted by finishing time instead: still right when every $v_i = 1$, ❌ with values
- **2 sequences**:
  - **LCS**: strings $x[1..n]$ and $y[1..m]$. Find the length of a longest common subsequence.
    - **subproblem**: $DP[i, j]$ = the LCS length of $x[1..i]$ and $y[1..j]$
    - **guess** what the last characters do. Equal → matched to each other. Different → one of them is unused:

      $$
      \begin{gathered}
      DP[i, j] = \begin{cases} 1 + DP[i - 1, j - 1] & x[i] = y[j]\\ \max\{DP[i - 1, j],\ DP[i, j - 1]\} & x[i] \ne y[j] \end{cases}\\
      DP[i, 0] = DP[0, j] = 0
      \end{gathered}
      $$

    - **solution** $DP[n, m]$, **order** increasing $i$, then $j$, **complexity** $nm \times O(1)$ = $\Theta(nm)$
  - **edit distance**: turn $x[1..n]$ into $y[1..m]$ at the least cost. An insert costs $c_{\text{ins}}$, a delete $c_{\text{del}}$, a substitution $c_{\text{sub}}$.
    - **subproblem**: $ED[i, j]$ = the least cost to turn $x[1..i]$ into $y[1..j]$
    - **guess** what happens to the last characters: $x[i]$ deleted, $y[j]$ inserted, or $x[i]$ kept or substituted as $y[j]$:

      $$
      \begin{gathered}
      ED[i, j] = \min\begin{cases} ED[i - 1, j] + c_{\text{del}}\\ ED[i, j - 1] + c_{\text{ins}}\\ ED[i - 1, j - 1] & x[i] = y[j]\\ ED[i - 1, j - 1] + c_{\text{sub}} & x[i] \ne y[j] \end{cases}\\
      ED[i, 0] = i\, c_{\text{del}}, \qquad ED[0, j] = j\, c_{\text{ins}}
      \end{gathered}
      $$

    - **solution** $ED[n, m]$, **order** increasing $i$, then $j$, **complexity** $nm \times O(1)$ = $\Theta(nm)$
- **Interval**:
  - **parenthesization**: matrices $A[1], \dots, A[n]$, $A[i]$ of size $p_{i-1} \times p_i$. A $p \times q$ by $q \times r$ product costs $pqr$. Find the order of the multiplications of least cost for $A[1] \cdots A[n]$.
    - **subproblem**: $DP[i, j]$ = the min cost of $A[i] \cdots A[j]$
    - **guess** the outermost (last) multiplication, $(A[i] \cdots A[k]) \cdot (A[k + 1] \cdots A[j])$ → 2 substrings are left:

      $$
      DP[i, j] = \min_{i \le k < j}\{DP[i, k] + DP[k + 1, j] + p_{i-1}\, p_k\, p_j\}, \qquad DP[i, i] = 0
      $$

    - **solution** $DP[1, n]$, **order** increasing $j - i$, **complexity** $n^2 \times O(n)$ = $\Theta(n^3)$
- **Tree**:
  - **coins on a tree**: a tree of $N$ nodes, node $v$ holds $C_v$ coins. Choose nodes, no 2 of them adjacent, with the most coins.
    - **subproblem**: $dp_1(v)$, $dp_2(v)$ = the most coins in the subtree of $v$ with $v$ chosen, not chosen
    - **guess**: $v$ chosen → no child is chosen. $v$ not chosen → each child is chosen or not:

      $$
      dp_1(v) = C_v + \sum_{u \text{ child of } v} dp_2(u), \qquad dp_2(v) = \sum_{u \text{ child of } v} \max\{dp_1(u), dp_2(u)\}
      $$

    - **solution** $\max\{dp_1(\text{root}), dp_2(\text{root})\}$, **order** children before parents, **complexity** $O(N)$
- **Graph**:
  - **shortest paths**: a directed graph $G = (V, E)$, weights $w$, no negative cycle. Find the shortest distances from a source $s$, or between all pairs.
  - a **DAG**: $\delta(v)$ = the shortest distance $s \rightsquigarrow v$. Guess the last edge $(u, v)$, in topological order, $O(\lvert V \rvert + \lvert E \rvert)$:

    $$
    \delta(v) = \min_{(u, v) \in E}\{\delta(u) + w(u, v)\}, \qquad \delta(s) = 0
    $$

    - a cycle makes these equations circular → add a counter
  - **at most $\boldsymbol{k}$ edges** (Bellman–Ford):
    - **subproblem**: $\delta_k(v)$ = the shortest distance $s \rightsquigarrow v$ with at most $k$ edges
    - **guess** the last edge $(u, v)$ → a path $s \rightsquigarrow u$ with at most $k - 1$ edges is left:

      $$
      \delta_k(v) = \min_{(u, v) \in E}\{\delta_{k-1}(u) + w(u, v)\} \ \ (v \ne s), \qquad \delta_k(s) = 0, \qquad \delta_0(v) = \infty \ \ (v \ne s)
      $$

    - **solution** $\delta_{\lvert V \rvert - 1}(v)$, **order** increasing $k$, **complexity** $(\lvert V \rvert - 1)$ rows $\times\ O(\lvert E \rvert)$ = $\Theta(\lvert V \rvert \lvert E \rvert)$
    - **all pairs**, nodes $1, \dots, n$: the same from every source $i$. $d_{ij}^{(m)}$ = the shortest distance $i \rightsquigarrow j$ with at most $m$ edges, **solution** $d_{ij}^{(n-1)}$, **complexity** $O(\lvert V \rvert^2 \lvert E \rvert)$:

      $$
      \begin{gathered}
      d_{ij}^{(m)} = \min_{1 \le k \le n}\{d_{ik}^{(m-1)} + a_{kj}\}, \qquad d_{ij}^{(0)} = \begin{cases} 0 & i = j\\ \infty & i \ne j \end{cases}\\
      a_{kj} = \begin{cases} 0 & k = j\\ w(k, j) & k \ne j,\ (k, j) \in E\\ \infty & \text{else} \end{cases}
      \end{gathered}
      $$

      - one round = a matrix product with $\min$ in place of $+$, $+$ in place of $\times$. No Strassen: it subtracts, and $\min$ has no inverse
  - **Floyd–Warshall**, all pairs, nodes $1, \dots, n$:
    - **subproblem**: $d_{ij}^{(m)}$ = the shortest distance $i \rightsquigarrow j$ with intermediate nodes in $\{1, \dots, m\}$
    - **guess**: the path passes $m$ or not → paths with intermediate nodes in $\{1, \dots, m - 1\}$ are left:

      $$
      d_{ij}^{(m)} = \min\{d_{ij}^{(m-1)},\ d_{im}^{(m-1)} + d_{mj}^{(m-1)}\}, \qquad d_{ij}^{(0)} = a_{ij}
      $$

    - **solution** $d_{ij}^{(n)}$, **order** increasing $m$, the outermost loop, **complexity** $n^3 \times O(1)$ = $\Theta(n^3)$
- **Subset**:
  - **TSP**: cities $1, \dots, n$, distances $w(i, j)$. Find a cheapest cycle through every city exactly once.
    - **subproblem**: $DP[1 \to j, S]$ = the min cost of a path from 1 to $j$ through each city of $S$ exactly once, $1, j \in S$
    - **guess** the city $i$ before $j$ → a path from 1 to $i$ through $S \setminus \{j\}$ is left:

      $$
      \begin{gathered}
      DP[1 \to j, S] = \min_{i \in S \setminus \{1, j\}}\{DP[1 \to i, S \setminus \{j\}] + w(i, j)\}\\
      DP[1 \to j, \{1, j\}] = w(1, j)
      \end{gathered}
      $$

    - **solution** $\min_{2 \le j \le n}\{DP[1 \to j, \{1, \dots, n\}] + w(j, 1)\}$, **order** increasing $\lvert S \rvert$, **complexity** $n 2^n \times O(n)$ = $O(n^2 2^n)$
- **Greedy** needs optimal substructure **and** the **greedy choice**: some optimum makes greedy's first choice.
  - ✅ most activities: smallest **finishing time** first
    - it **stays ahead**: its $k$-th activity ends no later than an optimum's, $f(g_k) \le f(o_k)$
  - ❌ activities with values, rod by price per length, largest coin first, larger pot first
- **Terms**:
  - **subsequence**: some characters, in order, not necessarily adjacent. **Substring**: adjacent ones
  - **compatible** activities $[s_i, f_i)$ and $[s_j, f_j)$: they don't overlap, touching allowed
  - **Hamiltonian** path, cycle: through every node exactly once. **TSP**: a cheapest Hamiltonian cycle
- **MDP** $\langle S, A, T, R, G \rangle$: states, actions, $T(s, a, s')$ = Pr of $s \to s'$ under action $a$, rewards $R(s)$, negative off the goal states $G$ and 0 on them.
  - **policy** $\pi : S \to A$. $V^*(s)$ = the best expected total reward from $s$:

    $$
    V^*(s) = \begin{cases} 0 & s \in G\\ \max_{a \in A}\Big\{R(s) + \sum_{s' \in S} T(s, a, s')\, V^*(s')\Big\} & s \notin G \end{cases}
    $$

    - $V^*$ on both sides: **circular** → add a counter, $k$ actions left
  - **subproblem**: $V_k^*(s)$ = the best expected total reward from $s$ with $k$ actions left
  - **guess** the next action $a$ → $k - 1$ actions are left, from the state $s'$ it leads to:

    $$
    V_k^*(s) = \max_{a \in A}\Big\{R(s) + \sum_{s' \in S} T(s, a, s')\, V_{k-1}^*(s')\Big\}, \qquad V_k^*(s) = 0 \ \text{ for } k = 0 \text{ or } s \in G
    $$

  - **value iteration**: $k = 1, 2, \dots$ until no $V_k^*(s)$ changes by more than $\epsilon$, then take the actions that attain the last $\max$
    - **complexity** $O(\lvert S \rvert^2 \lvert A \rvert)$ per $k$, and $O(\lvert S \rvert)$ values of $k$ are enough: $O(\lvert S \rvert^3 \lvert A \rvert)$ in all
- **Counterexamples to try first**:
  - greedy: coins 1, 4, 5 for 8. Rod prices 1, 5, 8, 9 at $n = 4$. `cat to go` at $W = 6$
  - activities: $[0, 3), [2, 4), [3, 6)$ for the shortest, $[0, 3), [1, 2), [2, 3)$ for the earliest start
  - values: $[1, 2)$, $[2, 3)$ of value 1 with $[0, 4)$ of value 3
  - longest simple path: the 4-cycle. Loop order: the path $1 \to 4 \to 3 \to 2$
  - LCS: AB, BA and CAB, ABC. Signs: $-1 \cdot 1 + 1 \cdot (-1)$

## 1. Memoization

- **DP = recursion + memoization**: solve each subproblem **once**, keep its value in a table.

  $$
  \text{time} = (\#\text{ distinct subproblems}) \times (\text{time per subproblem})
  $$

### 1.1 Proofs

- **The naive recursion for the Fibonacci number $\boldsymbol{F_n}$ is exponential**, $F_n = F_{n-1} + F_{n-2}$:

  $$
  \begin{aligned}
  T(n) &= T(n - 1) + T(n - 2) + O(1)\\
  &\ge 2\,T(n - 2) && (T \text{ increasing})\\
  &\ge 2^{\lfloor (n-1)/2 \rfloor}\, T(1) = \Omega(2^{n/2}) && \Big(\text{repeated } \Big\lfloor \frac{n - 1}{2} \Big\rfloor \text{ times}\Big)
  \end{aligned}
  $$

  - exactly, $O(2^n)$ but not $\Theta(2^n)$:

    $$
    T(n) = \Theta(\varphi^n), \qquad \varphi = \frac{1 + \sqrt 5}{2} \approx 1.618
    $$

- **Memoized, $\boldsymbol{\Theta(n)}$**: `fib(k)` recurses only the first time → $n$ subproblems $\times\ \Theta(1)$, every other call is a look-up.

### 1.2 Code

```python
memo = {}                            # memo[n] = F_n, once computed

def fib(n):                          # top-down: recursion + memoization
    if n in memo:
        return memo[n]               # solved before: a look-up, O(1)
    if n <= 2:
        memo[n] = 1
    else:
        memo[n] = fib(n - 1) + fib(n - 2)
    return memo[n]

def fib_bottom_up(n):                # smaller to larger
    a, b = 1, 1                      # F_1, F_2: only the last 2 values
    for k in range(3, n + 1):
        a, b = b, a + b              # F_{k-1}, F_k
    return b
```

<img src="assets/g10-fib-trees.svg" alt="Recursion trees of fib(6): naive 15 calls with repeats in orange; memoized 9 calls, 6 computed and 3 look-ups" />

- `fib(6)`: 15 calls without the table, 9 with it, of which 3 are look-ups

### 1.3 True or False

> [!NOTE]
>
> **Q. Memoization. True or false?** *(slides, MIT 6.006, Berkeley CS170)*
>
> **(a) The naive recursion for $\boldsymbol{F_n}$ takes time exponential in $\boldsymbol{n}$.**
>
> ✅: $\Theta(\varphi^n)$, $\varphi \approx 1.618$: the same subproblems are solved again and again.
>
> **(b) With a table, `fib(k)` recurses once for each $\boldsymbol{k}$: $\boldsymbol{\Theta(n)}$ in all.**
>
> ✅: $n$ subproblems, $\Theta(1)$ each. Every other call is a look-up.
>
> **(c) Bottom-up is asymptotically faster than recursion with memoization.**
>
> ❌: both solve each subproblem once. Memoization even skips those the goal does not need.
>
> **(d) For $\boldsymbol{F_n}$, bottom-up needs $\boldsymbol{\Theta(1)}$ space, memoization $\boldsymbol{\Theta(n)}$.**
>
> ✅: bottom-up keeps the last 2 values, memoization a table and a stack $n$ deep.
>
> **(e) A DP's running time is always $\boldsymbol{\Theta(P)}$, $\boldsymbol{P}$ = the number of subproblems.**
>
> ❌: times the time per subproblem: rod cutting has $n$ subproblems and takes $\Theta(n^2)$.
>
> **(f) A DP with $\boldsymbol{n^2}$ subproblems can take more than $\boldsymbol{\Theta(n^2)}$ time, and can use only $\boldsymbol{O(n)}$ space.**
>
> ✅: parenthesization takes $\Theta(n^3)$, and the LCS length needs only 2 rows of its table.

> [!NOTE]
>
> **Q. The graph of subproblems. Dependency graph: an edge $\boldsymbol{p \to q}$ when subproblem $\boldsymbol{p}$ reads subproblem $\boldsymbol{q}$. Part (c) uses the graph below. True or false?** *(slide question, pre-lecture, MIT 6.046, MIT 6.006)*
>
> <img src="assets/g10-sut-graph.svg" alt="A graph with the edges s to u of weight 1, s to t of weight 2, u to t of weight 3, t to u of weight 4" />
>
> **(a) The dependency graph of a DP is a rooted tree.**
>
> ❌: a DAG: for Fibonacci, $F_2$ is read by $F_3$ and by $F_4$.
>
> <img src="assets/g10q-dag-a.svg" alt="F_4 to F_1 in a row, F_4 and F_3 with an edge to each of the next 2. F_2 has 2 incoming edges, from F_3 and from F_4" />
>
> **(b) The subproblems can be solved in some order $\boldsymbol{\iff}$ the dependency graph has no cycle.**
>
> ✅: the order is a topological order of the reversed graph, and a graph with a cycle has none.
>
> **(c) $\boldsymbol{\delta(v) = \min_{(u, v) \in E}\{\delta(u) + w(u, v)\}}$ with a table gives the shortest distances from $\boldsymbol{s}$ in the figure.**
>
> ❌: $\delta(u)$ calls $\delta(t)$, which calls $\delta(u)$ again before either value is stored.
>
> <img src="assets/g10-sut-cycle.svg" alt="The dependency graph of delta: delta(u) and delta(t) read each other, a cycle" />
>
> **(d) The equations of (c) work in a DAG.**
>
> ✅: solve the nodes in topological order: $\Theta(\lvert V \rvert + \lvert E \rvert)$.
>
> **(e) Every DP is a shortest path problem in its DAG of subproblems, for suitable edge weights.**
>
> ❌: only when each guess reads 1 subproblem: parenthesization reads 2 per guess.
>
> **(f) A problem with optimal substructure is solved by greedy.**
>
> ❌: coins 1, 4, 5: greedy pays 8 as $5 + 1 + 1 + 1$, and $4 + 4$ is better. Greedy also needs the greedy choice.

### 1.4 Short Answers

> [!NOTE]
>
> **Q. A shop has coins of value 1, 4 and 5, as many of each as we like. We must pay the amount 8 using the fewest coins.** *(pre-lecture)*
>
> **(a) An obvious rule: "repeatedly hand over the largest coin that still fits." How many coins does this rule use for the amount 8?**
>
> $5 + 1 + 1 + 1$: **4**, while $4 + 4$ is 2 → the rule fails.
>
> **(b) Let $\boldsymbol{C(x)}$ be the fewest coins needed to pay the amount $\boldsymbol{x}$. Using $\boldsymbol{C}$, write $\boldsymbol{C(8)}$ in terms of $\boldsymbol{C(7)}$, $\boldsymbol{C(4)}$ and $\boldsymbol{C(3)}$.**
>
> Guess the first coin handed over, for an amount $n$ and $m$ coin values:
>
> $$
> \begin{aligned}
> C(8) &= 1 + \min\{C(7), C(4), C(3)\}\\
> C(x) &= 1 + \min_{c \in \{1, 4, 5\},\ c \le x} C(x - c), \qquad C(0) = 0\\
> \text{time} &= (n + 1) \text{ subproblems} \times m \text{ guesses} = O(nm)
> \end{aligned}
> $$
>
> **(c) Using only this table, which coins do we hand over to pay 8?**
>
> | $x$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
> |---|---|---|---|---|---|---|---|---|---|
> | $C(x)$ | 0 | 1 | 2 | 3 | 1 | 1 | 2 | 3 | **2** |
> | first coin | | 1 | 1 | 1 | 4 | 5 | 1 | 1 | **4** |
>
> 4, then 4 is left and its first coin is 4: **$\boldsymbol{4 + 4}$**.

## 2. Shortest Paths by DP

- **Graph**:
  - **shortest paths**: a directed graph $G = (V, E)$, weights $w$, no negative cycle. Find the shortest distances from a source $s$, or between all pairs.
  - a **DAG**: $\delta(v)$ = the shortest distance $s \rightsquigarrow v$. Guess the last edge $(u, v)$, in topological order, $O(\lvert V \rvert + \lvert E \rvert)$:

    $$
    \delta(v) = \min_{(u, v) \in E}\{\delta(u) + w(u, v)\}, \qquad \delta(s) = 0
    $$

    - a cycle makes these equations circular → add a counter
  - **at most $\boldsymbol{k}$ edges** (Bellman–Ford):
    - **subproblem**: $\delta_k(v)$ = the shortest distance $s \rightsquigarrow v$ with at most $k$ edges
    - **guess** the last edge $(u, v)$ → a path $s \rightsquigarrow u$ with at most $k - 1$ edges is left:

      $$
      \delta_k(v) = \min_{(u, v) \in E}\{\delta_{k-1}(u) + w(u, v)\} \ \ (v \ne s), \qquad \delta_k(s) = 0, \qquad \delta_0(v) = \infty \ \ (v \ne s)
      $$

    - **solution** $\delta_{\lvert V \rvert - 1}(v)$, **order** increasing $k$, **complexity** $(\lvert V \rvert - 1)$ rows $\times\ O(\lvert E \rvert)$ = $\Theta(\lvert V \rvert \lvert E \rvert)$
    - **all pairs**, nodes $1, \dots, n$: the same from every source $i$. $d_{ij}^{(m)}$ = the shortest distance $i \rightsquigarrow j$ with at most $m$ edges, **solution** $d_{ij}^{(n-1)}$, **complexity** $O(\lvert V \rvert^2 \lvert E \rvert)$:

      $$
      \begin{gathered}
      d_{ij}^{(m)} = \min_{1 \le k \le n}\{d_{ik}^{(m-1)} + a_{kj}\}, \qquad d_{ij}^{(0)} = \begin{cases} 0 & i = j\\ \infty & i \ne j \end{cases}\\
      a_{kj} = \begin{cases} 0 & k = j\\ w(k, j) & k \ne j,\ (k, j) \in E\\ \infty & \text{else} \end{cases}
      \end{gathered}
      $$

      - one round = a matrix product with $\min$ in place of $+$, $+$ in place of $\times$. No Strassen: it subtracts, and $\min$ has no inverse
  - **Floyd–Warshall**, all pairs, nodes $1, \dots, n$:
    - **subproblem**: $d_{ij}^{(m)}$ = the shortest distance $i \rightsquigarrow j$ with intermediate nodes in $\{1, \dots, m\}$
    - **guess**: the path passes $m$ or not → paths with intermediate nodes in $\{1, \dots, m - 1\}$ are left:

      $$
      d_{ij}^{(m)} = \min\{d_{ij}^{(m-1)},\ d_{im}^{(m-1)} + d_{mj}^{(m-1)}\}, \qquad d_{ij}^{(0)} = a_{ij}
      $$

    - **solution** $d_{ij}^{(n)}$, **order** increasing $m$, the outermost loop, **complexity** $n^3 \times O(1)$ = $\Theta(n^3)$

### 2.1 Proofs

- **$\boldsymbol{\delta_{\lvert V \rvert - 1} = \delta}$**: no negative cycle → some shortest path is simple → it has at most $\lvert V \rvert - 1$ edges.
- **Floyd–Warshall's recursion is right**: $P$ = a shortest path $i \rightsquigarrow j$ with intermediate nodes in $\{1, \dots, m\}$, taken simple.
  1. $P$ avoids $m$ → its intermediate nodes are in $\{1, \dots, m - 1\}$:

     $$
     w(P) = d_{ij}^{(m-1)}
     $$

  2. $P$ passes $m$, once → it splits at $m$ into $i \rightsquigarrow m$ and $m \rightsquigarrow j$, each through $\{1, \dots, m - 1\}$:

     $$
     w(P) = d_{im}^{(m-1)} + d_{mj}^{(m-1)}
     $$

  3. both terms are weights of walks $i \rightsquigarrow j$ through $\{1, \dots, m\}$ → both $\ge w(P)$ → $w(P)$ is their $\min$

<img src="assets/g10-fw-recursion.svg" alt="i to j directly through {1..m-1}, or i to m to j, each part through {1..m-1}" />

### 2.2 Code

```python
def floyd_warshall(A):               # A[i][j] = a_ij
    n = len(A)
    d = [row[:] for row in A]        # d[i][j] = d_ij^(m), now m = 0

    for m in range(n):               # m outermost: d^(m) needs all of d^(m-1)
        for i in range(n):
            for j in range(n):
                d[i][j] = min(d[i][j], d[i][m] + d[m][j])
    return d
```

<img src="assets/g10-bf-graph.svg" alt="s to u 1, s to t 3, u to t 1, t to u 4" />

- by hand, one matrix per $m$, with $s, u, t = 1, 2, 3$:

  $$
  D^{(0)} = D^{(1)} = \begin{pmatrix} 0 & 1 & 3\\ \infty & 0 & 1\\ \infty & 4 & 0 \end{pmatrix}, \qquad D^{(2)} = D^{(3)} = \begin{pmatrix} 0 & 1 & \mathbf 2\\ \infty & 0 & 1\\ \infty & 4 & 0 \end{pmatrix}
  $$

- only one entry changes:

  $$
  d_{13}^{(2)} = \min\{d_{13}^{(1)},\ d_{12}^{(1)} + d_{23}^{(1)}\} = \min\{3,\ 1 + 1\} = 2
  $$

| All pairs | Needs | Time |
|---|---|---|
| Dijkstra from every node (heap) | $w \ge 0$ | $O(\lvert V \rvert (\lvert V \rvert + \lvert E \rvert) \log \lvert V \rvert)$ |
| Bellman–Ford from every node | no negative cycle | $\Theta(\lvert V \rvert^2 \lvert E \rvert)$ |
| **Floyd–Warshall** | no negative cycle | **$\boldsymbol{\Theta(\lvert V \rvert^3)}$** |

### 2.3 True or False

> [!NOTE]
>
> **Q. At most $\boldsymbol{k}$ edges. $\boldsymbol{\delta_k(v)}$ = the shortest distance $\boldsymbol{s \rightsquigarrow v}$ with at most $\boldsymbol{k}$ edges, no negative cycle, given by the equations below. True or false?** *(slides, pre-lecture, Berkeley CS170)*
>
> $$
> \delta_k(v) = \min_{(u, v) \in E}\{\delta_{k-1}(u) + w(u, v)\} \ \ (v \ne s), \qquad \delta_k(s) = 0, \qquad \delta_0(v) = \infty \ \ (v \ne s)
> $$
>
> **(a) These equations have no circular dependency.**
>
> ✅: row $k$ reads only row $k - 1$.
>
> **(b) $\boldsymbol{\delta_k(v) \le \delta_{k-1}(v)}$ for every $\boldsymbol{v}$.**
>
> ✅: a path with at most $k - 1$ edges also has at most $k$ edges.
>
> **(c) $\boldsymbol{\delta_{\lvert V \rvert - 1}(v)}$ is the shortest distance.**
>
> ✅: with no negative cycle some shortest path is simple, so it has at most $\lvert V \rvert - 1$ edges.
>
> **(d) All the rows cost $\boldsymbol{\Theta(\lvert V \rvert \lvert E \rvert)}$.**
>
> ✅: $\lvert V \rvert - 1$ rows, and a row scans each edge once: Bellman–Ford.
>
> **(e) Alice wants the shortest walk with exactly $\boldsymbol{K}$ edges. She uses the same equations. Correct.**
>
> ❌: $\delta_k(s) = 0$ in every row also allows fewer edges: with the single edge $s \to v$ of weight 1, $\delta_2(v) = 1$, and no walk has exactly 2 edges.
>
> → keep $\delta_0(s) = 0$ only, and let $s$ follow the recursion too
>
> **(f) Her corrected DP costs $\boldsymbol{\Theta(K \lvert E \rvert)}$.**
>
> ✅: $K$ rows, each scanning every edge.

> [!NOTE]
>
> **Q. Longest paths. $\boldsymbol{DP[s, t]}$ = the length of a longest simple path $\boldsymbol{s \rightsquigarrow t}$. In the graph below every edge has length 1, both ways. True or false?** *(slide question, pre-lecture, MIT 6.006)*
>
> <img src="assets/g10-square-graph.svg" alt="The 4-cycle s, u, t, v with unit edges in both directions" />
>
> **(a) $\boldsymbol{DP[s, t] = DP[s, x] + DP[x, t]}$ for some intermediate node $\boldsymbol{x}$.**
>
> ❌: the 2 pieces are not independent: for $x = v$ the longest ones have 3 edges each and share $s$, $u$, $t$, while $DP[s, t] = 2$. The same for $x = u$.
>
> <img src="assets/g10-longest-path.svg" alt="The longest path from s to v is s, u, t, v. The longest from v to t is v, s, u, t. The longest simple path from s to t has only 2 edges" />
>
> **(b) Shortest paths have the same problem.**
>
> ❌: 2 shortest pieces that share nodes form a walk, and with no negative cycle no walk is shorter than a shortest path.
>
> **(c) In a DAG, $\boldsymbol{P[v] = \max(\{0\} \cup \{P[u] + w(u, v)\})}$ over the edges $\boldsymbol{(u, v)}$ gives the longest path ending at $\boldsymbol{v}$.**
>
> ✅: every path in a DAG is simple. Topological order, $\Theta(\lvert V \rvert + \lvert E \rvert)$.
>
> **(d) With no cycle of weight $\boldsymbol{> 0}$, Bellman–Ford finds a longest path $\boldsymbol{s \rightsquigarrow t}$.**
>
> ✅: run it on $-w$, which has no negative cycle.
>
> **(e) In a general graph, the subproblem must hold the set of nodes already used.**
>
> ✅: as in TSP: exponentially many subproblems.

> [!NOTE]
>
> **Q. Floyd–Warshall. Nodes $\boldsymbol{1, \dots, n}$, $\boldsymbol{a_{ij}}$ = the weight of the edge $\boldsymbol{(i, j)}$, or $\boldsymbol{\infty}$, and the recursion below. True or false?** *(slides, MIT 6.046)*
>
> $$
> d_{ij}^{(m)} = \min\{d_{ij}^{(m-1)},\ d_{im}^{(m-1)} + d_{mj}^{(m-1)}\}, \qquad d_{ij}^{(0)} = a_{ij}, \quad d_{ii}^{(0)} = 0
> $$
>
> **(a) $\boldsymbol{d_{ij}^{(m)}}$ is the length of a shortest path $\boldsymbol{i \rightsquigarrow j}$ with at most $\boldsymbol{m}$ edges.**
>
> ❌: with all its **intermediate nodes** in $\{1, \dots, m\}$.
>
> **(b) The loop over $\boldsymbol{m}$ must be the outermost.**
>
> ✅: $d^{(m)}$ reads all of $d^{(m-1)}$.
>
> **(c) Alice loops over $\boldsymbol{i}$, then $\boldsymbol{j}$, then $\boldsymbol{m}$ innermost. Still all the shortest distances.**
>
> ❌: on the path $1 \to 4 \to 3 \to 2$, $d_{12}$ is set once, while $d_{13}$ and $d_{42}$ are still $\infty$.
>
> <img src="assets/g10r-fw-order.svg" alt="The path 1, 4, 3, 2 with unit weights: with m innermost, d_12 is computed before d_13 and d_42 and stays infinite" />
>
> **(d) One matrix is enough: round $\boldsymbol{m}$ can update $\boldsymbol{d}$ in place.**
>
> ✅: round $m$ leaves $d_{im}$ and $d_{mj}$ unchanged, as $d_{mm} = 0$.
>
> **(e) A negative cycle exists $\boldsymbol{\iff}$ some $\boldsymbol{d_{ii}^{(n)} < 0}$.**
>
> ✅: a negative cycle through $i$ gives $d_{ii} < 0$. With none, every $d_{ii}$ stays 0.
>
> **(f) Bob takes the subproblem of (a), at most $\boldsymbol{m}$ edges: $\boldsymbol{d_{ij}^{(m)} = \min_k\{d_{ik}^{(m-1)} + a_{kj}\}}$, with $\boldsymbol{a_{jj} = 0}$ and $\boldsymbol{d_{ij}^{(0)} = \infty}$ for $\boldsymbol{i \ne j}$. With no negative cycle, $\boldsymbol{d_{ij}^{(n-1)}}$ is the shortest distance.**
>
> ✅: guess the last edge $(k, j)$: Bellman–Ford from every source $i$, $O(\lvert V \rvert^2 \lvert E \rvert)$.
>
> **(g) A round of (f) is a matrix product with $\boldsymbol{\min}$ for $\boldsymbol{+}$ and $\boldsymbol{+}$ for $\boldsymbol{\times}$, so Strassen's method does it in $\boldsymbol{O(n^{\log_2 7})}$.**
>
> ❌: Strassen subtracts, and $\min$ has no inverse.

> [!NOTE]
>
> **Q. Strongest paths. Edge $\boldsymbol{(u, v)}$ has strength $\boldsymbol{s[u, v] > 0}$, a path is as strong as its weakest edge. $\boldsymbol{D[i, j]}$ = the strength of a strongest path $\boldsymbol{i \rightsquigarrow j}$. True or false?** *(Berkeley CS170)*
>
> **(a) Every piece of a strongest path is a strongest path between its ends.**
>
> ❌: below, $i, a, x, j$ is a strongest path, of strength 1. Its piece $i, a, x$ has strength 1, weaker than the edge $(i, x)$ of strength 2.
>
> <img src="assets/g10r-strongest.svg" alt="Edges i to a 1, a to x 1, i to x 2, x to j 1: the path i, a, x, j has strength 1, as strong as any path from i to j, but its piece i, a, x is weaker than the edge i to x" />
>
> **(b) The strongest path $\boldsymbol{i \rightsquigarrow j}$ through $\boldsymbol{x}$ has strength $\boldsymbol{\min\{D[i, x], D[x, j]\}}$.**
>
> ✅: take a strongest piece on each side: a stronger piece never lowers the minimum.
>
> **(c) Bob adapts Floyd–Warshall: $\boldsymbol{d[i, j, k] =}$ $\boldsymbol{\max\{d[i, j, k - 1],\ d[i, k, k - 1] + d[k, j, k - 1]\}}$. Correct.**
>
> ❌: 2 pieces combine by $\min$, not by $+$:
>
> $$
> d[i, j, k] = \max\{d[i, j, k - 1],\ \min\{d[i, k, k - 1],\ d[k, j, k - 1]\}\}
> $$
>
> **(d) Base cases: $\boldsymbol{d[i, j, 0] = s[i, j]}$ for an edge, $\boldsymbol{-\infty}$ for no edge.**
>
> ✅: no path yet: weaker than every path.
>
> **(e) Dijkstra with the test `dist[v] > max(dist[u], 1/s[u, v])` finds strongest paths from node 1.**
>
> ✅: a path now costs the largest $\frac{1}{s[u, v]}$ over its edges, which is 1 over its strength. This cost never drops as the path grows, and that is all Dijkstra needs.
>
> **(f) Undirected graph: the tree path $\boldsymbol{i \rightsquigarrow j}$ in a maximum spanning tree is a strongest path.**
>
> ✅: $T$ = the tree, $e$ = the weakest edge of its path $i \rightsquigarrow j$. No edge between the 2 parts of $T - e$ is stronger than $e$, or it would replace $e$ in a heavier spanning tree. Every path $i \rightsquigarrow j$ has an edge between the 2 parts.
>
> <img src="assets/g10q-str-f.svg" alt="The maximum spanning tree ia 3, ab 2, bj 3 and the edge ij 1. Without ab the tree has the parts {i, a} and {b, j}, and the edges between them are ab 2 and ij 1" />

### 2.4 Short Answers

> [!NOTE]
>
> **Q. The graph below, with source $\boldsymbol{s}$.** *(slide exercise, pre-lecture)*
>
> <img src="assets/g10-bf-graph.svg" alt="s to u 1, s to t 3, u to t 1, t to u 4" />
>
> **(a) Write the DP equations for $\boldsymbol{k}$-shortest paths from $\boldsymbol{s}$ ($\boldsymbol{\delta_k(v)}$ = shortest $\boldsymbol{s}$–$\boldsymbol{v}$ distance using $\boldsymbol{\le k}$ edges).**
>
> $$
> \begin{aligned}
> \delta_k(s) &= 0 && k \ge 0\\
> \delta_0(u) &= \delta_0(t) = \infty\\
> \delta_k(u) &= \min\{\delta_{k-1}(s) + 1,\ \delta_{k-1}(t) + 4\} && k \ge 1\\
> \delta_k(t) &= \min\{\delta_{k-1}(s) + 3,\ \delta_{k-1}(u) + 1\} && k \ge 1
> \end{aligned}
> $$
>
> **(b) Solve the equations.**
>
> <img src="assets/g10-bf-layers.svg" alt="The subproblems delta_k in layers k = 0, 1, 2 with values 0 inf inf, 0 1 3, 0 1 2" />
>
> | | $s$ | $u$ | $t$ |
> |---|---|---|---|
> | $k = 0$ | 0 | $\infty$ | $\infty$ |
> | $k = 1$ | 0 | $\min\{0 + 1, \infty\} =$ **1** | $\min\{0 + 3, \infty\} =$ **3** |
> | $k = 2$ | 0 | $\min\{0 + 1, 3 + 4\} = 1$ | $\min\{0 + 3, 1 + 1\} =$ **2** |
>
> $\lvert V \rvert - 1 = 2$ → $\delta(u) = 1$, $\delta(t) = 2$.

> [!NOTE]
>
> **Q. Given a weighted directed acyclic graph $\boldsymbol{G = (V, E)}$ and a source $\boldsymbol{s}$. Assume that paths between the same two vertices have distinct lengths. Report $\boldsymbol{\infty}$ when there are fewer than two paths.** *(DP tutorial)*
>
> <img src="assets/tut10-second-shortest.png" alt="s to a 2, s to b 5, a to b 1, a to t 6, b to t 2" style="zoom:35%;" />
>
> **(a) Find the length of the second-shortest path from $\boldsymbol{s}$ to every vertex in $\boldsymbol{O(\lvert V \rvert + \lvert E \rvert)}$ time.**
>
> 1. **Type**: a path in a DAG → **graph**, a node $v$, guess the last edge
> 2. **Subproblem**: $d_1[v]$, $d_2[v]$ = the lengths of the shortest and of the second-shortest path $s \rightsquigarrow v$
> 3. **Guess** the last edge $(u, v)$, for every $v \ne s$:
>
>    $$
>    \begin{gathered}
>    \{d_1[v], d_2[v]\} = \text{the 2 smallest of } \{d_1[u] + w(u, v),\ d_2[u] + w(u, v) : (u, v) \in E\}\\
>    d_1[s] = 0, \qquad d_2[s] = \infty, \qquad \text{a missing value is } \infty
>    \end{gathered}
>    $$
>
>    - 2 per predecessor suffice: a third path to $u$ plus $(u, v)$ is longer than 2 other paths to $v$
> 4. **Solution** $d_2[v]$ for every $v$, **order** topological (DFS), **complexity** DFS + one scan of the edges, each $\Theta(\lvert V \rvert + \lvert E \rvert)$
>
> **(b) Which two lengths should we keep at $\boldsymbol{b}$? How can they help at $\boldsymbol{t}$?**
>
> 3 and 5. At $t$ they give 5 and 7, so the second-shortest path is $s \to b \to t$:
>
> | Vertex | Candidates | $d_1$ | $d_2$ |
> |---|---|---|---|
> | $s$ | | 0 | $\infty$ |
> | $a$ | $0 + 2$ | 2 | $\infty$ |
> | $b$ | $2 + 1$, $0 + 5$ | 3 | 5 |
> | $t$ | $2 + 6$, $3 + 2$, $5 + 2$ | 5 | **7** |

## 3. Rod Cutting

- **Sequence, cut into pieces**:
  - **rod cutting**: a rod of size $n$, a piece of size $i$ sells for $p_i$. Maximize the revenue of the pieces.
    - **subproblem**: $DP[j]$ = the max revenue from a rod of size $j$
    - **guess** the first piece, of size $i$ → a rod of size $j - i$ is left:

      $$
      DP[j] = \max_{1 \le i \le j}\{p_i + DP[j - i]\}, \qquad DP[0] = 0
      $$

    - **solution** $DP[n]$, **order** $j = 0, 1, \dots, n$, **complexity** $n \times O(n)$ = $\Theta(n^2)$
      - only the sizes $1, \dots, k$ sell → guess $i \le \min\{j, k\}$: $n \times O(k)$ = $O(nk)$, $O(n)$ for a constant $k$

### 3.1 Code

```python
import math

def cut_rod(p, n):                   # p[i] = price of a piece of size i, p[0] = 0
    DP = [0] + [-math.inf] * n       # DP[j] = max revenue of size j
    cut = [0] * (n + 1)              # cut[j] = the best first piece of size j

    for j in range(1, n + 1):        # smaller sizes first
        for i in range(1, j + 1):    # guess the first piece
            if p[i] + DP[j - i] > DP[j]:
                DP[j] = p[i] + DP[j - i]
                cut[j] = i

    pieces = []
    j = n
    while j > 0:                     # walk back along the best first pieces
        pieces.append(cut[j])
        j = j - cut[j]
    return DP[n], pieces
```

- the slides' prices and their table:

| $j$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| $p_j$ | 1 | 5 | 8 | 9 | 10 | 17 | 17 | 20 | 24 | 30 |
| $DP[j]$ | 1 | 5 | 8 | 10 | 13 | 17 | 18 | 22 | 25 | 30 |
| first piece | 1 | 2 | 3 | 2 | 2 | 6 | 1 | 2 | 3 | 10 |

- by hand, one line per size $j$, a candidate $p_i + DP[j - i]$ for each first piece $i = 1, \dots, j$:

  $$
  \begin{aligned}
  DP[1] &= 1 + 0 = 1\\
  DP[2] &= \max\{1 + 1,\ 5 + 0\} = 5\\
  DP[3] &= \max\{1 + 5,\ 5 + 1,\ 8 + 0\} = 8\\
  DP[4] &= \max\{1 + 8,\ 5 + 5,\ 8 + 1,\ 9 + 0\} = 10
  \end{aligned}
  $$

- back from size 4: first piece 2 → size 2 is left, first piece 2 → pieces $2 + 2$

### 3.2 True or False

> [!NOTE]
>
> **Q. Rod cutting. A piece of size $\boldsymbol{i}$ sells for $\boldsymbol{p_i}$: 1, 5, 8, 9, 10, 17, 17, 20, 24, 30 for $\boldsymbol{i = 1, \dots, 10}$. $\boldsymbol{DP[j]}$ = the max revenue from a rod of size $\boldsymbol{j}$. True or false?** *(slide question, pre-lecture, CLRS 15.1)*
>
> **(a) A rod of size $\boldsymbol{n}$ can be cut in $\boldsymbol{2^{n-1}}$ ways.**
>
> ✅: cut or not at each of the $n - 1$ places.
>
> **(b) Alice cuts off the size with the best price per unit length, and repeats. Optimal.**
>
> ❌: $n = 4$: she cuts off size 3, at $\frac83$ per unit, then size 1: $8 + 1 = 9$. Two pieces of size 2 give $5 + 5 = 10$.
>
> <img src="assets/g10q-rod-b.svg" alt="A rod of size 4 cut as 3 + 1, worth 8 + 1 = 9, and as 2 + 2, worth 5 + 5 = 10" />
>
> **(c) $\boldsymbol{DP[j] = \max_{1 \le i \le j}\{p_i + DP[j - i]\}}$, $\boldsymbol{DP[0] = 0}$.**
>
> ✅: guess the first piece $i$: the rest is a rod of size $j - i$, cut in the best way.
>
> **(d) Bob: $\boldsymbol{DP[j] = \max\{p_j,\ \max_{1 \le i < j}\{DP[i] + DP[j - i]\}\}}$ is right too.**
>
> ✅: no cut, or a first cut with both sides cut in the best way. Also $\Theta(n^2)$.
>
> **(e) The recursion of (c) without a table makes $\boldsymbol{2^n}$ calls.**
>
> ✅: a call on size $n$ calls every smaller size:
>
> $$
> T(n) = 1 + \sum_{j=0}^{n-1} T(j), \quad T(0) = 1 \implies T(n) = 2^n
> $$
>
> **(f) $\boldsymbol{n}$ subproblems, so the DP takes $\boldsymbol{\Theta(n)}$.**
>
> ❌: $DP[j]$ tries $j$ sizes: $\Theta(n^2)$ in all.
>
> **(g) If each cut costs $\boldsymbol{c}$, replace $\boldsymbol{p_i + DP[j - i]}$ by $\boldsymbol{p_i + DP[j - i] - c}$ for $\boldsymbol{i < j}$.**
>
> ✅: a first piece $i < j$ needs one cut, and $i = j$ needs none.
>
> **(h) Only the sizes $\boldsymbol{1, \dots, k}$ sell: the DP takes $\boldsymbol{O(nk)}$.**
>
> ✅: $DP[j]$ guesses at most $k$ sizes.

## 4. Text Justification

- **Sequence, cut into pieces**:
  - **text justification**: words $0, \dots, n - 1$ of lengths $w_t$, in order, on lines of width $W$, one blank between 2 words of a line. Minimize the total cost of the lines:

    $$
    \begin{gathered}
    \text{line\_cost}(i, j - 1) = \begin{cases} (\text{blanks left})^2 & \text{blanks left} \ge 0\\ \infty & \text{blanks left} < 0 \end{cases}\\
    \text{blanks left} = W - \sum_{t=i}^{j-1} w_t - (j - 1 - i) \quad \text{for a line of the words } i, \dots, j - 1
    \end{gathered}
    $$

    - squared → the cost also drops when the blanks left are spread more evenly over the lines
    - **subproblem**: $DP[i]$ = the min cost of the words $i, \dots, n - 1$
    - **guess** the first line, the words $i, \dots, j - 1$ → the words $j, \dots, n - 1$ are left:

      $$
      DP[i] = \min_{i < j \le n}\{\text{line\_cost}(i, j - 1) + DP[j]\}, \qquad DP[n] = 0
      $$

    - **solution** $DP[0]$, **order** $i = n, n - 1, \dots, 0$, **complexity** $n \times O(n)$ = $O(n^2)$

### 4.1 Code

```python
import math

def justify(w, W):                   # w[t] = length of word t, W = page width
    n = len(w)
    DP = [math.inf] * n + [0]        # DP[i] = min cost of words i..n-1, DP[n] = 0
    cut = [n] * n                    # cut[i] = the word that starts the second line

    for i in range(n - 1, -1, -1):   # suffixes, shortest first
        length = -1
        for j in range(i + 1, n + 1):        # guess: the first line = words i..j-1
            length = length + 1 + w[j - 1]   # one blank and one more word
            if length > W:
                break
            cost = (W - length) ** 2 + DP[j]
            if cost < DP[i]:
                DP[i], cut[i] = cost, j
    return DP[0], cut                # first line: words 0..cut[0]-1, then from cut[0]
```

<img src="assets/lec10.1-text-suffix.png" alt="Words 0 to n-1; DP[i] starts at word i; its first line is words i to j-1, the rest is DP[j]" style="zoom:30%;" />

- the first line holds the words $i, \dots, j - 1$, the rest costs $DP[j]$

### 4.2 True or False

> [!NOTE]
>
> **Q. Text justification. Words of lengths $\boldsymbol{w_0, \dots, w_{n-1}}$ in order, lines of width $\boldsymbol{W}$, one blank between words. A line costs (its blanks left)$\boldsymbol{^2}$. $\boldsymbol{DP[i]}$ = the min total cost of the words $\boldsymbol{i, \dots, n - 1}$. True or false?** *(slides, pre-lecture, CLRS 15-4)*
>
> **(a) Alice puts as many words as fit on each line. Lowest total cost.**
>
> ❌: `cat to go` with $W = 6$: `cat to` / `go` costs $0 + 16$, and `cat` / `to go` costs $9 + 1$.
>
> **(b) $\boldsymbol{DP[i] = \min_{i < j \le n}\{\text{line\_cost}(i, j - 1) + DP[j]\}}$, $\boldsymbol{DP[n] = 0}$.**
>
> ✅: guess the word $j$ that starts the second line.
>
> **(c) Bob uses prefixes: $\boldsymbol{DP'[j]}$ = the min cost of the words $\boldsymbol{0, \dots, j - 1}$, guessing the last line. Right too.**
>
> ✅: the mirror image: the same lines, read from the end.
>
> **(d) The DP takes $\boldsymbol{O(n^2)}$, and $\boldsymbol{\Theta(n)}$ when at most $\boldsymbol{L = O(1)}$ words fit on a line.**
>
> ✅: $n$ subproblems, at most $\min(n, L)$ guesses each.
>
> **(e) If a line costs its blanks left, not squared, Alice's rule is optimal.**
>
> ✅: only the number of lines counts, and her rule uses the fewest:
>
> $$
> \text{total} = (W + 1) \cdot \#\text{lines} - \sum_{t=0}^{n-1} w_t - n
> $$
>
> **(f) If the last line is free, only one cost changes: the guess $\boldsymbol{j = n}$ costs 0 when the words fit.**
>
> ✅: the line that ends with word $n - 1$ is the last one.

### 4.3 Short Answers

> [!NOTE]
>
> **Q. Lay out the three words `cat to go`, in that order, on lines of width 6. Penalize every line, including the last, by the square of its unused width. Two legal layouts: P is `cat to` / `go`, Q is `cat` / `to go`.** *(pre-lecture)*
>
> **(a) Which layout has the smaller total penalty?**
>
> $$
> \text{P}: 0^2 + 4^2 = 16 \qquad \textbf{Q}: \boldsymbol{3^2 + 1^2 = 10}
> $$
>
> A fuller first line is not always better.
>
> **(b) Fix the first line to contain only `cat`. What smaller layout problem must be solved to evaluate this first-line choice?**
>
> The suffix `to go`, $DP[1]$:
>
> | $i$ | First line | Its cost + $DP[j]$ | $DP[i]$ |
> |---|---|---|---|
> | 3 | | | 0 |
> | 2 | `go` | $16 + 0$ | 16 |
> | 1 | `to` | $16 + 16$ | |
> | | `to go` | $1 + 0$ | **1** |
> | 0 | `cat` | $9 + 1$ | **10** |
> | | `cat to` | $0 + 16$ | |
> | | `cat to go` | $\infty$ | |

> [!NOTE]
>
> **Q. Give the subproblem, the recursion and the complexity.** *(DPV 6.2, 6.4)*
>
> **(a) Hotels stand at miles $\boldsymbol{a_1 < a_2 < \dots < a_n}$ of a road that starts at mile 0. You stop only at hotels, and the last stop is hotel $\boldsymbol{n}$. A day of $\boldsymbol{x}$ miles has the penalty $\boldsymbol{(200 - x)^2}$. Minimize the total penalty.**
>
> 1. **Type**: the road is cut into days → **sequence, cut into pieces**
> 2. **Subproblem**: $DP[j]$ = the min penalty to reach hotel $j$
> 3. **Guess** the last day, from hotel $i$ to hotel $j$ → the trip to hotel $i$ is left:
>
>    $$
>    DP[j] = \min_{0 \le i < j}\{DP[i] + (200 - (a_j - a_i))^2\}, \qquad DP[0] = 0, \quad a_0 = 0
>    $$
>
> 4. **Solution** $DP[n]$, **order** $j = 1, \dots, n$, **complexity** $n \times O(n)$ = $O(n^2)$
>
> **(b) A string $\boldsymbol{s[1..n]}$ and a function $\boldsymbol{\textbf{dict}(w)}$ that tells in $\boldsymbol{O(1)}$ whether the string $\boldsymbol{w}$ is a word. Can $\boldsymbol{s}$ be split into words?**
>
> 1. **Type**: the string is cut into words → **sequence, cut into pieces**
> 2. **Subproblem**: $DP[j]$ = true if $s[1..j]$ can be split into words
> 3. **Guess** the last word, $s[i + 1..j]$ → the prefix $s[1..i]$ is left:
>
>    $$
>    DP[j] = \bigvee_{0 \le i < j}\big(DP[i] \wedge \text{dict}(s[i + 1..j])\big), \qquad DP[0] = \text{true}
>    $$
>
> 4. **Solution** $DP[n]$, **order** $j = 1, \dots, n$, **complexity** $n \times O(n)$ = $O(n^2)$

## 5. Parenthesization

- **Interval**:
  - **parenthesization**: matrices $A[1], \dots, A[n]$, $A[i]$ of size $p_{i-1} \times p_i$. A $p \times q$ by $q \times r$ product costs $pqr$. Find the order of the multiplications of least cost for $A[1] \cdots A[n]$.
    - **subproblem**: $DP[i, j]$ = the min cost of $A[i] \cdots A[j]$
    - **guess** the outermost (last) multiplication, $(A[i] \cdots A[k]) \cdot (A[k + 1] \cdots A[j])$ → 2 substrings are left:

      $$
      DP[i, j] = \min_{i \le k < j}\{DP[i, k] + DP[k + 1, j] + p_{i-1}\, p_k\, p_j\}, \qquad DP[i, i] = 0
      $$

    - **solution** $DP[1, n]$, **order** increasing $j - i$, **complexity** $n^2 \times O(n)$ = $\Theta(n^3)$

### 5.1 Code

```python
import math

def matrix_chain(p):                 # A[i] is p[i-1] x p[i], i = 1..n
    n = len(p) - 1
    DP = {}                          # DP[i, j] = min cost of A[i]..A[j]
    K = {}                           # K[i, j] = its best last cut
    for i in range(1, n + 1):
        DP[i, i] = 0

    for size in range(2, n + 1):     # increasing substring size
        for i in range(1, n - size + 2):
            j = i + size - 1
            DP[i, j] = math.inf
            for k in range(i, j):    # guess the outermost multiplication, after A[k]
                cost = DP[i, k] + DP[k + 1, j] + p[i - 1] * p[k] * p[j]
                if cost < DP[i, j]:
                    DP[i, j], K[i, j] = cost, k
    return DP[1, n], K

def parens(K, i, j):                 # the parentheses, from the cuts
    if i == j:
        return f"A{i}"
    k = K[i, j]
    return "(" + parens(K, i, k) + parens(K, k + 1, j) + ")"
```

- $A$: $n \times 1$, $B$: $1 \times n$, $C$: $n \times 1$, the order matters:

  $$
  (AB)C: \ n \cdot 1 \cdot n + n \cdot n \cdot 1 = \Theta(n^2) \qquad A(BC): \ 1 \cdot n \cdot 1 + n \cdot 1 \cdot 1 = \Theta(n)
  $$

### 5.2 True or False

> [!NOTE]
>
> **Q. Parenthesization. $\boldsymbol{A[i]}$ is $\boldsymbol{p_{i-1} \times p_i}$, and an $\boldsymbol{a \times b}$ times a $\boldsymbol{b \times c}$ matrix costs $\boldsymbol{abc}$. $\boldsymbol{DP[i, j]}$ = the min cost of $\boldsymbol{A[i] \cdots A[j]}$. True or false?** *(slide question, MIT 6.006)*
>
> **(a) The number $\boldsymbol{r_n}$ of parenthesizations of $\boldsymbol{n}$ matrices is polynomial in $\boldsymbol{n}$.**
>
> ❌: exponential: 1, 1, 2, 5, 14, 42, …
>
> $$
> r_n = \sum_{k=1}^{n-1} r_k\, r_{n-k}
> $$
>
> **(b) Alice does the cheapest multiplication first, and repeats. Optimal.**
>
> ❌: sizes $1 \times 1$, $1 \times 3$, $3 \times 2$: $(A_1 A_2) A_3$ costs $3 + 6 = 9$, and $A_1 (A_2 A_3)$ costs $6 + 2 = 8$.
>
> **(c) Bob multiplies first at the largest inner dimension, to remove it. Optimal.**
>
> ❌: sizes $1 \times 1$, $1 \times 2$, $2 \times 3$: $A_1 (A_2 A_3)$ costs $6 + 3 = 9$, and $(A_1 A_2) A_3$ costs $2 + 6 = 8$.
>
> **(d) Subproblems on the prefixes $\boldsymbol{A[1] \cdots A[j]}$ are enough.**
>
> ❌: the cut after $A[k]$ leaves $A[k + 1] \cdots A[j]$, which is not a prefix: substrings $i..j$ are needed.
>
> **(e) Order: increasing substring size. Time: $\boldsymbol{\Theta(n^3)}$.**
>
> ✅: $DP[i, j]$ reads shorter substrings only. $\Theta(n^2)$ subproblems, $O(n)$ cuts each.
>
> **(f) To maximize $\boldsymbol{x_0\, o_0\, x_1 \cdots o_{n-1}\, x_n}$ by its parentheses, the $\boldsymbol{x_i}$ of any sign and each $\boldsymbol{o_i}$ a $\boldsymbol{+}$ or a $\boldsymbol{\cdot}$, the largest value of each substring is enough.**
>
> ❌: 2 negative values can give the largest product: $(-1 \cdot (1 + 1)) \cdot (-1) = 2$ uses the smallest value, $-2$, of its left part. Keep the largest and the smallest.

### 5.3 Short Answers

> [!NOTE]
>
> **Q. Use DP to find the most efficient way to compute $\boldsymbol{A[1] \cdot A[2] \cdot A[3] \cdot A[4] \cdot A[5]}$, of sizes (rows, columns) $\boldsymbol{(5, 1), (1, 5), (5, 1), (1, 4), (4, 2)}$.** *(slide question)*
>
> **$\boldsymbol{A[1]((A[2] A[3])(A[4] A[5]))}$**, with **25** multiplications:
>
> $p = (5, 1, 5, 1, 4, 2)$. One row per substring $[i, j]$, by increasing size, with one candidate for each $k = i, \dots, j - 1$, from left to right:
>
> $$
> DP[i, k] + DP[k + 1, j] + p_{i-1}\, p_k\, p_j
> $$
>
> | Size | $DP[i, j]$ | Candidates | Value, $k^*$ |
> |---|---|---|---|
> | 2 | $[1, 2]$ | $5 \cdot 1 \cdot 5$ | 25, 1 |
> | 2 | $[2, 3]$ | $1 \cdot 5 \cdot 1$ | 5, 2 |
> | 2 | $[3, 4]$ | $5 \cdot 1 \cdot 4$ | 20, 3 |
> | 2 | $[4, 5]$ | $1 \cdot 4 \cdot 2$ | 8, 4 |
> | 3 | $[1, 3]$ | $0 + 5 + 5$, $25 + 0 + 25$ | 10, 1 |
> | 3 | $[2, 4]$ | $0 + 20 + 20$, $5 + 0 + 4$ | 9, 3 |
> | 3 | $[3, 5]$ | $0 + 8 + 10$, $20 + 0 + 40$ | 18, 3 |
> | 4 | $[1, 4]$ | $0 + 9 + 20$, $25 + 20 + 100$, $10 + 0 + 20$ | 29, 1 |
> | 4 | $[2, 5]$ | $0 + 18 + 10$, $5 + 8 + 2$, $9 + 0 + 8$ | 15, 3 |
> | 5 | $[1, 5]$ | $0 + 15 + 10$, $25 + 18 + 50$, $10 + 8 + 10$, $29 + 0 + 40$ | **25**, 1 |
>
> $k^*[1, 5] = 1$, $k^*[2, 5] = 3$ → $A[1]((A[2] A[3])(A[4] A[5]))$, cost $5 + 8 + 1 \cdot 1 \cdot 2 + 5 \cdot 1 \cdot 2 = 25$.

> [!NOTE]
>
> **Q. Analyzing a game. There are $\boldsymbol{N}$ pots of gold arranged linearly. Alice and Bob are playing the following game. They take alternate turns, and in each turn they remove (and win) one of the two pots at the two ends of the sequence. Alice plays first and both players know the amount of gold in each pot.**
>
> **In both cases write a recurrence relating the solution of a general subproblem to solutions of smaller subproblems. Then, analyze the running time of your algorithm, including the number of subproblems and the time spent per subproblem. Hint: your overall algorithm should be $\boldsymbol{O(N^2)}$.** *(HW9, DPV 6.13, 2024 HW9)*
>
> Pots $g_1, \dots, g_N$.
>
> **(a) Design an algorithm to find the maximum amount of gold that Alice can assure herself of winning. In this case Alice maximizes the minimum amount she can guarantee to win for any possible strategy of Bob. This corresponds to a max-min strategy for Alice.**
>
> 1. **Type**: each turn removes a pot at one of the 2 ends → the pots left are always $g_i, \dots, g_j$: an **interval**, ends removed
> 2. **Subproblem**: $DP[i, j]$ = the most gold Alice can assure herself from the pots $i..j$ when it is her turn
> 3. **Guess** the end Alice takes. Bob then takes either end → Alice is assured the smaller of the 2 values:
>
>    $$
>    \begin{gathered}
>    DP[i, j] = \max\begin{cases} g_i + \min\{DP[i + 2, j],\ DP[i + 1, j - 1]\} & \text{Alice takes } g_i\\ g_j + \min\{DP[i + 1, j - 1],\ DP[i, j - 2]\} & \text{Alice takes } g_j \end{cases}\\
>    DP[i, i] = g_i, \qquad DP[i, j] = 0 \ \ (i > j)
>    \end{gathered}
>    $$
>
> 4. **Solution** $DP[1, N]$, **order** increasing $j - i$, **complexity** $N^2 \times O(1)$ = $O(N^2)$
>
> **(b) Design an algorithm to find the maximum amount of gold that Alice can win assuming that Bob acts also strategically and solves the same problem of maximizing his total amount of gold assuming Alice is strategic. This is the case of a game and we will find a Nash equilibrium strategy!**
>
> 1. **Type**: the same **interval**, ends removed
> 2. **Subproblem**: $DP[i, j]$ = the most gold the player to move wins from the pots $i..j$
> 3. **Guess** the end the mover takes. The other player then moves on the rest and wins $DP$ of it → the mover wins all the other gold of $i..j$:
>
>    $$
>    DP[i, j] = \sum_{l=i}^{j} g_l - \min\{DP[i + 1, j],\ DP[i, j - 1]\}, \qquad DP[i, i] = g_i
>    $$
>
> 4. **Solution** $DP[1, N]$, **order** increasing $j - i$, **complexity** $N^2 \times O(1)$ = $O(N^2)$, each sum in $O(1)$ from prefix sums
>
> > Greedy, the larger end first ❌: on 2, 3, 1, 1 it wins 3. The optimum 4 starts with the right 1.
>
> **Same value as (a)**: the total gold is fixed, so a Bob who maximizes his gold minimizes Alice's. After Alice takes $g_i$, Bob wins $DP[i + 1, j]$ of the pots $i + 1..j$ and Alice the rest, the term of (a):
>
> $$
> \sum_{l=i+1}^{j} g_l - DP[i + 1, j] = \min\{DP[i + 2, j],\ DP[i + 1, j - 1]\}
> $$

> [!NOTE]
>
> **Q. Give the subproblem, the recursion and the complexity.** *(DPV 6.7, 6.9, 6.20)*
>
> **(a) A subsequence is palindromic if it reads the same from both ends. Find the length of the longest palindromic subsequence of $\boldsymbol{x[1..n]}$.**
>
> 1. **Type**: a palindrome is built from its 2 ends inwards → **interval, ends removed**
> 2. **Subproblem**: $DP[i, j]$ = the length of the longest palindromic subsequence of $x[i..j]$
> 3. **Guess** what the 2 ends do. Equal → both are in. Different → one of them is unused:
>
>    $$
>    \begin{gathered}
>    DP[i, j] = \begin{cases} 2 + DP[i + 1, j - 1] & x[i] = x[j]\\ \max\{DP[i + 1, j],\ DP[i, j - 1]\} & x[i] \ne x[j] \end{cases}\\
>    DP[i, i] = 1, \qquad DP[i, i - 1] = 0
>    \end{gathered}
>    $$
>
> 4. **Solution** $DP[1, n]$, **order** increasing $j - i$, **complexity** $n^2 \times O(1)$ = $O(n^2)$
>
> **(b) A string of length $\boldsymbol{n}$ must be cut at the positions $\boldsymbol{c_1 < \dots < c_m}$. Cutting a piece in 2 costs its length. Find the least total cost. E.g. length 20, cuts at 3 and 10: 3 first costs $\boldsymbol{20 + 17}$, 10 first costs $\boldsymbol{20 + 10}$.**
>
> 1. **Type**: a cut leaves 2 pieces, cut independently → **interval, split in 2**
> 2. **Subproblem**: $DP[i, j]$ = the min cost of all the cuts between the positions $c_i$ and $c_j$, with $c_0 = 0$ and $c_{m+1} = n$
> 3. **Guess** the first cut $c_k$ of this piece, of length $c_j - c_i$:
>
>    $$
>    DP[i, j] = (c_j - c_i) + \min_{i < k < j}\{DP[i, k] + DP[k, j]\}, \qquad DP[i, i + 1] = 0
>    $$
>
> 4. **Solution** $DP[0, m + 1]$, **order** increasing $j - i$, **complexity** $m^2 \times O(m)$ = $O(m^3)$
>
> **(c) Words $\boldsymbol{1 < 2 < \dots < n}$ in sorted order, word $\boldsymbol{i}$ looked up with frequency $\boldsymbol{p_i}$. Find the binary search tree of least cost $\boldsymbol{\sum_{i=1}^{n} p_i \cdot \textbf{depth}(i)}$, the root at depth 1.**
>
> 1. **Type**: the root splits the sorted words in 2 → **interval, split in 2**
> 2. **Subproblem**: $DP[i, j]$ = the min cost of a tree on the words $i, \dots, j$
> 3. **Guess** the root $k$, at depth 1 → each word of its 2 subtrees is 1 level deeper: every frequency of $i..j$ is added once:
>
>    $$
>    DP[i, j] = \sum_{l=i}^{j} p_l + \min_{i \le k \le j}\{DP[i, k - 1] + DP[k + 1, j]\}, \qquad DP[i, i - 1] = 0
>    $$
>
> 4. **Solution** $DP[1, n]$, **order** increasing $j - i$, **complexity** $n^2 \times O(n)$ = $O(n^3)$

## 6. Longest Common Subsequence

- **subsequence**: some characters, in order, not necessarily adjacent. **Substring**: adjacent ones

- **2 sequences**:
  - **LCS**: strings $x[1..n]$ and $y[1..m]$. Find the length of a longest common subsequence.
    - **subproblem**: $DP[i, j]$ = the LCS length of $x[1..i]$ and $y[1..j]$
    - **guess** what the last characters do. Equal → matched to each other. Different → one of them is unused:

      $$
      \begin{gathered}
      DP[i, j] = \begin{cases} 1 + DP[i - 1, j - 1] & x[i] = y[j]\\ \max\{DP[i - 1, j],\ DP[i, j - 1]\} & x[i] \ne y[j] \end{cases}\\
      DP[i, 0] = DP[0, j] = 0
      \end{gathered}
      $$

    - **solution** $DP[n, m]$, **order** increasing $i$, then $j$, **complexity** $nm \times O(1)$ = $\Theta(nm)$
  - **edit distance**: turn $x[1..n]$ into $y[1..m]$ at the least cost. An insert costs $c_{\text{ins}}$, a delete $c_{\text{del}}$, a substitution $c_{\text{sub}}$.
    - **subproblem**: $ED[i, j]$ = the least cost to turn $x[1..i]$ into $y[1..j]$
    - **guess** what happens to the last characters: $x[i]$ deleted, $y[j]$ inserted, or $x[i]$ kept or substituted as $y[j]$:

      $$
      \begin{gathered}
      ED[i, j] = \min\begin{cases} ED[i - 1, j] + c_{\text{del}}\\ ED[i, j - 1] + c_{\text{ins}}\\ ED[i - 1, j - 1] & x[i] = y[j]\\ ED[i - 1, j - 1] + c_{\text{sub}} & x[i] \ne y[j] \end{cases}\\
      ED[i, 0] = i\, c_{\text{del}}, \qquad ED[0, j] = j\, c_{\text{ins}}
      \end{gathered}
      $$

    - **solution** $ED[n, m]$, **order** increasing $i$, then $j$, **complexity** $nm \times O(1)$ = $\Theta(nm)$

### 6.1 Proofs

- **The LCS recursion is right**, by the last characters of $x[1..i]$ and $y[1..j]$:
  1. **equal**: some LCS matches these 2 characters → 1 + the LCS of the 2 shorter prefixes
     - replace the last match of any LCS by them: the same length
  2. **different**: they are not matched to each other → one of them is unused → drop it, and take the better of the 2 ways

### 6.2 Code

```python
def lcs(x, y):                       # the strings start at 0: x[i] is x[i - 1] here
    n, m = len(x), len(y)
    DP = [[0] * (m + 1) for _ in range(n + 1)]      # DP[i][j] = LCS length of the prefixes

    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if x[i - 1] == y[j - 1]:
                DP[i][j] = 1 + DP[i - 1][j - 1]
            else:
                DP[i][j] = max(DP[i - 1][j], DP[i][j - 1])

    z = ""                           # the LCS, from its end
    i, j = n, m
    while i > 0 and j > 0:           # walk back from the bottom-right corner
        if x[i - 1] == y[j - 1]:
            z = x[i - 1] + z
            i, j = i - 1, j - 1
        elif DP[i - 1][j] >= DP[i][j - 1]:
            i = i - 1
        else:
            j = j - 1
    return z
```

```python
def edit_distance(x, y, c_ins, c_del, c_sub):
    n, m = len(x), len(y)
    ED = [[0] * (m + 1) for _ in range(n + 1)]      # ED[i][j]: x[1..i] into y[1..j]
    for i in range(1, n + 1):
        ED[i][0] = i * c_del         # delete x[1..i]
    for j in range(1, m + 1):
        ED[0][j] = j * c_ins         # insert y[1..j]

    for i in range(1, n + 1):
        for j in range(1, m + 1):
            delete = ED[i - 1][j] + c_del           # delete x[i]
            insert = ED[i][j - 1] + c_ins           # insert y[j]
            last = ED[i - 1][j - 1]                 # match
            if x[i - 1] != y[j - 1]:
                last = last + c_sub                 # substitute
            ED[i][j] = min(delete, insert, last)
    return ED[n][m]
```

- the slides' alignment costs $5\,c_{\text{ins}} + 8\,c_{\text{del}} + 2\,c_{\text{sub}}$:

  ```text
  x: _ _ _ H I E R O _ G _ L Y P H O L O G Y
  y: M I C H _ E L A N G E L _ _ _ O _ _ _ _
  ```

### 6.3 True or False

> [!NOTE]
>
> **Q. LCS. $\boldsymbol{DP[i, j]}$ = the LCS length of $\boldsymbol{x[1..i]}$ and $\boldsymbol{y[1..j]}$, $\boldsymbol{\lvert x \rvert = n}$, $\boldsymbol{\lvert y \rvert = m}$. True or false?** *(slides, Stanford online)*
>
> **(a) 2 strings have only one LCS.**
>
> ❌: AB and BA have the LCSs A and B.
>
> **(b) If $\boldsymbol{x[i] = y[j]}$, some LCS of the 2 prefixes matches $\boldsymbol{x[i]}$ with $\boldsymbol{y[j]}$.**
>
> ✅: replace the last match of any LCS by this one: the same length.
>
> **(c) Alice: if $\boldsymbol{x[i] \ne y[j]}$, then $\boldsymbol{DP[i, j] = DP[i - 1, j - 1]}$.**
>
> ❌: AB and BA: $DP[2, 2] = 1$ but $DP[1, 1] = 0$. Only one of the 2 last characters must go.
>
> **(d) Bob matches $\boldsymbol{x[1]}$ with its first occurrence in $\boldsymbol{y}$, if any, and repeats on what follows. An LCS.**
>
> ❌: CAB and ABC: he matches C and stops with length 1. The LCS is AB.
>
> **(e) The length alone needs $\boldsymbol{O(\min(n, m))}$ space.**
>
> ✅: row $i$ reads rows $i - 1$ and $i$ only: keep 2 rows, laid along the shorter string.
>
> **(f) Longest common substring: the mismatch case becomes 0, and the answer is the last entry.**
>
> ❌: 0 is right, the entry being the longest common suffix of the 2 prefixes. But the answer is the **largest** entry.
>
> **(g) An LCS is read back from the table in $\boldsymbol{O(n + m)}$.**
>
> ✅: walk back from $[n, m]$: diagonally on a match, else to the larger neighbor. Each step lowers $i$ or $j$.

> [!NOTE]
>
> **Q. Edit distance. $\boldsymbol{ED[i, j]}$ = the least cost to turn $\boldsymbol{x[1..i]}$ into $\boldsymbol{y[1..j]}$: an insert costs $\boldsymbol{c_{\text{ins}}}$, a delete $\boldsymbol{c_{\text{del}}}$, a substitution $\boldsymbol{c_{\text{sub}}}$. True or false?** *(slides, Stanford online)*
>
> **(a) $\boldsymbol{ED[i, 0] = i\, c_{\text{del}}}$ and $\boldsymbol{ED[0, j] = j\, c_{\text{ins}}}$.**
>
> ✅: delete all of $x[1..i]$, insert all of $y[1..j]$.
>
> **(b) $\boldsymbol{ED[i, j]}$ is the least of 3 cases, by what happens to the last characters.**
>
> ✅: delete $x[i]$, insert $y[j]$, or match or substitute the 2.
>
> **(c) With $\boldsymbol{c_{\text{ins}} = c_{\text{del}} = 1}$ and no substitution, $\boldsymbol{ED[n, m] = n + m - 2 \cdot \text{LCS}}$.**
>
> ✅: every character outside an LCS is deleted or inserted. The slides' pair: $15 + 12 - 2 \cdot 5 = 17$.
>
> **(d) Turning $\boldsymbol{x}$ into $\boldsymbol{y}$ always costs the same as turning $\boldsymbol{y}$ into $\boldsymbol{x}$.**
>
> ❌: only if $c_{\text{ins}} = c_{\text{del}}$: A into the empty string costs $c_{\text{del}}$, and back $c_{\text{ins}}$.
>
> **(e) If a run of $\boldsymbol{k}$ gaps costs $\boldsymbol{ak + b}$, the alignment still takes $\boldsymbol{O(nm)}$.**
>
> ✅: keep 3 tables, by what the last column holds: 2 characters, a gap in $x$, or a gap in $y$. A gap then extends a run for $a$, or opens one for $a + b$.
>
> **(f) Whether $\boldsymbol{y}$ is a rearrangement of $\boldsymbol{x}$ needs a DP.**
>
> ❌: sort both and compare: $O(n \log n)$.

### 6.4 Short Answers

> [!NOTE]
>
> **Q. Find LCS of BDCABA and ABCBDAB.** *(slide exercise)*
>
> **BCBA**, length 4:
>
> <img src="assets/lec10.2-lcs-table.png" alt="LCS table of ABCBDAB and BDCABA with arrows; the shaded path from 4 spells BCBA" style="zoom:30%;" />
>
> $x$ = ABCBDAB (rows), $y$ = BDCABA (columns). A diagonal arrow is a match, $+1$. The others copy the larger neighbor.
>
> Walk back from the corner 4: the diagonal arrows give A, B, C, B, reversed BCBA. BCAB and BDAB are LCSs too.

> [!NOTE]
>
> **Q. Align $\boldsymbol{X}$ = ATC and $\boldsymbol{Y}$ = TCAG to maximize the total score. A match scores 3, a mismatch scores 0, and a gap scores 1. The alignment must use every character in order.** *(DP tutorial)*
>
> **(a) Fill the DP table, a row for each prefix of $\boldsymbol{Y}$ and a column for each prefix of $\boldsymbol{X}$. What is the optimal score?**
>
> The optimal score is **9**:
>
> **2 sequences** → $DP[i, j]$ = the best score for $Y[1..i]$ with $X[1..j]$. Guess the last column of the alignment:
>
> $$
> \begin{gathered}
> DP[i, j] = \max\begin{cases} DP[i - 1, j - 1] + \sigma(Y_i, X_j) & \text{align the two characters}\\ DP[i - 1, j] + 1 & \text{align } Y_i \text{ with a gap}\\ DP[i, j - 1] + 1 & \text{align } X_j \text{ with a gap} \end{cases}\\
> \sigma(Y_i, X_j) = \begin{cases} 3 & Y_i = X_j\\ 0 & Y_i \ne X_j \end{cases} \qquad DP[0, j] = j, \qquad DP[i, 0] = i
> \end{gathered}
> $$
>
> | $Y \backslash X$ | $\emptyset$ | A | T | C |
> |---|---|---|---|---|
> | $\emptyset$ | **0** | **1** | 2 | 3 |
> | T | 1 | 2 | **4** | 5 |
> | C | 2 | 3 | 5 | **7** |
> | A | 3 | 5 | 6 | **8** |
> | G | 4 | 6 | 7 | **9** |
>
> e.g. $DP[2, 3] = \max\{4 + 3,\ 5 + 1,\ 5 + 1\} = 7$.
>
> **(b) Give one alignment with that score.**
>
> Walk back along the bold cells: gap G, gap A, match C, match T, gap A, then reverse:
>
> | $X$ | A | T | C | $-$ | $-$ |
> |---|---|---|---|---|---|
> | $Y$ | $-$ | T | C | A | G |
> | score | 1 | 3 | 3 | 1 | 1 |
>
> Lengths $m$ and $n$: the table takes $O(mn)$ time and space, the walk $O(m + n)$.

## 7. Activity Scheduling

- **compatible** activities $[s_i, f_i)$ and $[s_j, f_j)$: they don't overlap, touching allowed
- most activities: smallest **finishing time** first

- **Sequence, elements chosen**:
  - **activity scheduling**: activities $a_i = [s_i, f_i)$ of values $v_i$, sorted by start. Maximize the total value of compatible activities, their number when every $v_i = 1$.
    - **subproblem**: $DP[i]$ = the best value from $a_i, \dots, a_n$
    - **guess** $a_i$ in or out. In → $a_{p(i)}, \dots, a_n$ are left, $p(i)$ = the first activity that starts at or after $f_i$:

      $$
      \begin{gathered}
      DP[i] = \max\{v_i + DP[p(i)],\ DP[i + 1]\}, \qquad DP[n + 1] = 0\\
      p(i) = \begin{cases} \min\{k : s_k \ge f_i\} & \text{if there is one}\\ n + 1 & \text{else} \end{cases}
      \end{gathered}
      $$

    - **solution** $DP[1]$, **order** $i = n, \dots, 1$, **complexity** $n \times O(1)$ after the sort and a binary search per $p(i)$: $O(n \log n)$
      - sorted by finishing time instead: still right when every $v_i = 1$, ❌ with values

### 7.1 Proofs

- **The smallest finishing time first is optimal**: greedy picks $g_1, \dots, g_m$, an optimum is $o_1, \dots, o_{n^*}$, both in time order.
  1. **greedy stays ahead**, by induction on $k$. $k = 1$: $g_1$ finishes first of all. $k \ge 2$:

     $$
     \begin{aligned}
     & f(g_{k-1}) \le f(o_{k-1}) \le s(o_k) && (\text{hypothesis, } o_k \text{ follows } o_{k-1})\\
     \implies\ & o_k \text{ is free when greedy picks } g_k\\
     \implies\ & f(g_k) \le f(o_k) && (g_k \text{ finishes first of the free ones})
     \end{aligned}
     $$

  2. greedy does not stop early:

     $$
     n^* > m \implies f(g_m) \le f(o_m) \le s(o_{m+1}) \implies o_{m+1} \text{ is free after } g_m: \text{ impossible}
     $$

<img src="assets/lec10.2-greedy-ahead.png" alt="g_k finishes no later than o_k, so greedy fits at least as many" style="zoom:25%;" />

### 7.2 Code

```python
import math

def schedule_greedy(acts):           # acts = [(s, f), ...]
    chosen = []
    last = -math.inf                 # finishing time of the last chosen one
    for s, f in sorted(acts, key=lambda a: a[1]):   # smallest finishing time first
        if s >= last:                # compatible
            chosen.append((s, f))
            last = f
    return chosen
```

- the slides' 11 activities, sorted by finishing time: greedy takes the bold ones, 4

| $i$ | **1** | 2 | 3 | **4** | 5 | 6 | 7 | **8** | 9 | 10 | **11** |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $s_i$ | 1 | 3 | 0 | 5 | 3 | 5 | 6 | 8 | 8 | 2 | 12 |
| $f_i$ | 4 | 5 | 6 | 7 | 9 | 9 | 10 | 11 | 12 | 14 | 16 |

```python
import bisect

def schedule_dp(acts):               # acts = [(s, f), ...]
    acts = sorted(acts)              # by starting time
    starts = [s for s, f in acts]
    n = len(acts)
    DP = [0] * (n + 1)               # DP[i] = most activities from acts[i..n-1], DP[n] = 0

    for i in range(n - 1, -1, -1):   # suffixes, shortest first
        s, f = acts[i]
        p = bisect.bisect_left(starts, f)       # binary search: the first start >= f
        DP[i] = max(1 + DP[p], DP[i + 1])       # include it, exclude it
    return DP[0]
```

<img src="assets/lec10.2-activities.png" alt="Activities a to h on the time axis 0 to 11" style="zoom:30%;" />

- the activities a to h of the figure, by starting time: skip a, take b, then e, then h

| | a | b | c | d | e | f | g | h |
|---|---|---|---|---|---|---|---|---|
| $p(i)$ | g | e | f | h | h | – | – | – |
| $1 + DP[p(i)]$ | 2 | **3** | 2 | 2 | **2** | 1 | 1 | **1** |
| $DP[i + 1]$ | 3 | 2 | 2 | 2 | 1 | 1 | 1 | 0 |
| $DP[i]$ | **3** | 3 | 2 | 2 | 2 | 1 | 1 | 1 |

### 7.3 True or False

> [!NOTE]
>
> **Q. Greedy rules for the most activities. A rule takes its best activity, drops those that overlap it, and repeats. True or false?** *(slide question, MIT 6.046, CLRS 16.1)*
>
> **(a) The shortest duration first is optimal.**
>
> ❌: $[0, 3)$, $[2, 4)$, $[3, 6)$: the shortest one blocks the 2 others.
>
> <img src="assets/g10q-act-a.svg" alt="The activities [0, 3) and [3, 6) in one row, and the shorter [2, 4) below, overlapping both" />
>
> **(b) The smallest starting time first is optimal.**
>
> ❌: $[0, 3)$, $[1, 2)$, $[2, 3)$: the first one blocks the 2 others.
>
> <img src="assets/g10q-act-b.svg" alt="The activities [1, 2) and [2, 3) in one row, and [0, 3) below, overlapping both" />
>
> **(c) The smallest finishing time first is optimal.**
>
> ✅: greedy stays ahead: its $k$-th activity ends no later than an optimum's.
>
> **(d) The largest starting time first is optimal.**
>
> ✅: (c) with time reversed.
>
> **(e) With equal durations, the smallest starting time first is optimal.**
>
> ✅: the same order as by finishing time.
>
> **(f) The fewest overlaps with other activities first is optimal.**
>
> ❌: below it takes the middle one, then one on each side: 3, not 4.
>
> <img src="assets/g10q-act-f.svg" alt="4 disjoint activities in a row. Below them one activity over the middle gap, and 3 copies of an activity over each outer gap. The middle one overlaps 2 activities, every other at least 3" />

> [!NOTE]
>
> **Q. Activities with values. Activity $\boldsymbol{a_i}$ has value $\boldsymbol{v_i}$, maximize the total value. $\boldsymbol{p(i)}$ = the first activity after $\boldsymbol{a_i}$ in the list that starts at or after $\boldsymbol{f_i}$, $\boldsymbol{DP[i]}$ = the best value from $\boldsymbol{a_i, \dots, a_n}$. True or false?** *(slides, MIT 6.046)*
>
> **(a) The smallest finishing time first is still optimal.**
>
> ❌: $a_1 = [1, 2)$ and $a_2 = [2, 3)$ of value 1, $a_3 = [0, 4)$ of value 3. It takes $a_1$ and $a_2$, value 2, and $a_3$ alone is worth 3.
>
> <img src="assets/g10q-val-a.svg" alt="a_1 = [1, 2) and a_2 = [2, 3) of value 1, a_3 = [0, 4) of value 3" />
>
> **(b) Alice takes the largest value first. Optimal.**
>
> ❌: $[0, 2)$ of value 3 blocks $[0, 1)$ and $[1, 2)$ of value 2 each: 3 against 4.
>
> <img src="assets/g10q-val-b.svg" alt="The activity [0, 2) of value 3 above the activities [0, 1) and [1, 2) of value 2 each" />
>
> **(c) Sorted by starting time: $\boldsymbol{DP[i] = \max\{v_i + DP[p(i)],\ DP[i + 1]\}}$.**
>
> ✅: take $a_i$ or not. After $a_i$, exactly the activities from $p(i)$ on are free.
>
> **(d) Sorted by finishing time, the same recursion is right.**
>
> ❌: an activity after $p(i)$ may start before $f_i$. In (a), sorted $a_1, a_2, a_3$: $DP[2] = 3$ takes $a_3$, so $DP[1] = v_1 + DP[2] = 4$ puts $a_1$ with $a_3$, which overlap. The optimum is 3.
>
> **(e) With every $\boldsymbol{v_i = 1}$, the recursion of (c) is right when sorted by finishing time.**
>
> ✅: $a_{p(i)}$ finishes first of $a_{p(i)}, \dots, a_n$, so a largest set of them starts with it. Its other activities start at or after $f_{p(i)} > f_i$, so the whole set is compatible with $a_i$.
>
> **(f) (c) runs in $\boldsymbol{O(n \log n)}$.**
>
> ✅: a sort, a binary search for each $p(i)$, then $\Theta(n)$ for the table.
>
> **(g) For the most activities, the DP over pairs $\boldsymbol{DP[i, j] = \max_{a_k \in S_{ij}}\{DP[i, k] + DP[k, j] + 1\}}$, $\boldsymbol{S_{ij}}$ = those between $\boldsymbol{a_i}$ and $\boldsymbol{a_j}$, takes $\boldsymbol{O(n^3)}$.**
>
> ✅: $O(n^2)$ pairs, $O(n)$ guesses each. The suffix DP and greedy are faster.

### 7.4 Short Answers

> [!NOTE]
>
> **Q. Sites at miles $\boldsymbol{m_1 < m_2 < \dots < m_n}$ of a road. A restaurant at site $\boldsymbol{i}$ earns $\boldsymbol{p_i > 0}$, and 2 restaurants must be at least $\boldsymbol{k}$ miles apart. Maximize the total profit. Give the subproblem, the recursion and the complexity.** *(DPV 6.3)*
>
> 1. **Type**: some sites are chosen → **sequence, elements chosen**: the activities $[m_i, m_i + k)$ of values $p_i$
> 2. **Subproblem**: $DP[i]$ = the max profit from the sites $1, \dots, i$
> 3. **Guess** site $i$ in or out. In → only the sites up to mile $m_i - k$ are left, the first $q(i)$:
>
>    $$
>    \begin{gathered}
>    DP[i] = \max\{DP[i - 1],\ p_i + DP[q(i)]\}, \qquad DP[0] = 0\\
>    q(i) = \#\{j : m_j \le m_i - k\}
>    \end{gathered}
>    $$
>
> 4. **Solution** $DP[n]$, **order** $i = 1, \dots, n$, **complexity** $n \times O(1)$ = $O(n)$, as $q(i)$ only grows with $i$: one pointer

## 8. Traveling Salesman Problem

- **Hamiltonian** path, cycle: through every node exactly once. **TSP**: a cheapest Hamiltonian cycle

- **Subset**:
  - **TSP**: cities $1, \dots, n$, distances $w(i, j)$. Find a cheapest cycle through every city exactly once.
    - **subproblem**: $DP[1 \to j, S]$ = the min cost of a path from 1 to $j$ through each city of $S$ exactly once, $1, j \in S$
    - **guess** the city $i$ before $j$ → a path from 1 to $i$ through $S \setminus \{j\}$ is left:

      $$
      \begin{gathered}
      DP[1 \to j, S] = \min_{i \in S \setminus \{1, j\}}\{DP[1 \to i, S \setminus \{j\}] + w(i, j)\}\\
      DP[1 \to j, \{1, j\}] = w(1, j)
      \end{gathered}
      $$

    - **solution** $\min_{2 \le j \le n}\{DP[1 \to j, \{1, \dots, n\}] + w(j, 1)\}$, **order** increasing $\lvert S \rvert$, **complexity** $n 2^n \times O(n)$ = $O(n^2 2^n)$

### 8.1 Code

```python
import itertools

def tsp(w):                          # cities 0..n-1, w[i][j] = w(i, j), tour from city 0
    n = len(w)
    DP = {}                          # DP[S, j] = cheapest path 0 -> j through all of S
    for j in range(1, n):            # S: a frozenset, city 0 left out
        DP[frozenset([j]), j] = w[0][j]

    for size in range(2, n):         # increasing |S|
        for S in itertools.combinations(range(1, n), size):
            S = frozenset(S)
            for j in S:
                T = S - {j}
                DP[S, j] = min(DP[T, i] + w[i][j] for i in T)   # i = the city before j

    full = frozenset(range(1, n))
    return min(DP[full, j] + w[j][0] for j in full)
```

<img src="assets/g10-ham-path-w.svg" alt="A Hamiltonian path from 1 to j in S is one from 1 to i in S \ {j} plus the edge w(i, j)" />

- the last edge of the tour is $(j, 1)$, the rest is a cheapest Hamiltonian path from 1 to $j$

### 8.2 True or False

> [!NOTE]
>
> **Q. TSP. Complete graph, distances $\boldsymbol{w(i, j)}$: the cheapest tour from city 1 through every city once and back. True or false?** *(slides)*
>
> **(a) Trying every tour means $\boldsymbol{(n - 1)!}$ orders.**
>
> ✅: the orders of the other $n - 1$ cities.
>
> **(b) Alice's subproblem: $\boldsymbol{D[j, k]}$ = the cheapest path $\boldsymbol{1 \rightsquigarrow j}$ through $\boldsymbol{k}$ cities. Enough.**
>
> ❌: the rest of the tour must avoid exactly the cities already used: the set $S$ itself is needed, not its size.
>
> **(c) $\boldsymbol{DP[1 \to j, S]}$ = the min cost of a path from 1 to $\boldsymbol{j}$ through each city of $\boldsymbol{S}$ exactly once. At most $\boldsymbol{n 2^n}$ entries, and the DP takes $\boldsymbol{O(n^2 2^n)}$.**
>
> ✅: $2^n$ sets, $n$ ends, and $O(n)$ guesses of the city before $j$.
>
> **(d) So the DP solves TSP in polynomial time.**
>
> ❌: exponential, yet far below $(n - 1)!$.
>
> **(e) The DP needs the triangle inequality.**
>
> ❌: it compares all the orders, whatever the distances.
>
> **(f) The same DP decides whether a graph has a Hamiltonian cycle.**
>
> ✅: weight 1 on the edges, $\infty$ elsewhere: a tour of cost $n$ exists $\iff$ the graph has a Hamiltonian cycle.

### 8.3 Short Answers

> [!NOTE]
>
> **Q. Given a fully connected graph where edge weights represent pairwise distances between cities, what is the best order in which to visit them, to minimize the overall distance traveled? Design a cycle that starts and ends in city $\boldsymbol{A}$, includes all other cities exactly once, and has minimum total length.** *(slide question)*
>
> <img src="assets/g10-tsp-graph.svg" alt="Complete graph on A to E with distances AB 2, AC 2, AD 1, AE 4, BC 3, BD 2, BE 3, CD 2, CE 2, DE 4" />
>
> **$\boldsymbol{A\,D\,B\,E\,C\,A}$**, length 10:
>
> $$
> w(A, D) + w(D, B) + w(B, E) + w(E, C) + w(C, A) = 1 + 2 + 3 + 2 + 2 = 10
> $$
>
> <img src="assets/g10-tsp-tour.svg" alt="The tour A D B E C A of length 10" />
>
> **No tour is shorter**: a tour has 2 edges at each city, at least as heavy as the city's 2 lightest edges, and each tour edge is counted at its 2 ends.
>
> | City | $A$ | $B$ | $C$ | $D$ | $E$ |
> |---|---|---|---|---|---|
> | its 2 lightest edges | $1 + 2$ | $2 + 2$ | $2 + 2$ | $1 + 2$ | $2 + 3$ |
>
> $$
> 2 \cdot \text{tour} \ge 3 + 4 + 4 + 3 + 5 = 19 \implies \text{tour} \ge 10
> $$
>
> **The DP by hand**: these 5 cities need $4 + 12 + 12 + 4 = 32$ entries. The 4 cities $A, B, C, E$ alone need $3 + 6 + 3 = 12$ entries $DP[A \to j, S]$, by increasing $\lvert S \rvert$:
>
> | $S \setminus \{A\}$ | $j = B$ | $j = C$ | $j = E$ |
> |---|---|---|---|
> | 1 city | 2 | 2 | 4 |
> | $BC$ | $2 + 3 = 5$ | $2 + 3 = 5$ | |
> | $BE$ | $4 + 3 = 7$ | | $2 + 3 = 5$ |
> | $CE$ | | $4 + 2 = 6$ | $2 + 2 = 4$ |
> | $BCE$ | $\min\{6 + 3,\ 4 + 3\} = 7$ | $\min\{7 + 3,\ 5 + 2\} = 7$ | $\min\{5 + 3,\ 5 + 2\} = 7$ |
>
> - a candidate, for each previous city $i$: the entry of the row $S \setminus \{j\}$ in the column $i$, plus $w(i, j)$
>
> $$
> TSP = \min\{7 + 2,\ 7 + 2,\ 7 + 4\} = 9
> $$
>
> Back from $j = C$: its 7 came from $E$, whose 5 came from $B$ → $A\,B\,E\,C\,A$, length $2 + 3 + 2 + 2 = 9$.

> [!NOTE]
>
> **Q. Garage sales $\boldsymbol{1, \dots, n}$: sale $\boldsymbol{j}$ is worth $\boldsymbol{v_j}$ to you, going from $\boldsymbol{i}$ to $\boldsymbol{j}$ costs $\boldsymbol{w(i, j)}$, and home is 0. Find a tour from home through some of the sales and back home that maximizes the total value minus the total cost, in $\boldsymbol{O(n^2 2^n)}$.** *(DPV 6.16)*
>
> 1. **Type**: some sales, visited in some order → **subset**, as in TSP
> 2. **Subproblem**: $DP[0 \to j, S]$ = the best value minus cost of a route from home to $j$ through each sale of $S$ exactly once, $j \in S$
> 3. **Guess** the sale $i$ before $j$ → a route from home to $i$ through $S \setminus \{j\}$ is left:
>
>    $$
>    \begin{gathered}
>    DP[0 \to j, S] = v_j + \max_{i \in S \setminus \{j\}}\{DP[0 \to i, S \setminus \{j\}] - w(i, j)\}\\
>    DP[0 \to j, \{j\}] = v_j - w(0, j)
>    \end{gathered}
>    $$
>
> 4. **Solution** $\max\{0,\ \max_{S,\ j \in S}\{DP[0 \to j, S] - w(j, 0)\}\}$, 0 for staying home, **order** increasing $\lvert S \rvert$, **complexity** $n 2^n \times O(n)$ = $O(n^2 2^n)$

## 9. New Problems

- **A DP answer has 4 steps**:
  1. **Type**: the input, and what a solution does with it → its row in the type table gives the subproblem and the guess
  2. **Subproblem**: $DP[\text{part}]$ = the best value of the same problem on a part of the input
  3. **Guess** the decision its type names → the **recursion**: try every choice, keep the best

     $$
     DP[\text{part}] = \operatorname*{best}_{\text{choices}}\{\text{value of the choice} + DP[\text{what is left}]\}
     $$

     - **initial conditions**: the parts with nothing left to decide
  4. **Solution**: the entry of the whole input. **Order** (topological sort): smaller parts first. **Complexity**: # subproblems $\times$ operations per subproblem
  - the solution itself: store each entry's best choice, follow the choices back from the solution entry
  - **by hand**: one line per entry, with its candidates and the choice that wins
    - an entry that reads few others (0/1 knapsack: 2) → go **top-down** from the solution entry: only the entries it needs
- **The type gives the subproblem and the guess**:

| Type | Subproblem | Guess | Complexity | Problems |
|---|---|---|---|---|
| **sequence**, cut into pieces | prefix $1..j$ or suffix $i..n$ | the last or first piece | $n \times O(n)$ | rod, text, coin change, hotels, word split |
| **sequence**, elements chosen | prefix $1..j$ or suffix $i..n$ | its end element: in or out | $n \times O(1)$ | activities, restaurants |
| **sequence**, a choice limits the next | the best one **ending at** $j$ | the element before $j$ | $n \times O(n)$, contiguous: $n \times O(1)$ | contiguous sum, bridges |
| **2 sequences** | 2 prefixes $1..i$ and $1..j$ | the 2 last elements: matched, or 1 unused | $nm \times O(1)$ | LCS, edit distance, alignment |
| **interval**, split in 2 | substring $i..j$ | where it splits: $k$ | $n^2 \times O(n)$ | matrices, string cuts, BST, cloth |
| **interval**, ends removed | substring $i..j$ | what its 2 ends do | $n^2 \times O(1)$ | pots, palindrome |
| **knapsack** | prefix $1..i$ + the room left $X$ | item $i$: in or out | # items $\times$ sack size $\times\ O(1)$ | knapsack, subset sum, partition |
| **tree** | the subtree of $v$ | $v$: in or out. A path: the children it enters | $O(n)$ | coins on a tree, vertex cover, diameter |
| **graph**, paths | a node $v$, + a counter $k$ if cycles | the last edge $(u, v)$ | DAG $\lvert V \rvert + \lvert E \rvert$, counter $\lvert V \rvert \lvert E \rvert$ | DAG paths, $\le k$ edges |
| **graph**, all pairs | a pair $i, j$ + the nodes allowed $1..m$ | the path passes $m$ or not | $n^3 \times O(1)$ | Floyd–Warshall |
| **subset** | a set $S$ + its last element $j$ | the element before $j$ | $n 2^n \times O(n)$ | TSP, garage sale |
| **process**, move by move | the state: all that the rest depends on | the next move | # states $\times$ moves $\times$ outcomes of a move | teams, eggs, MDP |

### 9.1 True or False

> [!NOTE]
>
> **Q. What the subproblem must hold. True or false?** *(DP tutorial, DPV 6.5, Berkeley CS170)*
>
> **(a) $\boldsymbol{c_n}$ = the number of binary strings of length $\boldsymbol{n}$ with no 2 consecutive 1s: $\boldsymbol{c_n = c_{n-1} + c_{n-2}}$.**
>
> ✅: a string that ends in 0 has any valid string before it. One that ends in 1 has a 0 before that 1.
>
> **(b) A board of 4 rows and $\boldsymbol{n}$ columns, an integer on each square. Pebbles go on squares, no 2 on squares that share a side, to cover the largest sum. The subproblem holds the last column's pattern, one of 8 legal ones.**
>
> ✅: a column's pattern $Q$ is only limited by the pattern $P$ of the column before it: no row in common. $8n$ entries, 8 guesses each: $O(n)$.
>
> <img src="assets/g10-pebble-patterns.svg" alt="The 8 legal patterns of a column: none, {1}, {2}, {3}, {4}, {1, 3}, {1, 4}, {2, 4}" />
>
> **(c) Alice, for the heaviest connected subgraph of a tree, weights of any sign: $\boldsymbol{N[v] = \max(0, w(v)) + \sum_{c:\, N[c] > 0} N[c]}$. Correct.**
>
> ❌: below she returns 40 for $\{A, B\}$, which is not connected. Dropping $v$ must drop its children's parts too.
>
> <img src="assets/g10-henry.svg" alt="Root R of weight -10 with children A and B of weight 20: the set {A, B} of weight 40 is not connected, the best connected subgraph {R, A, B} weighs 30" />
>
> **(d) Fix: $\boldsymbol{N'[v]}$ = the best connected subgraph of $\boldsymbol{v}$'s subtree that contains $\boldsymbol{v}$, $\boldsymbol{N'[v] = w(v) + \sum_{c} \max\{0, N'[c]\}}$.**
>
> ✅: each child's part joins or not, independently. The answer is the best entry, in $O(\lvert V \rvert)$:
>
> $$
> \max(\{0\} \cup \{N'[v] : v \in V\})
> $$
>
> **(e) Second-shortest path lengths in a DAG: one value $\boldsymbol{d_2[v]}$ per node is enough.**
>
> ❌: $d_2[v]$ comes from $d_1[u]$ or from $d_2[u]$ of a predecessor $u$: keep the 2 smallest at each node.

### 9.2 Short Answers

> [!NOTE]
>
> **Q. A contiguous subsequence of a list $\boldsymbol{S}$ is a subsequence made up of consecutive elements of $\boldsymbol{S}$. For instance, if $\boldsymbol{S}$ is $\boldsymbol{5, 15, -30, 10, -5, 40, 10}$, then $\boldsymbol{15, -30, 10}$ is a contiguous subsequence but $\boldsymbol{5, 15, 40}$ is not. Give a linear-time algorithm for the following task:**
>
> **Input: A list of numbers, $\boldsymbol{a_1, a_2, \dots, a_n}$.**
>
> **Output: The contiguous subsequence of maximum sum (a subsequence of length zero has sum zero).**
>
> **For the preceding example, the answer would be $\boldsymbol{10, -5, 40, 10}$, with a sum of 55. Note that we never get a negative value since we can always have the zero value by choosing a subsequence of length zero.**
>
> **(Hint: For each $\boldsymbol{j \in \{1, \dots, n\}}$, consider contiguous subsequences ending exactly at position $\boldsymbol{j}$.)** *(HW9, DPV 6.1, 2024 HW9)*
>
> 1. **Type**: contiguous: a subsequence that ends at $j$ continues one that ends at $j - 1$ → **sequence**, the best one **ending at** $j$
> 2. **Subproblem**: $DP[j]$ = the largest sum of a contiguous subsequence that ends exactly at $j$ or is empty
> 3. **Guess**: it is empty, or it is $a_j$ after the best one for $j - 1$:
>
>    $$
>    DP[j] = \max\{0,\ DP[j - 1] + a_j\}, \qquad DP[0] = 0
>    $$
>
> 4. **Solution** $\max_{0 \le j \le n} DP[j]$, as the best subsequence ends at some $j$, **order** $j = 1, \dots, n$, **complexity** $n \times O(1)$ = $O(n)$
>    - the subsequence itself, for $j$ attaining the max, in one more scan:
>
>      $$
>      \begin{cases} \text{empty} & DP[j] = 0\\ a_{i+1}, \dots, a_j \text{ for the largest } i < j \text{ with } DP[i] = 0 & DP[j] > 0 \end{cases}
>      $$
>
> | $j$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
> |---|---|---|---|---|---|---|---|---|
> | $a_j$ | | 5 | 15 | $-30$ | 10 | $-5$ | 40 | 10 |
> | $DP[j]$ | 0 | 5 | 20 | **0** | 10 | 5 | 45 | **55** |
>
> → 55, from $DP[3] = 0$: $a_4, \dots, a_7 = 10, -5, 40, 10$.

> [!NOTE]
>
> **Q. Suppose two teams, A and B, are playing a match to see who is the first to win $\boldsymbol{n}$ games (for some particular $\boldsymbol{n}$). We can suppose that A and B are equally competent, so each has a 50% chance of winning any particular game. Suppose they have already played $\boldsymbol{i + j}$ games, of which A has won $\boldsymbol{i}$ and B has won $\boldsymbol{j}$ ($\boldsymbol{i, j \le n}$). Give an efficient algorithm to compute the probability that A will go on to win the match. For example, if $\boldsymbol{i = n - 1}$ and $\boldsymbol{j = n - 3}$ then the probability that A will win the match is $\boldsymbol{\frac78}$, since it must win any of the next three games.** *(HW9, DPV 6.15, 2024 HW9)*
>
> 1. **Type**: the rest of the match depends only on the score $i : j$ → a **process**, the state is the score
> 2. **Subproblem**: $P(i, j)$ = the probability, over the remaining games, that A wins the match from the score $i : j$
> 3. **Condition** on who wins the next game, $\frac12$ each, an average in place of the best:
>
>    $$
>    P(i, j) = \begin{cases} 1 & i = n,\ j < n\\ 0 & j = n,\ i < n\\ \frac12 P(i + 1, j) + \frac12 P(i, j + 1) & i, j < n \end{cases}
>    $$
>
> 4. **Solution** $P(i, j)$ at the given score, **order** decreasing $i + j$, **complexity** at most $(n + 1)^2 \times O(1)$ = $O(n^2)$
>
> The example:
>
> $$
> \begin{aligned}
> P(n - 1, n - 1) &= \tfrac12 \cdot 1 + \tfrac12 \cdot 0 = \tfrac12\\
> P(n - 1, n - 2) &= \tfrac12 \cdot 1 + \tfrac12 \cdot \tfrac12 = \tfrac34\\
> P(n - 1, n - 3) &= \tfrac12 \cdot 1 + \tfrac12 \cdot \tfrac34 = \tfrac78
> \end{aligned}
> $$

> [!NOTE]
>
> **Q. Counting heads. $\boldsymbol{n}$ coins are tossed independently, coin $\boldsymbol{i}$ comes up heads with probability $\boldsymbol{p_i}$. Find the probability of exactly $\boldsymbol{k}$ heads in $\boldsymbol{O(n^2)}$.** *(DPV 6.10)*
>
> 1. **Type**: the coins one by one, and a count to reach → a prefix + a number, as in **knapsack**
> 2. **Subproblem**: $P(i, j)$ = the probability, over the tosses, of exactly $j$ heads among the coins $1, \dots, i$
> 3. **Condition** on coin $i$, heads or tails:
>
>    $$
>    \begin{gathered}
>    P(i, j) = p_i\, P(i - 1, j - 1) + (1 - p_i)\, P(i - 1, j)\\
>    P(0, 0) = 1, \qquad P(0, j) = 0 \ \ (j > 0), \qquad P(i, -1) = 0
>    \end{gathered}
>    $$
>
> 4. **Solution** $P(n, k)$, **order** increasing $i$, **complexity** $nk \times O(1)$ = $O(n^2)$, as $k \le n$

> [!NOTE]
>
> **Q. Cutting cloth. You are given a rectangular piece of cloth with dimensions $\boldsymbol{X \times Y}$, where $\boldsymbol{X}$ and $\boldsymbol{Y}$ are positive integers, and a list of $\boldsymbol{n}$ products that can be made using the cloth. For each product $\boldsymbol{i \in [1, n]}$, you know that a rectangle of cloth of dimensions $\boldsymbol{a_i \times b_i}$ is needed and that the final selling price of the product is $\boldsymbol{c_i}$. Assume $\boldsymbol{a_i}$, $\boldsymbol{b_i}$ and $\boldsymbol{c_i}$ are all positive integers. You have a machine that can cut any rectangular piece of cloth into two pieces either horizontally or vertically. Design an algorithm that determines the best return on the $\boldsymbol{X \times Y}$ piece of cloth, that is, a strategy for cutting the cloth so that the products made from the resulting pieces give the maximum sum of selling prices. You are free to make as many copies of a given product as you wish, or none if desired.** *(HW9, DPV 6.14, 2024 HW9)*
>
> 1. **Type**: a cut leaves 2 smaller rectangles, cut independently → **interval, split in 2**, in 2 dimensions
> 2. **Subproblem**: $DP[x, y]$ = the best return on an $x \times y$ piece
> 3. **Guess** the first cut, or sell the piece as it is:
>
>     <img src="assets/g10-cloth-cut.svg" alt="A vertical first cut at k leaves k by y and x-k by y, a horizontal one x by k and x by y-k" />
>
>    $$
>     DP[x, y] = \max\begin{cases} 0 & \text{scrap}\\ c_i & \text{each product } i \text{ with } (a_i, b_i) = (x, y)\\ DP[k, y] + DP[x - k, y] & 1 \le k < x\\ DP[x, k] + DP[x, y - k] & 1 \le k < y \end{cases}
>    $$
>
>    - a product smaller than the piece is reached by cutting off scrap
> 4. **Solution** $DP[X, Y]$, with each entry's best cut stored, **order** increasing $x$, $y$, **complexity** $XY \times O(X + Y)$, and $O(n)$ to place the products: $O(XY(X + Y) + n)$

> [!NOTE]
>
> **Q. Count the length-$\boldsymbol{n}$ binary strings with no two consecutive 1s. For $\boldsymbol{n = 2}$, the valid strings are 00, 01, and 10, so the answer is 3.** *(DP tutorial)*
>
> **(a) Define the subproblems and give a recurrence with base cases.**
>
> 1. **Type**: a string is written bit by bit, and a 1 limits the next bit → **sequence**, a choice limits the next: the subproblem holds the last bit
> 2. **Subproblem**: $a_i$, $b_i$ = the number of valid strings of length $i$ that end in 0, in 1
> 3. **Guess** the bit before the last one. A 0 follows either bit, a 1 only a 0. Counting → a sum:
>
>    $$
>    a_i = a_{i-1} + b_{i-1}, \qquad b_i = a_{i-1} \quad (i \ge 2), \qquad a_1 = b_1 = 1
>    $$
>
> 4. **Order** $i = 2, \dots, n$, **complexity** $n \times O(1)$ = $O(n)$, **solution**:
>
>    $$
>    \#\text{valid strings of length } n = \begin{cases} a_n + b_n & n \ge 1\\ 1 & n = 0 \ \ (\text{the empty string}) \end{cases}
>    $$
>
> | $i$ | 1 | 2 | 3 | 4 |
> |---|---|---|---|---|
> | $a_i$ | 1 | 2 | 3 | 5 |
> | $b_i$ | 1 | 1 | 2 | 3 |
> | $a_i + b_i$ | 2 | 3 | 5 | 8 |
>
> **(b) Give an iterative algorithm and analyze its running time.**
>
> - the DP of (a): $(a, b) = (a + b, a)$, $n - 1$ times from $(1, 1)$, return $a + b$
> - $O(n)$ additions, $O(1)$ space
> - $O(n)$-bit counts → $O(n^2)$ bit time

> [!NOTE]
>
> **Q. A building has $\boldsymbol{n}$ floors and you have $\boldsymbol{k}$ eggs. An egg survives a drop from floor $\boldsymbol{f}$ or below and breaks from every floor above, for an unknown $\boldsymbol{f \in \{0, \dots, n\}}$. A broken egg is gone. Find the fewest drops that find $\boldsymbol{f}$ in the worst case.** *(Stanford CS161 HW7)*
>
> 1. **Type**: after a drop the same problem is left, on fewer floors and maybe with 1 egg less → a **process**, the state is the floors and the eggs left
> 2. **Subproblem**: $DP[n, k]$ = the fewest drops that are enough for $n$ floors with $k$ eggs
> 3. **Guess** the floor $x$ of the first drop. It breaks → the $x - 1$ floors below, $k - 1$ eggs. It survives → the $n - x$ floors above, $k$ eggs. Take the worse of the 2 outcomes:
>
>    $$
>    \begin{gathered}
>    DP[n, k] = 1 + \min_{1 \le x \le n} \max\{DP[x - 1, k - 1],\ DP[n - x, k]\}\\
>    DP[0, k] = 0, \qquad DP[n, 1] = n
>    \end{gathered}
>    $$
>
> 4. **Solution** $DP[n, k]$, **order** increasing $n$, **complexity** $nk \times O(n)$ = $O(n^2 k)$

> [!NOTE]
>
> **Q. Define the subproblems, the recurrence and the running time.** *(DP problems reading)*
>
> **(a) Given a tree $\boldsymbol{T}$ of $\boldsymbol{N}$ nodes, where each node $\boldsymbol{i}$ has $\boldsymbol{C_i}$ coins attached with it. You have to choose a subset of nodes such that no two adjacent nodes are chosen and sum of coins attached with nodes in chosen subset is maximum.**
>
> On an array $A_1, \dots, A_N$ it is **sequence, elements chosen**, with $DP[i]$ = the most coins from $A_1, \dots, A_i$:
>
> $$
> DP[i] = \max\{A_i + DP[i - 2],\ DP[i - 1]\}, \qquad DP[0] = DP[-1] = 0
> $$
>
> 1. **Type**: **tree** → the subtree of $v$, the tree rooted at node 1
> 2. **Subproblem**: $dp_1(v)$, $dp_2(v)$ = the most coins in the subtree of $v$ with $v$ chosen, not chosen
> 3. **Guess**: $v$ chosen → no child is chosen. $v$ not chosen → each child is chosen or not:
>
>    $$
>    dp_1(v) = C_v + \sum_{u \text{ child of } v} dp_2(u), \qquad dp_2(v) = \sum_{u \text{ child of } v} \max\{dp_1(u), dp_2(u)\}
>    $$
>
> 4. **Solution** $\max\{dp_1(1), dp_2(1)\}$, **order** children before parents (DFS), **complexity** $O(N)$, as each node is read once, by its parent
>
> **(b) Given a tree $\boldsymbol{T}$ of $\boldsymbol{N}$ nodes, calculate longest path between any two nodes (also known as diameter of tree).**
>
> Lengths in nodes.
>
> 1. **Type**: **tree** → the subtree of $v$. The longest path has one highest node
> 2. **Subproblem**, 2 values per node:
>    - $f(v)$ = the longest path from $v$ down into its subtree
>    - $g(v)$ = the longest path whose highest node is $v$
> 3. **Guess** the children the path enters: one for $f$, the best 2 for $g$, a missing child counting 0:
>
>    $$
>    f(v) = 1 + \max_{u \text{ child of } v} f(u), \qquad g(v) = 1 + \text{the sum of the 2 largest } f(u),\ u \text{ child of } v
>    $$
>
> 4. **Solution** $\max_{v} g(v)$, **order** children before parents, **complexity** $O(N)$
>
> **(c) Given the stock price of $\boldsymbol{n}$ days, the trader is allowed to make at most $\boldsymbol{k}$ transactions, where a new transaction can only start after the previous transaction is complete, find out the maximum profit. E.g. price = [10, 22, 5, 75, 65, 80], $\boldsymbol{k = 2}$.**
>
> 1. **Type**: the days in order, and a limit on the transactions → a prefix + the number left, as in **knapsack**, an item being a transaction: bought on day $j$, sold on day $i$
> 2. **Subproblem**: $DP[t, i]$ = the max profit with at most $t$ transactions up to day $i$, days $0, \dots, n - 1$
> 3. **Guess** what happens on day $i$: no sale, or the sale of what was bought on day $j$:
>
>    $$
>    \begin{gathered}
>    DP[t, i] = \max\begin{cases} DP[t, i - 1]\\ \max_{0 \le j < i}\big(\text{price}[i] - \text{price}[j] + DP[t - 1, j]\big) \end{cases}\\
>    DP[0, i] = DP[t, 0] = 0
>    \end{gathered}
>    $$
>
> 4. **Solution** $DP[k, n - 1]$, **order** increasing $t$, then $i$, **complexity** $kn \times O(n)$ = $O(kn^2)$
>    - $O(kn)$, with this maximum kept as $i$ grows:
>
>      $$
>      \max_{0 \le j < i}\big(DP[t - 1, j] - \text{price}[j]\big)
>      $$
>
> **87**: buy at 10, sell at 22, buy at 5, sell at 80.
>
> | $i$ | 0 | 1 | 2 | 3 | 4 | 5 |
> |---|---|---|---|---|---|---|
> | price | 10 | 22 | 5 | 75 | 65 | 80 |
> | $DP[1, i]$ | 0 | 12 | 12 | 70 | 70 | 75 |
> | $DP[2, i]$ | 0 | 12 | 12 | 82 | 82 | **87** |
>
> **(d) Building bridges: $\boldsymbol{n}$ cities on the southern bank of a river at $\boldsymbol{a(1) \dots a(n)}$ and $\boldsymbol{n}$ on the northern bank at $\boldsymbol{b(1) \dots b(n)}$. City $\boldsymbol{a(i)}$ can only be connected to $\boldsymbol{b(i)}$. Connect as many pairs as possible with bridges such that no two bridges cross. E.g. southern 1, 2, …, 8 to northern 8, 1, 4, 3, 5, 2, 6, 7.**
>
> Sort the pairs by the southern coordinate, ties by the northern: the northern coordinates become $c_1, \dots, c_n$.
>
> 1. **Type**: bridges don't cross $\iff$ their $c$'s never go down → the **longest non-decreasing subsequence**: sequence, the best one **ending at** $j$
> 2. **Subproblem**: $DP[j]$ = the length of the longest one ending at $c_j$
> 3. **Guess** the element before $c_j$, if any:
>
>    $$
>    DP[j] = 1 + \max\big(\{0\} \cup \{DP[i] : i < j,\ c_i \le c_j\}\big)
>    $$
>
> 4. **Solution** $\max_{1 \le j \le n} DP[j]$, **order** $j = 1, \dots, n$, **complexity** $n \times O(n)$ = $O(n^2)$
>
> | $c_j$ | 8 | **1** | **4** | 3 | **5** | 2 | **6** | **7** |
> |---|---|---|---|---|---|---|---|---|
> | $DP[j]$ | 1 | 1 | 2 | 2 | 3 | 2 | 4 | **5** |
>
> 5 bridges, e.g. to 1, 4, 5, 6, 7.

> [!NOTE]
>
> **Q. A vertex cover of a graph is a set of vertices that holds at least one endpoint of every edge. Find the size of the smallest vertex cover of a tree on $\boldsymbol{N}$ nodes in linear time.** *(DPV 6.21)*
>
> No new DP:
>
> $$
> S \text{ is a vertex cover} \iff \text{no 2 nodes outside } S \text{ are adjacent}
> $$
>
> → the smallest vertex cover has $N\ -$ (the most nodes with no 2 adjacent) nodes: the coins DP with every $C_v = 1$, $O(N)$.

## 10. Markov Decision Processes

- **MDP** $\langle S, A, T, R, G \rangle$: states, actions, $T(s, a, s')$ = Pr of $s \to s'$ under action $a$, rewards $R(s)$, negative off the goal states $G$ and 0 on them.
  - **policy** $\pi : S \to A$. $V^*(s)$ = the best expected total reward from $s$:

    $$
    V^*(s) = \begin{cases} 0 & s \in G\\ \max_{a \in A}\Big\{R(s) + \sum_{s' \in S} T(s, a, s')\, V^*(s')\Big\} & s \notin G \end{cases}
    $$

    - $V^*$ on both sides: **circular** → add a counter, $k$ actions left
  - **subproblem**: $V_k^*(s)$ = the best expected total reward from $s$ with $k$ actions left
  - **guess** the next action $a$ → $k - 1$ actions are left, from the state $s'$ it leads to:

    $$
    V_k^*(s) = \max_{a \in A}\Big\{R(s) + \sum_{s' \in S} T(s, a, s')\, V_{k-1}^*(s')\Big\}, \qquad V_k^*(s) = 0 \ \text{ for } k = 0 \text{ or } s \in G
    $$

  - **value iteration**: $k = 1, 2, \dots$ until no $V_k^*(s)$ changes by more than $\epsilon$, then take the actions that attain the last $\max$
    - **complexity** $O(\lvert S \rvert^2 \lvert A \rvert)$ per $k$, and $O(\lvert S \rvert)$ values of $k$ are enough: $O(\lvert S \rvert^3 \lvert A \rvert)$ in all

### 10.1 Code

```python
def value_iteration(S, A, T, R, G, eps):    # T[s, a, t] = Pr[s -> t] under action a
    V = {s: 0 for s in S}                   # V[s] = V_k*(s), now k = 0
    change = eps + 1

    while change > eps:
        new = {}                            # V_{k+1}*, from V = V_k*
        for s in S:
            if s in G:
                new[s] = 0
            else:
                new[s] = max(R[s] + sum(T[s, a, t] * V[t] for t in S) for a in A)
        change = max(abs(new[s] - V[s]) for s in S)
        V = new
    return V
```

### 10.2 True or False

> [!NOTE]
>
> **Q. Value iteration. True or false?** *(DP tutorial)*
>
> **(a) The equations for $\boldsymbol{V^*}$ can be solved state by state, in some order.**
>
> ❌: $V^*(s)$ and $V^*(s')$ read each other: circular. The $\max$ also makes the equations nonlinear.
>
> **(b) $\boldsymbol{V_k^*}$, the best value with $\boldsymbol{k}$ actions left, reads only $\boldsymbol{V_{k-1}^*}$.**
>
> ✅: no cycle: compute $k = 1, 2, \dots$
>
> **(c) One round costs $\boldsymbol{O(\lvert S \rvert^2 \lvert A \rvert)}$, and the whole algorithm $\boldsymbol{O(\lvert S \rvert^3 \lvert A \rvert)}$.**
>
> ✅: $\lvert S \rvert$ states, $\lvert A \rvert$ actions, $\lvert S \rvert$ next states. $O(\lvert S \rvert)$ rounds are enough.
>
> **(d) $\boldsymbol{V_k^*(s) \le V_{k-1}^*(s)}$ for every $\boldsymbol{s}$.**
>
> ✅: no reward is positive, so one more action never adds value.
>
> **(e) The policy "take the action most likely to follow the shortest path" is optimal.**
>
> ❌: next to a costly obstacle, a longer path can have the better expected reward.
>
> **(f) Moves are certain and every $\boldsymbol{R(s) = -1}$: $\boldsymbol{-V_k^*(s)}$ = the fewest moves from $\boldsymbol{s}$ to a goal, once $\boldsymbol{k \ge \lvert S \rvert - 1}$ and $\boldsymbol{s}$ can reach one.**
>
> ✅: a shortest path has at most $\lvert S \rvert - 1$ moves. This is the DP by at most $k$ edges, with actions left for edges.
