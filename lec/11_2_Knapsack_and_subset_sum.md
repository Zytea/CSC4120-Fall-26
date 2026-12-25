# Lec 11.2: Knapsack, Balanced Partition, Subset Sum

## Exam Facts

- **Knapsack type**: which elements of a set to include, under a limit
  - a **prefix** of the items + a number $X$ (the room left, the sum to reach), guess item $i$ in or out
  
  - **0/1 knapsack**: items $1, \dots, n$, item $i$ of size $s_i$ and value $v_i$, a sack of size $S$. Choose items, each at most once, of total size $\le S$ and maximum total value.
    - **subproblem**: $DP[i, X]$ = the best value of the items $1, \dots, i$ in a space of size $X$
    - **guess** item $i$ out or in. In → the items $1, \dots, i - 1$ and the space $X - s_i$ are left:
  
      $$
      \begin{gathered}
      DP[i, X] = \max\{DP[i - 1, X],\ v_i + DP[i - 1, X - s_i]\}\\
      DP[i, 0] = DP[0, X \ge 0] = 0, \qquad DP[i, X < 0] = -\infty
      \end{gathered}
      $$
  
    - **solution** $DP[n, S]$, **order** increasing $i$, then $X$, **complexity** $nS \times O(1)$ = $\Theta(nS)$
    
  - **minimum size knapsack**: items $1, \dots, n$, item $i$ of size $s_i$ and value $v_i$. Find the least total size of a set of items of total value at least $v$.
    - **subproblem**: $M[i, v]$ = the least size of a set of the items $1, \dots, i$ of value $\ge v$
    - **guess** item $i$ out or in. In → the value $v - v_i$ is left to reach:
  
      $$
      \begin{gathered}
      M[i, v] = \min\{M[i - 1, v],\ M[i - 1, v - v_i] + s_i\}\\
      M[i, v \le 0] = 0, \qquad M[0, v > 0] = \infty, \qquad V = \sum_{i=1}^{n} v_i
      \end{gathered}
      $$
  
    - **solution** of the 0/1 knapsack: $\max\{v : M[n, v] \le S\}$, **order** increasing $i$, then $v$, **complexity** $nV \times O(1)$ = $\Theta(nV)$
    
  - **knapsack with repetition**: item types $1, \dots, n$, type $i$ of size $s_i$ and value $v_i$, a sack of size $S$. Choose items, any number of each type, of total size $\le S$ and maximum total value.
    - **subproblem**: $DP[X]$ = the best value in a space of size $X$. No prefix, as a type may be used again: the space is cut into items, as a rod into pieces
    - **guess** one item of the sack, of type $i$ → the space $X - s_i$ is left. Or 1 unit of space stays empty:
  
      $$
      \begin{gathered}
      DP[X] = \max\Big\{DP[X - 1],\ \max_{1 \le i \le n}\{DP[X - s_i] + v_i\}\Big\}\\
      DP[0] = 0, \qquad DP[X < 0] = -\infty
      \end{gathered}
      $$
  
    - **solution** $DP[S]$, **order** $X = 1, \dots, S$, **complexity** $S \times O(n)$ = $O(nS)$
    
  - **subset sum**: integers $k_1, \dots, k_n \ge 0$, a target $D$. Does some subset sum to **exactly** $D$?
    - **subproblem**: $SP[1..j, X]$ = 1 if some of $k_1, \dots, k_j$ sum to exactly $X$, else 0
    - **guess** $k_j$ out or in. In → the sum $X - k_j$ is left for $k_1, \dots, k_{j-1}$:
  
      $$
      \begin{gathered}
      SP[1..j, X] = \max\{SP[1..j - 1, X],\ SP[1..j - 1, X - k_j]\}\\
      SP[1..j, 0] = 1, \qquad SP[1..0, X > 0] = SP[1..j, X < 0] = 0
      \end{gathered}
      $$

    - **solution** $SP[1..n, D]$, **order** increasing $j$, then $X$, **complexity** $nD \times O(1)$ = $O(nD)$
    
  - **balanced partition**: split $k_1, \dots, k_n$ into 2 sides whose sums differ by the least $d$.
    - one side has sum $X$ → the other has sum $M - X$:
  
      $$
      d = \lvert M - 2X \rvert, \qquad M = \sum_{i=1}^{n} k_i
      $$
  
    - **solution**: in the subset-sum table up to $\lfloor \frac M2 \rfloor$, the largest $X$ with $SP[1..n, X] = 1$ gives the least $d = M - 2X$
    
      \[  X^*=\max\{X\leq\lfloor M/2\rfloor:SP[n,X]=1\}, \qquad d_{\min}=M-2X^*  \]
    
    - **complexity** $n \lfloor \frac M2 \rfloor \times O(1)$ = $O(nM)$
  
- **Entry $\boldsymbol{(i, X)}$ reads only row $\boldsymbol{i - 1}$, columns $\boldsymbol{\le X}$**:
  - either loop may be outside
  - 2 rows are enough for the value alone: $\Theta(S)$ space
  - by hand: **top-down** from $DP[n, S]$, only the entries it needs, at most $2^k$ of them in row $n - k$
  
- **Which items?** From $X = S$, for $i = n, \dots, 1$, $O(n)$:

  $$
  \begin{cases} \text{take } i,\ X = X - s_i & DP[i, X] \ne DP[i - 1, X]\\ \text{skip } i & DP[i, X] = DP[i - 1, X] \end{cases}
  $$

- **One more constraint → one more index**, another requirement → other initial conditions:

| Variant | Subproblem | Guess | Complexity |
|---|---|---|---|
| at most $\ell$ items | $DP[i, X, t]$, $t$ = the number of items still allowed | item $i$ out, or in with $t - 1$ | $O(n \ell S)$ |
| 2 sacks $W_1$, $W_2$ | $DP[i, x, y]$, the room left in each sack | item $i$ out, in the first, in the second | $\Theta(nW_1W_2)$ |
| 3 parts of equal sum $\frac M3$ | $DP[i, x, y]$, the sums of 2 parts | number $i$ in the third, the first, the second | $O(nM^2)$ |
| the sack exactly full | $DP[i, X]$, with $DP[0, 0] = 0$, $DP[0, X > 0] = -\infty$ | item $i$ in or out | $\Theta(nS)$ |
| fewest numbers of sum exactly $D$ | $C[1..j, X]$, a count in place of 0, 1 | $k_j$ out, or in with 1 more number | $O(nD)$ |
| change for $v$, unlimited coins $x_i$ | $T[X]$ possible, $C[X]$ fewest coins | one coin $x_i$, as with repetition | $O(nv)$ |
| $m_i \ge 1$ copies of $i$, budget $B$ | $DP[i, b]$, the budget left | the number of copies of $i$ | $O(nB^2)$ |
| a new type $n + 1$, with repetition | $DP'[X]$, the old table $DP[X]$ kept | type $n + 1$ in or out: $\max\{DP[X],\ DP'[X - s_{n+1}] + v_{n+1}\}$ | $O(S)$ |

- $m$ sacks: one index each → exponential in $m$

- **Pseudo-polynomial**: polynomial in $n$ and in the **values** of the numbers in the input, **exponential in their number of bits**.
  - every DP above: $\Theta(nS)$, $\Theta(nV)$, $O(nD)$, $O(nM)$
  - $n$ sizes and values of $a$ bits each, so below $A = 2^a$, and $S < nA$ (else all items fit):

    $$
    N \approx 2na + \log S \text{ bits}, \qquad \Theta(nS) = O(n^2 A) = O(n^2\, 2^a)
    $$

  - **polynomial** if all sizes (or all values) are $\le n^c$, $c$ constant: $\Theta(nS)$ (or $\Theta(nV)$) $= O(n^{c+2})$
  - numbers written in **unary**: polynomial, as then $N \ge S$
  - knapsack's YES/NO version is **NP-complete** → no polynomial algorithm, unless $P = NP$
