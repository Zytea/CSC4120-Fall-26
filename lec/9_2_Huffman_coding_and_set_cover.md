# Lec 9.2: Huffman Coding, Entropy, Set Cover

## Exam Facts

- **Greedy** is **optimal** when 2 properties hold:
  - **greedy choice**: some optimal solution makes greedy's first choice, shown by **swaps that don't raise the cost**
  - **optimal substructure**: an optimal solution contains optimal solutions of its subproblems
- **Prefix-free code**: no codeword is a prefix of another → decoded **without looking ahead**.
  - code tree $T$: left 0, right 1, prefix-free $\iff$ every symbol is a **leaf**
  - an optimal tree is **full**: every node has 0 or 2 children
  - **cost** = bits of the encoded string:

    $$
    \text{cost}(T) = \sum_{i=1}^{n} f_i \ell_i = \sum_{v \text{ internal}} f(v)
    $$

    - $f_i$, $\ell_i$: symbol $i$'s frequency, its depth = its codeword's length
    - $f(v)$: the total frequency of the leaves under $v$
- **Huffman**: merge the **2 smallest** frequencies into one node, repeat until one tree is left.
  - cost = the sum of the merge sums, which come out in **nondecreasing** order
  - $n - 1$ merges, each 2 `extract_min` and 1 `insert` on a min-heap: **$\boldsymbol{O(n \log n)}$**
    - frequencies given sorted: $O(n)$ with 2 queues
    - writing the codewords adds their total length, up to $\Theta(n^2)$
  - **optimal**, $f_1, f_2$ the 2 smallest:
    1. greedy choice: 2 swaps make $f_1, f_2$ deepest siblings in an optimal $T$
    2. optimal substructure: $T'$ = $T$ with one leaf $f_1 + f_2$ in their place

    $$
    \Delta\text{cost}(u \leftrightarrow z) = (f_z - f_u)(\ell_u - \ell_z), \qquad \text{cost}(T) = f_1 + f_2 + \text{cost}(T')
    $$

  - **a more frequent symbol is never deeper**: $f_x > f_y \implies \ell_x \le \ell_y$
  - **ties**: every tie-break is optimal, the lengths may differ, the cost doesn't
    - an optimal tree need not be a Huffman tree
  - every frequency $\times c$, $c > 0$: same tree. Every frequency $+ c$: the tree may change

| Frequencies | Huffman's lengths |
|---|---|
| $1, 2, 4, \dots, 2^{n-1}$ | $n - 1, n - 1, n - 2, \dots, 1$: the longest possible, **$\boldsymbol{n - 1}$ bits** |
| $n = 2^k$, the largest $<$ twice the smallest | all $k$: the fixed-length code |
| every $p_i = 2^{-k_i}$ | $\ell_i = k_i$ |

- **1 bit** for $x$ $\iff$ $x$ joins **only the last merge**, $p_x$ = its fraction of the string:

| $p_x \ge \frac12$ | $p_x > \frac25$ | $p_x < \frac13$, $n \ge 3$ |
|---|---|---|
| $x$ has 1 bit | **some** symbol has 1 bit, maybe not $x$ | $x$ has $\ge 2$ bits |

- **Entropy**: the average information per symbol, in bits:

  $$
  H(p) = \sum_{i=1}^{n} p_i \log_2 \frac{1}{p_i}, \qquad \underbrace{0}_{\text{one } p_i = 1} \le H(p) \le \underbrace{\log_2 n}_{\text{every } p_i = \frac{1}{n}}
  $$

  - **Shannon**: $m$ symbols need at least $m H(p)$ bits → every prefix-free code spends at least $H(p)$ bits per symbol on average:
  $$
    \sum_{i=1}^{n} p_i \ell_i \ge H(p), \qquad \text{equality} \iff \ell_i = \log_2 \frac{1}{p_i}\ \ \forall i
    $$
    
  - every $p_i$ a power of $\frac12$ → Huffman reaches equality
  - Huffman spends at least 1 bit per symbol → for less, encode **blocks** of $b$ symbols, still at least $H(p)$ per symbol
- **Set cover**: the fewest of the sets $S_1, \dots, S_r$ whose union is $B$, $n = \lvert B \rvert$.
  - $k^*$: the optimum, $k_g$: greedy's number of sets, $n_t$: the number of elements uncovered after $t$ rounds
  - **greedy**: pick the set with the most **uncovered** elements, until $B$ is covered → **not optimal**
  - the $k^*$ optimal sets cover the $n_t$ left → one covers at least $\frac{n_t}{k^*}$ of them → so does **greedy's next pick**:

    $$
    n_t - n_{t+1} \ge \frac{n_t}{k^*} \implies n_t \le n\Big(1 - \frac{1}{k^*}\Big)^t < n e^{-t/k^*} \implies \boldsymbol{k_g \le \lceil k^* \ln n \rceil}
    $$

- **Approximation ratio** $a \ge 1$ of an algorithm $A$: on **every** instance $I$,

  $$
  \begin{cases}
  A(I) \le a\, OPT(I) & \text{minimization}\\
  A(I) \ge \frac{1}{a}\, OPT(I) & \text{maximization}
  \end{cases}
  $$

  - greedy set cover: **$\boldsymbol{\ln n + 1}$**. On some instances with $k^* = 2$ it picks $\log_2 n$ sets

> The slides and DPV drop the ceiling: at most $k^* \ln n$ sets, ratio $\ln n$.

| Question | Method |
|---|---|
| Huffman's cost | add the merge sums |
| can Huffman output this code? | $\iff$ prefix-free with a full tree: frequencies $2^{-\ell_i}$ give it |
| does $x$ get 1 bit? | $x$ joins only the last merge: the $\frac12, \frac25, \frac13$ table |
| fewer than 1 bit per symbol | Huffman on blocks of $b$ symbols |
| the most sets greedy can take | iterate $n_{t+1} = n_t - \lceil \frac{n_t}{k^*} \rceil$ from $n_0 = n$ down to 0 |
| a bound on $k^*$ from a greedy run | $k^* \ge \frac{n_t}{n_t - n_{t+1}}$, for every round $t + 1$ |
| $k^* \le k$ | show $k$ sets that cover $B$ |
| $k^* \ge k$ | show $k$ elements, no set holding 2 of them |

- **Counterexamples to try first**:
  - 1 bit: 2, 2, 3 and 1, 3, 3
  - ties: $5, 4, 3, 2$ and $1, 1, 2, 2$
  - set cover: $S_1 = \{1, 2, 3\}$, $S_2 = \{4, 5, 6\}$, $S_3 = \{2, 3, 4, 5\}$

## 1. Prefix-Free Codes

- **Prefix-free code**: no codeword is a prefix of another → decoded **without looking ahead**.
  - code tree $T$: left 0, right 1, prefix-free $\iff$ every symbol is a **leaf**
  - **cost** = bits of the encoded string:

    $$
    \text{cost}(T) = \sum_{i=1}^{n} f_i \ell_i = \sum_{v \text{ internal}} f(v)
    $$

    - $f_i$, $\ell_i$: symbol $i$'s frequency, its depth = its codeword's length
    - $f(v)$: the total frequency of the leaves under $v$

> [!NOTE]
>
> **Q. Codes and trees. A code gives each symbol a binary codeword. Its tree: left 0, right 1. True or false?** *(DPV 5.15, 5.28)*
>
> **(a) A code that decodes every string in one way only is prefix-free.**
>
> ❌: in $\{0, 01\}$, 0 is a prefix of 01, yet a string splits in one way only: every 1 ends a 01.
>
> <img src="assets/g92q-cod-a.svg" alt="The code tree of 0, 01: the codeword 0 sits above the codeword 01" />
>
> → prefix-free gives more: decoding **without looking ahead**
>
> **(b) Prefix-free $\boldsymbol{\iff}$ every codeword sits at a leaf of the code tree.**
>
> ✅: $c$ is a prefix of another codeword $c'$ $\iff$ $c$'s node is on the path from the root to $c'$ $\iff$ $c$'s node is not a leaf.
>
> **(c) Huffman can output the code $\boldsymbol{\{0, 10, 11\}}$.**
>
> ✅: frequencies 2, 1, 1: Huffman merges $1 + 1$, then $2 + 2$.
>
> <img src="assets/g92q-cod-c.svg" alt="The code tree of 0, 10, 11: every node has 0 or 2 children, the codewords at the leaves" />
>
> **(d) Huffman can output the code $\boldsymbol{\{0, 1, 00\}}$.**
>
> ❌: 0 is a prefix of 00, so the code is not prefix-free.
>
> <img src="assets/g92q-cod-d.svg" alt="The code tree of 0, 1, 00: the codeword 0 sits above 00" />
>
> **(e) Huffman can output the code $\boldsymbol{\{10, 01, 00\}}$.**
>
> ❌: the node 1 has only one child, and each merge gives its node 2 children.
>
> <img src="assets/g92q-cod-e.svg" alt="The code tree of 10, 01, 00: the node 1 has the single child 10" />
>
> → 1 in place of 10 is cheaper: an optimal tree is **full**
>
> **(f) Every prefix-free code with a full tree is Huffman's output for some frequencies.**
>
> ✅: frequency $2^{-\ell}$ for a symbol at depth $\ell$: the 2 deepest siblings are 2 smallest, and their merge is a node of frequency $2^{-(\ell - 1)}$ at depth $\ell - 1$ → repeat on the tree left.
>
> <img src="assets/g92q-pow2.svg" alt="A full tree with leaves at depths 1, 2, 3, 3 and frequencies 1/2, 1/4, 1/8, 1/8: each node has frequency 2 to the minus its depth" />

> [!NOTE]
>
> **Q. Costs by hand. True or false?** *(slide question, pre-lecture, DPV 5.13)*
>
> **(a) A 8, B 4, C 2, D 2: the code A 0, B 10, C 110, D 111 costs 28 bits, 4 fewer than 2 bits each.**
>
> ✅: each symbol's frequency times its codeword's length:
>
> $$
> 8 \cdot 1 + 4 \cdot 2 + 2 \cdot 3 + 2 \cdot 3 = 28 \qquad \text{against } 16 \cdot 2 = 32
> $$
>
> <img src="assets/g92q-cst-a.svg" alt="Code tree of A 8, B 4, C 2, D 2 with internal nodes 4, 8, 16" />
>
> **(b) A 1, B 2, C 3, D 4: the lowest cost is 19.**
>
> ✅: Huffman merges $1 + 2 = 3$, $3 + 3 = 6$, $6 + 4 = 10$, and its cost is the sum of the merge sums:
>
> $$
> 3 + 6 + 10 = 19
> $$
>
> <img src="assets/g92q-cst-b.svg" alt="Huffman tree of A 1, B 2, C 3, D 4 with internal nodes 3, 6, 10" />
>
> **(c) A 70, B 3, C 20, D 37 million: Huffman saves 18% of the 2 bits per symbol.**
>
> ✅: Huffman merges $3 + 20 = 23$, $23 + 37 = 60$, $60 + 70 = 130$:
>
> $$
> 23 + 60 + 130 = 213 \text{ against } 130 \cdot 2 = 260, \qquad \frac{260 - 213}{260} \approx 18\%
> $$
>
> <img src="assets/g92q-cst-c.svg" alt="Huffman tree of A 70, B 3, C 20, D 37 with internal nodes 23, 60, 130" />
>
> → A 0, B 100, C 101, D 11
>
> **(d) A 31%, C 20%, G 9%, T 40%: T gets 1 bit, and the average is 1.89 bits per symbol.**
>
> ✅: Huffman merges $9 + 20 = 29$, $29 + 31 = 60$, $60 + 40 = 100$. T joins only the last merge, and 100 symbols cost
>
> $$
> 29 + 60 + 100 = 189 \text{ bits}
> $$
>
> <img src="assets/g92q-cst-d.svg" alt="Huffman tree of T 40, A 31, C 20, G 9 with internal nodes 29, 60, 100" />
>
> **(e) The cost is the sum of $\boldsymbol{f(v)}$ over all nodes but the root.**
>
> ✅: the edge above a node $v$ is one bit, written once for each of the $f(v)$ symbols under $v$.
>
> **(f) The cost is the sum of $\boldsymbol{f(v)}$ over all nodes.**
>
> ❌: the root has no edge above it, so this is too large by $f(\text{root})$: in (a), $28 + 16 = 44$.

## 2. Huffman's Algorithm

- **Huffman**: merge the **2 smallest** frequencies into one node, repeat until one tree is left.
  - $n - 1$ merges, each 2 `extract_min` and 1 `insert` on a min-heap: **$\boldsymbol{O(n \log n)}$**

### 2.1 Proofs

- **Cost = the sum of the merge sums**: $f_i$ is counted once at each of the $\ell_i$ internal nodes above leaf $i$, and each merge makes one internal node $v$ with $f(v)$ = its sum:

  $$
  \sum_{i=1}^{n} f_i \ell_i = \sum_{v \text{ internal}} f(v)
  $$

- **Swap**: the leaves $u$, $z$ exchange their symbols:

  $$
  \Delta\text{cost} = \underbrace{f_u \ell_z + f_z \ell_u}_{\text{after}} - \underbrace{(f_u \ell_u + f_z \ell_z)}_{\text{before}} = (f_z - f_u)(\ell_u - \ell_z)
  $$

  - **a more frequent symbol is never deeper** in an optimal tree: $f_x > f_y$ and $\ell_x > \ell_y$ → swapping them gives $\Delta\text{cost} < 0$

- **Huffman's tree $\boldsymbol{T_g}$ is optimal**: induction on $n$, with $f_1 \le f_2$ the 2 smallest.

  1. **greedy choice**: an optimal $T$ is full → a deepest leaf $x$ has a sibling leaf $y$. Swap symbols 1, 2 into $x$, $y$: $\Delta\text{cost} \le 0$ both times → still optimal, with $f_1, f_2$ as deepest siblings
  2. **merge cost**: $T'$ = $T$ with these 2 siblings at depth $d + 1$ replaced by one leaf $f_1 + f_2$ at depth $d$:

     $$
     \text{cost}(T) - \text{cost}(T') = (f_1 + f_2)(d + 1) - (f_1 + f_2)\,d = f_1 + f_2
     $$

     <img src="assets/g92p-reduce.svg" alt="T with the leaves f1, f2 as deepest siblings, and T' with one leaf f1 + f2 in their place" />

  3. **induction**: $T_g'$ is Huffman's tree for $f_1 + f_2, f_3, \dots, f_n$, so optimal for them:

     $$
     \text{cost}(T_g) = \text{cost}(T_g') + f_1 + f_2 \le \text{cost}(T') + f_1 + f_2 = \text{cost}(T)
     $$

- **Some symbol above $\boldsymbol{\frac25}$ → some codeword has 1 bit** *(DPV 5.16)*: $x$ is such a symbol. Look at the merge that takes $x$, with a tree $y$.

  1. no other tree is left → it is the last merge → **$\boldsymbol{x}$ has 1 bit**
  2. else a tree $z$ is left, and $x, y$ were the 2 smallest:

     $$
     p(z) \ge p_x > \frac25 \implies \text{only one } z, \qquad p(y) < 1 - \frac25 - \frac25 = \frac15
     $$

  3. $z$ is a single symbol: the larger part of a merged $z$ is above $\frac15$, and Huffman takes the parts of $y$, below $\frac15$, first
  4. → the last merge is $(x + y) + z$ → **$\boldsymbol{z}$ has 1 bit**

  <img src="assets/g92p-twofifths.svg" alt="The last merge joins the tree of x and y with the single symbol z: x and z above 2/5, y below 1/5" />

### 2.2 Example

<img src="assets/lec9.2-huffman-run.png" alt="Huffman on f:5, e:9, c:12, b:13, d:16, a:45, merge by merge" style="zoom:25%;" />

- the start (a), then one panel per merge of the 2 smallest roots, left edge 0, right edge 1
- → a 0, c 100, b 101, f 1100, e 1101, d 111, with cost

  $$
  14 + 25 + 30 + 55 + 100 = 224 \qquad \text{against } 3 \cdot 100 = 300 \text{ at 3 bits each}
  $$

- `decode(bits, T)`: from the root, go left on 0 and right on 1. At a leaf, output its symbol and go back to the root → $O(\text{number of bits})$

### 2.3 True or False

> [!NOTE]
>
> **Q. Who gets 1 bit. Huffman on $\boldsymbol{n \ge 3}$ symbols, $\boldsymbol{p_x}$: the fraction of the string that is $\boldsymbol{x}$. True or false?** *(Berkeley CS170, Stanford online, DPV 5.16)*
>
> **(a) Distinct frequencies: the most frequent symbol is at least as shallow as every other symbol.**
>
> ✅: in an optimal tree a more frequent symbol is never deeper, and Huffman's tree is optimal.
>
> **(b) A symbol with $\boldsymbol{p_x \ge \frac12}$ gets 1 bit.**
>
> ✅: while 3 or more trees are left, the other trees sum to at most $\frac12$, so each is smaller than $x$ → $x$ is not one of the 2 smallest → $x$ joins only the last merge.
>
> **(c) If the most frequent symbol has $\boldsymbol{p_x < \frac12}$, every codeword has $\boldsymbol{\ge 2}$ bits.**
>
> ❌: 2, 2, 3: Huffman merges $2 + 2$ first, so the 3 has 1 bit, with $p_x = \frac37$.
>
> <img src="assets/g92q-bit-c.svg" alt="Huffman tree of 2, 2, 3: the symbol 3 is a child of the root" />
>
> **(d) If every $\boldsymbol{p_x < \frac13}$, every codeword has $\boldsymbol{\ge 2}$ bits.**
>
> ✅: a symbol $x$ with 1 bit joins only the last merge. When 3 trees $x, y, z$ are left, $y$ and $z$ are the 2 smallest:
>
> $$
> p_x \ge p(y),\ \ p_x \ge p(z) \implies 3 p_x \ge p_x + p(y) + p(z) = 1 \implies p_x \ge \frac13
> $$
>
> <img src="assets/g92q-bit-d.svg" alt="Three trees x, y, z: y and z merge, then x joins at the root" />
>
> **(e) A symbol with $\boldsymbol{p_x > \frac25}$ gets 1 bit.**
>
> ❌: 1, 3, 3: Huffman merges $1 + 3$ first, so that 3 has 2 bits, with $p_x = \frac37$, above $\frac25$.
>
> <img src="assets/g92q-bit-e.svg" alt="Huffman tree of 1, 3, 3: one symbol 3 sits at depth 2" />
>
> **(f) If some $\boldsymbol{p_x > \frac25}$, some codeword has 1 bit.**
>
> ✅: $x$ merges with a tree $y$. Either no tree is left and $x$ has 1 bit, or one tree $z$ is left, a single symbol, and $z$ has 1 bit.

> [!NOTE]
>
> **Q. Ties and optimal trees. True or false?**
>
> **(a) Every way to break Huffman's ties gives the same cost.**
>
> ✅: every tie-break gives a Huffman tree, and every Huffman tree is optimal.
>
> **(b) Distinct frequencies: every way to break the ties gives the same codeword lengths.**
>
> ❌: 5, 4, 3, 2: after $2 + 3 = 5$ the new node ties with the symbol 5.
>
> <img src="assets/g92q-tie-b.svg" alt="Frequencies 5, 4, 3, 2: the trees with lengths 1, 2, 3, 3 and 2, 2, 2, 2, both of cost 28" />
>
> **(c) In a Huffman tree the 2 least frequent symbols are siblings.**
>
> ✅: they are the 2 smallest, so the first merge makes them siblings.
>
> **(d) In every optimal tree the 2 least frequent symbols are siblings.**
>
> ❌: 1, 1, 2, 2: the tree on the right is optimal too, and its 1s are not siblings.
>
> <img src="assets/g92q-tie-d.svg" alt="Frequencies 1, 1, 2, 2: Huffman's tree and the tree with sibling pairs 1, 2 and 1, 2, both of cost 12" />
>
> **(e) Every frequency $\boldsymbol{\times 3}$: Huffman builds the same tree.**
>
> ✅: every comparison between 2 sums comes out the same, so the same trees merge.
>
> **(f) Every frequency $\boldsymbol{+ 2}$: Huffman gives the same lengths.**
>
> ❌: 1, 1, 1, 3 gives lengths 3, 3, 2, 1, and 3, 3, 3, 5 gives 2, 2, 2, 2.
>
> <img src="assets/g92q-tie-f.svg" alt="Huffman trees of 1, 1, 1, 3 (a chain) and of 3, 3, 3, 5 (all leaves at depth 2)" />

> [!NOTE]
>
> **Q. Longest and shortest codewords. True or false?** *(DPV 5.17, CLRS 16.3-8)*
>
> **(a) No codeword has more than $\boldsymbol{n - 1}$ bits.**
>
> ✅: a codeword has one bit per internal node above its leaf, and the tree has $n - 1$ internal nodes, one per merge.
>
> **(b) Frequencies $\boldsymbol{1, 2, 4, \dots, 2^{n-1}}$ reach $\boldsymbol{n - 1}$ bits.**
>
> ✅: the first $i$ frequencies sum to less than the next one:
>
> $$
> 1 + 2 + \dots + 2^{i-1} = 2^i - 1 < 2^i
> $$
>
> → every merge takes the tree built so far and the next symbol: a chain
>
> <img src="assets/g92q-len-b.svg" alt="Huffman tree of 1, 2, 4, 8: a chain with the symbols 1 and 2 at depth 3" />
>
> **(c) So writing all the codewords can cost $\boldsymbol{\Theta(n^2)}$.**
>
> ✅: the chain of (b) has lengths $n - 1, n - 1, n - 2, \dots, 1$:
>
> $$
> (n - 1) + \sum_{i=1}^{n-1} i = \Theta(n^2)
> $$
>
> **(d) $\boldsymbol{n = 2^k}$ equally frequent symbols: every codeword has $\boldsymbol{k}$ bits.**
>
> ✅: each round merges all the trees in pairs, $2^k \to 2^{k-1} \to \dots \to 1$: $k$ rounds, so depth $k$.
>
> **(e) $\boldsymbol{n = 2^k}$ symbols, the largest frequency less than twice the smallest: every codeword still has $\boldsymbol{k}$ bits.**
>
> ✅: any 2 symbols sum to more than any third, so Huffman pairs up all the symbols before it uses a sum. The $2^{k-1}$ sums are again within a factor 2 → repeat: depth $k$.
>
> <img src="assets/g92q-len-e.svg" alt="Huffman tree of 2, 2, 3, 3: the pairs 2 + 2 and 3 + 3, all leaves at depth 2" />
>
> **(f) Huffman never uses more bits than the code with $\boldsymbol{\lceil \log_2 n \rceil}$ bits for every symbol.**
>
> ✅: that code is prefix-free, and Huffman's code is the cheapest prefix-free code.

> [!NOTE]
>
> **Q. Other ways to build the tree. True or false?** *(DPV 5.30)*
>
> **(a) With a min-heap, building the tree costs $\boldsymbol{O(n \log n)}$.**
>
> ✅: $n - 1$ merges, each 2 calls of `extract_min` and 1 of `insert`, $O(\log n)$ per call.
>
> **(b) The merge sums come out in nondecreasing order.**
>
> ✅: after merging the 2 smallest $a \le b$, every tree left is at least $b$, the new one included → the next sum is at least $b + b \ge a + b$.
>
> **(c) Alice, frequencies given sorted: put each sum at the back of a queue, and merge the 2 smallest of the 2 fronts of the list and of the queue. Huffman's tree, in $\boldsymbol{O(n)}$.**
>
> ✅: by (b) the queue of sums is sorted, like the list → the 2 smallest trees are among those fronts, and a merge costs $O(1)$.
>
> **(d) Bob, frequencies given sorted: merge the first 2 of the list and put the sum back at its front. Optimal.**
>
> ❌: 1, 1, 1, 1: Bob's sums are 2, 3, 4, Huffman's are 2, 2, 4.
>
> <img src="assets/g92q-oth-d.svg" alt="Frequencies 1, 1, 1, 1: Bob's chain of cost 9 and Huffman's balanced tree of cost 8" />
>
> **(e) Carol builds the tree top down: split the sorted symbols into 2 parts of totals as equal as possible, and recurse on each part. Optimal.**
>
> ❌: 5, 2, 2, 2, 2: Carol splits $5, 2 \mid 2, 2, 2$ and pays 30, Huffman pays 29.
>
> <img src="assets/g92q-oth-e.svg" alt="Frequencies 5, 2, 2, 2, 2: Carol's tree of cost 30 and Huffman's tree of cost 29" />
>
> **(f) Dan: a bit of symbol $\boldsymbol{i}$'s codeword costs $\boldsymbol{c_i}$. Huffman on the weights $\boldsymbol{f_i c_i}$ gives the lowest total cost $\boldsymbol{\sum_{i=1}^{n} f_i c_i \ell_i}$.**
>
> ✅: it is the same problem with $f_i c_i$ as the frequency of symbol $i$.

> [!NOTE]
>
> **Q. Three digits. Codewords over $\boldsymbol{\{0, 1, 2\}}$: a node of the code tree has up to 3 children. True or false?** *(DPV 5.29, CLRS 16.3-7)*
>
> **(a) A merge of 3 trees lowers the number of trees by 2.**
>
> ✅: 3 trees go out and 1 comes in.
>
> **(b) So with $\boldsymbol{n}$ even, merging 3 each time ends with a merge of 2 trees.**
>
> ✅: by (a) the number of trees stays even: $n, \dots, 4, 2$.
>
> **(c) Alice: merge the 3 smallest each time, and the last merge takes what is left. Optimal.**
>
> ❌: 1, 1, 1, 1: Alice merges $1 + 1 + 1 = 3$, then $3 + 1 = 4$.
>
> <img src="assets/g92q-ter-c.svg" alt="Frequencies 1, 1, 1, 1 with 3 digits: Alice's tree of cost 7 and a tree of cost 6 with 2 symbols at depth 1" />
>
> **(d) Bob: if $\boldsymbol{n}$ is even, first add a symbol of frequency 0. Then merge the 3 smallest each time. Optimal.**
>
> ✅: the number of trees is now odd, so every merge takes 3. The empty place is the symbol 0, at the bottom beside the 2 rarest symbols, not at the root.
>
> <img src="assets/g92q-ter-d.svg" alt="Bob on 1, 1, 1, 1 with an added symbol 0: merges 0 + 1 + 1 = 2 and 1 + 1 + 2 = 4, cost 6" />
>
> **(e) Bob's algorithm runs in $\boldsymbol{O(n \log n)}$.**
>
> ✅: at most $\frac{n}{2}$ merges, each 3 calls of `extract_min` and 1 of `insert`, $O(\log n)$ per call.

### 2.4 Short Answers

> [!NOTE]
>
> **Q. Suppose the symbols a, b, c, d, e occur with frequencies $\boldsymbol{\frac12, \frac14, \frac18, \frac{1}{16}, \frac{1}{16}}$, respectively.** *(HW8, DPV 5.14)*
>
> **(a) What is the Huffman encoding of the alphabet?**
>
> a 0, b 10, c 110, d 1110, e 1111, from the frequencies $\times 16$:
>
> <img src="assets/g92-huffman-dpv514.svg" alt="Huffman on d 1, e 1, c 2, b 4, a 8: merges 2, 4, 8, 16; codes a 0, b 10, c 110, d 1110, e 1111; cost 30" />
>
> | # | Merge | Queue after, smallest first | Cost so far |
> |---|---|---|---|
> | 0 | | d 1, e 1, c 2, b 4, a 8 | 0 |
> | 1 | d 1 + e 1 = **de 2** | c 2, de 2, b 4, a 8 | 2 |
> | 2 | c 2 + de 2 = **cde 4** | b 4, cde 4, a 8 | 6 |
> | 3 | b 4 + cde 4 = **bcde 8** | a 8, bcde 8 | 14 |
> | 4 | a 8 + bcde 8 = **all 16** | all 16 | **30** |
>
> **(b) If this encoding is applied to a file consisting of 1,000,000 characters with the given frequencies, what is the length of the encoded file in bits?**
>
> $$
> \begin{aligned}
> 10^6 \sum_{i \in \{a, b, c, d, e\}} p_i \ell_i &= 10^6 \Big(\frac12 \cdot 1 + \frac14 \cdot 2 + \frac18 \cdot 3 + \frac{1}{16} \cdot 4 + \frac{1}{16} \cdot 4\Big)\\
> &= 10^6 \cdot \frac{30}{16} = 1{,}875{,}000
> \end{aligned}
> $$

> [!NOTE]
>
> **Q. The frequencies are given sorted, $\boldsymbol{f_1 \le f_2 \le \dots \le f_n}$.**
>
> **(a) Give an algorithm that returns Huffman's cost in $\boldsymbol{O(n)}$.**
>
> 1. Huffman with 2 queues $A$ (the sorted frequencies), $B$ (empty) in place of the heap, return the merge sums
>    - `extract_min`: remove the smaller of the fronts of $A$ and $B$, return it
>    - `insert`: append to $B$
> 2. add the $n - 1$ sums, return the total
>
> **(b) Explain why this `extract_min` returns the smallest node.**
>
> The merge sums come out in nondecreasing order → $B$ is sorted, like $A$ → the smallest node is at one of the 2 fronts.
>
> **(c) What is its running time?**
>
> Step 1: $n - 1$ merges of $O(1)$ each. Step 2: $n - 1$ additions. Both **$\boldsymbol{O(n)}$**, against $O(n \log n)$ with a heap.

## 3. Entropy

- **Entropy**: the average information per symbol, in bits:

  $$
  H(p) = \sum_{i=1}^{n} p_i \log_2 \frac{1}{p_i}, \qquad \underbrace{0}_{\text{one } p_i = 1} \le H(p) \le \underbrace{\log_2 n}_{\text{every } p_i = \frac{1}{n}}
  $$

### 3.1 True or False

> [!NOTE]
>
> **Q. Entropy. A string of $\boldsymbol{m}$ symbols, symbol $\boldsymbol{i}$ occurring $\boldsymbol{m p_i}$ times. A code spends $\boldsymbol{\sum_{i=1}^{n} p_i \ell_i}$ bits per symbol. True or false?** *(slides, HW8, DPV 5.19)*
>
> **(a) $\boldsymbol{H(p) \le \log_2 n}$, with equality for every $\boldsymbol{p_i = \frac{1}{n}}$.**
>
> ✅: every outcome equally likely is the least predictable, with entropy $\log_2 n$.
>
> **(b) Every prefix-free code spends $\boldsymbol{\ge H(p)}$ bits per symbol.**
>
> ✅: Shannon's theorem.
>
> **(c) If every $\boldsymbol{p_i}$ is a power of $\boldsymbol{\frac12}$, Huffman spends exactly $\boldsymbol{H(p)}$.**
>
> ✅: Huffman gives an outcome with $p_i = 2^{-k}$ exactly $k$ bits:
>
> $$
> \ell_i = k = \log_2 \frac{1}{p_i}
> $$
>
> <img src="assets/g92q-pow2.svg" alt="Huffman tree of 1/2, 1/4, 1/8, 1/8: the leaves sit at depths 1, 2, 3, 3" />
>
> **(d) Huffman gives symbol $\boldsymbol{i}$ at least $\boldsymbol{\log_2 \frac{1}{p_i}}$ bits.**
>
> ❌: only on average. Frequencies 3, 1: the rare symbol has $p_i = \frac14$ and gets 1 bit:
>
> $$
> 1 < \log_2 4 = 2
> $$
>
> **(e) $\boldsymbol{p = (0.9, 0.1)}$, $\boldsymbol{H(p) \approx 0.469}$: no prefix-free code spends less than 1 bit per symbol.**
>
> ❌: Huffman on pairs of symbols spends 1.29 bits per pair, 0.645 per symbol.
>
> **(f) With blocks long enough, a code spends less than $\boldsymbol{H(p)}$ bits per symbol.**
>
> ❌: Shannon: $m$ symbols need at least $m H(p)$ bits, however they are grouped.

### 3.2 Short Answers

> [!NOTE]
>
> **Q. Two symbols $\boldsymbol{A, B}$ with $\boldsymbol{p_A = 0.9}$, $\boldsymbol{p_B = 0.1}$. Its entropy is $\boldsymbol{H \approx 0.469}$ bits/symbol. Huffman code achieves 1 bit/symbol. How to create $\boldsymbol{< 1}$ bit/symbol?** *(slide question)*
>
> **Block code of length 2**, Huffman on the 4 pairs:
>
> $$
> p_{AA} = 0.9^2 = 0.81 \qquad p_{AB} = p_{BA} = 0.9 \cdot 0.1 = 0.09 \qquad p_{BB} = 0.1^2 = 0.01
> $$
>
> | # | Merge | Queue after, smallest first |
> |---|---|---|
> | 0 | | BB 0.01, AB 0.09, BA 0.09, AA 0.81 |
> | 1 | BB 0.01 + AB 0.09 = **0.10** | BA 0.09, 0.10, AA 0.81 |
> | 2 | BA 0.09 + 0.10 = **0.19** | 0.19, AA 0.81 |
> | 3 | 0.19 + AA 0.81 = **1** | 1 |
>
> <img src="assets/g92-pairs.svg" alt="Huffman tree of the pairs: AA 0.81 at depth 1, BA 0.09 at depth 2, AB 0.09 and BB 0.01 at depth 3" />
>
> → lengths AA 1, AB 3, BA 2, BB 3, the number of merges each pair joins:
>
> $$
> \begin{aligned}
> \text{bits per pair} &= 0.81 \cdot 1 + 0.09 \cdot 3 + 0.09 \cdot 2 + 0.01 \cdot 3 = 1.29\\
> \text{bits per symbol} &= \frac{1.29}{2} = 0.645
> \end{aligned}
> $$
>
> Blocks of 3 give $\approx 0.533$, closer to $H \approx 0.469$.

> [!NOTE]
>
> **Q. Consider a distribution over $\boldsymbol{n}$ possible outcomes, with probabilities $\boldsymbol{p_1, p_2, \dots, p_n}$.** *(HW8, DPV 5.19)*
>
> **(a) Just for this part of the problem, assume that each $\boldsymbol{p_i}$ is a power of 2 (that is, of the form $\boldsymbol{\frac{1}{2^k}}$). Suppose a long sequence of $\boldsymbol{m}$ samples is drawn from the distribution and that for all $\boldsymbol{1 \le i \le n}$, the $\boldsymbol{i}$-th outcome occurs exactly $\boldsymbol{mp_i}$ times in the sequence. Show that if Huffman encoding is applied to this sequence, the resulting encoding will have length $\boldsymbol{\sum_{i=1}^{n} mp_i \log(\frac{1}{p_i})}$**
>
> **Claim**: Huffman gives outcome $i$ exactly $\ell_i = k_i$ bits. It occurs $m p_i$ times, so
>
> $$
> p_i = 2^{-k_i} \implies \ell_i = k_i = \log_2 \frac{1}{p_i} \implies \text{length} = \sum_{i=1}^{n} m p_i \ell_i = \sum_{i=1}^{n} m p_i \log_2 \frac{1}{p_i}
> $$
>
> Induction on $n$, with $n = 1$ clear ($p_1 = 1$, 0 bits). $2^{-K}$: the smallest probability.
>
> 1. $2^{-K}$ occurs an **even** number of times: the probabilities sum to 1, so
>
>    $$
>    \sum_{i=1}^{n} 2^{K - k_i} = 2^K
>    $$
>
>    and $2^K$ is even, like every term with $k_i < K$
> 2. → the 2 smallest outcomes both have $2^{-K}$, and Huffman merges them into one outcome of probability $2^{-(K-1)}$
> 3. the $n - 1$ outcomes left are again powers of $\frac12$ that sum to 1 → induction: the new one sits at depth $K - 1$, every other at depth $k_i$
> 4. → the 2 merged outcomes sit at depth $K$
>
> <img src="assets/g92q-pow2.svg" alt="Huffman tree of 1/2, 1/4, 1/8, 1/8: the two 1/8 merge into 1/4 at depth 2 and sit at depth 3" />
>
> **(b) Now consider arbitrary distributions – that is, the probabilities $\boldsymbol{p_i}$ are not restricted to powers of 2. The most commonly used measure of the *amount of randomness* in the distribution is the *entropy* $\boldsymbol{\sum_{i=1}^{n} p_i \log(\frac{1}{p_i})}$. For what distribution (over $\boldsymbol{n}$ outcomes) is the entropy the largest possible? The smallest possible?**
>
> - **largest**: every outcome equally likely, the least predictable distribution:
>
>   $$
>   H\Big(\frac{1}{n}, \dots, \frac{1}{n}\Big) = \sum_{i=1}^{n} \frac{1}{n} \log_2 n = \log_2 n
>   $$
>
> - **smallest**: one outcome has probability 1, nothing to predict. Every term of $H$ is $\ge 0$, and here
>
>   $$
>   H(1, 0, \dots, 0) = 1 \cdot \log_2 1 = 0
>   $$
>
> > Why no distribution exceeds $\log_2 n$: $\log_2$ is concave (Jensen), so
> >
> > $$
> > \sum_{i=1}^{n} p_i \log_2 \frac{1}{p_i} \le \log_2 \sum_{i=1}^{n} p_i \cdot \frac{1}{p_i} = \log_2 n
> > $$

## 4. Set Cover

- **Set cover**: the fewest of the sets $S_1, \dots, S_r$ whose union is $B$, $n = \lvert B \rvert$.
  - $k^*$: the optimum, $k_g$: greedy's number of sets, $n_t$: the number of elements uncovered after $t$ rounds
  - **greedy**: pick the set with the most **uncovered** elements, until $B$ is covered → **not optimal**

### 4.1 Proofs

- **Greedy takes at most $\boldsymbol{\lceil k^* \ln n \rceil}$ sets**, $n \ge 2$. $U_t$: the elements uncovered after $t$ rounds, $n_t = \lvert U_t \rvert$, $C^*$: an optimal cover.

  1. one round:

     $$
     \begin{aligned}
     & \sum_{S \in C^*} \lvert S \cap U_t \rvert \ge n_t && (C^* \text{ covers } U_t)\\
     \implies\ & \exists\, S \in C^*: \lvert S \cap U_t \rvert \ge \frac{n_t}{k^*} && (\max \ge \text{average})\\
     \implies\ & n_{t+1} \le n_t \Big(1 - \frac{1}{k^*}\Big) && (\text{greedy's pick has the most uncovered})
     \end{aligned}
     $$

     <img src="assets/g92p-average.svg" alt="3 optimal sets hold 3, 2 and 1 of the 6 uncovered elements: one holds at least 6/3 = 2" />

  2. $t$ rounds from $n_0 = n$:

     $$
     n_t \le n \Big(1 - \frac{1}{k^*}\Big)^t < n e^{-t/k^*} \qquad (1 - x < e^{-x} \text{ for } x \ne 0)
     $$

  3. the last round:

     $$
     t = \lceil k^* \ln n \rceil \implies n_t < n e^{-\ln n} = 1 \implies n_t = 0 \implies k_g \le t
     $$

- **Ratio $\boldsymbol{\ln n + 1}$**:

  $$
  \frac{k_g}{k^*} \le \frac{\lceil k^* \ln n \rceil}{k^*} < \ln n + \frac{1}{k^*} \le \ln n + 1
  $$

  - the proof only uses that an optimal cover exists: greedy needs no $k^*$

### 4.2 Code

```python
def greedy_set_cover(B, S):             # S = [S_1, ..., S_r], sets whose union is B
    uncovered = set(B)
    picked = []                         # indices of the chosen sets, from 0

    while uncovered:                    # <= min(n, r) rounds
        best = 0                        # the set with the most uncovered elements
        for i in range(len(S)):
            if len(S[i] & uncovered) > len(S[best] & uncovered):
                best = i
        picked.append(best)
        uncovered = uncovered - S[best]
    return picked
```

- each round takes a new set and covers $\ge 1$ new element, and scans every $S_i$:

  $$
  \text{time} = \min(n, r) \cdot O\Big(\sum_{i=1}^{r} \lvert S_i \rvert\Big)
  $$

### 4.3 True or False

> [!NOTE]
>
> **Q. Greedy set cover. True or false?** *(slides, Berkeley CS170, DPV 5.33)*
>
> **(a) Greedy returns a smallest cover.**
>
> ❌: $S_1 = \{1, 2, 3\}$, $S_2 = \{4, 5, 6\}$, $S_3 = \{2, 3, 4, 5\}$: greedy takes $S_3$ for its 4 new elements, then needs both $S_1$ and $S_2$: 3 sets against 2.
>
> <img src="assets/g92q-cov-a.svg" alt="Elements 1 to 6 with S1 = {1, 2, 3}, S2 = {4, 5, 6} and S3 = {2, 3, 4, 5}" />
>
> **(b) Greedy's first set is in some smallest cover.**
>
> ❌: the instance of (a): the only cover with 2 sets is $S_1, S_2$, without greedy's $S_3$.
>
> **(c) Each round covers at least $\boldsymbol{\frac{n_t}{k^*}}$ new elements.**
>
> ✅: the $k^*$ optimal sets cover the $n_t$ elements left → one of them holds at least $\frac{n_t}{k^*}$ of them → greedy's pick holds at least as many.
>
> **(d) Alice takes the sets by size, largest first, until $\boldsymbol{B}$ is covered: also at most $\boldsymbol{\lceil k^* \ln n \rceil}$ sets.**
>
> ❌: size also counts elements that are covered already. $A_i = \{1, \dots, 6, 6 + i\}$ for $1 \le i \le 6$, and $C = \{7, \dots, 12\}$: $k^* = 2$ with $A_1, C$, but Alice takes the 6 sets $A_1, \dots, A_6$:
>
> $$
> 6 > \lceil k^* \ln n \rceil = \lceil 2 \ln 12 \rceil = 5
> $$
>
> <img src="assets/g92q-cov-d.svg" alt="12 elements in 2 rows: A1 is the top row with element 7, C is the bottom row" />
>
> **(e) Greedy must know $\boldsymbol{k^*}$ to reach $\boldsymbol{\lceil k^* \ln n \rceil}$.**
>
> ❌: the algorithm never uses $k^*$. Only the proof does.
>
> **(f) For $\boldsymbol{n = 2^j}$, some instance has $\boldsymbol{k^* = 2}$ and lets greedy take $\boldsymbol{\log_2 n}$ sets.**
>
> ✅: $n = 8$: 2 rows $T_0, T_1$, and blocks of 4, 2, 2 elements, half of each block in each row. In every round the next block has at least as many new elements as a row, so greedy may take the 3 blocks.
>
> <img src="assets/g92q-cov-f.svg" alt="8 elements in 2 rows T0, T1 and in blocks of 4, 2, 2 elements" />

> [!NOTE]
>
> **Q. Reading a greedy run. True or false?** *(Berkeley CS170)*
>
> **(a) 9 elements, $\boldsymbol{k^* = 3}$: greedy takes at most 5 sets.**
>
> ✅: a round covers at least $\lceil \frac{n_t}{3} \rceil$ of the $n_t$ elements left, so at worst
>
> $$
> 9 \to 6 \to 4 \to 2 \to 1 \to 0
> $$
>
> **(b) Some instance with 9 elements and $\boldsymbol{k^* = 3}$ makes greedy take 5 sets.**
>
> ✅: the rows $\{1, 2, 3\}, \{4, 5, 6\}, \{7, 8, 9\}$ with $\{1, 4, 7\}$ and $\{5, 8\}$. With ties broken badly greedy takes $\{1, 4, 7\}$, $\{1, 2, 3\}$, $\{5, 8\}$, $\{4, 5, 6\}$, $\{7, 8, 9\}$.
>
> <img src="assets/g92q-run-b.svg" alt="A 3 by 3 grid of the elements 1 to 9: the 3 rows, the column {1, 4, 7} and the set {5, 8}" />
>
> **(c) 1000 elements, greedy's first set has 200: $\boldsymbol{k^* \ge 5}$.**
>
> ✅: greedy's first set is a largest one → every set has at most 200 elements → 1000 elements need at least 5 sets.
>
> **(d) Its second set has size 100 and covers 10 new elements: $\boldsymbol{k^* \ge 80}$.**
>
> ✅: 800 elements are left, and no set holds more than 10 of them, or greedy would take it:
>
> $$
> k^* \ge \frac{800}{10} = 80
> $$
>
> **(e) If greedy takes 2 sets, 2 is optimal.**
>
> ✅: 1 set is enough only if some set is $B$ itself, and greedy would take that set first and stop.
>
> **(f) If $\boldsymbol{k^* = 2}$, greedy takes at most 2 sets.**
>
> ❌: $S_1 = \{1, 2, 3\}$, $S_2 = \{4, 5, 6\}$, $S_3 = \{2, 3, 4, 5\}$: $k^* = 2$, and greedy takes 3.
>
> <img src="assets/g92q-cov-a.svg" alt="Elements 1 to 6 with S1 = {1, 2, 3}, S2 = {4, 5, 6} and S3 = {2, 3, 4, 5}" />

### 4.4 Short Answers

> [!NOTE]
>
> **Q. Example of assigning schools to towns: each school can serve students of towns within a 30km range. What is the smallest number of schools required and where?**
>
> <img src="assets/g92-towns.svg" alt="Eleven towns a to k, an edge between two towns within 30 km" />
>
> **Towns are linked when within 30 km. $\boldsymbol{S_x}$: $\boldsymbol{x}$ and the towns linked to it, e.g. $\boldsymbol{S_a = \{a, d, b, e, h, i, k\}}$.** *(slide question)*
>
> **3**, e.g. at $b, e, i$:
>
> $$
> S_b = \{a, b, c, d\} \qquad S_e = \{a, e, f, g\} \qquad S_i = \{a, h, i, j, k\}
> $$
>
> - $k^* \le 3$: these 3 sets cover all 11 towns
> - $k^* \ge 3$: no $S_x$ holds 2 of $c, f, j$:
>
> $$
> \begin{aligned}
> & c \in S_b, S_c, S_d \text{ only}\\
> & f \in S_e, S_f, S_g \text{ only}\\
> & j \in S_h, S_i, S_j, S_k \text{ only}
> \end{aligned}
> $$
>
> Greedy, **4**:
>
> | Pick, new | Uncovered after |
> |---|---|
> | $S_a$, +7 | $c, f, g, j$ |
> | $S_e$, $S_f$ or $S_g$, +2 | $c, j$ |
> | $S_b$, $S_c$ or $S_d$, +1 | $j$ |
> | $S_h$, $S_i$, $S_j$ or $S_k$, +1 | $\emptyset$ |
