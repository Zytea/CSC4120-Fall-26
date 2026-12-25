# Exercises: True or False and Short Answers, Weeks 9 to 13

The questions of the lecture notes without their answers. The verdicts are in the last section, the reasons, figures and worked answers in the notes under the same headings.

## Lec 9.1: Minimum Spanning Trees

### 1. Greedy Algorithms

> [!NOTE]
>
> **Q. Making change. Pay the amount $\boldsymbol{A}$ with the fewest coins. Greedy: hand over the largest coin that is not more than what is still owed, and repeat. True or false?** *(pre-lecture, CLRS coin changing)*
>
> **(a) Coins 1, 3, 4: greedy pays $\boldsymbol{A = 6}$ with the fewest coins.**
>
> **(b) With a coin 1, greedy always pays $\boldsymbol{A}$ exactly.**
>
> **(c) Coins $\boldsymbol{1, c, c^2, \dots, c^k}$, $\boldsymbol{c \ge 2}$: greedy is optimal for every $\boldsymbol{A}$.**
>
> **(d) Alice, for any coins: try each coin as the first one, then greedy, and keep the best. The fewest coins.**
>
> **(e) For any coins $\boldsymbol{c_1, \dots, c_k}$, dynamic programming finds the fewest coins in $\boldsymbol{O(Ak)}$.**

### 2. Spanning Trees, Cuts and Cycles

> [!NOTE]
>
> **Q. Cycles and edge counts. $\boldsymbol{G}$ connected, no weights. True or false?** *(DPV 5.3, 5.4)*
>
> **(a) Some edge can be removed with $\boldsymbol{G}$ still connected $\boldsymbol{\iff}$ $\boldsymbol{G}$ has a cycle.**
>
> **(b) $\boldsymbol{G}$ has a cycle $\boldsymbol{\iff}$ $\boldsymbol{m \ge n}$.**
>
> **(c) So (a) is decided in $\boldsymbol{O(n)}$, without reading all of $\boldsymbol{E}$.**
>
> **(d) A graph with $\boldsymbol{n}$ nodes and $\boldsymbol{k}$ components has $\boldsymbol{\ge n - k}$ edges.**
>
> **(e) A graph with $\boldsymbol{n}$ nodes and $\boldsymbol{n - k}$ edges has exactly $\boldsymbol{k}$ components.**

> [!NOTE]
>
> **Q. Lightest and heaviest edges. Weights may repeat unless stated. True or false?** *(DPV 5.9)*
>
> **(a) A lightest edge of $\boldsymbol{G}$ is in some MST.**
>
> **(b) If the lightest edge $\boldsymbol{e}$ of $\boldsymbol{G}$ is unique, it is in every MST.**
>
> **(c) If $\boldsymbol{m > n - 1}$ and the heaviest edge of $\boldsymbol{G}$ is unique, it is in no MST.**
>
> **(d) For each node $\boldsymbol{v}$, a lightest edge at $\boldsymbol{v}$ is in some MST.**
>
> **(e) Distinct weights: the edges of (d), one per node, form the MST.**
>
> **(f) Distinct weights. Carol: add the edges of (d), merge each connected piece into one node, and repeat. This ends with the MST.**

> [!NOTE]
>
> **Q. Cut and cycle, both directions. Weights may repeat unless stated. True or false?** *(DPV 5.9, MIT 6.046, Stanford online, Berkeley CS170)*
>
> **(a) If $\boldsymbol{e}$ is the unique heaviest edge on some cycle, $\boldsymbol{e}$ is in no MST.**
>
> **(b) If $\boldsymbol{e}$ is in no MST, $\boldsymbol{e}$ is the unique heaviest edge on some cycle.**
>
> **(c) If $\boldsymbol{e}$ is the unique lightest edge on some cycle, $\boldsymbol{e}$ is in every MST.**
>
> **(d) If $\boldsymbol{e}$ is in some MST $\boldsymbol{T}$, $\boldsymbol{e}$ is a lightest edge across some cut.**
>
> **(e) Distinct weights: if $\boldsymbol{e}$ is not the lightest edge across a cut it crosses, $\boldsymbol{e}$ is in no MST.**
>
> **(f) $\boldsymbol{G}$ connected with exactly $\boldsymbol{n}$ edges: an MST can be found in $\boldsymbol{O(n)}$.**

> [!NOTE]
>
> **Q. Is $\boldsymbol{e = \{u, v\}}$ in some MST, in every MST. Weights may repeat. True or false?**
>
> **(a) If some path from $\boldsymbol{u}$ to $\boldsymbol{v}$ has only edges lighter than $\boldsymbol{e}$, then $\boldsymbol{e}$ is in no MST.**
>
> **(b) If no such path exists, $\boldsymbol{e}$ is in some MST.**
>
> **(c) Alice: run Kruskal once. $\boldsymbol{e}$ is in some MST $\boldsymbol{\iff}$ the output holds $\boldsymbol{e}$.**
>
> **(d) Bob: BFS from $\boldsymbol{u}$ along the edges lighter than $\boldsymbol{e}$. $\boldsymbol{e}$ is in some MST $\boldsymbol{\iff}$ $\boldsymbol{v}$ is not reached.**
>
> **(e) Carol: $\boldsymbol{e}$ is in every MST $\boldsymbol{\iff}$ $\boldsymbol{G - e}$ is disconnected.**
>
> **(f) $\boldsymbol{e}$ is in every MST $\boldsymbol{\iff}$ every other path from $\boldsymbol{u}$ to $\boldsymbol{v}$ has an edge heavier than $\boldsymbol{e}$.**

> [!NOTE]
>
> **Q. Unique MST. $\boldsymbol{T}$: an MST of $\boldsymbol{G}$. True or false?** *(Berkeley CS170, CLRS 23.1-6)*
>
> **(a) The MST is unique $\boldsymbol{\iff}$ the weights are distinct.**
>
> **(b) If every cut has a unique lightest edge across it, the MST is unique.**
>
> **(c) If the MST is unique, every cut has a unique lightest edge across it.**
>
> **(d) $\boldsymbol{T}$ is the only MST $\boldsymbol{\iff}$ each $\boldsymbol{e \notin T}$ is heavier than all other edges on the cycle of $\boldsymbol{T + e}$.**
>
> **(e) Bob tests (d) with one DFS in $\boldsymbol{T}$ per $\boldsymbol{e \notin T}$: $\boldsymbol{O(mn)}$.**

> [!NOTE]
>
> **Q. $\boldsymbol{e = \{u, v\}}$ is an edge of $\boldsymbol{G}$, of weight $\boldsymbol{w_e}$. Weights may repeat.**
>
> **(a) Give an algorithm that decides whether $\boldsymbol{e}$ is in some MST of $\boldsymbol{G}$ without sorting the edges.**
>
> **(b) Explain why it is correct.**
>
> **(c) What is its running time?**

### 3. Changing the Weights or the Graph