- **Time of a memoized DP** = (# states reached) $\times$ (work per state).
  - a cycle of calls → it never returns
- **Greedy by ratio $\boldsymbol{\frac{v_i}{s_i}}$**, largest first, takes each item that still fits. Alone it has **no approximation ratio**:
  - $(s_i, v_i) = (1, 2), (S, 2S - 1)$: 2 against $2S - 1$
  - ✅ optimal if all sizes are equal, or all values
- **Approximation ratio 2**, $O(n \log n)$, with $G$ = greedy's value, $B$ = the best single item of size $\le S$:

  $$
  ALG = \max\{G, B\} \ge \frac12\, OPT
  $$

  - why, on the items of size $\le S$: $k$ = the first item skipped, $L$ = the items before it, $v(L)$ = their total value. $L$ and $k$ have the largest ratios and total size $> S$:

    $$
    OPT < v(L) + v_k \le G + B \le 2\, ALG
    $$

  - $\frac12$ is tight: $(s_i, v_i) = (1, 2), (m, m), (m, m)$, $S = 2m$ → $ALG = m + 2$, $OPT = 2m$
- **Counterexamples to try first**:
  - best ratio first: sack 50, $(10, 60)$, $(20, 100)$, $(30, 120)$: 160 against 220
  - the ratio rule alone: $(1, 2)$, $(S, 2S - 1)$. Tight for ratio 2: $(1, 2)$, $(m, m)$, $(m, m)$, $S = 2m$
  - with repetition, best ratio first: $S = 3$, $(2, 3)$, $(3, 4)$: 3 against 4
  - partition, largest first on the lighter side: 3, 3, 2, 2, 2
  - the walk back and the fewest numbers: 1, 2, 3 with target 3
  - 2 knapsacks of size 3, one after the other: $(1, 2)$ twice, $(2, 1)$ twice

## 1. 0/1 Knapsack

- **Knapsack type**: which elements of a set to include, under a limit
  - a **prefix** of the items + a number $X$ (the room left, the sum to reach), guess item $i$ in or out
  - **0/1 knapsack**: items $1, \dots, n$, item $i$ of size $s_i$ and value $v_i$, a sack of size $S$. Choose items, each at most once, of total size $\le S$ and maximum total value.
    - **subproblem**: $DP[i, X]$ = the best value of the items $1, \dots, i$ in a space of size $X$
    - **guess** item $i$ out or in. In → the items $1, \dots, i - 1$ and the space $X - s_i$ are left:

      $$
      \begin{gathered}
      DP[i, X] = \max\{DP[i - 1, X],\ v_i + DP[i - 1, X - s_i]\}\\
      DP[i, 0] = DP[0, X \ge 0] = 0, \qquad DP[i, X < 0] = -\infty
      \end{gathered}
      $$

    - **solution** $DP[n, S]$, **order** increasing $i$, then $X$, **complexity** $nS \times O(1)$ = $\Theta(nS)$

- **Pseudo-polynomial**: polynomial in $n$ and in the **values** of the numbers in the input, **exponential in their number of bits**.

### 1.1 Proofs

- **The recursion is right**: $P$ = an optimal packing of the items $1, \dots, i$ in space $X$.
  - $i \notin P$: $P$ is an optimal packing of the items $1, \dots, i - 1$ in $X$
  - $i \in P$: $P \setminus \{i\}$ is an optimal packing of the items $1, \dots, i - 1$ in $X - s_i$, else a better one plus $i$ beats $P$
- **$\boldsymbol{\Theta(nS)}$ is pseudo-polynomial**: $n$ sizes and $n$ values below $A = 2^a$, and $S < nA$ (else all items fit):

  $$
  N \approx 2na + \log S \text{ bits}, \qquad \Theta(nS) = O(n^2 A) = O(n^2\, 2^a)
  $$

| | Input $N$ | Time |
|---|---|---|
| double $n$ | $\approx \times 2$ | $\times 4$: **polynomial** in $n$ |
| double $a$ | $\approx \times 2$ | $A \to A^2$: $\times A = 2^a$, **exponential** in $a$ |

### 1.2 Code

```python
def knapsack(items, S):              # items[i - 1] = (size, value) of item i, each once
    n = len(items)
    DP = [[0] * (S + 1) for _ in range(n + 1)]      # DP[i][X] = best of items 1..i, space X

    for i in range(1, n + 1):
        s, v = items[i - 1]
        for X in range(S + 1):
            DP[i][X] = DP[i - 1][X]                 # without item i
            if X >= s:                              # with item i
                DP[i][X] = max(DP[i][X], v + DP[i - 1][X - s])

    chosen = []
    X = S
    for i in range(n, 0, -1):        # walk back from (n, S)
        if DP[i][X] != DP[i - 1][X]:                # item i was taken
            chosen.append(i)
            X = X - items[i - 1][0]
    return DP[n][S], chosen
```

### 1.3 True or False

> [!NOTE]
>
> **Q. Greedy rules. A rule takes its best item that still fits, and repeats. Sack of size $\boldsymbol{S = 9}$, items $\boldsymbol{(s_i, v_i)}$: $\boldsymbol{(5, 14)}$, $\boldsymbol{(4, 11)}$, $\boldsymbol{(6, 16)}$, $\boldsymbol{(3, 4)}$, $\boldsymbol{(2, 7)}$. True or false?** *(slide question, pre-lecture, Stanford online)*
>
> **(a) The most valuable item first is optimal.**
>
> ❌: it takes items 3 and 5: $16 + 7 = 23$. Items 1 and 2 fit and give $14 + 11 = 25$.
>
> <img src="assets/g112q-gr-a.svg" alt="4 sacks of size 9: the most valuable first holds (6, 16) and (2, 7), the smallest first (2, 7), (3, 4), (4, 11), the best ratio first (2, 7), (5, 14), and the best packing (5, 14), (4, 11)" />
>
> **(b) The smallest item first is optimal.**
>
> ❌: it takes items 5, 4 and 2: $7 + 4 + 11 = 22$, against 25.
>
> **(c) The best ratio $\boldsymbol{\frac{v_i}{s_i}}$ first is optimal.**
>
> ❌: the ratios are 2.8, 2.75, 2.67, 1.33 and 3.5. It takes items 5 and 1: $7 + 14 = 21$, against 25.
>
> **(d) On every instance, the best ratio first collects at least $\boldsymbol{\frac12\, OPT}$.**
>
> ❌: $S = 10$, items $(1, 2)$ and $(10, 19)$: after $(1, 2)$ the other no longer fits. 2 against 19.
>
> **(e) All sizes equal → the best ratio first is optimal.**
>
> ✅: it takes the most valuable items, and no packing holds more items.
>
> **(f) All values equal → the best ratio first is optimal.**
>
> ✅: it takes the smallest items, so it packs the most items.
>
> **(g) All ratios equal → optimal, however ties are broken.**
>
> ❌: $S = 2$, items $(1, 1)$ and $(2, 2)$: with $(1, 1)$ first the other no longer fits. 1 against 2.

> [!NOTE]
>
> **Q. The DP. $\boldsymbol{DP[i, X]}$ = the best value of the items $\boldsymbol{1, \dots, i}$ in space $\boldsymbol{X}$. True or false?** *(slides, pre-lecture)*
>
> **(a) Alice uses $\boldsymbol{DP[X]}$ alone: $\boldsymbol{DP[X] = \max_{i:\, s_i \le X}\{v_i + DP[X - s_i]\}}$. Correct.**
>
> ❌: $DP[X - s_i]$ may hold item $i$ already: this is knapsack with repetition. One item $(1, 1)$ and $S = 2$: she gets 2, and the answer is 1.
>
> **(b) $\boldsymbol{DP[i, X] = \max\{DP[i - 1, X],\ v_i + DP[i - 1, X - s_i]\}}$.**
>
> ✅: item $i$ is out, or it is in with the rest packed optimally in $X - s_i$.
>
> **(c) Bob sets $\boldsymbol{DP[i, X] = 0}$ for $\boldsymbol{X < 0}$. Correct.**
>
> ❌: an item that does not fit would then be taken. It must be $-\infty$.
>
> **(d) The table can be filled row by row or column by column.**
>
> ✅: entry $(i, X)$ reads only row $i - 1$, columns $\le X$.
>
> **(e) The value alone needs $\boldsymbol{\Theta(S)}$ space.**
>
> ✅: keep 2 rows. The walk back for the items needs every row.
>
> **(f) One array, for $\boldsymbol{i = 1, \dots, n}$ and $\boldsymbol{X = s_i, \dots, S}$ upward: $\boldsymbol{DP[X] = \max\{DP[X],\ v_i + DP[X - s_i]\}}$. Correct.**
>
> ❌: $DP[X - s_i]$ already holds item $i$: repetition again. Go **downward**, $X = S, \dots, s_i$.
>
> **(g) The sizes must be integers, the values need not.**
>
> ✅: $X$ runs over $0, \dots, S$. The values are only added and compared.

> [!NOTE]
>
> **Q. Pseudo-polynomial time. In (g) to (i) the DP is memoized, the goal is $\boldsymbol{DP(0, S)}$, $\boldsymbol{DP(n, X) = 0}$, the integers $\boldsymbol{x_0, \dots, x_{n-1}}$ lie between 0 and $\boldsymbol{S}$, and a term with $\boldsymbol{X - x_i}$ is tried only if $\boldsymbol{X \ge x_i}$. True or false?** *(slides, Stanford online, MIT 6.006)*
>
> **(a) $\boldsymbol{\Theta(nS)}$ is polynomial in the input size.**
>
> ❌: $S$ takes $\log S$ bits, and $nS$ is exponential in them: **pseudo-polynomial**.
>
> **(b) It is polynomial when every size is $\boldsymbol{\le n^5}$.**
>
> ✅: $S$ is below the total size, else all the items fit:
>
> $$
> S < n \cdot n^5 \implies \Theta(nS) = O(n^7)
> $$
>
> **(c) Every value $\boldsymbol{\le n^5}$ → knapsack has a polynomial algorithm.**
>
> ✅: use the DP by value:
>
> $$
> V \le n \cdot n^5 \implies \Theta(nV) = O(n^7)
> $$
>
> **(d) $\boldsymbol{\Theta(nS)}$ is polynomial when the numbers are written in unary.**
>
> ✅: the input then has at least $S$ symbols.
>
> **(e) Rod cutting's $\boldsymbol{\Theta(n^2)}$ is pseudo-polynomial too.**
>
> ❌: polynomial: its input holds $n$ prices.
>
> **(f) A polynomial algorithm for knapsack would give $\boldsymbol{P = NP}$.**
>
> ✅: its YES/NO version is NP-complete.
>
> **(g) $\boldsymbol{DP(i, X) = \max\{DP(i + 1, X) + x_i,}$ $\boldsymbol{DP(i + 1, X - x_i) + x_i^2\}}$ is pseudo-polynomial.**
>
> ✅: every call goes to row $i + 1$, so there is no cycle. At most $n(S + 1)$ states, $O(1)$ each.
>
> **(h) $\boldsymbol{\max\{DP(i + 1, S) + x_i,\ DP(0, X - x_i) + x_i^2\}}$ is pseudo-polynomial.**
>
> ❌: it never returns, for $n \ge 2$: $DP(1, S)$ calls $DP(0, S - x_1)$, which calls $DP(1, S)$ again before any value is stored.
>
> <img src="assets/g112q-pp-h.svg" alt="The state (0, S) calls (1, S) by term 1. (1, S) calls (0, S - x_1) by term 2, which calls (1, S) by term 1: a cycle" />
>
> **(i) $\boldsymbol{\max\{DP(i + 1, X) + x_i,\ DP(i + 1, 0) + x_i^2\}}$ is pseudo-polynomial.**
>
> ❌: polynomial: only the states $(i, S)$ and $(i, 0)$ are reached, $O(n)$ in all.

### 1.4 Short Answers

> [!NOTE]
>
> **Q. $\boldsymbol{S = 4}$, $\boldsymbol{s_1 = 2, v_1 = 1}$, $\boldsymbol{s_2 = 2, v_2 = 1}$, $\boldsymbol{s_3 = 3, v_3 = 5}$. Fill in the table $\boldsymbol{DP[i, X]}$.** *(slide example)*
>
> | | $X = 0$ | 1 | 2 | 3 | 4 |
> |---|---|---|---|---|---|
> | $i = 0$ | 0 | 0 | 0 | 0 | 0 |
> | 1 | 0 | 0 | $\max\{0, 1 + 0\} = 1$ | $\max\{0, 1 + 0\} = 1$ | $\max\{0, 1 + 0\} = 1$ |
> | 2 | 0 | 0 | $\max\{1, 1 + 0\} = 1$ | $\max\{1, 1 + 0\} = 1$ | $\max\{1, 1 + 1\} = 2$ |
> | 3 | 0 | 0 | 1 | $\max\{1, 5 + 0\} = 5$ | $\max\{2, 5 + 0\} =$ **5** |
>
> > The slide marks a tie, as $DP[2, 2] = \max\{1,\ 1 + 0\}$, "add $i = 2$": on a tie, taking item $i$ and skipping it are both optimal.
>
> Back from $(3, 4)$:
>
> 1. $DP[3, 4] = 5 \ne DP[2, 4] = 2$ → take item 3, $X = 1$
> 2. $DP[2, 1] = DP[1, 1] = 0$ → skip item 2
> 3. $DP[1, 1] = DP[0, 1] = 0$ → skip item 1
>
> The optimum is **5**, item 3 alone.

## 2. Greedy with Ratio 2

- **Greedy by ratio $\boldsymbol{\frac{v_i}{s_i}}$**, largest first, takes each item that still fits. Alone it has **no approximation ratio**:
  - $(s_i, v_i) = (1, 2), (S, 2S - 1)$: 2 against $2S - 1$
  - ✅ optimal if all sizes are equal, or all values
- **Approximation ratio 2**, $O(n \log n)$, with $G$ = greedy's value, $B$ = the best single item of size $\le S$:

  $$
  ALG = \max\{G, B\} \ge \frac12\, OPT
  $$

### 2.1 Proofs

- the items of size $> S$ are removed, the rest are numbered by ratio, best first:

  $$
  r_i = \frac{v_i}{s_i}, \qquad r_1 \ge r_2 \ge \dots \ge r_n
  $$

- $k$ = the first item skipped, $L$ = the items $1, \dots, k - 1$ before it, $v(L)$ and $s(L)$ = their total value and size
- **Ratio 2**:
  1. no item is skipped → everything fits, $ALG = G = OPT$
  2. item $k$ is skipped → $L$ and $k$ have the largest ratios and total size $> S$ → worth more than any packing of $S$:

     $$
     OPT < v(L) + v_k
     $$

  3. $L$ is in the sack, and $k$ fits alone:

     $$
     v(L) + v_k \le G + B \le 2 \max\{G, B\} = 2\, ALG
     $$

  - stopping at $k$, or $v_k$ in place of $B$, keeps the ratio 2: the proof only needs $G \ge v(L)$ and $B \ge v_k$

<img src="assets/g112q-ratio.svg" alt="The items by ratio along the size axis: items 1, 2, 3 form L and end at s(L), below S. Item k starts at s(L) and ends at s(L) + s_k, beyond S" />

- **$\boldsymbol{\frac12}$ is tight**: items $(1, 2), (m, m), (m, m)$, $S = 2m$, $m \ge 3$. Greedy takes $(1, 2)$ and one $(m, m)$, the optimum both $(m, m)$:

  $$
  G = m + 2, \qquad B = m, \qquad OPT = 2m, \qquad \frac{ALG}{OPT} = \frac{m + 2}{2m} \to \frac12
  $$

### 2.2 Code

```python
def approx_knapsack(items, S):       # items = [(size, value), ...]
    by_ratio = sorted(items, key=lambda t: t[1] / t[0], reverse=True)    # best ratio first
    G = 0                            # greedy's value
    B = 0                            # the best single item that fits
    room = S
    for s, v in by_ratio:
        if s <= room:
            G = G + v
            room = room - s
        if s <= S:
            B = max(B, v)
    return max(G, B)
```

### 2.3 True or False

> [!NOTE]
>
> **Q. The ratio rule. The items of size $\boldsymbol{> S}$ are removed. $\boldsymbol{G}$ = the value the best-ratio-first rule collects, $\boldsymbol{B}$ = the value of the best single item, $\boldsymbol{ALG = \max\{G, B\}}$. $\boldsymbol{k}$ = the first item the rule skips, $\boldsymbol{L}$ = the items before it, of total value $\boldsymbol{v(L)}$ and total size $\boldsymbol{s(L)}$. True or false?** *(pre-lecture, slides, Stanford online)*
>
> **(a) $\boldsymbol{G \ge \frac12\, OPT}$ on every instance.**
>
> ❌: items $(1, 2)$ and $(S, 2S - 1)$: after $(1, 2)$ the other no longer fits. 2 against $2S - 1$, as bad as we like.
>
> **(b) $\boldsymbol{OPT < v(L) + v_k}$.**
>
> ✅: $L$ and $k$ have the largest ratios and total size $> S$ → worth more than any packing of $S$.
>
> **(c) $\boldsymbol{v(L) + v_k \le G + B \le 2\, ALG}$.**
>
> ✅: $L$ is in the sack, $k$ fits alone, and each of $G$, $B$ is at most $ALG$.
>
> **(d) So $\boldsymbol{ALG \ge \frac12\, OPT}$, in $\boldsymbol{O(n \log n)}$.**
>
> ✅: (b) and (c). Time: one sort, $O(n \log n)$, then one pass, $O(n)$.
>
> **(e) In fact $\boldsymbol{ALG \ge \frac23\, OPT}$ on every instance.**
>
> ❌: $\frac12$ is tight, for $(1, 2)$, $(m, m)$, $(m, m)$ with $S = 2m$:
>
> $$
> \frac{ALG}{OPT} = \frac{m + 2}{2m} \to \frac12
> $$
>
> **(f) Every size $\boldsymbol{\le \frac S5}$ → the items before $\boldsymbol{k}$ are worth more than $\boldsymbol{\frac45\, OPT}$.**
>
> ✅: $L$ and $k$ have total size $> S$, and $k$ is at most $\frac S5$ → $L$ fills more than $\frac45 S$. Item $k$ has the worst ratio of them:
>
> $$
> v_k \le \frac{s_k}{s(L)}\, v(L) < \frac{\frac15 S}{\frac45 S}\, v(L) = \frac14\, v(L) \implies OPT < v(L) + v_k < \frac54\, v(L)
> $$

## 3. Minimum Size Knapsack

- **Knapsack type**: which elements of a set to include, under a limit
  - a **prefix** of the items + a number $X$ (the room left, the sum to reach), guess item $i$ in or out
  - **minimum size knapsack**: items $1, \dots, n$, item $i$ of size $s_i$ and value $v_i$. Find the least total size of a set of items of total value at least $v$.
    - **subproblem**: $M[i, v]$ = the least size of a set of the items $1, \dots, i$ of value $\ge v$
    - **guess** item $i$ out or in. In → the value $v - v_i$ is left to reach:

      $$
      \begin{gathered}
      M[i, v] = \min\{M[i - 1, v],\ M[i - 1, v - v_i] + s_i\}\\
      M[i, v \le 0] = 0, \qquad M[0, v > 0] = \infty, \qquad V = \sum_{i=1}^{n} v_i
      \end{gathered}
      $$

    - **solution** of the 0/1 knapsack: $\max\{v : M[n, v] \le S\}$, **order** increasing $i$, then $v$, **complexity** $nV \times O(1)$ = $\Theta(nV)$

### 3.1 Proofs

- **The knapsack's optimum from $\boldsymbol{M}$**: $M[n, v] \le S$ $\iff$ some set of value $\ge v$ fits in $S$

  → every $v \le OPT$ fits, and every $v > OPT$ needs a sack larger than $S$:

  $$
  OPT = \max\{v : M[n, v] \le S\}
  $$

### 3.2 Code

```python
import math

def knapsack_by_value(items, S):     # items[i - 1] = (size, value) of item i, each once
    n = len(items)
    V = sum(v for s, v in items)
    M = [[math.inf] * (V + 1) for _ in range(n + 1)]
    for i in range(n + 1):           # M[i][v] = least size for value >= v from items 1..i
        M[i][0] = 0

    for i in range(1, n + 1):
        s, vi = items[i - 1]
        for v in range(1, V + 1):
            rest = max(v - vi, 0)                   # the value items 1..i-1 must still give
            M[i][v] = min(M[i - 1][v], M[i - 1][rest] + s)      # without i, with i

    OPT = 0
    for v in range(V + 1):
        if M[n][v] <= S:
            OPT = v                  # the largest v that fits
    return OPT
```

- the slides' items (size, value) $(2, 1), (2, 1), (3, 5)$, $S = 4$:

| | $v = 0$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| $i = 0$ | 0 | $\infty$ | $\infty$ | $\infty$ | $\infty$ | $\infty$ | $\infty$ | $\infty$ |
| 1 | 0 | 2 | $\infty$ | $\infty$ | $\infty$ | $\infty$ | $\infty$ | $\infty$ |
| 2 | 0 | 2 | 4 | $\infty$ | $\infty$ | $\infty$ | $\infty$ | $\infty$ |
| 3 | 0 | 2 | 3 | 3 | 3 | **3** | 5 | 7 |

- 2 entries, then the answer 5 = the largest $v$ with $M[3, v] \le 4$:

  $$
  \begin{aligned}
  M[3, 2] &= \min\{M[2, 2],\ M[2, -3] + 3\} = \min\{4,\ 0 + 3\} = 3\\
  M[3, 6] &= \min\{M[2, 6],\ M[2, 1] + 3\} = \min\{\infty,\ 2 + 3\} = 5
  \end{aligned}
  $$

### 3.3 True or False

> [!NOTE]
>
> **Q. Knapsack by value. $\boldsymbol{M[i, v]}$ = the least size of a set of the items $\boldsymbol{1, \dots, i}$ with value $\boldsymbol{\ge v}$. $\boldsymbol{V = \sum_{i=1}^{n} v_i}$. True or false?** *(slides, Berkeley CS170)*
>
> **(a) $\boldsymbol{M[i, v] = \min\{M[i - 1, v],\ M[i - 1, v - v_i] + s_i\}}$.**
>
> ✅: without item $i$, or with it and value $\ge v - v_i$ from the others.
>
> **(b) $\boldsymbol{M[0, v] = 0}$ for every $\boldsymbol{v}$.**
>
> ❌: with no items a value $v > 0$ is out of reach: $\infty$. And $M[i, v] = 0$ for $v \le 0$.
>
> **(c) $\boldsymbol{OPT = \max\{v : M[n, v] \le S\}}$.**
>
> ✅: $M[n, v] \le S$ $\iff$ some set of value $\ge v$ fits.
>
> **(d) $\boldsymbol{\Theta(nV)}$ is polynomial.**
>
> ❌: pseudo-polynomial too. It beats $\Theta(nS)$ when $V < S$.
>
> **(e) The values must be integers, the sizes need not.**
>
> ✅: $v$ runs over $0, \dots, V$. The sizes are only added and compared.
>
> **(f) The least space is $\boldsymbol{\Theta(V)}$.**
>
> ✅: row $i$ reads only row $i - 1$: keep 2 rows.

## 4. Knapsack with Repetition

- **Knapsack type**: which elements of a set to include, under a limit
  - a **prefix** of the items + a number $X$ (the room left, the sum to reach), guess item $i$ in or out
  - **knapsack with repetition**: item types $1, \dots, n$, type $i$ of size $s_i$ and value $v_i$, a sack of size $S$. Choose items, any number of each type, of total size $\le S$ and maximum total value.
    - **subproblem**: $DP[X]$ = the best value in a space of size $X$. No prefix, as a type may be used again: the space is cut into items, as a rod into pieces
    - **guess** one item of the sack, of type $i$ → the space $X - s_i$ is left. Or 1 unit of space stays empty:

      $$
      \begin{gathered}
      DP[X] = \max\Big\{DP[X - 1],\ \max_{1 \le i \le n}\{DP[X - s_i] + v_i\}\Big\}\\
      DP[0] = 0, \qquad DP[X < 0] = -\infty
      \end{gathered}
      $$

    - **solution** $DP[S]$, **order** $X = 1, \dots, S$, **complexity** $S \times O(n)$ = $O(nS)$

### 4.1 Code

```python
def knapsack_rep(items, S):          # items = [(size, value), ...], any number of copies
    DP = [0] * (S + 1)               # DP[X] = best value in space X
    for X in range(1, S + 1):
        DP[X] = DP[X - 1]            # one unit stays empty
        for s, v in items:
            if s <= X:               # one item of this type
                DP[X] = max(DP[X], DP[X - s] + v)
    return DP[S]
```

- $DP[X]$ = the **longest path from node 0 to node $\boldsymbol{X}$** in a DAG:
  - nodes $0, \dots, S$
  - edges $X - s_i \to X$ of weight $v_i$, and $X - 1 \to X$ of weight 0

### 4.2 True or False

> [!NOTE]
>
> **Q. With repetition. Any number of copies of each item type. $\boldsymbol{DP[X]}$ = the best value in space $\boldsymbol{X}$. True or false?** *(slide exercise, DPV section 6.4, Berkeley CS170)*
>
> **(a) The subproblem needs the prefix index $\boldsymbol{i}$.**
>
> ❌: a used type may be used again: $X$ alone is enough.
>
> **(b) $\boldsymbol{DP[X] = \max\{DP[X - 1],\ \max_{i:\, s_i \le X}(DP[X - s_i] + v_i)\}}$.**
>
> ✅: one unit stays empty, or guess one item in the sack.
>
> **(c) It takes $\boldsymbol{O(nS)}$.**
>
> ✅: $S$ subproblems, $O(n)$ guesses each.
>
> **(d) The best ratio first, as many copies as fit, is optimal now.**
>
> ❌: $S = 3$, types $(2, 3)$ and $(3, 4)$: it takes one $(2, 3)$, and 1 unit stays empty: 3. The optimum is $(3, 4)$: 4.
>
> <img src="assets/g112q-rep-d.svg" alt="A sack of size 3 holding (2, 3) with 1 unit empty, value 3, and one holding (3, 4), value 4" />
>
> **(e) $\boldsymbol{DP[X]}$ is the longest path $\boldsymbol{0 \rightsquigarrow X}$ in a DAG.**
>
> ✅: nodes $0, \dots, S$, an edge $X - s_i \to X$ of weight $v_i$ for each type, and $X - 1 \to X$ of weight 0.
>
> <img src="assets/g112q-rep-e.svg" alt="Nodes 0 to 3 for the types (2, 3) and (3, 4): edges X - 2 to X of weight 3, X - 3 to X of weight 4, X - 1 to X of weight 0. The longest path from 0 to 3 is the edge of weight 4" />
>
> **(f) A type $\boldsymbol{n + 1}$ is added to a finished table $\boldsymbol{DP}$. Alice: $\boldsymbol{DP'[X] = \max\{DP[X],\ DP[X - s_{n+1}] + v_{n+1}\}}$. Correct.**
>
> ❌: $DP[X - s_{n+1}]$ holds no copy of the new type, so at most one is used. It must be $DP'[X - s_{n+1}]$.
>
> **(g) With $\boldsymbol{DP'}$ on the right, one pass of $\boldsymbol{O(S)}$ is enough.**
>
> ✅: $O(1)$ per entry, for $X$ upward.

### 4.3 Short Answers

> [!NOTE]
>
> **Q. Solve the integer knapsack problem with repetitions. We are given a set of item types $\boldsymbol{1, \dots, n}$, and a knapsack of size $\boldsymbol{S}$. We can choose multiple items of the same type. Type $\boldsymbol{i}$ has size $\boldsymbol{s_i}$ and value $\boldsymbol{v_i}$. Maximize the total value.**
>
> **Hint: relate $\boldsymbol{DP[X]}$ with $\boldsymbol{DP[X - 1]}$, $\boldsymbol{DP[X - s_i] + v_i}$.** *(slide exercise)*
>
> 1. **Type**: **knapsack**, but a type may be used again → no prefix, the room left $X$ alone
> 2. **Subproblem**: $DP[X]$ = the best value in a space of size $X$
> 3. **Guess** one item of the sack, of type $i$ → the space $X - s_i$ is left. Or 1 unit of space stays empty:
>
>    $$
>    \begin{gathered}
>    DP[X] = \max\Big\{DP[X - 1],\ \max_{1 \le i \le n}\{DP[X - s_i] + v_i\}\Big\}\\
>    DP[0] = 0, \qquad DP[X < 0] = -\infty
>    \end{gathered}
>    $$
>
>    or, equivalently:
>
>    $$
>    DP[X] = \max_{i:\, s_i \le X}\{DP[X - s_i] + v_i\}, \qquad DP[X] = 0 \text{ for } X < \min_{1 \le i \le n} s_i
>    $$
>
> 4. **Solution** $DP[S]$, **order** $X = 1, \dots, S$, **complexity** $S \times O(n)$ = $O(nS)$

> [!NOTE]
>
> **Q. A sack of size $\boldsymbol{S = 10}$, items 1 to 4 of size 6, 3, 4, 2 and value 30, 14, 16, 9.** *(DPV section 6.4 example)*
>
> **(a) The best value with unlimited quantities of each item?**
>
> ![image-20261223155419626](assets/image-20261223155419626.png)
>
> **48**, items 1, 4, 4. One line per $X$, with a candidate $DP[X - s_i] + v_i$ for each item that fits, in the order 1, 2, 3, 4:
>
> | $X$ | Candidates | $DP[X]$ | First item attaining it |
> |---|---|---|---|
> | 0, 1 | | 0 | |
> | 2 | $0 + 9$ | 9 | 4 |
> | 3 | $0 + 14$, $0 + 9$ | 14 | 2 |
> | 4 | $0 + 14$, $0 + 16$, $9 + 9$ | 18 | 4 |
> | 5 | $9 + 14$, $0 + 16$, $14 + 9$ | 23 | 2 |
> | 6 | $0 + 30$, $14 + 14$, $9 + 16$, $18 + 9$ | 30 | 1 |
> | 7 | $0 + 30$, $18 + 14$, $14 + 16$, $23 + 9$ | 32 | 2 |
> | 8 | $9 + 30$, $23 + 14$, $18 + 16$, $30 + 9$ | 39 | 1 |
> | 9 | $14 + 30$, $30 + 14$, $23 + 16$, $32 + 9$ | 44 | 1 |
> | 10 | $18 + 30$, $32 + 14$, $30 + 16$, $39 + 9$ | **48** | 1 |
>
> Back from $X = 10$: item 1 → $X = 4$: item 4 → $X = 2$: item 4 → $X = 0$.
>
> **(b) With one of each item?**
>
> **46**, items 1 and 3. 0/1 knapsack, $DP[i, X]$. Top-down from $DP[4, 10]$: an entry reads 2 entries of the row above, so $1 + 2 + 4$ entries are needed, not the whole table of 44:
>
> ![image-20261223160008921](assets/image-20261223160008921.png)
> $$
> \begin{aligned}
> DP[4, 10] &\to DP[3, 10],\ DP[3, 8]\\
> &\to DP[2, 10],\ DP[2, 6],\ DP[2, 8],\ DP[2, 4]\\
> &\to \text{row } 1
> \end{aligned}
> $$
>
> | Entry | $\max\{DP[i - 1, X],\ v_i + DP[i - 1, X - s_i]\}$ | Value |
> |---|---|---|
> | $DP[1, X]$ | item 1, of size 6, fits $\iff X \ge 6$ | 30 for $X \ge 6$, else 0 |
> | $DP[2, 10]$ | $\max\{30,\ 14 + 30\}$ | 44 |
> | $DP[2, 6]$ | $\max\{30,\ 14 + 0\}$ | 30 |
> | $DP[2, 8]$ | $\max\{30,\ 14 + 0\}$ | 30 |
> | $DP[2, 4]$ | $\max\{0,\ 14 + 0\}$ | 14 |
> | $DP[3, 10]$ | $\max\{44,\ 16 + 30\}$ | 46 |
> | $DP[3, 8]$ | $\max\{30,\ 16 + 14\}$ | 30 |
> | $DP[4, 10]$ | $\max\{46,\ 9 + 30\}$ | **46** |
>
> Back from $(4, 10)$:
>
> 1. $DP[4, 10] = DP[3, 10]$ → skip item 4
> 2. $DP[3, 10] = 16 + DP[2, 6]$ → take item 3, $X = 6$
> 3. $DP[2, 6] = DP[1, 6]$ → skip item 2
> 4. $DP[1, 6] = 30$ → take item 1

## 5. Subset Sum and Balanced Partition

- **Knapsack type**: which elements of a set to include, under a limit
  - a **prefix** of the items + a number $X$ (the room left, the sum to reach), guess item $i$ in or out
  - **subset sum**: integers $k_1, \dots, k_n \ge 0$, a target $D$. Does some subset sum to **exactly** $D$?
    - **subproblem**: $SP[1..j, X]$ = 1 if some of $k_1, \dots, k_j$ sum to exactly $X$, else 0
    - **guess** $k_j$ out or in. In → the sum $X - k_j$ is left for $k_1, \dots, k_{j-1}$:

      $$
      \begin{gathered}
      SP[1..j, X] = \max\{SP[1..j - 1, X],\ SP[1..j - 1, X - k_j]\}\\
      SP[1..j, 0] = 1, \qquad SP[1..0, X > 0] = SP[1..j, X < 0] = 0
      \end{gathered}
      $$

    - **solution** $SP[1..n, D]$, **order** increasing $j$, then $X$, **complexity** $nD \times O(1)$ = $O(nD)$
  - **balanced partition**: split $k_1, \dots, k_n$ into 2 sides whose sums differ by the least $d$.
    - one side has sum $X$ → the other has sum $M - X$:

      $$
      d = \lvert M - 2X \rvert, \qquad M = \sum_{i=1}^{n} k_i
      $$

    - **solution**: in the subset-sum table up to $\lfloor \frac M2 \rfloor$, the largest $X$ with $SP[1..n, X] = 1$ gives the least $d = M - 2X$
    - **complexity** $n \lfloor \frac M2 \rfloor \times O(1)$ = $O(nM)$

### 5.1 Proofs

- **The larger $\boldsymbol{X}$, the better**, for $X$ = the sum of the smaller side, at most half of $M$:

  $$
  d = (M - X) - X = M - 2X
  $$

- **One table is enough**: the subset-sum table for the target $\lfloor \frac M2 \rfloor$ has $SP[1..n, X]$ for **every** $X$ up to it in its last row.
  - it always has a 1: the empty side gives $X = 0$

### 5.2 Code

```python
def subset_sum(k, D):                # k[j - 1] = k_j
    n = len(k)
    SP = [[0] * (D + 1) for _ in range(n + 1)]      # SP[j][X] = 1: some of k_1..k_j give X
    for j in range(n + 1):
        SP[j][0] = 1                 # the empty set

    for j in range(1, n + 1):
        for X in range(1, D + 1):
            SP[j][X] = SP[j - 1][X]                 # without k_j
            if X >= k[j - 1]:                       # with k_j
                SP[j][X] = max(SP[j][X], SP[j - 1][X - k[j - 1]])
    return SP
```

```python
def balanced_partition(k):
    n = len(k)
    M = sum(k)
    SP = subset_sum(k, M // 2)       # one table for every X <= M // 2
    X = M // 2
    while SP[n][X] == 0:             # down to the largest reachable X
        X = X - 1
    d = M - 2 * X

    S1 = []
    for j in range(n, 0, -1):        # walk back from (n, X)
        if SP[j - 1][X] == 0:        # X is not reachable without k_j: take it
            S1.append(k[j - 1])
            X = X - k[j - 1]
    return d, S1                     # the smallest difference, one side
```

### 5.3 True or False

> [!NOTE]
>
> **Q. Subset sum. $\boldsymbol{SP[1..j, X]}$ = 1 if some of $\boldsymbol{k_1, \dots, k_j}$ sum to exactly $\boldsymbol{X}$, else 0. True or false?** *(slide question, CS3001 tutorial, DPV 6.17–6.19)*
>
> **(a) $\boldsymbol{SP[1..j, X] = \max\{SP[1..j - 1, X],\ SP[1..j - 1, X - k_j]\}}$.**
>
> ✅: $k_j$ is out, or it is in with $X - k_j$ from the others.
>
> **(b) $\boldsymbol{SP[1..j, 0] = 0}$.**
>
> ❌: 1: the empty set sums to 0.
>
> **(c) It takes $\boldsymbol{O(nD)}$, pseudo-polynomial.**
>
> ✅: $nD$ subproblems, $O(1)$ each.
>
> **(d) The walk back from $\boldsymbol{(n, D)}$, taking $\boldsymbol{k_j}$ only when $\boldsymbol{SP[1..j - 1, X] = 0}$, returns the fewest numbers.**
>
> ❌: 1, 2, 3 with $D = 3$: 1 and 2 already sum to 3, so it skips 3 and returns $\{1, 2\}$. $\{3\}$ is smaller.
>
> **(e) The fewest numbers of sum $\boldsymbol{X}$: $\boldsymbol{C[1..j, X] =}$ $\boldsymbol{\min\{C[1..j - 1, X],\ 1 + C[1..j - 1, X - k_j]\}}$.**
>
> ✅: with $C[1..j, 0] = 0$ and $C[1..0, X > 0] = C[1..j, X < 0] = \infty$. Still $O(nD)$.
>
> **(f) Unlimited copies of each number $\boldsymbol{k_i \ge 1}$: $\boldsymbol{T[X] = \bigvee_{i:\, k_i \le X} T[X - k_i]}$, $\boldsymbol{T[0]}$ true.**
>
> ✅: $X$ alone, as with repetition: $O(nD)$.

> [!NOTE]
>
> **Q. Balanced partition. Split $\boldsymbol{k_1, \dots, k_n}$ into 2 sides, $\boldsymbol{M = \sum_{i=1}^{n} k_i}$, $\boldsymbol{d}$ = the difference of the 2 sums. True or false?** *(slide question, pre-lecture)*
>
> **(a) A side of sum $\boldsymbol{X}$ gives $\boldsymbol{d = \lvert M - 2X \rvert}$.**
>
> ✅: the other side has $M - X$.
>
> **(b) The best $\boldsymbol{d}$ is always 0 or 1.**
>
> ❌: 1 and 3: $d = 2$.
>
> **(c) Alice takes the numbers, largest first, and puts each on the lighter side. The least $\boldsymbol{d}$.**
>
> ❌: 3, 3, 2, 2, 2: she gets the sides 7 and 5, $d = 2$. The sides 3, 3 and 2, 2, 2 give $d = 0$.
>
> <img src="assets/g112q-bal-c.svg" alt="Alice's sides 3, 2, 2 and 3, 2 with sums 7 and 5. The sides 3, 3 and 2, 2, 2 with sums 6 and 6" />
>
> **(d) Bob solves subset sum from scratch for $\boldsymbol{D = \lfloor \frac M2 \rfloor}$, then $\boldsymbol{D - 1}$, … until one is True. Needed.**
>
> ❌: one table, for the target $\lfloor \frac M2 \rfloor$, is enough: its last row answers every smaller target.
>
> **(e) The answer: the largest $\boldsymbol{X \le \lfloor \frac M2 \rfloor}$ with $\boldsymbol{SP[1..n, X] = 1}$, and $\boldsymbol{d = M - 2X}$.**
>
> ✅: the larger $X$, the smaller $d$.
>
> **(f) It takes $\boldsymbol{O(nM)}$, pseudo-polynomial.**
>
> ✅: it is the subset-sum table.
>
> **(g) It is a 0/1 knapsack with $\boldsymbol{s_i = v_i = k_i}$ and $\boldsymbol{S = \lfloor \frac M2 \rfloor}$.**
>
> ✅: its best value is that $X$.

### 5.4 Short Answers

> [!NOTE]
>
> **Q. Subset sum (SP). We are given integers $\boldsymbol{k_1, \dots, k_n \ge 0}$ and an integer $\boldsymbol{D}$. Is there a subset of them that sums to $\boldsymbol{D}$?** *(slide question)*
>
> **(a) Write the DP equations for SP. Very similar to knapsack problem. Can you guess them?**
>
> 1. **Type**: which numbers to include, a sum to reach → **knapsack**: a prefix + the sum left $X$
> 2. **Subproblem**: $SP[1..j, X]$ = 1 if some of $k_1, \dots, k_j$ sum to exactly $X$, else 0
> 3. **Guess** $k_j$ out or in. In → the sum $X - k_j$ is left for $k_1, \dots, k_{j-1}$:
>
>    $$
>    \begin{gathered}
>    SP[1..j, X] = \max\{SP[1..j - 1, X],\ SP[1..j - 1, X - k_j]\}\\
>    SP[1..j, 0] = 1, \qquad SP[1..0, X > 0] = SP[1..j, X < 0] = 0
>    \end{gathered}
>    $$
>
> 4. **Solution** $SP[1..n, D]$, **order** increasing $j$, then $X$
>
> **(b) Complexity?**
>
> $nD$ subproblems $\times\ O(1)$, as for knapsack: **$\boldsymbol{O(nD)}$**, pseudo-polynomial.

> [!NOTE]
>
> **Q. Solve BP (balanced partition) for item sizes 1, 2, 3, 4: partition them into 2 sets $\boldsymbol{S_1}$, $\boldsymbol{S_2}$ whose total sizes differ by the least $\boldsymbol{d}$.** *(slide exercise)*
>
> $M = 10$, and half of it is 5:
>
> | | $X = 0$ | 1 | 2 | 3 | 4 | 5 |
> |---|---|---|---|---|---|---|
> | $j = 0$ | 1 | 0 | 0 | 0 | 0 | 0 |
> | $k_1 = 1$ | 1 | 1 | 0 | 0 | 0 | 0 |
> | $k_2 = 2$ | 1 | 1 | 1 | 1 | 0 | 0 |
> | $k_3 = 3$ | 1 | 1 | 1 | 1 | 1 | 1 |
> | $k_4 = 4$ | 1 | 1 | 1 | 1 | 1 | 1 |
>
> > The slide's table has $SP[1..0, 0] = 0$ ❌: the empty set sums to 0, and row 1 needs that 1 to reach $X = 1$.
>
> The largest $X$ with $SP[1..4, X] = 1$:
>
> $$
> X = 5, \qquad d = 10 - 2 \cdot 5 = 0
> $$
>
> Back from $(4, 5)$:
>
> 1. $SP[1..3, 5] = 1$ → skip $k_4$
> 2. $SP[1..2, 5] = 0$ → take $k_3$, $X = 2$
> 3. $SP[1..1, 2] = 0$ → take $k_2$, $X = 0$
> 4. $SP[1..0, 0] = 1$ → skip $k_1$
>
> → $S_1 = \{2, 3\}$, $S_2 = \{1, 4\}$

## 6. More Constraints

- **One more constraint → one more index**, another requirement → other initial conditions:

| Variant | Subproblem | Guess | Complexity |
|---|---|---|---|
| at most $\ell$ items | $DP[i, X, t]$, $t$ = the number of items still allowed | item $i$ out, or in with $t - 1$ | $O(n \ell S)$ |
| 2 sacks $W_1$, $W_2$ | $DP[i, x, y]$, the room left in each sack | item $i$ out, in the first, in the second | $\Theta(nW_1W_2)$ |
| 3 parts of equal sum $\frac M3$ | $DP[i, x, y]$, the sums of 2 parts | number $i$ in the third, the first, the second | $O(nM^2)$ |
| the sack exactly full | $DP[i, X]$, with $DP[0, 0] = 0$, $DP[0, X > 0] = -\infty$ | item $i$ in or out | $\Theta(nS)$ |
| fewest numbers of sum exactly $D$ | $C[1..j, X]$, a count in place of 0, 1 | $k_j$ out, or in with 1 more number | $O(nD)$ |
| change for $v$, unlimited coins $x_i$ | $T[X]$ possible, $C[X]$ fewest coins | one coin $x_i$, as with repetition | $O(nv)$ |
| $m_i \ge 1$ copies of $i$, budget $B$ | $DP[i, b]$, the budget left | the number of copies of $i$ | $O(nB^2)$ |
| a new type $n + 1$, with repetition | $DP'[X]$, the old table $DP[X]$ kept | type $n + 1$ in or out: $\max\{DP[X],\ DP'[X - s_{n+1}] + v_{n+1}\}$ | $O(S)$ |

- $m$ sacks: one index each → exponential in $m$

### 6.1 True or False

> [!NOTE]
>
> **Q. Two knapsacks and other constraints. Items $\boldsymbol{(s_i, v_i)}$. In (a) to (d): knapsacks of sizes $\boldsymbol{W_1}$ and $\boldsymbol{W_2}$, each item in at most one of them. True or false?** *(Stanford online)*
>
> **(a) Alice fills the first knapsack optimally, then the second with the items left. Optimal.**
>
> ❌: $W_1 = W_2 = 3$, $(1, 2)$ twice, $(2, 1)$ twice: she packs both $(1, 2)$, then one $(2, 1)$: $4 + 1 = 5$. One of each in both knapsacks gives $3 + 3 = 6$.
>
> <img src="assets/g112q-two-a.svg" alt="Alice: both (1, 2) in the first knapsack and one (2, 1) in the second, 5. One (2, 1) and one (1, 2) in each knapsack, 6" />
>
> **(b) Bob fills one knapsack of size $\boldsymbol{W_1 + W_2}$, then splits its items. Optimal.**
>
> ❌: $W_1 = W_2 = 3$, $(2, 1)$ 3 times: all 3 fit in a knapsack of size 6, but only one fits in each knapsack of size 3.
>
> <img src="assets/g112q-two-b.svg" alt="Three items (2, 1) in a knapsack of size 6. In 2 knapsacks of size 3, one item each: the third fits in neither" />
>
> **(c) $\boldsymbol{DP[i, x, y]}$: item $\boldsymbol{i}$ out, in the first, or in the second. $\boldsymbol{\Theta(nW_1W_2)}$.**
>
> ✅: one space per knapsack.
>
> **(d) $\boldsymbol{m}$ knapsacks, $\boldsymbol{m}$ up to $\boldsymbol{n}$: the same idea is polynomial in $\boldsymbol{n}$ and the largest number.**
>
> ❌: one index per knapsack: exponential in $m$.
>
> **(e) At most $\boldsymbol{\ell}$ items: one more index $\boldsymbol{t}$, $\boldsymbol{O(n \ell S)}$.**
>
> ✅: $t$ = the number of items still allowed, one fewer after taking item $i$: $n \ell S$ entries, $O(1)$ each.
>
> **(f) The sack exactly full: only the initial conditions change.**
>
> ✅: $DP[0, 0] = 0$ and $DP[0, X > 0] = -\infty$.

### 6.2 Short Answers

> [!NOTE]
>
> **Q. Given an unlimited supply of coins of denominations $\boldsymbol{x_1, x_2, \dots, x_n}$, we wish to make change for a value $\boldsymbol{v}$; that is, we wish to find a set of coins whose total value is $\boldsymbol{v}$. This might not be possible: for instance, if the denominations are 5 and 10 then we can make change for 15 but not for 12.** *(DPV 6.17–6.19)*
>
> **(a) Give an $\boldsymbol{O(nv)}$ dynamic-programming algorithm for the following problem. Question: Is it possible to make change for $\boldsymbol{v}$ using coins of denominations $\boldsymbol{x_1, \dots, x_n}$?**
>
> 1. **Type**: an unlimited supply of each coin, a sum to reach → **knapsack with repetition**: the sum left $X$ alone
> 2. **Subproblem**: $T[X]$ = true if coins can make exactly $X$
> 3. **Guess** one coin $x_i$ of the change → the sum $X - x_i$ is left:
>
>    $$
>    T[X] = \bigvee_{i:\, x_i \le X} T[X - x_i], \qquad T[0] = \text{true} \quad (\bigvee_{\emptyset} = \text{false})
>    $$
>
> 4. **Solution** $T[v]$, **order** $X = 1, \dots, v$, **complexity** $v \times O(n)$ = $O(nv)$
>
> **(b) Consider the following variation: you are given denominations $\boldsymbol{x_1, x_2, \dots, x_n}$, and you want to make change for a value $\boldsymbol{v}$, but you are allowed to use each denomination at most once. For instance, if the denominations are 1, 5, 10, 20, then you can make change for $\boldsymbol{16 = 1 + 15}$ and for $\boldsymbol{31 = 1 + 10 + 20}$ but not for 40 (because you can't use 20 twice).**
>
> **Can you make change for $\boldsymbol{v}$, using each denomination $\boldsymbol{x_i}$ at most once? Show how to solve this problem in time $\boldsymbol{O(nv)}$.**
>
> > ❌ $16 = 1 + 15$: 15 is not a denomination, $16 = 1 + 5 + 10$.
>
> No new DP: each denomination at most once, a sum to reach → **subset sum** with $k_i = x_i$, $D = v$. Return $SP[1..n, v]$, in $O(nD)$ = $O(nv)$.
>
> **(c) Here is yet another variation: given an unlimited supply of coins again, we wish to make change for a value $\boldsymbol{v}$ using at most $\boldsymbol{k}$ coins; that is, we wish to find a set of $\boldsymbol{\le k}$ coins whose total value is $\boldsymbol{v}$. This might not be possible: for instance, if the denominations are 5 and 10 and $\boldsymbol{k = 6}$, then we can make change for 55 but not for 65.**
>
> **Give an efficient dynamic-programming algorithm for the following problem. Question: Is it possible to make change for $\boldsymbol{v}$ using at most $\boldsymbol{k}$ coins, of denominations $\boldsymbol{x_1, \dots, x_n}$?**
>
> 1. **Type**: the same as (a), with a limit on the number of coins → keep the fewest coins for each sum
> 2. **Subproblem**: $C[X]$ = the fewest coins of total value $X$
> 3. **Guess** one coin $x_i$ of the change → the sum $X - x_i$ is left:
>
>    $$
>    C[X] = 1 + \min_{i:\, x_i \le X} C[X - x_i], \qquad C[0] = 0 \quad (\min_{\emptyset} = \infty)
>    $$
>
> 4. **Solution**: possible $\iff$ $C[v] \le k$, **order** $X = 1, \dots, v$, **complexity** $v \times O(n)$ = $O(nv)$

> [!NOTE]
>
> **Q. A mission-critical production system has $\boldsymbol{n}$ stages that have to be performed sequentially; stage $\boldsymbol{i}$ is performed by machine $\boldsymbol{M_i}$.**
>
> **Each machine $\boldsymbol{M_i}$ has a probability $\boldsymbol{r_i}$ of functioning reliably and a probability $\boldsymbol{1 - r_i}$ of failing (and the failures are independent).**
>
> **Therefore, if we implement each stage with a single machine, the probability that the whole system works is $\boldsymbol{r_1 \cdot r_2 \cdots r_n}$.**
>
> **To improve this probability we add redundancy, by having $\boldsymbol{m_i}$ copies of the machine $\boldsymbol{M_i}$ that performs stage $\boldsymbol{i}$.**
>
> **The probability that all $\boldsymbol{m_i}$ copies fail simultaneously is only $\boldsymbol{(1 - r_i)^{m_i}}$, so the probability that stage $\boldsymbol{i}$ is completed correctly is $\boldsymbol{1 - (1 - r_i)^{m_i}}$ and the probability that the whole system works is**
>
> $$
> \prod_{i=1}^{n} \big(1 - (1 - r_i)^{m_i}\big)
> $$
>
> **Each machine $\boldsymbol{M_i}$ has a cost $\boldsymbol{c_i}$, and there is a total budget $\boldsymbol{B}$ to buy machines. (Assume that $\boldsymbol{B}$ and $\boldsymbol{c_i}$ are positive integers.)**
>
> **Given the probabilities $\boldsymbol{r_1, \dots, r_n}$, the costs $\boldsymbol{c_1, \dots, c_n}$, and the budget $\boldsymbol{B}$, find the redundancies $\boldsymbol{m_1, \dots, m_n}$ that are within the available budget and that maximize the probability that the system works correctly.** *(DPV 6.23)*
>
> 1. **Type**: the stages one by one, under a budget → **knapsack**: a prefix + the budget left $b$
> 2. **Subproblem**: $DP[i, b]$ = the best probability that the stages $1, \dots, i$ work, with budget $b$
> 3. **Guess** $m$, the number of copies of $M_i$ → the stages $1, \dots, i - 1$ and the budget $b - m c_i$ are left:
>
>    $$
>    \begin{gathered}
>    DP[i, b] = \max_{1 \le m \le b / c_i} DP[i - 1, b - m c_i]\,\big(1 - (1 - r_i)^m\big)\\
>    DP[0, b] = 1, \qquad \max_{\emptyset} = 0
>    \end{gathered}
>    $$
>
> 4. **Solution** $DP[n, B]$, **order** $i = 1, \dots, n$, any $b$, **complexity** $nB \times O(B)$ = $O(nB^2)$
>    - $m_1, \dots, m_n$: store each entry's best $m$. From $b = B$, for $i = n, \dots, 1$:
>
>      $$
>      m_i = \text{the } m \text{ stored at } (i, b), \qquad b = b - m_i c_i
>      $$

> [!NOTE]
>
> **Q. Consider the following 3-PARTITION problem. Given integers $\boldsymbol{a_1, \dots, a_n}$, we want to determine whether it is possible to partition $\boldsymbol{\{1, \dots, n\}}$ into three disjoint subsets $\boldsymbol{I, J, K}$ such that**
>
> $$
> \sum_{i \in I} a_i = \sum_{j \in J} a_j = \sum_{k \in K} a_k = \frac13 \sum_{i=1}^{n} a_i
> $$
>
> **For example, for input $\boldsymbol{(1, 2, 3, 4, 4, 5, 8)}$ the answer is yes, because there is the partition $\boldsymbol{(1, 8), (4, 5), (2, 3, 4)}$. On the other hand, for input $\boldsymbol{(2, 2, 3, 5)}$ the answer is no.**
>
> **Devise and analyze a dynamic programming algorithm for 3-PARTITION that runs in time polynomial in $\boldsymbol{n}$ and in $\boldsymbol{\sum_i a_i}$.** *(DPV 6.25)*
>
> 1. **Type**: which part each number goes to, 2 sums to reach → **knapsack** with one more index: a prefix + the sums of 2 parts
> 2. **Subproblem**: $DP[i, x, y]$ = true if $a_1, \dots, a_i$ can be split with sum $x$ in $I$, sum $y$ in $J$, the rest in $K$
> 3. **Guess** the part of $a_i$: $K$, $I$ or $J$:
>
>    $$
>    \begin{gathered}
>    DP[i, x, y] = DP[i - 1, x, y] \vee DP[i - 1, x - a_i, y] \vee DP[i - 1, x, y - a_i]\\
>    DP[0, 0, 0] = \text{true}, \qquad \text{every other } DP[0, x, y] \text{ false}, \qquad \text{a negative index: false}
>    \end{gathered}
>    $$
>
> 4. **Solution**:
>
>    $$
>    \text{answer} = \begin{cases} DP[n, \frac M3, \frac M3] & 3 \mid M\\ \text{no} & 3 \nmid M \end{cases}, \qquad M = \sum_{i=1}^{n} a_i
>    $$
>
>    - **order** $i = 1, \dots, n$, any $x, y$, **complexity** $nM^2 \times O(1)$ = $O(nM^2)$