> [!NOTE]
>
> **Q. New weights $\boldsymbol{w'}$. $\boldsymbol{T}$: an MST for $\boldsymbol{w}$. True or false?** *(DPV 5.5, 5.7, Berkeley CS170, MIT 6.046)*
>
> **(a) $\boldsymbol{w' = w + 1}$: $\boldsymbol{T}$ is still an MST.**
>
> **(b) $\boldsymbol{w' = w + 1}$: a shortest $\boldsymbol{s}$–$\boldsymbol{t}$ path is still shortest.**
>
> **(c) $\boldsymbol{w' = w^2}$, all $\boldsymbol{w > 0}$: $\boldsymbol{T}$ is still an MST.**
>
> **(d) $\boldsymbol{w' = w^2}$, weights of both signs: $\boldsymbol{T}$ is still an MST.**
>
> **(e) $\boldsymbol{w' = 2^w}$, weights of both signs: $\boldsymbol{T}$ is still an MST.**
>
> **(f) $\boldsymbol{w' = -w}$: $\boldsymbol{T}$ is a maximum spanning tree for $\boldsymbol{w'}$.**

> [!NOTE]
>
> **Q. One weight changes. $\boldsymbol{T}$: an MST. One edge $\boldsymbol{e = \{u, v\}}$ gets a new weight, all others stay. True or false?** *(DPV 5.22)*
>
> **(a) $\boldsymbol{e \in T}$ gets lighter: $\boldsymbol{T}$ stays an MST.**
>
> **(b) $\boldsymbol{e \notin T}$ gets lighter: $\boldsymbol{T}$ stays an MST.**
>
> **(c) The fix of (b) costs $\boldsymbol{O(n)}$.**
>
> **(d) $\boldsymbol{e \in T}$ gets heavier. Alice: replace $\boldsymbol{e}$ by the lightest edge outside $\boldsymbol{T}$ at $\boldsymbol{u}$ or at $\boldsymbol{v}$. An MST.**
>
> **(e) The fix of (d) costs $\boldsymbol{O(n + m)}$.**
>
> **(f) $\boldsymbol{e \notin T}$ gets heavier: $\boldsymbol{T}$ stays an MST.**

> [!NOTE]
>
> **Q. Subgraphs and new nodes. Distinct weights, $\boldsymbol{T}$: the MST of $\boldsymbol{G}$. True or false?** *(DPV 5.10, Stanford online, CLRS 23.2-7, 23.2-8)*
>
> **(a) $\boldsymbol{H}$: a connected subgraph of $\boldsymbol{G}$. The edges of $\boldsymbol{T}$ inside $\boldsymbol{H}$ form a spanning tree of $\boldsymbol{H}$.**
>
> **(b) They all lie in the MST of $\boldsymbol{H}$.**
>
> **(c) Alice: split $\boldsymbol{V}$ into halves $\boldsymbol{V_1}$, $\boldsymbol{V_2}$, take the MST of each half, and join them by the lightest edge across $\boldsymbol{(V_1, V_2)}$. This returns the MST.**
>
> **(d) A node $\boldsymbol{v}$ is added with its edges. The new MST lies in $\boldsymbol{T}$ + the edges at $\boldsymbol{v}$.**
>
> **(e) So the new MST is $\boldsymbol{T}$ + the lightest edge at $\boldsymbol{v}$.**
>
> **(f) The new MST can be found in $\boldsymbol{O(n \log n)}$.**

> [!NOTE]
>
> **Q. $\boldsymbol{T}$ is an MST of $\boldsymbol{G}$, given as adjacency lists. The weight of an edge $\boldsymbol{e = \{u, v\} \notin T}$ drops to $\boldsymbol{w_e}$.**
>
> **(a) Give an algorithm that updates $\boldsymbol{T}$ to an MST for the new weights.**
>
> **(b) Explain why the result is an MST.**
>
> **(c) What is its running time?**

### 4. Related Trees

> [!NOTE]
>
> **Q. MST and shortest paths. Positive weights. SPT: a shortest-path tree from a start node. True or false?** *(HW8, DPV 5.8, 5.9, Berkeley CS170)*
>
> **(a) The SPT that Dijkstra computes is an MST.**
>
> **(b) The shortest path between 2 nodes is part of some MST.**
>
> **(c) Distinct weights. Bob: an SPT from $\boldsymbol{s}$ and the MST can share no edge.**
>
> **(d) If some $\boldsymbol{s}$–$\boldsymbol{t}$ path has all its edges lighter than $\boldsymbol{r}$, so has the $\boldsymbol{s}$–$\boldsymbol{t}$ path in every MST $\boldsymbol{T}$.**
>
> **(e) So among all $\boldsymbol{s}$–$\boldsymbol{t}$ paths, the path in $\boldsymbol{T}$ has the lightest possible heaviest edge.**

> [!NOTE]
>
> **Q. Bottleneck spanning tree. A *bottleneck spanning tree* is a spanning tree whose heaviest edge is as light as possible, and $\boldsymbol{b^*}$ is the weight of that edge. True or false?** *(Stanford online, CLRS 23-3)*
>
> **(a) Every MST is a bottleneck spanning tree.**
>
> **(b) Every bottleneck spanning tree is an MST.**
>
> **(c) Alice: $\boldsymbol{b^*}$ is the heaviest of the $\boldsymbol{n - 1}$ lightest edges.**
>
> **(d) $\boldsymbol{b^*}$ = the least $\boldsymbol{b}$ such that the edges of weight $\boldsymbol{\le b}$ connect $\boldsymbol{G}$.**
>
> **(e) Bob: binary search for $\boldsymbol{b}$ in the sorted weights, one BFS per test: $\boldsymbol{O(m \log n)}$.**

> [!NOTE]
>
> **Q. Given leaves. $\boldsymbol{U \subset V}$. Wanted: a lightest spanning tree in which every node of $\boldsymbol{U}$ is a leaf. Other nodes may be leaves too. True or false?** *(DPV 5.23)*
>
> **(a) The answer is always an MST of $\boldsymbol{G}$.**
>
> **(b) Alice: compute an MST, and report "none" if a node of $\boldsymbol{U}$ is not a leaf in it. Correct.**
>
> **(c) Removing $\boldsymbol{U}$ from a valid tree leaves a spanning tree of $\boldsymbol{G - U}$.**
>
> **(d) Bob: an MST of $\boldsymbol{G - U}$, then each $\boldsymbol{u \in U}$ joined by its lightest edge to $\boldsymbol{V \setminus U}$. Correct.**
>
> **(e) Bob's method runs in $\boldsymbol{O(m \log n)}$.**

### 5. Kruskal's Algorithm

> [!NOTE]
>
> **Q. Other orders. Weights may repeat. True or false?** *(pre-lecture, DPV 5.7, MIT 6.046, Stanford online)*
>
> **(a) Take the edges in any order and add each one that closes no cycle: a spanning tree.**
>
> **(b) That spanning tree is an MST.**
>
> **(c) Heaviest first, add each edge that closes no cycle: a maximum spanning tree.**
>
> **(d) Any order: add each edge, and when a cycle appears take out its heaviest edge. The edges left form an MST.**

> [!NOTE]
>
> **Q. Kruskal's cost. Union by rank. True or false?** *(slides)*
>
> **(a) All the calls of `find` and `union` cost $\boldsymbol{O(m \log n)}$ in total.**
>
> **(b) Kruskal may stop once it has added $\boldsymbol{n - 1}$ edges.**
>
> **(c) With path compression Kruskal runs in $\boldsymbol{O(m \log^* n)}$.**
>
> **(d) Edges given sorted, with path compression: $\boldsymbol{O(m \log^* n)}$.**
>
> **(e) Integer weights in $\boldsymbol{\{1, \dots, m\}}$, with path compression: $\boldsymbol{O(m \log^* n)}$.**
>
> **(f) Testing "closes a cycle" by a DFS in $\boldsymbol{X}$ instead of union-find keeps $\boldsymbol{O(m \log n)}$.**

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
> **(b) Prove that this algorithm is correct.**
>
> **(c) On each iteration, the algorithm must check whether there is a cycle containing a specific edge $\boldsymbol{e}$. Give a linear-time algorithm for this task, and justify its correctness.**
>
> **(d) What is the overall time taken by this algorithm, in terms of $\boldsymbol{\lvert E \rvert}$? Explain your answer.**

### 6. Union-Find

> [!NOTE]
>
> **Q. Ranks. Union by rank, $\boldsymbol{n}$ elements. True or false?** *(slides, pre-lecture)*
>
> **(a) A root of rank $\boldsymbol{k}$ has exactly $\boldsymbol{2^k}$ nodes.**
>
> **(b) With $\boldsymbol{n = 10^6}$ elements no rank exceeds 19.**
>
> **(c) So no call of `find` follows more than 19 parent pointers.**
>
> **(d) Alice makes the root of higher rank the child of the other: `find` stays $\boldsymbol{O(\log n)}$.**
>
> **(e) Bob makes the root of the tree with fewer nodes the child of the other: every depth is $\boldsymbol{\le \log_2 n}$.**
>
> **(f) Path compression lowers the ranks on the path.**

> [!NOTE]
>
> **Q. Costs. Union by rank, $\boldsymbol{n}$ elements. True or false?** *(DPV 5.12, Berkeley CS170, MIT 6.046)*
>
> **(a) Without path compression some call of `find` costs $\boldsymbol{\Theta(\log n)}$.**
>
> **(b) Without path compression some sequence of $\boldsymbol{q \ge 2n}$ operations costs $\boldsymbol{\Omega(q \log n)}$.**
>
> **(c) With path compression every single call of `find` costs $\boldsymbol{O(\log^* n)}$.**
>
> **(d) With path compression, $\boldsymbol{q}$ operations cost $\boldsymbol{O(n + q \log^* n)}$ in total.**

> [!NOTE]
>
> **Q. Give the state of the disjoint-sets data structure after the following sequence of operations, starting from singleton sets $\boldsymbol{\{1\}, \dots, \{8\}}$. Use path compression. In case of ties, always make the lower numbered root point to the higher numbered one.**
>
> **`union(1, 2)`, `union(3, 4)`, `union(5, 6)`, `union(7, 8)`, `union(1, 4)`, `union(6, 7)`, `union(4, 5)`, `find(1)`** *(HW8, DPV 5.11)*

> [!NOTE]
>
> **Q. For a set of variables $\boldsymbol{x_1, \dots, x_n}$, you are given some equality constraints, of the form "$\boldsymbol{x_i = x_j}$" and some disequality constraints, of the form "$\boldsymbol{x_i \ne x_j}$". Is it possible to satisfy all of them? Give an efficient algorithm that takes as input $\boldsymbol{m}$ constraints over $\boldsymbol{n}$ variables and decides whether the constraints can be satisfied.** *(DPV 5.25)*

### 7. Prim's Algorithm

> [!NOTE]
>
> **Q. Prim against Dijkstra and Kruskal. True or false?** *(DPV 5.9)*
>
> **(a) Prim works with negative weights.**
>
> **(b) Prim from $\boldsymbol{s}$ returns an SPT from $\boldsymbol{s}$.**
>
> **(c) Prim's edges always form one tree, Kruskal's may form several.**
>
> **(d) Prim adds its edges in nondecreasing weight.**
>
> **(e) Dense graph, $\boldsymbol{m = \Theta(n^2)}$: the array beats the binary heap.**

## Lec 9.2: Huffman Coding and Set Cover

### 1. Prefix-Free Codes

> [!NOTE]
>
> **Q. Codes and trees. A code gives each symbol a binary codeword. Its tree: left 0, right 1. True or false?** *(DPV 5.15, 5.28)*
>
> **(a) A code that decodes every string in one way only is prefix-free.**
>
> **(b) Prefix-free $\boldsymbol{\iff}$ every codeword sits at a leaf of the code tree.**
>
> **(c) Huffman can output the code $\boldsymbol{\{0, 10, 11\}}$.**
>
> **(d) Huffman can output the code $\boldsymbol{\{0, 1, 00\}}$.**
>
> **(e) Huffman can output the code $\boldsymbol{\{10, 01, 00\}}$.**
>
> **(f) Every prefix-free code with a full tree is Huffman's output for some frequencies.**

> [!NOTE]
>
> **Q. Costs by hand. True or false?** *(slide question, pre-lecture, DPV 5.13)*
>
> **(a) A 8, B 4, C 2, D 2: the code A 0, B 10, C 110, D 111 costs 28 bits, 4 fewer than 2 bits each.**
>
> **(b) A 1, B 2, C 3, D 4: the lowest cost is 19.**
>
> **(c) A 70, B 3, C 20, D 37 million: Huffman saves 18% of the 2 bits per symbol.**
>
> **(d) A 31%, C 20%, G 9%, T 40%: T gets 1 bit, and the average is 1.89 bits per symbol.**
>
> **(e) The cost is the sum of $\boldsymbol{f(v)}$ over all nodes but the root.**
>
> **(f) The cost is the sum of $\boldsymbol{f(v)}$ over all nodes.**

### 2. Huffman's Algorithm

> [!NOTE]
>
> **Q. Who gets 1 bit. Huffman on $\boldsymbol{n \ge 3}$ symbols, $\boldsymbol{p_x}$: the fraction of the string that is $\boldsymbol{x}$. True or false?** *(Berkeley CS170, Stanford online, DPV 5.16)*
>
> **(a) Distinct frequencies: the most frequent symbol is at least as shallow as every other symbol.**
>
> **(b) A symbol with $\boldsymbol{p_x \ge \frac12}$ gets 1 bit.**
>
> **(c) If the most frequent symbol has $\boldsymbol{p_x < \frac12}$, every codeword has $\boldsymbol{\ge 2}$ bits.**
>
> **(d) If every $\boldsymbol{p_x < \frac13}$, every codeword has $\boldsymbol{\ge 2}$ bits.**
>
> **(e) A symbol with $\boldsymbol{p_x > \frac25}$ gets 1 bit.**
>
> **(f) If some $\boldsymbol{p_x > \frac25}$, some codeword has 1 bit.**

> [!NOTE]
>
> **Q. Ties and optimal trees. True or false?**
>
> **(a) Every way to break Huffman's ties gives the same cost.**
>
> **(b) Distinct frequencies: every way to break the ties gives the same codeword lengths.**
>
> **(c) In a Huffman tree the 2 least frequent symbols are siblings.**
>
> **(d) In every optimal tree the 2 least frequent symbols are siblings.**
>
> **(e) Every frequency $\boldsymbol{\times 3}$: Huffman builds the same tree.**
>
> **(f) Every frequency $\boldsymbol{+ 2}$: Huffman gives the same lengths.**

> [!NOTE]
>
> **Q. Longest and shortest codewords. True or false?** *(DPV 5.17, CLRS 16.3-8)*
>
> **(a) No codeword has more than $\boldsymbol{n - 1}$ bits.**
>
> **(b) Frequencies $\boldsymbol{1, 2, 4, \dots, 2^{n-1}}$ reach $\boldsymbol{n - 1}$ bits.**
>
> **(c) So writing all the codewords can cost $\boldsymbol{\Theta(n^2)}$.**
>
> **(d) $\boldsymbol{n = 2^k}$ equally frequent symbols: every codeword has $\boldsymbol{k}$ bits.**
>
> **(e) $\boldsymbol{n = 2^k}$ symbols, the largest frequency less than twice the smallest: every codeword still has $\boldsymbol{k}$ bits.**
>
> **(f) Huffman never uses more bits than the code with $\boldsymbol{\lceil \log_2 n \rceil}$ bits for every symbol.**

> [!NOTE]
>
> **Q. Other ways to build the tree. True or false?** *(DPV 5.30)*
>
> **(a) With a min-heap, building the tree costs $\boldsymbol{O(n \log n)}$.**
>
> **(b) The merge sums come out in nondecreasing order.**
>
> **(c) Alice, frequencies given sorted: put each sum at the back of a queue, and merge the 2 smallest of the 2 fronts of the list and of the queue. Huffman's tree, in $\boldsymbol{O(n)}$.**
>
> **(d) Bob, frequencies given sorted: merge the first 2 of the list and put the sum back at its front. Optimal.**
>
> **(e) Carol builds the tree top down: split the sorted symbols into 2 parts of totals as equal as possible, and recurse on each part. Optimal.**
>
> **(f) Dan: a bit of symbol $\boldsymbol{i}$'s codeword costs $\boldsymbol{c_i}$. Huffman on the weights $\boldsymbol{f_i c_i}$ gives the lowest total cost $\boldsymbol{\sum_{i=1}^{n} f_i c_i \ell_i}$.**

> [!NOTE]
>
> **Q. Three digits. Codewords over $\boldsymbol{\{0, 1, 2\}}$: a node of the code tree has up to 3 children. True or false?** *(DPV 5.29, CLRS 16.3-7)*
>
> **(a) A merge of 3 trees lowers the number of trees by 2.**
>
> **(b) So with $\boldsymbol{n}$ even, merging 3 each time ends with a merge of 2 trees.**
>
> **(c) Alice: merge the 3 smallest each time, and the last merge takes what is left. Optimal.**
>
> **(d) Bob: if $\boldsymbol{n}$ is even, first add a symbol of frequency 0. Then merge the 3 smallest each time. Optimal.**
>
> **(e) Bob's algorithm runs in $\boldsymbol{O(n \log n)}$.**

> [!NOTE]
>
> **Q. Suppose the symbols a, b, c, d, e occur with frequencies $\boldsymbol{\frac12, \frac14, \frac18, \frac{1}{16}, \frac{1}{16}}$, respectively.** *(HW8, DPV 5.14)*
>
> **(a) What is the Huffman encoding of the alphabet?**
>
> **(b) If this encoding is applied to a file consisting of 1,000,000 characters with the given frequencies, what is the length of the encoded file in bits?**

> [!NOTE]
>
> **Q. The frequencies are given sorted, $\boldsymbol{f_1 \le f_2 \le \dots \le f_n}$.**
>
> **(a) Give an algorithm that returns Huffman's cost in $\boldsymbol{O(n)}$.**
>
> **(b) Explain why this `extract_min` returns the smallest node.**
>
> **(c) What is its running time?**

### 3. Entropy

> [!NOTE]
>
> **Q. Entropy. A string of $\boldsymbol{m}$ symbols, symbol $\boldsymbol{i}$ occurring $\boldsymbol{m p_i}$ times. A code spends $\boldsymbol{\sum_{i=1}^{n} p_i \ell_i}$ bits per symbol. True or false?** *(slides, HW8, DPV 5.19)*
>
> **(a) $\boldsymbol{H(p) \le \log_2 n}$, with equality for every $\boldsymbol{p_i = \frac{1}{n}}$.**
>
> **(b) Every prefix-free code spends $\boldsymbol{\ge H(p)}$ bits per symbol.**
>
> **(c) If every $\boldsymbol{p_i}$ is a power of $\boldsymbol{\frac12}$, Huffman spends exactly $\boldsymbol{H(p)}$.**
>
> **(d) Huffman gives symbol $\boldsymbol{i}$ at least $\boldsymbol{\log_2 \frac{1}{p_i}}$ bits.**
>
> **(e) $\boldsymbol{p = (0.9, 0.1)}$, $\boldsymbol{H(p) \approx 0.469}$: no prefix-free code spends less than 1 bit per symbol.**
>
> **(f) With blocks long enough, a code spends less than $\boldsymbol{H(p)}$ bits per symbol.**

> [!NOTE]
>
> **Q. Two symbols $\boldsymbol{A, B}$ with $\boldsymbol{p_A = 0.9}$, $\boldsymbol{p_B = 0.1}$. Its entropy is $\boldsymbol{H \approx 0.469}$ bits/symbol. Huffman code achieves 1 bit/symbol. How to create $\boldsymbol{< 1}$ bit/symbol?** *(slide question)*

> [!NOTE]
>
> **Q. Consider a distribution over $\boldsymbol{n}$ possible outcomes, with probabilities $\boldsymbol{p_1, p_2, \dots, p_n}$.** *(HW8, DPV 5.19)*
>
> **(a) Just for this part of the problem, assume that each $\boldsymbol{p_i}$ is a power of 2 (that is, of the form $\boldsymbol{\frac{1}{2^k}}$). Suppose a long sequence of $\boldsymbol{m}$ samples is drawn from the distribution and that for all $\boldsymbol{1 \le i \le n}$, the $\boldsymbol{i}$-th outcome occurs exactly $\boldsymbol{mp_i}$ times in the sequence. Show that if Huffman encoding is applied to this sequence, the resulting encoding will have length $\boldsymbol{\sum_{i=1}^{n} mp_i \log(\frac{1}{p_i})}$**
>
> **(b) Now consider arbitrary distributions – that is, the probabilities $\boldsymbol{p_i}$ are not restricted to powers of 2. The most commonly used measure of the *amount of randomness* in the distribution is the *entropy* $\boldsymbol{\sum_{i=1}^{n} p_i \log(\frac{1}{p_i})}$. For what distribution (over $\boldsymbol{n}$ outcomes) is the entropy the largest possible? The smallest possible?**

### 4. Set Cover

> [!NOTE]
>
> **Q. Greedy set cover. True or false?** *(slides, Berkeley CS170, DPV 5.33)*
>
> **(a) Greedy returns a smallest cover.**
>
> **(b) Greedy's first set is in some smallest cover.**
>
> **(c) Each round covers at least $\boldsymbol{\frac{n_t}{k^*}}$ new elements.**
>
> **(d) Alice takes the sets by size, largest first, until $\boldsymbol{B}$ is covered: also at most $\boldsymbol{\lceil k^* \ln n \rceil}$ sets.**
>
> **(e) Greedy must know $\boldsymbol{k^*}$ to reach $\boldsymbol{\lceil k^* \ln n \rceil}$.**
>
> **(f) For $\boldsymbol{n = 2^j}$, some instance has $\boldsymbol{k^* = 2}$ and lets greedy take $\boldsymbol{\log_2 n}$ sets.**

> [!NOTE]
>
> **Q. Reading a greedy run. True or false?** *(Berkeley CS170)*
>
> **(a) 9 elements, $\boldsymbol{k^* = 3}$: greedy takes at most 5 sets.**
>
> **(b) Some instance with 9 elements and $\boldsymbol{k^* = 3}$ makes greedy take 5 sets.**
>
> **(c) 1000 elements, greedy's first set has 200: $\boldsymbol{k^* \ge 5}$.**
>
> **(d) Its second set has size 100 and covers 10 new elements: $\boldsymbol{k^* \ge 80}$.**
>
> **(e) If greedy takes 2 sets, 2 is optimal.**
>
> **(f) If $\boldsymbol{k^* = 2}$, greedy takes at most 2 sets.**

> [!NOTE]
>
> **Q. Example of assigning schools to towns: each school can serve students of towns within a 30km range. What is the smallest number of schools required and where?**
>
> <img src="../lec/assets/g92-towns.svg" alt="Eleven towns a to k, an edge between two towns within 30 km" />
>
> **Towns are linked when within 30 km. $\boldsymbol{S_x}$: $\boldsymbol{x}$ and the towns linked to it, e.g. $\boldsymbol{S_a = \{a, d, b, e, h, i, k\}}$.** *(slide question)*

## Lec 10: Dynamic Programming

### 1. Memoization

> [!NOTE]
>
> **Q. Memoization. True or false?** *(slides, MIT 6.006, Berkeley CS170)*
>
> **(a) The naive recursion for $\boldsymbol{F_n}$ takes time exponential in $\boldsymbol{n}$.**
>
> **(b) With a table, `fib(k)` recurses once for each $\boldsymbol{k}$: $\boldsymbol{\Theta(n)}$ in all.**
>
> **(c) Bottom-up is asymptotically faster than recursion with memoization.**
>
> **(d) For $\boldsymbol{F_n}$, bottom-up needs $\boldsymbol{\Theta(1)}$ space, memoization $\boldsymbol{\Theta(n)}$.**
>
> **(e) A DP's running time is always $\boldsymbol{\Theta(P)}$, $\boldsymbol{P}$ = the number of subproblems.**
>
> **(f) A DP with $\boldsymbol{n^2}$ subproblems can take more than $\boldsymbol{\Theta(n^2)}$ time, and can use only $\boldsymbol{O(n)}$ space.**

> [!NOTE]
>
> **Q. The graph of subproblems. Dependency graph: an edge $\boldsymbol{p \to q}$ when subproblem $\boldsymbol{p}$ reads subproblem $\boldsymbol{q}$. Part (c) uses the graph below. True or false?** *(slide question, pre-lecture, MIT 6.046, MIT 6.006)*
>
> <img src="../lec/assets/g10-sut-graph.svg" alt="A graph with the edges s to u of weight 1, s to t of weight 2, u to t of weight 3, t to u of weight 4" />
>
> **(a) The dependency graph of a DP is a rooted tree.**
>
> **(b) The subproblems can be solved in some order $\boldsymbol{\iff}$ the dependency graph has no cycle.**
>
> **(c) $\boldsymbol{\delta(v) = \min_{(u, v) \in E}\{\delta(u) + w(u, v)\}}$ with a table gives the shortest distances from $\boldsymbol{s}$ in the figure.**
>
> **(d) The equations of (c) work in a DAG.**
>
> **(e) Every DP is a shortest path problem in its DAG of subproblems, for suitable edge weights.**
>
> **(f) A problem with optimal substructure is solved by greedy.**

> [!NOTE]
>
> **Q. A shop has coins of value 1, 4 and 5, as many of each as we like. We must pay the amount 8 using the fewest coins.** *(pre-lecture)*
>
> **(a) An obvious rule: "repeatedly hand over the largest coin that still fits." How many coins does this rule use for the amount 8?**
>
> **(b) Let $\boldsymbol{C(x)}$ be the fewest coins needed to pay the amount $\boldsymbol{x}$. Using $\boldsymbol{C}$, write $\boldsymbol{C(8)}$ in terms of $\boldsymbol{C(7)}$, $\boldsymbol{C(4)}$ and $\boldsymbol{C(3)}$.**
>
> **(c) Using only this table, which coins do we hand over to pay 8?**
>
> | $x$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
> |---|---|---|---|---|---|---|---|---|---|
> | $C(x)$ | 0 | 1 | 2 | 3 | 1 | 1 | 2 | 3 | 2 |
> | first coin | | 1 | 1 | 1 | 4 | 5 | 1 | 1 | 4 |

### 2. Shortest Paths by DP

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
> **(b) $\boldsymbol{\delta_k(v) \le \delta_{k-1}(v)}$ for every $\boldsymbol{v}$.**
>
> **(c) $\boldsymbol{\delta_{\lvert V \rvert - 1}(v)}$ is the shortest distance.**
>
> **(d) All the rows cost $\boldsymbol{\Theta(\lvert V \rvert \lvert E \rvert)}$.**
>
> **(e) Alice wants the shortest walk with exactly $\boldsymbol{K}$ edges. She uses the same equations. Correct.**
>
> **(f) Her corrected DP costs $\boldsymbol{\Theta(K \lvert E \rvert)}$.**

> [!NOTE]
>
> **Q. Longest paths. $\boldsymbol{DP[s, t]}$ = the length of a longest simple path $\boldsymbol{s \rightsquigarrow t}$. In the graph below every edge has length 1, both ways. True or false?** *(slide question, pre-lecture, MIT 6.006)*
>
> <img src="../lec/assets/g10-square-graph.svg" alt="The 4-cycle s, u, t, v with unit edges in both directions" />
>
> **(a) $\boldsymbol{DP[s, t] = DP[s, x] + DP[x, t]}$ for some intermediate node $\boldsymbol{x}$.**
>
> **(b) Shortest paths have the same problem.**
>
> **(c) In a DAG, $\boldsymbol{P[v] = \max(\{0\} \cup \{P[u] + w(u, v)\})}$ over the edges $\boldsymbol{(u, v)}$ gives the longest path ending at $\boldsymbol{v}$.**
>
> **(d) With no cycle of weight $\boldsymbol{> 0}$, Bellman–Ford finds a longest path $\boldsymbol{s \rightsquigarrow t}$.**
>
> **(e) In a general graph, the subproblem must hold the set of nodes already used.**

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
> **(b) The loop over $\boldsymbol{m}$ must be the outermost.**
>
> **(c) Alice loops over $\boldsymbol{i}$, then $\boldsymbol{j}$, then $\boldsymbol{m}$ innermost. Still all the shortest distances.**
>
> **(d) One matrix is enough: round $\boldsymbol{m}$ can update $\boldsymbol{d}$ in place.**
>
> **(e) A negative cycle exists $\boldsymbol{\iff}$ some $\boldsymbol{d_{ii}^{(n)} < 0}$.**
>
> **(f) Bob takes the subproblem of (a), at most $\boldsymbol{m}$ edges: $\boldsymbol{d_{ij}^{(m)} = \min_k\{d_{ik}^{(m-1)} + a_{kj}\}}$, with $\boldsymbol{a_{jj} = 0}$ and $\boldsymbol{d_{ij}^{(0)} = \infty}$ for $\boldsymbol{i \ne j}$. With no negative cycle, $\boldsymbol{d_{ij}^{(n-1)}}$ is the shortest distance.**
>
> **(g) A round of (f) is a matrix product with $\boldsymbol{\min}$ for $\boldsymbol{+}$ and $\boldsymbol{+}$ for $\boldsymbol{\times}$, so Strassen's method does it in $\boldsymbol{O(n^{\log_2 7})}$.**

> [!NOTE]
>
> **Q. Strongest paths. Edge $\boldsymbol{(u, v)}$ has strength $\boldsymbol{s[u, v] > 0}$, a path is as strong as its weakest edge. $\boldsymbol{D[i, j]}$ = the strength of a strongest path $\boldsymbol{i \rightsquigarrow j}$. True or false?** *(Berkeley CS170)*
>
> **(a) Every piece of a strongest path is a strongest path between its ends.**
>
> **(b) The strongest path $\boldsymbol{i \rightsquigarrow j}$ through $\boldsymbol{x}$ has strength $\boldsymbol{\min\{D[i, x], D[x, j]\}}$.**
>
> **(c) Bob adapts Floyd–Warshall: $\boldsymbol{d[i, j, k] =}$ $\boldsymbol{\max\{d[i, j, k - 1],\ d[i, k, k - 1] + d[k, j, k - 1]\}}$. Correct.**
>
> **(d) Base cases: $\boldsymbol{d[i, j, 0] = s[i, j]}$ for an edge, $\boldsymbol{-\infty}$ for no edge.**
>
> **(e) Dijkstra with the test `dist[v] > max(dist[u], 1/s[u, v])` finds strongest paths from node 1.**
>
> **(f) Undirected graph: the tree path $\boldsymbol{i \rightsquigarrow j}$ in a maximum spanning tree is a strongest path.**

> [!NOTE]
>
> **Q. The graph below, with source $\boldsymbol{s}$.** *(slide exercise, pre-lecture)*
>
> <img src="../lec/assets/g10-bf-graph.svg" alt="s to u 1, s to t 3, u to t 1, t to u 4" />
>
> **(a) Write the DP equations for $\boldsymbol{k}$-shortest paths from $\boldsymbol{s}$ ($\boldsymbol{\delta_k(v)}$ = shortest $\boldsymbol{s}$–$\boldsymbol{v}$ distance using $\boldsymbol{\le k}$ edges).**
>
> **(b) Solve the equations.**

> [!NOTE]
>
> **Q. Given a weighted directed acyclic graph $\boldsymbol{G = (V, E)}$ and a source $\boldsymbol{s}$. Assume that paths between the same two vertices have distinct lengths. Report $\boldsymbol{\infty}$ when there are fewer than two paths.** *(DP tutorial)*
>
> <img src="../lec/assets/tut10-second-shortest.png" alt="s to a 2, s to b 5, a to b 1, a to t 6, b to t 2" style="zoom:35%;" />
>
> **(a) Find the length of the second-shortest path from $\boldsymbol{s}$ to every vertex in $\boldsymbol{O(\lvert V \rvert + \lvert E \rvert)}$ time.**
>
> **(b) Which two lengths should we keep at $\boldsymbol{b}$? How can they help at $\boldsymbol{t}$?**

### 3. Rod Cutting

> [!NOTE]
>
> **Q. Rod cutting. A piece of size $\boldsymbol{i}$ sells for $\boldsymbol{p_i}$: 1, 5, 8, 9, 10, 17, 17, 20, 24, 30 for $\boldsymbol{i = 1, \dots, 10}$. $\boldsymbol{DP[j]}$ = the max revenue from a rod of size $\boldsymbol{j}$. True or false?** *(slide question, pre-lecture, CLRS 15.1)*
>
> **(a) A rod of size $\boldsymbol{n}$ can be cut in $\boldsymbol{2^{n-1}}$ ways.**
>
> **(b) Alice cuts off the size with the best price per unit length, and repeats. Optimal.**
>
> **(c) $\boldsymbol{DP[j] = \max_{1 \le i \le j}\{p_i + DP[j - i]\}}$, $\boldsymbol{DP[0] = 0}$.**
>
> **(d) Bob: $\boldsymbol{DP[j] = \max\{p_j,\ \max_{1 \le i < j}\{DP[i] + DP[j - i]\}\}}$ is right too.**
>
> **(e) The recursion of (c) without a table makes $\boldsymbol{2^n}$ calls.**
>
> **(f) $\boldsymbol{n}$ subproblems, so the DP takes $\boldsymbol{\Theta(n)}$.**
>
> **(g) If each cut costs $\boldsymbol{c}$, replace $\boldsymbol{p_i + DP[j - i]}$ by $\boldsymbol{p_i + DP[j - i] - c}$ for $\boldsymbol{i < j}$.**
>
> **(h) Only the sizes $\boldsymbol{1, \dots, k}$ sell: the DP takes $\boldsymbol{O(nk)}$.**

### 4. Text Justification

> [!NOTE]
>
> **Q. Text justification. Words of lengths $\boldsymbol{w_0, \dots, w_{n-1}}$ in order, lines of width $\boldsymbol{W}$, one blank between words. A line costs (its blanks left)$\boldsymbol{^2}$. $\boldsymbol{DP[i]}$ = the min total cost of the words $\boldsymbol{i, \dots, n - 1}$. True or false?** *(slides, pre-lecture, CLRS 15-4)*
>
> **(a) Alice puts as many words as fit on each line. Lowest total cost.**
>
> **(b) $\boldsymbol{DP[i] = \min_{i < j \le n}\{\text{line\_cost}(i, j - 1) + DP[j]\}}$, $\boldsymbol{DP[n] = 0}$.**
>
> **(c) Bob uses prefixes: $\boldsymbol{DP'[j]}$ = the min cost of the words $\boldsymbol{0, \dots, j - 1}$, guessing the last line. Right too.**
>
> **(d) The DP takes $\boldsymbol{O(n^2)}$, and $\boldsymbol{\Theta(n)}$ when at most $\boldsymbol{L = O(1)}$ words fit on a line.**
>
> **(e) If a line costs its blanks left, not squared, Alice's rule is optimal.**
>
> **(f) If the last line is free, only one cost changes: the guess $\boldsymbol{j = n}$ costs 0 when the words fit.**

> [!NOTE]
>
> **Q. Lay out the three words `cat to go`, in that order, on lines of width 6. Penalize every line, including the last, by the square of its unused width. Two legal layouts: P is `cat to` / `go`, Q is `cat` / `to go`.** *(pre-lecture)*
>
> **(a) Which layout has the smaller total penalty?**
>
> **(b) Fix the first line to contain only `cat`. What smaller layout problem must be solved to evaluate this first-line choice?**

> [!NOTE]
>
> **Q. Give the subproblem, the recursion and the complexity.** *(DPV 6.2, 6.4)*
>
> **(a) Hotels stand at miles $\boldsymbol{a_1 < a_2 < \dots < a_n}$ of a road that starts at mile 0. You stop only at hotels, and the last stop is hotel $\boldsymbol{n}$. A day of $\boldsymbol{x}$ miles has the penalty $\boldsymbol{(200 - x)^2}$. Minimize the total penalty.**
>
> **(b) A string $\boldsymbol{s[1..n]}$ and a function $\boldsymbol{\textbf{dict}(w)}$ that tells in $\boldsymbol{O(1)}$ whether the string $\boldsymbol{w}$ is a word. Can $\boldsymbol{s}$ be split into words?**

### 5. Parenthesization

> [!NOTE]
>
> **Q. Parenthesization. $\boldsymbol{A[i]}$ is $\boldsymbol{p_{i-1} \times p_i}$, and an $\boldsymbol{a \times b}$ times a $\boldsymbol{b \times c}$ matrix costs $\boldsymbol{abc}$. $\boldsymbol{DP[i, j]}$ = the min cost of $\boldsymbol{A[i] \cdots A[j]}$. True or false?** *(slide question, MIT 6.006)*
>
> **(a) The number $\boldsymbol{r_n}$ of parenthesizations of $\boldsymbol{n}$ matrices is polynomial in $\boldsymbol{n}$.**
>
> **(b) Alice does the cheapest multiplication first, and repeats. Optimal.**
>
> **(c) Bob multiplies first at the largest inner dimension, to remove it. Optimal.**
>
> **(d) Subproblems on the prefixes $\boldsymbol{A[1] \cdots A[j]}$ are enough.**
>
> **(e) Order: increasing substring size. Time: $\boldsymbol{\Theta(n^3)}$.**
>
> **(f) To maximize $\boldsymbol{x_0\, o_0\, x_1 \cdots o_{n-1}\, x_n}$ by its parentheses, the $\boldsymbol{x_i}$ of any sign and each $\boldsymbol{o_i}$ a $\boldsymbol{+}$ or a $\boldsymbol{\cdot}$, the largest value of each substring is enough.**

> [!NOTE]
>
> **Q. Use DP to find the most efficient way to compute $\boldsymbol{A[1] \cdot A[2] \cdot A[3] \cdot A[4] \cdot A[5]}$, of sizes (rows, columns) $\boldsymbol{(5, 1), (1, 5), (5, 1), (1, 4), (4, 2)}$.** *(slide question)*

> [!NOTE]
>
> **Q. Analyzing a game. There are $\boldsymbol{N}$ pots of gold arranged linearly. Alice and Bob are playing the following game. They take alternate turns, and in each turn they remove (and win) one of the two pots at the two ends of the sequence. Alice plays first and both players know the amount of gold in each pot.**
>
> **In both cases write a recurrence relating the solution of a general subproblem to solutions of smaller subproblems. Then, analyze the running time of your algorithm, including the number of subproblems and the time spent per subproblem. Hint: your overall algorithm should be $\boldsymbol{O(N^2)}$.** *(HW9, DPV 6.13, 2024 HW9)*
>
> **(a) Design an algorithm to find the maximum amount of gold that Alice can assure herself of winning. In this case Alice maximizes the minimum amount she can guarantee to win for any possible strategy of Bob. This corresponds to a max-min strategy for Alice.**
>
> **(b) Design an algorithm to find the maximum amount of gold that Alice can win assuming that Bob acts also strategically and solves the same problem of maximizing his total amount of gold assuming Alice is strategic. This is the case of a game and we will find a Nash equilibrium strategy!**

> [!NOTE]
>
> **Q. Give the subproblem, the recursion and the complexity.** *(DPV 6.7, 6.9, 6.20)*
>
> **(a) A subsequence is palindromic if it reads the same from both ends. Find the length of the longest palindromic subsequence of $\boldsymbol{x[1..n]}$.**
>
> **(b) A string of length $\boldsymbol{n}$ must be cut at the positions $\boldsymbol{c_1 < \dots < c_m}$. Cutting a piece in 2 costs its length. Find the least total cost. E.g. length 20, cuts at 3 and 10: 3 first costs $\boldsymbol{20 + 17}$, 10 first costs $\boldsymbol{20 + 10}$.**
>
> **(c) Words $\boldsymbol{1 < 2 < \dots < n}$ in sorted order, word $\boldsymbol{i}$ looked up with frequency $\boldsymbol{p_i}$. Find the binary search tree of least cost $\boldsymbol{\sum_{i=1}^{n} p_i \cdot \textbf{depth}(i)}$, the root at depth 1.**

### 6. Longest Common Subsequence

> [!NOTE]
>
> **Q. LCS. $\boldsymbol{DP[i, j]}$ = the LCS length of $\boldsymbol{x[1..i]}$ and $\boldsymbol{y[1..j]}$, $\boldsymbol{\lvert x \rvert = n}$, $\boldsymbol{\lvert y \rvert = m}$. True or false?** *(slides, Stanford online)*
>
> **(a) 2 strings have only one LCS.**
>
> **(b) If $\boldsymbol{x[i] = y[j]}$, some LCS of the 2 prefixes matches $\boldsymbol{x[i]}$ with $\boldsymbol{y[j]}$.**
>
> **(c) Alice: if $\boldsymbol{x[i] \ne y[j]}$, then $\boldsymbol{DP[i, j] = DP[i - 1, j - 1]}$.**
>
> **(d) Bob matches $\boldsymbol{x[1]}$ with its first occurrence in $\boldsymbol{y}$, if any, and repeats on what follows. An LCS.**
>
> **(e) The length alone needs $\boldsymbol{O(\min(n, m))}$ space.**
>
> **(f) Longest common substring: the mismatch case becomes 0, and the answer is the last entry.**
>
> **(g) An LCS is read back from the table in $\boldsymbol{O(n + m)}$.**

> [!NOTE]
>
> **Q. Edit distance. $\boldsymbol{ED[i, j]}$ = the least cost to turn $\boldsymbol{x[1..i]}$ into $\boldsymbol{y[1..j]}$: an insert costs $\boldsymbol{c_{\text{ins}}}$, a delete $\boldsymbol{c_{\text{del}}}$, a substitution $\boldsymbol{c_{\text{sub}}}$. True or false?** *(slides, Stanford online)*
>
> **(a) $\boldsymbol{ED[i, 0] = i\, c_{\text{del}}}$ and $\boldsymbol{ED[0, j] = j\, c_{\text{ins}}}$.**
>
> **(b) $\boldsymbol{ED[i, j]}$ is the least of 3 cases, by what happens to the last characters.**
>
> **(c) With $\boldsymbol{c_{\text{ins}} = c_{\text{del}} = 1}$ and no substitution, $\boldsymbol{ED[n, m] = n + m - 2 \cdot \text{LCS}}$.**
>
> **(d) Turning $\boldsymbol{x}$ into $\boldsymbol{y}$ always costs the same as turning $\boldsymbol{y}$ into $\boldsymbol{x}$.**
>
> **(e) If a run of $\boldsymbol{k}$ gaps costs $\boldsymbol{ak + b}$, the alignment still takes $\boldsymbol{O(nm)}$.**
>
> **(f) Whether $\boldsymbol{y}$ is a rearrangement of $\boldsymbol{x}$ needs a DP.**

> [!NOTE]
>
> **Q. Find LCS of BDCABA and ABCBDAB.** *(slide exercise)*

> [!NOTE]
>
> **Q. Align $\boldsymbol{X}$ = ATC and $\boldsymbol{Y}$ = TCAG to maximize the total score. A match scores 3, a mismatch scores 0, and a gap scores 1. The alignment must use every character in order.** *(DP tutorial)*
>
> **(a) Fill the DP table, a row for each prefix of $\boldsymbol{Y}$ and a column for each prefix of $\boldsymbol{X}$. What is the optimal score?**
>
> **(b) Give one alignment with that score.**

### 7. Activity Scheduling

> [!NOTE]
>
> **Q. Greedy rules for the most activities. A rule takes its best activity, drops those that overlap it, and repeats. True or false?** *(slide question, MIT 6.046, CLRS 16.1)*
>
> **(a) The shortest duration first is optimal.**
>
> **(b) The smallest starting time first is optimal.**
>
> **(c) The smallest finishing time first is optimal.**
>
> **(d) The largest starting time first is optimal.**
>
> **(e) With equal durations, the smallest starting time first is optimal.**
>
> **(f) The fewest overlaps with other activities first is optimal.**

> [!NOTE]
>
> **Q. Activities with values. Activity $\boldsymbol{a_i}$ has value $\boldsymbol{v_i}$, maximize the total value. $\boldsymbol{p(i)}$ = the first activity after $\boldsymbol{a_i}$ in the list that starts at or after $\boldsymbol{f_i}$, $\boldsymbol{DP[i]}$ = the best value from $\boldsymbol{a_i, \dots, a_n}$. True or false?** *(slides, MIT 6.046)*
>
> **(a) The smallest finishing time first is still optimal.**
>
> **(b) Alice takes the largest value first. Optimal.**
>
> **(c) Sorted by starting time: $\boldsymbol{DP[i] = \max\{v_i + DP[p(i)],\ DP[i + 1]\}}$.**
>
> **(d) Sorted by finishing time, the same recursion is right.**
>
> **(e) With every $\boldsymbol{v_i = 1}$, the recursion of (c) is right when sorted by finishing time.**
>
> **(f) (c) runs in $\boldsymbol{O(n \log n)}$.**
>
> **(g) For the most activities, the DP over pairs $\boldsymbol{DP[i, j] = \max_{a_k \in S_{ij}}\{DP[i, k] + DP[k, j] + 1\}}$, $\boldsymbol{S_{ij}}$ = those between $\boldsymbol{a_i}$ and $\boldsymbol{a_j}$, takes $\boldsymbol{O(n^3)}$.**

> [!NOTE]
>
> **Q. Sites at miles $\boldsymbol{m_1 < m_2 < \dots < m_n}$ of a road. A restaurant at site $\boldsymbol{i}$ earns $\boldsymbol{p_i > 0}$, and 2 restaurants must be at least $\boldsymbol{k}$ miles apart. Maximize the total profit. Give the subproblem, the recursion and the complexity.** *(DPV 6.3)*

### 8. Traveling Salesman Problem

> [!NOTE]
>
> **Q. TSP. Complete graph, distances $\boldsymbol{w(i, j)}$: the cheapest tour from city 1 through every city once and back. True or false?** *(slides)*
>
> **(a) Trying every tour means $\boldsymbol{(n - 1)!}$ orders.**
>
> **(b) Alice's subproblem: $\boldsymbol{D[j, k]}$ = the cheapest path $\boldsymbol{1 \rightsquigarrow j}$ through $\boldsymbol{k}$ cities. Enough.**
>
> **(c) $\boldsymbol{DP[1 \to j, S]}$ = the min cost of a path from 1 to $\boldsymbol{j}$ through each city of $\boldsymbol{S}$ exactly once. At most $\boldsymbol{n 2^n}$ entries, and the DP takes $\boldsymbol{O(n^2 2^n)}$.**
>
> **(d) So the DP solves TSP in polynomial time.**
>
> **(e) The DP needs the triangle inequality.**
>
> **(f) The same DP decides whether a graph has a Hamiltonian cycle.**

> [!NOTE]
>
> **Q. Given a fully connected graph where edge weights represent pairwise distances between cities, what is the best order in which to visit them, to minimize the overall distance traveled? Design a cycle that starts and ends in city $\boldsymbol{A}$, includes all other cities exactly once, and has minimum total length.** *(slide question)*
>
> <img src="../lec/assets/g10-tsp-graph.svg" alt="Complete graph on A to E with distances AB 2, AC 2, AD 1, AE 4, BC 3, BD 2, BE 3, CD 2, CE 2, DE 4" />

> [!NOTE]
>
> **Q. Garage sales $\boldsymbol{1, \dots, n}$: sale $\boldsymbol{j}$ is worth $\boldsymbol{v_j}$ to you, going from $\boldsymbol{i}$ to $\boldsymbol{j}$ costs $\boldsymbol{w(i, j)}$, and home is 0. Find a tour from home through some of the sales and back home that maximizes the total value minus the total cost, in $\boldsymbol{O(n^2 2^n)}$.** *(DPV 6.16)*

### 9. New Problems

> [!NOTE]
>
> **Q. What the subproblem must hold. True or false?** *(DP tutorial, DPV 6.5, Berkeley CS170)*
>
> **(a) $\boldsymbol{c_n}$ = the number of binary strings of length $\boldsymbol{n}$ with no 2 consecutive 1s: $\boldsymbol{c_n = c_{n-1} + c_{n-2}}$.**
>
> **(b) A board of 4 rows and $\boldsymbol{n}$ columns, an integer on each square. Pebbles go on squares, no 2 on squares that share a side, to cover the largest sum. The subproblem holds the last column's pattern, one of 8 legal ones.**
>
> **(c) Alice, for the heaviest connected subgraph of a tree, weights of any sign: $\boldsymbol{N[v] = \max(0, w(v)) + \sum_{c:\, N[c] > 0} N[c]}$. Correct.**
>
> **(d) Fix: $\boldsymbol{N'[v]}$ = the best connected subgraph of $\boldsymbol{v}$'s subtree that contains $\boldsymbol{v}$, $\boldsymbol{N'[v] = w(v) + \sum_{c} \max\{0, N'[c]\}}$.**
>
> **(e) Second-shortest path lengths in a DAG: one value $\boldsymbol{d_2[v]}$ per node is enough.**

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

> [!NOTE]
>
> **Q. Suppose two teams, A and B, are playing a match to see who is the first to win $\boldsymbol{n}$ games (for some particular $\boldsymbol{n}$). We can suppose that A and B are equally competent, so each has a 50% chance of winning any particular game. Suppose they have already played $\boldsymbol{i + j}$ games, of which A has won $\boldsymbol{i}$ and B has won $\boldsymbol{j}$ ($\boldsymbol{i, j \le n}$). Give an efficient algorithm to compute the probability that A will go on to win the match. For example, if $\boldsymbol{i = n - 1}$ and $\boldsymbol{j = n - 3}$ then the probability that A will win the match is $\boldsymbol{\frac78}$, since it must win any of the next three games.** *(HW9, DPV 6.15, 2024 HW9)*

> [!NOTE]
>
> **Q. Counting heads. $\boldsymbol{n}$ coins are tossed independently, coin $\boldsymbol{i}$ comes up heads with probability $\boldsymbol{p_i}$. Find the probability of exactly $\boldsymbol{k}$ heads in $\boldsymbol{O(n^2)}$.** *(DPV 6.10)*

> [!NOTE]
>
> **Q. Cutting cloth. You are given a rectangular piece of cloth with dimensions $\boldsymbol{X \times Y}$, where $\boldsymbol{X}$ and $\boldsymbol{Y}$ are positive integers, and a list of $\boldsymbol{n}$ products that can be made using the cloth. For each product $\boldsymbol{i \in [1, n]}$, you know that a rectangle of cloth of dimensions $\boldsymbol{a_i \times b_i}$ is needed and that the final selling price of the product is $\boldsymbol{c_i}$. Assume $\boldsymbol{a_i}$, $\boldsymbol{b_i}$ and $\boldsymbol{c_i}$ are all positive integers. You have a machine that can cut any rectangular piece of cloth into two pieces either horizontally or vertically. Design an algorithm that determines the best return on the $\boldsymbol{X \times Y}$ piece of cloth, that is, a strategy for cutting the cloth so that the products made from the resulting pieces give the maximum sum of selling prices. You are free to make as many copies of a given product as you wish, or none if desired.** *(HW9, DPV 6.14, 2024 HW9)*

> [!NOTE]
>
> **Q. Count the length-$\boldsymbol{n}$ binary strings with no two consecutive 1s. For $\boldsymbol{n = 2}$, the valid strings are 00, 01, and 10, so the answer is 3.** *(DP tutorial)*
>
> **(a) Define the subproblems and give a recurrence with base cases.**
>
> **(b) Give an iterative algorithm and analyze its running time.**

> [!NOTE]
>
> **Q. A building has $\boldsymbol{n}$ floors and you have $\boldsymbol{k}$ eggs. An egg survives a drop from floor $\boldsymbol{f}$ or below and breaks from every floor above, for an unknown $\boldsymbol{f \in \{0, \dots, n\}}$. A broken egg is gone. Find the fewest drops that find $\boldsymbol{f}$ in the worst case.** *(Stanford CS161 HW7)*

> [!NOTE]
>
> **Q. Define the subproblems, the recurrence and the running time.** *(DP problems reading)*
>
> **(a) Given a tree $\boldsymbol{T}$ of $\boldsymbol{N}$ nodes, where each node $\boldsymbol{i}$ has $\boldsymbol{C_i}$ coins attached with it. You have to choose a subset of nodes such that no two adjacent nodes are chosen and sum of coins attached with nodes in chosen subset is maximum.**
>
> **(b) Given a tree $\boldsymbol{T}$ of $\boldsymbol{N}$ nodes, calculate longest path between any two nodes (also known as diameter of tree).**
>
> **(c) Given the stock price of $\boldsymbol{n}$ days, the trader is allowed to make at most $\boldsymbol{k}$ transactions, where a new transaction can only start after the previous transaction is complete, find out the maximum profit. E.g. price = [10, 22, 5, 75, 65, 80], $\boldsymbol{k = 2}$.**
>
> **(d) Building bridges: $\boldsymbol{n}$ cities on the southern bank of a river at $\boldsymbol{a(1) \dots a(n)}$ and $\boldsymbol{n}$ on the northern bank at $\boldsymbol{b(1) \dots b(n)}$. City $\boldsymbol{a(i)}$ can only be connected to $\boldsymbol{b(i)}$. Connect as many pairs as possible with bridges such that no two bridges cross. E.g. southern 1, 2, …, 8 to northern 8, 1, 4, 3, 5, 2, 6, 7.**

> [!NOTE]
>
> **Q. A vertex cover of a graph is a set of vertices that holds at least one endpoint of every edge. Find the size of the smallest vertex cover of a tree on $\boldsymbol{N}$ nodes in linear time.** *(DPV 6.21)*

### 10. Markov Decision Processes

> [!NOTE]
>
> **Q. Value iteration. True or false?** *(DP tutorial)*
>
> **(a) The equations for $\boldsymbol{V^*}$ can be solved state by state, in some order.**
>
> **(b) $\boldsymbol{V_k^*}$, the best value with $\boldsymbol{k}$ actions left, reads only $\boldsymbol{V_{k-1}^*}$.**
>
> **(c) One round costs $\boldsymbol{O(\lvert S \rvert^2 \lvert A \rvert)}$, and the whole algorithm $\boldsymbol{O(\lvert S \rvert^3 \lvert A \rvert)}$.**
>
> **(d) $\boldsymbol{V_k^*(s) \le V_{k-1}^*(s)}$ for every $\boldsymbol{s}$.**
>
> **(e) The policy "take the action most likely to follow the shortest path" is optimal.**
>
> **(f) Moves are certain and every $\boldsymbol{R(s) = -1}$: $\boldsymbol{-V_k^*(s)}$ = the fewest moves from $\boldsymbol{s}$ to a goal, once $\boldsymbol{k \ge \lvert S \rvert - 1}$ and $\boldsymbol{s}$ can reach one.**

## Lec 11.0: Network Flows

### 1. Ford–Fulkerson

> [!NOTE]
>
> **Q. Ford–Fulkerson. Integer capacities. Each round pushes the bottleneck along an $\boldsymbol{s}$–$\boldsymbol{t}$ path of $\boldsymbol{G_f}$. True or false?** *(slides, flows tutorial, max flow reading, MIT 6.046, Berkeley CS170)*
>
> **(a) Alice pushes flow along $\boldsymbol{s}$–$\boldsymbol{t}$ paths of $\boldsymbol{G}$ with spare capacity, never erasing flow, until none is left. A max flow.**
>
> **(b) Once a round puts flow 1 on $\boldsymbol{(u, v)}$, every later round leaves at least 1 on it.**
>
> **(c) It stops after at most $\boldsymbol{v(f^*)}$ rounds: $\boldsymbol{O((n + m) \cdot v(f^*))}$.**
>
> **(d) So it runs in polynomial time.**
>
> **(e) The max flow it returns is an integer on every edge.**
>
> **(f) Every max flow of the network is an integer on every edge.**
>
> **(g) $\boldsymbol{F_1}$, $\boldsymbol{F_2}$ flows → $\boldsymbol{F(e) = 0.6F_1(e) + 0.4F_2(e)}$ is a flow.**
>
> **(h) With rational capacities it still stops.**

> [!NOTE]
>
> **Q. Suppose you want to ship natural gas from Alaska to Texas. There are pipes, each with a capacity. How can you send as much gas as possible?** *(slide question)*
>
> <img src="../lec/assets/lec11.0-gas-map.png" alt="Pipes: s to WA 2, s to OR 5, s to CA 10, WA to OR 7, OR to CA 8, OR to NV 3, CA to NV 3, NV to UT 1, NV to AZ 7, UT to NM 4, AZ to CO 3, NM to CO 8, CO to TX 12, CO to t 10, TX to t 10" style="zoom:25%;" />

> [!NOTE]
>
> **Q. Explain Ford-Fulkerson, show an example.** *(flows tutorial)*

> [!NOTE]
>
> **Q. Greedy routing in the pipes below sent 6 along $\boldsymbol{s\,a\,c\,d\,t}$, 4 along $\boldsymbol{s\,a\,d\,t}$ and 1 along $\boldsymbol{s\,b\,d\,t}$, and is stuck at 11 (flow / capacity).** *(pre-lecture)*
>
> <img src="../lec/assets/g11-gas-given.svg" alt="s to a 10/12, s to b 1/8, a to c 6/6, a to d 4/4, b to d 1/6, c to d 6/8, c to t 0/6, d to t 11/11" />
>
> **(a) Find a route from $\boldsymbol{s}$ to $\boldsymbol{t}$ in the residual graph, using $\boldsymbol{d \to c}$, and say how much gas it can carry. Is there any route after it?**
>
> **(b) What is the capacity of the cut with $\boldsymbol{A = \{s\}}$, with $\boldsymbol{A = \{s, a, b\}}$, with $\boldsymbol{A = \{s, b, c\}}$?**

### 2. Cuts

> [!NOTE]
>
> **Q. Cuts bound flows. $\boldsymbol{f}$ = an $\boldsymbol{s}$–$\boldsymbol{t}$ flow, $\boldsymbol{(A, B)}$ = an $\boldsymbol{s}$–$\boldsymbol{t}$ cut of a directed network. True or false?** *(slide question, slides, DPV 7.19)*
>
> **(a) $\boldsymbol{\text{capacity}(A, B)}$ adds the capacities of all the edges between $\boldsymbol{A}$ and $\boldsymbol{B}$.**
>
> **(b) $\boldsymbol{v(f) = f^{\text{out}}(A) - f^{\text{in}}(A)}$ for every cut.**
>
> **(c) $\boldsymbol{v(f) \le \text{capacity}(A, B)}$ for every flow and every cut.**
>
> **(d) $\boldsymbol{v(f) = \text{capacity}(A, B)}$ → $\boldsymbol{f}$ is a max flow and $\boldsymbol{(A, B)}$ a min cut.**
>
> **(e) Whether a given flow $\boldsymbol{f}$ is maximum can be decided in $\boldsymbol{O(n + m)}$.**
>
> **(f) Given a max flow $\boldsymbol{f^*}$, a min cut can be found in $\boldsymbol{O(n + m)}$.**

> [!NOTE]
>
> **Q. Max flows and min cuts. Positive integer capacities. True or false?** *(K&T 7.4, MIT 6.046, Berkeley CS170)*
>
> **(a) A max flow saturates every edge out of $\boldsymbol{s}$.**
>
> **(b) Every max flow saturates every edge leaving $\boldsymbol{A}$, for every min cut $\boldsymbol{(A, B)}$.**
>
> **(c) The min cut is unique.**
>
> **(d) $\boldsymbol{(A, B)}$ a min cut. Raising the capacity of every edge that leaves $\boldsymbol{A}$ raises the max flow.**
>
> **(e) Distinct capacities → the max flow is unique.**
>
> **(f) Distinct capacities → the min cut is unique.**

> [!NOTE]
>
> **Q. The value is a sum of capacities. Max flow value = the capacity of a min cut. True or false?** *(Berkeley CS170, K&T 7.5)*
>
> **(a) Rational capacities → the max flow value is rational.**
>
> **(b) Even capacities → an even value.**
>
> **(c) Odd capacities → an odd value.**
>
> **(d) Every capacity $\boldsymbol{\times\, k}$ → the value $\boldsymbol{\times\, k}$.**
>
> **(e) Every capacity $\boldsymbol{+ 1}$ → the value rises by at most 1.**
>
> **(f) Every capacity $\boldsymbol{+ 1}$ → a min cut stays a min cut.**
>
> **(g) Unit capacities, min cut $\boldsymbol{C}$: every capacity $\boldsymbol{+ 1}$ → the value rises by exactly $\boldsymbol{C}$.**

> [!NOTE]
>
> **Q. The cuts CUT-1 to CUT-4 below, with the capacities on the edges.** *(slide question)*
>
> <img src="../lec/assets/lec11.0-cuts.png" alt="Undirected graph from source A to sink H: CUT-1 crosses AB 6, AE 5; CUT-2 AB 6, ED 4, JF 6, JK 7; CUT-3 BC 5, FG 3, KL 2; CUT-4 CH 6, HL 6" style="zoom:40%;" />
>
> **(a) What is the capacity of a cut?**
>
> **(b) What about if edges are directed?**

### 3. Bottleneck and Critical Edges

> [!NOTE]
>
> **Q. Bottleneck edges. A bottleneck edge: raising its capacity raises the max flow. $\boldsymbol{f^*}$ = a max flow, $\boldsymbol{R_s}$ = the nodes reachable from $\boldsymbol{s}$ in $\boldsymbol{G_{f^*}}$, $\boldsymbol{R_t}$ = the nodes that reach $\boldsymbol{t}$ in $\boldsymbol{G_{f^*}}$. True or false?** *(HW10, DPV 7.17)*
>
> **(a) Every edge that $\boldsymbol{f^*}$ saturates is a bottleneck edge.**
>
> **(b) $\boldsymbol{(u, v)}$ is a bottleneck edge $\boldsymbol{\iff}$ it leaves $\boldsymbol{A}$ in every min cut $\boldsymbol{(A, B)}$.**
>
> **(c) $\boldsymbol{(u, v)}$ is a bottleneck edge $\boldsymbol{\iff}$ $\boldsymbol{u \in R_s}$ and $\boldsymbol{v \in R_t}$.**
>
> **(d) Alice raises each edge by 1 in turn and reruns max flow. Correct.**
>
> **(e) Bob outputs the edges that leave $\boldsymbol{R_s}$. Correct.**
>
> **(f) Every network with max flow $\boldsymbol{> 0}$ has a bottleneck edge.**

> [!NOTE]
>
> **Q. Critical edges and the min cut. A critical edge: lowering its capacity lowers the max flow. Positive integer capacities. $\boldsymbol{f^*}$ = a max flow, $\boldsymbol{R_s}$ = the nodes reachable from $\boldsymbol{s}$ in $\boldsymbol{G_{f^*}}$, $\boldsymbol{R_t}$ = the nodes that reach $\boldsymbol{t}$ in $\boldsymbol{G_{f^*}}$. True or false?** *(DPV 7.21, DPV 7.22)*
>
> **(a) $\boldsymbol{(u, v)}$ is critical $\boldsymbol{\iff}$ it leaves $\boldsymbol{A}$ in some min cut $\boldsymbol{(A, B)}$.**
>
> **(b) Every edge that $\boldsymbol{f^*}$ saturates is critical.**
>
> **(c) Every bottleneck edge is critical.**
>
> **(d) Every network with max flow $\boldsymbol{> 0}$ has a critical edge: any edge leaving $\boldsymbol{R_s}$.**
>
> **(e) One capacity $\boldsymbol{\pm 1}$ changes the max flow value by at most 1.**

> [!NOTE]
>
> **Q. Consider the following network (the numbers are edge capacities).** *(HW10, DPV 7.17, 2024 HW10)*
>
> <img src="../lec/assets/hw10-network.png" alt="S to A 7, S to B 6, A to C 4, A to D 2, B to C 2, B to D 3, C to T 9, D to T 5" style="zoom:30%;" />
>
> **(a) Find the maximum flow $\boldsymbol{f}$ and a minimum cut.**
>
> **(b) Draw the residual graph $\boldsymbol{G_f}$ (along with its edge capacities). In this residual network, mark the vertices reachable from $\boldsymbol{S}$ and the vertices from which $\boldsymbol{T}$ is reachable.**
>
> **(c) An edge of a network is called a *bottleneck edge* if increasing its capacity results in an increase in the maximum flow. List all bottleneck edges in the above network.**
>
> **(d) Give a very simple example (containing at most four nodes) of a network which has no bottleneck edges.**
>
> **(e) Give an efficient algorithm to identify all bottleneck edges in a network. (*Hint:* Start by running the usual network flow algorithm, and then examine the residual graph.)**

> [!NOTE]
>
> **Q. An edge of a flow network is called critical if decreasing the capacity of this edge results in a decrease in the maximum flow. Give an efficient algorithm that finds a critical edge in a network.** *(DPV 7.21)*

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
> **(b) Suppose that the capacity of a single edge $\boldsymbol{e = (u, v) \in E}$ is increased by 1.**
>
> **Given $\boldsymbol{G}$, its maximum flow $\boldsymbol{F}$ before the update, and $\boldsymbol{e}$, design an $\boldsymbol{O(\lvert V \rvert + \lvert E \rvert)}$-time algorithm to update $\boldsymbol{F}$ so that it is still the maximum flow of $\boldsymbol{G}$ after the update to $\boldsymbol{e}$.**
>
> **(c) Suppose that the capacity of a single edge $\boldsymbol{e = (u, v) \in E}$ is decreased by 1.**
>
> **Given $\boldsymbol{G}$, its maximum flow $\boldsymbol{F}$ before the update, and $\boldsymbol{e}$, design an $\boldsymbol{O(\lvert V \rvert + \lvert E \rvert)}$-time algorithm to update $\boldsymbol{F}$ so that it is still the maximum flow of $\boldsymbol{G}$ after the update to $\boldsymbol{e}$.**

### 4. Edmonds–Karp

> [!NOTE]
>
> **Q. Shortest augmenting paths. True or false?** *(slides, Edmonds–Karp reading)*
>
> **(a) Edmonds–Karp is Ford–Fulkerson with BFS for the path.**
>
> **(b) The bound on its number of rounds depends on the capacities.**
>
> **(c) Every round removes at least one edge from $\boldsymbol{G_f}$.**
>
> **(d) Total: $\boldsymbol{O(nm^2)}$, polynomial.**
>
> **(e) Ford–Fulkerson with DFS is polynomial too.**
>
> **(f) Max-flow = min-cut also holds for irrational capacities.**

### 5. Reductions to Max Flow

> [!NOTE]
>
> **Q. Bipartite matching. $\boldsymbol{G}$ bipartite with sides $\boldsymbol{L}$, $\boldsymbol{R}$. $\boldsymbol{G'}$: unit edges $\boldsymbol{s \to l}$, $\boldsymbol{l \to r}$ for each edge $\boldsymbol{lr}$, $\boldsymbol{r \to t}$. True or false?** *(slides, flows tutorial, DPV 7.23, DPV 7.24)*
>
> **(a) Alice adds any edge that shares no vertex with her matching, until none is left. Maximum.**
>
> **(b) Max matching = max flow of $\boldsymbol{G'}$.**
>
> **(c) The edges $\boldsymbol{l \to r}$ that carry flow in any max flow of $\boldsymbol{G'}$ form a matching.**
>
> **(d) The edges $\boldsymbol{l \to r}$ must have capacity 1.**
>
> **(e) Ford–Fulkerson on $\boldsymbol{G'}$ takes $\boldsymbol{O(nm)}$.**
>
> **(f) $\boldsymbol{M}$ is maximum $\boldsymbol{\iff}$ there is no alternating path.**
>
> **(g) Bipartite: min vertex cover = max matching.**
>
> **(h) In every graph: min vertex cover = max matching.**

> [!NOTE]
>
> **Q. Building the network. True or false?** *(DPV 7.18, HW10, Stanford CS161, MIT 6.046)*
>
> **(a) Many sources and sinks: a new source $\boldsymbol{S}$ with an edge of capacity $\boldsymbol{\infty}$ to each source, an edge of capacity $\boldsymbol{\infty}$ from each sink to a new sink $\boldsymbol{Z}$. The same max flow.**
>
> **(b) Bob gives these new edges capacity 1. The same max flow.**
>
> **(c) At most $\boldsymbol{c_v}$ may pass through node $\boldsymbol{v}$: Alice lowers every edge into $\boldsymbol{v}$ to capacity $\boldsymbol{c_v}$. Correct.**
>
> **(d) She splits $\boldsymbol{v}$ into $\boldsymbol{v_{\text{in}} \to v_{\text{out}}}$ of capacity $\boldsymbol{c_v}$: edges into $\boldsymbol{v}$ end at $\boldsymbol{v_{\text{in}}}$, edges out start at $\boldsymbol{v_{\text{out}}}$. Correct.**
>
> **(e) An undirected edge $\boldsymbol{uv}$ of capacity $\boldsymbol{c}$ becomes $\boldsymbol{u \to v}$ and $\boldsymbol{v \to u}$ of capacity $\boldsymbol{c}$ each.**
>
> **(f) $\boldsymbol{\infty}$ can be any integer above the sum of the finite capacities.**
>
> **(g) Day $\boldsymbol{i}$ needs 1 driver from the set $\boldsymbol{S_i}$, person $\boldsymbol{j}$ drives at most $\boldsymbol{\ell_j}$ of the $\boldsymbol{m}$ days. Edges $\boldsymbol{s \to p_j}$: $\boldsymbol{\ell_j}$, $\boldsymbol{p_j \to D_i}$: 1 if $\boldsymbol{j \in S_i}$, $\boldsymbol{D_i \to t}$: 1. An assignment exists $\boldsymbol{\iff}$ the max flow is $\boldsymbol{m}$.**

> [!NOTE]
>
> **Q. Disjoint paths. Directed $\boldsymbol{G}$ without parallel edges, every capacity 1. True or false?** *(Berkeley CS170, Stanford CS161)*
>
> **(a) Max flow = the max number of edge-disjoint $\boldsymbol{s}$–$\boldsymbol{t}$ paths.**
>
> **(b) = the fewest edges whose removal leaves no $\boldsymbol{s}$–$\boldsymbol{t}$ path.**
>
> **(c) Ford–Fulkerson takes $\boldsymbol{O(nm)}$ here.**
>
> **(d) $\boldsymbol{G}$ a DAG: every residual capacity stays 0 or 1.**
>
> **(e) Undirected $\boldsymbol{G}$: each edge $\boldsymbol{uv}$ becomes $\boldsymbol{u \to v}$ and $\boldsymbol{v \to u}$. Still right.**
>
> **(f) Alice wants node-disjoint paths and uses the same network. Correct.**
>
> **(g) She splits every $\boldsymbol{v \ne s, t}$ into $\boldsymbol{v_{\text{in}} \to v_{\text{out}}}$ of capacity 1. Correct.**

> [!NOTE]
>
> **Q. Find a max cardinality matching of the bipartite graph below, starting from $\boldsymbol{M = \{1B, 3A, 4E\}}$.** *(slide example)*
>
> <img src="../lec/assets/g11-matching-given.svg" alt="Edges 1A, 1B, 2B, 3A, 3C, 3D, 4B, 4E, 5B, 5E with M = 1B, 3A, 4E" />

> [!NOTE]
>
> **Q. A vertex cover of an undirected graph $\boldsymbol{G = (V, E)}$ is a subset of the vertices which touches every edge—that is, a subset $\boldsymbol{S \subset V}$ such that for each edge $\boldsymbol{\{u, v\} \in E}$, one or both of $\boldsymbol{u, v}$ are in $\boldsymbol{S}$.**
>
> **Show that the problem of finding the minimum vertex cover in a bipartite graph reduces to maximum flow. (Hint: Can you relate this problem to the minimum cut in an appropriate network?)** *(DPV 7.23)*

> [!NOTE]
>
> **Q. A cohort of $\boldsymbol{k}$ spies resident in a certain country needs escape routes in case of an emergency. They will be travelling using the railway system which we can think of as a directed graph $\boldsymbol{G = (V, E)}$ with $\boldsymbol{V}$ being the cities.**
>
> **Each spy $\boldsymbol{i}$ has a starting point $\boldsymbol{s_i \in V}$, all $\boldsymbol{s_i}$'s are distinct. Every spy needs to reach the consulate of a friendly nation; these consulates are in a known set of cities $\boldsymbol{T \subseteq V}$.**
>
> **In order to move undetected, the spies agree that at most $\boldsymbol{c}$ of them should ever pass through any one city. Our goal is to find a set of paths, one of each of the spies (or detect that the requirements cannot be met).**
>
> **Model this problem as a flow network. Specify the vertices, edges and capacities, and show that a maximum flow in your network can be transformed into an optimal solution for the original problem. You do not need to explain how to solve the max-flow instance itself.** *(HW10, 2024 HW10)*

> [!NOTE]
>
> **Q. There are many common variations of the maximum flow problem. Show that these two reduce to the original max-flow problem.** *(DPV 7.18)*
>
> **(a) There are many sources and many sinks, and we wish to maximize the total flow from all sources to all sinks.**
>
> **(b) Each vertex also has a capacity on the maximum flow that can enter it.**

### 6. Karger's Global Min Cut

> [!NOTE]
>
> **Q. Karger's algorithm. $\boldsymbol{G}$ connected, undirected, $\boldsymbol{n}$ nodes. $\boldsymbol{K}$ = a global min cut. Probabilities are over the algorithm's random edges. True or false?** *(Karger tutorial)*
>
> **(a) The output is always a cut of $\boldsymbol{G}$, with all its edges.**
>
> **(b) The output is always a min cut.**
>
> **(c) The output is $\boldsymbol{K}$ $\boldsymbol{\iff}$ no edge of $\boldsymbol{K}$ is ever contracted.**
>
> **(d) With $\boldsymbol{k}$ nodes left, the next edge is in $\boldsymbol{K}$ with probability $\boldsymbol{\le \frac 2k}$.**
>
> **(e) So one run outputs $\boldsymbol{K}$ with probability $\boldsymbol{\ge \frac{2}{n(n - 1)}}$.**
>
> **(f) One run outputs a min cut with probability $\boldsymbol{\ge \frac12}$.**
>
> **(g) $\boldsymbol{n(n - 1)\ln n}$ independent runs all miss $\boldsymbol{K}$ with probability $\boldsymbol{\le \frac{1}{n^2}}$.**
>
> **(h) Karger's algorithm is always correct, only its running time is random.**
>
> **(i) A cut chosen uniformly at random does as well.**

> [!NOTE]
>
> **Q. Counting min cuts. $\boldsymbol{G}$ connected with $\boldsymbol{n}$ nodes, $\boldsymbol{p = \frac{1}{\binom n2}}$, "output" = the cut that one run of Karger's algorithm returns. True or false?** *(Stanford online)*
>
> **(a) A tree has $\boldsymbol{n - 1}$ global min cuts.**
>
> **(b) Every $\boldsymbol{G}$ has at most $\boldsymbol{\binom n2}$ global min cuts.**
>
> **(c) Some $\boldsymbol{G}$ has exactly $\boldsymbol{\binom n2}$.**
>
> **(d) For every $\boldsymbol{G}$ and every min cut $\boldsymbol{(A, B)}$: $\boldsymbol{\Pr[\text{output} = (A, B)] \le p}$.**
>
> **(e) In the $\boldsymbol{n}$-cycle every min cut comes out with probability exactly $\boldsymbol{p}$.**
>
> **(f) Directed graphs, a cut counting the edges that leave $\boldsymbol{A}$: also polynomially many min cuts.**

## Lec 11.2: Knapsack and Subset Sum

### 1. 0/1 Knapsack

> [!NOTE]
>
> **Q. Greedy rules. A rule takes its best item that still fits, and repeats. Sack of size $\boldsymbol{S = 9}$, items $\boldsymbol{(s_i, v_i)}$: $\boldsymbol{(5, 14)}$, $\boldsymbol{(4, 11)}$, $\boldsymbol{(6, 16)}$, $\boldsymbol{(3, 4)}$, $\boldsymbol{(2, 7)}$. True or false?** *(slide question, pre-lecture, Stanford online)*
>
> **(a) The most valuable item first is optimal.**
>
> **(b) The smallest item first is optimal.**
>
> **(c) The best ratio $\boldsymbol{\frac{v_i}{s_i}}$ first is optimal.**
>
> **(d) On every instance, the best ratio first collects at least $\boldsymbol{\frac12\, OPT}$.**
>
> **(e) All sizes equal → the best ratio first is optimal.**
>
> **(f) All values equal → the best ratio first is optimal.**
>
> **(g) All ratios equal → optimal, however ties are broken.**

> [!NOTE]
>
> **Q. The DP. $\boldsymbol{DP[i, X]}$ = the best value of the items $\boldsymbol{1, \dots, i}$ in space $\boldsymbol{X}$. True or false?** *(slides, pre-lecture)*
>
> **(a) Alice uses $\boldsymbol{DP[X]}$ alone: $\boldsymbol{DP[X] = \max_{i:\, s_i \le X}\{v_i + DP[X - s_i]\}}$. Correct.**
>
> **(b) $\boldsymbol{DP[i, X] = \max\{DP[i - 1, X],\ v_i + DP[i - 1, X - s_i]\}}$.**
>
> **(c) Bob sets $\boldsymbol{DP[i, X] = 0}$ for $\boldsymbol{X < 0}$. Correct.**
>
> **(d) The table can be filled row by row or column by column.**
>
> **(e) The value alone needs $\boldsymbol{\Theta(S)}$ space.**
>
> **(f) One array, for $\boldsymbol{i = 1, \dots, n}$ and $\boldsymbol{X = s_i, \dots, S}$ upward: $\boldsymbol{DP[X] = \max\{DP[X],\ v_i + DP[X - s_i]\}}$. Correct.**
>
> **(g) The sizes must be integers, the values need not.**

> [!NOTE]
>
> **Q. Pseudo-polynomial time. In (g) to (i) the DP is memoized, the goal is $\boldsymbol{DP(0, S)}$, $\boldsymbol{DP(n, X) = 0}$, the integers $\boldsymbol{x_0, \dots, x_{n-1}}$ lie between 0 and $\boldsymbol{S}$, and a term with $\boldsymbol{X - x_i}$ is tried only if $\boldsymbol{X \ge x_i}$. True or false?** *(slides, Stanford online, MIT 6.006)*
>
> **(a) $\boldsymbol{\Theta(nS)}$ is polynomial in the input size.**
>
> **(b) It is polynomial when every size is $\boldsymbol{\le n^5}$.**
>
> **(c) Every value $\boldsymbol{\le n^5}$ → knapsack has a polynomial algorithm.**
>
> **(d) $\boldsymbol{\Theta(nS)}$ is polynomial when the numbers are written in unary.**
>
> **(e) Rod cutting's $\boldsymbol{\Theta(n^2)}$ is pseudo-polynomial too.**
>
> **(f) A polynomial algorithm for knapsack would give $\boldsymbol{P = NP}$.**
>
> **(g) $\boldsymbol{DP(i, X) = \max\{DP(i + 1, X) + x_i,}$ $\boldsymbol{DP(i + 1, X - x_i) + x_i^2\}}$ is pseudo-polynomial.**
>
> **(h) $\boldsymbol{\max\{DP(i + 1, S) + x_i,\ DP(0, X - x_i) + x_i^2\}}$ is pseudo-polynomial.**
>
> **(i) $\boldsymbol{\max\{DP(i + 1, X) + x_i,\ DP(i + 1, 0) + x_i^2\}}$ is pseudo-polynomial.**

> [!NOTE]
>
> **Q. $\boldsymbol{S = 4}$, $\boldsymbol{s_1 = 2, v_1 = 1}$, $\boldsymbol{s_2 = 2, v_2 = 1}$, $\boldsymbol{s_3 = 3, v_3 = 5}$. Fill in the table $\boldsymbol{DP[i, X]}$.** *(slide example)*

### 2. Greedy with Ratio 2

> [!NOTE]
>
> **Q. The ratio rule. The items of size $\boldsymbol{> S}$ are removed. $\boldsymbol{G}$ = the value the best-ratio-first rule collects, $\boldsymbol{B}$ = the value of the best single item, $\boldsymbol{ALG = \max\{G, B\}}$. $\boldsymbol{k}$ = the first item the rule skips, $\boldsymbol{L}$ = the items before it, of total value $\boldsymbol{v(L)}$ and total size $\boldsymbol{s(L)}$. True or false?** *(pre-lecture, slides, Stanford online)*
>
> **(a) $\boldsymbol{G \ge \frac12\, OPT}$ on every instance.**
>
> **(b) $\boldsymbol{OPT < v(L) + v_k}$.**
>
> **(c) $\boldsymbol{v(L) + v_k \le G + B \le 2\, ALG}$.**
>
> **(d) So $\boldsymbol{ALG \ge \frac12\, OPT}$, in $\boldsymbol{O(n \log n)}$.**
>
> **(e) In fact $\boldsymbol{ALG \ge \frac23\, OPT}$ on every instance.**
>
> **(f) Every size $\boldsymbol{\le \frac S5}$ → the items before $\boldsymbol{k}$ are worth more than $\boldsymbol{\frac45\, OPT}$.**

### 3. Minimum Size Knapsack

> [!NOTE]
>
> **Q. Knapsack by value. $\boldsymbol{M[i, v]}$ = the least size of a set of the items $\boldsymbol{1, \dots, i}$ with value $\boldsymbol{\ge v}$. $\boldsymbol{V = \sum_{i=1}^{n} v_i}$. True or false?** *(slides, Berkeley CS170)*
>
> **(a) $\boldsymbol{M[i, v] = \min\{M[i - 1, v],\ M[i - 1, v - v_i] + s_i\}}$.**
>
> **(b) $\boldsymbol{M[0, v] = 0}$ for every $\boldsymbol{v}$.**
>
> **(c) $\boldsymbol{OPT = \max\{v : M[n, v] \le S\}}$.**
>
> **(d) $\boldsymbol{\Theta(nV)}$ is polynomial.**
>
> **(e) The values must be integers, the sizes need not.**
>
> **(f) The least space is $\boldsymbol{\Theta(V)}$.**

### 4. Knapsack with Repetition

> [!NOTE]
>
> **Q. With repetition. Any number of copies of each item type. $\boldsymbol{DP[X]}$ = the best value in space $\boldsymbol{X}$. True or false?** *(slide exercise, DPV section 6.4, Berkeley CS170)*
>
> **(a) The subproblem needs the prefix index $\boldsymbol{i}$.**
>
> **(b) $\boldsymbol{DP[X] = \max\{DP[X - 1],\ \max_{i:\, s_i \le X}(DP[X - s_i] + v_i)\}}$.**
>
> **(c) It takes $\boldsymbol{O(nS)}$.**
>
> **(d) The best ratio first, as many copies as fit, is optimal now.**
>
> **(e) $\boldsymbol{DP[X]}$ is the longest path $\boldsymbol{0 \rightsquigarrow X}$ in a DAG.**
>
> **(f) A type $\boldsymbol{n + 1}$ is added to a finished table $\boldsymbol{DP}$. Alice: $\boldsymbol{DP'[X] = \max\{DP[X],\ DP[X - s_{n+1}] + v_{n+1}\}}$. Correct.**
>
> **(g) With $\boldsymbol{DP'}$ on the right, one pass of $\boldsymbol{O(S)}$ is enough.**

> [!NOTE]
>
> **Q. Solve the integer knapsack problem with repetitions. We are given a set of item types $\boldsymbol{1, \dots, n}$, and a knapsack of size $\boldsymbol{S}$. We can choose multiple items of the same type. Type $\boldsymbol{i}$ has size $\boldsymbol{s_i}$ and value $\boldsymbol{v_i}$. Maximize the total value.**
>
> **Hint: relate $\boldsymbol{DP[X]}$ with $\boldsymbol{DP[X - 1]}$, $\boldsymbol{DP[X - s_i] + v_i}$.** *(slide exercise)*

> [!NOTE]
>
> **Q. A sack of size $\boldsymbol{S = 10}$, items 1 to 4 of size 6, 3, 4, 2 and value 30, 14, 16, 9.** *(DPV section 6.4 example)*
>
> **(a) The best value with unlimited quantities of each item?**
>
> **(b) With one of each item?**

### 5. Subset Sum and Balanced Partition

> [!NOTE]
>
> **Q. Subset sum. $\boldsymbol{SP[1..j, X]}$ = 1 if some of $\boldsymbol{k_1, \dots, k_j}$ sum to exactly $\boldsymbol{X}$, else 0. True or false?** *(slide question, CS3001 tutorial, DPV 6.17–6.19)*
>
> **(a) $\boldsymbol{SP[1..j, X] = \max\{SP[1..j - 1, X],\ SP[1..j - 1, X - k_j]\}}$.**
>
> **(b) $\boldsymbol{SP[1..j, 0] = 0}$.**
>
> **(c) It takes $\boldsymbol{O(nD)}$, pseudo-polynomial.**
>
> **(d) The walk back from $\boldsymbol{(n, D)}$, taking $\boldsymbol{k_j}$ only when $\boldsymbol{SP[1..j - 1, X] = 0}$, returns the fewest numbers.**
>
> **(e) The fewest numbers of sum $\boldsymbol{X}$: $\boldsymbol{C[1..j, X] =}$ $\boldsymbol{\min\{C[1..j - 1, X],\ 1 + C[1..j - 1, X - k_j]\}}$.**
>
> **(f) Unlimited copies of each number $\boldsymbol{k_i \ge 1}$: $\boldsymbol{T[X] = \bigvee_{i:\, k_i \le X} T[X - k_i]}$, $\boldsymbol{T[0]}$ true.**

> [!NOTE]
>
> **Q. Balanced partition. Split $\boldsymbol{k_1, \dots, k_n}$ into 2 sides, $\boldsymbol{M = \sum_{i=1}^{n} k_i}$, $\boldsymbol{d}$ = the difference of the 2 sums. True or false?** *(slide question, pre-lecture)*
>
> **(a) A side of sum $\boldsymbol{X}$ gives $\boldsymbol{d = \lvert M - 2X \rvert}$.**
>
> **(b) The best $\boldsymbol{d}$ is always 0 or 1.**
>
> **(c) Alice takes the numbers, largest first, and puts each on the lighter side. The least $\boldsymbol{d}$.**
>
> **(d) Bob solves subset sum from scratch for $\boldsymbol{D = \lfloor \frac M2 \rfloor}$, then $\boldsymbol{D - 1}$, … until one is True. Needed.**
>
> **(e) The answer: the largest $\boldsymbol{X \le \lfloor \frac M2 \rfloor}$ with $\boldsymbol{SP[1..n, X] = 1}$, and $\boldsymbol{d = M - 2X}$.**
>
> **(f) It takes $\boldsymbol{O(nM)}$, pseudo-polynomial.**
>
> **(g) It is a 0/1 knapsack with $\boldsymbol{s_i = v_i = k_i}$ and $\boldsymbol{S = \lfloor \frac M2 \rfloor}$.**

> [!NOTE]
>
> **Q. Subset sum (SP). We are given integers $\boldsymbol{k_1, \dots, k_n \ge 0}$ and an integer $\boldsymbol{D}$. Is there a subset of them that sums to $\boldsymbol{D}$?** *(slide question)*
>
> **(a) Write the DP equations for SP. Very similar to knapsack problem. Can you guess them?**
>
> **(b) Complexity?**

> [!NOTE]
>
> **Q. Solve BP (balanced partition) for item sizes 1, 2, 3, 4: partition them into 2 sets $\boldsymbol{S_1}$, $\boldsymbol{S_2}$ whose total sizes differ by the least $\boldsymbol{d}$.** *(slide exercise)*

### 6. More Constraints

> [!NOTE]
>
> **Q. Two knapsacks and other constraints. Items $\boldsymbol{(s_i, v_i)}$. In (a) to (d): knapsacks of sizes $\boldsymbol{W_1}$ and $\boldsymbol{W_2}$, each item in at most one of them. True or false?** *(Stanford online)*
>
> **(a) Alice fills the first knapsack optimally, then the second with the items left. Optimal.**
>
> **(b) Bob fills one knapsack of size $\boldsymbol{W_1 + W_2}$, then splits its items. Optimal.**
>
> **(c) $\boldsymbol{DP[i, x, y]}$: item $\boldsymbol{i}$ out, in the first, or in the second. $\boldsymbol{\Theta(nW_1W_2)}$.**
>
> **(d) $\boldsymbol{m}$ knapsacks, $\boldsymbol{m}$ up to $\boldsymbol{n}$: the same idea is polynomial in $\boldsymbol{n}$ and the largest number.**
>
> **(e) At most $\boldsymbol{\ell}$ items: one more index $\boldsymbol{t}$, $\boldsymbol{O(n \ell S)}$.**
>
> **(f) The sack exactly full: only the initial conditions change.**

> [!NOTE]
>
> **Q. Given an unlimited supply of coins of denominations $\boldsymbol{x_1, x_2, \dots, x_n}$, we wish to make change for a value $\boldsymbol{v}$; that is, we wish to find a set of coins whose total value is $\boldsymbol{v}$. This might not be possible: for instance, if the denominations are 5 and 10 then we can make change for 15 but not for 12.** *(DPV 6.17–6.19)*
>
> **(a) Give an $\boldsymbol{O(nv)}$ dynamic-programming algorithm for the following problem. Question: Is it possible to make change for $\boldsymbol{v}$ using coins of denominations $\boldsymbol{x_1, \dots, x_n}$?**
>
> **(b) Consider the following variation: you are given denominations $\boldsymbol{x_1, x_2, \dots, x_n}$, and you want to make change for a value $\boldsymbol{v}$, but you are allowed to use each denomination at most once. For instance, if the denominations are 1, 5, 10, 20, then you can make change for $\boldsymbol{16 = 1 + 15}$ and for $\boldsymbol{31 = 1 + 10 + 20}$ but not for 40 (because you can't use 20 twice).**
>
> **Can you make change for $\boldsymbol{v}$, using each denomination $\boldsymbol{x_i}$ at most once? Show how to solve this problem in time $\boldsymbol{O(nv)}$.**
>
> > ❌ $16 = 1 + 15$: 15 is not a denomination, $16 = 1 + 5 + 10$.
>
> **(c) Here is yet another variation: given an unlimited supply of coins again, we wish to make change for a value $\boldsymbol{v}$ using at most $\boldsymbol{k}$ coins; that is, we wish to find a set of $\boldsymbol{\le k}$ coins whose total value is $\boldsymbol{v}$. This might not be possible: for instance, if the denominations are 5 and 10 and $\boldsymbol{k = 6}$, then we can make change for 55 but not for 65.**
>
> **Give an efficient dynamic-programming algorithm for the following problem. Question: Is it possible to make change for $\boldsymbol{v}$ using at most $\boldsymbol{k}$ coins, of denominations $\boldsymbol{x_1, \dots, x_n}$?**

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

## Lec 12: P, NP and Reductions

### 1. NP and Certificates

> [!NOTE]
>
> **Q. Certificates. A decision problem is in NP when every YES input has a certificate that is checked in polynomial time. True or false?** *(slides, pre-lecture)*
>
> **(a) TSP with a budget $\boldsymbol{b}$ is in NP.**
>
> **(b) Partition: a NO answer has a short certificate too.**
>
> **(c) Every problem in P is in NP.**
>
> **(d) NP stands for "not polynomial".**
>
> **(e) Every problem in NP is solvable.**
>
> **(f) HALTING is in NP.**
>
> **(g) Knapsack's $\boldsymbol{\Theta(nS)}$ DP puts Knapsack in P.**

> [!NOTE]
>
> **Q. Partition: can you split the jobs between two machines so that both finish at the same time? That means finding a subset of jobs summing to exactly $\boldsymbol{\frac S2}$, where $\boldsymbol{S}$ is their sum. From the Knapsack lecture you know a dynamic program for this. It fills a table of about $\boldsymbol{n \times \frac S2}$ entries, so it runs in $\boldsymbol{O(nS)}$ time.** *(pre-lecture)*
>
> **(a) We look at a growing family: $\boldsymbol{n}$ jobs, each duration written with $\boldsymbol{n}$ bits. The input has $\boldsymbol{N = n^2}$ bits.**
>
> **In the worst case, roughly how many steps does the $\boldsymbol{O(nS)}$ algorithm take on such an input, as a function of $\boldsymbol{n}$? Is that polynomial in the input size $\boldsymbol{N}$?**
>
> **(b) Jobs 3, 1, 1, 2, 2, 1. A colleague says: "YES, put jobs 3 and 2 on one machine." How many steps does it take you to check this claim, as a function of $\boldsymbol{n}$?**
>
> **(c) Jobs 3, 3, 3, 1, with $\boldsymbol{S = 10}$ and target 5. A colleague says: "NO, it's impossible." What short piece of evidence could your colleague hand you so that you can verify "NO" as quickly as you verified the YES?**
>
> **(d) Is Partition decidable? If yes, describe an algorithm that always finishes, and say roughly how many steps it needs in the worst case.**
>
> **(e) Your boss asks for a tool called HALTING. You give it any program $\boldsymbol{P}$ and an input $\boldsymbol{X}$. It must answer YES if $\boldsymbol{P}$ eventually stops on $\boldsymbol{X}$, and NO if $\boldsymbol{P}$ runs forever.**
>
> **Why isn't "just run $\boldsymbol{P}$ on $\boldsymbol{X}$ and watch what happens" an algorithm for HALTING?**

> [!NOTE]
>
> **Q. Show that for any problem $\boldsymbol{\Pi}$ in NP, there is an algorithm which solves $\boldsymbol{\Pi}$ in time $\boldsymbol{O(2^{p(n)})}$, where $\boldsymbol{n}$ is the size of the input instance and $\boldsymbol{p(n)}$ is a polynomial (which may depend on $\boldsymbol{\Pi}$).** *(DPV 8.17, MIT 6.006 Fall 2011 final)*

### 2. Decision, Search, Optimization

> [!NOTE]
>
> **Q. From YES / NO to a solution. $\boldsymbol{D}$ = a polynomial procedure that only answers YES / NO: for TSP with a budget $\boldsymbol{b}$ in (a) to (c), for Rudrata path in (d) to (f), for SAT in (g). $\boldsymbol{W}$ = the sum of all distances. True or false?** *(HW11, DPV 8.1, DPV 8.2)*
>
> **(a) A polynomial algorithm for TSP-OPT, which returns a shortest tour, gives one for TSP with a budget.**
>
> **(b) Alice asks $\boldsymbol{D}$ for $\boldsymbol{b = 0, 1, 2, \dots}$ until YES. Polynomially many calls.**
>
> **(c) Binary search on $\boldsymbol{b \in [0, W]}$ finds the optimum with polynomially many calls.**
>
> **(d) Bob keeps the edges $\boldsymbol{e}$ with $\boldsymbol{D(G - e)}$ = NO, each tested on the whole $\boldsymbol{G}$. A Rudrata path.**
>
> **(e) Delete each edge in turn, for good when the answer stays YES. The edges left are a Rudrata path.**
>
> **(f) That takes $\boldsymbol{\lvert E \rvert + 1}$ calls of $\boldsymbol{D}$.**
>
> **(g) $\boldsymbol{D}$ for SAT gives satisfying values with $\boldsymbol{n + 1}$ calls.**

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

> [!NOTE]
>
> **Q. Search versus decision. Suppose you have a procedure which runs in polynomial time and tells you whether or not a graph has a Rudrata path (but does not return such a path). Show that you can use it to develop a polynomial-time algorithm for RUDRATA PATH (which returns the actual path, if it exists). Note that Rudrata path is same as Hamiltonian path.** *(HW11, DPV 8.2, 2024 HW11)*

### 3. The Classes

> [!NOTE]
>
> **Q. The classes. True or false?** *(slide question, MIT 6.006, Berkeley CS170)*
>
> **(a) $\boldsymbol{\text{P} \subseteq \text{NP} \subseteq \text{EXP}}$.**
>
> **(b) A problem with only exponential algorithms so far is intractable.**
>
> **(c) Every NP-hard problem is in NP.**
>
> **(d) A polynomial algorithm for one problem in NP gives one for 3-SAT.**
>
> **(e) A polynomial algorithm for one NP-complete problem gives $\boldsymbol{\text{P} = \text{NP}}$.**
>
> **(f) $\boldsymbol{\text{P} = \text{NP}}$ → every problem in NP is NP-complete.**
>
> **(g) $\boldsymbol{\text{P} \ne \text{NP}}$ → every problem in NP reduces to every other problem in NP.**
>
> **(h) Every problem in P reduces to 3-SAT.**
>
> **(i) $\boldsymbol{\text{P} \ne \text{NP}}$ has been proved.**

> [!NOTE]
>
> **Q. Given a program $\boldsymbol{P}$ and input $\boldsymbol{X}$, does $\boldsymbol{P}$ halt or not on $\boldsymbol{X}$? $\boldsymbol{H(P, X)}$ = Yes or No.** *(slide exercise)*
>
> **(a) Is the Halting Problem NP-hard?**
>
> **(b) Is the Halting Problem in NP?**

### 4. Reductions

> [!NOTE]
>
> **Q. The direction of a reduction. $\boldsymbol{P \le_p Q}$: an algorithm for $\boldsymbol{Q}$ solves $\boldsymbol{P}$, with polynomial extra work. True or false?** *(slides, pre-lecture, Berkeley CS170)*
>
> **(a) $\boldsymbol{P \le_p Q}$ and $\boldsymbol{Q \in \text{P}}$ → $\boldsymbol{P \in \text{P}}$.**
>
> **(b) $\boldsymbol{P \le_p Q}$ and $\boldsymbol{P \in \text{P}}$ → $\boldsymbol{Q \in \text{P}}$.**
>
> **(c) $\boldsymbol{P \le_p Q}$ and $\boldsymbol{P}$ NP-hard → $\boldsymbol{Q}$ NP-hard.**
>
> **(d) $\boldsymbol{P \le_p Q}$ and $\boldsymbol{Q}$ NP-hard → $\boldsymbol{P}$ NP-hard.**
>
> **(e) Partition is known to be hard. Alice shows Knapsack $\boldsymbol{\le_p}$ Partition: Knapsack is hard.**
>
> **(f) Bob: $\boldsymbol{s_i = v_i = k_i}$, $\boldsymbol{S = V = \frac M2}$, and NO for odd $\boldsymbol{M}$. This shows Partition $\boldsymbol{\le_p}$ Knapsack.**
>
> **(g) It is enough that YES inputs go to YES inputs.**
>
> **(h) 3-equicoloring: a 3-coloring of $\boldsymbol{3n}$ vertices with $\boldsymbol{n}$ per color. Carol reduces it to Clique: $\boldsymbol{G'}$ has a vertex per independent $\boldsymbol{n}$-subset of $\boldsymbol{V}$. Valid.**
>
> **(i) To prove a search problem $\boldsymbol{X}$ NP-complete, 3-SAT $\boldsymbol{\le_p X}$ is enough.**

> [!NOTE]
>
> **Q. Partition, an assumed "hard" problem: given a set of $\boldsymbol{n}$ numbers $\boldsymbol{\{s_1, \dots, s_n\}}$ summing to $\boldsymbol{S}$, is there a subset of numbers summing to $\boldsymbol{\frac S2}$?**
>
> **Knapsack (decision version): can I fill a knapsack of size $\boldsymbol{B}$ with items from the set $\boldsymbol{(b_i, v_i)}$, $\boldsymbol{i = 1, \dots, n}$, and get value $\boldsymbol{\ge V}$?**
>
> **Suppose we have an algorithm for Knapsack. Want to use it to solve Partition. How?** *(slide question, pre-lecture)*

> [!NOTE]
>
> **Q. The famous Partition problem is believed to have no polynomial-time algorithm. Your boss's problem is Knapsack, and you just showed Partition $\boldsymbol{\le_p}$ Knapsack.** *(pre-lecture)*
>
> **(a) Can you now tell your boss, with good justification, that Knapsack is hard too? Why?**
>
> **(b) Partition is known to be NP-complete. Take ANY problem $\boldsymbol{X}$ in NP, say some scheduling or packing puzzle.**
>
> **Every such $\boldsymbol{X}$ reduces to Partition, and Partition reduces to Knapsack. Does $\boldsymbol{X}$ reduce to Knapsack? How would you do it?**
>
> **(c) Suppose tomorrow someone finds a polynomial-time algorithm for Knapsack. What follows for Partition, and what follows for every other problem in NP?**

### 5. SAT, Independent Set, Clique, Vertex Cover

> [!NOTE]
>
> **Q. 3-SAT to independent set. The graph of a formula $\boldsymbol{\phi}$ with $\boldsymbol{m}$ clauses: a node per literal of each clause, an edge between any 2 literals of one clause and between every $\boldsymbol{x_i}$ and every $\boldsymbol{\bar x_i}$. True or false?** *(slides)*
>
> **(a) $\boldsymbol{\phi}$ is satisfiable $\boldsymbol{\iff}$ the graph has $\boldsymbol{m}$ independent nodes.**
>
> **(b) The edges between $\boldsymbol{x_i}$ and $\boldsymbol{\bar x_i}$ can be left out.**
>
> **(c) The edges inside a clause can be left out.**
>
> **(d) $\boldsymbol{m}$ independent nodes hold exactly one node of each clause.**
>
> **(e) The reduction is polynomial.**
>
> **(f) So K-GIS is NP-complete.**

> [!NOTE]
>
> **Q. Independent set, clique, vertex cover. $\boldsymbol{G = (V, E)}$, and $\boldsymbol{\bar G}$ is its complement. True or false?** *(slides, Berkeley CS170)*
>
> **(a) $\boldsymbol{S}$ is independent in $\boldsymbol{G}$ $\boldsymbol{\iff}$ $\boldsymbol{S}$ is a clique in $\boldsymbol{\bar G}$.**
>
> **(b) $\boldsymbol{S}$ is independent $\boldsymbol{\iff}$ $\boldsymbol{V \setminus S}$ is a vertex cover.**
>
> **(c) An independent set of size $\boldsymbol{K}$ exists $\boldsymbol{\iff}$ a vertex cover of size $\boldsymbol{\lvert V \rvert - K}$ exists.**
>
> **(d) $\boldsymbol{C}$ is a vertex cover of $\boldsymbol{G}$ $\boldsymbol{\iff}$ $\boldsymbol{V \setminus C}$ is a clique of $\boldsymbol{G}$.**
>
> **(e) Every connected graph has a maximum independent set that is also a vertex cover.**
>
> **(f) A maximum independent set and a minimum vertex cover have $\boldsymbol{\lvert V \rvert}$ vertices together.**
>
> **(g) A polynomial algorithm for Vertex cover gives one for Clique.**

> [!NOTE]
>
> **Q. Clique on graphs of degree at most 3. CLIQUE-3 asks whether a graph in which every vertex has degree $\boldsymbol{\le 3}$ has a clique of size $\boldsymbol{g}$. VC-3, vertex cover on such graphs, is NP-complete. True or false?** *(DPV 8.4, MIT 6.046)*
>
> **(a) CLIQUE-3 is in NP.**
>
> **(b) Alice: "CLIQUE-3 $\boldsymbol{\le_p}$ CLIQUE with the same $\boldsymbol{(G, g)}$, so CLIQUE-3 is NP-complete."**
>
> **(c) Bob: "VC-3 $\boldsymbol{\le_p}$ CLIQUE-3: keep $\boldsymbol{G}$ and ask for a clique of size $\boldsymbol{\lvert V \rvert - b}$, as $\boldsymbol{V \setminus C}$ is a clique."**
>
> **(d) A clique in such a graph has at most 4 vertices.**
>
> **(e) CLIQUE-3 is solved in $\boldsymbol{O(\lvert V \rvert^4)}$.**
>
> **(f) So every special case of an NP-hard problem is NP-hard.**
>
> **(g) Independent set on graphs of degree $\boldsymbol{\le 3}$ is NP-complete.**

> [!NOTE]
>
> **Q. A clique and an independent set. CIS asks whether $\boldsymbol{G}$ has a clique of size $\boldsymbol{k}$ and an independent set of size $\boldsymbol{k}$, for $\boldsymbol{2 \le k \le \lvert V \rvert}$. True or false?** *(DPV 8.14)*
>
> **(a) CIS is in NP.**
>
> **(b) Alice reduces CIS to CLIQUE to show that CIS is NP-hard.**
>
> **(c) Bob: $\boldsymbol{G}$ has a $\boldsymbol{k}$-clique $\boldsymbol{\iff}$ $\boldsymbol{(G, k)}$ is a YES of CIS.**
>
> **(d) Carol: $\boldsymbol{G'}$ = $\boldsymbol{G}$ + $\boldsymbol{k}$ isolated vertices. $\boldsymbol{G}$ has a $\boldsymbol{k}$-clique $\boldsymbol{\iff}$ $\boldsymbol{(G', k)}$ is a YES of CIS.**
>
> **(e) $\boldsymbol{G'}$ is built in polynomial time.**
>
> **(f) So CIS is NP-complete.**

> [!NOTE]
>
> **Q. $\boldsymbol{G}$ has 6 vertices and the edges $\boldsymbol{ab, bc, cd, de, ef, fa, bf, ce}$.**
>
> <img src="../lec/assets/g12-cast.svg" alt="Graph G: the triangles a, b, f and c, d, e, joined by the edges bc and fe" />
>
> **What is the size of the largest clique in $\boldsymbol{G}$, and of the largest independent set?** *(pre-lecture)*

### 6. Hamiltonian Path, Hamiltonian Cycle, TSP

> [!NOTE]
>
> **Q. Hamiltonian path, Hamiltonian cycle, TSP. $\boldsymbol{HP}$, $\boldsymbol{HC}$ = a procedure that decides Hamiltonian path, Hamiltonian cycle. $\boldsymbol{G}$ is undirected with $\boldsymbol{n \ge 3}$ vertices. True or false?** *(slides)*
>
> **(a) A Hamiltonian cycle in $\boldsymbol{G}$ → a Hamiltonian path in $\boldsymbol{G}$.**
>
> **(b) A Hamiltonian path in $\boldsymbol{G}$ → a Hamiltonian cycle in $\boldsymbol{G}$.**
>
> **(c) Alice decides Hamiltonian path by returning $\boldsymbol{HC(G)}$.**
>
> **(d) Bob decides Hamiltonian path: he adds a vertex $\boldsymbol{x}$ joined to every vertex and returns $\boldsymbol{HC}$ of the new graph.**
>
> **(e) Carol decides Hamiltonian cycle by returning $\boldsymbol{HP(G)}$.**
>
> **(f) Dan decides Hamiltonian cycle: he picks one edge $\boldsymbol{(u, v)}$, hangs a leaf at $\boldsymbol{u}$ and at $\boldsymbol{v}$, and returns $\boldsymbol{HP}$ of the new graph.**
>
> **(g) He repeats it for every edge: YES if any call is YES. Correct.**
>
> **(h) Weights 1 on $\boldsymbol{E}$ and 2 off $\boldsymbol{E}$: $\boldsymbol{G}$ has a Hamiltonian cycle $\boldsymbol{\iff}$ a tour of cost $\boldsymbol{\le n}$ exists.**

> [!NOTE]
>
> **Q. DHC (directed Hamiltonian cycle) is known to be NP-complete. Show that UHC (undirected Hamiltonian cycle) is NP-complete.** *(pre-lecture)*
>
> **(a) To show that UHC is NP-complete, what TWO things must we prove?**
>
> **(b) DHC is known to be hard. To show that UHC is NP-hard, do we reduce DHC to UHC (DHC $\boldsymbol{\le_p}$ UHC) or UHC to DHC (UHC $\boldsymbol{\le_p}$ DHC)? Why?**
>
> **(c) $\boldsymbol{D_1}$ has the arcs $\boldsymbol{1 \to 2}$, $\boldsymbol{2 \to 3}$, $\boldsymbol{3 \to 4}$, $\boldsymbol{1 \to 4}$. $\boldsymbol{D_2}$ has the arcs $\boldsymbol{1 \to 2}$, $\boldsymbol{2 \to 3}$, $\boldsymbol{3 \to 4}$, $\boldsymbol{4 \to 1}$.**
>
> **The simplest translation: ignore the arrows, so each arc becomes an undirected edge. A "UHC box" means a hypothetical program that answers UHC instantly for any undirected graph.**
>
> <img src="../lec/assets/g12-d1-d2.svg" alt="D1 and D2 on 1, 2, 3, 4: both with the arcs 1 to 2, 2 to 3, 3 to 4, plus 1 to 4 in D1 and 4 to 1 in D2" />
>
> **What graph do $\boldsymbol{D_1}$ and $\boldsymbol{D_2}$ each become, what does the UHC box answer for it, and what are the correct answers for $\boldsymbol{D_1}$ and $\boldsymbol{D_2}$ (does each have a directed Hamiltonian cycle)?**
>
> **(d) How would you split each vertex $\boldsymbol{v}$ into pieces so that arrows can be encoded?**
>
> **(e) If $\boldsymbol{D}$ has $\boldsymbol{n}$ vertices and $\boldsymbol{m}$ arcs, how many vertices and edges does $\boldsymbol{G'}$ have, and why can we build it quickly?**

### 7. Coloring

> [!NOTE]
>
> **Q. Coloring. 3-coloring is NP-complete. $\boldsymbol{G}$ has $\boldsymbol{n}$ vertices. True or false?** *(slides, HW11, Berkeley CS170)*
>
> The gadget of (h), with inputs $x$, $y$, $z$ and its output joined to F and N:
>
> <img src="../lec/assets/lec12.1-gadget.png" alt="The gadget graph: x and y feed a triangle, its third node and z feed a second triangle, whose third node is joined to F and N" style="zoom:25%;" />
>
> **(a) 2-coloring is in P.**
>
> **(b) To show that 8-coloring is NP-hard, reduce 8-coloring to 3-coloring.**
>
> **(c) Alice: $\boldsymbol{G'}$ = $\boldsymbol{G}$ + 5 isolated vertices. $\boldsymbol{G}$ is 3-colorable $\boldsymbol{\iff}$ $\boldsymbol{G'}$ is 8-colorable.**
>
> **(d) Bob: $\boldsymbol{G'}$ = $\boldsymbol{G}$ + a separate clique $\boldsymbol{K_5}$. The $\boldsymbol{\iff}$ of (c) holds.**
>
> **(e) Carol: $\boldsymbol{G'}$ = $\boldsymbol{G}$ + $\boldsymbol{K_5}$, every vertex of $\boldsymbol{G}$ joined to every vertex of $\boldsymbol{K_5}$. The $\boldsymbol{\iff}$ of (c) holds.**
>
> **(f) $\boldsymbol{(n - 1)}$-coloring is in P.**
>
> **(g) So $\boldsymbol{k}$-coloring is in P for every fixed $\boldsymbol{k}$.**
>
> **(h) In the gadget of 3-SAT $\boldsymbol{\le_p}$ 3-coloring, the inputs F, F, F allow no 3-coloring.**
>
> **(i) A 3-coloring of the formula's graph gives each variable one value.**

> [!NOTE]
>
> **Q. Reduce the 3-coloring problem to the $\boldsymbol{k}$-coloring problem for any $\boldsymbol{k > 3}$. For example, show how to reduce the 3-coloring problem to the 8-coloring problem.**
>
> **Hint: We want to solve the 3-coloring problem on a specific graph $\boldsymbol{G}$ by being able to solve the 8-coloring problem on an arbitrary graph $\boldsymbol{G'}$.**
>
> **Given $\boldsymbol{G}$, how do we define $\boldsymbol{G'}$ s.t., if $\boldsymbol{G'}$ can be colored with 8 colors, then $\boldsymbol{G}$ can be colored by 3 colors?**
>
> **Construct $\boldsymbol{G'}$ by connecting appropriately the original graph $\boldsymbol{G}$ with a complete graph of size $\boldsymbol{k - 3}$ (i.e., a $\boldsymbol{K_5}$ clique if $\boldsymbol{k = 8}$). This new graph will need $\boldsymbol{k}$ colors if the original graph needs 3.** *(HW11, 2024 HW11)*

### 8. Generalization and Special Cases

> [!NOTE]
>
> **Q. Special cases and relatives. True or false?** *(P NP tutorial, MIT 6.046, Berkeley CS170)*
>
> **(a) $\boldsymbol{Q}$ generalizes an NP-complete $\boldsymbol{P}$, and $\boldsymbol{Q}$ is in NP → $\boldsymbol{Q}$ is NP-complete.**
>
> **(b) Every special case of an NP-hard problem is NP-hard.**
>
> **(c) 3-SAT on formulas whose number of clauses is a power of 2 is NP-complete.**
>
> **(d) "Is there a spanning tree with every degree $\boldsymbol{\le 2}$?" is in P, like the MST.**
>
> **(e) The longest simple path in an undirected graph is NP-hard.**
>
> **(f) The longest path in a DAG is NP-hard.**
>
> **(g) A path through every edge exactly once is NP-hard to find.**
>
> **(h) Set cover generalizes vertex cover.**

> [!NOTE]
>
> **Q. The $\boldsymbol{k}$-SPANNING TREE problem. Input: An undirected graph $\boldsymbol{G = (V, E)}$. Output: A spanning tree of $\boldsymbol{G}$ in which each node has degree $\boldsymbol{\le k}$, if such a tree exists. Show that for any $\boldsymbol{k \ge 2}$:**
>
> **(Hint: Start with $\boldsymbol{k = 2}$ and consider the relation between this problem and RUDRATA PATH, i.e., Hamiltonian path.)** *(P NP tutorial, DPV 8.12)*
>
> **(a) $\boldsymbol{k}$-SPANNING TREE is a search problem, i.e., it is in NP.**
>
> **(b) $\boldsymbol{k}$-SPANNING TREE is NP-complete.**

> [!NOTE]
>
> **Q. Prove by a generalization argument that the next problems are NP-complete (the proof that they are in NP is omitted).** *(P NP tutorial, DPV 8.10)*
>
> **(a) SUBGRAPH ISOMORPHISM: Given as input two undirected graphs $\boldsymbol{G}$ and $\boldsymbol{H}$, determine whether $\boldsymbol{H}$ is a subgraph of $\boldsymbol{G}$ (that is, whether by deleting certain vertices and edges of $\boldsymbol{G}$ we obtain a graph that is, up to renaming of vertices, identical to $\boldsymbol{H}$), and if so, return the corresponding mapping of $\boldsymbol{V(H)}$ into $\boldsymbol{V(G)}$.**
>
> **(b) LONGEST PATH: Given a graph $\boldsymbol{G}$ and an integer $\boldsymbol{g}$, find in $\boldsymbol{G}$ a simple path of length $\boldsymbol{g}$.**
>
> **(c) MAX SAT: Given a CNF formula and an integer $\boldsymbol{g}$, find a truth assignment that satisfies at least $\boldsymbol{g}$ clauses.**
>
> **(d) DENSE SUBGRAPH: Given a graph and two integers $\boldsymbol{a}$ and $\boldsymbol{b}$, find a set of $\boldsymbol{a}$ vertices of $\boldsymbol{G}$ such that there are at least $\boldsymbol{b}$ edges between them.**
>
> **(e) SPARSE SUBGRAPH: Given a graph and two integers $\boldsymbol{a}$ and $\boldsymbol{b}$, find a set of $\boldsymbol{a}$ vertices of $\boldsymbol{G}$ such that there are at most $\boldsymbol{b}$ edges between them.**
>
> **(f) SET COVER: Given a set $\boldsymbol{X}$, an integer $\boldsymbol{k}$, and a collection of subsets $\boldsymbol{S_i}$ of $\boldsymbol{X}$, the problem is to identify if there exists a collection of $\boldsymbol{k}$ or less subsets whose union is $\boldsymbol{X}$.**

## Lec 13.0: Coping with NP-Completeness

### 1. Coping with NP-Completeness

> [!NOTE]
>
> **Q. An NP-complete problem. $\boldsymbol{\Pi}$ is NP-complete, and you have to solve it. True or false?** *(slides, Stanford online, Berkeley CS170)*
>
> **(a) There is no point in trying to solve the instances of $\boldsymbol{\Pi}$ that matter to you.**
>
> **(b) Thousands of scientists have also failed to find a polynomial algorithm for $\boldsymbol{\Pi}$.**
>
> **(c) Do not aim at an algorithm that is exact and polynomial on every instance.**
>
> **(d) Backtracking solves every problem in NP in polynomial time.**
>
> **(e) DP only gives exact algorithms, so it is no use for $\boldsymbol{\Pi}$.**
>
> **(f) An approximation algorithm is polynomial and within a guaranteed factor of $\boldsymbol{OPT}$.**
>
> **(g) Local search gives the same kind of guarantee.**

### 2. Backtracking

> [!NOTE]
>
> **Q. Backtracking for SAT. Choose a subproblem with a smallest clause, expand it on a variable of that clause, value 0 first. $\boldsymbol{n}$ variables, $\boldsymbol{m}$ clauses. True or false?** *(slides, DPV 9.1)*
>
> **(a) Setting $\boldsymbol{x = 1}$ removes every clause that contains $\boldsymbol{\bar x}$.**
>
> **(b) A subproblem with an empty clause fails.**
>
> **(c) A subproblem with no clause left succeeds.**
>
> **(d) Backtracking tests all $\boldsymbol{2^n}$ assignments of every formula.**
>
> **(e) In the worst case it creates $\boldsymbol{O(2^n)}$ subproblems.**
>
> **(f) A singleton clause $\boldsymbol{(z)}$ is a good clause to expand on.**
>
> **(g) On 2SAT this rule makes it polynomial.**
>
> **(h) On 3SAT it is polynomial for the same reason.**

> [!NOTE]
>
> **Q. A vertex cover of size at most $\boldsymbol{k}$. $\boldsymbol{G}$ has $\boldsymbol{n}$ vertices and $\boldsymbol{m}$ edges. $\boldsymbol{G - u}$ = $\boldsymbol{G}$ without the vertex $\boldsymbol{u}$ and its edges. True or false?** *(Stanford online)*
>
> **(a) For an edge $\boldsymbol{(u, v)}$, every vertex cover holds $\boldsymbol{u}$ or $\boldsymbol{v}$.**
>
> **(b) $\boldsymbol{G}$ has a cover of size $\boldsymbol{\le k}$ $\boldsymbol{\iff}$ $\boldsymbol{G - u}$ or $\boldsymbol{G - v}$ has a cover of size $\boldsymbol{\le k - 1}$.**
>
> **(c) Backtracking on (b) takes $\boldsymbol{O(2^k m)}$.**
>
> **(d) For $\boldsymbol{k = \Theta(\log n)}$ this is polynomial.**
>
> **(e) Alice tries every set of $\boldsymbol{k}$ vertices instead. Polynomial for $\boldsymbol{k = \Theta(\log n)}$.**
>
> **(f) Her search is polynomial for a constant $\boldsymbol{k}$.**
>
> **(g) The same branching finds an independent set of size $\boldsymbol{\ge k}$ in $\boldsymbol{O(2^k m)}$.**
>
> **(h) For a constant $\boldsymbol{k}$, an independent set of size $\boldsymbol{\ge k}$ is found in polynomial time.**

> [!NOTE]
>
> **Q. Draw the computation tree when doing backtracking as in Fig. 9.1 in DPV, for the formula**
>
> $$
> \phi = (\bar w \lor x \lor y \lor z) \land (\bar w \lor \bar x) \land (x \lor y) \land (y \lor \bar z) \land (z \lor w) \land (w \lor \bar z)
> $$
>
> **Is $\boldsymbol{\phi}$ satisfiable? Repeat the construction as in Fig. 9.1 following the algorithm below the figure of DPV.** *(HW11, 2024 HW11)*

> [!NOTE]
>
> **Q. In the backtracking algorithm for SAT, suppose that we always choose a subproblem (CNF formula) that has a clause that is as small as possible; and we expand it along a variable that appears in this small clause. Show that this is a polynomial-time algorithm in the special case in which the input formula has only clauses with two literals (that is, it is an instance of 2SAT).** *(DPV 9.1)*

### 3. Branch and Bound

> [!NOTE]
>
> **Q. Branch and bound. Minimization. $\boldsymbol{\text{bestsofar}}$ = the cost of the best complete solution found so far. True or false?** *(slides, pre-lecture)*
>
> **(a) A subproblem with lower bound 15 holds a tour of cost 15.**
>
> **(b) The first complete tour found is the optimum.**
>
> **(c) A subproblem with lower bound = bestsofar must still be expanded.**
>
> **(d) A weaker lower bound may give a wrong optimum.**
>
> **(e) Alice tests with the cost of one completion of the path, e.g. nearest neighbor. Still exact.**
>
> **(f) Bob tests a subproblem again when it is chosen. Still exact.**
>
> **(g) For maximization: an upper bound, and a child is kept $\boldsymbol{\iff}$ upperbound > bestsofar.**
>
> **(h) Branch and bound is polynomial.**

> [!NOTE]
>
> **Q. The lower bound for TSP. A path $\boldsymbol{a \dots b}$ from the start $\boldsymbol{a}$, with vertex set $\boldsymbol{S \ne V}$, in a graph with $\boldsymbol{n}$ vertices. True or false?** *(slides, Berkeley CS170)*
>
> **(a) A shortest tour never costs less than an MST of all the cities, for distances $\boldsymbol{\ge 0}$.**
>
> **(b) With positive distances the MST is strictly lighter.**
>
> **(c) Every tour that contains the path leaves $\boldsymbol{b}$ to a vertex outside $\boldsymbol{S}$, and returns to $\boldsymbol{a}$ from one.**
>
> **(d) Its part inside $\boldsymbol{V \setminus S}$ costs at least $\boldsymbol{MST(V \setminus S)}$.**
>
> **(e) The lightest edge from $\boldsymbol{a}$ to $\boldsymbol{V \setminus S}$ and the lightest from $\boldsymbol{b}$ to $\boldsymbol{V \setminus S}$ may be added.**
>
> **(f) Alice adds the 2 lightest edges of the whole cut $\boldsymbol{(S, V \setminus S)}$ instead. A lower bound.**
>
> **(g) Bob uses $\boldsymbol{MST(V)}$ for every subproblem. A lower bound.**
>
> **(h) Carol uses $\boldsymbol{w(a \dots b) + MST(V)}$. A lower bound.**
>
> **(i) The bound of (e) costs $\boldsymbol{O(n^2)}$.**

> [!NOTE]
>
> **Q. Use branch and bound as in Figure 9.2 in DPV to find a solution for TSP for the graph where the thick lines have length 2 and the thin lines length 1.** *(HW11, 2024 HW11)*
>
> <img src="../lec/assets/hw11-tsp-graph.png" alt="HW11 graph on A, B, C, D, E, G: thick edges weigh 2, thin edges 1" style="zoom:45%;" />

> [!NOTE]
>
> **Q. Five cities with the road costs below. A tour starts at A, visits every city once and returns to A.** *(pre-lecture)*
>
> <img src="../lec/assets/g13-prelec-cities.svg" alt="five cities A to E with their road costs" style="zoom:80%;" />
>
> **(a) Is there a tour costing at most 16? Next we expand A-B, giving A-B-C, A-B-D and A-B-E. Which of them can be discarded already?**
>
> **(b) A-C-E-D costs exactly 16. Does the test succeed?**
>
> **(c) Now the cheapest tour. You have travelled A-D. Any way of finishing must leave D, connect B, C and E, and go home to A, each priced as cheaply as possible:**
>
> $$
> LB = \underbrace{2}_{A\text{-}D} + \underbrace{5}_{D\text{-}E} + \underbrace{7}_{B\text{-}C,\ C\text{-}E} + \underbrace{1}_{E\text{-}A} = 15
> $$
>
> **Is there necessarily a tour starting A-D that costs exactly 15?**
>
> **(d) Branch and bound has found the full tours 29 and 24. A-B-D has lower bound 25. What do we do with it?**
>
> **(e) After A-D-B-C-E-A (16), A-E has lower bound 16 and was never explored. Must we explore it?**

### 4. Local Search

> [!NOTE]
>
> **Q. 2-change local search for TSP. $\boldsymbol{n}$ cities, all distances given. A move goes to a cheaper 2-change neighbor. The search stops when there is none. True or false?** *(slides, Stanford online)*
>
> **(a) 2 tours can differ in exactly 1 edge.**
>
> **(b) A tour has $\boldsymbol{\frac{n(n-3)}{2}}$ 2-change neighbors.**
>
> **(c) The search always stops.**
>
> **(d) It stops at a shortest tour.**
>
> **(e) It stops after polynomially many moves.**

> [!NOTE]
>
> **Q. Better local optima. 2-change local search for TSP stopped at a tour that is not a shortest one. True or false?** *(slides, pre-lecture, Stanford online, DPV 9.10)*
>
> **(a) Another start can end at a cheaper tour.**
>
> **(b) From the same start, another choice among the cheaper neighbors can end elsewhere.**
>
> **(c) Alice runs it from 2 starts and keeps the cheaper tour. Exact.**
>
> **(d) $\boldsymbol{k}$ random starts, each good with probability $\boldsymbol{p}$, all miss with probability $\boldsymbol{\le e^{-pk}}$.**
>
> **(e) Bob uses 3-change. His local optima are 2-change local optima.**
>
> **(f) Bob's search can leave a 2-change local optimum.**
>
> **(g) Bob's search is exact.**
>
> **(h) Carol takes all tours as the neighborhood. Exact, with polynomial-time moves.**

> [!NOTE]
>
> **Q. Minimum cut by local search. Start from any cut $\boldsymbol{(A, B)}$ with both sides nonempty. A move switches one vertex to the other side if this strictly lowers the number of crossing edges. $\boldsymbol{m}$ edges. True or false?** *(Stanford online)*
>
> **(a) It stops after at most $\boldsymbol{m}$ moves.**
>
> **(b) It returns a minimum cut.**
>
> **(c) It returns a cut with at most twice the minimum number of crossing edges.**
>
> **(d) A polynomial bound on its moves would imply $\boldsymbol{\text{P} = \text{NP}}$.**
>
> **(e) Swapping a vertex of $\boldsymbol{A}$ with one of $\boldsymbol{B}$ instead, it solves graph partitioning exactly.**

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
> **(b) Was 28 the cheapest tour?**
>
> **(c) Let us call a local search algorithm exact when it always produces the optimum solution. Show that the 2-change local search algorithm for the TSP is not exact.**

> [!NOTE]
>
> **Q. Local search for minimum spanning trees. Consider the set of all spanning trees (not just minimum ones) of a weighted, connected, undirected graph $\boldsymbol{G = (V, E)}$. Adding an edge $\boldsymbol{e}$ to a spanning tree $\boldsymbol{T}$ creates an unique cycle, and subsequently removing any other edge $\boldsymbol{e' \ne e}$ from this cycle gives back a different spanning tree $\boldsymbol{T'}$. We will say that $\boldsymbol{T}$ and $\boldsymbol{T'}$ differ by a single edge swap $\boldsymbol{(e, e')}$ and that they are neighbors.** *(DPV 9.5)*
>
> **(a) Show that it is possible to move from any spanning tree $\boldsymbol{T}$ to any other spanning tree $\boldsymbol{T'}$ by performing a series of edge-swaps, that is, by moving from neighbor to neighbor. At most how many edge-swaps are needed?**
>
> **(b) Show that if $\boldsymbol{T'}$ is an MST, then it is possible to choose these swaps so that the costs of the spanning trees encountered along the way are nonincreasing.**
>
> - **(c) Consider the following local search algorithm which is given as input an undirected graph $\boldsymbol{G}$.**
>
>   ```text
>   Let T be any spanning tree of G
>   while there is an edge-swap (e, e') which reduces cost(T):
>       T = T + e - e'
>   return T
>   ```
>
> **Show that this procedure always returns a minimum spanning tree. At most how many iterations does it take?**

### 5. Simulated Annealing

> [!NOTE]
>
> **Q. Simulated annealing. $\boldsymbol{\Delta = \text{cost}(s') - \text{cost}(s)}$ for a random neighbor $\boldsymbol{s'}$ of the current solution $\boldsymbol{s}$, at temperature $\boldsymbol{T}$. True or false?** *(slides, pre-lecture)*
>
> **(a) A cheaper neighbor is always accepted.**
>
> **(b) A worse neighbor is never accepted.**
>
> **(c) At the same $\boldsymbol{T}$, a neighbor that is worse by more is accepted less often.**
>
> **(d) With $\boldsymbol{T}$ very large it behaves like local search.**
>
> **(e) It returns the solution it ends at.**
>
> **(f) Cooling faster only saves time.**
>
> **(g) With $\boldsymbol{T(t) \ge \frac{C}{\log(1 + t)}}$ and $\boldsymbol{T(t) \to 0}$ it is at an optimal solution with probability $\boldsymbol{\to 1}$.**
>
> **(h) At a fixed $\boldsymbol{T}$, after many steps, the current solution is more likely a cheaper one than a dearer one.**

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
> **(b) What happens when $\boldsymbol{T}$ is very large, and when $\boldsymbol{T}$ is close to 0?**
>
> **(c) What goes wrong if we cool too fast, or too slowly?**

## Lec 13.1: Approximation Algorithms

### 1. Approximation Ratio

> [!NOTE]
>
> **Q. The approximation ratio. $\boldsymbol{A}$ is a polynomial algorithm for a minimization problem, with cost $\boldsymbol{A(I)}$ on the instance $\boldsymbol{I}$. True or false?** *(slides, pre-lecture)*
>
> **(a) Ratio 2 means $\boldsymbol{A(I) \le 2\, OPT(I)}$ on every instance $\boldsymbol{I}$.**
>
> **(b) An algorithm with ratio 2 also has ratio 3.**
>
> **(c) Ratio 2 means $\boldsymbol{A(I) = 2\, OPT(I)}$ on some instance.**
>
> **(d) One instance with $\boldsymbol{A = 2\, OPT}$ proves the ratio 2.**
>
> **(e) One instance with $\boldsymbol{A > 2\, OPT}$ disproves the ratio 2.**
>
> **(f) $\boldsymbol{OPT}$ is unknown, so compare $\boldsymbol{A}$ with an upper bound $\boldsymbol{X \ge OPT}$.**
>
> **(g) For a maximization, $\boldsymbol{A \ge \frac12 OPT}$ on every instance is ratio 2.**
>
> **(h) For a maximization, compare $\boldsymbol{A}$ with an upper bound $\boldsymbol{X \ge OPT}$.**

> [!NOTE]
>
> **Q. Approximation schemes. $\boldsymbol{A_\varepsilon}$ takes an instance of size $\boldsymbol{n}$ and a value $\boldsymbol{\varepsilon > 0}$. True or false?** *(slides, Berkeley CS170, MIT 6.046)*
>
> **(a) An approximation scheme for a minimization is a $\boldsymbol{(1 + \varepsilon)}$-approximation for every $\boldsymbol{\varepsilon > 0}$.**
>
> **(b) Time $\boldsymbol{O(n^{1/\varepsilon})}$: a PTAS.**
>
> **(c) Time $\boldsymbol{O(n^{1/\varepsilon})}$: an FPTAS.**
>
> **(d) Time $\boldsymbol{O(\frac{n^2}{\varepsilon})}$: an FPTAS.**
>
> **(e) Knapsack can be approximated to a factor of $\boldsymbol{1 + 10^{-6}}$ in polynomial time.**
>
> **(f) With $\boldsymbol{\varepsilon}$ small enough, knapsack's FPTAS is an exact polynomial algorithm.**
>
> **(g) Some minimization problem has no polynomial exact algorithm if P $\boldsymbol{\ne}$ NP, but a polynomial $\boldsymbol{(1 + \varepsilon)}$-approximation for every constant $\boldsymbol{\varepsilon}$.**

### 2. Bounds on OPT: Max Cut

> [!NOTE]
>
> **Q. Max cut. Split $\boldsymbol{V}$ into $\boldsymbol{S}$ and $\boldsymbol{V \setminus S}$ to maximize $\boldsymbol{w(S)}$, the total weight of the edges across. Weights $\boldsymbol{\ge 0}$, total $\boldsymbol{W}$. True or false?** *(DPV 9.9, MIT 6.046)*
>
> **(a) $\boldsymbol{OPT \le W}$.**
>
> **(b) Alice puts each vertex on a random side, independently, probability $\boldsymbol{\frac12}$ each. An edge is cut with probability $\boldsymbol{\frac12}$.**
>
> **(c) $\boldsymbol{E[w(S)] = \frac W2}$ needs the edges to be cut independently.**
>
> **(d) Alice's cut is at least $\boldsymbol{\frac{OPT}{2}}$ on every run.**
>
> **(e) Bob moves one vertex across while $\boldsymbol{w(S)}$ grows. At the end every vertex has at least half of its edge weight across.**
>
> **(f) Bob's cut is at least $\boldsymbol{\frac W2 \ge \frac{OPT}{2}}$ on every run.**
>
> **(g) Bob's search is polynomial for integer weights.**

> [!NOTE]
>
> **Q. In the MAXIMUM CUT problem we are given an undirected graph $\boldsymbol{G = (V, E)}$ with a weight $\boldsymbol{w(e)}$ on each edge, and we wish to separate the vertices into two sets $\boldsymbol{S}$ and $\boldsymbol{V - S}$ so that the total weight of the edges between the two sets is as large as possible.**
>
> **For each $\boldsymbol{S \subseteq V}$ define $\boldsymbol{w(S)}$ to be the sum of all $\boldsymbol{w(e)}$ over all edges $\boldsymbol{\{u, v\}}$ such that $\boldsymbol{\lvert S \cap \{u, v\} \rvert = 1}$. Obviously, MAX CUT is about maximizing $\boldsymbol{w(S)}$ over all subsets of $\boldsymbol{V}$.**
>
> - **Consider the following local search algorithm for MAX CUT:** *(DPV 9.9)*
>
>   ```text
>   start with any S ⊆ V
>   while there is a subset S' ⊆ V such that ||S'| - |S|| = 1 and w(S') > w(S) do:
>       set S = S'
>   ```
>
> > $\lvert \lvert S' \rvert - \lvert S \rvert \rvert = 1$ is meant as: one vertex switches sides.
>
> **(a) Show that this is an approximation algorithm for MAX CUT with ratio 2.**
>
> **(b) But is it a polynomial-time algorithm?**

### 3. Vertex Cover

> [!NOTE]
>
> **Q. Vertex cover by a maximal matching. $\boldsymbol{M}$ is a matching of $\boldsymbol{G}$, $\boldsymbol{OPT}$ the size of a minimum vertex cover. $\boldsymbol{A}$ returns all the endpoints of a maximal matching. True or false?** *(slides, pre-lecture, Berkeley CS170, MIT 6.046)*
>
> **(a) Every vertex cover has at least $\boldsymbol{\lvert M \rvert}$ vertices.**
>
> **(b) Some graph with 12 nodes has a vertex cover of size 5 and a matching of size 6.**
>
> **(c) The endpoints of a maximal matching form a vertex cover.**
>
> **(d) The endpoints of a maximum matching form a minimum vertex cover.**
>
> **(e) Alice returns one endpoint of each edge of $\boldsymbol{M}$: a cover of size $\boldsymbol{\lvert M \rvert}$.**
>
> **(f) $\boldsymbol{A}$ returns at most $\boldsymbol{2\, OPT}$ vertices.**
>
> **(g) $\boldsymbol{A}$ has a ratio below 2.**
>
> **(h) Bob repeatedly takes a vertex of maximum degree and deletes its edges. A 2-approximation.**
>
> **(i) The proof of (f) shows that no polynomial algorithm beats ratio 2.**

> [!NOTE]
>
> **Q. From a vertex cover to an independent set. $\boldsymbol{S}$ = the cover returned by $\boldsymbol{A}$, at most twice the minimum. Carol outputs $\boldsymbol{V \setminus S}$. $\boldsymbol{n}$ vertices. True or false?** *(Berkeley CS170)*
>
> **(a) $\boldsymbol{S}$ is a vertex cover $\boldsymbol{\iff}$ $\boldsymbol{V \setminus S}$ is independent.**
>
> **(b) $\boldsymbol{OPT_{IS} = n - OPT_{VC}}$.**
>
> **(c) Carol's set is independent.**
>
> **(d) Carol's set has at least $\boldsymbol{\frac12 OPT_{IS}}$ vertices.**
>
> **(e) If $\boldsymbol{OPT_{VC} \le \frac n3}$, Carol's set has at least $\boldsymbol{\frac13 OPT_{IS}}$ vertices.**
>
> **(f) A reduction between 2 problems carries an approximation ratio over.**

> [!NOTE]
>
> **Q. min vertex cover?** *(slide question)*
>
> <img src="../lec/assets/lec13.1-k5.png" alt="the complete graph K5" style="zoom:35%;" />

> [!NOTE]
>
> **Q. Alg $\boldsymbol{A}$: Find a maximal matching $\boldsymbol{M \subseteq E}$, return $\boldsymbol{S = \{}$all endpoints of edges in $\boldsymbol{M\}}$.** *(slide question, pre-lecture)*
>
> **(a) Is $\boldsymbol{S}$ a vertex cover?**
>
> **(b) Why is $\boldsymbol{OPT \le \lvert S \rvert \le 2\, OPT}$?**

> [!NOTE]
>
> **Q. A vertex cover is a set of vertices that touches every edge. We want the smallest one.** *(pre-lecture)*
>
> <img src="../lec/assets/g13-vc-prelec-q.svg" alt="graph 1: triangle a, b, c; graph 2: star with center c and leaves 1, 2, 3" style="zoom:90%;" />
>
> **(a) What is the smallest vertex cover of each graph?**
>
> **(b) Algorithm A: repeatedly pick an edge that shares no vertex with the edges picked so far, until no such edge is left. Output all endpoints of the picked edges. Run A on both graphs. Is its output a vertex cover?**
>
> **(c) On each graph, how does the size of A's output compare with the smallest cover?**
>
> **(d) A is an $\boldsymbol{a}$-approximation if for every graph, A's output size $\boldsymbol{\le a \times}$ (smallest cover size), with $\boldsymbol{a \ge 1}$. What is the smallest $\boldsymbol{a}$ that works for the two graphs we tried?**
>
> **(e) Does our proof show that no algorithm can beat ratio 2?**

> [!NOTE]
>
> **Q. Given an undirected graph $\boldsymbol{G = (V, E)}$ in which each node has degree $\boldsymbol{\le d}$, show how to efficiently find an independent set whose size is at least $\boldsymbol{\frac{1}{d + 1}}$ times that of the largest independent set.** *(DPV 9.4)*

### 4. Bin Packing

> [!NOTE]
>
> **Q. First Fit. $\boldsymbol{n}$ items of sizes $\boldsymbol{0 < a_i \le 1}$, bins of capacity 1. First Fit puts each item into the lowest-indexed bin with room and uses $\boldsymbol{FF}$ bins. True or false?** *(slides, MIT 6.046)*
>
> **(a) $\boldsymbol{OPT \ge \sum_{i=1}^{n} a_i}$.**
>
> **(b) $\boldsymbol{OPT = \lceil \sum_{i=1}^{n} a_i \rceil}$.**
>
> **(c) At the end, any 2 bins hold more than 1 together.**
>
> **(d) At most 1 bin is at most half full.**
>
> **(e) $\boldsymbol{FF < 2\, OPT}$.**
>
> **(f) First Fit is optimal.**
>
> **(g) $\boldsymbol{FF \le OPT + 1}$.**
>
> **(h) Alice sorts the items in decreasing order first. Now optimal.**
>
> **(i) 2 bins of capacity $\boldsymbol{\frac M2}$ hold $\boldsymbol{k_1, \dots, k_n}$ of sum $\boldsymbol{M}$ $\boldsymbol{\iff}$ Partition says YES.**

> [!NOTE]
>
> **Q. Jobs on machines. $\boldsymbol{n}$ jobs of lengths $\boldsymbol{t_i}$ on $\boldsymbol{m}$ identical machines, each job on one machine. Minimize the largest load $\boldsymbol{\max_j T_j}$. Greedy gives each job in turn to the least loaded machine. True or false?** *(MIT 6.046)*
>
> **(a) $\boldsymbol{OPT \ge \frac1m \sum_{i=1}^{n} t_i}$.**
>
> **(b) $\boldsymbol{OPT \ge \max_i t_i}$.**
>
> **(c) $\boldsymbol{OPT}$ is the larger of these 2 bounds.**
>
> **(d) Just before its last job arrives, the machine that ends longest has at most the average load.**
>
> **(e) Greedy ends within $\boldsymbol{2\, OPT}$.**
>
> **(f) Greedy is optimal.**
>
> **(g) Alice sorts the jobs in decreasing order first. Now optimal.**
>
> **(h) With a min-heap of the $\boldsymbol{m}$ loads, greedy takes $\boldsymbol{O(n \log m)}$.**

### 5. Metric TSP

> [!NOTE]
>
> **Q. The tree walk. A complete graph with distances $\boldsymbol{\ge 0}$. $\boldsymbol{H}$ = the tour of the tree walk: an MST, its full walk from a root, first visits only. True or false?** *(slides, pre-lecture)*
>
> **(a) $\boldsymbol{MST \le OPT}$.**
>
> **(b) The full walk has length $\boldsymbol{2\, MST}$.**
>
> **(c) With the triangle inequality, a shortcut never lengthens the walk.**
>
> **(d) So $\boldsymbol{H \le 2\, OPT}$ for metric TSP.**
>
> **(e) $\boldsymbol{H \le 2\, OPT}$ without the triangle inequality too.**
>
> **(f) For metric TSP, $\boldsymbol{H}$ is a shortest tour.**
>
> **(g) Alice starts the walk at another root. Still $\boldsymbol{H \le 2\, OPT}$ for metric TSP.**
>
> **(h) With the triangle inequality, TSP is no longer NP-hard.**

> [!NOTE]
>
> **Q. Three tours. A 3-tour = 3 disjoint cycles that cover every vertex once, where a single vertex counts as a cycle. Its cost = the total length of its cycles. Metric distances. True or false?** *(Berkeley CS170)*
>
> **(a) Deleting 1 edge from each cycle of a 3-tour leaves a spanning forest of 3 trees.**
>
> **(b) An MST minus any 2 of its edges is a cheapest spanning forest of 3 trees.**
>
> **(c) $\boldsymbol{OPT \ge w(F)}$.**
>
> **(d) Alice returns the tree walk of each tree of $\boldsymbol{F}$. A 3-tour of cost $\boldsymbol{\le 2\, OPT}$.**

> [!NOTE]
>
> **Q. A van is based at city A and must visit six cities, A to F, and come back. The distance between two cities is the shortest driving distance on a grid, and it obeys the triangle inequality. A tour starts at A, visits every city exactly once, and returns to A. The table is the complete graph:** *(pre-lecture)*
>
> | | A | B | C | D | E | F |
> |---|---|---|---|---|---|---|
> | A | 0 | 3 | 4 | 6 | 5 | 9 |
> | B | 3 | 0 | 5 | 3 | 8 | 6 |
> | C | 4 | 5 | 0 | 2 | 3 | 5 |
> | D | 6 | 3 | 2 | 0 | 5 | 3 |
> | E | 5 | 8 | 3 | 5 | 0 | 4 |
> | F | 9 | 6 | 5 | 3 | 4 | 0 |
>
> **(a) Find the cheapest set of edges that connects all six cities (the minimum spanning tree, MST), and its total weight.**
>
> **(b) Walk along the tree from A, going down every edge and back, the earlier letter first. Visiting the cities in that order and going directly to the next new city, what tour do you get, and how long is it?**
>
> **(c) The best possible tour has length 20: A–B–D–F–E–C–A. Delete one edge from this best tour, say C–A. What object is left, and how does its weight compare with the MST's 14?**
>
> **(d) The full walk, down and back every edge, has length exactly $\boldsymbol{2 \times 14 = 28}$. Our tour has length 24. Why can't the tour ever be longer than the full walk?**

> [!NOTE]
>
> **Q. In the MINIMUM STEINER TREE problem, the input consists of: a complete graph $\boldsymbol{G = (V, E)}$ with distances $\boldsymbol{d_{uv}}$ between all pairs of nodes; and a distinguished set of terminal nodes $\boldsymbol{V' \subseteq V}$. The goal is to find a minimum-cost tree that includes the vertices $\boldsymbol{V'}$. This tree may or may not include nodes in $\boldsymbol{V - V'}$.**
>
> **Suppose the distances in the input are a metric. Show that an efficient ratio-2 approximation algorithm for MINIMUM STEINER TREE can be obtained by ignoring the nonterminal nodes and simply returning the minimum spanning tree on $\boldsymbol{V'}$. (Hint: Recall our approximation algorithm for the TSP.)** *(DPV 9.6)*

### 6. Knapsack FPTAS

> [!NOTE]
>
> **Q. Rounding the values. 0/1 knapsack: $\boldsymbol{n}$ items $\boldsymbol{(s_i, v_i)}$, a sack of size $\boldsymbol{S}$, $\boldsymbol{V = \sum_{i=1}^{n} v_i}$. The DP by value takes $\boldsymbol{\Theta(nV)}$. True or false?** *(slides, pre-lecture)*
>
> **(a) The DP by value is polynomial.**
>
> **(b) Multiplying every value by 10 multiplies its table by 10.**
>
> **(c) Alice divides the values by $\boldsymbol{K}$ and rounds down. Her best set fits the sack.**
>
> **(d) Bob rounds the sizes down the same way. His best set fits the sack.**
>
> **(e) With $\boldsymbol{K = \frac{\varepsilon v_{\max}}{n}}$, Alice's table has $\boldsymbol{O(\frac{n^3}{\varepsilon})}$ cells.**
>
> **(f) Alice's set is optimal for the original values.**
>
> **(g) Alice's set is worth at least $\boldsymbol{(1 - \varepsilon)\, OPT}$.**
>
> **(h) A smaller $\boldsymbol{\varepsilon}$ makes the table smaller.**

> [!NOTE]
>
> **Q. A Knapsack instance, with weights in grams, values in cents, and capacity $\boldsymbol{B}$ = 8,000,000,000 g:** *(pre-lecture)*
>
> | item | weight (g) | value (cents) |
> |---|---|---|
> | 1 | 6,000,000,000 | 1,000,000,000 |
> | 2 | 4,000,000,000 | 560,000,000 |
> | 3 | 4,000,000,000 | 490,000,000 |
> | 4 | 3,000,000,000 | 400,000,000 |
>
> **The DP by value takes $\boldsymbol{O(n \cdot V)}$ time, $\boldsymbol{V = v_1 + \dots + v_n}$. The best set is $\boldsymbol{\{2, 3\}}$, with value 1,050,000,000.**
>
> **(a) Suppose we multiply every value by 10, so each value gets one more digit. How does the length of the input change, and by what factor does the number of subproblems change?**
>
> **(b) The unit is $\boldsymbol{\frac{\varepsilon \times \textbf{largest value}}{n}}$. For $\boldsymbol{\varepsilon = 0.5}$, the largest value is 1,000,000,000 and $\boldsymbol{n = 4}$, so the unit is $\boldsymbol{\frac{0.5 \times 1{,}000{,}000{,}000}{4}}$ = 125,000,000 cents.**
>
> **What are the four rounded values, and how large is $\boldsymbol{n \times \hat V}$ now, where $\boldsymbol{\hat V}$ is their sum?**
>
> **(c) With the rounded values (8, 4, 3, 3), which set is best, and is it feasible for the original problem?**
>
> **(d) What is its real value, and how does it compare with the optimum 1,050,000,000?**
>
> **(e) Now take $\boldsymbol{\varepsilon = 0.1}$: the unit is 25,000,000 cents, and the rounded values are (40, 22, 19, 16). Which set wins now, and how does the sum of the rounded values compare with 18?**

### 7. Limits of Approximation

> [!NOTE]
>
> **Q. General TSP. $\boldsymbol{A}$ is a polynomial algorithm for TSP with ratio $\boldsymbol{a}$. From $\boldsymbol{G = (V, E)}$ with $\boldsymbol{n}$ vertices, $\boldsymbol{G'}$ is the complete graph on $\boldsymbol{V}$ with weight 1 on $\boldsymbol{E}$ and $\boldsymbol{1 + C}$ off $\boldsymbol{E}$, $\boldsymbol{C = 2an}$. True or false?** *(slides)*
>
> **(a) $\boldsymbol{G}$ has a Hamiltonian cycle $\boldsymbol{\implies}$ $\boldsymbol{OPT(G') = n}$.**
>
> **(b) $\boldsymbol{G}$ has none $\boldsymbol{\implies}$ $\boldsymbol{OPT(G') \ge n + C}$.**
>
> **(c) $\boldsymbol{A(G') \le an}$ $\boldsymbol{\iff}$ $\boldsymbol{G}$ has a Hamiltonian cycle.**
>
> **(d) So no polynomial algorithm has a constant ratio for general TSP, unless P = NP.**
>
> **(e) A ratio $\boldsymbol{a = 2^n}$ is still possible.**
>
> **(f) $\boldsymbol{G'}$ obeys the triangle inequality.**
>
> **(g) So metric TSP has no constant ratio either.**

> [!NOTE]
>
> **Q. How well problems can be approximated. Polynomial algorithms, P $\boldsymbol{\ne}$ NP. True or false?** *(slides, Berkeley CS170, MIT 6.046)*
>
> **(a) All NP-complete problems are equally hard to approximate.**
>
> **(b) Every NP-complete optimization problem has some constant ratio $\boldsymbol{b}$.**
>
> **(c) There is a 2-approximation for general TSP.**
>
> **(d) $\boldsymbol{X \le_p Y}$ and $\boldsymbol{Y}$ has a 2-approximation $\boldsymbol{\implies}$ $\boldsymbol{X}$ has one.**
>
> **(e) Greedy set cover has a constant ratio.**
>
> **(f) Vertex cover, bin packing and metric TSP have constant ratios.**

## Verdicts

### Lec 9.1: Minimum Spanning Trees

| Chain | Verdicts |
|---|---|
| Making change | (a) ❌ (b) ✅ (c) ✅ (d) ❌ (e) ✅ |
| Cycles and edge counts | (a) ✅ (b) ✅ (c) ✅ (d) ✅ (e) ❌ |
| Lightest and heaviest edges | (a) ✅ (b) ✅ (c) ❌ (d) ✅ (e) ❌ (f) ✅ |
| Cut and cycle, both directions | (a) ✅ (b) ✅ (c) ❌ (d) ✅ (e) ❌ (f) ✅ |
| Is $e = \{u, v\}$ in some MST, in every MST | (a) ✅ (b) ✅ (c) ❌ (d) ✅ (e) ❌ (f) ✅ |
| Unique MST | (a) ❌ (b) ✅ (c) ❌ (d) ✅ (e) ✅ |
| New weights $w'$ | (a) ✅ (b) ❌ (c) ✅ (d) ❌ (e) ✅ (f) ✅ |
| One weight changes | (a) ✅ (b) ❌ (c) ✅ (d) ❌ (e) ✅ (f) ✅ |
| Subgraphs and new nodes | (a) ❌ (b) ✅ (c) ❌ (d) ✅ (e) ❌ (f) ✅ |
| MST and shortest paths | (a) ❌ (b) ❌ (c) ❌ (d) ✅ (e) ✅ |
| Bottleneck spanning tree | (a) ✅ (b) ❌ (c) ❌ (d) ✅ (e) ✅ |
| Given leaves | (a) ❌ (b) ❌ (c) ✅ (d) ✅ (e) ✅ |
| Other orders | (a) ✅ (b) ❌ (c) ✅ (d) ✅ |
| Kruskal's cost | (a) ✅ (b) ✅ (c) ❌ (d) ✅ (e) ✅ (f) ❌ |
| Ranks | (a) ❌ (b) ✅ (c) ✅ (d) ❌ (e) ✅ (f) ❌ |
| Costs | (a) ✅ (b) ✅ (c) ❌ (d) ✅ |
| Prim against Dijkstra and Kruskal | (a) ✅ (b) ❌ (c) ✅ (d) ❌ (e) ✅ |

### Lec 9.2: Huffman Coding and Set Cover

| Chain | Verdicts |
|---|---|
| Codes and trees | (a) ❌ (b) ✅ (c) ✅ (d) ❌ (e) ❌ (f) ✅ |
| Costs by hand | (a) ✅ (b) ✅ (c) ✅ (d) ✅ (e) ✅ (f) ❌ |
| Who gets 1 bit | (a) ✅ (b) ✅ (c) ❌ (d) ✅ (e) ❌ (f) ✅ |
| Ties and optimal trees | (a) ✅ (b) ❌ (c) ✅ (d) ❌ (e) ✅ (f) ❌ |
| Longest and shortest codewords | (a) ✅ (b) ✅ (c) ✅ (d) ✅ (e) ✅ (f) ✅ |
| Other ways to build the tree | (a) ✅ (b) ✅ (c) ✅ (d) ❌ (e) ❌ (f) ✅ |
| Three digits | (a) ✅ (b) ✅ (c) ❌ (d) ✅ (e) ✅ |
| Entropy | (a) ✅ (b) ✅ (c) ✅ (d) ❌ (e) ❌ (f) ❌ |
| Greedy set cover | (a) ❌ (b) ❌ (c) ✅ (d) ❌ (e) ❌ (f) ✅ |
| Reading a greedy run | (a) ✅ (b) ✅ (c) ✅ (d) ✅ (e) ✅ (f) ❌ |

### Lec 10: Dynamic Programming

| Chain | Verdicts |
|---|---|
| Memoization | (a) ✅ (b) ✅ (c) ❌ (d) ✅ (e) ❌ (f) ✅ |
| The graph of subproblems | (a) ❌ (b) ✅ (c) ❌ (d) ✅ (e) ❌ (f) ❌ |
| At most $k$ edges | (a) ✅ (b) ✅ (c) ✅ (d) ✅ (e) ❌ (f) ✅ |
| Longest paths | (a) ❌ (b) ❌ (c) ✅ (d) ✅ (e) ✅ |
| Floyd–Warshall | (a) ❌ (b) ✅ (c) ❌ (d) ✅ (e) ✅ (f) ✅ (g) ❌ |
| Strongest paths | (a) ❌ (b) ✅ (c) ❌ (d) ✅ (e) ✅ (f) ✅ |
| Rod cutting | (a) ✅ (b) ❌ (c) ✅ (d) ✅ (e) ✅ (f) ❌ (g) ✅ (h) ✅ |
| Text justification | (a) ❌ (b) ✅ (c) ✅ (d) ✅ (e) ✅ (f) ✅ |
| Parenthesization | (a) ❌ (b) ❌ (c) ❌ (d) ❌ (e) ✅ (f) ❌ |
| LCS | (a) ❌ (b) ✅ (c) ❌ (d) ❌ (e) ✅ (f) ❌ (g) ✅ |
| Edit distance | (a) ✅ (b) ✅ (c) ✅ (d) ❌ (e) ✅ (f) ❌ |
| Greedy rules for the most activities | (a) ❌ (b) ❌ (c) ✅ (d) ✅ (e) ✅ (f) ❌ |
| Activities with values | (a) ❌ (b) ❌ (c) ✅ (d) ❌ (e) ✅ (f) ✅ (g) ✅ |
| TSP | (a) ✅ (b) ❌ (c) ✅ (d) ❌ (e) ❌ (f) ✅ |
| What the subproblem must hold | (a) ✅ (b) ✅ (c) ❌ (d) ✅ (e) ❌ |
| Value iteration | (a) ❌ (b) ✅ (c) ✅ (d) ✅ (e) ❌ (f) ✅ |

### Lec 11.0: Network Flows

| Chain | Verdicts |
|---|---|
| Ford–Fulkerson | (a) ❌ (b) ❌ (c) ✅ (d) ❌ (e) ✅ (f) ❌ (g) ✅ (h) ✅ |
| Cuts bound flows | (a) ❌ (b) ✅ (c) ✅ (d) ✅ (e) ✅ (f) ✅ |
| Max flows and min cuts | (a) ❌ (b) ✅ (c) ❌ (d) ❌ (e) ❌ (f) ❌ |
| The value is a sum of capacities | (a) ✅ (b) ✅ (c) ❌ (d) ✅ (e) ❌ (f) ❌ (g) ✅ |
| Bottleneck edges | (a) ❌ (b) ✅ (c) ✅ (d) ✅ (e) ❌ (f) ❌ |
| Critical edges and the min cut | (a) ✅ (b) ❌ (c) ✅ (d) ✅ (e) ✅ |
| Shortest augmenting paths | (a) ✅ (b) ❌ (c) ✅ (d) ✅ (e) ❌ (f) ✅ |
| Bipartite matching | (a) ❌ (b) ✅ (c) ❌ (d) ❌ (e) ✅ (f) ✅ (g) ✅ (h) ❌ |
| Building the network | (a) ✅ (b) ❌ (c) ❌ (d) ✅ (e) ✅ (f) ✅ (g) ✅ |
| Disjoint paths | (a) ✅ (b) ✅ (c) ✅ (d) ✅ (e) ✅ (f) ❌ (g) ✅ |
| Karger's algorithm | (a) ✅ (b) ❌ (c) ✅ (d) ✅ (e) ✅ (f) ❌ (g) ✅ (h) ❌ (i) ❌ |
| Counting min cuts | (a) ✅ (b) ✅ (c) ✅ (d) ❌ (e) ✅ (f) ❌ |

### Lec 11.2: Knapsack and Subset Sum

| Chain | Verdicts |
|---|---|
| Greedy rules | (a) ❌ (b) ❌ (c) ❌ (d) ❌ (e) ✅ (f) ✅ (g) ❌ |
| The DP | (a) ❌ (b) ✅ (c) ❌ (d) ✅ (e) ✅ (f) ❌ (g) ✅ |
| Pseudo-polynomial time | (a) ❌ (b) ✅ (c) ✅ (d) ✅ (e) ❌ (f) ✅ (g) ✅ (h) ❌ (i) ❌ |
| The ratio rule | (a) ❌ (b) ✅ (c) ✅ (d) ✅ (e) ❌ (f) ✅ |
| Knapsack by value | (a) ✅ (b) ❌ (c) ✅ (d) ❌ (e) ✅ (f) ✅ |
| With repetition | (a) ❌ (b) ✅ (c) ✅ (d) ❌ (e) ✅ (f) ❌ (g) ✅ |
| Subset sum | (a) ✅ (b) ❌ (c) ✅ (d) ❌ (e) ✅ (f) ✅ |
| Balanced partition | (a) ✅ (b) ❌ (c) ❌ (d) ❌ (e) ✅ (f) ✅ (g) ✅ |
| Two knapsacks and other constraints | (a) ❌ (b) ❌ (c) ✅ (d) ❌ (e) ✅ (f) ✅ |

### Lec 12: P, NP and Reductions

| Chain | Verdicts |
|---|---|
| Certificates | (a) ✅ (b) ❌ (c) ✅ (d) ❌ (e) ✅ (f) ❌ (g) ❌ |
| From YES / NO to a solution | (a) ✅ (b) ❌ (c) ✅ (d) ❌ (e) ✅ (f) ✅ (g) ✅ |
| The classes | (a) ✅ (b) ❌ (c) ❌ (d) ❌ (e) ✅ (f) ✅ (g) ❌ (h) ✅ (i) ❌ |
| The direction of a reduction | (a) ✅ (b) ❌ (c) ✅ (d) ❌ (e) ❌ (f) ✅ (g) ❌ (h) ❌ (i) ✅ |
| 3-SAT to independent set | (a) ✅ (b) ❌ (c) ❌ (d) ✅ (e) ✅ (f) ✅ |
| Independent set, clique, vertex cover | (a) ✅ (b) ✅ (c) ✅ (d) ❌ (e) ❌ (f) ✅ (g) ✅ |
| Clique on graphs of degree at most 3 | (a) ✅ (b) ❌ (c) ❌ (d) ✅ (e) ✅ (f) ❌ (g) ✅ |
| A clique and an independent set | (a) ✅ (b) ❌ (c) ❌ (d) ✅ (e) ✅ (f) ✅ |
| Hamiltonian path, Hamiltonian cycle, TSP | (a) ✅ (b) ❌ (c) ❌ (d) ✅ (e) ❌ (f) ❌ (g) ✅ (h) ✅ |
| Coloring | (a) ✅ (b) ❌ (c) ❌ (d) ❌ (e) ✅ (f) ✅ (g) ❌ (h) ✅ (i) ✅ |
| Special cases and relatives | (a) ✅ (b) ❌ (c) ✅ (d) ❌ (e) ✅ (f) ❌ (g) ❌ (h) ✅ |

### Lec 13.0: Coping with NP-Completeness

| Chain | Verdicts |
|---|---|
| An NP-complete problem | (a) ❌ (b) ✅ (c) ✅ (d) ❌ (e) ❌ (f) ✅ (g) ❌ |
| Backtracking for SAT | (a) ❌ (b) ✅ (c) ✅ (d) ❌ (e) ✅ (f) ✅ (g) ✅ (h) ❌ |
| A vertex cover of size at most $k$ | (a) ✅ (b) ✅ (c) ✅ (d) ✅ (e) ❌ (f) ✅ (g) ❌ (h) ✅ |
| Branch and bound | (a) ❌ (b) ❌ (c) ❌ (d) ❌ (e) ❌ (f) ✅ (g) ✅ (h) ❌ |
| The lower bound for TSP | (a) ✅ (b) ✅ (c) ✅ (d) ✅ (e) ✅ (f) ✅ (g) ✅ (h) ❌ (i) ✅ |
| 2-change local search for TSP | (a) ❌ (b) ✅ (c) ✅ (d) ❌ (e) ❌ |
| Better local optima | (a) ✅ (b) ✅ (c) ❌ (d) ✅ (e) ✅ (f) ✅ (g) ❌ (h) ❌ |
| Minimum cut by local search | (a) ✅ (b) ❌ (c) ❌ (d) ❌ (e) ❌ |
| Simulated annealing | (a) ✅ (b) ❌ (c) ✅ (d) ❌ (e) ❌ (f) ❌ (g) ✅ (h) ✅ |

### Lec 13.1: Approximation Algorithms

| Chain | Verdicts |
|---|---|
| The approximation ratio | (a) ✅ (b) ✅ (c) ❌ (d) ❌ (e) ✅ (f) ❌ (g) ✅ (h) ✅ |
| Approximation schemes | (a) ✅ (b) ✅ (c) ❌ (d) ✅ (e) ✅ (f) ❌ (g) ✅ |
| Max cut | (a) ✅ (b) ✅ (c) ❌ (d) ❌ (e) ✅ (f) ✅ (g) ❌ |
| Vertex cover by a maximal matching | (a) ✅ (b) ❌ (c) ✅ (d) ❌ (e) ❌ (f) ✅ (g) ❌ (h) ❌ (i) ❌ |
| From a vertex cover to an independent set | (a) ✅ (b) ✅ (c) ✅ (d) ❌ (e) ✅ (f) ❌ |
| First Fit | (a) ✅ (b) ❌ (c) ✅ (d) ✅ (e) ✅ (f) ❌ (g) ❌ (h) ❌ (i) ✅ |
| Jobs on machines | (a) ✅ (b) ✅ (c) ❌ (d) ✅ (e) ✅ (f) ❌ (g) ❌ (h) ✅ |
| The tree walk | (a) ✅ (b) ✅ (c) ✅ (d) ✅ (e) ❌ (f) ❌ (g) ✅ (h) ❌ |
| Three tours | (a) ✅ (b) ❌ (c) ✅ (d) ✅ |
| Rounding the values | (a) ❌ (b) ✅ (c) ✅ (d) ❌ (e) ✅ (f) ❌ (g) ✅ (h) ❌ |
| General TSP | (a) ✅ (b) ✅ (c) ✅ (d) ✅ (e) ❌ (f) ❌ (g) ❌ |
| How well problems can be approximated | (a) ❌ (b) ❌ (c) ❌ (d) ❌ (e) ❌ (f) ✅ |
