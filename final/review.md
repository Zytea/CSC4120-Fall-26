# 1. Greedy algorithms

## 1.1 Greedy correctness

==**Greedy**==. Pick $g$ by the local rule. Keep $g$ and solve the remainder.

**Greedy is optimal** if both properties hold at every step.

**1. Greedy-choice property.** Some optimum contains $g$.

> *Exchange argument.* Fix an optimum $O$. If ${g\in O}$, done. Assume ${g\notin O}$.
>
> 1. **Find.** Identify the choices to replace. Exclude all earlier picks.
> 2. **Exchange.** Replace those choices to get $O'$. Keep the rest.
> 3. **Feasibility.** Show $O'$ satisfies every constraint.
> 4. **Value.**
>
>    - Equal value and ${g\in O'\implies}$ **some** optimum contains $g$.
>    - Strict improvement $\implies$ contradiction. **Every** optimum contains $g$.

**2. Optimal substructure.** With $g$ fixed, an optimal remainder gives an optimum.

> *Replacement argument.* Fix an optimum $O$ containing $g$.
>
> 1. **Feasibility.** Show that $g$ still fits with an optimal remainder.
> 2. **Value.** Show the replacement cannot worsen the total.
>
> *Induction.* Greedy solves the base case. Assume it solves the smaller remainder.
>
> **Greedy-choice property** fixes $g$. **Optimal substructure** gives an optimal total.

> [!IMPORTANT]
>
> **Example. Coin change.** $C(A)$ = fewest coins paying integer ${A\ge0}$.
>
> **Input.** Positive integer denominations $D$, ${1\in D}$. Unlimited copies.
>
> **Greedy.** For ${A>0}$, take ${g=\max\{d\in D:d\le A\}}$. Repeat on ${A-g}$.
>
> - ✅ **Powers** ${D=\{1,c,\ldots,c^k\}}$, integer ${c\ge2}$.
> - ❌ **Arbitrary $\boldsymbol{D}$.** With $1,4,5$, greedy takes ${5+1+1+1}$ for $8$. ${4+4}$ uses fewer.
>
> *Powers of $c$.* For ${A>0}$ let ${g=c^r}$. If ${r=0}$, only 1 fits. Assume ${r\ge1}$.
>
> 1. **Greedy-choice property.** Every optimum contains $g$.
>
>    *Exchange argument.* Fix an optimal payment $O$. Assume ${g\notin O}$.
>
>    1. **Find.** All coins in $O$ are below $g$. With at most ${c-1}$ of each,
>
>       $$
>       \text{amount paid}\le(c-1)\sum_{i=0}^{r-1}c^i=g-1<A.
>       $$
>
>       ${\implies O}$ has at least $c$ copies of some $c^i$, ${i<r}$.
>    2. **Exchange.** Replace those $c$ coins by 1 coin of value $c^{i+1}$ to get $O'$.
>    3. **Feasibility.** ${i+1\le r\implies c^{i+1}\in D}$. Same amount, ${c\cdot c^i=c^{i+1}}$.
>    4. **Value.** ${|O'|=|O|-c+1<|O|}$.
>
>       **Strict improvement** $\implies$ contradiction. Every optimum contains $g$.
>
> 2. **Optimal substructure.** ${C(A)=1+C(A-g)}$.
>
>    *Replacement argument.* Fix an optimal payment $O$ containing $g$.
>
>    1. **Feasibility.** Replace the payment of ${A-g}$ by an optimal one. Keep $g$.
>    2. **Value.** ${C(A-g)\le |O|-1}$ since the old remainder uses ${|O|-1}$ coins.
>
>       ${\implies C(A)\le1+C(A-g)\le |O|=C(A)}$.
>
> *Induction.* ${C(0)=0}$. Greedy uses ${C(A-g)}$ coins for the remainder, hence $C(A)$ total.

> [!NOTE]
>
> **Q1. Pay $\boldsymbol{A}$ with the fewest coins. Unlimited copies of each ${\boldsymbol{d\in D}}$, ${\boldsymbol{1\in D}}$.** *(Pre-lecture, CLRS coin changing)*
>
> **Greedy takes the largest coin that fits.**
>
> **(a) ${\boldsymbol{1\in D\implies}}$ greedy is optimal.**
>
> ❌ ${1\in D}$ guarantees feasibility only. With $1,4,5$, ${4+4}$ beats greedy's ${5+1+1+1}$.
>
> **(b) Try every first coin, then use greedy ${\boldsymbol{\implies}}$ optimal payment.**
>
> ❌ Only the first choice changes. Greedy can still fail on the remainder.
>
> Same $D$, pay $12$. Only ${4+4+4}$ is optimal. The first $4$ leaves $8$ again.
>
> **(c) DP finds the minimum in $\boldsymbol{O(A|D|)}$ time for any $\boldsymbol{D}$.**
>
> ✅ Try every first coin $d$. Solve the remainder ${a-d}$ **optimally**.
>
> $$
> C(0)=0,\qquad C(a)=1+\min_{d\in D,\ d\le a} C(a-d).
> $$
>
> ${a-d<a\implies}$ fill ${a=1,\ldots,A}$. Try $|D|$ coins per amount. Return $C(A)$.
>
> Assume ${D=\{1,c,\ldots,c^k\}}$ for an integer ${c\ge2}$.
>
> **(d) Every optimum uses $\boldsymbol{\lfloor \frac{A}{c^k}\rfloor}$ coins of value $\boldsymbol{c^k}$.**
>
> ✅ Greedy takes $c^k$ while it fits. Every optimum must do the same.
>
> Stop after $q$ copies ${\iff 0\le A-qc^k<c^k\iff q=\lfloor\frac{A}{c^k}\rfloor}$.

## 1.2 MST properties

### 1.2.1 Trees and bridges

Simple undirected ${G=(V,E)}$, ${n=|V|\ge1}$, ${m=|E|}$. Write $uv$ for an edge.

**(a) Tree and forest definitions**

- ==**Tree**== $\iff$ any 2 of **connected**, **acyclic**, **${\boldsymbol{m=n-1}}$**.
- ==**Forest**== $\iff$ **every component is a tree** ${\iff G}$ is **acyclic**.

**Forest** with component sizes ${n_1,\ldots,n_k\implies m=\sum_{i=1}^k(n_i-1)=n-k}$.

**(b) Spanning trees and spanning forests**

**Spanning tree** = a tree on all $n$ vertices using edges of $G$.

- A spanning tree exists ${\iff G}$ is connected.
- A **spanning forest** contains 1 spanning tree per component.

${\implies m\ge n-k}$, with equality ${\iff G}$ is a forest.

**(c) Cuts, cycles and bridges**

A ==**cut**== partitions $V$ into **2 nonempty sides** $S$ and ${V\setminus S}$.

$uv$ **crosses** the cut ${\iff u,v}$ lie on opposite sides.

$uv$ is a ==**bridge**== $\iff$ deleting it **increases the component count**.

$$
\begin{aligned}
uv\text{ is a bridge}
&\iff G-uv\text{ separates }u,v\\
&\iff uv\text{ lies on no cycle}\\
&\iff\text{only }uv\text{ crosses some cut}.
\end{aligned}
$$

**Tree $\boldsymbol{T}$.** Each vertex pair has a unique simple path. A **leaf** has degree 1.

- Add ${uv\notin T}$. The tree path from $u$ to $v$ plus $uv$ is the only cycle.
- Delete ${uv\in T}$. The 2 components of ${T-uv}$ define a cut separating $u,v$.

**(d) MST definition and edge exchange**

Assume $G$ is connected. Negative weights and ties are allowed.

A ==**minimum spanning tree (MST)**== minimizes **${\boldsymbol{w(T)=\sum_{e\in T}w(e)}}$**.

Let $T$ be a spanning tree, ${e\notin T}$ and ${f\in T}$.

$$
\begin{aligned}
&T+e-f\text{ is a spanning tree}\\
\iff\ &f\text{ lies on the unique cycle in }T+e\\
\iff\ &e\text{ joins the 2 components of }T-f.
\end{aligned}
$$

**MST $\boldsymbol{T}$.** A valid swap gives ${w(T)\le w(T+e-f)\iff w(f)\le w(e)}$.

### 1.2.2 Cuts and cycles

**(a) Cut property**

Fix ${e=uv}$. Let $T$ range over **MSTs**.

- $e$ is **lightest** across **some cut** ${\iff \boldsymbol{\exists T},\ e\in T}$.
- $e$ is **uniquely lightest** across **some cut** ${\iff \boldsymbol{\forall T},\ e\in T}$.

> ${(\Rightarrow)}$ *Exchange argument.* Let $e$ be lightest across cut $D$. Assume ${e\notin T}$.
>
> ![The tree path from u to v crosses the cut at e' = xy.](assets/g91p-cut.svg)
>
> 1. **Find.** The tree path from $u$ to $v$ joins opposite sides of $D$.
>
>    $\implies$ some edge $e'$ on this path crosses $D$.
>
> 2. **Exchange.** ${T'=T+e-e'}$.
> 3. **Feasibility.** Removing $e'$ breaks the cycle, so $T'$ is a spanning tree.
> 4. **Value.** $e$ lightest across ${D\implies w(e)\le w(e')}$.
>
>    ${\implies w(T')=w(T)+w(e)-w(e')\le w(T)}$. Hence $T'$ is an MST.
>
>    **Uniquely lightest** ${\implies w(T')<w(T)}$, a contradiction.
>
> ${(\Leftarrow)}$ Take an MST $T$ containing $e$. Use the **cut of ${\boldsymbol{T-e}}$**.
>
> For any other crossing edge $f$, ${T-e+f}$ is a spanning tree.
>
> Since $T$ is minimum, ${w(T)\le w(T-e+f)\iff w(e)\le w(f)}$.
>
> A tie gives an MST omitting $e$, impossible if ${\forall T,\ e\in T}$.

**(b) Cycle property**

Fix ${e=uv}$. Let $T$ range over **MSTs**.

- $e$ is **heaviest** on **some cycle** ${\iff \boldsymbol{\exists T},\ e\notin T}$.
- $e$ is **uniquely heaviest** on **some cycle** ${\iff \boldsymbol{\forall T},\ e\notin T}$.

> ${(\Rightarrow)}$ *Exchange argument.* Let $e$ be heaviest on cycle $C$. Assume ${e\in T}$.
>
> ![The remaining path in C crosses the cut of T minus e at e' = xy.](assets/g91p-cycle.svg)
>
> 1. **Find.** Removing $e$ from $T$ separates $u$ and $v$.
>
>    ${C-e}$ is still a path from $u$ to $v$
>
>    $\implies$ some edge $e'$ on this path joins the 2 components.
>
> 2. **Exchange.** ${T'=T-e+e'}$.
> 3. **Feasibility.** Adding $e'$ reconnects ${T-e}$, so $T'$ is a spanning tree.
> 4. **Value.** $e$ heaviest on ${C\implies w(e')\le w(e)}$.
>
>    ${\implies w(T')=w(T)-w(e)+w(e')\le w(T)}$. Hence $T'$ is an MST.
>
>    **Uniquely heaviest** ${\implies w(T')<w(T)}$, a contradiction.
>
> ${(\Leftarrow)}$ Take an MST $T$ omitting $e$. Use the **cycle in ${\boldsymbol{T+e}}$**.
>
> For any other cycle edge $f$, ${T+e-f}$ is a spanning tree.
>
> Since $T$ is minimum, ${w(T)\le w(T+e-f)\iff w(e)\ge w(f)}$.
>
> A tie gives an MST containing $e$, impossible if ${\forall T,\ e\notin T}$.

**(c) Ties**

- **Each cut.** Every MST **contains at least 1** lightest edge across it.
- **Each cycle.** Every MST **omits at least 1** heaviest edge on it.

> *Exchange argument.* Fix an MST $T$.
>
> - **Cut.** If $T$ omits all minima, add a lightest crossing edge.
>
>   The tree path crosses at a **heavier** edge. Removing it improves $T$.
> - **Cycle.** If $T$ contains all maxima, remove a heaviest cycle edge.
>
>   The rest of the cycle reconnects $T$ via a **lighter** edge, improving $T$.

**Singleton cut** $\{u\}$, ${n\ge2}$. Every MST contains a lightest edge at $u$.

**(d) Adding 1 edge**

- An edge set $X$ is ==**safe**== $\iff$ **some MST** contains **all of $\boldsymbol{X}$**.
- A cut **respects** $X$ $\iff$ **no edge in $\boldsymbol{X}$** crosses it.

$X$ is safe. Cut $D$ respects $X$. Edge ${e=uv}$ is lightest across $D$.

$\implies$ **${\boldsymbol{X\cup\{e\}}}$ is safe.**

> *Exchange argument.* Since $X$ is safe, take an MST ${T\supseteq X}$. If ${e\in T}$, done.
>
> 1. **Find.** The path from $u$ to $v$ in $T$ crosses $D$ at some edge $e'$.
> 2. **Exchange.** ${T'=T+e-e'}$.
> 3. **Feasibility.** Removing $e'$ breaks the cycle, so $T'$ is a spanning tree.
>
>    $D$ respects $X$ and $e'$ crosses ${D\implies e'\notin X}$.
>
>    $\implies$ **All earlier choices remain**, so ${X\cup\{e\}\subseteq T'}$.
> 4. **Value.** $e$ is lightest across ${D\implies w(e)\le w(e')}$.
>
>    ${\implies w(T')=w(T)+w(e)-w(e')\le w(T)}$. Hence **$\boldsymbol{T'}$ is an MST**.
>
> $T'$ is an MST containing ${X\cup\{e\}\implies X\cup\{e\}}$ is safe.

**(e) Deleting 1 edge**

The current graph contains an original MST.

**Delete 1 heaviest edge on a current cycle** $\implies$ **some original MST survives.**

> Current minimum = original minimum, since an original MST is still available.
>
> **Cycle property** $\implies$ some current MST omits this edge.

❌ Delete all tied maxima at once. The first deletion can destroy the cycle.

> [!NOTE]
>
> **Q1. Undirected adjacency lists, $\boldsymbol{n}$ vertices, $\boldsymbol{m}$ edges and $\boldsymbol{k}$ components.** *(DPV 5.3–5.4 · (d) MIT 6.046 Quiz 2, Q1e)*
>
> ![Both graphs have a cycle. The second has n minus 1 edges and an isolated vertex.](assets/count-connected.svg)
>
> **(a) ${\boldsymbol{m\ge n-k}}$, with equality exactly for forests.**
>
> ✅ 1 spanning tree per component gives a spanning forest with ${n-k}$ edges.
>
> Each extra edge closes a cycle within its component.
>
> **(b) ${\boldsymbol{m=n-1\implies G}}$ has a spanning tree.**
>
> ❌ Spanning tree ${\iff G}$ is connected. The right graph has an isolated vertex.
>
> **(c) Test in $\boldsymbol{O(n)}$ if a connected graph has a removable edge.**
>
> Connected $G$. **Removable edge** $\iff$ cycle ${\iff m\ge n}$.
>
> 1. Count adjacency entries. Return YES at $2n$ since each edge appears twice.
> 2. Return NO if the lists end earlier.
>
> **Time.** At most $n$ lists and $2n$ entries ${\implies O(n)}$.
>
> **(d) For a connected weighted graph with ${\boldsymbol{m=n}}$, find an MST in $\boldsymbol{O(n)}$.**
>
> **Delete a heaviest cycle edge** by the cycle property.
>
> ${m=n\implies}$ 1 edge beyond a spanning tree $\implies$ exactly 1 cycle.
>
> DFS finds the cycle in ${O(n+m)=O(n)}$.

### 1.2.3 Edge membership

**Test ${\boldsymbol{e=uv}}$ in ${\boldsymbol{O(n+m)}}$.** In ${G-e}$, run BFS from $u$ twice.

Let $S_{<}$ and $S_{\le}$ be the sets reached using weights $<w(e)$ and $\le w(e)$, respectively.

![Reaching v gives a cycle. Otherwise the reached set gives a cut.](assets/mst-reach.svg)

**Cut property**

- ${v\notin S_{<}\iff e}$ **lightest** across some cut $\iff$ **some** MST contains $e$.
- ${v\notin S_{\le}\iff e}$ **uniquely lightest** across some cut $\iff$ **every** MST contains $e$.

**Cycle property**

- ${v\in S_{\le}\iff e}$ **heaviest** on some cycle $\iff$ **some** MST omits $e$.
- ${v\in S_{<}\iff e}$ **uniquely heaviest** on some cycle $\iff$ **every** MST omits $e$.

**Ties.** ${v\in S_{\le}\setminus S_{<}\iff}$ **some but not all** MSTs contain $e$.

> [!NOTE]
>
> **Q1. Test membership of ${\boldsymbol{e=uv}}$ in MSTs of a connected graph. Allow ties.** *(CSC 4120 Lec 9.1, MST membership)*
>
> ![3 possibilities for e depending on the heaviest edge of the alternative path.](assets/mst-paths.svg)
>
> **(a) If Kruskal skips $\boldsymbol{e}$, no MST contains it.**
>
> ❌ Kruskal skipping $e$ proves **some MST omits $\boldsymbol{e}$**.
>
> A tie on the path between its endpoints permits an equal-cost swap.
>
> **(b) If every MST contains $\boldsymbol{e}$, then $\boldsymbol{e}$ is a bridge.**
>
> ❌ Bridge $\iff$ the **only** edge across some cut.
>
> **Uniquely lightest crossing edge** $\implies$ every MST uses it.
>
> Heavier crossings can still exist.
>
> **(c) Test whether some MST contains $\boldsymbol{e}$.**
>
> BFS from $u$ in ${G-e}$ with weights $<w(e)$. **YES** ${\iff v}$ is **unreached**.
>
> **(d) Test whether every MST contains $\boldsymbol{e}$.**
>
> BFS from $u$ in ${G-e}$ with weights $\le w(e)$. **YES** ${\iff v}$ is **unreached**.
>
> **Time.** ${O(n+m)}$ per BFS. In the middle graph only the second BFS reaches $v$.

### 1.2.4 Optimality and ties

Given a spanning tree $T$, take any ${e=uv\notin T}$.

$b_e$ = **maximum weight** on the tree path from $u$ to $v$.

$$
\begin{aligned}
T\text{ is an MST}&\iff\forall e\notin T,\ w(e)\ge b_e,\\
T\text{ is the unique MST}&\iff\forall e\notin T,\ w(e)>b_e.
\end{aligned}
$$

**Test.** DFS in $T$ for each ${e=uv\notin T}$ to find $b_e$. Total $O(mn)$.

> ${(\Rightarrow)}$ Replace a heaviest path edge $f$ by $e$.
>
> ${w(T+e-f)-w(T)=w(e)-b_e}$.
>
> A decrease contradicts optimality. A tie rules out uniqueness.
>
> ${(\Leftarrow)}$ ${w(e)\ge b_e\iff e}$ is heaviest on the cycle in ${T+e}$.
>
> Delete the outside edges in any order. Their tree paths stay intact.
>
> $\implies$ The cycle property preserves an MST until only $T$ remains.
>
> **Strict** ${w(e)>b_e}$ for all outside edges $\implies$ every MST omits all of them.

✅ **Distinct weights** $\implies$ no tie in this test $\implies$ **unique MST**.

❌ **Unique MST** $\implies$ distinct weights. A tree may have ties.

> [!NOTE]
>
> **Q1. $\boldsymbol{T}$ is an MST of $\boldsymbol{G}$. Weights may repeat.** *((a–b) DPV 5.9 variants · (c–d) CLRS 23.1-6 and extension · (e–f) MIT 6.046 PS6, 6-2b variant)*
>
> ![An edge shared by 2 cycles, a tie at b and the cheapest edges at each vertex.](assets/mst-traps.svg)
>
> **(a) The unique lightest edge of a cycle must be in $\boldsymbol{T}$.**
>
> ❌ A unique minimum on a **cut** forces inclusion.
>
> In the first graph, $uv$ is lightest on $uxvu$ and uniquely heaviest on $uyvu$.
>
> **(b) With distinct weights, a tree edge is cheapest on every cut it crosses.**
>
> ❌ It must be cheapest on the cut of **${\boldsymbol{T-e}}$**.
>
> On the right, $bc$ is required but $ab$ is cheaper across $\{b\}$.
>
> **(c) Unique MST ${\boldsymbol{\iff}}$ every cut has a unique lightest edge.**
>
> ❌ ${(\Rightarrow)}$ A cut can tie even when both lightest edges are forced.
>
> In the middle graph both edges at $b$ are bridges.
>
> ${(\Leftarrow)}$ Each tree edge $e$ is forced by the cut of ${T-e}$.
>
> **(d) Test whether $\boldsymbol{T}$ is unique.**
>
> For each ${e=uv\notin T}$, DFS in $T$ finds a heaviest edge $f$ on the $u$–$v$ path.
>
> - **Tie** ${w(e)=w(f)\implies T+e-f}$ is another MST.
> - **All strict** ${w(e)>w(f)\implies}$ all outside edges are excluded. $T$ is unique.
>
> **Time.** At most $m$ DFS runs in $T$, $O(mn)$ total.
>
> **Now assume distinct weights.**
>
> **(e) Taking each vertex's cheapest incident edge gives the MST.**
>
> ❌ Each edge is forced by a singleton cut. The edges need not connect $G$.
>
> **(f) Repeating (e) on contracted components gives the MST.**
>
> ✅ **Borůvka.** The unique lightest edge leaving each component is forced.
>
> ![The vertices choose ab and cd in round 1. The 2 components then choose bc.](assets/g91q-edg-f.svg)

## 1.3 MST algorithms

### 1.3.1 Union–find

1 rooted tree per set. $\pi[x]$ is the parent of $x$. Each root represents its set.

${\operatorname{find}(x)=\operatorname{find}(y)\iff x,y}$ belong to the same set.

**(a) makeset(x)**

${\pi[x]\gets x}$, ${\operatorname{rank}[x]\gets0}$ in $O(1)$.

**(b) find(x)**

Follow parent pointers from $x$ to the root $r$. Return $r$.

**Path compression.** For every $y$ on that path set ${\pi[y]\gets r}$. Ranks stay unchanged.

![Only the search path from x to r is compressed.](assets/compress-find.svg)

**(c) union(x, y) by rank**

$$
r_x=\operatorname{find}(x),\qquad r_y=\operatorname{find}(y).
$$

If ${r_x=r_y}$, stop. Otherwise compare the root ranks.

$$
\begin{aligned}
\operatorname{rank}[r_x]>\operatorname{rank}[r_y]
&\implies \pi[r_y]\gets r_x,\\
\operatorname{rank}[r_x]<\operatorname{rank}[r_y]
&\implies \pi[r_x]\gets r_y,\\
\operatorname{rank}[r_x]=\operatorname{rank}[r_y]
&\implies\begin{cases}
\pi[r_x]\gets r_y,\\
\operatorname{rank}[r_y]\gets\operatorname{rank}[r_y]+1.
\end{cases}
\end{aligned}
$$

On a tie, either root may win. Increment **only the winner's rank**.

**(d) Union by size**

Attach the smaller root's tree to the larger root. Update the new root's size.

**Depth** $\le\lfloor\log_2 n\rfloor$.

> Each depth increase at least doubles the size of the set containing that vertex.

**(e) Rank and height**

**Union by rank.** Depth = edges to the root. Height = edges to a deepest leaf.

$$
\begin{aligned}
\text{Without compression}\quad&\operatorname{rank}[x]=\operatorname{height}(x),\\
\text{With compression}\quad&\operatorname{rank}[x]\ge\operatorname{height}(x).
\end{aligned}
$$

- **Size.** Each rank-$k$ root represents at least $2^k$ elements.
- **Depth.** Ranks increase toward the root $\implies$ depth $\le\lfloor\log_2 n\rfloor$.
- **Count.** At most $\lfloor n/2^k\rfloor$ nodes have rank $k$.

> ![2 trees of rank k minus 1 merge into a rank k tree.](assets/g91-union-by-rank.svg)
>
> 1. **Size.** A singleton has rank 0 and size ${1=2^0}$.
>
>    Rank $k$ requires merging 2 rank-${(k-1)}$ roots.
>
>    $\implies$ size ${\ge 2^{k-1}+2^{k-1}=2^k}$.
> 2. **Depth.** Link lower rank under higher. On a tie raise the winner's rank.
>
>    ${\implies\operatorname{depth}(x)\le\operatorname{rank}[\text{root}]\le\lfloor\log_2 n\rfloor}$.
> 3. **Count.** Omitting compression preserves root links and ranks.
>
>    Ranks increase toward the root $\implies$ rank-$k$ subtrees are disjoint.
>
>    $\implies$ At most $\lfloor n/2^k\rfloor$ such subtrees fit.

**(f) Worst-case and amortized costs**

**Union by rank.** Start with $n$ singletons. Make $q$ calls to `find` or `union`.

**Worst case per call** $O(\log n)$, even with compression.

**Amortized cost** = total cost of the calls divided by $q$.

| Path compression | Amortized per call | Total |
|---|---|---|
| ❌ | $O(\log n)$ | ${O(n+q\log n)}$ |
| ✅ | **$\boldsymbol{O(\log^* n)}$** | ${O(n+q\log^* n)}$ |

$\log^* n$ counts how many times to apply $\log_2$ to reach a value $\le 1$.

${65536\to16\to4\to2\to1 \implies \log^*65536=4}$.

> [!NOTE]
>
> **Q1. Use union by rank and path compression. Both roots start at rank 2.** *((a–b) HW8, DPV 5.11, adapted · (c) Pre-lecture)*
>
> **On a rank tie, the smaller root points to the larger.**
>
> ![Only the 2 search paths are shortened. Node 3 stays below root 4 of the first tree.](assets/uf.svg)
>
> **(a) `union(4,5)` changes only the parent of root 4.**
>
> ❌ `union` finds both roots before linking them.
>
> - **Compression** gives ${\pi[5]=8}$.
> - **Rank tie** gives ${\pi[4]=8}$ and raises the rank of 8 to 3.
>
> **(b) After `find(1)` every other node points directly to 8.**
>
> ❌ `find(1)` changes **only its search path**. Vertex 3 stays under 4.
>
> Ranks stay unchanged.
>
> **(c) Every rank-$\boldsymbol{k}$ root has exactly $\boldsymbol{2^k}$ elements.**
>
> ❌ **At least** $2^k$. Absorbing a lower-rank root increases size at fixed rank.

> [!NOTE]
>
> **Q2. Start with ${\boldsymbol{n=2^k}}$ singletons. Merge equal-rank roots in pairs for $\boldsymbol{k}$ rounds.** *((a–b) DPV 5.12, Berkeley CS170 · (c) MIT 6.046 Spring 2012 Final Q2a)*
>
> **Count only unions and finds.**
>
> ![Each round merges equal-rank roots. A deepest path grows by 1 edge per round.](assets/g91-tf-rank-deep.svg)
>
> **(a) Without compression, ${\boldsymbol{q\ge 2n}}$ operations can take $\boldsymbol{\Theta(q\log n)}$.**
>
> ✅ After ${n-1}$ unions a deepest leaf has depth ${k=\log_2 n}$.
>
> Use the remaining ${q-n+1>\frac q2}$ calls to find that leaf's root repeatedly.
>
> **(b) With compression, every single find costs $\boldsymbol{O(\log^*n)}$.**
>
> ❌ This bound is **amortized**. The unions only used roots.
>
> $\implies$ The first find at a deepest leaf still costs $\Theta(\log n)$.
>
> **(c) Union by size ${\boldsymbol{\implies}}$ depth $\boldsymbol{O(\log n)}$.**
>
> ✅ Link the smaller set under the larger. It at least doubles in size.
>
> $\implies$ Depth $\le\lfloor\log_2 n\rfloor$. Reversing this rule can form a chain.

> [!NOTE]
>
> **Q3. Test $\boldsymbol{m}$ constraints ${\boldsymbol{x_i=x_j}}$ or ${\boldsymbol{x_i\ne x_j}}$ on $\boldsymbol{n}$ unrestricted variables.** *(DPV 5.25)*
>
> **(a) Testing and discarding each disequality as it arrives is safe.**
>
> ❌ A later equality can merge 2 sets that passed an earlier test.
>
> **(b) Give an efficient test.**
>
> 1. Create 1 singleton per variable. Apply `union(x,y)` to all equalities.
> 2. Reject $\iff$ some ${x\ne y}$ constraint has ${\operatorname{find}(x)=\operatorname{find}(y)}$.
>
> - **Same root.** Equalities force the same value. A disequality fails.
> - **No such pair.** Assign distinct values to distinct roots. All constraints hold.
>
> **Time** ${O(n+m\log^*n)}$ using rank and path compression.

### 1.3.2 Kruskal and Prim

**Greedy MST.** On a connected graph, start with ${X=\varnothing}$.

Add a **lightest** edge across a cut that **no edge of $\boldsymbol{X}$ crosses**.

**Invariant.** Some MST contains $X$ ($X$ is **safe**). At ${|X|=n-1}$, **$\boldsymbol{X}$ is that MST**.

![Kruskal scans uv before any other edge leaving the component of u. Prim compares the minimum key at v with the weight of any other edge yx leaving S.](assets/mst-choice.svg)

**(a) Kruskal**

1. Start with `makeset(v)` for all $v$.
2. Scan **all edges** from lightest to heaviest.
3. If ${\operatorname{find}(u)\ne\operatorname{find}(v)}$, add $uv$ to $X$ and call `union(u,v)`.

> *Proof.* Before adding $uv$, let $C_u$ be $u$'s component in $(V,X)$.
>
> 1. **Cut.** Different roots ${\implies uv}$ leaves $C_u$. No edge of $X$ leaves $C_u$.
> 2. **Lightest.** Let $e'$ be any other edge leaving $C_u$.
>
>    Each scan joins the endpoints unless they are already connected.
>
>    Components never split $\implies$ no earlier edge leaves $C_u$.
>
>    $\implies$ Kruskal scans $uv$ before $e'$ ${\implies w(uv)\le w(e')}$.
> 3. **Cut property.** ${X\cup\{uv\}}$ is safe.

**Time.** With union by rank on a connected simple graph, $O(m)$ finds and ${n-1}$ links.

- **Merge sort.** ${\Theta(m\log m)=\Theta(m\log n)}$ since ${n-1\le m<n^2}$.
- **Sorted input** or **counting sort** on $\{1,\ldots,m\}$ + compression ${\implies O(m\log^* n)}$.

**(b) Prim**

Take a lightest edge leaving the extracted set $S$. The queue holds ${Q=V\setminus S}$.

After each round, for each ${v\in Q}$, keep a lightest edge $\pi[v]v$ from $S$ if one exists.

${\mathrm{key}[v]=w(\pi[v],v)}$ for that edge, $\infty$ if none.

1. ${Q\gets V}$. Set ${\mathrm{key}[s]=0}$, other keys $\infty$.
2. Extract a minimum-key $v$. If ${v\ne s}$, add $\pi[v]v$ to $X$.
3. For each neighbor ${x\in Q}$ with ${w(v,x)<\mathrm{key}[x]}$,

   ${\mathrm{key}[x]\gets w(v,x)}$ and ${\pi[x]\gets v}$. Repeat from step 2 until $Q$ is empty.

> *Proof.* Before extracting ${v\ne s}$, let ${u=\pi[v]}$.
>
> 1. **Cut.** ${u\in S}$, ${v\notin S\implies uv}$ leaves $S$. All edges of $X$ lie inside $S$.
> 2. **Lightest.** Let ${e'=yx}$ be any other edge leaving $S$, with ${x\in Q}$.
>
>    When $y$ entered $S$, step 3 ensured ${\mathrm{key}[x]\le w(y,x)}$. Keys only decrease.
>
>    Extract the minimum ${\implies w(uv)=\mathrm{key}[v]\le\mathrm{key}[x]\le w(e')}$.
> 3. **Cut property.** ${X\cup\{uv\}}$ is safe.

- **Prim.** Minimize $w(u,v)$ across the cut.
- **Dijkstra.** Minimize ${d[u]+w(u,v)}$ across the cut.

$d[u]$ is the distance from $s$ to $u$. Dijkstra requires nonnegative weights.

**Time.** $n$ extractions, at most $m$ decreases. Fibonacci heap costs are amortized.

| Queue | Extract | Decrease | Total |
|---|---|---|---|
| Array | $O(n)$ | $O(1)$ | $O(n^2)$ |
| Binary heap | $O(\log n)$ | $O(\log n)$ | ${O((n+m)\log n)}$ |
| Fibonacci heap | $O(\log n)$ | $O(1)$ | ${O(m+n\log n)}$ |

**(c) Ties in Kruskal and Prim**

**Either algorithm can return any specified MST $\boldsymbol{T}$.** Prefer edges of $T$ on ties.

- **Kruskal.** Order equal-weight edges of $T$ first.
- **Prim.** Favor edges of $T$ in both key updates and extraction.

> [!NOTE]
>
> **Q1. Compare Kruskal and Prim on a connected undirected graph.** *(DPV 5.9 · (d) Stanford online Theory Q5, extended to Prim)*
>
> **(a) Both algorithms take edges in nondecreasing order.**
>
> ❌ **Kruskal** scans all edges from lightest to heaviest.
>
> **Prim** takes a lightest edge leaving the extracted set $S$.
>
> Growing $S$ can make a lighter edge eligible.
>
> **(b) Prim remains valid with negative edges.**
>
> ✅ The cut property requires a lightest crossing edge. Its sign is unrestricted.
>
> **(c) Changing the tie rule can change the weight of the MST.**
>
> ❌ A tie can change the **edges**. Every MST achieves the same weight.
>
> ![With BC already chosen, BD and CD tie for the cheapest edge joining D to the component.](assets/mst-answers.svg)
>
> **(d) With suitable tie-breaking, either algorithm can return any MST $\boldsymbol{T}$.**
>
> ✅ Prefer edges of $T$ on ties.
>
> - **Kruskal.** ${e=uv\notin T\implies e}$ is heaviest on the cycle in ${T+e}$.
>
>   $\implies$ All edges on the tree path from $u$ to $v$ have weight $\le w(e)$.
>
>   Ties favor ${T\implies}$ Kruskal scans the whole path before $e$.
>
>   ${\implies u,v}$ are already connected. Kruskal skips $e$.
> - **Prim.** Every cut has a lightest edge in $T$.
>
>   Ties favor $T$ in updates and extraction $\implies$ Prim takes an edge of $T$.
>
> **(e) Positive weights ${\boldsymbol{\implies}}$ Prim gives a shortest-path tree (SPT).**
>
> ❌ **Prim** compares $w(u,v)$. **Dijkstra** compares ${d[u]+w(u,v)}$.
>
> A cheaper last edge can follow a longer path.

> [!NOTE]
>
> **Q2. Run Kruskal with rank and path compression on a connected simple graph.** *(CSC 4120 Lec 9.1, Kruskal and Prim)*
>
> **(a) Comparison sorting allows $\boldsymbol{O(m\log^*n)}$ worst-case time.**
>
> ❌ Sorting arbitrary weights by comparison alone requires
>
> $$
> \Omega(m\log m)=\Omega(m\log n),\qquad n-1\le m<n^2.
> $$
>
> **(b) Sorted input or weights in $\boldsymbol{\{1,\ldots,m\}}$ allow $\boldsymbol{O(m\log^*n)}$ total time.**
>
> ✅ Skip sorting or use counting sort in $O(m)$.
>
> Rank and compression give $O(m\log^*n)$ for the $O(m)$ set operations.
>
> **(c) Test connectivity by DFS in the current forest. Bound the time.**
>
> At most ${n-1}$ forest edges ${\implies O(n)}$ per DFS and $O(mn)$ for all tests.
>
> **(d) Dense graph. Compare Kruskal with array and binary-heap Prim.**
>
> **Array Prim** has the better bound for ${m=\Theta(n^2)}$.
>
> - **Array**. Scan $n$ keys $n$ times plus $O(m)$ updates, $O(n^2)$ total.
> - **Heap or comparison sorting**. ${O(m\log n)=O(n^2\log n)}$.

> [!NOTE]
>
> **Q3. Scan the edges of a connected graph in arbitrary order.** *(Pre-lecture, DPV 5.7, Stanford online)*
>
> **Take ${\boldsymbol{uv\iff u,v}}$ lie in different current components.**
>
> **(a) The result is a spanning tree.**
>
> ✅ **Acyclic.** Take an edge only between different components.
>
> **Connected.** After each scan, the endpoints of that edge are connected.
>
> Components never split $\implies$ no input edge joins 2 final components.
>
> $\implies$ Only 1 component remains since the input graph is connected.
>
> **(b) The result must be minimum.**
>
> ❌ Kruskal scans edges from lightest to heaviest.
>
> An arbitrary scan can accept the **unique heaviest** edge of a cycle.
>
> **(c) Scanning heaviest first gives a maximum spanning tree.**
>
> ✅ This is Kruskal on negated weights. Minimizing $-w(T)$ maximizes $w(T)$.
>
> **Insert in any order. Whenever a cycle forms, delete a heaviest edge on it.**
>
> ![In order ac,bc,ab the first 2 edges cost 5. Replacing ac by ab gives cost 3.](assets/g91q-ord-d.svg)
>
> **(d) The resulting tree is an MST.**
>
> ✅ **Cycle property.** Kept and unseen edges together still contain an MST.
>
> At the end the kept edges are acyclic and contain an MST, so they equal it.

### 1.3.3 Borůvka

**Borůvka returns the unique MST** on a connected graph with **distinct weights**.

Start with ${X=\varnothing}$. Repeat until $(V,X)$ is connected.

1. Each component marks a **lightest edge leaving it**.
2. Add all marked edges to $X$ simultaneously. Count each edge once.

> Distinct weights $\implies$ each marked edge is **uniquely lightest** across its cut.
>
> Cut property $\implies$ every MST contains all marked edges.
>
> At termination $X$ is connected and contained in an MST ${\implies X}$ is that MST.

**Time.** At most $\lceil\log_2 n\rceil$ rounds, ${O((n+m)\log n)=O(m\log n)}$ total.

> **Rounds.** Each new component contains at least 2 old ones.
>
> $\implies$ At most $n/2^i$ components remain after $i$ rounds.
>
> **1 round.** Label components by DFS in $(V,X)$. Scan all $m$ edges for the minima.

### 1.3.4 Reverse-delete

**Scan from heaviest to lightest.** Delete $uv$ ${\iff u,v}$ stay connected without $uv$.

**Result.** An MST in $O(m^2)$ with 1 BFS per edge.

> [!NOTE]
>
> **Q1. Start with a connected undirected graph.** *(DPV 5.21, Stanford online PS2 Q3)*
>
> **Scan edges from heaviest to lightest. Delete ${\boldsymbol{e\iff e}}$ is on a current cycle.**
>
> **(a) Prove optimality.**
>
> 1. **Heaviest.** Let $C$ be a current cycle containing $e$.
>
>    Every earlier edge was deleted or kept as a bridge.
>
>    Deletions cannot create cycles $\implies$ none of those edges lies on $C$.
>
>    ${\implies e}$ is first on $C$ in decreasing order ${\implies e}$ is heaviest on $C$.
> 2. **Cycle property.** Deleting $e$ preserves an MST.
> 3. **Termination.** Only bridges remain $\implies$ the surviving MST uses every edge.
>
> **(b) Give the test and the total time.**
>
> BFS from $u$ without $uv$. Delete ${uv\iff v}$ is reached.
>
> **Time.** ${O(m\log m)+m\cdot O(n+m)=O(m^2)}$ since $G$ is connected.

## 1.4 MST updates

### 1.4.1 Weight order

**Strictly increasing $\boldsymbol{g}$ preserves exactly the same MSTs.**

> For ${e=uv\notin T}$, let $b_e$ be the maximum weight on the tree path from $u$ to $v$.
>
> The MST test uses only comparisons ${w(e)\ge b_e\iff g(w(e))\ge g(b_e)}$.

- ✅ ${w+c}$ for any $c$, $cw$ for ${c>0}$, $2^w$, $w^2$ for ${w\ge0}$.
- ❌ $w^2$ with signed weights. It reverses the order of negative weights.

Negating every weight turns a maximum spanning tree into an MST.

> [!NOTE]
>
> **Q1. Replace each weight $\boldsymbol{w}$ by $\boldsymbol{g(w)}$.** *(DPV 5.5, Berkeley CS170, adapted)*
>
> **(a) A strictly increasing $\boldsymbol{g}$ preserves exactly the same MSTs.**
>
> ✅ $T$ is an MST $\iff$ each ${e\notin T}$ is heaviest on the cycle in ${T+e}$.
>
> Strictly increasing $g$ preserves every such comparison, including ties.
>
> ![Adding 1 changes the shortest path. Squaring makes the negative edge the most expensive.](assets/weight-change.svg)
>
> **(b) Adding 1 also preserves shortest paths.**
>
> ❌ A path gains its **edge count**. Competing paths can gain different amounts.
>
> **(c) Squaring preserves MSTs with signed weights.**
>
> ❌ Squaring reverses the order of negative weights.
>
> A lightest cut edge can become a unique cycle maximum.

### 1.4.2 Edges and vertices

**(a) Updating 1 weight**

Given an MST $T$, change $w(e)$. Include $e$ itself among the replacements.

- **${\boldsymbol{e\notin T}}$ gets cheaper.** Add $e$, drop a heaviest edge on the cycle in ${T+e}$.

  DFS in $T$ takes $O(n)$.
- **${\boldsymbol{e\in T}}$ gets costlier.** Delete $e$, add a lightest edge across the cut of ${T-e}$.

  DFS in ${T-e}$ and scan all edges in ${O(n+m)}$.
- **${\boldsymbol{e\notin T}}$ gets costlier or ${\boldsymbol{e\in T}}$ gets cheaper.** Keep $T$.

**(b) Adding several edges**

**Keep only $\boldsymbol{T}$ and the new edges.** Compute an MST on this smaller graph.

> Each old ${h\notin T}$ is still heaviest on its cycle in ${T+h}$.
>
> The tree paths survive $\implies$ the cycle property allows deleting every such $h$.

> [!NOTE]
>
> **Q1. Update an MST $\boldsymbol{T}$ after changing $\boldsymbol{w(e)}$ for ${\boldsymbol{e=uv}}$.** *(DPV 5.22, Berkeley CS170 Fall 2007 MT2 Q5)*
>
> **Both $\boldsymbol{G}$ and $\boldsymbol{T}$ are given as adjacency lists.**
>
> **(a) A tree edge gets cheaper or a non-tree edge gets costlier.**
>
> **Keep $\boldsymbol{T}$** in either case.
>
> - **Cheaper tree edge**. $T$ saves at least as much as any other tree.
> - **Costlier outside edge**. $T$ costs the same. No other tree gets cheaper.
>
> **(b) A non-tree edge gets cheaper. Update in $\boldsymbol{O(n)}$.**
>
> 1. DFS from $u$ to $v$ in $T$. Find a heaviest path edge $f$.
> 2. If ${w_{\rm new}(e)<w(f)}$, return ${T+e-f}$. Otherwise return $T$.
>
> ![After ac drops from 3 to 0, add ac and remove the heaviest edge bc on the tree path.](assets/g91q-chg-b.svg)
>
> *Cycle property.* Every other non-tree edge $h$ is still heaviest on its cycle in ${T+h}$.
>
> Those cycles avoid $e$. Discard each $h$ and drop a heaviest cycle edge in ${T+e}$.
>
> **(c) A tree edge gets costlier. Its best replacement must touch $\boldsymbol{u}$ or $\boldsymbol{v}$.**
>
> ❌ Test **all** edges across the cut of ${T-uv}$. Here $xy$ touches neither endpoint.
>
> ![The new weight of uv is 6. The replacement xy touches neither u nor v.](assets/new-edge.svg)
>
> **(d) Give an ${\boldsymbol{O(n+m)}}$ update after the cost of tree edge ${\boldsymbol{e=uv}}$ rises.**
>
> 1. DFS from $u$ in ${T-e}$ to mark 1 side of the cut.
> 2. Scan $E$, **including $\boldsymbol{e}$**. Add a lightest crossing edge to ${T-e}$.
>
> *Cut property.* Add the edges of ${T-e}$ in any order. For $f$, use the cut of ${T-f}$.
>
> 1. $f$ was lightest across this cut. Edge $e$ does not cross it, so $f$ still is.
> 2. Only $f$ crosses among tree edges. The cut respects all earlier additions.
>
>    $\implies$ Adding $f$ preserves safety.
> 3. A lightest edge across the cut of ${T-e}$ completes an MST.

> [!NOTE]
>
> **Q2. Add a vertex $\boldsymbol{v}$ and its incident edges to a graph with MST $\boldsymbol{T}$.** *(CLRS 23.2-7, 23.2-8 · (c) DPV 5.10, Stanford online PS1 Q4 · (d) MIT 6.046 PS6, 6-2c)*
>
> **The original simple graph has $\boldsymbol{n}$ vertices. All weights are distinct.**
>
> ![The cheapest edge at v cannot account for the improvement from removing ab.](assets/extra-node.svg)
>
> **(a) Add just the cheapest edge at $\boldsymbol{v}$ to $\boldsymbol{T}$. This gives the new MST.**
>
> ❌ The cheapest edge at $v$ is forced. Others can still replace old edges.
>
> **(b) Kruskal on $\boldsymbol{T}$ and the new edges finds an MST of the enlarged graph.**
>
> ✅ Each old ${e\notin T}$ remains uniquely heaviest on its cycle in ${T+e}$.
>
> $\implies$ Keep only the ${n-1}$ tree edges and at most $n$ new edges.
>
> Kruskal on these ${\le 2n-1}$ edges costs $O(n\log n)$.
>
> **(c) The new MST restricted to any connected subgraph $\boldsymbol{H}$ is an MST of $\boldsymbol{H}$.**
>
> ❌ The restriction may be disconnected. In the diagram, take $H$ on $a,b$.
>
> The MST uses $av,vb$. Neither edge is in $H$, so the restriction omits $ab$.
>
> For each retained edge $f$, restrict its tree cut to $H$.
>
> $f$ remains uniquely lightest $\implies$ every MST of $H$ contains $f$.
>
> Take an MST in each of 2 connected halves of $G$.
>
> **(d) Joining them by a cheapest crossing edge always gives an MST.**
>
> ❌ This optimizes over trees crossing **once**.
>
> Multiple crossings may avoid expensive edges within either part.

## 1.5 MST applications

### 1.5.1 Shortest paths

**(a) MST vs. SPT**

- **MST.** Minimize the **total tree weight**.
- ==**Shortest-path tree (SPT)**==. Minimize **each tree path length from $\boldsymbol{s}$**.

> [!IMPORTANT]
>
> **Example. Add 1 to every edge**
>
> $$
> \begin{aligned}
> w'(T)&=w(T)+(n-1) &&\text{same MSTs},\\
> w'(P)&=w(P)+|E(P)| &&\text{SPT may change}.
> \end{aligned}
> $$

**(b) Edge shared by an MST and an SPT**

**Simple graph, ${\boldsymbol{n\ge2}}$, positive weights** $\implies$ **every MST and SPT share an edge.**

> 1. **Cut $\boldsymbol{\{s\}}$.** Every MST contains a cheapest incident edge $sx$.
> 2. **Positivity.** A detour to $x$ pays $\ge w(sx)$ on its first edge, then more.
>
>    ${\implies sx}$ is the unique shortest path to $x$. Every SPT uses it.

### 1.5.2 Minimum bottleneck

The **bottleneck** of a tree or path is the weight of its heaviest edge.

**(a) MST method**

- **Tree.** Every MST $T$ minimizes the bottleneck among spanning trees.
- **Path.** For any ${s\ne t}$, the path in $T$ minimizes the bottleneck among $s$–$t$ paths.

![Deleting a heaviest tree edge or path edge forces every competitor to cross the cut.](assets/tree-limit.svg)

> *Proof.* Choose $e$ and use the cut of ${T-e}$.
>
> - **Tree.** $e$ heaviest in $T$. Every spanning tree crosses the cut.
> - **Path.** $e$ heaviest on the tree path from $s$ to $t$.
>
>   ${T-e}$ separates ${s,t\implies}$ every $s$–$t$ path crosses the cut.
>
> $T$ is an MST ${\implies e}$ is lightest across the cut. Let a competitor cross at $e'$.
>
> $\implies$ **competitor's bottleneck** ${\ge w(e')\ge w(e)}$.

❌ Every minimum-bottleneck spanning tree minimizes total weight.

**(b) Threshold search**

**Minimum bottleneck** = the first $b$ for which the test returns YES.

1. **Test.** Keep weights $\le b$. Run BFS from $s$.

   - **Tree.** YES $\iff$ all vertices reached.
   - **Path.** YES ${\iff t}$ reached.

2. **Monotonicity.** Increasing $b$ only adds edges. YES stays YES.
3. **Search.** Binary search the sorted weights for the first YES.

**Time.** $O(m\log m)$ to sort, ${O((n+m)\log m)}$ for BFS.

Connected simple graph ${\implies n-1\le m<n^2\implies O(m\log n)}$ total.

> [!NOTE]
>
> **Q1. Let $\boldsymbol{T}$ be an MST with positive edge weights.** *((a,d) DPV 5.9 · (b–c) Stanford online PS1 Q5, CLRS 23-3 · (e–f) variants)*
>
> **A tree's bottleneck is its largest edge weight.**
>
> ![The bridge fixes the bottleneck on the left. On the right a single edge costs less than the 2-edge tree path.](assets/minmax-tree.svg)
>
> **(a) A unique heaviest edge cannot belong to an MST if ${\boldsymbol{m>n-1}}$.**
>
> ❌ ${m>n-1\implies}$ a cycle exists. The heaviest edge need not be on it.
>
> On the left, $cd$ is a bridge. Every spanning tree contains it.
>
> **(b) Every MST minimizes its largest edge weight.**
>
> ✅ A heaviest edge $e$ of $T$ is lightest across the cut of ${T-e}$.
>
> Every spanning tree crosses that cut $\implies$ bottleneck $\ge w(e)$.
>
> **(c) Every minimum-bottleneck tree is an MST.**
>
> ❌ 2 trees can have the same largest weight and different sums.
>
> In the left graph $cd$ fixes the maximum. The triangle decides the sum.
>
> **(d) The tree path in $\boldsymbol{T}$ minimizes total distance.**
>
> ❌ It minimizes the **largest edge**. On the right, $a,b,c$ costs ${2+2>3}$.
>
> **(e) Weights in $\boldsymbol{\{1,\ldots,K\}}$, ${\boldsymbol{K\ge2}}$. Find the bottleneck without sorting.**
>
> 1. **Test.** BFS with weights $\le b$. YES $\iff$ all vertices reached.
> 2. **Monotonicity.** Increasing $b$ only adds edges. YES stays YES.
> 3. **Search.** Binary search $[1,K]$ for the first YES.
>
> **Time.** $O(\log K)$ tests at ${O(n+m)}$ each, ${O((n+m)\log K)}$ total.
>
> **(f) Find a cut maximizing the weight of its lightest crossing edge.**
>
> **Delete a heaviest edge $\boldsymbol{e}$ of the MST $\boldsymbol{T}$.** Return the 2 components in $O(n)$.
>
> - **Achievable**. $e$ is lightest across this cut, or a swap improves $T$.
> - **Upper bound**. Every split cuts some edge of $T$. Its weight is $\le w(e)$.

> [!NOTE]
>
> **Q2. Let $\boldsymbol{P}$ join ${\boldsymbol{s\ne t}}$ in an MST $\boldsymbol{T}$ of a simple graph with positive weights.** *(HW8, DPV 5.8–5.9 · (c) variant with ties)*
>
> ![The 2 components of T minus e separate s and t. Every alternative path crosses between them.](assets/tree-limit.svg)
>
> **(a) $\boldsymbol{P}$ minimizes the largest edge weight among all $\boldsymbol{s\textbf{–}t}$ paths.**
>
> ✅ A heaviest edge $e$ of $P$ is lightest across the cut of ${T-e}$.
>
> Every $s$–$t$ path crosses that cut $\implies$ bottleneck $\ge w(e)$.
>
> **(b) If an $\boldsymbol{s}$–$\boldsymbol{t}$ path uses only weights $\boldsymbol{<r}$, every MST has such a path.**
>
> ✅ The tree path's maximum is at most that path's maximum, hence below $r$.
>
> **(c) With ties, $\boldsymbol{T}$ can be edge-disjoint from an SPT from $\boldsymbol{s}$.**
>
> ❌ **Singleton cut** $\{s\}$. Every MST contains a cheapest incident edge $sx$.
>
> **Positive weights.** Any detour costs more than $w(sx)$, so every SPT uses $sx$.

### 1.5.3 Constrained MSTs

**(a) Required leaves**

All ${u\in U\subsetneq V}$ must be leaves. Let ${R=V\setminus U}$. Vertices in $R$ may be leaves.

**Feasible** ${\iff G[R]}$ is connected and every ${u\in U}$ has a neighbor in $R$.

$$
OPT=\underbrace{w(\mathrm{MST}(G[R]))}_{\text{connect }R}
+\sum_{u\in U}\underbrace{\min_{v\in R:\,uv\in E}w(uv)}_{\text{attach }u}.
$$

**(b) 1 designated vertex per component**

**Goal.** Minimum-cost spanning forest with 1 designated vertex per tree.

**Add a vertex $\boldsymbol{x}$.** Find an MST $T$. Each ${xi\in T}$ designates $i$. Return ${T-x}$.

- **Pay to choose $\boldsymbol{i}$.** Edge $xi$ costs the selection fee.
- **Fixed sites.** Join $x$ only to the sites at equal cost below every original weight.

  The singleton cut of each site forces its edge to $x$.

> In a tree $T$, $x$ has **exactly 1 edge** to each component of ${T-x}$.
>
> 0 edges disconnect it. 2 edges create a cycle through $x$.

> [!NOTE]
>
> **Q1. Find a cheapest spanning tree with all ${\boldsymbol{u\in U\subsetneq V}}$ as leaves.** *(DPV 5.23)*
>
> **$\boldsymbol{G}$ is connected. Additional leaves are allowed.**
>
> In (a), suppose ${U=\{v\}}$ and ${G-v}$ is connected.
>
> **(a) An MST of ${\boldsymbol{G-v}}$ plus a cheapest edge incident to $\boldsymbol{v}$ is optimal.**
>
> ✅ Remove leaf $v$. Any edge at $v$ can reattach it to the remaining tree.
>
> $$
> OPT=\underbrace{w(\mathrm{MST}(G-v))}_{\text{cheapest tree}}+
> \underbrace{\min_{u:\,uv\in E}w(uv)}_{\text{cheapest attachment}}.
> $$
>
> **(b) If an unrestricted MST violates the condition, no feasible tree exists.**
>
> ❌ Feasible ${\iff G-U}$ is connected and each ${u\in U}$ can attach to it.
>
> **(c) For general $\boldsymbol{U}$, give the algorithm and the exact failure conditions.**
>
> ![Removing the required leaves leaves a spanning tree of G minus U. Each attachment has its other end outside U.](assets/required-leaves.svg)
>
> 1. Compute an MST of ${G-U}$. Reject if disconnected.
> 2. Give each ${u\in U}$ a cheapest edge to ${V\setminus U}$. Reject if it has none.
>
> **Time** $O(m\log n)$ for Kruskal and 1 scan.
>
> *Proof.* Deleting the required leaves gives a spanning tree on ${V\setminus U}$.
>
> 2 adjacent leaves would isolate that pair, so each ${u\in U}$ attaches to ${V\setminus U}$.
>
> $\implies$ The tree cost and all attachment costs can be minimized independently.

> [!NOTE]
>
> **Q2. There are $\boldsymbol{n}$ cities and $\boldsymbol{m}$ possible cables. All costs are nonnegative.** *((a) Berkeley CS170 Fall 2013 Final Q3.2 · (b) fixed-site variant)*
>
> **A plant at $\boldsymbol{i}$ costs $\boldsymbol{c_i}$. A cable $\boldsymbol{ij}$ costs $\boldsymbol{w_{ij}}$.**
>
> **(a) Minimize cost subject to each connected component having a plant.**
>
> ![Joining a new vertex x to each plant turns the 2 cable trees into 1 spanning tree.](assets/power-cities.svg)
>
> 1. Keep all cables. Add a vertex $x$ and a plant edge $xi$ of cost $c_i$ per city.
> 2. Find an MST $T$ by Kruskal in ${O((m+n)\log n)}$ time.
> 3. Buy a plant for each selected $xi$ and build the selected cables.
>
> *Proof.* Let $OPT$ be the cost of an optimal plan.
>
> - **Plan to tree.** All cities reach $x$ via plants. Delete cycle edges.
>
>   Costs are nonnegative ${\implies w(T)\le}$ cost after deletions $\le OPT$.
> - **Tree to plan.** Each component of ${T-x}$ has 1 plant ${\implies OPT\le w(T)}$.
>
> **(b) Sites $\boldsymbol{R}$ are fixed. Find a cheapest forest with 1 plant per tree.**
>
> 1. Join $x$ only to $R$, at weight $-1$ per edge.
> 2. Run Kruskal in ${O((m+n)\log n)}$. Reject if disconnected.
> 3. Delete $x$ and its incident edges.
>
> *Cut property.* Each $xr$ is uniquely lightest across $\{r\}$, hence forced.
>
> Each component of ${T-x}$ has 1 site. Every feasible forest extends at cost $-|R|$.

## 1.6 Huffman coding

### 1.6.1 Prefix codes

**(a) Code definitions and decoding**

**Codeword** = path from root to symbol. Left edge = 0, right edge = 1.

**Depth** $d_i$ = bits per occurrence of symbol $i$.

- ==**Prefix-free**== $\iff$ no codeword starts with another $\iff$ all symbols are leaves.
- ==**Uniquely decodable**== $\iff$ each encoded message has exactly 1 parsing.

✅ **Prefix-free** $\implies$ **uniquely decodable**. ❌ Converse.

> At each leaf, output the symbol and restart at the root.

**(b) Full binary trees**

==**Full**== $\iff$ each internal node has **2 children**.

Positive frequencies $\implies$ every optimal binary prefix tree is full.

> Bypass a node with 1 child $\implies$ save 1 bit per occurrence below it.

**(c) Total bits**

$n$ symbols, ${f_i>0}$ copies of symbol $i$. Let $f(v)$ sum frequencies in $v$'s subtree.

Count 1 bit per edge on each occurrence's path from the root.

$$
\underbrace{\sum_{i=1}^n f_i d_i}_{\text{by symbol}}
=\underbrace{\sum_{v\text{ internal}} f(v)}_{\text{by parent}}
=\underbrace{\sum_{v\ne\text{root}} f(v)}_{\text{by child}}.
$$

### 1.6.2 Huffman's algorithm

**(a) Binary merges**

**Goal.** Minimize $\sum_{i=1}^n w_i d_i$ over binary prefix codes for $n$ symbols.

- Count bits ${\implies w_i=f_i}$.
- Each bit of symbol $i$ costs ${c_i>0\implies w_i=f_i c_i}$.

1. Start with $n$ leaves of weights $w_i$.
2. Merge the **2 lightest roots** $a,b$ into a root of weight ${a+b}$. Break ties arbitrarily.
3. Repeat until 1 root remains. Read codewords from the root.

**Cost.** Sum the ${n-1}$ merge weights. Each leaf under a merge gains 1 bit.

**(b) Running time for binary merges**

- **Min-heap.** $O(n)$ build and ${n-1}$ merges at $O(\log n)$ each ${\implies O(n\log n)}$.
- **Sorted input.** 2 queues, 1 for leaves and 1 for merge sums ${\implies O(n)}$.

  Pop the lighter front twice. Sums are nondecreasing, so append at the back.

Writing all codewords adds $\Theta(\sum_{i=1}^n d_i)$, up to $\Theta(n^2)$.

> [!NOTE]
>
> **Q1. Change the weights in binary Huffman. Fix the tie-breaking rule.** *((a–b) CSC 4120 Lec 9.2 · (c) DPV 5.30)*
>
> **(a) Scaling all frequencies by ${\boldsymbol{c>0}}$ preserves the tree.**
>
> ✅ Every subtree weight scales by $c$, preserving order and ties.
>
> **(b) Adding ${\boldsymbol{c>0}}$ to all frequencies preserves code lengths.**
>
> ❌ A subtree with $k$ leaves gains $kc$. Different $k$ can reverse the order.
>
> ![Adding 2 to each weight changes which pair is selected in the second merge.](assets/g92q-tie-f.svg)
>
> **(c) Each bit of symbol $\boldsymbol{i}$ costs ${\boldsymbol{c_i>0}}$. Adapt the algorithm.**
>
> Use weights $f_i c_i$. The quantity to minimize is $\sum_{i=1}^n(f_i c_i)d_i$.

> [!NOTE]
>
> **Q2. Given $\boldsymbol{n}$ sorted positive frequencies, minimize the bit count in $\boldsymbol{O(n)}$.** *(CSC 4120 Lec 9.2 · (d) CLRS Huffman example)*
>
> **(a) Always merge the first 2 weights and put their sum at the front.**
>
> ❌ A new sum can exceed both next weights. Always take the 2 lightest.
>
> **(b) The sums produced by Huffman are nondecreasing.**
>
> ✅ Merge ${a\le b}$. All roots now weigh ${\ge b\implies}$ next sum ${\ge2b\ge a+b}$.
>
> **(c) Use 2 queues.**
>
> 1. Put sorted leaves in queue $A$. Start queue $B$ empty.
> 2. Pop the lighter front twice, ignoring empty queues. Append the sum to $B$.
> 3. Repeat until 1 root remains. Return the sum of the merge weights.
>
> **Time.** Both queues stay sorted ${\implies n-1}$ merges at $O(1)$ each, $O(n)$ total.
>
> **(d) Compare Huffman and fixed length on $\boldsymbol{5,9,12,13,16,45}$.**
>
> ![Huffman merges and root-to-leaf codewords for 100 occurrences.](assets/huffman.svg)
>
> After ${5+9=14}$, take $12,13$ from $A$, then $14$ from $B$ and $16$ from $A$.
>
> $$
> \begin{aligned}
> \text{Huffman}&\quad14+25+30+55+100=224\text{ bits},\\
> \text{fixed length}&\quad100\lceil\log_2 6\rceil=300\text{ bits}.
> \end{aligned}
> $$
>
> Saving ${=1-\frac{224}{300}\approx25.3\%}$ of the fixed-length cost.
>
> **(e) The bit count equals the sum of all node weights.**
>
> ❌ Sum **internal** weights or **nonroot** weights. Including the root adds 100.

### 1.6.3 Optimality

**(a) Exchanging 2 symbols**

**Every optimum** satisfies ${f_x>f_y\implies d_x\le d_y}$.

Equal depths or frequencies $\implies$ swapping $x,y$ leaves the cost unchanged.

> *Exchange argument.* Fix an optimal tree $T$. Assume ${f_x>f_y}$ and ${d_x>d_y}$.
>
> 1. **Find.** $x$ is more frequent but deeper than $y$.
> 2. **Exchange.** Swap $x,y$ to obtain $T'$. Keep the rest.
> 3. **Feasibility.** Both symbols stay at leaves. The code stays prefix-free.
> 4. **Value.** Only 2 terms change.
>
>    $$
>    \begin{aligned}
>    \Delta&=\underbrace{f_x d_y+f_y d_x}_{\text{after}}
>    -\underbrace{(f_x d_x+f_y d_y)}_{\text{before}}\\
>    &=\underbrace{(f_x-f_y)}_{>0}\underbrace{(d_y-d_x)}_{<0}<0.
>    \end{aligned}
>    $$
>
>    Strict improvement $\implies$ contradiction.

**(b) Greedy-choice property**

**Some optimum puts the 2 lightest symbols at deepest sibling leaves.**

> *Exchange argument.* Fix an optimal tree $T$. Let $1,2$ be the 2 lightest symbols.
>
> 1. **Find.** A deepest leaf has a sibling since $T$ is full.
>
>    $\implies$ The sibling is a leaf. A child would be deeper.
>
> 2. **Exchange.** Swap $1,2$ into these positions in turn. Call the result $T'$.
> 3. **Feasibility.** Both symbols stay at leaves. The code stays prefix-free.
> 4. **Value.** The deeper position gets the smaller or equal weight.
>
>    ${\implies \Delta\le0}$ for each swap. Thus $T'$ is also optimal.

**(c) Optimal substructure**

**Contract the 2 lightest siblings of an optimum $\boldsymbol{T}$** $\implies$ **$\boldsymbol{T'}$ is optimal.**

The merged leaf has weight ${f_1+f_2}$ and depth $d$.

![Only the 2 leaves change depth. The new weight is their sum.](assets/g92p-reduce.svg)

> *Replacement argument.* Compare different reduced trees with the pair fixed.
>
> 1. **Feasibility.** Expanding the merged leaf preserves prefix-freeness.
> 2. **Value.** At any depth $d$, expansion adds the same cost.
>
>    $$
>    (f_1+f_2)(d+1)-(f_1+f_2)d=f_1+f_2.
>    $$
>
>    $\implies$ A cheaper reduced tree would give a cheaper original tree.

**Huffman is optimal.**

> *Induction.* Base ${n=1}$ costs 0. For ${n>1}$, fix the 2 lightest siblings.
>
> Induction gives an optimal reduced tree. Expanding the pair gives an optimum.

> [!NOTE]
>
> **Q1. Break Huffman ties arbitrarily. In (a)–(c) use weights $\boldsymbol{2,3,4,5}$.** *(CSC 4120 Lec 9.2, adapted)*
>
> ![Huffman can merge 4 with either 5. The third tree costs the same but separates the 2 smallest weights.](assets/tie-trees.svg)
>
> **(a) All Huffman runs have the same cost.**
>
> ✅ Each choice of 2 lightest roots is safe, including ties.
>
> **(b) Distinct input weights ${\boldsymbol{\implies}}$ the same lengths in every run.**
>
> ❌ Distinct **leaves** can still give tied **roots** after a merge.
>
> Here ${2+3=5}$ ties a leaf. Either 5 can pair with 4.
>
> **(c) Every optimal tree can be obtained by breaking Huffman ties.**
>
> ❌ Huffman pairs 2 and 3 first. The third tree is optimal and separates them.
>
> **(d) On $\boldsymbol{5,2,2,2,2}$, is the most even recursive weight split optimal?**
>
> ❌ The balanced split adds a bit to the heaviest symbol. It costs ${30>29}$.
>
> ![The near-balanced root split costs 30 bits. Huffman leaves the most frequent symbol at depth 1 and costs 29.](assets/g92q-oth-e.svg)

### 1.6.4 Recognizing a tree

**(a) Testing a given tree with fixed weights**

- **Huffman output** $\iff$ we can reduce the tree to 1 root by legal merges.

  Legal $\iff$ siblings in the given tree **and** 2 lightest among all current roots.
- **Optimal** ${\iff\sum_i w_i d_i}$ equals the sum of Huffman's merge weights.

✅ Huffman output $\implies$ optimal. ❌ Converse.

**(b) Testing a given tree with free weights**

**Huffman output for some positive weights ${\boldsymbol{\iff}}$ full binary tree.**

> Every merge joins 2 children. Conversely, use weights $2^{-d_i}$.
>
> Deepest siblings are minima. Merging gives the parent weight $2^{-(d_i-1)}$.

> [!NOTE]
>
> **Q1. Test which codes binary Huffman can produce.** *(DPV 5.15, 5.28, adapted · (d) fixed frequencies)*
>
> For (a)–(c), allow any positive frequencies.
>
> ![The first tree has a prefix conflict. The second has a 1-child node. In the full tree the 4 weights fix which siblings may be merged.](assets/code-shapes.svg)
>
> **(a) Uniquely decodable ${\boldsymbol{\implies}}$ Huffman output.**
>
> ❌ Huffman output $\implies$ prefix-free.
>
> For $\{0,01\}$, each 1 must pair with the preceding 0.
>
> $\implies$ The code is uniquely decodable, yet $0$ is a prefix of $01$.
>
> **(b) Prefix-free ${\boldsymbol{\implies}}$ Huffman output.**
>
> ❌ Every binary merge has 2 children. The tree must also be **full**.
>
> **(c) Prefix-free and full ${\boldsymbol{\implies}}$ Huffman output.**
>
> ✅ Assign weight $2^{-d}$ at depth $d$. Merge deepest siblings first.
>
> ${2^{-d}+2^{-d}=2^{-(d-1)}\implies}$ repeat with the same rule at the parent.
>
> **(d) With fixed frequencies, when can Huffman produce the right tree?**
>
> Each required pair must consist of 2 lightest remaining roots.
>
> $$
> \begin{aligned}
> \text{Merge }3,4&\iff\max(f_3,f_4)\le\min(f_1,f_2),\\
> \text{Then }2,(3,4)&\iff\max(f_2,f_3+f_4)\le f_1.
> \end{aligned}
> $$

### 1.6.5 1-bit codewords

Binary Huffman on ${n\ge3}$ symbols with ${f_i>0}$. Let ${p_i=\frac{f_i}{\sum_{j=1}^n f_j}}$.

${d_x=1\iff}$ the first merge involving $x$ is the last merge.

![Probability thresholds for a 1-bit codeword.](assets/one-bit-ranges.svg)

**(a) A specified symbol**

✅ ${d_x=1\implies p_x\ge\frac13}$.  At 3 roots, $x$ must be a largest root.

✅ ${p_x\ge\frac12\implies d_x=1}$.  All other roots together weigh $\le p_x$.

> With at least 2 other roots, each weighs strictly less than $x$. Merge 2 others.

**(b) At least 1 symbol**

✅ ${p_x>\frac25\implies}$ **some symbol** has a 1-bit codeword. It need not be $x$.

> *Proof.* If $x$ merges last, done. Otherwise let its first partner be $y$.
>
> 1. **Only 1 other root $\boldsymbol{z}$ remains.** Every unchosen root weighs at least $p_x$.
>
>    2 such roots would give total weight ${\ge3p_x>1}$.
> 2. **$\boldsymbol{z}$ must be a leaf.** ${p_z\ge p_x>\frac25\implies p_y=1-p_x-p_z<\frac15}$.
>
>    Suppose $a,b$ merged earlier to form $z$. Then $y$ or a part of $y$ was available.
>
>    $$
>    \begin{aligned}
>    a,b\text{ were the 2 lightest}&\implies p_a,p_b\le p_y\\
>    &\implies p_z\le2p_y<\tfrac25,
>    \end{aligned}
>    $$
>
>    contradicting ${p_z>\frac25}$. Thus leaf $z$ survives to the last merge.

> [!NOTE]
>
> **Q1. Binary Huffman, ${\boldsymbol{n\ge3}}$, all ${\boldsymbol{p_i>0}}$. Let $\boldsymbol{d_i}$ be the codeword length.** *(Stanford online PS2 Q5, DPV 5.16 and variants)*
>
> ${d_x=1\iff x}$ waits until the last merge.
>
> ![The first 3 survives the first merge. Only 1 of the tied 3s survives in the middle tree. The last tree shows x merging with y.](assets/one-bit.svg)
>
> In the first 2 trees, a leaf of weight 3 has ${\frac25<\frac37<\frac12}$.
>
> **(a) ${\boldsymbol{p_x\ge\frac12\implies d_x=1}}$.**
>
> ✅ With $\ge2$ other roots, each weighs ${<1-p_x\le p_x}$. Merge 2 others.
>
> **(b) ${\boldsymbol{d_x=1\implies p_x\ge\frac12}}$.**
>
> ❌ In $2,2,3$, the 3 waits for the last merge even though ${p_x<\frac12}$.
>
> **(c) ${\boldsymbol{d_x=1\implies p_x\ge\frac13}}$.**
>
> ✅ At 3 roots, $x$ must be a largest root ${\implies 3p_x\ge1}$.
>
> **(d) ${\boldsymbol{p_x>\frac25\implies d_x=1}}$.**
>
> ❌ Weights $1,3,3$. Both heavier symbols have ${p_i>\frac25}$. Only 1 gets a 1-bit code.
>
> **(e) ${\boldsymbol{p_x>\frac25\implies\min_{1\le i\le n} d_i=1}}$.**
>
> ✅ Either $x$ or another leaf of weight at least $p_x$ survives to the last merge.
>
> **(f) ${\boldsymbol{p_x=\frac25\implies\min_{1\le i\le n} d_i=1}}$.**
>
> ❌ Equality allows ties. On $1,1,1,2$, merge ${1+1}$, then ${1+2}$. All lengths are 2.

### 1.6.6 Codeword lengths

Each merge adds 1 bit below it. For ${n\ge2}$, ${1\le d_i\le n-1}$.

**(a) Longest possible codeword**

**Consecutive powers ${\boldsymbol{f_i=2^{i-1}}}$ give the maximum depth ${\boldsymbol{n-1}}$.**

$$
(d_1,\ldots,d_n)=(n-1,n-1,n-2,\ldots,1).
$$

> ${\sum_{j=1}^{i}2^{j-1}=2^i-1<2^i\implies}$ the running sum pairs with the next leaf.
>
> $\implies$ The first 2 leaves participate in all ${n-1}$ merges.

**(b) Equal lengths**

$$
n=2^k,\quad f_{\max}<2f_{\min}\implies \forall i,\ d_i=k.
$$

> 1. ${2f_{\min}>f_{\max}\implies}$ all original leaves pair before any sum is used.
> 2. Pair sums satisfy the same condition, ${f'_{\max}\le2f_{\max}<4f_{\min}\le2f'_{\min}}$.
> 3. Each round halves the root count ${\implies k}$ rounds, 1 bit per round.

> [!NOTE]
>
> **Q1. Huffman builds a tree on ${\boldsymbol{n\ge2}}$ symbols with positive weights.** *(DPV 5.17, CLRS 16.3-8 and variants)*
>
> **(a) What lengths can $\boldsymbol{1,2,4,\ldots,2^{n-1}}$ force?**
>
> The running sum ${2^i-1<2^i}$ pairs with the next leaf.
>
> ${\implies (d_1,\ldots,d_n)=(n-1,n-1,n-2,\ldots,1)}$.
>
> **(b) Building the tree and writing out all codewords both take $\boldsymbol{O(n\log n)}$.**
>
> ❌ Building the tree takes $O(n\log n)$. Writing takes $\Theta(\sum_{i=1}^n d_i)$.
>
> For the chain, ${\sum_{i=1}^n d_i=(n-1)+\sum_{j=1}^{n-1}j=\Theta(n^2)}$.
>
> **(c) If ${\boldsymbol{n=2^k}}$ and ${\boldsymbol{f_{\max}\le2f_{\min}}}$, every run gives $\boldsymbol{k}$ bits per symbol.**
>
> ❌ The guarantee needs **strict** ${f_{\max}<2f_{\min}}$.
>
> At equality, a pair sum can tie a leaf and merge again before all leaves pair.
>
> **(d) A fixed-length code can cost fewer bits in total than Huffman.**
>
> ❌ Huffman minimizes cost over all prefix codes, including fixed-length codes.

### 1.6.7 Entropy bounds

**(a) Entropy**

For $n$ symbols, let ${J=\{i:p_i>0\}}$. ==**Entropy**== is the **mean information** in bits.

$$
\underbrace{0}_{\text{certain outcome}}
\le H(p)\,=\sum_{i\in J} p_i\log_2\frac1{p_i}
\le\underbrace{\log_2 n}_{\text{uniform}}.
$$

> *Jensen's inequality.* Let ${a_i>0}$ for ${i\in J}$.
>
> $$
> \begin{aligned}
> \sum_{i\in J} p_i\log_2 a_i&\le\log_2\sum_{i\in J} p_i a_i,\\
> a_i=\frac1{p_i}\implies H(p)&\le\log_2|J|\le\log_2 n.
> \end{aligned}
> $$
>
> Equality in Jensen $\iff$ all $a_i$ on $J$ are equal.

${H(p)=\log_2 n\iff |J|=n}$ and all ${p_i=\frac1n}$.

**(b) Mean code length**

**Shannon's lower bound.** A binary prefix code averages ${L=\sum_{i\in J} p_i d_i}$ bits.

$$
H(p)\le L,\qquad
H(p)\le L_{\rm Huffman}\le\underbrace{\lceil\log_2 n\rceil}_{\text{fixed-length code}}.
$$

**Equality** ${L=H(p)\iff\forall i\in J,\ p_i=2^{-d_i}}$.

> *Lower bound.* Root mass $1$. Each child gets $\frac12$ of its parent's mass.
>
> 1. Leaves have disjoint shares ${\implies \sum_{i\in J}2^{-d_i}\le1}$.
>
> 2. Jensen's inequality for the concave logarithm gives
>
>    $$
>    \begin{aligned}
>    H(p)-L&=\sum_{i\in J} p_i\log_2\frac{2^{-d_i}}{p_i}\\
>    &\le\log_2\sum_{i\in J} 2^{-d_i}\le0.
>    \end{aligned}
>    $$
>
> 3. Equality requires constant ratios ${2^{-d_i}/p_i=c}$ and total leaf mass 1.
>
>    ${\implies 1=\sum_{i\in J}2^{-d_i}=c\sum_{i\in J}p_i=c}$.

❌ ${\forall i\in J,\ d_i\ge\log_2\frac1{p_i}}$. The lower bound is on the mean.

**(c) Powers of $\boldsymbol{\frac12}$**

**Huffman with ${\boldsymbol{p_i=2^{-k_i}}}$**, $k_i$ nonnegative integers.

$$
\underbrace{d_i=k_i}_{\text{bits per occurrence}}
\qquad\implies\qquad
\underbrace{\sum_i mp_i d_i=mH(p)}_{\text{bits for }m\text{ symbols}}.
$$

> \[ \begin{aligned} \sum_j2^{-k_j}&=1\\ r+\sum_{k_j<K}2^{K-k_j}&=2^K. \end{aligned} \]
>
> With at least 2 roots, the current minimum is $2^{-K}$ for some ${K\ge1}$.
>
> Multiply all weights by $2^K$. The sum is even. Only minima give odd terms.
>
> $\implies$ At least 2 minima. Each merge doubles the selected weight.
>
> ${\implies 2^{-k_i}\cdot 2^{d_i}=1\iff d_i=k_i}$.

**(d) Independent blocks**

**1 symbol per codeword**, at least 2 symbols $\implies$ at least 1 bit each.

**Blocks of $\boldsymbol{b}$ independent draws** from $p$ can use less than 1 bit per symbol.

$$
H_{\rm block}=bH(p),\qquad \frac{L_{\rm block}}b\ge H(p).
$$

> $$
> \begin{aligned}
> P(i_1,\ldots,i_b)&=\prod_{j=1}^b p_{i_j},\\
> \log_2\frac1P&=\sum_{j=1}^b\log_2\frac1{p_{i_j}},\\
> \implies H_{\rm block}&=bH(p)\quad\text{by taking the mean},\\
> \implies \frac{L_{\rm block}}{b}&\ge H(p)\quad\text{by Shannon's bound}.
> \end{aligned}
> $$

> [!NOTE]
>
> **Q1. Binary Huffman on $\boldsymbol{n}$ symbols. Symbol $\boldsymbol{i}$ occurs ${\boldsymbol{mp_i>0}}$ times and uses $\boldsymbol{d_i}$ bits.** *((a–b) HW8, DPV 5.14, 5.19 · (c) variant)*
>
> **(a) Count the bits for ${\boldsymbol{m=10^6}}$ and ${\boldsymbol{p=(\frac12,\frac14,\frac18,\frac1{16},\frac1{16})}}$.**
>
> Scale by 16. The weights $8,4,2,1,1$ give merge sums $2,4,8,16$.
>
> ![Each sum ties the next untouched weight. The code lengths are 1, 2, 3, 4 and 4.](assets/dyadic.svg)
>
> $$
> 10^6\cdot\frac{2+4+8+16}{16}=1{,}875{,}000\text{ bits}.
> $$
>
> **(b) For ${\boldsymbol{p_i=2^{-k_i}}}$ with integer $\boldsymbol{k_i}$, prove the file uses $\boldsymbol{mH(p)}$ bits.**
>
> 1. **Pairing.** Let $r$ roots share the minimum ${2^{-K}<1}$. Scale every weight by $2^K$.
>
>    $$
>    \begin{aligned}
>    &\underbrace{2^K}_{\text{even}}=r+\underbrace{\sum_{k_j<K}2^{K-k_j}}_{\text{even}}\\
>    \implies\ &r\text{ even},\quad r\ge2\\
>    \implies\ &2^{-K}+2^{-K}=2^{-(K-1)}.
>    \end{aligned}
>    $$
>
> 2. **Length.** The weights remain powers of $\frac12$. Each merge doubles a weight.
>
>    $$
>    \begin{aligned}
>    p_i\,2^{d_i}=1 &\implies d_i=\log_2\frac1{p_i}\\
>    &\implies\sum_i mp_i d_i=mH(p).
>    \end{aligned}
>    $$
>
> **(c) For general $\boldsymbol{p}$, must every ${\boldsymbol{d_i\ge\log_2\frac1{p_i}}}$?**
>
> ❌ Only on **average**. Counts $3,1$ give the rare symbol ${1<\log_2 4}$ bits.

> [!NOTE]
>
> **Q2. Independent draws, ${\boldsymbol{p(A)=0.9}}$, ${\boldsymbol{p(B)=0.1}}$, ${\boldsymbol{H(p)\approx0.469}}$.** *(Lec 9.2, entropy example and extensions)*
>
> **(a) Huffman on single symbols attains $\boldsymbol{0.469}$ bits per symbol.**
>
> ❌ 2 leaves require 1 bit each. Entropy gives a lower bound.
>
> **(b) Use blocks to get below 1 bit per symbol.**
>
> Pair probabilities for $AA,AB,BA,BB$ are $0.81,0.09,0.09,0.01$.
>
> $$
> \begin{aligned}
> L_{\rm pair}&=\underbrace{0.10}_{0.01+0.09}+\underbrace{0.19}_{0.09+0.10}
> +\underbrace{1}_{0.19+0.81}=1.29,\\
> L_{\rm symbol}&=\frac{1.29}{2}=0.645.
> \end{aligned}
> $$
>
> **(c) Long enough blocks beat $\boldsymbol{H(p)}$ bits per symbol.**
>
> ❌ Independence gives ${H_{\rm block}=bH(p)}$.
>
> ${\implies \frac{L_{\rm block}}{b}\ge \frac{H_{\rm block}}{b}=H(p)}$ by Shannon's bound.

### 1.6.8 Ternary codes

Merge the **3 lightest roots**. A full ternary tree has an odd leaf count.

> $I$ internal nodes ${\implies 3I=I+n-1}$ edges ${\implies n=2I+1}$.

- **Odd $\boldsymbol{n}$.** Merge triples throughout.
- **Even $\boldsymbol{n}$.** Add 1 dummy of weight 0 $\iff$ merge a pair first, then triples.

> [!NOTE]
>
> **Q1. Ternary code, even $\boldsymbol{n}$, all frequencies positive.** *(DPV 5.29, CLRS 16.3-7)*
>
> **(a) Merge triples first and the last pair at the root.**
>
> ❌ Merge the **pair first**. A missing child at the root wastes a short codeword.
>
> ![For 4 equal weights, putting the 2 real children at the bottom saves a digit.](assets/ternary.svg)
>
> **(b) Give an optimal merge rule.**
>
> 1. Add a dummy of weight 0. Merge the 3 lightest roots each time.
> 2. Drop the dummy. The first merge used the 2 lightest real leaves.
>
> Heap time $O(n\log n)$.
>
> **(c) Justify adding 1 leaf.**
>
> 1. In an optimal tree, fill each missing child slot with a dummy leaf of weight 0.
>
>    $$
>    \begin{aligned}
>    &n+z=1+2\cdot\#\text{internal nodes}\\
>    \implies\ &z\text{ odd since }n\text{ is even}.
>    \end{aligned}
>    $$
>
> 2. In a full tree, swap the 3 lightest leaves into deepest sibling slots.
>
>    $\implies$ No cost increase. Contracting them saves exactly their sum.
>
>    $\implies$ An optimal reduced tree expands to an optimum.
>
> 3. Each merge ${0+0+0=0}$ removes 2 dummy leaves at no cost.
>
>    $z$ odd $\implies$ exactly **1 dummy leaf** remains before the first real merge.

## 1.7 Greedy set cover

**Goal.** Cover ${B=\bigcup_{i=1}^r S_i}$ with the fewest sets. Write ${n=|B|\ge2}$.

**Rule.** Pick the set covering the most **uncovered** elements. Repeat to cover $B$.

$k_g$ = greedy count, $k^*$ = optimal count, $n_t$ = uncovered count after $t$ picks.

**(a) Gain per pick**

**Gain ${\boldsymbol{g=n_t-n_{t+1}\ge\lceil n_t/k^*\rceil}}$.** Equivalently, ${gk^*\ge n_t}$.

> $U_t$ = uncovered elements. The $k^*$ sets in an optimal cover $C^*$ still cover $U_t$.
>
> ![Every uncovered element belongs to at least 1 optimal set.](assets/cover-avg.svg)
>
> $$
> \begin{aligned}
> &\sum_{S\in C^*}|S\cap U_t|\ge n_t\\
> \implies\ &\underbrace{n_t-n_{t+1}}_{\text{maximum gain}}
>    \ge\underbrace{\frac{1}{k^*}\sum_{S\in C^*}|S\cap U_t|}_{\text{average gain in }C^*}
>    \ge\frac{n_t}{k^*}.
> \end{aligned}
> $$

$$
\begin{aligned}
k^*\text{ given}&\implies n_{t+1}\le n_t-\left\lceil\frac{n_t}{k^*}\right\rceil,\\
g>0\text{ observed}&\implies k^*\ge\left\lceil\frac{n_t}g\right\rceil.
\end{aligned}
$$

**(b) Approximation guarantee**

**Greedy uses at most $\boldsymbol{\lceil k^*\ln n\rceil}$ sets** $\implies$ **${\boldsymbol{(1+\ln n)}}$-approximation.**

> 1. **After ${\boldsymbol{t\ge1}}$ picks.** Each pick covers at least $1/k^*$ of what remains.
>
>    $$
>    \begin{aligned}
>    &n_{t+1}\le n_t(1-\tfrac1{k^*})\\
>    \implies\ &n_t\le n(1-\tfrac1{k^*})^t\quad(n_0=n)\\
>    \implies\ &n_t<ne^{-t/k^*}\quad(1-x<e^{-x},\ x>0).
>    \end{aligned}
>    $$
>
> 2. **Number of picks.** Stop once the integer $n_t$ is below 1.
>
>    $$
>    \begin{aligned}
>    &ne^{-t/k^*}\le1\iff t\ge k^*\ln n\\
>    &t=\lceil k^*\ln n\rceil\implies 0\le n_t<1\\
>    \implies\ &n_t=0\implies k_g\le\lceil k^*\ln n\rceil\\
>    \implies\ &k_g/k^*\le\ln n+1/k^*\le\ln n+1.
>    \end{aligned}
>    $$

❌ **Always optimal.** Some instances have ${k^*=2}$ and ${k_g=\log_2 n}$.

**(c) Certifying the optimum**

- $k$ sets cover ${B\implies k^*\le k}$.
- $k$ elements, no set containing 2 of them ${\implies k^*\ge k}$.

**(d) Running time**

**$\boldsymbol{O(k_g\sum_{i=1}^r|S_i|)}$** for 1 scan per pick over nonempty sets.

Each pick uses a new set and covers a new element ${\implies k_g\le\min(n,r)}$.

> [!NOTE]
>
> **Q1. Minimize schools. A school serves its town and its neighbors.** *(Lec 9.2, school placement)*
>
> ![The uncovered towns after taking a are marked in red. The 3 schools on the right reach all towns.](assets/school-plan.svg)
>
> **(a) Every cover needs at least 3 schools.**
>
> ✅ No site can serve 2 of $c,f,j$.
>
> $$
> c\mapsto\{b,c,d\},\quad f\mapsto\{e,f,g\},\quad j\mapsto\{h,i,j,k\}.
> $$
>
> **(b) Give a matching upper bound.**
>
> Choose $b,e,i$. These schools cover all towns.
>
> ${\implies 3\le k^*\le3}$.
>
> **(c) Greedy's first choice belongs to some minimum cover.**
>
> ❌ Greedy takes $a$ (7 towns), missing $c,f,g,j$.
>
> ${\implies c,f,j}$ require 3 **more** schools, so any cover using $a$ costs at least 4.

> [!NOTE]
>
> **Q2. Greedy set cover on $\boldsymbol{n}$ elements. An optimum uses $\boldsymbol{k^*}$ sets.** *((a–b) Lec 9.2 · (c) Berkeley CS170 Fall 2019 MT2 Q5(ii))*
>
> After $t$ picks, $n_t$ elements remain. Greedy maximizes the **new** coverage.
>
> **(a) Covering $\boldsymbol{\ge\frac{n_t}{k^*}}$ new elements requires knowing $\boldsymbol{k^*}$.**
>
> ❌ Greedy compares gains. Only the **proof** uses $k^*$.
>
> **(b) Sorting by original set size also gives an $\boldsymbol{O(\log n)}$ approximation.**
>
> ❌ Original size ignores overlap. Take disjoint $C,D$ of size ${m\ge2}$.
>
> Offer $D$ and all $m$ sets ${C\cup\{d\}}$ with ${d\in D}$.
>
> - Size order takes all $m$ larger sets, 1 per $d$.
> - An optimum takes $D$ and any larger set.
>
> $\implies$ Ratio ${=\frac m2=\frac n4}$.
>
> **(c) Of 1,000 elements, the first pick covers 200. Find the least possible $\boldsymbol{k^*}$.**
>
> **Update it if the next pick has size 100 but adds only 10.**
>
> **Gain bound.** ${gk^*\ge n_t}$. Use new coverage $g$, ignoring overlap.
>
> 1. **First pick.** ${k^*\ge1000/200=5}$. Attained by 5 disjoint sets of 200.
> 2. **Second pick.** ${k^*\ge800/10=80}$.
>
>    Split the 800 remaining elements into 80 groups of 10.
>
>    Pad each group with 90 of the first 200. Use each of those 200 at least once.
>
>    $\implies$ 80 sets cover all elements, each with gain 10 after the first pick.

> [!NOTE]
>
> **Q3. Choose among blue rows and outlined groups. Ties are arbitrary.** *((a) Berkeley CS170 Fall 2018 MT2 Q3c · (b–c) variants · (d) DPV 5.33)*
>
> ![3 rows with 1 full and 1 partial column. 2 rows split across blocks of size 4, 2 and 2.](assets/set-choices.svg)
>
> **(a) Left graph. ${\boldsymbol{k^*=3}}$ and ${\boldsymbol{k_g\le5}}$.**
>
> ✅ The 3 rows cover all 9 elements. Each set covers at most 3.
>
> ${\implies k^*=3}$. Each greedy pick removes at least $\lceil \frac{n_t}3\rceil$.
>
> $$
> 9\xrightarrow{\{1,4,7\}}6\xrightarrow{R_1}4
> \xrightarrow{\{5,8\}}2\xrightarrow{R_2}1\xrightarrow{R_3}0 .
> $$
>
> Repeatedly subtracting $\lceil \frac{n_t}3\rceil$ gives the worst case. The labels attain it.
>
> **(b) ${\boldsymbol{k_g=2\implies k^*=2}}$.**
>
> ✅ ${k^*\le k_g}$. If ${k^*=1}$, greedy would cover everything on the first pick.
>
> **(c) ${\boldsymbol{k^*=2\implies k_g=2}}$.**
>
> ❌ A greedy pick can split both optimal sets and leave 2 more picks.
>
> **(d) Extend this example to ${\boldsymbol{n=2^j}}$, ${\boldsymbol{j\ge2}}$, with $\boldsymbol{\log_2 n}$ greedy picks.**
>
> 1. Split $n$ elements into 2 equal rows.
> 2. With ${r>1}$ left per row, take $\frac r2$ from each row as 1 block. Repeat until ${r=1}$.
> 3. Put the last pair in a single block.
>
> With $r$ elements left per row, the next block covers ${\frac r2+\frac r2=r}$.
>
> $\implies$ Greedy may take the block on each tie, then the final pair.
>
> $$
> \begin{aligned}
> \text{Block sizes}&\quad 2^{j-1},2^{j-2},\ldots,2,2,\\
> \frac{k_g}{k^*}&=\frac{j}2=\tfrac12\log_2 n.
> \end{aligned}
> $$

# 2. Dynamic programming

## 2.1 State design

### 2.1.1 States and decisions

**(a) From a decision to a recurrence**

==**Dynamic programming (DP)**==. Solve each distinct subproblem once.

**State test.** Same indices $\implies$ same feasible continuations and future costs.

If the last vertex or remaining budget changes the next move, keep it in the state.

1. **State.** Define the quantity at each index. Give the base cases.
2. **Recurrence.** Try each legal move or split. Combine the smaller answers.
3. **Order.** Give the fill direction. **Answer.** Name the cell or the range to optimize.
4. **Time.** Count states and the work per state.

> [!IMPORTANT]
>
> **Example. Choosing the state indices**
>
> ![The left column uses a prefix length, endpoint or next activity. The right uses 2 interval endpoints or 2 prefix lengths.](assets/sequence-states.svg)
>
> - **1 index.** A prefix length, endpoint or suffix start determines the rest.
> - **2 indices.** Both interval endpoints or both prefix lengths can vary.
>
> **Activity $\boldsymbol{B}$.** $C,D$ overlap ${B\implies}$ next free activity $E$ has index 5.
>
> **Longest common subsequence (LCS).** Match the final B's ${\implies 1+DP[4,5]}$.

**(b) Optimal substructure**

**Some optimum combines optimal solutions of its subproblems.**

> *Replacement argument.* In an optimum, fix the decision and optimize 1 part.
>
> 1. **Feasibility.** The replacement must fit with every unchanged part.
> 2. **Value.** Minimize cost. Replace $c$ by ${c'\le c}$. The rest costs $b$.
>
>    $$
>    \begin{aligned}
>    \text{Sum}\quad &c'+b\le c+b,\\
>    \text{Bottleneck}\quad &\max(c',b)\le\max(c,b).
>    \end{aligned}
>    $$
>
>    $\implies$ The new solution is also optimal. Repeat for every part.

**DP** compares all feasible decisions. **Greedy** proves 1 choice suffices.

> [!IMPORTANT]
>
> **Example. Longest simple paths**
>
> In a star with center $z$ and leaves $s,u,t$, each pair has a unique simple path.
>
> ❌ Join the longest $s$–$u$ and $u$–$t$ paths to get a longest $s$–$t$ path.
>
> Both use ${z\implies s,z,u,z,t}$ repeats $z$ and violates feasibility.

### 2.1.2 Fill order and cost

**(a) Fill order**

**Valid fill order exists ${\boldsymbol{\iff}}$ dependency graph is acyclic** (a DAG).

- **Dependency.** ${v\to u}$ means $v$ reads $u$. Fill in **reverse topological order**.
- **Causality.** ${u\to v}$ means $u$ supplies $v$. Fill in **topological order**.

Both put the input $u$ before the cell $v$ that reads it.

**(b) Memoization and bottom-up DP**

- **Memoization.** Start at the goal. Compute each needed state once and cache it.
- **Bottom-up.** Start at the base cases. Fill the table in dependency order.

**(c) Cycles**

❌ Memoization alone handles cycles with positive edge weights.

> ${DP[u]\to DP[v]\to DP[u]}$ reads $DP[u]$ before it is cached.

- Allow at most $k$ edges ${\implies k}$ decreases at every call.
- Track the visited set ${S\implies n-|S|}$ decreases at every call.

**(d) Time and space**

**Time.** Let $R$ be the states reached and $t(v)$ the work at $v$ excluding recursive calls.

$$
T=\sum_{v\in R}t(v)\le |R|\max_{v\in R}t(v).
$$

**Space.** Keep an entry until its last use. For traceback, save the chosen decision.

**(e) Constant-time transitions**

- **Running maximum.** ${M_j=\max_{0\le i<j}a_i}$. Only $a_j$ is new.

  ${M_{j+1}=\max\{M_j,a_j\}}$.
- **Prefix sums.** ${S_0=0}$, ${S_j=\sum_{i=1}^j a_i}$. Cancel the common prefix.

  ${\sum_{i=l}^r a_i=S_r-S_{l-1}}$.

**(f) Polynomial versus pseudo-polynomial time**

❌ DP always runs in polynomial time. A visited set can take $2^n$ values.

**Pseudo-polynomial.** ${K+1}$ columns for a budget of ${\Theta(\log(K+1))}$ bits.

${\implies O(nK)}$ can be exponential in the input length.

> [!NOTE]
>
> **Q1. ${\boldsymbol{F_1=F_2=1}}$ and ${\boldsymbol{F_i=F_{i-1}+F_{i-2}}}$. Count arithmetic operations.** *(Pre-lecture, MIT 6.006, Berkeley CS170)*
>
> ![The call tree recomputes the orange subtrees. With a cache their roots become lookups.](assets/g10-fib-trees.svg)
>
> **(a) $\boldsymbol{n}$ distinct arguments ${\boldsymbol{\implies O(n)}}$ time for naive recursion.**
>
> ❌ Without memoization, repeated calls recompute the same state.
>
> Each leaf returns 1 ${\implies F_n}$ leaves in a full binary recursion tree.
>
> $$
> \underbrace{F_n}_{\text{leaves}}+\underbrace{(F_n-1)}_{\text{additions}}
> =2F_n-1\text{ calls}.
> $$
>
> ${\implies \Theta(\varphi^n)}$ time, ${\varphi=\frac{1+\sqrt5}2}$.
>
> **(b) The dependency graph must be a tree.**
>
> ❌ Shared subproblems give a DAG. $F_3$ and $F_4$ both read $F_2$.
>
> ![Each arrow points to a needed value. The 2 red arrows enter the same subproblem.](assets/g10q-dag-a.svg)
>
> **(c) Bottom-up is asymptotically faster than memoization here.**
>
> ❌ Both take $\Theta(n)$ time, computing each $F_i$ once.
>
> Bottom-up keeps 2 values. Memoization caches $\Theta(n)$ values.
>
> **(d) Memoization always visits the whole table.**
>
> ❌ Only states reachable from the requested state are evaluated.
>
> **(e) Every minimization DP is a shortest path on its dependency graph.**
>
> ❌ A path takes 1 successor. A matrix split needs **both** subproducts.

### 2.1.3 Extra state variables

**(a) Constraints that require extra indices**

**Keep exactly what the next decision needs.**

- **Budget.** Same endpoint, different moves left $\implies$ store both.
- **Adjacency.** A selected vertex rules out selecting any neighbor.

  On a grid, store the occupied rows in the last column.

  On a tree, store whether the subtree root was selected.
- **Visited vertices.** Distinct visited sets forbid different next moves.

  Store the set and endpoint. Its size alone loses the identities.

**(b) Multiple values per state**

- **Signed products.** A negative factor reverses order $\implies$ keep min and max.
- **Second-shortest distance in a DAG.** Keep the 2 smallest distinct distances.

> [!NOTE]
>
> **Q1. Prices $\boldsymbol{p_i}$ on days ${\boldsymbol{0,\ldots,n-1}}$. Maximize profit from at most $\boldsymbol{k}$ trades.** *(DP problems, Stock Trading)*
>
> **Hold at most 1 share. A trade is a buy followed by a sale.**
>
> **(a) Give a DP in $\boldsymbol{O(kn^2)}$.**
>
> 1. **State.** $DP[t,i]$ = best profit through day $i$ with $\le t$ trades and no share.
>
>    ${DP[0,i]=DP[t,0]=0}$.
> 2. **Recurrence.** Skip today or use 1 trade to sell a share bought on ${j<i}$.
>
>    $$
>    DP[t,i]=\max\begin{cases}
>    DP[t,i-1],\\
>    p_i+\displaystyle\max_{0\le j<i}\{DP[t-1,j]-p_j\}.
>    \end{cases}
>    $$
>
>    A sale and repurchase at the same price on $j$ cancel at no loss.
> 3. **Order.** Increase $t$, then $i$. **Answer.** ${DP[k,n-1]}$.
> 4. **Time.** $kn$ entries, $O(n)$ buy dates each ${\implies O(kn^2)}$.
>
> **(b) Reduce the time to $\boldsymbol{O(kn)}$.**
>
> **Running maximum.** Fix the trade limit $t$. Day ${i+1}$ adds only buy date $i$.
>
> $$
> \begin{aligned}
> B_i&=\max_{0\le j<i}\{DP[t-1,j]-p_j\},\quad B_1=-p_0,\\
> DP[t,i]&=\max\{DP[t,i-1],p_i+B_i\},\\
> B_{i+1}&=\max\{B_i,DP[t-1,i]-p_i\}.
> \end{aligned}
> $$
>
> **Order.** Sell using $B_i$, then update $B_{i+1}$. $O(1)$ per cell, $O(kn)$ total.
>
> **Second trade.** For a sale on day 3, compare ${DP[1,j]-p_j}$ for ${j=0,1,2}$.
>
> ![With 1 earlier sale available, subtract the day's price from row 1. Day 3 joins the maximum only when computing the best buy for day 4.](assets/best-buy.svg)
>
> Day 2 gives ${(22-10)-5=7}$. Neither $-5$ nor $5$ improves it.
>
> Day 5 maximizes both $p_i$ and $B_i$ $\implies$ best profit ${80+7=87}$.

> [!NOTE]
>
> **Q2. On a ${\boldsymbol{4\times n}}$ board, square $\boldsymbol{(r,j)}$ has weight $\boldsymbol{w_{rj}}$.** *(DPV 6.5)*
>
> **Maximize occupied weight. No 2 occupied squares may share a side.**
>
> ![8 legal sets of occupied rows in 1 column.](assets/g10-pebble-patterns.svg)
>
> 1. **State.** $DP[j,Q]$ = best sum through column $j$ with occupied rows $Q$ there.
>
>    $Q$ has no consecutive rows. ${DP[0,\varnothing]=0}$, other values at ${j=0}$ are $-\infty$.
> 2. **Recurrence.** Previous pattern $P$ is feasible ${\iff P\cap Q=\varnothing}$.
>
>    $$
>    DP[j,Q]=\sum_{r\in Q}w_{rj}
>    +\max_{P:\,P\cap Q=\varnothing} DP[j-1,P].
>    $$
> 3. **Order.** Increase $j$ from 1 to $n$. **Answer.** $\max_{Q\text{ legal}} DP[n,Q]$.
> 4. **Time.** At most ${8\cdot8}$ pattern pairs per column ${\implies O(n)}$.

## 2.2 Sequence DP

### 2.2.1 Sequence partition

**(a) Last piece**

**Goal.** Partition $1,\ldots,n$ into consecutive pieces of minimum total cost.

1. **State.** $DP[j]$ = minimum cost for the first $j$ elements. ${DP[0]=0}$.
2. **Recurrence.** Last break at ${i\implies}$ last piece ${[i+1,j]}$ and prefix $[1,i]$.

   $$
   DP[j]=\min_{0\le i<j}\{DP[i]+\operatorname{cost}(i+1,j)\}.
   $$
3. **Order.** Increase $j$ from 1 to $n$. **Answer.** $DP[n]$.
4. **Time.** $n$ prefixes, $O(n)$ breaks each, $O(1)$ per break ${\implies O(n^2)}$.

**(b) Rod cutting**

A length-$i$ piece sells for $p_i$. Maximize the revenue from a rod of length $n$.

1. **State.** $DP[j]$ = maximum revenue on length $j$. ${DP[0]=0}$.
2. **Recurrence.** Sell length $i$. In column $j$, look $i$ columns left and add $p_i$.

   $$
   DP[j]=\max_{1\le i\le j}
   \{\underbrace{p_i}_{\text{first piece}}+\underbrace{DP[j-i]}_{\text{remainder}}\}.
   $$
3. **Order.** Increase $j$ from 1 to $n$. **Answer.** $DP[n]$.
4. **Time.** ${\sum_{j=1}^n j=\Theta(n^2)}$. Allowed lengths ${1,\ldots,k\implies O(nk)}$.

- **Fee $\boldsymbol{c}$ per cut.** Subtract $c$ only for ${i<j}$. Selling the whole rod needs no cut.
- **First cut instead of first piece.** With no fee, both parts can be cut again.

$$
DP[j]=\max\bigl\{p_j,\ \max_{1\le i<j}(DP[i]+DP[j-i])\bigr\}.
$$

> [!NOTE]
>
> **Q1. Rod length $\boldsymbol{n}$, price $\boldsymbol{p_i}$ for integer length $\boldsymbol{i}$.** *(Pre-lecture, CLRS 15.1)*
>
> **Use ${\boldsymbol{n=4}}$, prices $\boldsymbol{1,5,8,9}$.**
>
> **(a) Optimal substructure justifies maximizing $\boldsymbol{\frac{p_i}i}$.**
>
> ❌ Compare ${p_i+DP[n-i]}$. The unit price ignores the remainder.
>
> ![Taking the best unit price leaves a 1-unit piece. The more profitable split is 2 and 2.](assets/g10q-rod-b.svg)
>
> **(b) For general $\boldsymbol{n}$, trying every first piece without caching makes $\boldsymbol{2^n}$ calls.**
>
> ✅ Count the current call and 1 subtree per remainder. ${T(0)=1}$.
>
> $$
> \begin{aligned}
> T(n)&=1+\sum_{j=0}^{n-1}T(j)\\
> &=\underbrace{1+\sum_{j=0}^{n-2}T(j)}_{T(n-1)}+T(n-1)\\
> &=2T(n-1)=2^n.
> \end{aligned}
> $$
>
> ${n-1}$ gaps give $2^{n-1}$ cut patterns.
>
> **(c) ${\boldsymbol{n+1}}$ entries ${\boldsymbol{\implies O(n)}}$ time.**
>
> ❌ $\Theta(n^2)$ time. Length $j$ tries $j$ pieces, for $\sum_{j=1}^n j$ trials.
>
> Only lengths $1,\ldots,k$ available ${\implies O(nk)}$.
>
> **(d) With a fee $\boldsymbol{c}$ per cut, every choice of a first piece incurs $\boldsymbol{c}$.**
>
> ❌ A fee applies only when ${i<j}$. Selling the whole rod needs no cut.
>
> $$
> DP[j]=\max\left\{p_j,\ \max_{1\le i<j}\{p_i+DP[j-i]-c\}\right\}.
> $$

> [!NOTE]
>
> **Q2. Pay 8 using the fewest coins. Unlimited 1s, 4s and 5s are available.** *(Pre-lecture)*
>
> 1. **State.** $DP[x]$ = minimum count to pay $x$. ${DP[0]=0}$.
> 2. **Recurrence.** Look back 1, 4 or 5 columns. Add 1 to the minimum.
>
>    $$
>    DP[x]=1+\min_{\substack{d\in\{1,4,5\}\\d\le x}} DP[x-d].
>    $$
> 3. **Order.** Increase $x$ from 1 to 8. **Answer.** $DP[8]$.
> 4. **Time.** $O(A|D|)$ for $A$ amounts and $|D|$ coin values.
>
> ![The 3 possible last coins read entries at amounts 7, 4 and 3.](assets/coin-row.svg)
>
> ${DP[8]=1+\min\{3,1,3\}=2}$. Payment ${4+4}$.

> [!NOTE]
>
> **Q3. Give an $\boldsymbol{O(n^2)}$ prefix DP for each problem.** *((a) DPV 6.2 · (b) DPV 6.4)*
>
> **Last break at $\boldsymbol{i}$.** Combine $DP[i]$ with the final piece ${i+1,\ldots,j}$.
>
> **(a) Hotels at miles ${\boldsymbol{0=a_0<a_1<\cdots<a_n}}$. Drive from $\boldsymbol{a_0}$ to $\boldsymbol{a_n}$.**
>
> **Stay at hotels. Minimize total penalty. A day of $\boldsymbol{x}$ miles costs ${\boldsymbol{(200-x)^2}}$.**
>
> 1. **State.** $DP[j]$ = minimum penalty to reach $a_j$. ${DP[0]=0}$.
> 2. **Recurrence.** Last stop $i$ $\implies$ distance ${a_j-a_i}$. Add the penalty.
>
>    $$
>    DP[j]=\min_{0\le i<j}\{DP[i]+(200-(a_j-a_i))^2\}.
>    $$
> 3. **Order.** Increase $j$ from 1 to $n$. **Answer.** $DP[n]$.
> 4. **Time.** $n$ prefixes, $O(n)$ breaks each ${\implies O(n^2)}$.
>
> **(b) Can $\boldsymbol{s[1..n]}$ split into dictionary words? Word tests take $\boldsymbol{O(1)}$.**
>
> 1. **State.** $DP[j]$ = $s[1..j]$ is splittable. ${DP[0]=\mathrm{true}}$.
> 2. **Recurrence.** Last break at $i$ $\implies$ valid prefix **and** a final word.
>
>    $$
>    DP[j]=\bigvee_{0\le i<j}
>    \big(DP[i]\land\operatorname{dict}(s[i+1..j])\big).
>    $$
> 3. **Order.** Increase $j$ from 1 to $n$. **Answer.** $DP[n]$.
> 4. **Time.** $n$ prefixes, $O(n)$ breaks each ${\implies O(n^2)}$.

### 2.2.2 Text justification

Words ${0,\ldots,n-1}$, widths ${1\le w_i\le W}$. Line width $W$, 1 space per gap.

**(a) Squared unused width**

![The first line ends just before j. Only the suffix from j is left.](assets/first-line.svg)

1. **State.** $DP[i]$ = minimum cost from word $i$ onward. ${DP[n]=0}$.
2. **Recurrence.** Start the next line at $j$. Only allow unused width ${b(i,j)\ge0}$.

   $$
   \begin{aligned}
   b(i,j)&=W-\underbrace{\sum_{t=i}^{j-1}w_t}_{j-i\text{ words}}-\underbrace{(j-i-1)}_{\text{gaps}},\\
   DP[i]&=\min_{\substack{i<j\le n\\b(i,j)\ge0}}\{b(i,j)^2+DP[j]\}.
   \end{aligned}
   $$
3. **Order.** Decrease $i$ from ${n-1}$ to 0. **Answer.** $DP[0]$.
4. **Time.** At most $L$ words per line. Update each candidate width in $O(1)$.

   $n$ starts and at most $L$ ends per start ${\implies O(nL)}$.

**Free last line.** Replace $b(i,n)^2$ by 0 only when ${b(i,n)\ge0}$.

**(b) Linear unused width**

**Minimize total unused width on all lines ${\boldsymbol{\iff}}$ minimize the number of lines.**

> $q$ lines with $n$ words use ${n-q}$ spaces.
>
> $$
> \begin{aligned}
> \text{Unused width}&=qW-\sum_i w_i-(n-q)\\
> &=q(W+1)-\underbrace{\Big(n+\sum_i w_i\Big)}_{\text{fixed}}.
> \end{aligned}
> $$

**Greedy.** Take the longest fitting prefix $g$. Repeat on the suffix.

> **Greedy-choice property.** Some optimum starts with $g$.
>
> *Exchange argument.* Fix a layout $O$ with the fewest lines.
>
> 1. **Find.** Its first line ends no later than $g$.
> 2. **Exchange.** Move the missing words of $g$ onto that line to obtain $O'$.
> 3. **Feasibility.** $g$ fits. Later lines only shrink. Delete any empty lines.
> 4. **Value.** The line count cannot increase. Thus some optimum starts with $g$.
>
**Optimal substructure.** Fewer lines for the suffix would reduce the total.

❌ Squared unused width. Even with the same line count, the distribution matters.

> [!NOTE]
>
> **Q1. Fit `cat to go` into width 6, 1 space per gap.** *(Pre-lecture, CLRS 15-4, adapted)*
>
> **Charge squared unused width on every line.**
>
> ![Charging squared unused width favors the more balanced layout.](assets/word-wrap.svg)
>
> **(a) Filling each line as much as possible minimizes cost.**
>
> ❌ The objective sums **squared** blanks over all lines. Here ${3^2+1^2<0^2+4^2}$.
>
> **(b) Evaluate both first-line choices using suffix costs from word $\boldsymbol{i}$.**
>
> Words $0,1,2$ are `cat`, `to`, `go`. $DP[j]$ starts at the next word $j$.
>
> $$
> \begin{aligned}
> DP[3]&=0,\qquad DP[2]=4^2=16,\\
> DP[1]&=\min\{4^2+16,1^2+0\}=1,\\
> DP[0]&=\min\{3^2+1,0^2+16\}=10 .
> \end{aligned}
> $$
>
> **(c) If the last line is free, change only the base $\boldsymbol{DP[n]}$.**
>
> ❌ Keep ${DP[n]=0}$. Charge 0 if all remaining words fit.
>
> $\implies$ `cat to` followed by `go` costs 0.
>
> **(d) With linear unused-width cost on every line, the greedy rule works.**
>
> ✅ $q$ lines use ${n-q}$ spaces $\implies$ total unused width ${=q(W+1)-n-\sum_i w_i}$.
>
> Minimize $q$. Filling the first line only shortens later lines. Repeat on the suffix.
>
> **(e) Guessing the last line also works for squared costs.**
>
> ✅ $DP[j]$ is the minimum cost through word ${j-1}$. Fill from ${DP[0]=0}$.
>
> Last line ${i,\ldots,j-1\implies}$ prefix cost $DP[i]$.
>
> $$
> DP[j]=\min_{\substack{0\le i<j\\b(i,j)\ge0}}\{DP[i]+b(i,j)^2\}.
> $$
>
> Here $b(i,j)$ is the space left on the line of words ${i,\dots,j-1}$.

### 2.2.3 Prefixes and endpoints

**(a) Prefix versus endpoint**

For a **nonempty** subsequence, decide whether index $j$ must be used.

- **Prefix $\boldsymbol{P[j]}$.** Best among $1,\ldots,j$. May skip $j$. Return **$\boldsymbol{P[n]}$**.
- **Endpoint $\boldsymbol{E[j]}$.** Best ending at $j$. Must use $j$. Return **$\boldsymbol{\max_{1\le j\le n}E[j]}$**.

$$
P[0]=-\infty,\qquad P[j]=\max\{\underbrace{P[j-1]}_{\text{skip }j},\underbrace{E[j]}_{\text{end at }j}\}.
$$

**(b) Ending at $\boldsymbol{j}$**

To extend to $j$, test the last selected index ${i<j}$.

- **Contiguous** ${\implies i=j-1}$.
- **Nondecreasing** $\implies$ try every ${i<j}$ with ${a_i\le a_j}$.

**Longest nondecreasing subsequence.** Start at $j$ or extend a valid predecessor.

$$
E[j]=1+\max\bigl(\{0\}\cup\{E[i]:i<j,\ a_i\le a_j\}\bigr).
$$

> [!NOTE]
>
> **Q1. Maximize a contiguous sum in $\boldsymbol{a_1,\ldots,a_n}$. Allow the empty block.** *(HW9, DPV 6.1)*
>
> **(a) The best block in ${\boldsymbol{1,\ldots,j-1}}$ can always extend directly to $\boldsymbol{j}$.**
>
> ❌ It can end early. To append $a_j$, the block must end at ${j-1}$.
>
> **(b) Give a linear-time recurrence.**
>
> 1. **State.** $DP[j]$ = best sum ending at $j$ or 0 for empty. ${DP[0]=0}$.
> 2. **Recurrence.** To use $a_j$, extend a block ending at ${j-1}$ or start at $j$.
>
>    $$
>    DP[j]=\max\{0,DP[j-1]+a_j\}.
>    $$
> 3. **Order.** Increase $j$ from 1 to $n$. **Answer.** $\max_{0\le j\le n} DP[j]$.
> 4. **Time.** $O(n)$ time, $O(1)$ space. Keep the last entry and the maximum.
>
> ![The negative entry forces a restart. The best block starts after the last 0 and ends at 7.](assets/block-sum.svg)
>
> **(c) The best sum ending at $\boldsymbol{n}$, $\boldsymbol{DP[n]}$, always gives the overall maximum.**
>
> ❌ A block can end anywhere. Return $\max_{0\le j\le n}DP[j]$.
>
> **Traceback.** Save the last $t$ with ${DP[t]=0}$.
>
> At each strict new maximum $DP[j]$, save ${[t+1,j]}$. Default to empty.

> [!NOTE]
>
> **Q2. Select the most noncrossing bridges from specified pairs of endpoints.** *(DP problems, Building Bridges)*
>
> **Shared endpoints are allowed.**
>
> ![Noncrossing bridges keep the northern endpoints in order.](assets/bridges.svg)
>
> **(a) Reduce the geometry to a sequence.**
>
> 1. Sort by south coordinate, breaking ties by increasing north coordinate.
> 2. Let $c_j$ be the north coordinate of bridge $j$. A crossing reverses order.
>
> $\implies$ Find a **longest nondecreasing subsequence** of $c_1,\ldots,c_n$.
>
> **(b) Give the recurrence.**
>
> 1. **State.** $DP[j]$ = maximum count **ending at bridge $\boldsymbol{j}$**.
> 2. **Recurrence.** Previous bridge ${i<j\implies c_i\le c_j}$ to avoid a crossing.
>
>    $$
>    DP[j]=1+\max_{\substack{i<j\\c_i\le c_j}} DP[i],\qquad\max\varnothing=0.
>    $$
> 3. **Order.** Increase $j$ from 1 to $n$. **Answer.** $\max_{1\le j\le n}DP[j]$.
> 4. **Time.** $n$ endpoints, $O(n)$ predecessors each ${\implies O(n^2)}$.
>
> For ${c_6=2}$, only ${i=2}$ qualifies. ${DP[6]=1+DP[2]=2}$.
>
> **Traceback.** Follow saved predecessors from ${DP[8]=5}$.

### 2.2.4 Activity count

**Maximum count by greedy**

**Goal.** Choose as many nonoverlapping activities $[s_i,f_i)$ as possible, ${s_i<f_i}$.

$i$ fits before ${j\iff f_i\le s_j}$. Touching endpoints are allowed.

**Greedy.** Sort by finish time. Take the first activity $g$ that fits. Repeat.

**Time.** Sort and scan once, $O(n\log n)$. Reversing time gives **latest start first**.

**1. Greedy-choice property.** Some optimum starts with $g$.

> ![Replace only the first activity in an optimal schedule.](assets/schedule-swap.svg)
>
> *Exchange argument.* Fix an optimal schedule $O$. Assume it starts with ${o\ne g}$.
>
> 1. **Find.** $o$ is the first activity. Each later $a$ has ${s_a\ge f_o}$.
> 2. **Exchange.** Replace $o$ by $g$ to obtain $O'$. Keep the rest.
> 3. **Feasibility.** Earliest finish ${\implies f_g\le f_o\le s_a}$ for every later $a$.
> 4. **Value.** ${|O'|=|O|\implies O'}$ is an optimum starting with $g$.

**2. Optimal substructure.** After $g$, maximize the count among ${s_i\ge f_g}$.

> *Replacement argument.* Fix an optimal schedule $O$ starting with $g$. Keep $g$.
>
> 1. **Feasibility.** ${s_i\ge f_g\implies}$ activity $i$ fits after $g$.
> 2. **Value.** A larger remainder would give a larger schedule than $O$.
>
> *Induction.* Empty input gives 0. The suffix after $g$ is a smaller instance.

> [!NOTE]
>
> **Q1. Pick as many nonoverlapping activities $\boldsymbol{[s_i,f_i)}$ as possible.** *(Lec 10, MIT 6.046, CLRS 16.1)*
>
> **Each rule picks 1 activity, discards its conflicts and repeats.**
>
> ![Each red choice blocks 2 compatible blue activities. In the last drawing only the red activity has 2 conflicts.](assets/activity-pitfalls.svg)
>
> **(a) Earliest start and shortest duration both maximize the count.**
>
> ❌ Both can block 2 compatible activities. The safe rule is earliest **finish**.
>
> **(b) Fewest overlaps is optimal.**
>
> ❌ Even the fewest conflicts can include 2 compatible jobs.
>
> Red blocks both blue jobs. At most 3 fit with red, 4 without it.
>
> **(c) Earliest finish is optimal.**
>
> ✅ **Greedy stays ahead.** Let $g_i,o_i$ be the $i$th greedy and optimal activities.
>
> ${f(g_i)\le f(o_i)}$ for each $i$ in the optimal schedule.
>
> ![The next activity in the optimum still fits after the greedy choice. Greedy can finish no later than that activity.](assets/finishes.svg)
>
> *Base.* ${f(g_1)\le f(o_1)}$ by earliest finish. If $o_{i+1}$ exists,
>
> $$
> \begin{aligned}
> f(g_i)&\le f(o_i)\le s(o_{i+1})\\
> &\implies o_{i+1}\text{ still fits after }g_i\\
> &\implies f(g_{i+1})\le f(o_{i+1})\quad\text{(earliest finish)}.
> \end{aligned}
> $$
>
> $\implies$ Greedy cannot stop first. Sorting and scanning take $O(n\log n)$.
>
> **(d) Latest start also works.**
>
> ✅ Reverse time. Latest start becomes earliest finish.
>
> **Equal durations** also make earliest start equivalent to earliest finish.

> [!NOTE]
>
> **Q2. Maximize the number of compatible activities $\boldsymbol{[s_i,f_i)}$ by interval DP.** *(Lec 10, CLRS 16.1)*
>
> Sort by finish time. Add ${f_0=-\infty}$, ${s_{n+1}=\infty}$.
>
> 1. **State.** $DP[i,j]$ = maximum count fitting between $f_i$ and $s_j$.
> 2. **Recurrence.** Choose $k$ between them. Solve both sides independently.
>
>    $$
>    S_{ij}=\{k:f_i\le s_k<f_k\le s_j\}.
>    $$
>
>    If ${S_{ij}=\varnothing}$, set ${DP[i,j]=0}$. Otherwise,
>
>    $$
>    DP[i,j]=\max_{k\in S_{ij}}\{DP[i,k]+1+DP[k,j]\}.
>    $$
> 3. **Order.** ${i<k<j\implies}$ increase ${j-i}$. **Answer.** ${DP[0,n+1]}$.
> 4. **Time.** $O(n^2)$ intervals, $O(n)$ splits each ${\implies O(n^3)}$.

### 2.2.5 Weighted activities

**Goal.** Choose nonoverlapping activities $[s_i,f_i)$ to maximize $\sum_{i\text{ taken}}v_i$.

**Choice.** Take $i$ and skip its conflicts, or skip $i$ alone.

**(a) Start order, suffix DP**

Sort by $s_i$. $p(i)$ = first ${j>i}$ with ${s_j\ge f_i}$, or ${n+1}$ if none.

1. **State.** $DP[i]$ = maximum value on $i,\ldots,n$. ${DP[n+1]=0}$.
2. **Recurrence.** Take ${i\implies}$ the feasible suffix starts at $p(i)$.

   $$
   DP[i]=\max\{\underbrace{DP[i+1]}_{\text{skip}},\
   \underbrace{v_i+DP[p(i)]}_{\text{take}}\}.
   $$
3. **Order.** Decrease $i$ from $n$ to 1. **Answer.** $DP[1]$.
4. **Time.** $O(n\log n)$ for sorting and binary searches, $O(n)$ for DP.

**(b) Finish order, prefix DP**

Sort by $f_i$. $q(i)$ = last ${j<i}$ with ${f_j\le s_i}$, or 0 if none.

1. **State.** $DP[i]$ = maximum value on $1,\ldots,i$. ${DP[0]=0}$.
2. **Recurrence.** Take ${i\implies}$ the feasible prefix ends at $q(i)$.

   $$
   DP[i]=\max\{\underbrace{DP[i-1]}_{\text{skip}},\
   \underbrace{v_i+DP[q(i)]}_{\text{take}}\}.
   $$
3. **Order.** Increase $i$ from 1 to $n$. **Answer.** $DP[n]$.
4. **Time.** $O(n\log n)$ for sorting and binary searches, $O(n)$ for DP.

**(c) Testing compatibility**

> [!IMPORTANT]
>
> **Example. Choose ${\boldsymbol{B=[2,5)}}$**
>
> ![Taking B leaves a suffix starting with E in start order and a prefix ending at A in finish order.](assets/interval-jumps.svg)
>
> - **Start order.** Next start ${\ge5\implies p(2)=5}$ at $E$.
> - **Finish order.** Last finish ${\le2\implies q(3)=1}$ at $A$.
>
**Finish order with a suffix.** Let $p(i)$ be the first later activity starting at or after $f_i$.

- ❌ **Weighted.** The suffix can contain conflicts. $E$ fits after $B$, but $D$ does not.
- ✅ **Unit values.** $p(i)$ finishes earliest in that suffix and fits after $i$.

  Earliest finish is optimal for count $\implies$ take $p(i)$ on ties.

❌ Binary search on starts in finish order. Starts may be unsorted.

> [!NOTE]
>
> **Q1. Maximize the value of compatible activities $\boldsymbol{[s_i,f_i)}$.** *(Lec 10, MIT 6.046, adapted)*
>
> **Sort by finish. Let $\boldsymbol{p(i)}$ be the first ${\boldsymbol{j>i}}$ with ${\boldsymbol{s_j\ge f_i}}$, or ${\boldsymbol{n+1}}$ if absent.**
>
> ![A finishes first and B fits after it. The later-finishing C overlaps both.](assets/activities.svg)
>
> **(a) Earliest finish and highest value first both maximize total value.**
>
> ❌ Earliest finish optimizes **count**. 1 valuable job can block a better pair.
>
> - **As drawn**. Earliest finish takes $A,B$ for ${2<3}$.
> - **Set ${\boldsymbol{v_A=v_B=2}}$**. Highest value first takes $C$ for ${3<4}$.
>
> **(b) This suffix DP with ${\boldsymbol{DP[n+1]=0}}$ works in finish order.**
>
> $$
> DP[i]=\max\{DP[i+1],v_i+DP[p(i)]\}.
> $$
>
> ❌ Finish order does not put all conflicts before $p(i)$.
>
> Here ${p(A)=B}$, yet the suffix still contains $C$, which overlaps $A$.
>
> **(c) Give 2 correct orders.**
>
> 1. **Start order, suffix.** Recompute $p(i)$. All ${j\ge p(i)}$ start at or after $f_i$.
>
>    ${DP[n+1]=0}$. Fill **backward** to $DP[1]$.
>
>    $$
>    DP[i]=\max\{DP[i+1],v_i+DP[p(i)]\}.
>    $$
>
> 2. **Finish order, prefix.** $q(i)$ = last $j$ with ${f_j\le s_i}$, or 0.
>
>    All ${j\le q(i)}$ fit before $i$. Set ${DP[0]=0}$. Fill **forward** to $DP[n]$.
>
>    $$
>    DP[i]=\max\{DP[i-1],v_i+DP[q(i)]\}.
>    $$
>
> **Time.** $O(n\log n)$ for sorting and binary searches, $O(n)$ for DP.
>
> **Traceback.** Take follows the jump. Skip moves to the adjacent entry.
>
> **(d) For unit values, the original suffix recurrence in finish order is valid.**
>
> ✅ Let $p(i)$ be the first later activity that fits after $i$.
>
> It finishes earliest in its suffix. Earliest finish maximizes the count.
>
> $\implies$ Some optimal suffix starts with $p(i)$, so the jump from $i$ is valid.
>
> **Traceback.** Take on ties. After $A$, $B$ and $C$ both give 1, but only $B$ fits.
>
> **(e) In finish order, binary search on start times finds $\boldsymbol{p(i)}$.**
>
> ❌ Start times may be unsorted. A fitting job can precede a conflicting job.

> [!NOTE]
>
> **Q2. Sites at miles ${\boldsymbol{m_1<\cdots<m_n}}$ earn profits ${\boldsymbol{p_i>0}}$.** *(DPV 6.3)*
>
> **Maximize profit in $\boldsymbol{O(n)}$ with spacing at least ${\boldsymbol{k>0}}$.**
>
> Site $i$ represents activity ${[m_i,m_i+k)}$. The sites are already in finish order.
>
> 1. **State.** $DP[i]$ = best profit on sites $1,\ldots,i$. ${DP[0]=0}$.
> 2. **Recurrence.** Take ${i\implies}$ the feasible prefix ends at $q(i)$.
>
>    $$
>    \begin{aligned}
>    q(i)&=\max\big(\{0\}\cup\{j:m_j\le m_i-k\}\big),\\
>    DP[i]&=\max\{DP[i-1],p_i+DP[q(i)]\}.
>    \end{aligned}
>    $$
> 3. **Order.** Increase $i$ from 1 to $n$. **Answer.** $DP[n]$.
> 4. **Time.** $O(n)$. Start ${q=0}$. Advance while ${m_{q+1}\le m_i-k}$.
>
>    Increasing thresholds ${\implies q}$ advances at most $n$ times in total.

## 2.3 Interval DP

### 2.3.1 Matrix chains

Matrix $A_i$ has size ${p_{i-1}\times p_i}$.

1. **State.** $DP[i,j]$ = fewest scalar multiplications for $A_i\cdots A_j$. ${DP[i,i]=0}$.
2. **Recurrence.** Split after $A_k$ with ${i\le k<j}$.

   $$
   \underbrace{(A_i\cdots A_k)}_{p_{i-1}\times p_k}
   \underbrace{(A_{k+1}\cdots A_j)}_{p_k\times p_j}
   \implies\text{join cost }p_{i-1}p_kp_j.
   $$

   $$
   DP[i,j]=\min_{i\le k<j}\{DP[i,k]{+}DP[k{+}1,j]{+}p_{i-1}p_kp_j\}.
   $$
3. **Order.** Increase ${j-i}$. **Answer.** $DP[1,n]$.
4. **Time.** $\Theta(n^2)$ intervals, $\Theta(n)$ splits on average ${\implies\Theta(n^3)}$.

**Fill cell $\boldsymbol{(i,j)}$.** Pair row $i$ at column $k$ with column $j$ at row ${k+1}$.

Add $p_{i-1}p_kp_j$. Keep the minimum and its $k$ to recover the parentheses.

> [!NOTE]
>
> **Q1. Minimize scalar multiplications for matrices $\boldsymbol{A_i}$ of size ${\boldsymbol{p_{i-1}\times p_i}}$.** *(Lec 10, MIT 6.006)*
>
> **(a) Every matrix chain can be optimized using only prefix costs.**
>
> ❌ Splitting after $A_k$ needs $A_{k+1}\cdots A_j$. **Both** endpoints vary.
>
> **(b) 2 rules for the first multiplication. Is either always optimal?**
>
> 1. Multiply the cheapest adjacent pair.
> 2. Eliminate the largest inner dimension.
>
> ❌ Both ignore the cost of the remaining product. Let ${b,c>1}$.
>
> $$
> A_{1\times1},\quad B_{1\times b},\quad C_{b\times c}.
> $$
>
> $AB$ costs ${b<bc}$, the cost of $BC$. The largest inner dimension is $b$.
>
> $$
> \begin{aligned}
> \operatorname{cost}((AB)C)&=b+bc &&\text{cheapest first},\\
> \operatorname{cost}(A(BC))&=bc+c &&\text{eliminate }b\text{ first}.
> \end{aligned}
> $$
>
> Cancel $bc$. Cheapest first fails for ${b>c}$. Largest first fails for ${b<c}$.
>
> **Use ${\boldsymbol{p=(5,1,5,1,4,2)}}$.**
>
> **(c) Find the split for $\boldsymbol{A_2\cdots A_5}$ and an optimal order for all 5.**
>
> **Cell $\boldsymbol{(i,j)}$**. Pair row $i$ at $k$ with column $j$ at ${k+1}$. Add $p_{i-1}p_kp_j$.
>
> ![In row 2 and column 5 the middle split costs 5 plus 8 plus 2.](assets/chain.svg)
>
> **$\boldsymbol{(2,5)}$**. Split after $A_3$. Cost ${5+8+2=15}$.
>
> **$\boldsymbol{(1,5)}$**. The final product costs ${5p_k\cdot2=10p_k}$.
>$$
> \begin{aligned}
> \underbrace{15+10}_{k=1}&=25, &\underbrace{25+18+50}_{k=2}&=93,\\
> \underbrace{10+8+10}_{k=3}&=28, &\underbrace{29+40}_{k=4}&=69.
> \end{aligned}
> $$
> 
>**Minimum 25** at ${k=1}$. Split at 1, then 3, giving $A_1((A_2A_3)(A_4A_5))$.
> 
>**Maximize a signed expression using $\boldsymbol{+}$ and $\boldsymbol{\times}$ by choosing parentheses.**
> 
>**(d) Storing only the maximum for each interval suffices.**
> 
>❌ A negative multiplier reverses order. Store both **min and max**.
> 
>Test all 4 products from the left and right minima and maxima.
> 
>**(e) There are only polynomially many ways to parenthesize $\boldsymbol{n}$ operands.**
> 
>❌ Each split combines **every** left order with **every** right order.
> 
>Let $r_n$ count orders. ${r_1=r_2=1}$. For ${n\ge3}$,
> 
>$$
> \begin{aligned}
> r_n&=\sum_{k=1}^{n-1}r_k r_{n-k}\\
> &\ge 2r_{n-1} &&\text{first and last splits}\\
> \implies\quad r_n&\ge2^{n-2}.
> \end{aligned}
> $$

### 2.3.2 Cuts and search trees

**(a) Splitting at a boundary or a key**

- **Cut at boundary $\boldsymbol{k}$** ${\implies [i,k]}$ and $[k,j]$. Both pieces touch the boundary.
- **Root at key $\boldsymbol{k}$** ${\implies [i,k-1]}$ and ${[k+1,j]}$. Neither subtree contains the root.

**(b) Rectangular cuts**

**State.** Keep both dimensions $x,y$.

- Vertical cut at ${k\implies k\times y}$ and ${(x-k)\times y}$.
- Horizontal cut at ${k\implies x\times k}$ and ${x\times(y-k)}$.

> [!NOTE]
>
> **Q1. Cut a string at ${\boldsymbol{0=c_0<c_1<\cdots<c_m<c_{m+1}=n}}$.** *((a) DPV 6.9 · (b–c) Berkeley CS170 Fall 2018 MT2 Q7, Fall 2013 Final Q3.3)*
>
> **Only $\boldsymbol{c_1,\ldots,c_m}$ are cuts. Pay the current piece length for each cut.**
>
> **(a) Minimize total cost.**
>
> ![1 cut and its reverse merge share the boundary k and cost.](assets/cut-merge.svg)
>
> 1. **State.** $DP[i,j]$ = minimum cost to make all cuts between $c_i,c_j$.
>
>    No cut ${\implies DP[i,i+1]=0}$.
> 2. **Recurrence.** First cut at $c_k$. Pay ${c_j-c_i}$ and solve both pieces.
> $$
>    DP[i,j]=c_j-c_i+\min_{i<k<j}\{DP[i,k]+DP[k,j]\}.
> $$
> 3. **Order.** Increase ${j-i}$. **Answer.** ${DP[0,m+1]}$.
> 4. **Time.** $O(m^2)$ intervals, $O(m)$ cuts each ${\implies O(m^3)}$.
> 
>**(b) Merge adjacent pieces at combined length cost. Minimize total cost.**
> 
>**Same $\boldsymbol{O(m^3)}$ DP.** Reverse the cuts.
> 
>First cut at ${c_k\iff}$ last merge of $[c_i,c_k]$ and $[c_k,c_j]$. Both cost ${c_j-c_i}$.
> 
>**(c) Minimize the cost when any pair may merge.**
> 
>**Huffman**. Merge the 2 shortest pieces each time in $O(m\log m)$ total.
> 
>Each ancestor charges a leaf's length $w_i$ once.
> 
>$\implies$ Total cost $=\sum_{i=1}^{m+1} w_i\operatorname{depth}(i)$, minimized by Huffman.

> [!NOTE]
>
> **Q2. Keys $\boldsymbol{1,\ldots,n}$ have search probabilities $\boldsymbol{p_i}$. Minimize expected depth.** *(DPV 6.20)*
>
> **Use a binary search tree and count the root at depth 1.**
>
> 1. **State.** $DP[i,j]$ minimizes $\sum_{t=i}^jp_t d_t$ with root depth 1. ${DP[i,i-1]=0}$.
> 2. **Recurrence.** Root ${i\le k\le j}$ leaves ${[i,k-1]}$ and ${[k+1,j]}$.
>
>    Every search pays 1 level, weighted by ${W=\sum_{t=i}^j p_t}$.
>
>    $$
>    \begin{aligned}
>    C_k&=DP[i,k-1]+DP[k+1,j],\\
>    DP[i,j]&=W+\min_{i\le k\le j}C_k.
>    \end{aligned}
>    $$
> 3. **Order.** Increase ${j-i}$. **Answer.** $DP[1,n]$.
> 4. **Time.** $O(n^2)$ intervals, $O(n)$ roots each ${\implies O(n^3)}$.
>
> **Traceback.** Save the best root per interval. Recurse on its 2 key ranges.

> [!NOTE]
>
> **Q3. Cut a sheet of size ${\boldsymbol{X\times Y}}$ straight across 1 piece at a time.** *(HW9, DPV 6.14)*
>
> **Product $\boldsymbol{i}$ of size ${\boldsymbol{a_i\times b_i}}$ sells for $\boldsymbol{c_i}$, ${\boldsymbol{i=1,\ldots,n}}$.**
>
> **Maximize revenue. Integer sizes, unlimited demand, free disposal.**
>
> ![A vertical or horizontal cut leaves 2 smaller rectangles.](assets/g10-cloth-cut.svg)
>
> **(a) Equal areas ${\boldsymbol{\implies}}$ the same optimal revenue.**
>
> ❌ Both side lengths determine fit. Equal areas can have different shapes.
>
> **(b) Give the DP using the 2 side lengths.**
>
> Let $P[x,y]$ be the best exact-fit price, or 0 for scrap.
>
> 1. **State.** $DP[x,y]$ = maximum value of an ${x\times y}$ piece. ${DP[1,1]=P[1,1]}$.
> 2. **Recurrence.** Sell or scrap the whole piece, or try each legal cut.
>
>    Ignore the width split if ${x=1}$ and the height split if ${y=1}$.
>
>    $$
>    \begin{aligned}
>    V&=\max_{1\le k<x}\{DP[k,y]+DP[x-k,y]\},\\
>    H&=\max_{1\le k<y}\{DP[x,k]+DP[x,y-k]\},\\
>    DP[x,y]&=\max\{P[x,y],V,H\}.
>    \end{aligned}
>    $$
> 3. **Order.** Increase $x$, then $y$. **Answer.** $DP[X,Y]$.
> 4. **Time.** Read $n$ prices. ${x+y-2}$ cuts per cell ${\implies O(n+XY(X+Y))}$.
>
> **Rotation allowed**. Enter each price at both orientations that fit.
>
> **(c) Output the cuts.**
>
> 1. Save the best action at each cell. Start at $(X,Y)$.
> 2. Report the cut direction and position. Recurse on both pieces.
> 3. Stop at a sale or scrap.

### 2.3.3 Removing endpoints

- **Pots of gold.** Taking 1 end leaves ${[i+1,j]}$ or ${[i,j-1]}$ for the opponent.
- **Palindromic subsequence.** Pairing equal ends leaves ${[i+1,j-1]}$.

Each step drops 1 or 2 ends ${\implies O(1)}$ choices per interval, $O(n^2)$ total.

> [!NOTE]
>
> **Q1. Alice and Bob alternate taking an end pot from $\boldsymbol{g_1,\ldots,g_n}$.** *(HW9, DPV 6.13)*
>
> **Alice moves first. Maximize her guaranteed gold.**
>
> **(a) Taking the larger end is optimal. Test on $\boldsymbol{(2,3,1,1)}$.**
>
> ❌ Taking 2 exposes 3 to Bob. Taking 1 leaves 3 for Alice after either reply.
>
> ![Each choice leaves Bob 2 replies. Alice compares her worst payoff in each branch.](assets/two-ends.svg)
>
> **(b) Give the recurrence against any replies.**
>
> 1. **State.** $DP[i,j]$ = maximum guaranteed gold for the player to move.
>
>    ${DP[i,i]=g_i}$. An empty interval gives 0.
> 2. **Recurrence.** Take 1 end. Keep the worse of the 2 replies.
>
>    $$
>    \begin{aligned}
>    M&=DP[i+1,j-1],\\
>    L&=g_i+\min\{DP[i+2,j],M\},\\
>    R&=g_j+\min\{M,DP[i,j-2]\},\\
>    DP[i,j]&=\max\{L,R\}.
>    \end{aligned}
>    $$
> 3. **Order.** Increase ${j-i}$. **Answer.** $DP[1,n]$.
> 4. **Time.** $O(n^2)$ intervals, $O(1)$ per interval ${\implies O(n^2)}$.
>
> **(c) Bob maximizes his own gold. Simplify the recurrence.**
>
> **Fixed total.** Maximize Alice's share $\iff$ minimize Bob's best share.
>
> $$
> DP[i,j]=\sum_{k=i}^j g_k-
> \min\{\underbrace{DP[i+1,j]}_{\text{Bob after left}},\underbrace{DP[i,j-1]}_{\text{Bob after right}}\}.
> $$
>
> Use prefix sums. Each interval costs $O(1)$, still $O(n^2)$ total.

> [!NOTE]
>
> **Q2. Find the length of a longest palindromic subsequence of $\boldsymbol{x[1..n]}$.** *(DPV 6.7)*
>
> 1. **State.** $DP[i,j]$ = best length in $x[i..j]$. Empty gives 0, singleton gives 1.
> 2. **Recurrence.** For ${i<j}$, compare $x_i$ and $x_j$.
>
>    - **Equal ends.** ${DP[i,j]=2+DP[i+1,j-1]}$.
>    - **Unequal ends.** ${DP[i,j]=\max\{DP[i+1,j],DP[i,j-1]\}}$.
>
> 3. **Order.** Increase ${j-i}$. **Answer.** $DP[1,n]$.
> 4. **Time.** $O(n^2)$ intervals, $O(1)$ per interval ${\implies O(n^2)}$.
>
> **Equal ends.** The pair beats a singleton. Some optimum uses both ends.
>
> - Neither used $\implies$ enclosing the solution with both ends adds 2.
> - Only 1 used $\implies$ move its matching letter to the unused end.
>
> **Unequal ends.** Cannot use both. Try skipping each and keep the maximum.

## 2.4 String DP

### 2.4.1 LCS and substrings

==**Longest common subsequence (LCS)**==. Match **in order**. **Gaps allowed**.

For $x[1..n],y[1..m]$, cell $(i,j)$ uses their first $i,j$ letters, respectively.

**Read cell $\boldsymbol{(i,j)}$.** Up drops $x_i$. Left drops $y_j$. Diagonal drops both.

**(a) LCS**

1. **State.** $DP[i,j]$ = LCS length of the 2 prefixes. ${DP[0,j]=DP[i,0]=0}$.
2. **Recurrence.** Compare $x_i$ and $y_j$.

   - **Equal ends.** ${DP[i,j]=1+DP[i-1,j-1]}$.
   - **Unequal ends.** ${DP[i,j]=\max\{DP[i-1,j],DP[i,j-1]\}}$.

3. **Order.** Increase $i$, then $j$. **Answer.** $DP[n,m]$.
4. **Time.** $\Theta(nm)$ for $nm$ cells. Length alone needs 2 rows.

> ![An equal final letter can be matched at both ends. Different ends would force 2 matches to cross.](assets/string-cell.svg)
>
> **Equal ends.** Match neither $\implies$ append both. Match 1 $\implies$ move its partner.
>
> $\implies$ Some optimum matches the last 2 letters to each other.
>
> **Unequal ends.** Matching both to earlier letters would cross. Skip at least 1.

**Traceback** from $(n,m)$ in ${O(n+m)}$. Stop at row or column 0.

- **Match.** Record the letter and move diagonally.
- **Mismatch.** Move up or left to the same value.

Reverse the recorded letters.

**(b) Longest common substring**

1. **State.** $C[i,j]$ = length of a matching run **ending at** $(i,j)$.
2. **Recurrence.** A mismatch breaks the run. A top or left move would allow a gap.

   $$
   C[i,j]=\begin{cases}
   1+C[i-1,j-1]&i,j>0,\ x_i=y_j,\\
   0&\text{otherwise}.
   \end{cases}
   $$
3. **Order.** Increase $i$, then $j$. **Answer.** $\max_{i,j}C[i,j]$.
4. **Time.** $\Theta(nm)$ for $nm$ cells. A run can end anywhere.

> [!NOTE]
>
> **Q1. Match characters of $\boldsymbol{x[1..n]}$ and $\boldsymbol{y[1..m]}$ in order. Gaps are allowed.** *(Lec 10, Stanford online)*
>
> **(a) Scanning $\boldsymbol{x}$ and taking the first possible match in $\boldsymbol{y}$ gives an LCS.**
>
> ❌ 1 match can block 2. In `CAB` and `ABC`, taking C loses AB.
>
> **(b) On a mismatch it is safe to drop both last letters.**
>
> ❌ Skip **at least 1 end**. The other may match an earlier letter.
>
> $\implies DP[i,j]=\max\{DP[i-1,j],DP[i,j-1]\}$.
>
> **(c) Recover an LCS of `ABCBDAB` and `BDCABA`.**
>
> **Fill.** Row and column 0 start at 0. Match $\implies$ diagonal $+1$.
>
> Mismatch $\implies$ larger of top and left.
>
> ![The highlighted entries recover the sequence BCBA from the bottom-right corner.](assets/lcs.svg)
>
> **Traceback.** Start at the bottom right. On a match, record it and go diagonally.
>
> On a mismatch follow an equal value up or left. Time ${O(n+m)}$.
>
> Reverse $A,B,C,B$ to get **$\boldsymbol{BCBA}$**. Left on ties gives **$\boldsymbol{BDAB}$**. Length **4**.
>
> **(d) Longest common substring length = bottom-right entry.**
>
> ❌ Each cell counts the run **ending here**. Return the **largest cell anywhere**.

### 2.4.2 Edit distance

**(a) Last edit**

**Goal.** Convert $x[1..n]$ into $y[1..m]$ by insertions, deletions and substitutions.

1. **State.** $ED[i,j]$ = minimum cost to convert $x[1..i]$ into $y[1..j]$.

   ${ED[i,0]=i\,c_{\rm del}}$, ${ED[0,j]=j\,c_{\rm ins}}$.
2. **Recurrence.** Try each last edit. ${c_{ij}=0}$ for a match and $c_{\rm sub}$ otherwise.

   $$
   ED[i,j]=\min\begin{cases}
   ED[i-1,j]+c_{\rm del}&\text{delete},\\
   ED[i,j-1]+c_{\rm ins}&\text{insert},\\
   ED[i-1,j-1]+c_{ij}&\text{diagonal}.
   \end{cases}
   $$
3. **Order.** Increase $i$, then $j$. **Answer.** $ED[n,m]$.
4. **Time.** $\Theta(nm)$ for $nm$ cells.

**(b) Insertions and deletions only**

**Unit insertions and deletions** ${\implies ED[n,m]=n+m-2\,LCS}$.

> Keep $k$ common letters in order. Minimize the cost by maximizing $k$.
>
> $$
> \underbrace{n-k}_{\text{deletions}}+\underbrace{m-k}_{\text{insertions}}=n+m-2k.
> $$

**(c) Gap opening and extension**

**Gap cost ${\boldsymbol{ak+b}}$.** The next gap letter costs $a$ to extend, ${a+b}$ to open.

**3 states per cell.** Store the minimum cost for each last column.

- **Pair.** Read the diagonal and add the match or substitution cost.
- **Gap in $\boldsymbol{x}$.** Read the left cell. Only another gap in $x$ avoids $b$.
- **Gap in $\boldsymbol{y}$.** Read the cell above. Only another gap in $y$ avoids $b$.

Try 3 predecessors per state ${\implies O(nm)}$ time.

> [!NOTE]
>
> **Q1. Convert $\boldsymbol{x[1..n]}$ into $\boldsymbol{y[1..m]}$ at minimum edit cost.** *(Lec 10, Stanford online)*
>
> **(a) ${\boldsymbol{x_i\ne y_j\implies}}$ the last edit must be a substitution.**
>
> ❌ Also consider deletion and insertion.
>
> ${c_{\rm sub}>c_{\rm del}+c_{\rm ins}\implies}$ using both beats substitution.
>
> **(b) Only unit insertions and deletions. ${\boldsymbol{ED[n,m]=n+m-2\,LCS}}$.**
>
> ✅ Keep $k$ letters in order. ${(n-k)+(m-k)}$ is minimized at ${k=LCS}$.
>
> **(c) Reversing the conversion preserves the cost for arbitrary edit costs.**
>
> ❌ Reversal swaps insertions and deletions. Symmetry requires ${c_{\rm ins}=c_{\rm del}}$.
>
> **(d) A run of $\boldsymbol{k}$ gaps costing ${\boldsymbol{ak+b}}$ still permits $\boldsymbol{O(nm)}$ time.**
>
> ✅ Keep 3 costs per cell. **Pair, gap in $\boldsymbol{x}$, gap in $\boldsymbol{y}$.**
>
> Same gap ${\implies +a}$. New gap ${\implies +(a+b)}$. At most ${3\cdot3}$ transitions per cell.
>
> **(e) Testing whether $\boldsymbol{y}$ is a rearrangement of $\boldsymbol{x}$ also needs DP.**
>
> ❌ Compare character counts. ${O(n+m)}$ time for a fixed alphabet.

### 2.4.3 Sequence alignment

**Last alignment column**

**Goal.** Align $x[1..n]$ and $y[1..m]$ for maximum score. Use every letter in order.

Rows count letters of $x$. Columns count letters of $y$.

- Pair ${x_i,y_j\implies}$ read the diagonal.
- Gap in ${x\implies}$ consume $y_j$ and read the left cell.
- Gap in ${y\implies}$ consume $x_i$ and read the cell above.

**Recurrence.** Add the new column's score to its predecessor. Take the maximum.

> [!NOTE]
>
> **Q1. Align `TCAG` (rows) and `ATC` (columns) for maximum score.** *(DP tutorial)*
>
> **Use every letter once, in order. Match 3, mismatch 0, gap 1.**
>
> **Gap sides may alternate. A column must contain at least 1 letter.**
>
> **(a) An optimal alignment can contain a mismatch.**
>
> ❌ Split a mismatch into 2 gap columns. Order stays fixed and ${1+1>0}$.
>
> **(b) Give the update and 1 optimal alignment.**
>
> 1. **State.** $DP[i,j]$ = best prefix score. ${DP[i,0]=i}$, ${DP[0,j]=j}$.
> 2. **Recurrence.** Last column. A pair scores ${s=3}$ or 0, a gap scores 1.
>
>    $$
>    DP[i,j]=\max\begin{cases}
>    DP[i{-}1,j{-}1]+s&\text{pair},\\
>    DP[i{-}1,j]+1&\text{gap in }y,\\
>    DP[i,j{-}1]+1&\text{gap in }x.
>    \end{cases}
>    $$
> 3. **Order.** Increase $i$, then $j$. **Answer.** ${DP[4,3]=9}$.
> 4. **Time.** $O(nm)$ to fill and ${O(n+m)}$ for traceback.
>
> ![Traceback through T and C gives 3 gaps, 2 matches and a total score of 9.](assets/align.svg)
>
> **At C,C**. ${DP[2,3]=\max\{4+3,5+1,5+1\}=7}$. 2 more gaps give **9**.

## 2.5 Graph DP

### 2.5.1 Tree DP

**(a) Independent set and vertex cover definitions**

- An ==**independent set**== contains **no adjacent pair**.
- A ==**vertex cover**== contains **at least 1 endpoint of every edge**.

$S$ is a vertex cover ${\iff V\setminus S}$ is an independent set.

**(b) Maximum-weight independent set**

**Goal.** Maximize total weight. Vertex $v$ has weight $C_v$.

> For each nonroot $v$, only the edge to its parent leaves its subtree.
>

1. **State.** $DP_1(v)$ = best total taking $v$. $DP_2(v)$ = best total skipping $v$.

   At a leaf, ${(DP_1(v),DP_2(v))=(C_v,0)}$.
2. **Recurrence.** Take ${v\implies}$ skip every child. Skip ${v\implies}$ each child is free.

   $$
   \begin{aligned}
   \text{Take }v\quad DP_1(v)&=C_v+\sum_{u\text{ child}}DP_2(u),\\
   \text{Skip }v\quad DP_2(v)&=\sum_{u\text{ child}}\max\{DP_1(u),DP_2(u)\}.
   \end{aligned}
   $$
3. **Order.** Children before parents. **Answer.** $\max\{DP_1(r),DP_2(r)\}$ at root $r$.
4. **Time.** Each edge enters 2 sums ${\implies O(n)}$.

**Traceback.** A selected parent forces a skip. Otherwise take the better state.

**(c) Maximum-weight path**

**State.** $f(v)$ = best downward path weight starting at $v$.

${a_v\ge b_v}$ = the 2 largest child values $f(u)$ after adding 2 zeros.

- **Extend upward.** The parent uses 1 edge at $v$. Only 1 child branch can continue.

  ${\implies f(v)=C_v+a_v}$.
- **Finish with $\boldsymbol{v}$ highest.** Both edges can lead to children.

  $\implies$ best value ${C_v+a_v+b_v}$.

**Order.** Children before parents. **Answer.** ${\max_v(C_v+a_v+b_v)}$ in $O(n)$.

**(d) Maximum-weight connected set**

**Any number of branches** may join at $v$. Each must include its child root.

For $v$ highest, take $C_v$ plus the positive child contributions.

$$
DP[v]=C_v+\sum_{u\text{ child of }v}\max\{0,DP[u]\}.
$$

**Order.** Children before parents. **Answer.** $\max_v DP[v]$. Include 0 if empty is allowed.

> [!NOTE]
>
> **Q1. Collect as many coins as possible from a rooted tree of $\boldsymbol{N}$ vertices.** *(DP problems, tree DP · (c) DPV 6.21 · (d) path variant)*
>
> **Vertex $\boldsymbol{v}$ pays $\boldsymbol{C_v}$. Adjacent vertices cannot both be chosen.**
>
> ![Taking v forbids the 2 children. Skipping it frees both. A path can enter at most 2 child branches.](assets/tree-states.svg)
>
> **(a) Each child need only send the best total in its subtree to the parent.**
>
> ❌ If $v$ is taken, we need each child's best total **excluding that child**.
>
> **Let $\boldsymbol{DP_1(v),DP_2(v)}$ be the subtree optima with and without $\boldsymbol{v}$.**
>
> **(b) Recover the selected vertices.**
>
> 1. At the root choose the better state.
> 2. Skip a child of a selected parent. Otherwise take its better state.
>
> This follows the maximizing terms. 1 visit per vertex takes $O(N)$.
>
> **(c) Find a smallest vertex cover. Adjacent cover vertices are allowed.**
>
> $S$ covers all edges ${\iff V\setminus S}$ is independent.
>
> Set all ${C_v=1}$. Return the complement of a maximum independent set.
>
> ${OPT_{VC}=N-\max\{DP_1(\mathrm{root}),DP_2(\mathrm{root})\}}$.
>
> **(d) Specialize the coin problem to a path $\boldsymbol{1,\ldots,N}$.**
>
> 1. **State.** $DP[i]$ = best total on $1,\ldots,i$. ${DP[-1]=DP[0]=0}$.
> 2. **Recurrence.** Take ${i\implies}$ skip ${i-1}$.
>
>    $$
>    DP[i]=\max\{DP[i-1], C_i+DP[i-2]\}.
>    $$
> 3. **Order.** Increase $i$ from 1 to $N$. **Answer.** $DP[N]$.
> 4. **Time.** $N$ prefixes, 2 choices each ${\implies O(N)}$.
>
> **(e) Find the tree diameter in vertices.**
>
> **Postorder.** $f(v)$ counts vertices on a longest downward path starting at $v$.
>
> Take the 2 largest child values ${a\ge b}$, padding with zeros.
>
> - **Send to parent.** At most 1 branch, ${f(v)=1+a}$.
> - **Highest vertex $\boldsymbol{v}$.** At most 2 branches, ${g(v)=1+a+b}$.
>
> Every path has a unique highest vertex $\implies$ return $\max_v g(v)$ in $O(N)$.

> [!NOTE]
>
> **Q2. Find a maximum-weight connected vertex set in a tree with $\boldsymbol{N}$ vertices.** *(Berkeley CS170 Fall 2019 MT2 Q11)*
>
> **Weights can be negative. The empty set is allowed.**
>
> **(a) Replacing each negative weight by 0 preserves the optimal value.**
>
> ❌ Connecting 2 vertices forces the entire path, including negative weights.
>
> ![The apparent value 40 omits the connecting vertex. Paying its cost gives 30.](assets/tree-neg.svg)
>
> **(b) Give a linear-time fix.**
>
> 1. **State.** $DP[v]$ = best connected weight with $v$ highest. Leaf value $w(v)$.
> 2. **Recurrence.** Skip child $u$ or include $u$ to keep its branch connected.
>
>    $$
>    DP[v]=w(v)+\sum_{u\text{ child of }v}\max\{0,DP[u]\}.
>    $$
> 3. **Order.** Children before parents. **Answer.** $\max\{0,\max_{v\in V} DP[v]\}$.
> 4. **Time.** Each edge enters 1 sum ${\implies O(N)}$.

### 2.5.2 Paths in a DAG

Directed graph, $n$ vertices, $m$ edges, source $s$. Use ${\min\varnothing=\infty}$.

**(a) Shortest and longest paths in a DAG**

**Shortest paths.** Edge weights may be negative.

1. **State.** $\delta(v)$ = shortest distance from $s$ to $v$. ${\delta(s)=0}$.
2. **Recurrence.** Remove the last edge $uv$. The prefix ends at $u$.

   $$
   \delta(v)=\min_{uv\in E}\{\delta(u)+w(u,v)\}\qquad(v\ne s).
   $$
3. **Order.** Topological order. **Answer.** $\delta(v)$ for every $v$.
4. **Time.** 1 visit per vertex and edge ${\implies O(n+m)}$.

**Longest paths.** Replace $\min$ by $\max$ and $\infty$ by $-\infty$.

**(b) Second-shortest paths in a DAG**

Keep the **2 smallest distinct distances** per vertex. Extend both along each edge.

> A third-best prefix has 2 cheaper alternatives with the same last edge.

> [!NOTE]
>
> **Q1. From $\boldsymbol{s}$ find all second-shortest distances in a weighted DAG.** *(DP tutorial)*
>
> **Assume distinct lengths to each vertex. Return $\boldsymbol{\infty}$ for a missing path.**
>
> ![Each candidate extends 1 of the 2 shortest paths to its predecessor.](assets/two-short.svg)
>
> **(a) We only need the second-shortest distance at each predecessor.**
>
> ❌ The second path may extend the **best** prefix to a different predecessor.
>
> **(b) Give a linear-time algorithm.**
>
> 1. **State.** $d_1[v],d_2[v]$ = the 2 smallest distances to $v$.
>
>    Start ${d_1[s]=0}$, all other entries $\infty$.
> 2. **Recurrence.** For each edge $uv$, try both prefixes.
>
>    $$
>    d_1[u]+w(u,v),\qquad d_2[u]+w(u,v).
>    $$
>
>    Keep the 2 smallest among these and the previous $d_1[v],d_2[v]$.
> 3. **Order.** Process $u$ in topological order. **Answer.** $d_2[v]$ for each $v$.
> 4. **Time.** $O(1)$ work per vertex and edge ${\implies O(n+m)}$.
>
> *Proof.* Adding $w(u,v)$ to every prefix keeps the 2 cheaper ones ahead.

### 2.5.3 Bellman–Ford

**(a) At most $\boldsymbol{k}$ edges**

**Shortest paths from $\boldsymbol{s}$.** $n$ vertices, $m$ edges, no reachable negative cycle.

1. **State.** $\delta_k(v)$ = shortest distance from $s$ to $v$ with **at most $\boldsymbol{k}$ edges**.

   ${\delta_0(s)=0}$. All other entries of row 0 are $\infty$.
2. **Recurrence.** Keep the old distance or append 1 edge to row ${k-1}$.

   $$
   \delta_k(v)=\min\begin{cases}
   \delta_{k-1}(v),\\
   \min_{uv\in E}\{\delta_{k-1}(u)+w(u,v)\}.
   \end{cases}
   $$
3. **Order.** Increase $k$ from 1 to ${n-1}$. **Answer.** $\delta_{n-1}(v)$ for every $v$.
4. **Time.** ${n-1}$ rounds, $m$ edges per round ${\implies O(nm)}$ relaxations.

> No reachable negative cycle $\implies$ removing a cycle cannot increase cost.
>
> $\implies$ Some shortest path is simple, using at most ${n-1}$ edges.

**(b) Edge budget variants**

**Both start with ${\boldsymbol{\delta_0(s)=0}}$, ${\boldsymbol{\delta_0(v)=\infty}}$ for ${\boldsymbol{v\ne s}}$.** Read only row ${k-1}$.

- **At most.** Copy row ${k-1}$. Without reachable negative cycles, ${\delta_k(s)=0}$.

  For ${v\ne s}$, copying is optional. Every walk to $v$ has a last edge.
- **Exactly.** Start each new row at $\infty$, including $s$. Require a last edge.

**(c) Exact total cost**

**Positive integer weights.** Let $R_b(v)$ mean that an $s$–$v$ walk costs exactly $b$.

- **Base.** ${R_0(v)\iff v=s}$. Negative costs are impossible.
- **Last edge.** For ${b>0}$, ${R_b(v)\iff\exists uv\in E}$ with $R_{b-w(u,v)}(u)$.

${w(u,v)>0\implies}$ every predecessor lies in an earlier cost row.

**(d) Longest simple path**

**No positive cycle** $\iff$ no negative cycle under $-w$.

$\implies$ Bellman–Ford on $-w$ gives a longest simple path under $w$.

> A nonpositive cycle can be removed without decreasing the path weight.

> [!NOTE]
>
> **Q1. Find shortest distances from $\boldsymbol{s}$ in this directed graph.** *((a–b) Pre-lecture · (c–d) Berkeley CS170 Fall 2013 Final Q4.1, adapted · (e) exact-cost variant)*
>
> ![The walk to u can use 1 edge under an upper bound, but must go through t for exactly 2 edges.](assets/k-edges.svg)
>
> **(a) Memoization alone solves ${\boldsymbol{\delta(v)=\min_{uv\in E}\{\delta(u)+w(u,v)\}}}$.**
>
> ❌ Memoization cannot resolve the cycle between $\delta(u)$ and $\delta(t)$.
>
> **(b) Use at most $\boldsymbol{k}$ edges. Write the equations and solve.**
>
> 1. **State.** $\delta_k(v)$ = shortest distance from $s$ to $v$ with at most $k$ edges.
>
>    ${\delta_k(s)=0}$, ${\delta_0(u)=\delta_0(t)=\infty}$.
> 2. **Recurrence.** Use the last edge. Each entry reads layer ${k-1}$.
>
>    $$
>    \begin{aligned}
>    \delta_k(u)&=\min\{\delta_{k-1}(s)+1,\ \delta_{k-1}(t)+4\},\\
>    \delta_k(t)&=\min\{\delta_{k-1}(s)+3,\ \delta_{k-1}(u)+1\}.
>    \end{aligned}
>    $$
> 3. **Order.** ${k=1,2}$. **Answer.** ${\delta_2(u)=1}$, ${\delta_2(t)=2}$.
> 4. **Time.** For $k$ layers, $km$ edge relaxations.
>
> ![Each column reads the previous column. Starting at s in column 1 still allows the direct edge to u in column 2.](assets/g10-bf-layers.svg)
>
> Positive weights $\implies$ a shortest path is simple. Here ${n-1=2}$.
>
> $$
> \begin{aligned}
> \delta_2(u)&=\min\{0+1,3+4\}=1,\\
> \delta_2(t)&=\min\{0+3,1+1\}=2.
> \end{aligned}
> $$
>
> **(c) Keeping ${\boldsymbol{\delta_k(s)=0}}$ in every layer also works for exactly $\boldsymbol{K}$ edges.**
>
> ❌ Resetting $s$ to 0 lets a walk start late. For ${K=2}$, compare the costs to $u$.
>
> - **At most 2 edges.** ${s\to u}$ costs 1.
> - **Exactly 2 edges.** Only ${s\to t\to u}$ qualifies. Cost ${3+4=7}$.
>
> **(d) Minimize cost from $\boldsymbol{s}$ with exactly $\boldsymbol{K}$ edges. Give the time bound.**
>
> **State.** $D_k(v)$ = least cost from $s$ to $v$ with exactly $k$ edges.
>
> ${D_0(s)=0}$ and ${D_0(v)=\infty}$ for ${v\ne s}$.
>
> $$
> D_k(v)=\min_{uv\in E}\{D_{k-1}(u)+w(u,v)\},\quad\min\varnothing=\infty.
> $$
>
> A last edge is required. None enters $s$ here ${\implies D_k(s)=\infty}$ for ${k>0}$.
>
> 1. Initialize 2 rows in $O(n)$.
> 2. For each new layer, clear $s$ and all edge endpoints to $\infty$.
> 3. Scan edges, reading only the previous row. Return $D_K$.
>
> **Time.** ${O(n+Km)}$. Isolated vertices other than $s$ need no updates.
>
> **Weights are positive integers. No edge limit.**
>
> **(e) Does an $\boldsymbol{s\textbf{–}t}$ walk cost exactly $\boldsymbol{K}$?**
>
> 1. **State.** $R_b(v)$ is true $\iff$ an $s$–$v$ walk costs exactly $b$.
>
>    At ${b=0}$ only $R_0(s)$ is true.
> 2. **Recurrence.** Last edge ${uv\implies}$ the prefix must cost ${b-w(u,v)}$.
>
>    $$
>    R_b(v)=\bigvee_{\substack{uv\in E\\w(u,v)\le b}}R_{b-w(u,v)}(u)
>    \qquad(b>0).
>    $$
> 3. **Order.** Increase $b$. All weights are positive. **Answer.** $R_K(t)$.
> 4. **Time.** ${O(K(n+m))}$ for $K$ layers. Pseudo-polynomial for binary $K$.

> [!NOTE]
>
> **Q2. $\boldsymbol{DP[x,y]}$ is the longest simple path length from $\boldsymbol{x}$ to $\boldsymbol{y}$.** *(Pre-lecture, MIT 6.006)*
>
> **Each edge of the square has length 1 in both directions.**
>
> ![The 2 length-3 parts repeat vertices, while a longest simple s-to-t path has length 2.](assets/path-tests.svg)
>
> **(a) ${\boldsymbol{DP[s,t]=DP[s,x]+DP[x,t]}}$ for some ${\boldsymbol{x\in\{u,v\}}}$.**
>
> ❌ The 2 paths can overlap outside $x$. Here ${3+3>2}$.
>
> A state enforcing simplicity must track which vertices have already been used.
>
> **(b) With no negative cycles, a shortest path may have a suboptimal part.**
>
> ❌ Substitute a cheaper subpath and remove any nonnegative cycles.
>
> $\implies$ A cheaper path between the original endpoints, a contradiction.
>
> **(c) Single-source longest paths in a DAG take ${\boldsymbol{O(n+m)}}$ time.**
>
> ✅ Process vertices in topological order. Each edge is used once.
>
> Set ${DP[s]=0}$, all other entries $-\infty$. For each edge $uv$ out of $u$,
>
> $$
> DP[v]\gets\max\{DP[v],DP[u]+w(u,v)\}.
> $$
>
> **Assume $\boldsymbol{t}$ is reachable from $\boldsymbol{s}$ and no cycle has positive weight.**
>
> **(d) Bellman–Ford on $\boldsymbol{-w}$ finds a longest $\boldsymbol{s\textbf{–}t}$ path.**
>
> ✅ No negative cycle under $-w$. A shortest path can be simple.
>
> Minimizing $-w(P)$ maximizes $w(P)$.

### 2.5.4 All-pairs shortest paths

No negative cycles. Matrix $A$ uses edge weights, ${a_{ii}=0}$, missing edges $\infty$.

**(a) Restrict the number of edges**

1. **State.** $\delta_{ij}^{(k)}$ = shortest distance from $i$ to $j$ with at most $k$ edges.
2. **Recurrence.** Last edge $uj$. Setting ${u=j}$ keeps the old distance since ${a_{jj}=0}$.

   $$
   \begin{aligned}
   \delta_{ij}^{(0)}&=\begin{cases}0&i=j,\\\infty&i\ne j,\end{cases}\\
   \delta_{ij}^{(k)}&=\min_{1\le u\le n}\{\delta_{iu}^{(k-1)}+a_{uj}\}.
   \end{aligned}
   $$
3. **Order.** Increase $k$ from 1 to ${n-1}$. **Answer.** $\delta^{(n-1)}$.
4. **Time.** $n^2$ pairs, ${n-1}$ rounds, $n$ choices of ${u\implies\Theta(n^4)}$.

   Scanning only the edges gives $O(n^2m)$ relaxations over all $n$ sources.

**Min-plus product.** Replace multiplication by addition and addition by $\min$.

No inverse for ${\min\implies}$ Strassen's subtractions do not carry over.

**(b) Floyd–Warshall**

![An optimal simple path avoids k or splits there into 2 parts with smaller intermediate indices.](assets/fw-split.svg)

1. **State.** $d_{ij}^{(k)}$ = shortest distance with intermediate vertices in $\{1,\ldots,k\}$.
2. **Recurrence.** No negative cycle $\implies$ some shortest path visits $k$ at most once.

   Avoid $k$ or split at $k$. Both halves allow intermediate labels only up to ${k-1}$.

   $$
   \begin{aligned}
   d_{ij}^{(0)}&=a_{ij},\\
   d_{ij}^{(k)}&=\min\{\underbrace{d_{ij}^{(k-1)}}_{\text{avoid }k},
   \underbrace{d_{ik}^{(k-1)}+d_{kj}^{(k-1)}}_{\text{use }k}\}.
   \end{aligned}
   $$
3. **Order.** Increase $k$ **outermost**, then scan all pairs. **Answer.** $d^{(n)}$.
4. **Time.** $n$ rounds on $n^2$ pairs ${\implies \Theta(n^3)}$.

**Space.** ${d_{kk}=0\implies}$ row and column $k$ stay fixed. Update 1 matrix in place.

**(c) Negative cycle test**

Initialize ${d_{ii}^{(0)}=\min(0,w(i,i))}$ to include negative self-loops.

$$
\text{Negative cycle}\iff d_{ii}^{(n)}<0\text{ for some }i.
$$

For a particular pair, ${d(i,j)=-\infty}$ $\iff$ a negative cycle lies on an $i$–$j$ walk.

> [!NOTE]
>
> **Q1. Run Floyd–Warshall on a directed graph with $\boldsymbol{n}$ vertices and no loops.** *(Lec 10, MIT 6.046)*
>
> **$\boldsymbol{d_{ij}^{(k)}}$ allows intermediate vertices $\boldsymbol{1,\ldots,k}$.**
>
> **(a) This is equivalent to using at most $\boldsymbol{k}$ edges.**
>
> ❌ $k$ limits intermediate **labels**. Direct edges are legal even at ${k=0}$.
>
> **(b) 1 in-place pass in loop order $\boldsymbol{i,j,k}$ always works.**
>
> ❌ For split $k$, both subpaths must already allow intermediates ${1,\ldots,k-1}$.
>
> When ${(i,j)=(1,2)}$, both $d_{13}$ and $d_{42}$ are still infinite.
>
> $\implies$ Neither ${k=3}$ nor ${k=4}$ finds the route.
>
> ![The only route from 1 to 2 visits 4 then 3.](assets/loop-order.svg)
>
> **(c) $\boldsymbol{k}$ outermost and no negative cycle ${\boldsymbol{\implies}}$ 1 in-place matrix works.**
>
> ✅ Round $k$ reads row and column $k$. Neither changes since ${d_{kk}=0}$.
>
> **(d) A negative diagonal after Floyd–Warshall detects a negative cycle.**
>
> ✅ Negative diagonal $\iff$ negative closed walk $\iff$ negative cycle.
>
> **(e) 1 negative cycle makes every pair's distance unbounded below.**
>
> ❌ ${d(i,j)=-\infty\iff}$ a negative cycle lies on an $i$–$j$ walk.
>
> Repeat that cycle before continuing to $j$.
>
> **(f) Strassen applies directly to the min-plus shortest-path product.**
>
> ❌ Strassen uses subtraction. The operation $\min$ has no inverse.
>
> $$
> (D\otimes A)_{ij}=\min_{u\in V}\{d_{iu}+a_{uj}\}.
> $$

### 2.5.5 Strongest paths

**Strength.** ${b(P)=\min_{e\in P}w(e)}$. Maximize $b(P)$.

**(a) All pairs by Floyd–Warshall**

**All pairs in $\boldsymbol{\Theta(n^3)}$.** Start with edge strengths. Diagonal $\infty$, missing edges $-\infty$.

**Order.** Increase $k$ outermost. For each $i,j$,

$$
D[i,j]\gets\max\{D[i,j],\underbrace{\min\{D[i,k],D[k,j]\}}_{\text{via }k}\}.
$$

**(b) Single source by Dijkstra**

Initialize ${D[s]=\infty}$, other labels $-\infty$. Use a max-heap.

1. Extract $u$ of maximum label.
2. For each unextracted neighbor $v$, update $D[v]$ and its key.

   $$
   D[v]\gets\max\{D[v],\min(D[u],w(u,v))\}.
   $$

> *Proof.* Let $u$ be the first wrong extraction. Every finite label is a path strength.
>
> On a path to $u$ of strength ${b>D[u]}$, let $xy$ be the first exit from the settled set.
>
> ![A path stronger than the label of u must first leave the extracted set. Its first queued vertex y already has label at least b.](assets/first-exit.svg)
>
> 1. The prefix to $x$ has strength $\ge b$. Correct extraction gives ${D[x]\ge b}$.
> 2. Relaxing $xy$ gave ${D[y]\ge\min\{D[x],w(x,y)\}\ge b>D[u]}$.
>
> $\implies$ Queued $y$ outranks $u$, contradicting the choice of $u$.

**Time.** Binary heap, ${O((n+m)\log n)}$.

**(c) Undirected graph by a maximum spanning tree**

**Every $\boldsymbol{s}$–$\boldsymbol{t}$ path in a maximum spanning tree is a strongest $\boldsymbol{s}$–$\boldsymbol{t}$ path.**

> Negate weights. An MST path minimizes its largest edge.
>
> $$
> \min_{P:s\to t}\max_{e\in P}(-w(e))=-\max_{P:s\to t}\min_{e\in P}w(e).
> $$

> [!NOTE]
>
> **Q1. Each edge has strength ${\boldsymbol{w(e)>0}}$. A path is as strong as its weakest edge.** *(Berkeley CS170 Fall 2019 Final Q16.1 and variants)*
>
> **Find the greatest path strength for each pair.**
>
> ![The last edge of strength 1 limits both paths, despite the stronger direct prefix.](assets/widest.svg)
>
> **(a) Every subpath of a strongest path is strongest.**
>
> ❌ Improving 1 part may leave the path's weakest edge unchanged.
>
> Here both prefixes end at $x$. The final edge $xj$ limits both paths to 1.
>
> **(b) Adapt Floyd–Warshall.**
>
> 1. **State.** $D[i,j]$ = best strength with intermediate labels $\le k$.
>
>    Start with edge strengths, $-\infty$ for missing edges, $\infty$ on the diagonal.
> 2. **Recurrence.** Join subpaths by $\min$. Choose between routes by $\max$.
>
>    $$
>    D[i,j]\gets\max\{D[i,j],\min\{D[i,k],D[k,j]\}\}.
>    $$
> 3. **Order.** Increase $k$ outermost. **Answer.** $D$ after $n$ rounds.
> 4. **Time.** $n$ rounds on $n^2$ pairs ${\implies\Theta(n^3)}$.
>
> *Proof.* Improving a subpath or removing a cycle cannot lower the minimum.
>
> **(c) Undirected graph. A maximum spanning tree gives strongest paths.**
>
> ✅ Remove a weakest edge $e$ on the tree path from $s$ to $t$.
>
> ![Any alternative path uses a crossing edge between the 2 sides of the tree after removing e.](assets/tree-limit.svg)
>
> $T$ maximum ${\implies e}$ is heaviest across the cut of ${T-e}$.
>
> Every $s$–$t$ path crosses that cut $\implies$ strength $\le w(e)$.
>
> **(d) A single source permits a modified Dijkstra algorithm.**
>
> ✅ **Max-heap.** ${D[s]=\infty}$, other labels $-\infty$. Extract a maximum-label $u$.
>
> Relax each edge $uv$ to a queued vertex, ${D[v]\gets\max\{D[v],\min(D[u],w(uv))\}}$.
>
> Extending a path cannot increase its strength. **Time.** ${O((n+m)\log n)}$.
>
> **(e) Equivalently, minimize the largest reciprocal edge strength.**
>
> ✅ For any nonempty path $P$ with **positive** edge strengths,
>
> $$
> \max_{e\in P}\frac1{w(e)}=\frac1{\min_{e\in P}w(e)}.
> $$
>
> Set ${d[s]=0}$, others $\infty$. Extract minimum. More edges cannot lower the max.
>
> $$
> d[v]\gets\min\left\{d[v],\max\left\{d[u],\frac1{w(uv)}\right\}\right\}.
> $$
>
> For reachable ${v\ne s}$, return $\frac{1}{d[v]}$.

### 2.5.6 TSP by subset DP

**Hamiltonian cycle.** Visit every vertex once and return to the start.

==**Traveling salesman problem (TSP)**==. Find a **cheapest Hamiltonian cycle**.

Missing edges cost $\infty$.

**(a) Exact TSP**

![The endpoint j is removed. Try all possible preceding cities in the smaller set.](assets/g10-ham-path-w.svg)

1. **State.** ${DP[1\to j,S]}$ = minimum cost from 1 to $j$ visiting exactly $S$ once.

   ${1,j\in S,\ j\ne1}$. The next city must lie outside $S$.
2. **Recurrence.** Remove the last edge $ij$. The prefix visits ${R=S\setminus\{j\}}$.

   $$
   \begin{aligned}
   DP[1\to j,\{1,j\}]&=w(1,j),\\
   DP[1\!\to\! j,S]&=\min_{i\in R\setminus\{1\}}
   \{DP[1\!\to\! i,R]+w(i,j)\}.
   \end{aligned}
   $$

   Use the second line for ${|S|>2}$. Close the tour only when ${S=V}$.
3. **Order.** Increase $|S|$. **Answer.** ${\min_{j\ne1}\{DP[1\to j,V]+w(j,1)\}}$.
4. **Time.** $O(n2^n)$ states, $O(n)$ predecessors per state ${\implies O(n^2 2^n)}$.

**Traceback.** Save the minimizing $i$. From the best $j$, remove 1 city per step.

**(b) Lower bound for an undirected tour**

**Undirected tour, ${\boldsymbol{n\ge3}}$.** Let $b_v$ sum the 2 lightest edges incident to $v$.

$$
2OPT\ge\sum_{v\in V} b_v.
$$

> Every tour uses 2 edges at $v$. Summing their costs counts each edge twice.

**(c) Optional stops**

The last edge may close the tour from **any** visited set.

Profit = earnings minus travel costs. Include the empty set when maximizing.

> [!NOTE]
>
> **Q1. Find a cheapest tour of $\boldsymbol{n}$ cities from $\boldsymbol{A}$ by subset DP.** *(CSC 4120 Lec 10, TSP)*
>
> **Visit each city exactly once before returning to $\boldsymbol{A}$.**
>
> **(a) We can replace the visited set $\boldsymbol{S}$ by its size $\boldsymbol{|S|}$.**
>
> ❌ The legal next cities are ${V\setminus S}$. Store the **visited set** $S$ and endpoint $j$.
>
> **(b) The DP is polynomial because it avoids checking ${\boldsymbol{(n-1)!}}$ orders.**
>
> ❌ Fix ${j\ne A}$. Each of the other ${n-2}$ cities can be in or out of $S$.
>
> ${\implies 2^{n-2}}$ sets per endpoint, $O(n)$ predecessors each, $O(n^2 2^n)$ total.
>
> **(c) The recurrence requires the triangle inequality.**
>
> ❌ Try every last edge. No shortcut is needed.
>
> Missing edges cost $\infty$. ${OPT<\infty\iff}$ a Hamiltonian cycle exists.

> [!NOTE]
>
> **Q2. Find a cheapest tour from $\boldsymbol{A}$ in the graph below.** *(Lec 10, TSP instance · (a,c) variants)*
>
> ![5 cities with their 10 undirected distances.](assets/dp-tour.svg)
>
> **(a) Obtain a lower bound without listing tours.**
>
> **Lower bound 10**. Each city needs 2 incident edges.
>
> Sum the 2 smallest weights per city. Each tour edge counts at both endpoints.
>
> $$
> 2\,OPT\ge\underbrace{2(1+2)}_{A,D}
> +\underbrace{2(2+2)}_{B,C}
> +\underbrace{2+3}_{E}=19.
> $$
>
> ${\implies OPT\ge\lceil19/2\rceil=10}$ since all edge weights are integers.
>
> **(b) Match the bound.**
>
> 1. Take $E$'s 2 cheapest edges $EC,EB$ and the cheapest edge $AD$.
> 2. Join $C$ to $A$ and $B$ to $D$ for ${2+2}$ to close a single cycle.
>
> $$
> A,D,B,E,C,A\qquad 1+2+3+2+2=10.
> $$
>
> **(c) Remove $\boldsymbol{D}$. Compute a tour by subset DP.**
>
> **Column $\boldsymbol{j}$** fixes the last city. In row ${S\setminus\{j\}}$ minimize column $i$ plus $w(i,j)$.
>
> ![To end at C in ABCE, look up B and E in the row ABE and add the last edge.](assets/tour-dp.svg)
>
> **Return to $\boldsymbol{A}$** from $B,C,E$ respectively. ${\min\{7+2,7+2,7+4\}=9}$.
>
> An optimum is $A,B,E,C,A$.

> [!NOTE]
>
> **Q3. Start and end at home 0. Visit any subset of $\boldsymbol{n}$ sales once each.** *(DPV 6.16)*
>
> **Maximize earnings $\boldsymbol{v_j}$ per visit minus travel costs $\boldsymbol{w(i,j)}$.**
>
> **(a) The cheapest tour through all sales maximizes net profit.**
>
> ❌ A visit can cost more than it pays. Staying home earns 0.
>
> **(b) Adapt the subset recurrence.**
>
> 1. **State.** ${DP[0\to j,S]}$ = best profit visiting exactly $S$ and ending at $j$.
>
>    $S$ contains only sales. The return home is still unpaid.
> 2. **Recurrence.** Remove $j$. If ${R=S\setminus\{j\}}$ is empty, come from home.
>
>    $$
>    \begin{aligned}
>    &DP[0\to j,\{j\}]=v_j-w(0,j),\\
>    &DP[0\to j,S]\quad (|S|>1)\\
>    &\qquad =v_j+\max_{i\in R}\{DP[0\to i,R]-w(i,j)\}.
>    \end{aligned}
>    $$
> 3. **Order.** Increase $|S|$. **Answer.** Close every candidate tour. Allow no visits.
>
>    $$
>    \max\left\{0,\ \max_{\substack{S\subseteq\{1,\ldots,n\}\\j\in S}}
>    \{DP[0\to j,S]-w(j,0)\}\right\}.
>    $$
> 4. **Time.** $O(n2^n)$ states, $O(n)$ predecessors per state ${\implies O(n^2 2^n)}$.
>
> **Traceback.** If profit is positive, follow predecessors. Remove $j$ each time.
>
> Reverse the order and add home at both ends.

## 2.6 Counting and decisions

### 2.6.1 Counting outcomes

**Existence.** OR over feasible choices. AND over the parts required by each choice.

**Counting.** Split by the last decision. Count each outcome exactly once.

- Mutually exclusive cases $\implies$ add their counts.
- Any left choice can pair with any right choice $\implies$ multiply.

**Probability.** Split by the next outcome ${i\in I}$, of probability $p_i$.

$$
\Pr[\text{success}]=\sum_{i\in I} p_i\Pr[\text{success}\mid i].
$$

> [!NOTE]
>
> **Q1. Count binary strings of length $\boldsymbol{n}$ without consecutive 1s.** *(DP tutorial)*
>
> 1. **State.** $c_i$ = number of valid strings of length $i$. ${c_0=1}$, ${c_1=2}$.
> 2. **Recurrence.** ${i\ge2\implies}$ the string ends in either 0 or 01.
>
>    $$
>    c_i=\underbrace{c_{i-1}}_{\text{append 0}}+\underbrace{c_{i-2}}_{\text{append 01}}.
>    $$
> 3. **Order.** Increase $i$ from 2 to $n$. Keep 2 counts. **Answer.** $c_n$.
> 4. **Time.** $O(n)$ additions. Counts have $O(n)$ bits ${\implies O(n^2)}$ bit time.

> [!NOTE]
>
> **Q2. 2 teams play independent fair games until a team reaches $\boldsymbol{n}$ wins.** *(HW9, DPV 6.15)*
>
> **Find A's win probability at score $\boldsymbol{(i,j)}$.**
>
> 1. **State.** $P(i,j)$ = probability A wins the series from score $(i,j)$.
>
>    ${P(n,j)=1}$ for ${j<n}$. ${P(i,n)=0}$ for ${i<n}$.
> 2. **Recurrence.** Condition on who wins the next game.
>
>    $$
>    P(i,j)=\tfrac12 P(i+1,j)+\tfrac12 P(i,j+1).
>    $$
> 3. **Order.** Decrease ${i+j}$. **Answer.** $P(i,j)$ at the given score.
> 4. **Time.** $O(n^2)$ scores, $O(1)$ per score ${\implies O(n^2)}$.
>
> At ${(n-1,n-3)}$, A loses only by losing 3 straight. ${P=1-(\frac12)^3=\frac78}$.

> [!NOTE]
>
> **Q3. Toss $\boldsymbol{n}$ independent coins with head probabilities $\boldsymbol{p_i}$.** *(DPV 6.10)*
>
> **Find the probability of exactly $\boldsymbol{k}$ heads.**
>
> 1. **State.** $P(i,j)$ = probability of $j$ heads among the first $i$ tosses.
>
>    ${P(0,0)=1}$. Impossible counts give 0.
> 2. **Recurrence.** A head needs ${j-1}$ earlier heads. A tail needs $j$.
>
>    $$
>    \begin{aligned}
>    P(i,j)={}&p_iP(i-1,j-1)\\
>    &+(1-p_i)P(i-1,j).
>    \end{aligned}
>    $$
> 3. **Order.** Increase $i$. Keep ${0\le j\le k}$. **Answer.** $P(n,k)$.
> 4. **Time.** $n$ rows, ${k+1}$ entries each ${\implies O(n(k+1))}$.

### 2.6.2 Minimax

**Worst case.** Fix your move first. Take the worst outcome for that move.

$$
\begin{aligned}
\text{Pots of gold}\quad&\max_{\text{my move}}\min_{\text{reply}}\text{my payoff},\\
\text{Egg dropping}\quad&\min_{\text{floor}}\max_{\text{break, survive}}\text{trials}.
\end{aligned}
$$

> [!NOTE]
>
> **Q1. An egg survives up to ${\boldsymbol{f\in\{0,\ldots,n\}}}$ and breaks above it.** *(Stanford CS161 HW7)*
>
> **With $\boldsymbol{k}$ eggs, determine $\boldsymbol{f}$ and minimize the worst-case number of drops.**
>
> 1. **State.** $DP[n,k]$ = fewest drops in the worst case for $n$ floors and $k$ eggs.
>
>    ${DP[0,k]=0}$. With 1 egg, a break prevents further tests.
>
>    $\implies$ Test from the bottom up. ${DP[n,1]=n}$.
> 2. **Recurrence.** Drop at floor $x$. A break costs 1 egg. Surviving keeps all $k$.
>
>    $$
>    \begin{aligned}
>    D(x)&=\max\begin{cases}
>    DP[x-1,k-1]&\text{break},\\
>    DP[n-x,k]&\text{survive}.
>    \end{cases}\\
>    DP[n,k]&=1+\min_{1\le x\le n} D(x).
>    \end{aligned}
>    $$
> 3. **Order.** Increase floor count. **Answer.** $DP[n,k]$.
> 4. **Time.** $O(nk)$ states, at most $n$ floors each ${\implies O(n^2 k)}$.

### 2.6.3 MDPs

**(a) Bellman equation**

==**Markov decision process (MDP)**==. States $S$, actions $A$, goals ${G\subseteq S}$.

Stop at a goal with value 0.

At ${s\notin G}$, collect ${R(s)<0}$. Action $a$ leads to $s'$ with probability $T(s,a,s')$.

**Stationary policy** ${\pi:S\to A}$. The same state always gets the same action.

$V^*(s)$ = maximum expected total reward until a goal is reached.

Choose the action **before** observing $s'$.

$$
V^*(s)=R(s)+\max_{a\in A}
\underbrace{\sum_{s'\in S}T(s,a,s')V^*(s')}_{\text{expectation for this action}}.
$$

**(b) Finite horizons**

A transition may return to $s$. Add **moves left** so each move drops 1 row.

1. **State.** $V_k^*(s)$ = best expected total reward with $k$ moves left.

   ${V_0^*(s)=0}$ and ${V_k^*(g)=0}$ for every goal $g$.
2. **Recurrence.** At a nongoal state, choose 1 action and average over its outcomes.

   $$
   V_k^*(s)=R(s)+\max_{a\in A}\sum_{s'\in S}T(s,a,s')V_{k-1}^*(s').
   $$

3. **Order.** Increase $k$ from 1 to $K$. **Answer.** $V^*_K$. Save 1 action per state and round.
4. **Time.** For dense transitions, $O(K|S|^2|A|)$.

**(c) Value iteration**

**Stopping rule.** ${\max_{s\in S}|V_k^*(s)-V_{k-1}^*(s)|\le\varepsilon}$.

❌ The remaining error must be $\le\varepsilon$. This test bounds only the last change.

**Nonpositive rewards** ${\implies V_k^*(s)\le V_{k-1}^*(s)}$.

> Truncating an optimal $k$-move policy drops a nonpositive reward.

**(d) Cost of $\boldsymbol{K}$ rounds**

$$
K\cdot\underbrace{|S|}_{\text{states}}
\cdot\underbrace{|A|}_{\text{actions}}
\cdot\underbrace{|S|}_{\text{outcomes}}
=K|S|^2|A|.
$$

${K|S|^2|A|=O(|S|^3|A|)\iff K=O(|S|)}$.

**(e) Deterministic and random transitions**

Take reward $-1$ per move.

- **Deterministic.** A shortest route to a reachable goal is simple.

  ${\implies -V_k^*(s)}$ equals the distance for ${k\ge |S|-1}$.

- **Random.** At $s$, reach a goal with probability ${p\in(0,1)}$, else stay.

  **Remaining error** = decrease on the next iteration divided by $p$.

  $$
  \begin{aligned}
  V_k^*(s)-V_{k+1}^*(s)&=\Pr(\text{move }k+1\text{ needed})\\
  &=(1-p)^k,\\
  V_k^*(s)-V^*(s)&=\sum_{j=k}^{\infty}(1-p)^j=\frac{(1-p)^k}{p}.
  \end{aligned}
  $$

> [!NOTE]
>
> **Q1. $\boldsymbol{V_k^*(s)}$ is the best expected total reward with $\boldsymbol{k}$ actions left.** *(DP tutorial and variants)*
>
> **Stop at a goal or at the horizon. Goal reward 0, other rewards negative.**
>
> **(a) The maximum over actions can move inside the sum over outcomes.**
>
> ❌ Pick an action **before** seeing the outcome. Maximize its expectation.
>
> **(b) ${\boldsymbol{V_k^*(s)\le V_{k-1}^*(s)}}$.**
>
> ✅ Stop 1 step early. Dropping a nonpositive reward can only increase the total.
>
> **(c) Maximizing the chance of staying on a shortest route is optimal.**
>
> ❌ Maximize **expected reward**. A rare, costly detour can dominate.
>
> **Moves are deterministic and pay $\boldsymbol{-1}$ each. A goal is reachable.**
>
> **(d) For ${\boldsymbol{k\ge |S|-1}}$, $\boldsymbol{-V_k^*(s)}$ equals the shortest distance to a goal.**
>
> ✅ Each move costs 1. A simple shortest route uses at most ${|S|-1}$ moves.

## 2.7 Knapsack

### 2.7.1 0/1 knapsack

==**0/1 knapsack**==. Item $i$ has size ${s_i>0}$, value ${v_i>0}$ and **1 copy**.

**Goal.** Maximize ${v(I)=\sum_{i\in I}v_i}$ subject to ${s(I)=\sum_{i\in I}s_i\le S}$.

**(a) DP by capacity**

**Input.** Integer sizes and capacity $S$. Values may be nonintegral.

1. **State.** $DP[i,X]$ = maximum value from items $1,\ldots,i$ in capacity $X$.

   ${DP[0,X]=0}$ for ${X\ge0}$. Negative capacity gives $-\infty$.
2. **Recurrence.** Skip $i$ or take it once. Either choice leaves items ${1,\ldots,i-1}$.

   $$
   DP[i,X]=\max\begin{cases}
   DP[i-1,X]&\text{skip},\\
   DP[i-1,X-s_i]+v_i&\text{take}.
   \end{cases}
   $$
3. **Order.** Increase $i$ and $X$. Either may be outermost. **Answer.** $DP[n,S]$.
4. **Time.** $n$ rows, ${S+1}$ columns, $O(1)$ per cell ${\implies\Theta(nS)}$ for ${S\ge1}$.

> *Replacement argument.* Fix the choice for $i$ in an optimum.
>
> 1. **Feasibility.** Refill the remaining space optimally with items ${1,\ldots,i-1}$.
> 2. **Value.** The contribution of $i$ is fixed. A better remainder improves the total.

**Only the base row changes.**

- **At most $\boldsymbol{X}$.** ${DP[0,X]=0}$ for ${X\ge0}$.
- **Exactly $\boldsymbol{X}$.** ${DP[0,0]=0}$. For ${X>0}$, ${DP[0,X]=-\infty}$.

Exact load $S$ is feasible ${\iff DP[n,S]>-\infty}$.

**(b) DP by value**

**Input.** Integer values. Sizes may be nonintegral. Set ${V=\sum_{i=1}^nv_i}$.

1. **State.** $M[i,v]$ = minimum size from items $1,\ldots,i$ for value **at least $\boldsymbol{v}$.**

   ${M[i,v]=0}$ for ${v\le0}$. ${M[0,v]=\infty}$ for ${v>0}$.
2. **Recurrence.** Skip $i$ or take it once. Taking it reduces the target by $v_i$.

   $$
   M[i,v]=\min\begin{cases}
   M[i-1,v]&\text{skip},\\
   M[i-1,v-v_i]+s_i&\text{take}.
   \end{cases}
   $$
3. **Order.** Increase $i$ and $v$. **Answer.** Scan row $n$ from right to left.

   ${M[n,v]\le S\iff}$ value at least $v$ fits. Return the first such $v$.
4. **Time.** $n$ rows, ${V+1}$ columns ${\implies\Theta(nV)}$.

**(c) Choosing the columns**

**Integer sizes and values.** Choose the shorter row. 2 rows give the **value**.

- **Capacity columns.** $0,\ldots,S'$ where ${S'=\min(S,\sum_i s_i)}$. Space $O(S')$.
- **Value columns.** $0,\ldots,V$ where ${V=\sum_i v_i}$. Space $O(V)$.

**Fill 1 cell.** Skip copies the entry above. Take reads **row ${\boldsymbol{i-1}}$**.

- **Capacity $\boldsymbol{X}$.** Go left $s_i$, add $v_i$, keep the **max**. Omit if ${X<s_i}$.
- **Target $\boldsymbol{v}$.** Go left $v_i$, add $s_i$, keep the **min**. Stop at column 0 if ${v\le v_i}$.

**Fill 1 row.** Shift the previous row **right** to align the take candidates.

**Traceback** in $O(n)$ with the **full table**. Move up 1 row per item.

Start at $(n,S')$ for capacity or $(n,OPT)$ for value.

1. **Skip** if the current entry equals the one above. This resolves ties.
2. **Take** otherwise. Move left by $s_i$ or $v_i$, stopping at column 0.

> [!IMPORTANT]
>
> **Example. Read the same item in both tables**
>
> ![Capacity columns move left by size and add value. Target columns move left by value and add size.](assets/knap-columns.svg)
>
> For ${(s_i,v_i)=(3,5)}$, the take candidate reads row ${i-1}$.
>
> - **Capacity 4.** Read column ${4-3=1}$. Add 5 to the value.
> - **Target 6.** Read column ${6-5=1}$. Add 3 to the size.

> [!NOTE]
>
> **Q1. Capacity 4. Items ${\boldsymbol{(s_i,v_i)=(2,1),(2,1),(3,5)}}$, each available once.** *(Lec 11.2, capacity and value DPs)*
>
> **(a) Each column sets a capacity. Find the largest value.**
>
> **Item 2.** Shift row 1 right by 2 and add 1. Keep the larger entry in each column.
>
> ![For item 2, the shifted row starts at capacity 2 with the old entry at 0 plus 1.](assets/shift-max.svg)
>
> $$
> \begin{aligned}
> DP[2,2]&=\max\{1,0+1\}=1 &&\text{tie},\\
> DP[3,4]&=\max\{2,0+5\}=5 &&\text{take item 3}.
> \end{aligned}
> $$
>
> **Optimum 5.** Item 3 alone. Its predecessor is ${DP[2,4-3]=0}$.
>
> **(b) Index by target value instead. Find the largest target that fits.**
>
> **Item 3.** Shift row 2 right by 5 and add 3. Keep the smaller size in each column.
>
> For targets 1 through 5, item 3 alone suffices. Its take candidate is 3.
>
> ![Column 5 costs size 3. Column 6 requires size 5 and is infeasible at capacity 4.](assets/knap-value.svg)
>
> $$
> \begin{aligned}
> M[3,2]&=\min\{4,3+0\}=3 &&\text{item 3 alone},\\
> M[3,6]&=\min\{\infty,3+2\}=5 &&\text{need 1 more}.
> \end{aligned}
> $$
>
> **Optimum 5.** ${M[3,5]=3\le4<M[3,6]=5}$.
>
> **(c) Both methods require integer sizes and values.**
>
> ❌ Only the column index needs integer steps. The other quantity is added.

### 2.7.2 Unlimited copies

**Input.** Positive integer sizes, integer capacity $S$, unlimited copies of each type.

**(a) DP by capacity**

1. **State.** $DP[X]$ = maximum value in capacity $X$. ${DP[0]=0}$.
2. **Recurrence.** Leave 1 unit unused or take a fitting type $i$ last.

   All types remain available $\implies$ no item index is needed. Use ${\max\varnothing=-\infty}$.

   $$
   DP[X]=\max\begin{cases}
   DP[X-1],\\
   \displaystyle\max_{i:s_i\le X}\{DP[X-s_i]+v_i\}.
   \end{cases}
   $$
3. **Order.** Increase $X$ from 1 to $S$. **Answer.** $DP[S]$.
4. **Time.** $S$ columns, $n$ types each ${\implies O(nS)}$ time and $O(S)$ space.

**(b) Longest path in a DAG**

**Packing of value $\boldsymbol{v}$ in capacity $\boldsymbol{X}$ ${\boldsymbol{\iff}}$ a path of weight $\boldsymbol{v}$ from 0 to $\boldsymbol{X}$.**

- **Leave space unused.** ${X-1\to X}$, weight 0.
- **Take type $\boldsymbol{i}$.** ${X-s_i\to X}$, weight $v_i$ for ${X\ge s_i}$.

All edges increase capacity $\implies$ a DAG. $DP[X]$ gives the longest path weight.

> [!NOTE]
>
> **Q1. Maximize value in capacity 10.** *(DPV Section 6.4, Lec 11.2)*
>
> **Items $\boldsymbol{(s_i,v_i)}$ are $\boldsymbol{(6,30),(3,14),(4,16),(2,9)}$.**
>
> **(a) Find the optimum with 1 copy each.**
>
> **46** with items 1 and 3.
>
> *From $DP[4,10]$*, expand only the required cells.
>
> **Row 1.** Item 1 gives 30 if ${X\ge6}$, otherwise 0.
>
> ![Expand only the needed skip and take branches. Green traces 1 optimum.](assets/knap-tree.svg)
>
> $$
> \begin{aligned}
> DP[3,10]&=\max\{44,16+30\}=46,\\
> DP[3,8]&=\max\{30,16+14\}=30,\\
> DP[4,10]&=\max\{46,9+30\}=46.
> \end{aligned}
> $$
>
> **Traceback.** Skip 4, take 3. With 6 left, skip 2 and take 1.
>
> **(b) Find the optimum with unlimited copies.**
>
> **48** with item 1 and 2 copies of item 4.
>
> Fill left to right. Each type reads the best value $s_i$ columns left and adds $v_i$.
>
> Take the largest candidate, including the previous column's best.
>
> ![Green candidates maximize each column. The bottom row supplies all later columns.](assets/unlimited.svg)
>
> **Traceback.** At ${X=10}$, items 1 and 4 tie, ${30+18=9+39}$. Choose 1.
>
> $$
> 10\xrightarrow{\text{item 1}}4
> \xrightarrow{\text{item 4}}2
> \xrightarrow{\text{item 4}}0,\qquad
> 30+9+9=48.
> $$

### 2.7.3 Capacity scan order

**1 array, items outermost.** Start with zeros. Update every ${X\ge s_i}$ once per item.

$$
DP[X]\gets\max\{DP[X],DP[X-s_i]+v_i\}.
$$

![A downward pass reads the previous row. An upward pass reads an updated cell in the current row.](assets/knap-dep.svg)

- **0/1.** Need the **old** ${DP[X-s_i]}$ without $i$ $\implies$ scan **down** from $S$.
- **Unlimited.** Need the **new** ${DP[X-s_i]}$ allowing $i$ $\implies$ scan **up** from $s_i$.

> [!NOTE]
>
> **Q1. 0/1 knapsack with 1 item ${\boldsymbol{(s_1,v_1)=(1,1)}}$ and capacity 2.** *(Pre-lecture, adapted)*
>
> ![Scanning down reads an old 0. Scanning up reads the new value 1, using the same item 2 times.](assets/capacity-order.svg)
>
> **(a) Both indices increase. Either loop may be outermost in the full table.**
>
> ✅ Each dependency lies 1 row up and in the same or an earlier column.
>
> **(b) This recurrence computes the 0/1 optimum.**
>
> $$
> DP[0]=0,\qquad DP[X]=\max_{i:s_i\le X}\{v_i+DP[X-s_i]\}.
> $$
>
> ❌ ${DP[X-s_i]}$ can use $i$ again. This solves **unlimited** knapsack.
>
> **(c) With items outermost, increasing $\boldsymbol{X}$ is safe for 0/1 knapsack.**
>
> ❌ Increasing $X$ reuses item 1. ${DP[1]=1\implies DP[2]=2}$ is impossible.
>
> Decreasing $X$ reads the **old** ${DP[1]=0}$, giving the correct ${DP[2]=1}$.
>
> **(d) For maximization it is safe to return 0 at negative capacities.**
>
> ❌ An oversized item could win. Omit the take term or use $-\infty$.

> [!NOTE]
>
> **Q2. $\boldsymbol{DP[X]}$ is the best value for unlimited copies at capacity ${\boldsymbol{X\le S}}$.** *((a–b) Berkeley CS170 Fall 2018 MT2 Q2b · (c) Lec 11.2)*
>
> **Add an unlimited type of size ${\boldsymbol{s>0}}$ and value $\boldsymbol{v}$.**
>
> **(a) Using ${\boldsymbol{v+DP[X-s]}}$ with the old table allows unlimited copies.**
>
> ❌ Old ${DP[X-s]}$ uses 0 new copies ${\implies v+DP[X-s]}$ uses 1.
>
> **(b) 1 increasing pass updates the optimum in $\boldsymbol{O(S)}$.**
>
> ✅ **Unlimited copies** $\implies$ read the updated entry at ${X-s}$.
>
> Keep ${DP'[X]=DP[X]}$ for ${X<s}$. For ${X=s,\ldots,S}$,
>
> $$
> DP'[X]=\max\{\underbrace{DP[X]}_{\text{0 new copies}},
> \underbrace{v+DP'[X-s]}_{\text{at least 1}}\}.
> $$
>
> **(c) The value is a longest-path distance in a DAG.**
>
> ✅ Use capacity vertices $0,\ldots,S$. Edges increase capacity.
>
> - Take type $i$. Add ${X-s_i\to X}$ of weight $v_i$ when ${s_i\le X}$.
> - Leave 1 unit unused. Add ${X-1\to X}$ of weight 0.
>
> ![Each edge adds a fitting item or a unit of unused space.](assets/g112q-rep-e.svg)
>
> **Packing of value $\boldsymbol{v}$ in capacity $\boldsymbol{X}$ ${\boldsymbol{\iff}}$ a path of weight $\boldsymbol{v}$ from 0 to $\boldsymbol{X}$.**
>
> - ${(\Rightarrow)}$ Add 1 edge per item. Fill unused space with zero-weight edges.
> - ${(\Leftarrow)}$ Take the items on the path. Their sizes sum to at most $X$.

### 2.7.4 Binary input size

**(a) Binary encoding**

==**Pseudo-polynomial**==. Polynomial in the input length and **numeric magnitudes.**

❌ ${O(nS)\implies}$ polynomial time with binary input.

> $S$ uses ${\Theta(\log(S+1))}$ bits $\implies$ the row length can be exponential.

**(b) Sizes encoded in $\boldsymbol{a}$ bits**

**$\boldsymbol{a}$-bit sizes** $\implies$ **$\boldsymbol{O(n^2 2^a)}$ time** for 0/1 knapsack.

> No packing needs more than $\sum_i s_i$ space. Cap $S$ at this sum.
>
> ${s_i<2^a\implies n\min(S,\sum_i s_i)\le n\sum_i s_i<n^2 2^a}$.

**(c) Polynomial cases**

✅ **Unary capacity.** The input already contains $S$ symbols.

✅ **Bounded integers.** For fixed $c$, either bound gives $O(n^{c+2})$ time.

1. **Sizes.** ${(\forall i,\ s_i\le n^c)\implies \sum_i s_i\le n^{c+1}}$. Cap $S$ at $\sum_i s_i$.
2. **Values.** ${(\forall i,\ v_i\le n^c)\implies V=\sum_i v_i\le n^{c+1}}$.

> [!NOTE]
>
> **Q1. Start at $\boldsymbol{(0,S)}$. Stop at row $\boldsymbol{n}$ and skip negative capacities.** *(MIT 6.006 Fall 2011 Final Q7, adapted)*
>
> Memoize each finished state $(i,X)$, with $O(1)$ work per state.
>
> **Input.** ${x_i\in\{0,\ldots,S\}}$ for ${0\le i<n}$.
>
> **(a) With ${\boldsymbol{(i+1,X),(i+1,X-x_i)}}$ as children, time is polynomial.**
>
> ❌ ${n(S+1)}$ nonterminal states give a **pseudo-polynomial** bound.
>
> **Distinct sums.** Let ${x_i=2^i}$, ${S=2^n-1}$. Input length $\Theta(n^2)$.
>
> Each subset of the first ${n-1}$ items has a distinct binary sum.
>
> $\implies$ Row ${n-1}$ alone has $2^{n-1}$ reachable capacities.
>
> **(b) Children ${\boldsymbol{(i+1,S),(0,X-x_i)}}$. Recursion terminates for ${\boldsymbol{n\ge2}}$.**
>
> ❌ A cycle revisits an **unfinished** state. Its result is still missing.
>
> ![The call from row 1 subtracts x1 but resets the row. The next call restores the capacity and returns to row 1.](assets/memo-cycle.svg)
>
> **(c) With children ${\boldsymbol{(i+1,X)}}$ and ${\boldsymbol{(i+1,0)}}$, the time drops to $\boldsymbol{O(n)}$.**
>
> ✅ Only capacities $S$ and 0 are reachable in each row.

> [!NOTE]
>
> **Q2. 0/1 knapsack with positive binary integers. Count arithmetic operations.** *(Lec 11.2, Stanford online)*
>
> **(a) Sizes ${\boldsymbol{s_i\le n^5}}$ give an $\boldsymbol{O(n^7)}$ algorithm even if $\boldsymbol{S}$ is large.**
>
> ✅ Cap the size index at ${\min(S,\sum_{i=1}^ns_i)\le n^6}$. Fill $n$ rows.
>
> **(b) Bounding the values alone by ${\boldsymbol{v_i\le n^5}}$ also permits $\boldsymbol{O(n^7)}$ time.**
>
> ✅ Index by value. ${V=\sum_{i=1}^nv_i\le n^6\implies O(nV)=O(n^7)}$.
>
> **(c) A pseudo-polynomial DP proves that no polynomial algorithm exists.**
>
> ❌ A bound on 1 algorithm cannot exclude a faster algorithm.
>
> **(d) The $\boldsymbol{\Theta(n^2)}$ rod-cutting DP is exponential in the input length.**
>
> ❌ Rod cutting lists $n$ prices. Knapsack encodes $S$ in ${\Theta(\log(S+1))}$ bits.

### 2.7.5 Greedy by ratio

**Ratio order.** For ${s_i,v_i>0}$, sort by nonincreasing ${r_i=v_i/s_i}$.

$OPT$ = maximum packing value.

**(a) Fractional knapsack**

✅ **Greedy is optimal.** Take as much of each item as fits, allowing a fraction.

A fraction ${x_i\in[0,1]}$ uses size $x_i s_i$ and earns $x_i v_i$.

> *Exchange argument.* Fix an optimum $O$.
>
> 1. **Find.** At the first difference $i$, greedy takes more of $i$ than $O$.
>
>    Unused space would allow more of $i$. So $O$ uses a later $j$ with ${r_j\le r_i}$.
> 2. **Exchange.** Move ${\delta=\min\{(1-x_i)s_i,x_j s_j\}}$ space from $j$ to $i$ to get $O'$.
> 3. **Feasibility.** Same total size. Both fractions stay in $[0,1]$.
> 4. **Value.** ${v(O')-v(O)=\delta(r_i-r_j)\ge0\implies O'}$ is optimal.
>
> Repeat until $i$ matches greedy. Earlier items never change.

**(b) 0/1 knapsack**

❌ **Ratio order alone** guarantees a constant fraction of $OPT$.

✅ **Ratio order plus the best single item gives a 2-approximation.**

1. Discard ${s_i>S}$. If no item remains, return $\varnothing$.
2. **Ratio order.** Take each item that fits. Let $G$ be the resulting value.
3. **Best single item.** Set ${B=\max_{i:s_i\le S}v_i}$.

**Return** the better packing, ${ALG=\max\{G,B\}\ge OPT/2}$.

**Time.** $O(n\log n)$ for sorting and 1 scan.

> *Proof.* If all fit, ${G=OPT}$. Otherwise let $k$ be the **first skipped** item.
>
> ![The prefix L fits. The fractional solution takes just enough of k to fill the slack.](assets/ratio-bound.svg)
>
> Let $L$ be the prefix before $k$. Greedy took $L$. Item $k$ fits alone.
>
> $$
> \begin{aligned}
> OPT&\le OPT_{\rm fractional} &&\text{allow fractions}\\
> &=v(L)+(S-s(L))r_k &&\text{ratio order}\\
> &<v(L)+v_k &&S-s(L)<s_k\\
> &\le G+B &&\text{by definition}\\
> &\le2\max\{G,B\}\\
> &=2\,ALG.
> \end{aligned}
> $$

> [!NOTE]
>
> **Q1. For 0/1 knapsack, take each item that fits in the chosen order.** *(Pre-lecture, Stanford online, DPV Section 6.4)*
>
> **Try highest value, smallest size and highest ratio $\boldsymbol{\frac{v_i}{s_i}}$ first.**
>
> **(a) The best of these 3 packings is optimal.**
>
> ❌ Each rule can block a better pair. Take capacity 9.
>
> $$
> (s_i,v_i)=(5,14),(4,11),(6,16),(3,4),(2,7).
> $$
>
> ![The 3 greedy orders pack different items. The pair of sizes 5 and 4 beats all 3.](assets/knapsack-greedy.svg)
>
> The pair of sizes 5 and 4 beats all 3, ${25>\max\{23,22,21\}}$.
>
> **(b) Equal sizes or equal values make ratio order optimal.**
>
> ✅ Equal sizes $\implies$ take the highest values.
>
> Equal values $\implies$ maximize the count by taking the smallest sizes.
>
> **(c) Equal ratios make every tie order optimal.**
>
> ❌ Value is proportional to **space used**. A tie can leave a gap.
>
> Capacity 4, items $(3,3),(2,2),(2,2)$. Size 3 leaves a gap. ${2+2=4}$ fills the bag.
>
> **(d) With unlimited copies, ratio order is always optimal.**
>
> ❌ Extra copies cannot fill the gap of size 1 either.

> [!NOTE]
>
> **Q2. 0/1 knapsack with ${\boldsymbol{s_i,v_i>0}}$. Discard ${\boldsymbol{s_i>S}}$.** *(Pre-lecture, Stanford online)*
>
> **Take each fitting item in nonincreasing ratio order.**
>
> - $G$ = greedy value, $B$ = best single value.
> - $L$ = prefix taken before the first skipped item $k$.
>
> **(a) Some constant ${\boldsymbol{c>0}}$ gives ${\boldsymbol{G\ge c\,OPT}}$ on all inputs.**
>
> ❌ 1 small item can block the best item.
>
> Capacity ${S\ge3}$. Items ${(1,2),(S,2S-1)}$ in ratio order ${2>2-\frac1S}$.
>
> $$
> \frac{G}{OPT}=\frac2{2S-1}\to0.
> $$
>
> **(b) ${\boldsymbol{\max\{G,B\}\ge\frac23 OPT}}$ on all inputs.**
>
> ❌ **Tight bound** $\frac12$. Capacity $2m$. Items $(1,2),(m,m),(m,m)$ for ${m\ge3}$.
>
> Greedy takes ${1+m}$ space. Both large items give ${OPT=2m}$.
>
> $$
> \frac{\max\{G,B\}}{OPT}=\frac{\max\{m+2,m\}}{2m}\longrightarrow\frac12.
> $$
>
> **(c) If $\boldsymbol{k}$ exists, the better of $\boldsymbol{L}$ and item $\boldsymbol{k}$ gives a 2-approximation.**
>
> ✅ The fractional optimum takes $L$ and less than 1 copy of $k$.
>
> $$
> OPT<v(L)+v_k\le 2\max\{v(L),v_k\}.
> $$
>
> **(d) ${\boldsymbol{\max_{1\le i\le n}s_i\le \frac S5\implies v(L)>\frac45OPT}}$ when a skip occurs.**
>
> ✅ Let $L$ be the prefix before the first skipped item $k$. Set ${r_k=v_k/s_k}$.
>
> 1. **First skip.** ${s(L)>S-s_k\ge 4S/5}$.
> 2. **Ratio order.** Every item in $L$ has ratio $\ge r_k$. Fill any slack with part of $k$.
>
>    $$
>    \begin{aligned}
>    OPT&\le v(L)+(S-s(L))r_k\\
>       &\le v(L)+(S-s(L))\frac{v(L)}{s(L)}\\
>       &=\frac{S}{s(L)}v(L)<\frac54v(L).
>    \end{aligned}
>    $$

## 2.8 Knapsack variants

### 2.8.1 Subset sum

**(a) Exact subset sum**

**Goal.** Decide whether some subset of nonnegative integers $k_1,\ldots,k_n$ sums to $D$.

1. **State.** $SP[j,X]$ = items $1,\ldots,j$ can sum to **exactly** $X$.

   Only $SP[0,0]$ is true in row 0. Negative indices are false.
2. **Recurrence.** Skip $k_j$ or take it once.

   $$
   SP[j,X]=\underbrace{SP[j-1,X]}_{\text{skip}}\lor
   \underbrace{SP[j-1,X-k_j]}_{\text{take}}.
   $$
3. **Order.** Increase $j$ with ${0\le X\le D}$. **Answer.** $SP[n,D]$.
4. **Time.** $n$ rows, ${D+1}$ columns ${\implies O(n(D+1))}$.

**Fill row $\boldsymbol{j}$.** Keep each 1 above. Copy it $k_j$ columns right if still within $D$.

**(b) Traceback**

Start at a reachable sum $X$ in row $n$. Move up 1 row per step.

- ${SP[j-1,X]=1\implies}$ skip $k_j$.
- ${SP[j-1,X]=0\implies}$ take $k_j$ and set ${X\gets X-k_j}$.

**Time.** $O(n)$ with the full table.

> [!NOTE]
>
> **Q1. Make exactly $\boldsymbol{D}$ with positive integer denominations $\boldsymbol{k_1,\ldots,k_n}$.** *(DPV 6.17–6.19, adapted)*
>
> **(a) 1 coin of each type. Can $\boldsymbol{D}$ be paid?**
>
> **Subset sum.** In row 0 only sum 0 is reachable. Negative sums are unreachable.
>
> For ${j=1,\ldots,n}$, keep the previous row and a copy shifted right by $k_j$.
>
> $$
> SP[j,X]=SP[j-1,X]\lor SP[j-1,X-k_j].
> $$
>
> **YES** ${\iff SP[n,D]=1}$. **Time.** ${O(n(D+1))}$.
>
> **(b) Skip each coin if payment stays possible. This minimizes the count.**
>
> ❌ If the last coin pays $D$ alone, skipping it can force several smaller coins.
>
> **(c) Find the fewest coins, still with 1 coin per type.**
>
> 1. **State.** $C[j,X]$ = minimum count to pay $X$ with coins $1,\ldots,j$.
>
>    ${C[j,0]=0}$. Set ${C[0,X]=\infty}$ for ${X>0}$. Negative targets cost $\infty$.
> 2. **Recurrence.** Skip $k_j$ or take it once. Taking it adds 1 coin.
>
>    $$
>    C[j,X]=\min\begin{cases}
>    C[j-1,X],\\
>    1+C[j-1,X-k_j].
>    \end{cases}
>    $$
> 3. **Order.** Increase $j$ with ${0\le X\le D}$. **Answer.** $C[n,D]$.
> 4. **Time.** $n$ rows, ${D+1}$ columns ${\implies O(n(D+1))}$.
>
> **(d) Unlimited copies. Test payment with and without a cap of $\boldsymbol{L}$ coins.**
>
> 1. **State.** $T[X]$ = reachable, $C[X]$ = fewest coins. ${T[0]=1}$, ${C[0]=0}$.
> 2. **Recurrence.** Remove the last coin $k_i$. Every type remains available.
>
>    $$
>    \begin{aligned}
>    T[X]&=\bigvee_{i:k_i\le X}T[X-k_i],\\
>    C[X]&=1+\min_{i:k_i\le X}C[X-k_i].
>    \end{aligned}
>    $$
>
>    Empty OR is false. Empty minimum is $\infty$.
> 3. **Order.** Increase $X$. **Answer.** $T[D]$ without a cap, ${C[D]\le L}$ with a cap.
> 4. **Time.** $D$ positive targets, $n$ types each ${\implies O(nD)}$ for ${D>0}$.

### 2.8.2 Balanced partition

==**Balanced partition**==. Split all items to minimize the difference in sums.

Let ${M=\sum_i k_i}$. For the smaller sum $X$, the difference is ${d=(M-X)-X}$.

**Minimize ${\boldsymbol{d=M-2X}}$ ${\boldsymbol{\iff}}$ maximize the reachable sum ${\boldsymbol{X\le\lfloor M/2\rfloor}}$.**

1. Run subset sum **once** with ${D=\lfloor M/2\rfloor}$.
2. Scan row $n$ from the right to the first 1 at $X^*$. **Return ${\boldsymbol{d_{\min}=M-2X^*}}$.**

**Time.** ${O(n(M+1))}$ for 1 table and 1 scan.

Equivalent 0/1 knapsack. Omit zeros, set ${s_i=v_i=k_i}$ and ${S=\lfloor \frac M2\rfloor}$.

✅ ${d_{\min}\in\{0,1\}\iff SP[n,\lfloor \frac M2\rfloor]=1}$.

> [!NOTE]
>
> **Q1. Split nonnegative integers of total $\boldsymbol{M}$ to minimize the sum difference $\boldsymbol{d}$.** *(Lec 11.2, pre-lecture)*
>
> **(a) $\boldsymbol{M}$ even ${\boldsymbol{\implies d_{\min}=0}}$.**
>
> ❌ $\frac M2$ must be a **reachable subset sum.** Evenness only makes it integral.
>
> **(b) For $\boldsymbol{1,2,3,4}$, each candidate sum up to 5 needs a separate DP run.**
>
> ❌ 1 table gives all targets. Start with $\{0\}$.
>
> For each number, keep the old sums and a copy shifted right by that number.
>
> ![The last 1 in the final row gives the closest reachable sum to 5. Tracing backward gives items 3 and 2.](assets/subset.svg)
>
> **(c) Recover the 2 sides.**
>
> **Split** $\{2,3\},\{1,4\}$. **Difference** ${10-2\cdot5=0}$.
>
> 1. Row 3 reaches 5. Skip 4.
> 2. Row 2 misses 5. Take 3, leaving 2.
> 3. Row 1 misses 2. Take 2, leaving 0.
>
> **(d) Adding the largest remaining number to the lighter side is optimal.**
>
> ❌ Balancing the current sums can prevent a later equal split.
>
> ![Greedy and optimal sums for the same 5 numbers.](assets/partition.svg)

### 2.8.3 Multiple limits

**State.** Keep each independent remaining limit in the state.

- **At most $\boldsymbol{L}$ items.** Taking $i$ spends $s_i$ space and 1 pick.
- **2 bags.** Putting $i$ in bag $j$ spends $s_i$ space only in bag $j$.

All terms read row ${i-1\implies}$ each item can be used at most once.

> [!NOTE]
>
> **Q1. Maximize 0/1 knapsack value in capacity $\boldsymbol{S}$ using at most $\boldsymbol{L}$ items.** *(Stanford online, item-limit variant)*
>
> **Items have positive integer sizes $\boldsymbol{s_i}$ and values $\boldsymbol{v_i}$.**
>
> **(a) Run ordinary knapsack. Checking the count at the end always works.**
>
> ❌ A lower-value prefix may save a pick for a more valuable item.
>
> **(b) Modify the state.**
>
> 1. **State.** $DP[i,X,t]$ = best value for prefix $i$, space $\le X$, count $\le t$.
>
>    ${DP[0,X,t]=DP[i,X,0]=0}$.
> 2. **Recurrence.** Skip $i$ or take it once. Taking it spends $s_i$ space and 1 pick.
>
>    $$
>    \begin{aligned}
>    DP[i,X,t]&=\max\big\{DP[i-1,X,t],\\
>    &\qquad v_i+DP[i-1,X-s_i,t-1]\big\}.
>    \end{aligned}
>    $$
>
>    Omit the take term if ${X<s_i}$ or ${t=0}$.
> 3. **Order.** Increase $i$. **Answer.** $DP[n,S,L]$.
> 4. **Time.** $O(nSL)$ cells with $O(1)$ work each for ${S,L\ge1}$.

> [!NOTE]
>
> **Q2. Maximize 0/1 value in 2 bags of integer capacities ${\boldsymbol{W_1,W_2\ge1}}$.** *(Stanford online, 2 knapsacks)*
>
> For (a) and (b), ${W_1=W_2=3}$. Labels are $(s_i,v_i)$.
>
> - **(a)** 2 copies each of $(1,2)$ and $(2,1)$.
> - **(b)** 3 copies of $(2,1)$.
>
> ![2 failures with capacities 3 and 3. The last example uses 3 items of size 2.](assets/two-bags.svg)
>
> **(a) Optimizing the bags separately in order gives an optimum.**
>
> ❌ The first bag can take both small items. Splitting them fills both bags.
>
> **(b) A packing for capacity ${\boldsymbol{W_1+W_2}}$ can always be split.**
>
> ❌ Total space can suffice even when neither bag can fit the last whole item.
>
> **(c) The prefix and both remaining capacities determine the subproblem.**
>
> ✅ Placing an item reduces only its own bag's capacity.
>
> 1. **State.** $DP[i,x,y]$ = best value from items $1,\ldots,i$ in capacities $x,y$.
>
>    ${DP[0,x,y]=0}$ for ${x,y\ge0}$. A negative capacity gives $-\infty$.
> 2. **Recurrence.** Skip $i$, put it in bag 1 or put it in bag 2.
>
>    $$
>    DP[i,x,y]=\max
>    \begin{cases}
>    DP[i-1,x,y],\\
>    v_i+DP[i-1,x-s_i,y],\\
>    v_i+DP[i-1,x,y-s_i].
>    \end{cases}
>    $$
>
>    Every term reads row ${i-1\implies i}$ cannot enter both bags.
> 3. **Order.** Increase $i$. **Answer.** $DP[n,W_1,W_2]$.
> 4. **Time.** $n$ rows, ${(W_1+1)(W_2+1)}$ pairs each ${\implies\Theta(nW_1W_2)}$.
>
> **(d) For $\boldsymbol{m}$ bags of capacity $\boldsymbol{W}$, the DP stays polynomial in $\boldsymbol{n,m,W}$.**
>
> ❌ $m$ bags of size $W$ give ${(W+1)^m}$ combinations of remaining capacities.

### 2.8.4 3-way partition

**3 sums.** After the first $i$ items, 2 sums $x,y$ determine the third.

$$
z=\sum_{j=1}^i a_j-x-y.
$$

$\implies$ Store $i,x,y$. Try all 3 placements of $a_i$.

> [!NOTE]
>
> **Q1. Split nonnegative integers $\boldsymbol{a_1,\ldots,a_n}$ into 3 sets of equal sum.** *(DPV 6.25)*
>
> Set ${M=\sum_i a_i}$. **Reject** if ${3\nmid M}$. Otherwise set ${h=M/3}$.
>
> After $i$ items, the third sum is ${\sum_{j=1}^i a_j-x-y}$. Only $x,y$ need indices.
>
> 1. **State.** $DP[i,x,y]$ = the first $i$ items can give sums $x,y$ in sets 1 and 2.
>
>    Only $DP[0,0,0]$ is true in row 0. Negative indices are false.
> 2. **Recurrence.** Put $a_i$ in exactly 1 set.
>
>    $$
>    \begin{aligned}
>    DP[i,x,y]={}&DP[i-1,x,y] &&\text{third}\\
>    &\lor DP[i-1,x-a_i,y] &&\text{first}\\
>    &\lor DP[i-1,x,y-a_i] &&\text{second}.
>    \end{aligned}
>    $$
> 3. **Order.** Increase $i$ with ${0\le x,y\le h}$. **Answer.** $DP[n,h,h]$.
> 4. **Time.** $n$ rows, ${(h+1)^2}$ pairs each ${\implies O(n(h+1)^2)}$.
>
> ${x=y=h\implies}$ the third sum is ${M-2h=h}$.
>
> **Traceback.** Follow a true predecessor per row. Its term identifies the set.

### 2.8.5 Reliability

**Independent stages**

**All stages must work.** Multiply independent stage probabilities.

**1 stage.** Of $m$ independent copies with success probability $r$, at least 1 must work.

$$
P(\text{success})=1-\underbrace{(1-r)^m}_{\text{all copies fail}}.
$$

> [!NOTE]
>
> **Q1. Maximize the probability that all $\boldsymbol{n}$ stages work within budget $\boldsymbol{B}$.** *(DPV 6.23)*
>
> **Each stage $\boldsymbol{i}$ needs a working machine. Buy ${\boldsymbol{m_i\ge1}}$ copies.**
>
> **Independent copies. Unit cost ${\boldsymbol{c_i\in\{1,2,\ldots\}}}$, success probability $\boldsymbol{r_i}$.**
>
> **Feasibility.** 1 copy per stage costs ${B_i=\sum_{j=1}^i c_j}$ for the first $i$ stages.
>
> ${B<B_n\implies}$ infeasible.
>
> 1. **State.** $DP[i,b]$ = best success probability for stages $1,\ldots,i$ within $b$.
>
>    ${DP[0,b]=1}$. Fill row $i$ only for ${b\ge B_i}$.
> 2. **Recurrence.** Buy $m$ copies at stage $i$. Reserve $B_{i-1}$ for earlier stages.
>
>    $$
>    \begin{aligned}
>    P_i(m)&=\Pr[\text{stage }i\text{ works}]=1-\underbrace{(1-r_i)^m}_{\text{all copies fail}},\\
>    DP[i,b]&=\max_{\substack{m\ge1\\mc_i\le b-B_{i-1}}}
>    P_i(m)\,\underbrace{DP[i-1,b-mc_i]}_{\text{earlier stages}}.
>    \end{aligned}
>    $$
>
>    Multiply independent probabilities. Each copy scales failure by ${1-r_i}$.
> 3. **Order.** Increase $i$. Save the best $m$ per cell. **Answer.** $DP[n,B]$.
> 4. **Time.** $O(nB)$ cells, at most $B$ choices each ${\implies O(nB^2)}$.
>
> **Traceback.** From ${b=B}$ read $m_i$ and subtract $m_i c_i$ for ${i=n,\ldots,1}$.

# 3. Network flows

## 3.1 Flows and cuts

### 3.1.1 Feasible flows

==**Flow network**==. Directed ${G=(V,E)}$, ${n=|V|}$, ${m=|E|}$, ${c_e\ge0}$.

- ==**Source**== $s$. **No incoming edge** by default.
- ==**Sink**== $t$. **No outgoing edge** by default.

**(a) Flow definitions**

$f^{\rm in}(v)$ and $f^{\rm out}(v)$ sum incoming and outgoing flow at $v$.

==**Feasible flow**== $\iff$ **capacity** and **conservation** both hold.

$$
\begin{aligned}
\text{Capacity}\quad &0\le f(e)\le c_e &&(e\in E),\\
\text{Conservation}\quad &f^{\rm in}(v)=f^{\rm out}(v) &&(v\ne s,t).
\end{aligned}
$$

==**Flow value**== $v(f)$. A **max flow** attains ${F^*=\max_{f\text{ feasible}} v(f)}$.
$$
\begin{aligned}
\text{Default}\quad v(f)&=f^{\rm out}(s)=f^{\rm in}(t),\\
\text{General}\quad v(f)&=f^{\rm out}(s)-f^{\rm in}(s)\\
                         &=f^{\rm in}(t)-f^{\rm out}(t).
\end{aligned}
$$

**(b) Convex combinations**

**Feasible $\boldsymbol{f_1,f_2}$ on the same network** and ${0\le a\le1}$

${\implies af_1+(1-a)f_2}$ is feasible. Capacity bounds and conservation hold.

### 3.1.2 Residual graphs

**(a) Forward and backward edges**

==**Residual graph**== $G_f$. Keep only **positive** residual capacities.

For an original edge ${u\to v}$ with flow $f$ and capacity $c$,

$$
\begin{aligned}
\text{Forward}\quad u\to v&\quad c-f &&\text{add flow},\\
\text{Backward}\quad v\to u&\quad f &&\text{cancel flow}.
\end{aligned}
$$

- ==**Saturated**== $\iff$ **${\boldsymbol{f=c}}$** $\implies$ no forward capacity from this edge.
- ==**Empty**== $\iff$ **${\boldsymbol{f=0}}$** $\implies$ no backward capacity from this edge.

> [!IMPORTANT]
>
> **Example. 1 edge of capacity 10**
>
> ![Flow 3 of 10 allows adding 7 or cancelling 3.](assets/residual.svg)
>
> Flow ${3\implies}$ add at most ${10-3=7}$ or cancel at most 3.

**(b) Opposite original edges**

**Add** the 2 contributions in the same residual direction.

$$
c_f(v,u)=\underbrace{c_{vu}-f(v,u)}_{\text{send more on }vu}
+\underbrace{f(u,v)}_{\text{cancel on }uv}.
$$

Missing original edge $\implies$ capacity and flow both 0.

**(c) Augmenting paths**

==**Augmenting path**== $P$. A **simple $\boldsymbol{s\textbf{–}t}$ path in $\boldsymbol{G_f}$**.

==**Path bottleneck**== **${\boldsymbol{b=\min_{e\in P}c_f(e)}}$**. The largest feasible push along $P$.

**Augment by $\boldsymbol{b}$.** For each step ${u\to v}$ on $P$,

1. Update the **original flow** according to the edge used.

   $$
   \begin{aligned}
   \text{Forward}&\quad f(u,v)\gets f(u,v)+b,\\
   \text{Backward}&\quad f(v,u)\gets f(v,u)-b.
   \end{aligned}
   $$

   If both apply, cancel $\min\{b,f(v,u)\}$ on $vu$ and send the rest on $uv$.

2. Update **both residual capacities.**

   $$
   \begin{aligned}
   c_f(u,v)&\gets c_f(u,v)-b,\\
   c_f(v,u)&\gets c_f(v,u)+b.
   \end{aligned}
   $$

**(d) Effect of 1 augmentation**

**The new flow is feasible and its value increases by $\boldsymbol{b}$.**

![Rightward travel subtracts b on each original edge pointing left.](assets/g11-augment-signs.svg)

> 1. **Feasibility.** ${b\le c_f(e)}$ on each step $\implies$ capacity constraints hold.
>
>    At an internal vertex, entry raises net inflow by $b$. Exit lowers it by $b$.
>
>    $\implies$ Conservation holds even on backward steps.
>
> 2. **Value.** Only the first step touches ${s\implies v(f')=v(f)+b}$.

### 3.1.3 Cut capacity

**(a) Cut capacity and net flow**

An ==**$\boldsymbol{s\textbf{–}t}$ cut**== partitions $V$ into ${A\ni s}$ and ${B\ni t}$.

**Exit** ${A\to B}$. **Entry** ${B\to A}$. A **min cut** minimizes $\operatorname{cap}(A,B)$.

==**Cut capacity**== counts **exits only.** Net flow subtracts entries.

$$
\begin{aligned}
\operatorname{cap}(A,B)&=\sum_{e:A\to B}c_e,\\
v(f)&=\sum_{e:A\to B}f(e)-\sum_{e:B\to A}f(e).
\end{aligned}
$$

> *Cut theorem.* Sum net outflow over $A$.
>
> - By vertex, conservation leaves only $v(f)$ at $s$.
> - By edge, internal terms cancel. Exits contribute $+f(e)$, entries $-f(e)$.

**(b) Weak duality and equality**

**Every cut bounds every feasible flow.** ${v(f)\le\operatorname{cap}(A,B)}$.

$$
\begin{aligned}
&v(f)=\operatorname{cap}(A,B)\\
\iff\ &\text{all exits saturated, all entries empty}\\
\iff\ &\text{no residual edge leaves }A.
\end{aligned}
$$

![Unused capacity on uv and cancellable flow on yx both allow a residual step from A to B.](assets/cut-equality.svg)

> *Proof.* Subtract the net flow from the cut capacity.
>
> $$
> \operatorname{cap}(A,B)-v(f)
> =\underbrace{\sum_{e:A\to B}(c_e-f(e))}_{\text{unused capacity}}
> +\underbrace{\sum_{e:B\to A}f(e)}_{\text{cancellable flow}}.
> $$
>
> Each term is nonnegative $\implies$ equality $\iff$ every term is 0.

> [!NOTE]
>
> **Q1. For a feasible flow $\boldsymbol{f}$, every edge leaving cut side $\boldsymbol{A}$ is saturated.** *(Lec 11.0, DPV 7.19)*
>
> ![Same max flow, 2 different cuts. Red enters the left source side.](assets/cut-flow.svg)
>
> **(a) This forces ${\boldsymbol{v(f)=\operatorname{cap}(A,B)}}$.**
>
> ❌ Equality also requires **${\boldsymbol{f(e)=0}}$ on every entry**.
>
> On the left, ${v(f)=3+2-1=4<5}$ because 1 unit enters $A$.
>
> **(b) Such a cut is minimum whenever the flow is maximum.**
>
> ❌ A max flow can still send flow into $A$.
>
> The right cut costs ${4=v(f)}$, so the same flow is maximum. The left cut costs 5.
>
> **(c) A min cut has no incoming edges.**
>
> ❌ **${\boldsymbol{f(e)=0}}$ on every entry** still allows incoming edges.

> [!NOTE]
>
> **Q2. In the undirected graph, only the weight of $\boldsymbol{DF}$ is unknown.** *(Lec 11.0, 4 cuts)*
>
> ![The edge DF crosses none of the 4 indicated cuts.](assets/cut4.svg)
>
> **(a) All 4 marked cut capacities can be computed.**
>
> ✅ $D,F$ stay on the same side of each cut. Count each crossing edge once.
>
> $$
> \begin{aligned}
> 1&\quad 6+5=11 &2&\quad 6+4+6+7=23\\
> 3&\quad 5+3+2=10 &4&\quad 6+6=12 .
> \end{aligned}
> $$
>
> **(b) Cut 3 is a global min cut.**
>
> ❌ The minimum ranges over **all** nontrivial cuts. Isolate $I$ for ${5+4=9}$.

### 3.1.4 Max-flow min-cut

**(a) Max-flow min-cut theorem**

✅ **Max flow value $\boldsymbol{=}$ min cut capacity**, even for real ${c_e\ge0}$.

For any **feasible** flow $f$,

$$
\begin{aligned}
f\text{ maximum}
&\iff G_f\text{ has no }s\text{–}t\text{ path}\\
&\iff v(f)=\operatorname{cap}(A,B)\text{ for some cut}.
\end{aligned}
$$

> *Proof.*
>
> 1. **Max flow ${\boldsymbol{\implies}}$ no path.** An augmenting path would increase $v(f)$.
> 2. **No path ${\boldsymbol{\implies}}$ equality.** Let $A$ be the vertices reachable from $s$ in $G_f$.
>
>    ${t\notin A\implies (A,V\setminus A)}$ is a cut.
>
>    ${u\in A,\ uv\in G_f\implies v\in A}$. No residual edge leaves $A$.
>
>    ${\implies v(f)=\operatorname{cap}(A,V\setminus A)}$ by the cut equality test.
>
> 3. **Equality ${\boldsymbol{\implies}}$ both optimal.** For any feasible $g$ and any cut $(S,T)$,
>
>    $$
>    v(g)\le\operatorname{cap}(A,B)=v(f)\le\operatorname{cap}(S,T).
>    $$

**(b) Testing a proposed solution**

**Verify a max flow in ${\boldsymbol{O(n+m)}}$.** Check capacity and conservation first.

- **With a cut** $(A,B)$. Check ${s\in A,t\in B}$ and ${v(f)=\operatorname{cap}(A,B)}$.
- **Without a cut**. BFS from $s$ in $G_f$. Accept ${\iff t}$ is unreachable.

**(c) Cut at the source**

For a max flow with **no edges into $\boldsymbol{s}$**, the cut at $\{s\}$ has no entries.

$\implies$ **All exits of $\boldsymbol{s}$ saturated ${\boldsymbol{\iff}}$ the cut at $\boldsymbol{\{s\}}$ is minimum.**

> [!NOTE]
>
> **Q1. The labels show flow / capacity. Greedy routing has sent 11 units.** *(Pre-lecture, Ford–Fulkerson)*
>
> ![Both edges leaving a are full, as is the final edge from d.](assets/ff11.svg)
>
> **(a) There is no path with spare forward capacity, so the flow is maximum.**
>
> ❌ Test **residual reachability**. The backward edge ${d\to c}$ is available.
>
> More flow from $b$ to $d$ can replace flow from $c$ to $d$.
>
> **(b) Increase the value and certify optimality.**
>
> **Maximum 16.** Augment by 5, then exhibit a cut of capacity 16.
>
> $$
> s\to b\to d\to c\to t,\qquad b_P=\min\{7,5,6,6\}=5.
> $$
>
> ![Residual capacities before augmentation. Blue adds 5, red cancels 5. Green vertices form the source side of the final min cut.](assets/ff16.svg)
>
> - **Cancel** 5 on ${c\to d}$. The remaining flow is ${6-5=1}$.
> - **Cut** ${A=\{s,a,b\}}$. Only $ac,ad,bd$ leave $A$.
>
> $$
> v(f)=11+5=16=6+4+6=\operatorname{cap}(A,B).
> $$
>
> **(c) Every max flow must leave exactly 1 unit on ${\boldsymbol{c\to d}}$.**
>
> ❌ Both $c,d$ lie on the sink side. The cut does not fix $f(c,d)$.
>
> Reroute 1 unit from ${c\to d\to t}$ to ${c\to t}$.
>
> ${\implies (f(c,d),f(d,t),f(c,t))=(0,10,6)}$ with the same value 16.

> [!NOTE]
>
> **Q2. Maximize gas flow from Alaska to Texas. Labels are pipe capacities.** *(Lec 11.0, Alaska–Texas)*
>
> ![Exactly 2 pipes cross the dashed cut. The green and blue routes can fill both and share the final link.](assets/alaska-pipes.svg)
>
> **Maximum 4.** Only 2 pipes cross the dashed cut.
>
> **Upper bound.** ${c_{\mathrm{NV},\mathrm{UT}}+c_{\mathrm{AZ},\mathrm{CO}}=1+3=4}$.
>
> **Lower bound.** Fill both pipes. Extend their routes to $s,t$.
>
> $$
> \begin{aligned}
> 3&\quad s,\ \mathrm{CA},\ \mathrm{NV},\ \mathrm{AZ},\ \mathrm{CO},\ t\\
> 1&\quad s,\ \mathrm{OR},\ \mathrm{NV},\ \mathrm{UT},\ \mathrm{NM},\ \mathrm{CO},\ t .
> \end{aligned}
> $$
>
> The shared pipe ${\mathrm{CO}\to t}$ carries ${4\le10}$. This attains the cut bound.

### 3.1.5 All min cuts

**(a) All min cuts from 1 max flow**

**Given a max flow $\boldsymbol{f}$**, run 2 searches in ${O(n+m)}$.

1. BFS from $s$ in $G_f$ gives $R_s$, vertices reachable **from $\boldsymbol{s}$**.
2. BFS from $t$ in reversed $G_f$ gives $R_t$, vertices that **can reach $\boldsymbol{t}$**.

**Min cut ${\boldsymbol{\iff}}$ no residual edge leaves its source side $\boldsymbol{A}$.**

$$
\underbrace{R_s}_{\text{smallest }A}\subseteq A\subseteq
\underbrace{V\setminus R_t}_{\text{largest }A}.
$$

> *Bounds.* In $G_f$, paths from $s$ stay in $A$. Paths from $A$ cannot reach $t$.
>
> *Attainment.* Neither extreme has a residual exit.
>
> - An exit from $R_s$ would make its head reachable from $s$.
> - An exit from ${V\setminus R_t}$ would let its tail reach $t$.

❌ Every intermediate $A$ gives a min cut. Check for **residual exits**.

**(b) Uniqueness**

**Unique min cut ${\boldsymbol{\iff}}$ smallest and largest source sides coincide.**

$$
R_s=V\setminus R_t
\iff R_s\cup R_t=V.
$$

❌ Distinct capacities $\implies$ unique min cut. Different cuts can have equal sums.

❌ Distinct capacities $\implies$ unique max flow. Routes may differ.

> [!NOTE]
>
> **Q1. All capacities are positive integers.** *(K&T 7.4–7.5, MIT 6.046, Berkeley CS170)*
>
> **Left for (a–b), middle for (d), right for (e).**
>
> ![The first network has spare routes. The blue and red cuts in the others have equal initial capacities.](assets/capacity-changes.svg)
>
> **(a) Distinct capacities ${\boldsymbol{\implies}}$ unique max flow.**
>
> ❌ A min cut fixes the value. Several routings can attain it.
>
> **(b) Every max flow is integral.**
>
> ❌ **Some** max flow is integral. Sending $\frac12$ along each route also works.
>
> **(c) On the same network, feasible ${\boldsymbol{f_1,f_2\implies 0.6f_1+0.4f_2}}$ is feasible.**
>
> ✅ Convex combinations preserve both constraints.
>
> - **Capacity.** Each edge value stays in $[0,c_e]$.
> - **Conservation.** Net internal outflow stays ${0.6(0)+0.4(0)=0}$.
>
> **(d) Distinct capacities ${\boldsymbol{\implies}}$ unique min cut.**
>
> ❌ Distinct capacities can give equal **cut sums.** Both marked cuts cost 3.
>
> Send 1 along $at$ and 2 via $b$ after $sa$. Both cuts attain the flow value.
>
> **(e) Adding 1 to every capacity preserves each min cut.**
>
> ❌ A cut with $j$ exits gains $j$. The 2 tied cuts gain 1 and 2.

## 3.2 Max flow algorithms

### 3.2.1 Ford–Fulkerson

**(a) Algorithm**

**Start** with ${f=0}$. Repeat until no augmenting path exists.

1. **Search.** Run DFS or BFS from $s$ in $G_f$. Let $R_s$ be the reached set.
2. **Augment.** If ${t\in R_s}$, push ${b=\min_{e\in P}c_f(e)}$ along the path $P$ to $t$.
3. **Stop.** If ${t\notin R_s}$, return $f$ and the cut with source side $R_s$.

> *Correctness.* No residual edge leaves $R_s$.
>
> $\implies$ All exits are saturated, all entries empty.
>
> ${\implies v(f)=\operatorname{cap}(R_s,V\setminus R_s)}$. Both are optimal.

**(b) Integrality and time**

$F^*$ = max flow value. Assume integer capacities.

- ✅ **Some** max flow is integral.
- ❌ **Every** max flow is integral.

$$
T=O(m(F^*+1)),\qquad F^*\le C=\sum_{sv\in E} c_{sv}.
$$

> *Proof.* Start with ${f=0}$. Assume isolated vertices removed.
>
> $$
> \begin{aligned}
> &f,c\text{ integral}\\
> \implies\ &c_f\text{ integral}\\
> \implies\ &b\text{ integral and }b\ge1\\
> \implies\ &f'\text{ integral and }v(f')\ge v(f)+1\\
> \implies\ &\text{at most }F^*\text{ augmentations}.
> \end{aligned}
> $$
>
> 1 $O(m)$ search per augmentation plus 1 unsuccessful search.

**(c) Termination**

- **Integer.** ==**Pseudo-polynomial**==. $C$ may be exponential in its bit length.
- **Rational.** Scale to integers $\implies$ termination.
- **Irrational.** Some choices of augmenting paths never terminate.

**(d) Integral flow decomposition**

**An integral flow of value $\boldsymbol{k}$ gives $\boldsymbol{k}$ unit $\boldsymbol{s}$–$\boldsymbol{t}$ paths, plus possible cycles.**

1. Follow positive flow from $s$. Conservation prevents a dead end before $t$.
2. Repeated vertex $\implies$ subtract 1 unit around the cycle. Value unchanged.
3. Reach ${t\implies}$ subtract 1 unit along the path. Value drops by 1.

Stop at ${v(f)=0}$. Only circulations remain.

> [!NOTE]
>
> **Q1. Start at ${\boldsymbol{f=0}}$. The right graph shows flow / capacity after 2 steps.** *(Flows tutorial)*
>
> ![Initial capacities and the flow after 2 augmentations. The 2 red edges now each allow 4 units of cancellation.](assets/path23.svg)
>
> **(a) Reach the flow on the right.**
>
> 1. Send 4 along $s,1,3,2,4,t$, limited by ${4\to t}$.
> 2. Send 4 along $s,2,1,3,t$, limited by ${2\to1}$.
>
> **(b) Missing original edges ${\boldsymbol{1\to2}}$ and ${\boldsymbol{2\to3}}$ rule out $\boldsymbol{s,1,2,3,t}$.**
>
> ❌ Both steps are **backward.** Cancel 4 on ${2\to1}$ and ${3\to2}$.
>
> $$
> b=\min\{12,4,4,16\}=4\implies v(f)=8+4=12.
> $$
>
> **(c) Finish and give a min cut.**
>
> 1. Send 7 along $s,2,4,3,t$. This fills ${4\to3}$.
> 2. Send 4 along $s,1,3,t$. This fills ${1\to3}$.
>
> ![The flow has value 23. Reachable vertices are shaded in the final residual graph.](assets/flow23-end.svg)
>
> **Min cut.** ${A=\{s,1,2,4\}}$ is the set reachable from $s$ in $G_f$.
>
> $$
> c_{13}+c_{43}+c_{4t}=12+7+4=23=v(f).
> $$

### 3.2.2 Edmonds–Karp

==**Edmonds–Karp**==. BFS takes an augmenting path with the **fewest edges.**

$$
O(nm)\text{ augmentations},\qquad O(nm^2)\text{ time}.
$$

✅ Independent of capacity values. Even irrational capacities terminate.

**BFS distances from $\boldsymbol{s}$ never decrease.**

> Let $d$ be the old BFS distances. Surviving edges satisfy ${d(v)\le d(u)+1}$.
>
> Each new edge $uv$ reverses a BFS step, so ${d(v)=d(u)-1}$.
>
> $\implies$ Each new path advances at most 1 old level per step.
>
> $\implies$ Reaching old level $i$ still takes at least $i$ steps.

**Each residual direction disappears $\boldsymbol{O(n)}$ times.**

> *Proof.* Between removals of $uv$, the level of $u$ rises by at least 2.
>
> ![Restoring uv requires a shortest path using vu. The distance to u must rise by at least 2.](assets/levels.svg)
>
> $$
> \begin{aligned}
> uv\text{ exhausted}&\implies d(u)=i,\quad d(v)=i+1,\\
> uv\text{ restored}&\implies vu\text{ used on a BFS path}\\
> &\implies d'(u)=d'(v)+1\ge i+2.
> \end{aligned}
> $$
>
> Finite distances are below ${n\implies O(n)}$ removals per direction.

**Time.** Each augmentation exhausts at least 1 direction.

$$
\underbrace{2m}_{\text{directions}}\cdot
\underbrace{O(n)}_{\text{removals each}}\cdot
\underbrace{O(m)}_{\text{BFS}}=O(nm^2).
$$

> [!NOTE]
>
> **Q1. Start at ${\boldsymbol{f=0}}$. Augment by the bottleneck. Let $\boldsymbol{M}$ be a positive integer.** *(Flows tutorial, Edmonds–Karp reading)*
>
> ![Crossing the middle in opposite directions alternately fills and empties it.](assets/slow-flow.svg)
>
> **(a) Integer capacities ${\boldsymbol{\implies}}$ polynomial time for any path choices.**
>
> ❌ Integer capacities guarantee termination in **pseudo-polynomial** time.
>
> Alternate on the middle edge ${\implies 2M}$ rounds for ${O(\log(M+1))}$ bits.
>
> **(b) Ford–Fulkerson must terminate on rational capacities.**
>
> ✅ Clear denominators. The integer flow value rises by at least 1 per push.
>
> Irrational capacities can allow infinitely many augmentations.
>
> **(c) Edmonds–Karp maximizes the residual bottleneck.**
>
> ❌ BFS minimizes the **number of edges** on the augmenting path.
>
> **(d) Each augmentation exhausts an edge ${\boldsymbol{\implies}}$ at most $\boldsymbol{m}$ rounds.**
>
> ❌ A backward step can restore capacity on an exhausted edge.
>
> **(e) The Edmonds–Karp bound on rounds depends on the capacities.**
>
> ❌ **$\boldsymbol{O(nm)}$ rounds.** Reusing $uv$ as a bottleneck requires a reverse step $vu$.
>
> BFS levels never decrease. Using $vu$ puts $u$ at least 2 levels higher.
>
> ${\implies O(n)}$ times per direction across $O(m)$ directions.

### 3.2.3 Capacity scaling

**Integer capacities**, ${C=\sum_{sv\in E} c_{sv}>0}$. Time **${\boldsymbol{O(m^2\log(C+1))}}$.**

1. Start with ${f=0}$ and ${\Delta=2^{\lfloor\log_2 C\rfloor}}$.
2. Augment until no path remains using only ${c_f(e)\ge\Delta}$.
3. Halve $\Delta$. Stop after the ${\Delta=1}$ phase.

> *Correctness.* At ${\Delta=1}$ every positive residual edge qualifies.
>
> $\implies$ No augmenting path remains, so the flow is maximum.

**Time.** Fewer than **$\boldsymbol{2m}$ augmentations per phase**.

> At phase start, reach $A$ from $s$ using ${c_f(e)\ge2\Delta}$. Let ${B=V\setminus A}$.
>
> - First phase. ${2\Delta>C}$.
> - Later phases. The preceding phase exhausted all such paths.
>
> ${\implies t\notin A}$. Each residual exit has capacity below $2\Delta$.
>
> $$
> \begin{aligned}
> F^*-v(f)&\le\operatorname{cap}(A,B)-v(f)\\
> &=\sum_{uv:A\to B}c_f(u,v)<2m\Delta.
> \end{aligned}
> $$
>
> - Each push adds ${\ge\Delta\implies}$ fewer than $2m$ pushes of cost $O(m)$.
> - Halving $\Delta$ gives ${1+\lfloor\log_2 C\rfloor}$ phases.
>
> ${\implies T=O(m^2\log(C+1))}$.

### 3.2.4 Running times

Remove isolated vertices. $F^*$ = max flow value. $C$ = total capacity out of $s$.

| Algorithm | Selection rule or condition | Time |
|---|---|---|
| Ford–Fulkerson | Any path, integer capacities | ${O(m(F^*+1))}$ |
| Edmonds–Karp | Fewest edges | $O(nm^2)$ |
| Capacity scaling | Bottleneck $\ge\Delta$, integer capacities | ${O(m^2\log(C+1))}$ |
| Dinic | Block all shortest paths | $O(n^2m)$ |
| Preflow-push | Push excess locally | $O(n^2m)$ |
| FIFO preflow-push | Queue active vertices | $O(n^3)$ |
| Orlin | Strongly polynomial | $O(nm)$ |

## 3.3 Capacity changes

### 3.3.1 Uniform changes

Use ${F^*=\min_{(A,B)}\operatorname{cap}(A,B)}$.

- ✅ Multiply all capacities by ${k>0}$. Every cut and $F^*$ scale by $k$.
- ❌ Adding 1 to all capacities always increases $F^*$ by 1.

  A cut with $j$ exits gains $j$. The minimizing cut can change.

> [!NOTE]
>
> **Q1. How does the max flow value depend on integer capacities?** *(K&T 7.5, Berkeley CS170 and variants)*
>
> ![2 parallel routes and 2 unit edges in series.](assets/gas-cut.svg)
>
> **(a) A common divisor of all capacities divides the maximum value.**
>
> ✅ It divides every cut sum, including the minimum.
>
> Rational capacities likewise give a rational maximum.
>
> **(b) Odd capacities give an odd maximum value.**
>
> ❌ A **sum** of odd terms can be even. The left min cut costs ${1+1=2}$.
>
> **(c) Adding 1 to every capacity adds at most 1 to the maximum value.**
>
> ❌ A cut gains 1 **per exit.** On the left all capacities double, so $2$ becomes $4$.
>
> **(d) Scaling all capacities by ${\boldsymbol{k>0}}$ scales the maximum value by $\boldsymbol{k}$.**
>
> ✅ Every cut scales by $k$, hence so does the minimum.
>
> **(e) Raising all edges of 1 min cut increases the max flow.**
>
> ❌ **Every** min cut must gain. On the right the other minimum stays at 1.

### 3.3.2 Bottleneck edges

**Positive integer capacities.** Fix a max flow $f$ of value $F^*$.

Changing $c_{uv}$ affects only cuts with ${u\in A,v\in B}$.

**(a) Bottleneck and critical edge definitions**

- ==**Bottleneck**== $\iff$ raising $c_{uv}$ by 1 raises $F^*$ ${\iff uv}$ leaves **every min cut**.
- ==**Critical**== $\iff$ lowering $c_{uv}$ by 1 lowers $F^*$ ${\iff uv}$ leaves **some min cut**.

✅ Bottleneck $\implies$ critical. ❌ Critical $\implies$ bottleneck.

> *Proof.* A unit change affects only cuts with exit $uv$.
>
> Integer capacities $\implies$ all nonminimum cuts cost at least ${F^*+1}$.
>
> - **Increase.** 1 unchanged min cut keeps $F^*$ fixed. Otherwise all rise by 1.
> - **Decrease.** Only a min cut can drop to ${F^*-1}$. Just 1 such drop suffices.

> [!IMPORTANT]
>
> **Example. 2 min cuts of capacity $\boldsymbol{c}$**
>
> ![The 2 cuts tie. 1 unchanged minimum blocks an increase. Decreasing either edge lowers the minimum.](assets/increase-decrease.svg)
>
> $sa$ leaves **only 1 min cut**. Increasing $c_{sa}$ leaves the other unchanged.
>
> ${\implies sa}$ is critical but not a bottleneck.

**(b) Find all bottleneck edges in ${\boldsymbol{O(n+m)}}$**

**$\boldsymbol{uv}$ is a bottleneck ${\boldsymbol{\iff}}$ $\boldsymbol{s}$ can reach $\boldsymbol{u}$ and $\boldsymbol{v}$ can reach $\boldsymbol{t}$ in $\boldsymbol{G_f}$.**

1. BFS from $s$ in $G_f$ gives $R_s$. BFS from $t$ in reversed $G_f$ gives $R_t$.
2. Scan original edges. Keep ${uv\iff u\in R_s}$ and ${v\in R_t}$.

![Only the new residual step uv can connect an old prefix from s to an old suffix ending at t.](assets/new-edge-flow.svg)

> Only $uv$ gains residual capacity. The old $G_f$ has no augmenting path.
>
> ${\implies F^*}$ rises $\iff$ the new step joins an old $s$–$u$ path to an old $v$–$t$ path.

> [!NOTE]
>
> **Q1. Maximize flow from $\boldsymbol{S}$ to $\boldsymbol{T}$. Test unit changes to 1 capacity.** *(HW10, DPV 7.17)*
>
> ![The 4 edges between the middle layers form a cut of capacity 11.](assets/bn11.svg)
>
> **(a) Find a flow and a cut of equal value.**
>
> **Maximum 11.** The middle cut costs ${4+2+2+3=11}$.
>
> Fill all 4 middle edges. Conservation fixes the other 4 flows.
>
> $$
> \begin{aligned}
> SA&\quad4+2=6\le7,&SB&\quad2+3=5\le6,\\
> CT&\quad4+2=6\le9,&DT&\quad2+3=5\le5.
> \end{aligned}
> $$
>
> All 4 fit, so the cut bound is attainable.
>
> **(b) Identify all min cuts.**
>
> **2 source sides** ${X=\{S,A,B\}}$ or ${X=\{S,A,B,D\}}$.
>
> ![Search forward from S and backward from T. Only D belongs to neither search.](assets/bn-res.svg)
>
> Search forward from $S$ and backward from $T$ in the residual graph.
>
> $$
> \underbrace{\{S,A,B\}}_{R_S}
> \subseteq X\subseteq
> \underbrace{\{S,A,B,D\}}_{V\setminus R_T}.
> $$
>
> Both extremes give min cuts. Only $D$ can switch sides $\implies$ exactly 2.
>
> **(c) Increasing any saturated edge leaving $\boldsymbol{R_S}$ raises the maximum.**
>
> ❌ Only $AC,BC$ leave **every** min cut. Raising either by 1 gives 12.
>
> Raise any other capacity $\implies$ at least 1 cut stays at 11.
>
> ![Both cuts contain AC and BC. The first also cuts AD and BD. Moving D into X replaces those 2 edges with DT.](assets/cut-pair.svg)
>
> **(d) Lowering $\boldsymbol{DT}$ reduces the maximum despite ${\boldsymbol{D\notin R_S}}$.**
>
> ✅ A decrease need only affect **some** min cut. $DT$ leaves the second.
>
> **Either cut.** Decreasing any of $AC,BC,AD,BD,DT$ works.

### 3.3.3 Critical edges

**(a) Find 1 critical edge in ${\boldsymbol{O(n+m)}}$**

**Positive integer capacities.** Fix a max flow $f$ of value $F^*$.

**${\boldsymbol{F^*>0}}$.** Return any original edge leaving $R_s$, the BFS set from $s$ in $G_f$.

> $R_s$ gives a min cut of positive capacity $\implies$ at least 1 exit, all critical.

**${\boldsymbol{F^*=0}}$.** No capacity decrease can lower $F^*$.

**(b) Saturation test**

**Critical ${\boldsymbol{\iff}}$ saturated in every max flow.**

> - ${(\Rightarrow)}$ Min cut exit $\implies$ saturated in every max flow by cut equality.
> - ${(\Leftarrow)}$ Lower its capacity by 1. No old max flow remains feasible.
>
>   $\implies$ The max flow value drops.

**(c) Find all critical edges in ${\boldsymbol{O(n+m)}}$**

**Critical ${\boldsymbol{\iff}}$ saturated and its endpoints lie in different SCCs of $\boldsymbol{G_f}$.**

**Same SCC** (strongly connected component) $\iff$ mutually reachable.

1. **Kosaraju.** Run DFS on reversed $G_f$. Record finish times.
2. Run DFS on $G_f$ in decreasing finish time. Each new DFS tree is 1 SCC.
3. **Scan.** Keep original ${uv\iff f(u,v)=c_{uv}}$ and the SCCs differ.

> *Test.* For saturated $uv$, the reverse ${v\to u}$ is residual.
>
> ![If u reaches v, some flow can be canceled on a cycle. Otherwise the original edge leaves X and its reverse residual edge enters X.](assets/scc-exit.svg)
>
> - **Same SCC.** A residual $u$–$v$ path closes a cycle with ${v\to u}$.
>
>   Push some flow around it. This lowers $f(u,v)$ at unchanged flow value.
>
>   $\implies$ Some max flow leaves $uv$ unsaturated.
> - **Different SCCs.** Let $X$ be the vertices reachable from $u$ in $G_f$.
>
>   $u$ cannot reach ${v\implies uv}$ leaves $X$. No residual edge leaves $X$.
>
>   $$
>   \begin{aligned}
>   &\text{All exits saturated, all entries empty}\\
>   \implies\ &\text{net outflow}\ge c_{uv}>0\\
>   \implies\ &s\in X,\ t\notin X\quad\text{by conservation}.
>   \end{aligned}
>   $$
>
>   ${\implies X}$ defines a min cut with exit $uv$.

> [!NOTE]
>
> **Q1. Positive integer capacities, ${\boldsymbol{F^*>0}}$.** *(HW10, DPV 7.17, 7.21–7.22)*
>
> - **Critical.** Reducing its capacity by 1 lowers $F^*$.
> - **Bottleneck.** Raising its capacity by 1 raises $F^*$.
>
> **(a) Some critical edge must exist.**
>
> ✅ A min cut has positive capacity. Lower any exit to lower its bound.
>
> **(b) Every saturated edge of a max flow is critical.**
>
> ❌ Saturation in **some** max flow does not force saturation in **every** max flow.
>
> Send the unit directly from $u$ to $t$. This frees $uv,vt$ at the same value.
>
> ![The unit can go straight from u to t. On the residual cycle the other 2 steps cancel vt and uv.](assets/critical-cycle.svg)
>
> **(c) Critical ${\boldsymbol{\iff}}$ saturated in every max flow.**
>
> ✅ A critical edge leaves a min cut $\implies$ every max flow saturates it.
>
> Conversely, if all saturate it, losing 1 unit of capacity rules them all out.
>
> **(d) Every critical edge is a bottleneck.**
>
> ❌ Critical needs **some** min cut. Bottleneck needs **every** min cut.
>
> 2 equal edges in series are both critical. Neither is a bottleneck.
>
> **(e) Given 1 max flow $\boldsymbol{f}$, list all critical edges in ${\boldsymbol{O(n+m)}}$.**
>
> 1. Find the SCCs of $G_f$ by Kosaraju.
> 2. Scan original edges. Keep **saturated edges between distinct SCCs**.
>
> > For saturated $uv$, ${v\to u}$ is residual.
> >
> > Same SCC $\iff$ a residual cycle can cancel flow on $uv$ at unchanged value.
>
> **Time.** ${O(n+m)}$ for Kosaraju and 1 edge scan.

### 3.3.4 Flow repair

**Update an integral max flow in ${\boldsymbol{O(n+m)}}$ after a unit capacity change.**

Every cut changes by at most 1 $\implies$ at most 1 augmentation.

- **Increase.** Old flow feasible. Search for an augmenting path.
- **Decrease.** Keep the flow unless the edge is overloaded.

  Cancel 1 unit through it on a **positive-flow** cycle or $s$–$t$ path.

  Only path cancellation lowers the value. Then try 1 **residual** augmentation.

> [!NOTE]
>
> **Q1. Given integer capacities and edge flows, use ${\boldsymbol{O(n+m)}}$ time per task.** *(DPV 7.19, 7.22, Stanford CS161 HW8)*
>
> **(a) Decide whether the array is a max flow.**
>
> 1. Reject capacity violations or nonzero net flow at an internal vertex.
> 2. Run BFS from $s$ in $G_f$. Accept ${\iff t}$ is unreachable.
>
> **(b) Update an integral max flow after increasing $\boldsymbol{c_{uv}}$ by 1.**
>
> 1. The old flow stays feasible. BFS in the updated residual graph.
> 2. Augment if possible. The old min cut gains at most 1.
>
> **(c) Update an integral max flow after decreasing a positive $\boldsymbol{c_{uv}}$ by 1.**
>
> **Slack on $\boldsymbol{uv}$.** Keep the flow. Otherwise remove 1 unit through $uv$.
>
> **Search first on positive-flow edges of the original graph.**
>
> ![Subtract 1 on the whole cycle or on the entire path containing the overloaded edge.](assets/cancel.svg)
>
> 1. **Cycle.** If BFS from $v$ reaches $u$, close the cycle with $uv$.
>
>    Subtract 1 around it. The flow is feasible at the old maximum value.
>
> 2. **No cycle.** Decomposition puts $uv$ on a positive-flow $s\text{–}t$ path.
>
>    Find paths $s$ to $u$ and $v$ to $t$. They cannot meet or $v$ would reach $u$.
>
>    Subtract 1 along the entire path through $uv$. The value is now ${F^*-1}$.
>
> 3. **Restore.** The new optimum is ${F^*-1}$ or $F^*$ by the unit change.
>
>    1 residual augmentation recovers $F^*$ if possible.
>
> A constant number of searches and scans costs ${O(n+m)}$.

## 3.4 Flow reductions

### 3.4.1 Disjoint paths

**(a) Reduction to max flow**

**Goal.** Decide whether $k$ units can be routed under integer capacity limits.

Let $F^*$ be the max flow value. **Feasible ${\boldsymbol{\iff F^*\ge k}}$.**

Source capacity ${k\implies}$ test **${\boldsymbol{F^*=k}}$**.

> - ${(\Rightarrow)}$ Send 1 unit per route. Each resource limit becomes a capacity.
> - ${(\Leftarrow)}$ Take an **integral** max flow and decompose it into unit paths.
>
>   Choose $k$ paths. Each resource edge carries at most its capacity.

A fractional max flow need not itself specify valid indivisible routes.

**(b) Edge-disjoint paths**

==**Edge-disjoint**==. **No shared edge**. Give each edge capacity 1.

$$
\begin{aligned}
\max\#\text{ disjoint paths}&=F^*\\
&=\min\#\text{ edges to delete}.
\end{aligned}
$$

> *Proof.* Unit capacities $\implies$ the unit paths of an integral flow share no edge.
>
> Each deletion destroys at most 1 such path $\implies$ at least $F^*$ deletions.
>
> Deleting the $F^*$ exits of a min cut suffices.

For a simple directed graph, ${F^*\le\deg^+(s)\le n-1}$.

$\implies$ Ford–Fulkerson takes $O(nm)$ after removing isolated vertices.

> [!NOTE]
>
> **Q1. Run Ford–Fulkerson from ${\boldsymbol{f=0}}$ in a directed unit-capacity graph.** *((a–c) Berkeley CS170 Fall 2018 MT2 Q6, Stanford CS161 · (d) CS170 Fall 2014 MT2 Q4)*
>
> **No loops, duplicate arcs or isolated vertices.**
>
> **(a) The running time is $\boldsymbol{O(nm)}$.**
>
> ✅ ${F^*\le\deg^+(s)\le n-1}$. Each augmentation adds 1 and costs $O(m)$.
>
> **(b) In a DAG every residual capacity stays 0 or 1.**
>
> ✅ A DAG has no opposite arcs. Each unit edge is either unused or reversed.
>
> With opposite arcs, full $uv$ and empty $vu$ give ${c_f(v,u)=1+1=2}$.
>
> **(c) Unit edges force internally vertex-disjoint paths.**
>
> ❌ Paths may share a vertex via different edges.
>
> To limit each internal $v$ to 1 path, split it into $v_{\rm in}\xrightarrow{1}v_{\rm out}$.
>
> **(d) Minimize the max flow after deleting ${\boldsymbol{k\le F^*}}$ edges.**
>
> **Minimum possible new value** ${F^*-k}$.
>
> 1. Run Ford–Fulkerson in $O(nm)$. Find $A$ reachable from $s$ in the final $G_f$.
> 2. Delete any $k$ **original** edges leaving $A$. 1 scan takes ${O(n+m)}$.
>
> *Proof.*
>
> - **Any $\boldsymbol{k}$ deletions.** Each cut loses at most $k$, so ${F^*_{\rm new}\ge F^*-k}$.
> - **This set.** The chosen cut loses exactly $k$, so ${F^*_{\rm new}\le F^*-k}$.

### 3.4.2 Capacity limits

**(a) Vertex capacity**

**Split $\boldsymbol{v}$.** Replace $v$ by ${v_{\rm in}\to v_{\rm out}}$ of capacity $c_v$.

Replace every $uv$ by ${u_{\rm out}\to v_{\rm in}}$ with the original capacity.

![All arrivals enter v in and all departures leave v out. The central edge counts everyone passing through v.](assets/g11-split.svg)

==**Internally vertex-disjoint**==. **Only $\boldsymbol{s,t}$** may be shared.

$\implies$ Unit edge capacities and unit split edges at all internal vertices.

**(b) Multiple sources and sinks**

Add a super-source $S$ and a super-sink $Z$.

$$
S\xrightarrow{\text{supply limit}}s_i,\qquad t_j\xrightarrow{\text{demand limit}}Z.
$$

For a target of $k$ units, capacity $k$ suffices on unrestricted edges.

**(c) Undirected edge**

**Replace by 2 arcs**, each of capacity $c$.

> Cancel $y$ from opposite flows ${x\ge y}$. This leaves ${x-y\le c}$ at the same value.

> [!NOTE]
>
> **Q1. Reduce each variant to 1 source and 1 sink with edge capacities.** *(DPV 7.18)*
>
> **(a) Several sources and sinks. Maximize the total amount delivered.**
>
> **Maximize $\boldsymbol{S\textbf{–}Z}$ flow.** Add ${S\to s_i}$ and ${t_j\to Z}$, each of capacity $\infty$.
>
> - ${(\Rightarrow)}$ Send each net supply or demand along its new edge.
> - ${(\Leftarrow)}$ Delete $S,Z$ to recover a shipment of the same value.
>
> **(b) Setting every new terminal capacity to 1 preserves the optimum.**
>
> ❌ A unit edge limits an entire source or sink to 1.
>
> Use $\infty$, or ${1+\sum_{e\text{ finite}}c_e}$ to exceed any finite cut.
>
> **(c) Capping each incoming edge at $\boldsymbol{c_v}$ limits the total inflow to $\boldsymbol{c_v}$.**
>
> ❌ The sum may exceed $c_v$. All arrivals must share **1 limiting edge**.
>
> ![2 separate unit edges allow 2 arrivals. A single split edge limits all arrivals together.](assets/split-vertex.svg)
>
> **(d) Limit inflow at every vertex, including $\boldsymbol{t}$. No edge enters $\boldsymbol{s}$.**
>
> 1. Keep ${s_{\rm out}=s}$. Split each ${v\ne s}$ into ${v_{\rm in}\to v_{\rm out}}$ with capacity $c_v$.
> 2. Replace $uv$ by ${u_{\rm out}\to v_{\rm in}}$ with the original capacity.
> 3. Use **$\boldsymbol{t_{\rm out}}$** as sink. All arrivals, including those at $t$, cross a split edge.
>
> **Construction.** ${O(n+m)}$ for either variant.

> [!NOTE]
>
> **Q2. Can $\boldsymbol{k}$ spies reach consulates in $\boldsymbol{T}$ along directed railways?** *(HW10, 2024 HW10 · (d) prescribed destinations)*
>
> **Spy $\boldsymbol{i}$ starts at $\boldsymbol{s_i}$. Starts are distinct.**
>
> **Each city admits at most $\boldsymbol{c}$ spies, including starts and destinations.**
>
> Assume $c$ is a positive integer.
>
> ![Both spies can reach v. Their routes share its 1 capacity-c edge.](assets/spies.svg)
>
> **(a) Construct the network.**
>
> 1. **Cities.** Split every city with capacity $c$ on ${v_{\rm in}\to v_{\rm out}}$.
> 2. **Railways.** Give ${u_{\rm out}\to v_{\rm in}}$ capacity $\infty$ for each railway $uv$.
> 3. **Terminals.** ${S\to(s_i)_{\rm in}}$ has capacity 1. Each ${t_{\rm out}\to Z}$ has capacity $\infty$.
>
> Use $k$ for $\infty$. At most $k$ units leave $S$.
>
> **(b) Prove that all $\boldsymbol{k}$ spies can escape ${\boldsymbol{\iff F^*=k}}$.**
>
> - ${(\Rightarrow)}$ Send 1 unit along each escape route.
>
>   At most $c$ spies per city $\implies$ every split edge respects its capacity.
>
>   ${\implies F^*\ge k}$. The $k$ unit edges out of $S$ give ${F^*\le k}$.
>
> - ${(\Leftarrow)}$ Take an integral max flow of value $k$. Decompose it into $k$ unit paths.
>
>   All $k$ unit edges out of $S$ are saturated $\implies$ exactly 1 path per start.
>
>   Only consulates connect to $Z$. Each city edge carries at most $c$ paths.
>
> **(c) Recover all routes from an integral flow of value $\boldsymbol{k}$.**
>
> 1. DFS from $(s_i)_{\rm in}$ to $Z$ along positive flow.
> 2. Collapse split cities on that path to read spy $i$'s route.
> 3. Subtract 1 on the path and its start edge before the next DFS.
>
> **Time.** ${O(k(n+m))}$. 1 search per spy for $n$ cities and $m$ railways.
>
> **(d) The test still works if each spy must reach a specified consulate.**
>
> ❌ Flow permits **any** pairing, including $s_1$ to $t_2$ and $s_2$ to $t_1$.

### 3.4.3 Cut constraints

**Force ${\boldsymbol{u\in A\implies v\in A}}$** in a min cut $(A,B)$.

Add ${u\to v}$ of capacity $M$ above the cost of a known valid cut.

> The added edge costs ${M\iff u\in A,v\in B}$, exactly the forbidden placement.

**Forbid an entry ${\boldsymbol{u\to v}}$**. Add ${v\to u}$ of capacity $M$.

> Original entry $\iff$ added exit $\iff$ penalty $M$.

> [!NOTE]
>
> **Q1. In a simple DAG with $\boldsymbol{m}$ edges, find a smallest edge set $\boldsymbol{U}$.** *(Berkeley CS170 Fall 2014 Final Q15)*
>
> **Every $\boldsymbol{s\textbf{–}t}$ path must use exactly 1 edge in $\boldsymbol{U}$.**
>
> **Prune.** Search from $s$ and backward from $t$. Keep their intersection.
>
> Return $\varnothing$ if $s$ cannot reach $t$.
>
> ![The path s,b,a,t has 2 exits. A new edge from a to b charges this cut for its entry from b to a.](assets/once.svg)
>
> **(a) With unit capacities, the exits of any min cut work.**
>
> ❌ A cut forces **at least 1 exit**. The path $s,b,a,t$ has 2 exits.
>
> 2 disjoint paths $s,a,t$ and $s,b,t$ certify that this cut of size 2 is minimum.
>
> **(b) On the retained graph, describe all valid sets $\boldsymbol{U}$ as cuts.**
>
> **$\boldsymbol{U}$ is valid ${\boldsymbol{\iff U}}$ consists of all exits of a cut with no entry.**
>
> - ${(\Rightarrow)}$ Label $v$ by the number of edges in $U$ used on an $s$–$v$ path.
>
>   1. Append the same $v$–$t$ suffix to any 2 prefixes. Acyclicity permits it.
>
>      Both totals are 1 $\implies$ the 2 prefix counts agree.
>
>   2. The labels start at 0 and end at 1. Only edges in $U$ add 1.
>
>      ${\implies U}$ is exactly the set of exits from label 0. No edge goes back.
>
> - ${(\Leftarrow)}$ A path must leave $A$ to reach $t$. It cannot return.
>
> **(c) Minimize the number of exits subject to no entries. Use 1 min cut.**
>
> 1. Give each original edge $uv$ capacity 1. Add $vu$ of capacity ${m+1}$.
> 2. Find a min cut. Return its original exits.
>
> *Penalty.* An original entry $uv$ would make the reverse edge $vu$ an exit.
>
> The cut at $\{s\}$ costs at most ${m<m+1}$.
>
> $\implies$ No original edge enters the source side of a min cut.
>
> The remaining cost counts exactly the chosen edges.
>
> **Time.** ${O(n+m)}$ to prune, then $O(nm)$ with Ford–Fulkerson.
>
> No original arc enters $s$ in the retained DAG. Hence ${F^*\le\deg^+(s)\le n-1}$.

### 3.4.4 Time limits

**(a) Minimum feasible threshold**

1. **Test.** Fix a limit $b$. Build the network for that limit. Check ${F^*(b)\ge k}$.
2. **Monotonicity.** A larger $b$ preserves every feasible solution.
3. **Search.** Binary search the candidate limits for the first YES.

**Time.** $B$ sorted candidates and time $T$ per test ${\implies O(T\log(B+1))}$.

**(b) Arrival by a deadline**

**$\boldsymbol{k}$ units arrive by step ${\boldsymbol{b\iff F^*(s_0,t_b)\ge k}}$.** Use layers $0,\ldots,b$.

- **Travel** ${u_i\to v_{i+1}}$, capacity $c_{uv}$. Each step gets its own limit.
- **Wait** ${v_i\to v_{i+1}}$, capacity $k$. Early arrivals can wait at $t$.

> [!NOTE]
>
> **Q1. Move ${\boldsymbol{k\ge1}}$ people from $\boldsymbol{s}$ to ${\boldsymbol{t\ne s}}$ in the fewest nights.** *(MIT 6.046 Quiz 2 Q4, Maze Marathoner)*
>
> **Each night, wait or traverse 1 arc $\boldsymbol{uv}$ of positive integer capacity $\boldsymbol{c_{uv}}$.**
>
> **(a) On a single path of $\boldsymbol{L}$ unit-capacity edges, $\boldsymbol{k}$ people need $\boldsymbol{kL}$ nights.**
>
> ❌ **${\boldsymbol{L+k-1}}$ nights.** The last person waits at least ${k-1}$ nights at $s$.
>
> Start 1 person per night. Each spends $L$ nights in transit.
>
> ![2 people traverse a path of length 2 in 3 nights. The second waits at the source and the first waits at the destination.](assets/night-flow.svg)
>
> **(b) Test a deadline of $\boldsymbol{D}$ nights.**
>
> **Test.** Feasible by night ${D\iff F^*(s_0,t_D)\ge k}$.
>
> **Construction.** Use $v_i$ at time ${i=0,\ldots,D}$. Link successive times by
>
> $$
> \underbrace{u_i\xrightarrow{c_{uv}}v_{i+1}}_{\text{travel along }uv},
> \qquad
> \underbrace{v_i\xrightarrow{k}v_{i+1}}_{\text{wait at }v}.
> $$
>
> - ${(\Rightarrow)}$ Send 1 unit per person. Early arrivals wait at $t$.
> - ${(\Leftarrow)}$ Take $k$ unit paths from an integral max flow.
>
>   Each copy of $uv$ enforces the capacity for **1 night.**
>
> **(c) Find the fewest nights $\boldsymbol{D}$ to move all $\boldsymbol{k}$ people.**
>
> **Range.** BFS gives shortest length $L$. Reject if $t$ is unreachable.
>
> ${c_{uv}\ge1\implies}$ 1 departure per night works by ${H=L+k-1}$.
>
> **Monotonicity.** A later deadline permits waiting at $t$.
>
> **Search.** Binary search $[L,H]$ for the first YES.
>
> **Time.** Each network has ${D(m+n)}$ edges. Stop after sending $k$ units.
>
> $$
> \underbrace{O(kH(n+m))}_{\text{1 test}}
> \cdot\underbrace{O(\log(k+1))}_{k\text{ possible deadlines}}.
> $$
>
> The bound is pseudo-polynomial if $k$ is given in binary.

## 3.5 Bipartite graphs

### 3.5.1 Maximum matching

**Bipartite graph.** Split $V$ into $L$ and $R$. Every edge joins **$\boldsymbol{L}$ to $\boldsymbol{R}$**.

**Matching definitions**

A ==**matching**== $M$ is a set of edges with **disjoint endpoints**. **Free** = unmatched.

- **Maximal** $\iff$ no edge joins 2 free vertices.
- **Maximum** $\iff$ no matching has more edges.
- **Perfect** $\iff$ every vertex is matched.

✅ Maximum $\implies$ maximal. ❌ Maximal $\implies$ maximum.

**(a) Reduction to max flow**

**Maximum matching size $\boldsymbol{=}$ max flow value $\boldsymbol{F^*}$.**

For each edge $uv$ with ${u\in L,v\in R}$, use

$$
s\xrightarrow{1}u\xrightarrow{1\text{ or }\infty}v\xrightarrow{1}t.
$$

All pairs using the same vertex share its **unit-capacity terminal edge**.

![The 2 selected pairs use disjoint terminal edges. Reusing an endpoint would exceed its unit capacity.](assets/pairs.svg)

> *Proof.* Matching of size $k$ exists ${\iff F^*\ge k}$.
>
> - ${(\Rightarrow)}$ Send 1 unit per matched edge.
>
>   Disjoint endpoints $\implies$ each terminal edge carries at most 1 unit.
> - ${(\Leftarrow)}$ Take $k$ positive middle edges of an **integral** max flow.
>
>   Unit terminal edges $\implies$ each carries 1 and their endpoints are distinct.

**Time.** $O(nm)$ by Ford–Fulkerson after removing isolated vertices.

> ${F^*\le \frac n2}$ and the network has ${m+n=O(m)}$ edges.

**(b) Alternating paths**

==**Alternating path**==. Edges alternate outside and inside $M$.

**Augmenting path.** An alternating path with **2 free endpoints.**

**$\boldsymbol{M}$ is maximum ${\boldsymbol{\iff}}$ no augmenting path exists.**

Use unit capacities throughout. BFS starts at **all free left vertices.**

$$
\begin{aligned}
L\to R&\quad\text{unmatched edges},\\
R\to L&\quad\text{matched edges in reverse}.
\end{aligned}
$$

- Reach a free right vertex. **Flip** the path.

  It starts and ends unmatched $\implies$ remove $k$ matched edges and add ${k+1}$.

- Reach none. No residual $s$–$t$ path $\implies$ the flow and matching are maximum.

> [!NOTE]
>
> **Q1. Bipartite matching on $\boldsymbol{L,R}$. All edges at $\boldsymbol{s}$ and $\boldsymbol{t}$ have capacity 1.** *(Flows tutorial, DPV 7.23–7.24)*
>
> **(a) Adding free pairs until none remain gives a maximum matching.**
>
> ❌ **Maximal.** No single edge can be added.
>
> **Maximum.** No augmenting path exists, even after allowing partner changes.
>
> ![1 edge blocks both alternatives. Replacing it with those 2 increases the size.](assets/g110q-mat-a.svg)
>
> **(b) Positive middle edges in any max flow give a matching.**
>
> ❌ Use an **integral** flow. A fractional unit can split across partners.
>
> **(c) Middle capacities must be 1 to model maximum matching.**
>
> ❌ Terminal edges enforce 1 partner at most. Middle capacity 1 or $\infty$ works.
>
> A **vertex cover** meets every edge. Cutting a terminal edge selects its vertex.
>
> **(d) With unit capacities, every min cut selects a minimum cover this way.**
>
> ❌ A min cut can use a middle edge. On $s,u,v,t$, cutting $uv$ selects no vertex.
>
> Middle capacity $\infty$ forces every min cut to pay only for vertices.
>
> **(e) Maximum matching and minimum cover sizes agree in every graph.**
>
> ❌ Kőnig's theorem requires a **bipartite** graph. A triangle gives ${1<2}$.

### 3.5.2 Minimum vertex cover

A ==**vertex cover**== contains **at least 1 endpoint of every edge**.

**(a) Kőnig's theorem**

In a **bipartite graph**, let $M$ be a matching and $C$ a vertex cover.

$$
\underbrace{\max |M|}_{\text{matching}}
=\underbrace{F^*}_{\text{max flow}}
=\underbrace{\min_{A,B}\operatorname{cap}(A,B)}_{\text{min cut}}
=\underbrace{\min |C|}_{\text{vertex cover}}.
$$

**Construction.** For each $uv$ with ${u\in L,v\in R}$, set

$$
s\xrightarrow{1}u\xrightarrow{\infty}v\xrightarrow{1}t.
$$

Use ${|L|+1}$ for $\infty$. Cutting all edges out of $s$ costs only $|L|$.

**(b) Read a minimum cover from a max flow**

From $s$ in the final residual graph, mark **reached $\boldsymbol{A}$** and **unreached $\boldsymbol{B}$**.

$$
C_{\min}=\underbrace{(L\cap B)}_{\text{left, unreached}}\cup
\underbrace{(R\cap A)}_{\text{right, reached}}.
$$

![Selecting the left endpoint cuts s to u. Selecting the right endpoint cuts v to t.](assets/cut-units.svg)

> *Proof.* Each $s$–$t$ path through a pair $uv$ must lose at least 1 edge.
>
> 1. **Min cut to cover.** No min cut pays $\infty$. For every $uv$,
>
>    $$
>    \begin{aligned}
>    &\neg(u\in A\land v\in B)\\
>    \iff\ &\underbrace{u\in B}_{s\to u\text{ cut}}\ \lor\
>              \underbrace{v\in A}_{v\to t\text{ cut}}.
>    \end{aligned}
>    $$
>
>    Each vertex has **1 terminal edge**, shared by all its pairs.
>
>    $\implies$ These vertices cover every edge. Their count equals the cut capacity.
>
> 2. **Cover to cut.** For any cover $C$, choose
>
>    $$
>    A=\{s\}\cup(L\setminus C)\cup(R\cap C).
>    $$
>
>    ${u\in L\setminus C\implies}$ every neighbor lies in ${R\cap C}$.
>
>    $\implies$ No middle edge leaves $A$. Exactly $|C|$ terminal edges do.
>
>    $\implies$ Min cut capacity $\le |C|$. The cover from a min cut is optimal.

**(c) Unit middle edges**

**Integral max flow.** An arbitrary min cut may pay for a middle edge.

**Use the cut from residual BFS.** Let $R_s$ be the vertices reached from $s$.

**Minimum cover** ${=(L\setminus R_s)\cup(R\cap R_s)}$.

> For ${u\in L\cap R_s}$, every neighbor $v$ is reached.
>
> - Unmatched ${uv\implies}$ follow ${u\to v}$.
> - Matched ${uv\implies}$ BFS reached $u$ through ${v\to u}$.
>
> $\implies$ No middle edge leaves $R_s$. Use the same cover formula.

> [!NOTE]
>
> **Q1. Find a maximum matching and a minimum vertex cover.** *(Lec 11.0, DPV 7.23 · (c) unit-capacity variant)*
>
> **(a) Augment ${\boldsymbol{M=\{1B,3A,4E\}}}$.**
>
> From free left vertices go right on **unmatched** edges, left on **matched** edges.
>
> ![An alternating path leads from free vertex 2 to free vertex C.](assets/match-flip.svg)
>
> $$
> 2\to B\to1\to A\to3\to C
> \implies
> \begin{cases}
> \text{remove }1B,3A,\\
> \text{add }2B,1A,3C.
> \end{cases}
> $$
>
> 2 free endpoints gain partners. Internal vertices switch partners.
>
> ${\implies M'=\{1A,2B,3C,4E\}}$ has 1 extra edge.
>
> **(b) Alternating path ${\boldsymbol{\implies}}$ augmenting path.**
>
> ❌ To **augment**, an alternating path must join 2 free endpoints.
>
> **(c) Recover a minimum cover from the final unit-capacity residual BFS.**
>
> ![The remaining free left vertex 5 reaches B and E, then 2 and 4. The right panel highlights the resulting cover.](assets/match-out.svg)
>
> **From 5**, the only free left vertex, reach $B,E$, then their partners $2,4$.
>
> No free right vertex is reachable ${\implies M'}$ is maximum.
>
> $$
> C^*=\underbrace{\{1,3\}}_{\text{unreached left}}\cup
>      \underbrace{\{B,E\}}_{\text{reached right}}.
> $$
>
> *Coverage.* $1,3$ cover their edges. All neighbors of $2,4,5$ are in $\{B,E\}$.
>
> *Minimum.* The 4 disjoint edges of $M'$ require 4 distinct vertices.

### 3.5.3 Assignments

**At most $\boldsymbol{c_u}$ assignments to $\boldsymbol{u}$, $\boldsymbol{c_v}$ to $\boldsymbol{v}$, 1 per eligible pair $\boldsymbol{uv}$.**

$$
s\xrightarrow{c_u}u\xrightarrow{1}v\xrightarrow{c_v}t.
$$

Integer limits $\implies$ an integral max flow selects whole pairs.

> [!NOTE]
>
> **Q1. Each of ${\boldsymbol{m\ge1}}$ days needs 1 driver from a nonempty set $\boldsymbol{S_i}$.** *((a–b) MIT 6.046 Quiz 2 Q5, adapted · (c) load variant · (d) CS3001 Tutorial 4 Q19, adapted)*
>
> **Driver ${\boldsymbol{j\in\{1,\ldots,n\}}}$ has a nonnegative integer limit $\boldsymbol{c_j}$ on days worked.**
>
> **(a) ${\boldsymbol{\sum_{j=1}^n c_j\ge m\implies}}$ every day can be covered.**
>
> ❌ Total capacity ignores eligibility. Some days may all require the same driver.
>
> **(b) Find the maximum number of days that can be covered.**
>
> **Answer.** $F^*$. Use 1 vertex per driver and per day.
>
> $$
> s\xrightarrow{c_j}p_j\xrightarrow[\ j\in S_i\ ]{1}D_i\xrightarrow{1}t.
> $$
>
> - ${(\Rightarrow)}$ Send 1 unit per covered day through its assigned driver.
> - ${(\Leftarrow)}$ Return all pairs $p_jD_i$ carrying 1 unit in an integral max flow.
>
>   Each day receives at most 1 unit. Driver $j$ sends at most $c_j$ units.
>
> **Cost per test** ${T=O(m(n+m+a))}$, where ${a=\sum_{i=1}^m|S_i|}$.
>
> At most $m$ unit augmentations, 1 graph scan per augmentation.
>
> **(c) Drop driver limits. Cover all days with minimum maximum load.**
>
> **Test.** Set every source capacity to $b$. All days covered ${\iff F^*(b)=m}$.
>
> **Monotonicity.** A larger $b$ preserves every assignment.
>
> **Search.** Binary search $[1,m]$ for the first YES. Use its integral max flow.
>
> **Time.** ${O(T\log(m+1))}$. Each $S_i$ is nonempty, so ${b=m}$ works.
>
> **Now each driver serves at most once. Eligible pairs have travel times.**
>
> **(d) Maximize days covered, then minimize the longest trip.**
>
> Find the maximum matching size $r$ with **all** eligible pairs.
>
> **Test.** Keep trips of time $\le b$. Feasible ${\iff F^*(b)=r}$, even when ${r<m}$.
>
> **Monotonicity.** A larger $b$ preserves every assignment.
>
> **Search.** Binary search sorted travel times for the first YES. Return its matching.
>
> **Time.** ${O(T\log(a+1))}$ including sorting and all tests.

> [!NOTE]
>
> **Q2. Round each entry of a nonnegative ${\boldsymbol{n\times n}}$ matrix to its floor or ceiling.** *(MIT 6.046 Spring 2012 Practice Quiz 2 Q2)*
>
> **Preserve all row and column sums, which are integers.**
>
> **(a) Rounding to the nearest integer preserves every sum.**
>
> ❌ Rounding errors can add up within a row or column.
>
> ![The fractional parts sum to the blue row and column requirements. Green entries round up. The gray integer cannot change.](assets/round-matrix.svg)
>
> **(b) Build a flow network.**
>
> 1. Take floors. Let ${p_{ij}=a_{ij}-\lfloor a_{ij}\rfloor}$.
> 2. Row $i$ needs ${r_i=\sum_{j=1}^n p_{ij}}$ extra units. Column $j$ needs ${c_j=\sum_{i=1}^n p_{ij}}$.
> 3. 1 unit on $R_iC_j$ rounds up $a_{ij}$, meeting both needs. Omit integer cells.
>
> $$
> s\xrightarrow{r_i}R_i\xrightarrow[\ p_{ij}>0\ ]{1}C_j\xrightarrow{c_j}t.
> $$
>
> **(c) A valid rounding always exists.**
>
> ✅ The fractional parts already give a feasible flow saturating both sides.
>
> 1. Send $p_{ij}$ from $R_i$ to $C_j$. The sums are exactly $r_i,c_j$.
> 2. The original sums and the floors are integers, so $r_i,c_j$ are integers.
>
>    $\implies$ An **integral** max flow fills the same terminal edges.
>
> 3. Round up exactly the cells carrying 1.
>
> **Time.** $O(n^4)$. At most $n^2$ units, $O(n^2)$ edges per augmentation.

## 3.6 Global min cut

### 3.6.1 Fixed source

**Goal.** Split a connected undirected graph into 2 nonempty sides.

Minimize the number $\lambda(G)$ of crossing edges. No terminals are prescribed.

**Fix any $\boldsymbol{s}$.** Compute the $s$–$t$ min cut value $\lambda(s,t)$ for each ${t\ne s}$.

$$
\lambda(G)=\min_{t\ne s}\lambda(s,t).
$$

> - Every $s$–$t$ cut is a candidate ${\implies\lambda(G)\le\min_{t\ne s}\lambda(s,t)}$.
> - Some $t$ lies opposite $s$ in a global min cut ${\implies\lambda(s,t)\le\lambda(G)}$.

Use unit capacity both ways. Arcs into $s$ or out of $t$ never leave the source side.

Simple graph ${\implies F^*\le\deg(s)\le n-1}$.

$\implies$ Ford–Fulkerson costs ${(n-1)O(nm)=O(n^2m)}$.

### 3.6.2 Karger's algorithm

**(a) Random contraction**

**Input.** A connected undirected graph on ${n\ge2}$ vertices.

==**Monte Carlo**==. Exactly **${\boldsymbol{n-2}}$ contractions**. May miss the min cut.

1. **Contraction.** Pick an edge uniformly and merge its endpoints.
2. Delete loops. **Keep parallel edges**, each with its own chance of selection.
3. Stop at 2 vertices. Return the edges between them.

**Contraction cannot lower the minimum.** Each remaining cut lifts at equal cost.

**(b) Cost of 1 run**

**$\boldsymbol{O(n^2)}$** using a matrix of edge multiplicities with row sums.

1. With $m_k$ edges left, draw a uniform index from $1,\ldots,2m_k$.
2. Locate the row and column by cumulative counts. Each edge has 2 entries.
3. Merge both rows and columns and clear loops. Cost $O(n)$ per contraction.

> [!NOTE]
>
> **Q1. 2 triangles joined by the bridge ${\boldsymbol{K=\{cd\}}}$. Run Karger's algorithm.** *(Karger tutorial, adapted)*
>
> ![Contracting ab leaves 2 parallel edges incident to c.](assets/contract.svg)
>
> **(a) A contraction can lower the global min cut value.**
>
> ❌ Keeping merged vertices together lifts every cut at unchanged cost.
>
> **(b) Sampling adjacent pairs uniformly is equivalent to sampling edges.**
>
> ❌ A pair with $r$ parallel edges must be $r$ times as likely as a single-edge pair.
>
> **(c) Karger always returns a min cut. Only the running time varies.**
>
> ❌ **Monte Carlo.** Exactly ${n-2}$ contractions. The cut need not be minimum.
>
> **(d) Success on this graph has probability at least $\boldsymbol{\frac12}$.**
>
> ❌ The bridge must survive all 4 steps. Each removes at least 1 edge.
>
> With $m'$ edges left, the bridge survives 1 step with probability ${1-\frac1{m'}}$.
>
> The 4 steps start with at most $7,6,5,4$ edges respectively.
>
> $$
> \Pr[\text{success}]\le
> \frac67\cdot\frac56\cdot\frac45\cdot\frac34=\frac37<\frac12.
> $$
>
> **(e) A uniform random cut succeeds with probability $\boldsymbol{\ge \frac{2}{n(n-1)}}$.**
>
> ❌ Fix 1 vertex's side. The other vertices give ${2^{n-1}-1}$ nontrivial cuts.
>
> The 6-vertex graph has 1 bridge. Its cut is the only minimum.
>
> ${\implies\Pr[\text{success}]=\frac1{2^5-1}=\frac1{31}<\frac1{15}}$.

### 3.6.3 Success probability

**(a) 1 fixed min cut**

For **any fixed** min cut $K$ in a connected undirected graph,

$$
\Pr[\text{output }K]\ge p=\frac{2}{n(n-1)}.
$$

> *Proof.* $K$ survives $\iff$ no contraction picks an edge of $K$.
>
> 1. Suppose $K$ survives to a graph $G_k$ with $k$ vertices and $m_k$ edges.
>
>    ![Every merged vertex X defines a cut of the original graph. Parallel copies all count.](assets/contract-degree.svg)
>
>    The edges incident to each merged vertex form a cut in the original graph.
>
>    $$
>    \begin{aligned}
>    \implies\ &\deg(v)\ge |K|\quad\text{for all remaining }v\\
>    \implies\ &2m_k=\sum_{v\in V(G_k)}\deg(v)\ge k|K|\\
>    \implies\ &\Pr[\text{hit }K\text{ next}\mid G_k]
>                 =\frac{|K|}{m_k}\le\frac2k.
>    \end{aligned}
>    $$
>
> 2. Multiply the **conditional** survival probabilities for ${k=n,\ldots,3}$.
>
>    $$
>    \begin{aligned}
>    \Pr[\text{output }K]&\ge\prod_{k=3}^n\frac{k-2}{k}\\
>    &=\frac{2(n-2)!}{n!}=\frac2{n(n-1)}.
>    \end{aligned}
>    $$

**(b) Independent repetitions**

**Keep the smallest cut** in ${r=\lceil n(n-1)\ln n\rceil}$ independent runs.

✅ Failure probability $\le n^{-2}$. Total time **$\boldsymbol{O(n^4\log n)}$.**

> Each run returns a fixed min cut $K$ with probability at least ${p=\frac{2}{n(n-1)}}$.
>
> Failure requires missing $K$ in every run.
>
> $$
> \Pr[\text{failure}]\le(1-p)^r\le e^{-pr}\le e^{-2\ln n}=n^{-2}.
> $$

**(c) Number of min cuts**

**At most $\boldsymbol{\binom n2}$** for connected undirected graphs.

A cycle attains the bound. A tree has ${n-1}$ min cuts.

> *Proof.* The $N$ possible min-cut outputs are mutually exclusive.
>
> Each occurs with probability at least ${p=2/(n(n-1))}$.
>
> $$
> \begin{aligned}
> &Np\le\sum_{K\text{ minimum}}\Pr[\text{output }K]\le1\\
> \implies\ &N\le\frac1p=\binom n2.
> \end{aligned}
> $$

❌ The bound extends to directed graphs. Only exits count, allowing many ties.

> [!NOTE]
>
> **Q1. Run Karger on a connected undirected graph.** *(Stanford online Theory Q9 and variants)*
>
> **For each fixed min cut $\boldsymbol{K}$, ${\boldsymbol{\Pr[\textbf{output }K]\ge p=\frac{2}{n(n-1)}}}$.**
>
> ![A cycle needs 2 deletions to disconnect. A tree needs 1.](assets/global-count.svg)
>
> **(a) An undirected cycle has exactly $\boldsymbol{\binom n2}$ global min cuts.**
>
> ✅ Removing 1 edge leaves a path. Any 2 disconnect the cycle.
>
> ${\binom n2p=1\implies}$ all $\binom n2$ min cuts have probability exactly $p$.
>
> **(b) Every min cut has probability exactly $\boldsymbol{p}$ on every input.**
>
> ❌ $p$ is a **lower bound.** In a tree, every edge defines a min cut.
>
> By symmetry each edge survives last with probability ${\frac1{n-1}>p}$ for ${n>2}$.
>
> **(c) Directed graphs have only polynomially many global min cuts.**
>
> ❌ Unit edges ${s\to v_i\to t}$ for ${1\le i\le n-2}$, plus ${t\to s}$.
>
> ![2 choices of the blue side A in a strongly connected directed graph.](assets/directed.svg)
>
> For any subset $X$ of the $v_i$, only ${t\to s}$ leaves ${A=\{t\}\cup X}$.
>
> Strong connectivity excludes cut value 0 $\implies$ at least $2^{n-2}$ min cuts.

# 4. P, NP and reductions

## 4.1 Complexity classes

### 4.1.1 P and NP

==**Decision problem**==. Output YES or NO. ==**Input size**== $N$ counts **bits.**

**(a) Complexity class definitions**

| Class | Requirement on inputs of length $N$ |
|---|---|
| ==**P**== | **Solve** in polynomial time |
| ==**NP**== | **Verify** a polynomial-length YES witness in polynomial time |
| ==**EXP**== | **Solve** in time $2^{p(N)}$ for some polynomial $p$ |
| ==**Solvable**== | **Always halt** with the correct answer |

**NP** = nondeterministic polynomial time.

**Search problem** (course definition) = a decision problem in NP.

**Find a solution** = return a YES witness or report NO.

**(b) YES certificate**

==**Certificate**== $y$. Polynomial length bound $q(N)$ and polynomial-time verifier $V$.

$$
x\text{ is YES}\iff\exists y\text{ with }|y|\le q(N),\quad V(x,y)=1.
$$

- **YES**. At least 1 certificate passes.
- **NO**. Every candidate within the bound fails.

✅ Only **YES** needs a certificate.

**(c) Inclusions**

$$
\mathbf P\subseteq\mathbf{NP}\subseteq\mathbf{EXP}\subseteq\text{solvable}.
$$

> 1. **${\boldsymbol{\mathbf P\subseteq\mathbf{NP}}}$.** Ignore $y$ and run the solver.
> 2. **${\boldsymbol{\mathbf{NP}\subseteq\mathbf{EXP}}}$.** Enumerate certificates and run the verifier.
>
>    $$
>    \sum_{i=0}^{q(N)}2^i<2^{q(N)+1}
>    \implies T(N)\le2^{q(N)+1}\operatorname{poly}(N).
>    $$
>
> 3. **${\boldsymbol{\mathbf{EXP}\subseteq\textbf{solvable}}}$.** The time bound is finite.

**(d) Problem versus algorithm**

- ==**Tractable**==. **Some** polynomial-time solver exists.
- ==**Intractable**==. **No** polynomial-time solver exists.

❌ An exponential **upper bound** rules out a faster algorithm.

> [!NOTE]
>
> **Q1. Partition $\boldsymbol{n}$ indivisible jobs equally between 2 machines.** *(Pre-lecture, Partition)*
>
> **Durations $\boldsymbol{a_i}$ are positive integers with total ${\boldsymbol{S=\sum_{i=1}^n a_i}}$.**
>
> **(a) Give a YES certificate for $\boldsymbol{3,1,1,2,2,1}$ and a general verifier.**
>
> **Certificate.** ${x\in\{0,1\}^n}$. Mark jobs 1 and 4.
>
> **Check.** ${2\sum_{i=1}^n a_i x_i=S}$ in $O(n)$ additions. Here ${2(3+2)=10}$.
>
> **(b) Prove NO for $\boldsymbol{3,3,3,1}$.**
>
> Subset sums are $0$ or $1\bmod 3$. The target is ${5\equiv2\pmod 3}$.
>
> **(c) The definition of NP requires short certificates for NO instances.**
>
> ❌ NP requires short certificates for **YES** instances only.
>
> **(d) The $\boldsymbol{O(nS)}$ DP puts Partition in P.**
>
> ❌ **Pseudo-polynomial.** $S$ is a sum of values given in binary.
>
> $n$ inputs of $n$ bits each ${\implies N=n^2}$ bits, but $S$ can reach ${n(2^n-1)}$.

### 4.1.2 Polynomial reductions

**(a) Polynomial reduction**

==**${\boldsymbol{A\le_p B}}$**==. Solve **$\boldsymbol{A}$** using a solver for **$\boldsymbol{B}$.**

- Polynomial extra work. Each call has polynomial input length.
- Polynomially many calls, **possibly 0**. Later calls can use earlier answers.

==**Polynomial equivalence**==. ${A\cong_p B\iff A\le_p B}$ and ${B\le_p A}$.

**(b) 1 call with the same answer**

1. **Construction.** Map an input $x$ of $A$ to an input $f(x)$ of $B$.
2. **Correctness.** Prove ${x\in A\iff f(x)\in B}$.

   - ${(\Rightarrow)}$ A solution of $x$ gives a solution of $f(x)$.
   - ${(\Leftarrow)}$ A solution of $f(x)$ gives a solution of $x$.
3. **Time.** Construct $f(x)$ in polynomial time, including writing the output.

**(c) NP-hard and NP-complete definitions**

- $B$ is ==**NP-hard**== $\iff$ **${\boldsymbol{X\le_p B}}$** for **every ${\boldsymbol{X\in\mathbf{NP}}}$**.
- $B$ is ==**NP-complete**== $\iff$ **${\boldsymbol{B\in\mathbf{NP}}}$** and **$\boldsymbol{B}$ is NP-hard**.

**Known NP-complete $\boldsymbol{A}$** and **${\boldsymbol{A\le_p B}}$** ${\implies B}$ is NP-hard.

**(d) Consequences of ${\boldsymbol{A\le_p B}}$**

![A polynomial solver transfers to the left. Hardness transfers to the right.](assets/reduction.svg)

- **Solver transfers left.** ${B\in\mathbf P\implies A\in\mathbf P}$.

  Contrapositive. ${A\notin\mathbf P\implies B\notin\mathbf P}$.
- **Hardness transfers right.** $A$ NP-hard ${\implies B}$ NP-hard.

  Composition. ${X\le_p A}$ and ${A\le_p B\implies X\le_p B}$.

❌ Either converse follows from ${A\le_p B}$ alone.

> [!NOTE]
>
> **Q1. Assume ${\boldsymbol{A\le_p B}}$.** *(Pre-lecture, Berkeley CS170 · (f) CS170 Spring 2009 Final Q6)*
>
> **(a) ${\boldsymbol{A\in\mathbf P\implies B\in\mathbf P}}$.**
>
> ❌ ${B\in\mathbf P\implies A\in\mathbf P}$. An easy $A$ can ignore $B$.
>
> **(b) $\boldsymbol{B}$ NP-hard ${\boldsymbol{\implies A}}$ NP-hard.**
>
> ❌ $A$ NP-hard ${\implies B}$ NP-hard. The reverse direction uses ${B\le_p A}$.
>
> **(c) $\boldsymbol{A}$ NP-complete ${\boldsymbol{\implies B}}$ NP-complete.**
>
> ❌ Only NP-hardness follows. We still need ${B\in\mathbf{NP}}$.
>
> **(d) For a search problem $\boldsymbol{B}$, ${\boldsymbol{3\textbf{-SAT}\le_p B}}$ proves NP-completeness.**
>
> ✅ **In NP.** Search problem ${\implies B\in\mathbf{NP}}$.
>
> **NP-hard.** 3-SAT is NP-complete and ${3\text{-SAT}\le_p B}$.
>
> **(e) A direct translation need only send YES to YES.**
>
> ❌ ${x\in A\iff f(x)\in B}$. A NO must remain NO too.
>
> **Partition $\boldsymbol{3n}$ vertices into 3 independent $\boldsymbol{n}$-sets.**
>
> **Make each independent $\boldsymbol{n}$-set a vertex. Join disjoint sets.**
>
> **(f) Testing the new graph for a triangle is a polynomial reduction.**
>
> ❌ The graph can be exponential even though a triangle gives a partition.
>
> With $3n$ isolates, choosing 1 from each of $n$ triples gives $3^n$ vertices.

### 4.1.3 P versus NP

**(a) 1 polynomial-time solver**

**Open problem.** It is unknown whether ${\mathbf P=\mathbf{NP}}$.

$$
\mathbf P=\mathbf{NP}
\iff \text{some NP-complete problem is in }\mathbf P.
$$

> - ${(\Rightarrow)}$ Every NP-complete problem is in ${\mathbf{NP}=\mathbf P}$.
> - ${(\Leftarrow)}$ Every problem in NP reduces to that 1 polynomial-time solver.
>
>   ${\implies\mathbf{NP}\subseteq\mathbf P}$. Also ${\mathbf P\subseteq\mathbf{NP}}$.

![Assuming P differs from NP, the intersection of NP and NP-hard gives NP-complete. HALTING is outside NP.](assets/np-regions.svg)

**(b) Reductions with 0 calls**

With **0 calls allowed**, ${\mathbf P=\mathbf{NP}\implies}$ every ${B\in\mathbf{NP}}$ is NP-complete.

> Every ${X\in\mathbf{NP}}$ can be solved directly in polynomial time.
>
> ${\implies X\le_p B}$ with 0 calls, so $B$ is NP-hard.

> [!NOTE]
>
> **Q1. Which conclusions follow from the stated bounds and reductions?** *(Lec 12, MIT 6.006, Berkeley CS170 · (b) DPV 8.17, adapted)*
>
> **(a) ${\boldsymbol{X\in\mathbf{NP}}}$ and ${\boldsymbol{X\in\mathbf P\implies\mathbf P=\mathbf{NP}}}$.**
>
> ❌ ${X\in\mathbf P}$ already gives ${X\in\mathbf{NP}}$. **NP-complete** $X$ in P would suffice.
>
> **(b) For ${\boldsymbol{X\in\mathbf{NP}}}$, exponential enumeration proves intractability.**
>
> ❌ Enumeration gives an **upper bound**. A faster solver could still exist.
>
> **(c) Printing $\boldsymbol{1,\ldots,m}$ takes polynomial time in the bit length of $\boldsymbol{m}$.**
>
> ❌ An $N$-bit positive $m$ requires at least $2^{N-1}$ outputs.
>
> **(d) If ${\boldsymbol{\mathbf P\ne\mathbf{NP}}}$ and $\boldsymbol{X}$ is NP-complete, ${\boldsymbol{X\not\le_p 2\textbf{-COLORING}}}$.**
>
> ✅ 2-coloring is in P by BFS. The reduction would put NP-complete $X$ in P.
>
> **(e) 0 calls allowed. ${\boldsymbol{\mathbf P=\mathbf{NP}\implies}}$ all NP problems are NP-complete.**
>
> ✅ For any ${X,Y\in\mathbf{NP}}$, solve $Y$ directly in polynomial time.
>
> ${\implies Y\le_p X}$ with 0 calls. Thus $X$ is NP-hard and in NP.

### 4.1.4 Undecidability

**Undecidable** $\iff$ no algorithm halts with the correct answer on every input.

- ✅ Undecidable $\implies$ outside NP, since ${\mathbf{NP}\subseteq\text{solvable}}$.
- ❌ NP-hard $\implies$ in NP. Hardness gives reductions to the problem.

> [!IMPORTANT]
>
> **Example. HALTING is NP-hard and outside NP**
>
> **Input.** Program $P$ and input $x$. YES ${\iff P(x)}$ halts.
>
> - ✅ ${3\text{-SAT}\le_p\text{HALTING}\implies}$ NP-hard.
> - ❌ NP-complete. ${\mathbf{NP}\subseteq\text{solvable}}$ and HALTING is unsolvable.

> [!NOTE]
>
> **Q1. Does program $\boldsymbol{P}$ stop on input $\boldsymbol{x}$?** *(Lec 12, HALTING)*
>
> **(a) Simulating $\boldsymbol{P(x)}$ decides HALTING.**
>
> ❌ A nonterminating run never returns NO.
>
> **(b) Derive a contradiction from a decider $\boldsymbol{H}$.**
>
> Assume ${H(P,x)=1\iff P(x)}$ halts. Define $A$ to reverse the prediction.
>
> $$
> A(P)=\begin{cases}
> \text{loop forever}& H(P,P)=1,\\
> \text{halt}&H(P,P)=0.
> \end{cases}
> $$
>
> **Self-input** ${P=A}$.
>
> $$
> A(A)\text{ halts}\iff H(A,A)=0\iff A(A)\text{ loops}.
> $$
>
> **(c) HALTING is NP-hard.**
>
> ✅ ${3\text{-SAT}\le_p\text{HALTING}}$.
>
> 1. **Construction.** Map $\phi$ to $(P,\phi)$ with a fixed program $P$.
>
>    $P$ tries all assignments. Halt on success. Loop forever if all fail.
> 2. **Correctness.** $\phi$ is satisfiable ${\iff P(\phi)}$ halts.
> 3. **Time.** Write $(P,\phi)$ in $O(|\phi|)$ time. The reduction never runs $P$.
>
> **(d) HALTING belongs to NP.**
>
> ❌ ${\mathbf{NP}\subseteq\text{solvable}}$. HALTING is unsolvable.

### 4.1.5 Decision and search

**(a) 3 versions of TSP**

Complete undirected graph with ${n\ge3}$ cities, $m$ edges, nonnegative integer costs.

A **tour** visits every city once and returns to its start.

- **Decision.** YES $\iff$ some tour costs at most $b$.
- **Search.** Return a tour of cost $\le b$ or report none.
- **Optimization.** Return a cheapest tour.

**(b) Decision and optimization**

**TSP decision $\boldsymbol{\cong_p}$ TSP optimization.**

- **Decision $\boldsymbol{\le_p}$ optimization.** Return YES ${\iff OPT\le b}$.
- **Optimization $\boldsymbol{\le_p}$ decision.** Find the least feasible $b$, then recover a tour.

**(c) Minimum cost by binary search**

Let $W$ be the sum of all edge costs. Then ${0\le OPT\le W}$.

1. **Test.** ${D(G,b)=\mathrm{YES}\iff b\ge OPT}$.
2. **Monotonicity.** Larger budgets preserve every YES.
3. **Search.** Binary search $[0,W]$ for the first YES. Return its budget.

**Time.** ${O(\log(W+2))}$ calls. If each cost has at most $b'$ bits,

$$
W<m\,2^{b'}\implies\log_2(W+2)=O(\log m+b').
$$

❌ Linear search over budgets is polynomial in input bits. $W$ can be exponential.

**(d) Recovering an optimal tour**

**Recover a tour of cost $\boldsymbol{OPT}$ with at most $\boldsymbol{m}$ more calls.** Fix budget $OPT$.

1. On the **current graph**, raise 1 untested edge cost by ${OPT+1}$.
2. **YES.** Keep the increase. **NO.** Undo it.
3. After testing every edge, return the unchanged edges.

> *Proof.* Nonnegative costs $\implies$ a tour within budget uses no increased edge.
>
> - **YES.** At least 1 optimal tour survives without this edge.
> - **NO.** Every remaining optimal tour needs this edge.
>
> $\implies$ Any surviving tour consists exactly of the unchanged edges.

> [!NOTE]
>
> **Q1. Each solver returns only YES or NO.** *((a–c) HW11, DPV 8.1–8.2 · (d) SAT variant)*
>
> **TSP has nonnegative integer costs of sum $\boldsymbol{W}$.**
>
> **(a) Testing budgets $\boldsymbol{0,1,2,\ldots}$ until YES takes polynomially many calls.**
>
> ❌ A linear scan takes ${OPT+1}$ calls. A $b$-bit cost can be as large as ${2^b-1}$.
>
> **Search.** Binary search $[0,W]$ for the first YES in ${O(\log(W+2))}$ calls.
>
> A Hamiltonian path visits each vertex exactly once. Assume such a path exists.
>
> Test every edge deletion on the **original** graph.
>
> **(b) The edges giving NO form a Hamiltonian path.**
>
> ❌ Only edges common to **all** Hamiltonian paths give NO.
>
> Different deletions can leave different paths.
>
> ![Deleting 1 edge permanently forces both remaining edges. Testing independently would discard all 3.](assets/keep-path.svg)
>
> **(c) Given a Hamiltonian path test $\boldsymbol{D(G)}$, recover a path.**
>
> 1. Return failure if $D(G)$ is NO.
> 2. Test ${D(G-e)}$ for each edge $e$ on the **current graph.**
>    - **YES.** Delete $e$. A Hamiltonian path remains.
>    - **NO.** Keep $e$. Every surviving path needs it.
> 3. Return the remaining path. At most ${|E|+1}$ calls.
>
> **Correctness.** A path survives. Every kept edge belongs to it.
>
> **(d) Find a satisfying assignment using at most ${\boldsymbol{n+1}}$ SAT calls.**
>
> 1. Test the formula. Stop on NO.
> 2. With earlier choices fixed, test ${x_i=1}$ for ${i=1,\ldots,n}$.
>    - **YES.** Keep ${x_i=1}$.
>    - **NO.** A solution still exists, so it must use ${x_i=0}$.
> 3. Return the $n$ fixed bits. Each step preserves satisfiability.

## 4.2 NP-completeness proofs

### 4.2.1 Proof by reduction

**(a) Proof for a target problem $\boldsymbol{B}$**

**In NP.** Give a polynomial-length YES certificate and a polynomial-time check.

**NP-hard.** Choose a known NP-complete $A$. Prove **${\boldsymbol{A\le_p B}}$.**

1. **Construction.** Map $x$ to $f(x)$.
2. **Correctness.** Prove ${x\in A\iff f(x)\in B}$.
3. **Time.** Bound the construction by a polynomial in $|x|$.

> $A$ NP-complete ${\implies X\le_p A\le_p B}$ for every ${X\in\mathbf{NP}}$.
>
> ${\implies B}$ is NP-hard. Together with ${B\in\mathbf{NP}}$, this gives NP-completeness.

**(b) Special cases and generalizations**

**$\boldsymbol{A}$ is a special case of $\boldsymbol{B}$** ${\implies A\le_p B}$. Keep the same input and answer.

- ✅ $A$ NP-hard ${\implies B}$ NP-hard.
- ✅ ${B\in\mathbf P\implies A\in\mathbf P}$.

**(c) Known NP-complete problems**

**Cook–Levin.** SAT is NP-complete. Each arrow denotes $\le_p$.

![Reductions among the decision problems.](assets/reductions.svg)

**3D matching.** Allowed triples lie in ${X\times Y\times Z}$, with ${|X|=|Y|=|Z|=n}$.

**ZOE** = 0–1 equations. **ILP** = integer linear programming.

| Decision problem | YES certificate |
|---|---|
| **3D matching** | $n$ disjoint allowed triples, 1 entry per side |
| **ZOE** | ${x\in\{0,1\}^n}$ with ${Ax=\mathbf1}$, $A$ binary |
| **ILP feasibility** | Nonnegative integer vector $x$ with ${Ax\le b}$ |
| **Set cover** | At most $k$ sets covering the universe |
| **Knapsack** | Items of total size $\le S$ and total value $\ge V$ |
| **Subset sum** | Items with sum exactly $D$ |

> [!NOTE]
>
> **Q1. Use NP-completeness of Partition to prove it for 0/1 knapsack.** *(Pre-lecture, Partition and Knapsack)*
>
> Knapsack asks for total size $\le S$ and total value $\ge V$.
>
> **(a) Knapsack $\boldsymbol{\le_p}$ Partition proves knapsack NP-hard.**
>
> ❌ Use **Partition $\boldsymbol{\le_p}$ knapsack.** Hardness transfers to the right.
>
> **(b) Give the reduction for positive integers $\boldsymbol{k_i}$ of sum $\boldsymbol{M}$.**
>
> 1. **Construction.** Odd ${M\implies}$ NO. Else ${s_i=v_i=k_i}$, ${S=V=\frac M2}$.
> 2. **Correctness.** The size and value bounds force the same sum.
>
>    $$
>    \underbrace{\tfrac M2\le \sum_{i\in I} k_i}_{\text{value}}
>    \quad\text{and}\quad
>    \underbrace{\sum_{i\in I} k_i\le \tfrac M2}_{\text{size}}.
>    $$
>
>    $\iff$ The chosen items sum to ${\frac M2\iff}$ Partition YES.
> 3. **Time.** $O(n)$ arithmetic operations and at most 1 knapsack call.
>
> **(c) Complete the proof.**
>
> **In NP.** An $n$-bit vector marks the items. Check both sums in $O(n)$ additions.
>
> **NP-hard.** Partition is NP-complete and Partition $\le_p$ knapsack.
>
> $\implies$ Knapsack decision is NP-complete.
>
> A polynomial optimizer tests ${OPT\ge V}$ in polynomial time.
>
> $\implies$ Knapsack decision in ${\mathbf P\implies\mathbf P=\mathbf{NP}}$.

### 4.2.2 SAT and 3-SAT

**(a) SAT and 3-SAT definitions**

- ==**Literal**==. A variable $x_i$ or its negation $\neg x_i$.
- ==**Clause**==. An **OR** of literals.
- ==**CNF**==. An **AND** of clauses.

**SAT** asks whether a single assignment satisfies every clause.

**3-SAT** permits **at most 3** literals per clause.

**(b) Splitting a long clause**

**In NP.** Check a truth assignment against every clause in linear time.

**NP-hard.** ${\text{SAT}\le_p\text{3-SAT}}$. A clause of length ${k>3}$ becomes ${k-2}$ clauses.

1. **Construction.** Split ${a\lor b\lor R}$ with fresh $y$. Repeat on the long clause.

   $$
   (a\lor b\lor y)\land(\neg y\lor R).
   $$
2. **Correctness.** The original clause holds $\iff$ some $y$ makes both clauses true.

   > - ${(\Rightarrow)}$ If ${a\lor b}$ holds, set ${y=0}$. Otherwise $R$ holds, so set ${y=1}$.
   > - ${(\Leftarrow)}$ If ${a\lor b}$ fails, the first clause forces ${y=1}$.
   >
   >   $\implies$ The second forces $R$. The original clause holds.

3. **Time.** ${k-3}$ splits. Each shortens the remaining clause by 1. Linear growth.

### 4.2.3 Independent set

**Independent set (IS, K-GIS).** Decide whether $G$ has $k$ pairwise nonadjacent vertices.

**In NP.** Check the $k$ distinct vertices and all pairs in $O(k^2)$ matrix lookups.

**NP-hard.** ${3\text{-SAT}\le_p\mathrm{IS}}$.

1. **Construction.** 1 vertex per literal **occurrence**. Set ${k=m}$ for $m$ clauses.

   - **Same clause.** Join every pair $\implies$ at most 1 choice per clause.
   - **Opposite literals.** Join every $x_i$ to every ${\neg x_i\implies}$ consistent choices.

   $$
   (x\lor y\lor z)\land(\neg x\lor\neg y\lor w)
   $$

   ![The clause triangles and the conflict edges. Choosing x and not y gives 2 compatible true occurrences.](assets/satis.svg)
2. **Correctness.** Satisfiable $\iff$ independent set of size $m$.

   > - ${(\Rightarrow)}$ Pick 1 true literal per clause. No opposite pair is selected.
   > - ${(\Leftarrow)}$ Pick $m$ independent vertices.
   >
   >   $\implies$ Exactly 1 per clause and no contradictory pair.
   >
   >   $\implies$ Make all selected literals true. Assign unused variables arbitrarily.

3. **Time.** At most $3m$ vertices. Test all pairs in $O(m^2)$ time.

> [!NOTE]
>
> **Q1. Reduce 3-SAT with ${\boldsymbol{m\ge1}}$ clauses to independent set of size $\boldsymbol{m}$.** *((a–b) Lec 12 · (c) Berkeley CS170 Fall 2019 Final Q14 · (d) MIT 6.046 PS8, 8-2a, adapted)*
>
> 1. Make the occurrences in each clause a clique.
> 2. Join occurrences of opposite literals across clauses.
>
> **(a) The reduction still works without edges between opposite literals.**
>
> ❌ **Consistency** fails. Both $x$ and $\neg x$ can be selected.
>
> **(b) It still works without edges inside clauses.**
>
> ❌ **1 per clause** fails. Picking 2 from the same clause can mask a missed clause.
>
> **(c) 3-SAT restricted to $\boldsymbol{2^k}$ clauses for some ${\boldsymbol{k\ge0}}$ is NP-complete.**
>
> ✅ **In NP.** Check an assignment by scanning the clauses.
>
> **NP-hard.** Reduce from 3-SAT.
>
> 1. **Construction.** Repeat 1 clause until there are $2^{\lceil\log_2 m\rceil}$ clauses.
> 2. **Correctness.** Repetition preserves exactly the same satisfying assignments.
> 3. **Time.** Fewer than $2m$ clauses. Each has at most 3 literals.
>
> **(d) Deciding if a 3-CNF has $\boldsymbol{\ge3}$ satisfying assignments is NP-complete.**
>
> ✅ **In NP.** Check 3 pairwise distinct satisfying assignments.
>
> **NP-hard.** Reduce from 3-SAT.
>
> 1. **Construction.** Append ${(y\lor z)}$ on fresh variables.
> 2. **Correctness.** Satisfiable before $\iff$ at least 3 solutions after.
>
>    - ${(\Rightarrow)}$ Extend a solution with $01,10,11$.
>    - ${(\Leftarrow)}$ Remove $y,z$ from any solution.
> 3. **Time.** Copy the formula and add 1 clause.

### 4.2.4 Clique and vertex cover

**Decision problems on ${\boldsymbol{G=(V,E)}}$, ${\boldsymbol{n=|V|}}$**

- **Independent set (IS).** At least $k$ pairwise nonadjacent vertices.
- **Clique.** At least $k$ pairwise adjacent vertices.
- **Vertex cover (VC).** At most $k$ vertices covering every edge.

$$
\begin{aligned}
\mathrm{IS}(G,k)&\iff\mathrm{Clique}(\bar G,k)\\
                &\iff\mathrm{VC}(G,n-k).
\end{aligned}
$$

![The same selected vertices form a clique in the complement. The unselected vertices cover the original edges.](assets/complement.svg)

**(a) Complement the graph**

**Keep $\boldsymbol{k}$ and the selected set $\boldsymbol{S}$.** In $\bar G$, reverse adjacency of distinct vertices.

$$
\begin{aligned}
S\text{ independent in }G
&\iff\text{no edge inside }S\text{ in }G\\
&\iff S\text{ is a clique in }\bar G.
\end{aligned}
$$

Building $\bar G$ costs $O(n^2)$.

**(b) Complement the vertex set**

**Keep $\boldsymbol{G}$.** Replace $k$ by ${n-k}$ and $S$ by ${C=V\setminus S}$.

$$
\begin{aligned}
S\text{ independent}&\iff\text{every edge touches }C\\
&\iff C\text{ is a vertex cover}.\\[2pt]
|S|\ge k&\iff |C|\le n-k.
\end{aligned}
$$

$\implies$ **Maximum independent set size + minimum cover size $\boldsymbol{=n}$.**

> [!NOTE]
>
> **Q1. Compare cliques, independent sets and vertex covers in this graph.** *(Pre-lecture, adapted)*
>
> ![2 disjoint triangles joined by bc and fe.](assets/cast.svg)
>
> **(a) The graph has a clique of size 4.**
>
> ❌ Only $b,c,e,f$ have degree $\ge3$, and $be$ is missing.
>
> **Maximum clique** $\{a,b,f\}$, size 3.
>
> **(b) Find a maximum independent set and a minimum vertex cover.**
>
> **Independent set** ${I=\{a,c\}}$. At most 1 vertex per triangle.
>
> **Vertex cover** ${V\setminus I=\{b,d,e,f\}}$. Minimum size ${6-2=4}$.
>
> **(c) Some maximum independent set in this graph is also a vertex cover.**
>
> ❌ $I$ and ${V\setminus I}$ would both be independent.
>
> $\implies$ A 2-coloring, impossible on a triangle.

> [!NOTE]
>
> **Q2. CLIQUE-3 asks for a $\boldsymbol{g}$-clique with ${\boldsymbol{\Delta(G)\le3}}$.** *(DPV 8.4, MIT 6.046)*
>
> **Vertex cover is NP-complete under the same degree bound.**
>
> **(a) CLIQUE-3 reduces to CLIQUE, so CLIQUE-3 is NP-hard.**
>
> ❌ Hardness needs a reduction **to** CLIQUE-3 from a hard problem.
>
> **(b) A cover $\boldsymbol{C}$ of size $\boldsymbol{b}$ leaves a clique of size ${\boldsymbol{n-b}}$ in the same graph.**
>
> ❌ ${V\setminus C}$ is independent in $G$, hence a clique in $\bar G$.
>
> **(c) ${\boldsymbol{(G,b)\mapsto(\bar G,n-b)}}$ reduces degree-3 vertex cover to CLIQUE-3.**
>
> ❌ A degree $d$ becomes ${n-1-d}$, possibly greater than 3.
>
> **(d) CLIQUE-3 is decidable in $\boldsymbol{O(n^4)}$.**
>
> ✅ A $g$-clique needs ${g-1}$ neighbors per vertex. Reject ${g>4}$.
>
> Otherwise test all ${\binom ng\le n^4}$ sets, at most 6 pairs each.
>
> ![Every vertex of a g-clique needs at least g minus 1 neighbors.](assets/clique-degree.svg)
>
> **(e) Independent set on graphs of degree at most 3 is NP-complete.**
>
> ✅ **In NP.** Check the size and scan for an edge with both ends selected.
>
> **NP-hard.** Reduce from vertex cover on graphs of maximum degree 3.
>
> 1. **Construction.** Map vertex cover $(G,b)$ to independent set ${(G,n-b)}$.
> 2. **Correctness.** Keep $G$, hence its degree bound.
>
>    $$
>    \begin{aligned}
>    C\text{ covers }G&\iff V\setminus C\text{ is independent},\\
>    |C|\le b&\iff |V\setminus C|\ge n-b.
>    \end{aligned}
>    $$
> 3. **Time.** Copy $G$ and change 1 integer.

> [!NOTE]
>
> **Q3. CIS asks for a $\boldsymbol{k}$-clique and an independent $\boldsymbol{k}$-set, ${\boldsymbol{2\le k\le n}}$.** *(DPV 8.14)*
>
> **(a) Prove membership in NP.**
>
> **In NP.** Give 2 $k$-sets. Check all pairs in $O(k^2)$ matrix lookups.
>
> - **Clique.** All pairs adjacent.
> - **Independent set.** No pair adjacent.
>
> **(b) The same input works for CLIQUE $\boldsymbol{\le_p}$ CIS.**
>
> ❌ $K_k$ has a $k$-clique. Its largest independent set has size 1.
>
> **(c) Supply the independent set without introducing a new $\boldsymbol{k}$-clique.**
>
> **NP-hard.** CLIQUE $\le_p$ CIS.
>
> 1. **Construction.** Add $k$ isolated vertices.
> 2. **Correctness.** $G$ has a $k$-clique ${\iff G'}$ has both required sets.
>
>    - ${(\Rightarrow)}$ Keep the clique. The new vertices are independent.
>    - ${(\Leftarrow)}$ ${k\ge2}$ excludes isolated vertices from the clique. It lies in $G$.
> 3. **Time.** ${k\le n\implies}$ at most $2n$ vertices and no new edges.
>
> CIS is in NP and NP-hard $\implies$ CIS is NP-complete.

### 4.2.5 Hamiltonian problems

A ==**Hamiltonian (Rudrata) path**== visits **every vertex exactly once**.

A **Hamiltonian cycle** also returns to the start. Assume undirected $G$, ${n\ge3}$.

**(a) Path to cycle**

1. **Construction.** Add a new vertex $x$ adjacent to every original vertex.

   ![Close the 2 unknown endpoints through x.](assets/hp-hc.svg)
2. **Correctness.** $G$ has a Hamiltonian path ${\iff G'}$ has a Hamiltonian cycle.

   > - ${(\Rightarrow)}$ Join both endpoints to $x$.
   > - ${(\Leftarrow)}$ Delete $x$ from the cycle.

3. **Time.** 1 call and ${O(n+m)}$ extra work.

**(b) Cycle to path**

1. **Construction.** For each ${uv\in E}$, use a fresh copy of $G$.

   Attach 1 new leaf to each of $u,v$. Accept if **any** test succeeds.

   ![2 leaves force the endpoints. Testing an edge outside the cycle can fail.](assets/force-pair.svg)
2. **Correctness.** Hamiltonian cycle in $G$ $\iff$ a path test succeeds.

   > - ${(\Rightarrow)}$ Open a cycle at its edge $uv$. Extend the path to the leaves.
   > - ${(\Leftarrow)}$ The leaves force the endpoints. Remove them and close with $uv$.

3. **Time.** At most $m$ calls, ${O(n+m)}$ extra work per call.

**(c) Cycle to TSP**

1. **Construction.** Complete the graph. Set budget 0 and costs

   $$
   w(u,v)=\begin{cases}0&uv\in E,\\1&uv\notin E.\end{cases}
   $$
2. **Correctness.** A tour costs 0 $\iff$ it is a Hamiltonian cycle of $G$.
3. **Time.** 1 call and $O(n^2)$ extra work.

> [!NOTE]
>
> **Q1. Compare Hamiltonian path and cycle tests on undirected $\boldsymbol{G}$, ${\boldsymbol{n\ge3}}$.** *(Lec 12 · (e) P vs NP tutorial)*
>
> **(a) The 2 procedures always agree on the same graph.**
>
> ❌ A cycle opens into a path. A path graph on ${n\ge3}$ vertices has no cycle.
>
> **Test $\boldsymbol{G}$ and every ${\boldsymbol{G+uv}}$ with 1 missing edge $\boldsymbol{uv}$ added.**
>
> **(b) $\boldsymbol{G}$ has a Hamiltonian path ${\boldsymbol{\iff}}$ some test finds a Hamiltonian cycle.**
>
> ✅ At most ${1+\binom n2-m}$ cycle tests.
>
> - ${(\Rightarrow)}$ Close the path with its endpoint edge. Add it if absent.
> - ${(\Leftarrow)}$ Remove the added edge if used, otherwise any cycle edge.
>
> **Form $\boldsymbol{G'}$ by adding 1 leaf at each endpoint of an arbitrary edge $\boldsymbol{uv}$.**
>
> **(c) $\boldsymbol{G'}$ has a Hamiltonian path ${\boldsymbol{\iff G}}$ has a Hamiltonian cycle.**
>
> ❌ The leaves force endpoints $u,v$ in $G$. This tests cycles **using $\boldsymbol{uv}$.**
>
> **Fix.** Try every ${uv\in E}$.
>
> **(d) Give edges cost 1, nonedges cost 2. TSP budget $\boldsymbol{n}$ tests Hamiltonicity.**
>
> ✅ A tour has $n$ edges. Cost $\le n$ forces cost 1 on every edge.
>
> **(e) If ${\boldsymbol{\mathbf P\ne\mathbf{NP}}}$, testing for an Eulerian trail is NP-complete.**
>
> ❌ In P. Ignore isolates. Test connectivity and 0 or 2 odd degrees in ${O(n+m)}$.

> [!NOTE]
>
> **Q2. Directed Hamiltonian cycle is NP-complete. Prove it for undirected graphs.** *(Pre-lecture, directed Hamiltonian cycle)*
>
> **In NP.** Verify a permutation and all $n$ edges, including the closing edge.
>
> **Time.** $O(n)$ with an adjacency matrix.
>
> **(a) Erasing directions gives a valid reduction.**
>
> ❌ An undirected tour may use an arc backward.
>
> ![No arc leaves 4 on the left. Both graphs have the same underlying undirected graph.](assets/directed-cycles.svg)
>
> **(b) Encode each direction in an undirected graph.**
>
> **NP-hard.** Reduce from directed Hamiltonian cycle.
>
> 1. **Construction.** Replace each vertex by a path on 3 vertices, in–middle–out.
>
>    For each arc ${u\to v}$ join $u_{\rm out}$ to $v_{\rm in}$.
>
>    ![The middle vertex has degree 2 and forces both internal edges.](assets/dhc.svg)
> 2. **Correctness.** Hamiltonian cycle in $G$ $\iff$ Hamiltonian cycle in $G'$.
>
>    - ${(\Rightarrow)}$ Expand each vertex of a directed Hamiltonian cycle from in to out.
>    - ${(\Leftarrow)}$ Degree 2 forces the cycle through each entire triple.
>
>      1. Orient the traversal from in to out at the first triple.
>      2. Every exit leads to an entrance. All triples have this orientation.
>      3. Contract each triple. The cycle spans $G$ and follows its arcs.
> 3. **Time.** ${O(n+m)}$ for $3n$ vertices and ${2n+m}$ edges.
>
> **(c) Joining in and out directly preserves the equivalence.**
>
> ❌ Without the **degree-2 middle**, the 2 halves can be visited separately.
>
> ![Without a middle vertex there is no reason to traverse both halves consecutively.](assets/two-pieces.svg)

### 4.2.6 Graph coloring

==**Proper coloring**==. Adjacent vertices must have **different colors**.

**In NP.** Check all vertex colors and all edge endpoints in ${O(n+m)}$.

**(a) 3-SAT to 3-coloring**

**NP-hard.** ${3\text{-SAT}\le_p\text{3-Coloring}}$.

1. **Construction.** Use 2 triangles per clause. Repeat a literal in a short clause.

   ![Truth values use opposite colors on each variable pair. 2 linked triangles feed the output, which must be T.](assets/clause.svg)

   - **NOT.** Triangles $(T,F,N)$ and $(x_i,\neg x_i,N)$ force opposite truth values.
   - **OR.** Combine literals 1 and 2. Combine that output with literal 3.
   - **Clause.** Link the final output to $N,F$ to force $T$. Share variable pairs.
2. **Correctness.** Satisfiable $\iff$ 3-colorable.

   > - ${(\Rightarrow)}$ A true input **allows** $T$. Use $F$ next to it and $N$ at the other input.
   >
   >   $\implies$ Color each variable pair by the assignment, each output by its OR.
   > - ${(\Leftarrow)}$ Read the assignment from the shared variable pairs.
   >
   >   2 false inputs **force** the other corners to use $T,N$, leaving output $F$.
   >
   >   $\implies$ A false clause forces $F$ twice, contradicting the final $T$.

3. **Time.** ${O(n+m)}$ for $n$ variables, $m$ clauses.

   ${|V|=3+2n+6m}$, ${|E|=3+3n+12m}$.

**(b) From 3 colors to fixed ${\boldsymbol{k>3}}$**

**$\boldsymbol{k}$-coloring is NP-complete for every fixed ${\boldsymbol{k\ge3}}$.**

**$\boldsymbol{3}$-coloring $\boldsymbol{\le_p k}$-coloring.** Add a clique $K_{k-3}$ joined to all of $G$.

> The clique uses ${k-3}$ distinct colors, all forbidden on $G$.
>
> ${\implies G'}$ is $k$-colorable ${\iff G}$ is 3-colorable.

> [!NOTE]
>
> **Q1. Reduce 3-coloring to $\boldsymbol{k}$-coloring for fixed ${\boldsymbol{k>3}}$.** *(HW11, Berkeley CS170 and variants)*
>
> **(a) For ${\boldsymbol{k=8}}$, adding 5 isolated vertices or a separate $\boldsymbol{K_5}$ works.**
>
> ❌ A separate component can reuse all the colors of $G$.
>
> ![A separate clique can reuse colors. Joining all cross pairs forces disjoint colors.](assets/color-join.svg)
>
> **(b) A new $\boldsymbol{K_{k-3}}$ joined to every vertex of $\boldsymbol{G}$ works.**
>
> ✅ **In NP.** Check the colors at both ends of each edge.
>
> **NP-hard.** Reduce from 3-coloring.
>
> 1. **Construction.** Add a clique $K_{k-3}$ and join it to every vertex of $G$.
> 2. **Correctness.** $G$ is 3-colorable ${\iff G'}$ is $k$-colorable.
>
>    - ${(\Rightarrow)}$ Keep the 3-coloring. Give the clique ${k-3}$ fresh colors.
>    - ${(\Leftarrow)}$ The clique uses ${k-3}$ distinct colors. At most 3 remain for $G$.
> 3. **Time.** ${O(n+m)}$ for fixed $k$.
>
>    $$
>    \begin{aligned}
>    n'&=n+k-3,\\
>    m'&=m+n(k-3)+\binom{k-3}{2}.
>    \end{aligned}
>    $$
>
> **(c) Testing ${\boldsymbol{(n-1)}}$-colorability is in P.**
>
> ✅ Reject ${\iff G=K_n}$. Check all pairs in $O(n^2)$.
>
> A nonadjacent pair can share a color. Give each other vertex its own.
>
> **(d) Testing 2-colorability is in P.**
>
> ✅ BFS in **every component**. Reject edges within a level. ${O(n+m)}$.

## 4.3 Restrictions and variants

### 4.3.1 Hard special cases

**Hard special case** $\implies$ hard general problem.

**$\boldsymbol{n^k}$ time**. Polynomial for **fixed $\boldsymbol{k}$**. Input $k$ can reach $n$, giving $n^n$.

| Problem | NP-complete | Polynomial case |
|---|---|---|
| Coloring | Fixed ${k\ge3}$ | ${k=2}$ by BFS |
| Coloring | Input $k$ | ${k=n-1}$, find a missing edge |
| Clique | Input $k$ | Fixed $k$, test $O(n^k)$ subsets |
| Clique | General graph | Degree $\le3$ forces size $\le4$ |
| Vertex cover | General graph | Tree DP or bipartite matching |
| Simple path of length $\ge g$ | General graph | DAG, topological order |
| Matching | 3D matching | Bipartite flow |

> [!NOTE]
>
> **Q1. Prove NP-completeness by restriction and a YES certificate.** *(P vs NP tutorial, DPV 8.10)*
>
> **(a) Recover a known hard case. Let ${\boldsymbol{k\le n}}$ and $\boldsymbol{m}$ count clauses.**
>
> | Target | Reduce from | Polynomial check |
> |---|---|---|
> | Subgraph isomorphism | Clique, ${H=K_k}$ | Check injection and edges |
> | Dense $k$-set, $\ge b$ edges | Clique, ${b=\binom k2}$ | Count internal edges |
> | Sparse $k$-set, $\le b$ edges | Independent set, ${b=0}$ | Count internal edges |
> | Simple path, $\ge g$ edges | Hamiltonian path, ${g=n-1}$ | Distinct vertices and valid edges |
> | MAX SAT, $\ge g$ true clauses | SAT, ${g=m}$ | Count true clauses |
>
> **(b) Does a family of sets admit a cover of its universe by at most $\boldsymbol{k}$ sets?**
>
> **In NP.** Check the number of chosen sets and their union.
>
> **NP-hard.** Vertex cover $\le_p$ set cover.
>
> 1. **Construction.** Keep $k$. Universe $E$. 1 set ${S_v=\{e\in E:v\in e\}}$ per $v$.
>
>    ![Each original edge becomes an element belonging to the sets of both endpoints.](assets/vertex-sets.svg)
> 2. **Correctness.** For any set $C$ of at most $k$ vertices,
>
>    $$
>    \bigcup_{v\in C} S_v=E \iff C\text{ is a vertex cover}.
>    $$
> 3. **Time.** ${O(n+m)}$ to list the $n$ sets. Each edge appears in 2 sets.

### 4.3.2 Paths and cycles

**Vertices versus edges**

- **Hamiltonian path.** Use each **vertex** once. NP-complete.
- ==**Eulerian trail**==. Use each **edge** once. Polynomial.

For an undirected graph, an Eulerian trail exists $\iff$ both conditions hold.

1. All nonisolated vertices lie in 1 connected component.
2. The number of odd-degree vertices is **0 or 2**.

> [!NOTE]
>
> **Q1. Directed Hamiltonian path is NP-complete. Assume ${\boldsymbol{n\ge1}}$.** *(MIT 6.046 Quiz 2 Q6, Paths and/or Cycles)*
>
> **(a) Test for a directed cycle OR a Hamiltonian path in linear time.**
>
> **Test for a cycle.** Run DFS. A back edge gives a cycle $\implies$ accept.
>
> **No cycle.** The graph is a DAG. Every directed path has distinct vertices.
>
> 1. **State.** $d(v)$ = maximum number of edges on a path ending at $v$.
> 2. **Recurrence.** Start at $v$ or use a last edge ${u\to v}$.
>
>    $$
>    d(v)=\max\big(\{0\}\cup\{d(u)+1:u\to v\}\big).
>    $$
> 3. **Order.** Topological order. **Answer.** Accept ${\iff\max_{v\in V} d(v)=n-1}$.
> 4. **Time.** DFS and 1 scan of all incoming edges ${\implies O(n+m)}$.
>
> **(b) Replace OR by AND. Prove NP-hardness.**
>
> **NP-hard.** Reduce from directed Hamiltonian path.
>
> 1. **Construction.** Add ${a\to b\to c\to a}$ and ${c\to v}$ for all ${v\in V}$.
>
>    ![Only c can leave the triangle. The spanning path must visit a, b and c before entering the old graph.](assets/cycle-and-path.svg)
> 2. **Correctness.** The new cycle is forced. It remains to test for a path.
>
>    - ${(\Rightarrow)}$ Prepend $a,b,c$ to any Hamiltonian path of $G$.
>    - ${(\Leftarrow)}$ No edge leads back to the triangle. The path must start there.
>
>      Only $c$ can exit $\implies$ deleting the prefix $a,b,c$ gives a path spanning $G$.
> 3. **Time.** ${O(n+m)}$. Add 3 vertices and ${n+3}$ edges.

### 4.3.3 Degree-bounded trees

**Goal.** Decide whether $G$ has a spanning tree $T$ of maximum degree ${\Delta(T)\le k}$.

**NP-complete for every fixed ${\boldsymbol{k\ge2}}$.**

- **${\boldsymbol{k=2}}$.** A spanning tree with maximum degree $\le2$ is a Hamiltonian path.
- **${\boldsymbol{k>2}}$.** Force ${k-2}$ leaf edges per vertex. At most 2 old edges still fit.

> [!NOTE]
>
> **Q1. Prove NP-completeness for spanning trees of degree at most $\boldsymbol{k}$.** *(P vs NP tutorial, DPV 8.12)*
>
> The bound ${k\ge2}$ is fixed. The input is $G$.
>
> **In NP.** Check ${n-1}$ edges of $G$, connectivity and all degrees.
>
> **NP-hard.** Hamiltonian path $\le_p$ bounded-degree spanning tree.
>
> 1. **Construction.** Add ${k-2}$ leaves per vertex. ${k=2\implies G'=G}$.
>
>    ![2 new leaves at every vertex consume 2 units of the degree bound 4.](assets/tree-leaves.svg)
> 2. **Correctness.** Let $T'$ be a spanning tree of $G'$.
>
>    $$
>    \begin{aligned}
>    &G\text{ has a Hamiltonian path}\\
>    \iff\ &\text{some }T'\text{ has }\Delta(T')\le k.
>    \end{aligned}
>    $$
>
>    - ${(\Rightarrow)}$ Add all new leaf edges to the path.
>
>      $\implies$ Each original degree is at most ${2+(k-2)=k}$.
>    - ${(\Leftarrow)}$ Every leaf edge is forced. Remove all new leaves from the tree.
>
>      $\implies$ The remaining tree $T$ spans $G$ and ${\Delta(T)\le k-(k-2)=2}$.
>
>      $\implies$ It is a Hamiltonian path.
> 3. **Time.** ${O(n+m)}$ for fixed $k$. Add ${(k-2)n}$ vertices and ${(k-2)n}$ edges.

# 5. Exact and local search

## 5.1 Search guarantees

**(a) Exactness versus running time**

==**Exact**==. Correct on every input. For optimization, return an optimum.

$OPT$ = optimal value. $ALG$ = value of the returned feasible solution.

| Method | Guarantee | Time |
|---|---|---|
| **Backtracking** | Solution or proof of NO | May be exponential |
| **Branch and bound** | Optimum | May be exponential |
| **Approximation** | Proven factor of $OPT$ | Polynomial |
| **Local search** | Local optimum | May be exponential |
| **Simulated annealing** | Best seen | Given step budget |

❌ Every run of local search or simulated annealing finds an optimum.

**(b) NP-complete problems**

**Exact polynomial time for 1 NP-complete problem** ${\implies\mathbf P=\mathbf{NP}}$.

**0/1 knapsack.** Maximize value with $n$ items and integer capacity $S$.

- **Restrict the input.** ${S\le n^c}$ for fixed ${c\implies O(nS)}$ is polynomial.
- **Relax the guarantee.** Scale item values. For ${0<\varepsilon<1}$,

  ${ALG\ge(1-\varepsilon)OPT}$ in time polynomial in $n$ and $\frac1{\varepsilon}$.

## 5.2 Exact search

### 5.2.1 SAT backtracking

**(a) Feasibility search**

==**Backtracking**==. Return a solution or certify that none exists.

Each ==**subproblem**== $P$ fixes part of the solution.

**$\boldsymbol{P}$ feasible ${\boldsymbol{\iff}}$ some child feasible**, provided the split covers all completions.

1. **Start.** Only the original problem is ==**active**==.
2. **Test.** Remove 1 active node.

   - **Solution**. Return it.
   - **Conflict**. Discard this branch.
   - **Undecided**. Split and add all children.
3. **Stop.** No active nodes left $\implies$ NO.

**(b) SAT**

**$\boldsymbol{O(2^n)}$ nodes.** 2 children per split, depth at most $n$ variables.

**Shortest-clause rule.** Compare all active nodes.

1. **Choose.** Take a node containing a shortest clause. Break ties as specified.
2. **Split.** Try 0 then 1 for the first variable of its first shortest clause.
3. **Simplify.** Delete satisfied clauses. Erase false literals elsewhere.

| Remaining formula | Action |
|---|---|
| **Empty clause** | Branch fails |
| **No clauses** | Success, fill unused variables arbitrarily |
| ==**Unit clause**== $(x)$ or $(\neg x)$ | Force ${x=1}$ or ${x=0}$ |

> [!NOTE]
>
> **Q1. SAT backtracking. Expand a node containing a shortest clause.** *(HW11, 2024 HW11, adapted)*
>
> **Ties.** Prefer greatest depth, then earliest creation.
>
> **Branch.** First variable of the first shortest clause. Try 0 before 1.
>
> $$
> \begin{aligned}
> \phi={}&(\neg w\vee x\vee y\vee z)\land(\neg w\vee\neg x)\land(x\vee y)\\
> &\land(y\vee\neg z)\land(z\vee w)\land(w\vee\neg z).
> \end{aligned}
> $$
>
> **(a) Which variable comes first?**
>
> Choose $w$ from the first shortest clause ${(\neg w\vee\neg x)}$. Try ${w=0}$ first.
>
> **(b) Setting ${\boldsymbol{w=0}}$ deletes every clause containing $\boldsymbol{w}$.**
>
> ❌ Delete clauses containing $\neg w$. Erase $w$ in all others.
>
> $\implies$ The last 2 clauses become $(z)$ and $(\neg z)$.
>
> **(c) Find a satisfying assignment.**
>
> ![Each node shows the shortest clauses used in the next split. The green path reaches a solution.](assets/sat-branches.svg)
>
> **${\boldsymbol{(w,x,y,z)=(1,0,1,0)}}$** works.
>
> - ${w=0}$. Conflicting units $(z),(\neg z)$ force an **empty clause.**
> - ${w=1}$. Unit propagation forces ${x=0}$, then ${y=1}$.
>
>   $\implies$ **No clauses remain.** Either value of $z$ works.
>
> **(d) On $\boldsymbol{n}$ variables this always tests $\boldsymbol{2^n}$ complete assignments.**
>
> ❌ A conflict discards all extensions. $O(2^n)$ is a worst-case node bound.

### 5.2.2 2-SAT propagation

**Input.** Formula $F$ with $n$ variables, $m$ clauses, at most 2 literals per clause.

✅ **Keep the first conflict-free trial.** Repeated scans take $O(n^2m)$.

1. **Force.** Propagate all unit clauses. Empty clause $\implies$ NO.
2. **Try.** No clauses left $\implies$ YES. Else try a free $x$ at 0 and propagate.

   On conflict, undo the trial. Try ${x=1}$ and propagate again.
3. **Decide.** Both fail $\implies$ NO. Keep the first success and repeat.

> *Proof.* After a conflict-free trial, $F$ satisfiable $\iff$ remainder $F'$ satisfiable.
>
> 1 false literal forces the other true. Every touched clause is satisfied.
>
> ${\implies F'}$ consists of untouched clauses on free variables.
>
> - ${(\Rightarrow)}$ Any solution of $F$ satisfies its subset $F'$.
> - ${(\Leftarrow)}$ Combine any solution of $F'$ with the trial. No variable conflicts.

> [!IMPORTANT]
>
> **Example. Set ${\boldsymbol{x=0}}$ and propagate**
>
> - **2-SAT.** ${x\lor y}$ becomes ${(y)\implies y=1}$. Clause satisfied.
> - **3-SAT.** ${x\lor y\lor z}$ becomes ${y\lor z}$. No unit clause forces a choice.

> [!NOTE]
>
> **Q1. For 2-SAT formula $\boldsymbol{F}$, try a free variable and propagate forced literals.** *(DPV 9.1)*
>
> **(a) A trial that finishes without conflict can be kept permanently.**
>
> ✅ Propagation satisfies every touched clause.
>
> $\implies$ The untouched clauses use only free variables. Their solutions still fit.
>
> **(b) Bound the running time for $\boldsymbol{n}$ variables and $\boldsymbol{m}$ clauses.**
>
> **$\boldsymbol{O(n^2m)}$** by repeated scans.
>
> 1. Try at most 2 values per variable. Keep only the first conflict-free trial.
> 2. Each trial fixes at most $n$ variables. Scan all $m$ clauses per assignment.
>
> $$
> \underbrace{n}_{\text{free choices}}\cdot 2\cdot
> \underbrace{n}_{\text{assignments per trial}}\cdot
> \underbrace{O(m)}_{\text{scan clauses}}=O(n^2m).
> $$
>
> Exploring both siblings can repeat the same remainder exponentially often.
>
> **(c) The argument works for 3-SAT.**
>
> ❌ ${x=0}$ can leave ${y\lor z}$ in place of ${x\lor y\lor z}$. Propagation can stop there.

### 5.2.3 Vertex cover

**$\boldsymbol{VC(G,k)}$**. Does $G$ have a vertex cover of size $\le k$?

1. **Base.** No edges $\implies$ YES. Edges left with ${k=0\implies}$ NO.
2. **Split.** Pick any edge $uv$. Branch on taking $u$ or taking $v$.

   Delete the chosen vertex and its incident edges. Reduce $k$ by 1.

> *Correctness.* Every cover takes at least 1 endpoint.
>
> Adding that endpoint to a cover of the remaining graph covers $G$.

**Time.** 2 children, depth $\le k$, $O(m)$ per node ${\implies O(2^km)}$.

- ${k\le c\log_2 n\implies 2^k\le n^c}$. Branching is polynomial.
- Enumerating all $k$-sets costs $n^{O(k)}$, polynomial for fixed $k$.

> [!NOTE]
>
> **Q1. Decide whether $\boldsymbol{G}$ has a vertex cover of size at most $\boldsymbol{k}$.** *(Stanford online · (b) CSC 4120 Lec 13.0, adapted)*
>
> **(a) Reduce the budget in both branches.**
>
> ![Taking either u or v pays 1 unit of the budget and removes its incident edges.](assets/g130q-vc-b.svg)
>
> Taking $u$ covers its incident edges and leaves budget ${k-1}$. Likewise for $v$.
>
> $$
> \begin{aligned}
> VC(G,k)\iff\ &VC(G-u,k-1)\\
> &\lor VC(G-v,k-1).
> \end{aligned}
> $$
>
> No edges left $\implies$ YES. Edges left and ${k=0\implies}$ NO.
>
> **(b) For ${\boldsymbol{k=O(\log n)}}$, vertex cover takes polynomial time.**
>
> ✅ ${k\le c\log_2 n\implies 2^k\le n^c}$.
>
> 2 children, depth $\le k$, $O(m)$ per node ${\implies O(2^km)\subseteq O(n^cm)}$.
>
> **(c) Enumerating all $\boldsymbol{k}$-subsets is also polynomial for ${\boldsymbol{k=O(\log n)}}$.**
>
> ❌ Branching has $2^k$ leaves at most. Enumeration can be superpolynomial.
>
> $$
> k=\Theta(\log n)\implies\binom nk\ge\left(\frac nk\right)^k=n^{\Theta(\log n)}.
> $$
>
> Both are polynomial for **constant** $k$.
>
> **(d) For $\boldsymbol{k}$ independent vertices, branching on exclusions has depth $\boldsymbol{\le k}$.**
>
> ❌ The **excluded** vertices form a cover. Its budget is ${n-k}$.
>
> Each exclusion lowers the cover budget by 1 and leaves $k$ unchanged.

### 5.2.4 Branch and bound

**(a) Pruning an optimization problem**

==**Partial solution**== $P$. Let $OPT(P)$ be the best value among all completions of $P$.

**Bounds.** ${LB(P)\le OPT(P)\le UB(P)}$.

**Incumbent.** $B$ = best complete value found so far.

==**Branch and bound**==. Prune $P$ if no completion can improve $B$.

| Goal | Initial $B$ | Complete value $v$ | Prune if |
|---|---|---|---|
| Minimize | $\infty$ | ${B\gets\min(B,v)}$ | ${LB(P)\ge B}$ |
| Maximize | $-\infty$ | ${B\gets\max(B,v)}$ | ${UB(P)\le B}$ |

> *Minimization.* ${LB(P)\ge B}$ rules out **every** cheaper completion $X$.
>
> $$
> w(X)\ge OPT(P)\ge LB(P)\ge B.
> $$

❌ **1** expensive completion justifies pruning. Its cost is an **upper** bound.

**(b) Search for 1 optimum**

1. Start with the root active. Initialize $B$ for the chosen objective.
2. Remove an active node. Prune it, update $B$ if complete, or add its children.
3. No active nodes left $\implies$ return the best solution or report infeasible.

**Exact.** Every pruned branch had no better solution. The worst case is exponential.

**(c) Equality at the threshold for minimization**

$$
\begin{aligned}
\text{Improve }B\quad &\text{prune if } LB(P)\ge B,\\
\text{Find cost }\le K\quad &\text{prune if } LB(P)>K,\\
\text{Find all optima}\quad &\text{prune if } LB(P)>B.
\end{aligned}
$$

${LB(P)=K}$ still allows a solution of cost $K$. It does not certify one.

**(d) Optimality certificate for minimization**

**A feasible $\boldsymbol{B}$ is optimal** once every active branch has ${LB(P)\ge B}$.

- Larger valid $LB$ or smaller ${B\implies}$ more chances to prune.
- ✅ Recheck ${LB(P)\ge B}$ when expanding $P$. The incumbent may have fallen.

> [!NOTE]
>
> **Q1. Minimum set cover by branch and bound.** *(DPV 9.3, Lec 13.0, adapted)*
>
> $h$ sets taken, $u$ elements uncovered, $B$ sets in the best complete cover.
>
> **(a) Prune if a greedy completion uses more than $\boldsymbol{B}$ sets.**
>
> ❌ Greedy gives an **upper** bound. Another completion may use fewer sets.
>
> **(b) Give a lower bound.**
>
> **Lower bound.** $d$ = most new elements a remaining set can cover.
>
> - ${u=0\implies}$ update ${B\gets\min(B,h)}$.
> - ${u>0}$ and ${d=0\implies}$ prune as infeasible.
> - ${u,d>0\implies LB=h+\lceil \frac ud\rceil}$.
>
> *Proof.* Any completion with $q$ more sets covers at most $qd$ new elements.
>
> $$
> qd\ge u
> \implies h+q\ge h+\left\lceil\frac ud\right\rceil=LB.
> $$
>
> **(c) Choose and expand a branch.**
>
> 1. Pick an active node of smallest $LB$. Recheck ${LB\ge B}$ before expanding.
> 2. Pick an uncovered element in the fewest remaining sets.
> 3. Create 1 child per such set. Every completion needs at least 1 of them.
>
> **(d) If ${\boldsymbol{LB=B}}$, this branch contains another optimum.**
>
> ❌ A lower bound need not be attainable.
>
> Prune ties for **1 optimum**. Keep ties for **all optima**.

### 5.2.5 TSP lower bounds

**Undirected TSP.** Fix a prefix $P$ from $a$ to $b$. Let $U$ be the unvisited cities.

$MST(U)$ = minimum tree cost on $U$. $OPT(P)$ = cheapest tour cost with prefix $P$.

**(a) Bound for nonempty $\boldsymbol{U}$**

**Lower bound.** Fixed prefix, cheapest exit, MST on $U$, cheapest return.

$$
\begin{aligned}
LB(P)&=w(P)+\min_{u\in U}w(b,u)\\
&\quad +MST(U)+\min_{v\in U}w(v,a)\\
&\le OPT(P).
\end{aligned}
$$

![Every completion leaves b, spans U by a path, and reconnects to a.](assets/tsp-complete.svg)

> *Proof.* A completion leaves $b$, visits $U$ along a path $Q$, then returns to $a$.
>
> 1. **Middle.** $Q$ visits each vertex of $U$ once, so it is a spanning tree on $U$.
>
>    ${\implies w(Q)\ge MST(U)}$ by minimality of the MST.
> 2. **Links.** The exit and return each cost at least their respective minima.
>
> $\implies$ Every completion costs at least $LB(P)$, including the cheapest.

For ${|U|=1}$, both links meet the same city and ${MST(U)=0}$.

**(b) Branch and bound**

**Incumbent.** $B$ = cheapest complete tour cost found so far, initially $\infty$.

1. **Complete.** ${U=\varnothing\implies}$ close if possible, update $B$ and stop this branch.
2. **Infeasible.** $G[U]$ disconnected, no exit or no return ${\implies LB(P)=\infty}$.
3. **Prune** if ${LB(P)\ge B}$. Otherwise branch to each unvisited neighbor of $b$.

**Time.** Prim with an array costs $O(n^2)$ per bound. Up to ${(n-1)!}$ orders.

> [!NOTE]
>
> **Q1. Cheapest tour from $\boldsymbol{A}$. Thin edges cost 1, thick edges 2.** *(HW11, 2024 HW11 · (a) pre-lecture budget variant)*
>
> Current best $ABCEDGA$ costs 8.
>
> ![The 6 cities and all available edges with their costs.](assets/bb6.svg)
>
> **(a) Bound completions of $\boldsymbol{ABC}$. Test budget 8 and strict improvement.**
>
> **${\boldsymbol{LB(ABC)=8}}$.** For ${U=\{D,E,G\}}$, the cheapest exit is $CE$.
>
> $ED,DG$ form an MST of $U$ at 1 each. Only $G$ in $U$ can return to $A$.
>
> $$
> LB(ABC)=\underbrace{3}_{AB,BC}+\underbrace{1}_{CE}
> +\underbrace{2}_{ED,DG}+\underbrace{2}_{GA}=8.
> $$
>
> - **Budget ${\boldsymbol{K=8}}$.** Prune if ${LB>K}$. Keep $ABC$. $ABCEDGA$ proves YES.
> - **Improve ${\boldsymbol{B=8}}$.** Prune if ${LB\ge B}$. Discard $ABC$.
>
> $ABCDEG$ costs 8 before the return edge $GA$. It cannot certify the budget.
>
> **(b) A tour starting with $\boldsymbol{ACB}$ can also attain 8.**
>
> ❌ **${\boldsymbol{LB(ACB)=8}}$ is unattainable.**
>
> The only exit is $BG$. The only return is $GA$.
>
> $\implies$ Visiting $D,E$ in between would repeat $G$.
>
> **(c) Try $\boldsymbol{ABG}$ instead.**
>
> $$
> LB(ABG)=\underbrace{2}_{AB,BG}+\underbrace{1}_{GD}
> +\underbrace{2}_{DE,EC}+\underbrace{1}_{CA}=6.
> $$
>
> **$\boldsymbol{ABGDECA}$** costs 6. 6 edges of cost at least 1 prove optimality.
>
> **(d) The 2 cheapest edges across $\boldsymbol{U}$'s cut lower-bound the link cost.**
>
> ✅ Each completion crosses this cut on 2 distinct edges.
>
> Dropping the endpoint restrictions can only lower the minimum.
>
> **(e) $\boldsymbol{MST(V)}$ alone gives a lower bound for every branch.**
>
> ✅ Delete any edge $e$ of an optimal tour. The path spans $V$ and is acyclic.
>
> $\implies$ It is a spanning tree. By minimality of the MST,
>
> $$
> MST(V)\le\underbrace{OPT-w(e)}_{\text{spanning path}}
> < OPT\le OPT(P).
> $$
>
> The strict inequality uses ${w(e)>0}$.
>
> **(f) Adding $\boldsymbol{w(P)}$ to $\boldsymbol{MST(V)}$ preserves the bound.**
>
> ❌ The MST can already contain $P$. The tour $ABGDECA$ uses 6 unit edges.
>
> Any 5 of them form a spanning tree.
>
> All edges cost at least 1 ${\implies MST(V)=5}$.
>
> ${\implies w(ABG)+MST(V)=2+5>6}$.

## 5.3 Local search

### 5.3.1 TSP neighborhoods

**(a) Local optimality**

==**Neighborhood**== $N(s)$ = feasible solutions 1 move from $s$.

For minimization, a ==**local optimum**== satisfies

$$
f(s)\le f(s')\qquad\forall s'\in N(s).
$$

==**Local search**==. Start feasible. Make **strict improvements** until none remains.

- ✅ Strict improvement forbids repeats. On a finite set, the search terminates.
- ❌ Polynomial time per move $\implies$ polynomial total time.
- ❌ Local optimum $\implies$ global optimum.

**(b) TSP 2-change**

Complete undirected graph. **$\boldsymbol{\frac{n(n-3)}2}$ neighbors**, **$\boldsymbol{O(n^2)}$ per scan**.

1 edge removed $\implies$ only the original edge can close the path.

![Remove 2 nonadjacent edges and reverse the segment between them.](assets/two-change.svg)

**Move.** Remove nonadjacent $ab,cd$ in tour order. Reverse $b,\ldots,c$. Insert $ac,bd$.

$$
\begin{aligned}
\Delta&=w(ac)+w(bd)-w(ab)-w(cd),\\
\#\text{neighbors}&=\binom n2-\underbrace{n}_{\text{adjacent pairs}}=\frac{n(n-3)}2.
\end{aligned}
$$

**Rule.** Take a move with ${\Delta<0}$. 4 costs per test. Stop when none improves.

The number of improving moves can be exponential.

❌ Every 2-change local optimum gives a constant factor for arbitrary costs.

**(c) Larger neighborhoods**

**3-change** permits replacing **at most 3 edges**. $O(n^3)$ neighbors.

$$
\begin{aligned}
&N_2(s)\subseteq N_3(s)\\
\implies\ &\text{3-change local optimum is also 2-change local}.
\end{aligned}
$$

Neither guarantees a shortest tour.

### 5.3.2 Independent restarts

**Independent runs.** Success probability ${p>0}$ per run. Keep the best of $k$.

**Failure probability $\boldsymbol{\le\delta}$.** For ${0<\delta<1}$, it suffices to use

$$
k=\left\lceil\frac{\ln(1/\delta)}p\right\rceil.
$$

> $$
> \begin{aligned}
> \Pr[\text{all miss}]&=(1-p)^k\le e^{-pk},\\
> e^{-pk}\le\delta&\iff pk\ge\ln(1/\delta).
> \end{aligned}
> $$

> [!NOTE]
>
> **Q1. Repeat a 2-change search on $\boldsymbol{n}$ cities from independent random tours.** *(Lec 13.0, Stanford online PS6 Q1, adapted)*
>
> **(a) $\boldsymbol{O(n^2)}$ per scan ${\boldsymbol{\implies}}$ polynomial total time.**
>
> ❌ The number of scans can be exponential.
>
> **(b) Using every tour as a neighbor gives an exact polynomial algorithm.**
>
> ❌ Exact, but a scan considers $\frac{(n-1)!}2$ tours up to rotation and reversal.
>
> **(c) Success ${\boldsymbol{0<p<1}}$ per run. Some finite $\boldsymbol{k}$ makes success certain.**
>
> ❌ Independence gives failure probability ${(1-p)^k>0}$.
>
> For ${p=2^{-n}}$, even success probability $\frac12$ needs exponentially many runs.
>
> $$
> \begin{aligned}
> &\tfrac12\le \Pr[\text{some success}]\le kp\quad\text{(union bound)}\\
> \implies\ &k\ge 2^{n-1}.
> \end{aligned}
> $$

### 5.3.3 Cuts and bisections

**Unweighted graph.** Accept only a decrease in the number of crossing edges.

- **Min cut.** Move 1 vertex. Keep both sides nonempty.
- **Minimum bisection.** Swap 1 vertex from each side to keep equal sizes.

**At most $\boldsymbol{m}$ moves.** Each saves at least 1 of the initial $\le m$ crossing edges.

❌ Either local optimum must be global.

**Exact optimization.** Min cut is in P. Minimum bisection is NP-hard.

> [!NOTE]
>
> **Q1. Minimize crossing edges in a simple undirected graph.** *((a–b) Stanford online PS6 Q5 · (c–e) bisection variants)*
>
> Flip 1 vertex only if the cost drops and both sides stay nonempty.
>
> ![3 crossing edges join the 2 triangles. The vertex z has just 1 incident edge.](assets/minlocal.svg)
>
> **(a) At most $\boldsymbol{m}$ moves are possible.**
>
> ✅ At most $m$ edges cross initially. Each flip saves at least 1.
>
> **(b) The final cut costs at most ${\boldsymbol{2\,OPT}}$.**
>
> ❌ Cost 3 is locally optimal, but isolating $z$ costs 1.
>
> A flip adds $s_v$ same-side edges to the cut and removes $c_v$ crossing edges.
>
> ${\implies \Delta_v=s_v-c_v\ge0}$ at every vertex in this graph.
>
> **(c) For even $\boldsymbol{n}$, a single flip can preserve a bisection.**
>
> ❌ A flip changes both sizes. Swap 1 vertex from each side.
>
> ${\implies \left(\frac n2\right)^2=\frac{n^2}{4}}$ possible swaps.
>
> **(d) A swap changes the cost by the sum of the 2 separate flip changes.**
>
> ❌ For adjacent $u,v$, each flip alone removes $uv$. The swap leaves it crossing.
>
> $\implies$ Add 2 to undo the double subtraction. Use the **original** flip costs.
>
> $$
> \Delta_{\rm swap}=\Delta_u+\Delta_v+
> \begin{cases}
> 2&uv\in E,\\
> 0&uv\notin E.
> \end{cases}
> $$
>
> **(e) If no swap improves a bisection, it is minimum.**
>
> ❌ A single swap can be too restrictive. Swapping 2 pairs can improve the cut.
>
> ![Red edges cross between blue and white. The first swap raises the cost from 4 to 5. The next lowers it to 3.](assets/bisect.svg)
>
> A top flip costs $+1$, a bottom flip at least 0. The correction is nonnegative.
>
> $\implies$ Any single swap costs at least 5. Swapping 2 pairs can reach 3.

### 5.3.4 MST exchanges

Given a spanning tree $T$, test exchanges of 1 tree edge for 1 outside edge.

✅ **No improving exchange ${\boldsymbol{\iff T}}$ is an MST.**

1. **Move.** Add ${e=uv\notin T}$. Remove a heaviest edge $f$ on the tree path $u$ to $v$.
2. **Test.** ${w(e)<w(f)\implies}$ take the exchange.
3. **Stop.** Return $T$ when no swap improves it.

> - ${(\Leftarrow)}$ An MST minimizes total weight, so no swap improves it.
> - ${(\Rightarrow)}$ For each outside edge $e$, ${w(e)\ge w(f)}$ for its heaviest path edge $f$.
>
>   ${\implies T}$ passes the MST test on every outside edge.

**At most ${\boldsymbol{(n-1)m}}$ improving swaps.** Each lowers the sum of edge ranks.

> [!NOTE]
>
> **Q1. Exchange edges in a spanning tree $\boldsymbol{T}$ of a connected undirected graph.** *(DPV 9.5)*
>
> Add $e$ and remove a different edge $f$ from the resulting cycle.
>
> **(a) Reach a chosen tree $\boldsymbol{T^*}$ in at most ${\boldsymbol{n-1}}$ swaps.**
>
> ![Removing the target edge e splits the target tree. The path in the current tree crosses the same cut at f.](assets/toward-mst.svg)
>
> *Exchange argument.* Keep all current edges of $T$ that also belong to $T^*$.
>
> 1. **Find.** Choose ${e=uv\in T^*\setminus T}$. Then ${T^*-e}$ separates $u,v$.
>
>    $\implies$ The path in $T$ from $u$ to $v$ crosses the cut at some $f$.
>
>    Only $e$ joins these components in $T^*$ ${\implies f\notin T^*}$.
> 2. **Exchange.** ${T'=T+e-f}$.
> 3. **Feasibility.** $f$ lies on the cycle in ${T+e\implies T'}$ is a spanning tree.
> 4. **Value.** ${|T^*\setminus T'|=|T^*\setminus T|-1}$.
>
>    $\implies$ At most ${|T^*\setminus T|\le n-1}$ swaps.
>
> **(b) For an MST $\boldsymbol{T^*}$ these swaps never increase the cost.**
>
> ✅ $f$ reconnects ${T^*-e\implies T^*-e+f}$ is a spanning tree.
>
> $$
> \begin{aligned}
> &w(T^*)\le w(T^*-e+f)&&\text{MST}\\
> \implies\ &w(e)\le w(f)\\
> \implies\ &w(T+e-f)\le w(T).
> \end{aligned}
> $$
>
> **(c) Every tree $\boldsymbol{T}$ with no strictly improving swap is an MST.**
>
> ✅ For each ${e\notin T}$, no swap improves ${T\iff e}$ is heaviest on its cycle in ${T+e}$.
>
> Delete each outside edge. Its tree path is intact when deleted.
>
> $\implies$ The cycle property preserves an MST until only $T$ remains.
>
> **(d) Bound the number of strictly improving swaps.**
>
> Rank the edges from lightest to heaviest. Break ties arbitrarily.
>
> A strict improvement lowers the rank sum by at least 1.
>
> $$
> \#\text{improving swaps}\le\sum_{e\in T_{\rm initial}}\operatorname{rank}(e)\le (n-1)m.
> $$

### 5.3.5 Simulated annealing

**(a) Acceptance rule**

==**Simulated annealing**==. Allow uphill moves. Return the **best** seen.

For minimization, propose a random neighbor $s'$ at ==**temperature**== ${T>0}$.

${\Delta=f(s')-f(s)}$ is the increase in cost.

$$
\Pr[\text{accept}\mid s']=\begin{cases}
1&\Delta\le0,\\
e^{-\Delta/T}&\Delta>0.
\end{cases}
$$

- **Tie** ${\Delta=0}$. Always accept.
- **Uphill** ${\Delta>0}$. Increasing $\Delta$ lowers acceptance. Increasing $T$ raises it.

${T\to\infty\implies}$ nearly all moves accepted. ${T\downarrow0\implies}$ uphill moves unlikely.

**(b) Fixed temperature**

**Stationary distribution.** Finite connected graph, symmetric proposals.

Uniform choice is symmetric if all states have equally many neighbors.

$$
\begin{aligned}
\pi_T(x)&\propto e^{-f(x)/T},\\
f(x)<f(y)&\implies\pi_T(x)>\pi_T(y).
\end{aligned}
$$

**(c) Cooling schedule**

**Depth.** Smallest peak cost increase needed to escape to a cheaper state.

Assume a finite connected state graph with symmetric proposals.

Choose $C$ above the maximum depth of the suboptimal local minima.

$$
\begin{aligned}
&T(t)\downarrow0,\qquad T(t)\ge \frac{C}{\log(1+t)}\\
\implies\ &\Pr[s_t\text{ is optimal}]\longrightarrow1.
\end{aligned}
$$

❌ A fixed finite number of steps guarantees an optimum.

> [!NOTE]
>
> **Q1. A tour of 6 cities costs 28. All its 2-change neighbors cost at least 30.** *(Pre-lecture, DPV 9.10(a) and variants)*
>
> ![2 edges change to reach cost 30. 2 more change to reach 26.](assets/opt2.svg)
>
> **(a) Checking every 2-change certifies that 28 is optimal.**
>
> ❌ This certifies a **2-change local optimum**. The right tour costs 26.
>
> **(b) A 3-change can go directly from 28 to 26.**
>
> ✅ Replace $AD,CE,BF$ by $DE,BC,AF$. Keep the other 3 edges.
>
> **(c) A 3-change local optimum is also a 2-change local optimum.**
>
> ✅ Allow **up to** $k$ replacements in a $k$-change ${\implies N_2(s)\subseteq N_3(s)}$.
>
> **(d) Give annealing acceptance probabilities for ${\boldsymbol{28\to30\to26}}$ at $\boldsymbol{T}$.**
>
> $$
> \begin{aligned}
> 28\to30&\quad\Delta=2 &&\Pr[\text{accept}]=e^{-2/T},\\
> 30\to26&\quad\Delta=-4 &&\Pr[\text{accept}]=1.
> \end{aligned}
> $$
>
> **(e) From 30, strict improvement alone determines the final tour.**
>
> ❌ Both 28 and 26 improve 30. The choice of move matters.
>
> **(f) Cooling faster only saves time.**
>
> ❌ Lower ${T\implies}$ smaller ${e^{-2/T}\implies}$ less chance of escaping from 28.

# 6. Approximation algorithms

## 6.1 Approximation bounds

### 6.1.1 Approximation ratio

**Values.** $ALG$ = value returned, $OPT$ = optimum. Assume nonnegative objectives.

**(a) Definition and guarantee**

==**$\boldsymbol{a}$-approximation**==. Return a feasible solution. For ${a\ge1}$,

$$
\begin{aligned}
\text{Minimize}\quad&OPT\le ALG\le a\,OPT,\\
\text{Maximize}\quad&\frac{OPT}a\le ALG\le OPT.
\end{aligned}
$$

- **Maximization.** Factor 2 and fraction $\frac12$ both mean ${ALG\ge \frac{OPT}2}$.
- **In expectation.** Apply the bound to $E[ALG]$. A single run may miss it.
- **Tight.** No smaller factor holds for all inputs.

  1 instance attaining the ratio at ${OPT>0}$ suffices to rule out a smaller factor.

**(b) Proof by a bound on $\boldsymbol{OPT}$**

1. **Feasibility.** Show that the returned solution satisfies every constraint.
2. **Value.** Use a lower bound ${L\le OPT}$ or an upper bound ${U\ge OPT}$.

   $$
   \begin{aligned}
   \text{Minimize}\quad &ALG\le aL\le a\,OPT,\\
   \text{Maximize}\quad &ALG\ge \frac Ua\ge \frac{OPT}a.
   \end{aligned}
   $$

**(c) Proof by a bound on the loss**

**Maximization.** For a loss bound use a **lower bound** ${L\le OPT}$.

$$
\begin{aligned}
&OPT-ALG\le\varepsilon L\le\varepsilon\,OPT\\
\implies\ &ALG\ge(1-\varepsilon)OPT.
\end{aligned}
$$

> [!NOTE]
>
> **Q1. Minimize a nonnegative cost. Does the algorithm guarantee ${\boldsymbol{ALG\le2\,OPT}}$?** *(Pre-lecture, approximation ratios)*
>
> **(a) A feasible solution of cost $\boldsymbol{U}$ and ${\boldsymbol{ALG\le2U}}$ prove the guarantee.**
>
> ❌ ${U\ge OPT}$. A **lower** bound $L$ would give ${ALG\le2L\le2\,OPT}$.
>
> **(b) 1 instance with ${\boldsymbol{ALG=2\,OPT>0}}$ proves the guarantee.**
>
> ❌ It rules out a better factor. The guarantee must hold on **every** input.
>
> **(c) An algorithm of factor 2 also satisfies factor 3.**
>
> ✅ ${ALG\le2\,OPT\le3\,OPT}$.
>
> **(d) A factor of 2 must be attained on some input with ${\boldsymbol{OPT>0}}$.**
>
> ❌ A factor is an upper bound. First Fit uses ${<2\,OPT}$ bins for ${n>0}$.

### 6.1.2 Bounds on OPT

**(a) Lower bounds for minimization**

| Problem | Lower bound on $\boldsymbol{OPT}$ | Algorithm and guarantee |
|---|---|---|
| **Vertex cover** | Maximal matching size $\lvert M\rvert$ | Both endpoints, $2\lvert M\rvert\le2\,OPT$ |
| **Bin packing** (${n>0}$) | Total size $\sum_i a_i$ | First Fit, $b<2\,OPT$ |
| **Scheduling** | Mean load, longest job | Least load, $ALG\le(2-\frac1m)OPT$ |
| **Metric TSP** | MST weight $w(T)$ | Preorder, $H\le2w(T)\le2\,OPT$ |

**1. Vertex cover.** Return both endpoints of each edge in a **maximal** matching $M$.

> **Feasibility.** An uncovered edge would extend $M$, contradicting maximality.
>
> **Value.** The edges of $M$ are disjoint. Each needs a distinct cover vertex.
>
> $$
> |M|\le OPT\implies ALG=2|M|\le2\,OPT.
> $$

**2. Bin packing.** Use the **first** bin with room. Open a bin only if none fits.

> **Lower bound.** $n$ items of sizes ${0<a_i\le1}$, unit bins $\implies \sum_i a_i\le OPT$.
>
> **2 bins.** For ${i<j}$, the first item $x$ in bin $j$ did not fit in bin $i$.
>
> Loads only increase. For the final loads $L_i,L_j$,
>
> $$
> L_i+x>1,\quad L_j\ge x\implies L_i+L_j>1.
> $$
>
> **All $\boldsymbol{b}$ bins.** ${b=1}$ is optimal. For ${b\ge2}$, the cyclic sum counts each load twice.
>
> $$
> \begin{aligned}
> b&<(L_1+L_2)+\cdots+(L_b+L_1)\\
>  &=2\sum_i a_i\le2\,OPT.
> \end{aligned}
> $$

**3. Scheduling.** Minimize the largest load on $m$ identical machines.

Assign each whole job to a **least-loaded** machine. Any job order works.

> **Lower bounds.** Total length $S=\sum_i t_i$. No job can be split.
>
> $$
> \underbrace{\frac Sm}_{\text{mean load}}\le OPT,\qquad
> \underbrace{\max_i t_i}_{\text{longest job}}\le OPT.
> $$
>
> **Last job.** Let $j$ be the last job on a machine finishing last.
>
> Just before assigning $j$, that machine had minimum load $L$.
>
> All $m$ loads were at least $L$. Their sum excluded $j$.
>
> $$
> \begin{aligned}
> &mL\le S-t_j\le m\,OPT-t_j\\
> \implies\ &L\le OPT-\frac{t_j}m\\
> \implies\ &ALG=L+t_j\le OPT+\left(1-\frac1m\right)t_j\\
> \implies\ &ALG\le\left(2-\frac1m\right)OPT\qquad(t_j\le OPT).
> \end{aligned}
> $$

**4. Metric TSP.** Visit vertices in DFS **preorder** on an MST $T$. Return to the root.

> **${\boldsymbol{w(T)\le OPT}}$.** Deleting $e$ from an optimal tour leaves a spanning tree.
>
> $T$ minimizes spanning tree cost $\implies w(T)\le OPT-w(e)\le OPT$.
>
> **${\boldsymbol{H\le2w(T)}}$.** DFS uses each tree edge once in each direction. Cost $2w(T)$.
>
> ![Keep first visits and the final return. Replace h,b,a,d by h,d.](assets/dfs-tour.svg)
>
> Keep first visits and the final return. Join consecutive kept vertices directly.
>
> **Triangle inequality.** Each direct edge costs at most the segment it replaces.
>
> $$
> \begin{aligned}
> w(h,d)&\le w(h,b)+w(b,d)\\
>       &\le w(h,b)+w(b,a)+w(a,d).
> \end{aligned}
> $$
>
> Sum over all segments $\implies H\le2w(T)\le2\,OPT$.

**(b) Upper bounds for maximization**

| Problem | Upper bound on $\boldsymbol{OPT}$ | Algorithm and guarantee |
|---|---|---|
| **Max cut** | Total weight $W$ | Local search, $C\ge\frac W2\ge\frac{OPT}2$ |
| **Max cut** | Total weight $W$ | Random cut, $E[C]=\frac W2\ge\frac{OPT}2$ |
| **0/1 knapsack** | ${G+B}$ | Better packing, ${\max\{G,B\}\ge\frac{OPT}2}$ |

**Max cut.** Nonnegative weights on a loopless undirected graph. $C$ = cut weight.

Each edge contributes at most once $\implies OPT\le W=\sum_e w(e)$.

**1. Local search.** Start with any cut. Repeatedly flip a vertex that increases $C$.

> Flipping $v$ gains same-side weight $s_v$ and loses crossing weight $c_v$.
>
> **Every run.** No flip helps at termination. Each edge counts at both ends.
>
> $$
> \begin{aligned}
> &\Delta C=s_v-c_v\le0\quad\forall v\\
> \implies\ &2(W-C)=\sum_v s_v\le\sum_v c_v=2C\\
> \implies\ &C\ge\frac W2\ge\frac{OPT}2.
> \end{aligned}
> $$

**2. Random cut.** Toss 1 independent fair coin **per vertex** to choose its side.

> **In expectation.** Sum the edge contributions by linearity.
>
> $$
> \begin{aligned}
> \Pr[uv\text{ crosses}]&=\Pr[01]+\Pr[10]=\frac14+\frac14=\frac12\\
> \implies E[C]&=\sum_e w(e)\Pr[e\text{ crosses}]\\
> &=\frac W2\ge\frac{OPT}2.
> \end{aligned}
> $$

**3. 0/1 knapsack.** Discard items larger than capacity $S$. If none remain, return $\varnothing$.

- **Ratio order** ($G$). Scan in nonincreasing $\frac{v_i}{s_i}$. Take each item that fits.
- **Best single item** ($B$). Take the most valuable item with $s_i\le S$.

**Return** the better packing, $ALG=\max\{G,B\}$.

> If all fit, ${G=OPT}$. Otherwise $L$ is the prefix before the **first skipped** item $k$.
>
> ![The prefix L fits. Fractional knapsack fills the remaining space with part of k.](assets/ratio-bound.svg)
>
> **Upper bound.** Every 0/1 packing remains feasible if fractions are allowed.
>
> **Fractional optimum.** Ratio order fills the bag with $L$ and part of $k$.
>
> Greedy took $L$, so $v(L)\le G$. Item $k$ fits alone, so $v_k\le B$.
>
> $$
> \begin{aligned}
> OPT&\le OPT_{\rm fractional}\\
> &\le v(L)+v_k\le G+B\\
> \implies ALG&=\max\{G,B\}\ge\frac{G+B}2\ge\frac{OPT}2.
> \end{aligned}
> $$

## 6.2 Graph problems

### 6.2.1 Max cut

==**Max cut**==. Maximize crossing weight $C$ in a loopless undirected graph.

Weights are nonnegative. Total weight ${W=\sum_{e\in E}w(e)\ge OPT}$.

**(a) Local search**

**At any local optimum under vertex flips, ${\boldsymbol{C\ge \frac W2\ge \frac{OPT}2}}$.**

**Rule.** Start with any cut. Flip ${v\iff\Delta C>0}$.

$$
\Delta C=\underbrace{s_v}_{\text{weight to own side}}
         -\underbrace{c_v}_{\text{weight across}}.
$$

![Moving v gains same-side edges and loses crossing edges.](assets/max-flip.svg)

> *Proof.* A flip gains same-side edges and loses crossing edges.
>
> Termination $\implies$ no positive gain. Each edge is counted at both endpoints.
>
> $$
> \begin{aligned}
> &s_v\le c_v\quad\forall v\\
> \implies\ &2(W-C)=\sum_{v\in V}s_v\le\sum_{v\in V}c_v=2C\\
> \implies\ &C\ge \frac W2\ge \frac{OPT}2.
> \end{aligned}
> $$

**Time.** Each scan costs ${O(n+m)}$. Integer weights $\implies$ gain at least 1 per flip.

- **Unit weights.** ${W=m\implies}$ at most $m$ flips.
- **Integer weights.** At most $W$ flips. This bound is **pseudo-polynomial**.

**(b) Random cut**

**${\boldsymbol{E[C]=\frac W2\ge \frac{OPT}2}}$.** Use an independent fair coin per vertex in $O(n)$ time.

> $$
> \begin{aligned}
> \Pr[uv\text{ crosses}]&=\Pr[01]+\Pr[10]=\frac12\\
> \implies E[C]&=\sum_{e\in E} w(e)\Pr[e\text{ crosses}]\\
> &=\frac W2\ge\frac{OPT}2.
> \end{aligned}
> $$

Linearity of expectation does not require independent edge events.

> [!NOTE]
>
> **Q1. Max cut on a loopless undirected graph, nonnegative weights totaling $\boldsymbol{W}$.** *(DPV 9.9, MIT 6.046 Spring 2011 Practice Final Q2)*
>
> **Compare independent fair coins with improving single-vertex flips.**
>
> **(a) ${\boldsymbol{E[C]=\frac W2\implies}}$ edge-crossing events are independent.**
>
> ❌ Linearity uses only ${\Pr[e\text{ crosses}]=\frac12}$ for each edge.
>
> On a triangle the number of crossing edges is always even.
>
> **(b) Both methods obtain at least $\boldsymbol{\frac{OPT}2}$ on every run.**
>
> ❌ Local flips guarantee ${C\ge \frac{OPT}2}$. Coins guarantee ${E[C]\ge \frac{OPT}2}$.
>
> **(c) Local search is polynomial for unit weights.**
>
> ✅ Gain ${\ge1\implies}$ at most $m$ moves. Each scan costs ${O(n+m)}$.
>
> **(d) The same proof gives polynomial time for positive integer weights.**
>
> ❌ $W$ moves is **pseudo-polynomial.** For $b$-bit weights, ${W\le m(2^b-1)}$.
>
> **(e) A balanced-cut solver guarantees fraction $\boldsymbol{\rho}$ of its optimum.**
>
> **Obtain the same fraction for unrestricted max cut.**
>
> 1. **Construction.** Add $n$ isolated vertices. Run the balanced solver.
>
>    Remove the isolates and keep the cut on $G$.
> 2. **Correctness.** ${OPT_{\rm balanced}=OPT}$.
>
>    - **Extend.** Sides of sizes ${k,n-k}$ gain ${n-k,k}$ isolates, giving $n$ per side.
>    - **Restrict.** Removing isolates changes no crossing edge.
>
>    Both operations preserve weight ${\implies ALG\ge\rho\,OPT_{\rm balanced}=\rho\,OPT}$.
> 3. **Time.** 1 solver call on $2n$ vertices and ${O(n+m)}$ extra work.

### 6.2.2 Multiway cut

**Goal.** Separate every pair of terminals by deleting the fewest undirected edges.

- **2 terminals.** 1 min cut is optimal.
- **3 terminals.** A **2-approximation** uses 2 min cuts.

  Isolate $a$ from $\{b,c\}$ and $b$ from $\{a,c\}$. Delete the union of the 2 cuts.

> [!NOTE]
>
> **Q1. Delete the fewest undirected edges separating every pair of terminals.** *(DPV 9.7, adapted)*
>
> **(a) Solve the 2-terminal case exactly.**
>
> 1. Replace each edge by 2 opposite unit arcs. Compute a max flow.
> 2. Let $A$ be the vertices reachable from $s$ in the final residual graph.
>
>    Return all original edges with exactly 1 endpoint in $A$.
>
> 1 outgoing arc per crossing edge $\implies$ cut capacity equals cut size.
>
> Max-flow min-cut $\implies$ this set has minimum size.
>
> **(b) With terminals $\boldsymbol{a,b,c}$, give a 2-approximation using 2 min cuts.**
>
> ![1 cut blocks paths from a to both other terminals. The other also blocks paths from b to c.](assets/terminal-cuts.svg)
>
> 1. Merge $b,c$ into 1 sink. Find a min cut $C_a$ from $a$. Keep parallel edges.
> 2. Restart from $G$. Merge $a,c$ and find $C_b$ from $b$.
> 3. Return ${C_a\cup C_b}$.
>
> **Feasibility.** $C_a$ separates $a$ from both others. $C_b$ separates $b$ from $c$.
>
> **Value.** Any optimum separates each terminal from the other 2.
>
> ${\implies |C_a|\le OPT}$ and ${|C_b|\le OPT}$ by minimality of each cut.
>
> $$
> |C_a\cup C_b|\le |C_a|+|C_b|\le 2\,OPT.
> $$
>
> **Time.** 2 max flow calls and ${O(n+m)}$ extra work.
>
> **(c) Give a local search starting from a feasible solution.**
>
> 1. In the remaining graph, give each component its terminal's label.
>
>    A component without a terminal can take any label. Restore all edges.
> 2. Move a **nonterminal** from $i$ to $j$ if it has more neighbors in $j$ than in $i$.
> 3. When no move helps, delete the original edges between different labels.
>
> **Feasibility.** The 3 terminals keep distinct labels.
>
> **Value.** A move saves the number of neighbors in $j$ minus the number in $i$.
>
> $\implies$ At least 1 edge saved per move, at most $m$ moves.

### 6.2.3 Vertex cover

**Minimum vertex cover.** Pick the fewest vertices meeting every edge.

**(a) Matching definitions**

A ==**matching**== $M$ is a set of edges with **disjoint endpoints**. **Free** = unmatched.

- **Maximal** $\iff$ no edge joins 2 free vertices.
- **Maximum** $\iff$ no matching has more edges.
- **Perfect** $\iff$ every vertex is matched.

- ✅ Perfect $\implies$ maximum. ❌ Maximum $\implies$ perfect.
- ✅ Maximum $\implies$ maximal. ❌ Maximal $\implies$ maximum.

**(b) A 2-approximation in ${\boldsymbol{O(n+m)}}$**

**Rule.** Take both endpoints of each edge in a **maximal** matching $M$.

1. Start with all vertices free. Scan edges in any order.
2. If $u,v$ are both free, take $uv$ and mark both endpoints.
3. Return the set $S$ of marked vertices.

> **Feasibility.** An uncovered edge would join 2 free vertices, violating maximality.
>
> **Value.** The edges in $M$ are disjoint. Each needs a distinct cover vertex.
>
> $$
> |M|\le OPT_{VC}\implies |S|=2|M|\le2\,OPT_{VC}.
> $$

**Time.** Initialize $n$ marks and scan $m$ edges once ${\implies O(n+m)}$.

> [!NOTE]
>
> **Q1. Return both endpoints of each edge in a maximal matching.** *(Pre-lecture, Stanford online PS6 Q2 and variants)*
>
> ![2 disjoint edges can be maximal. 3 disjoint edges match all vertices and certify a minimum cover of size 3.](assets/vc6.svg)
>
> **(a) A maximal matching must be maximum.**
>
> ❌ **Maximal** means no edge can be added. The left matching has 2 edges.
>
> Vertices 3 and 6 are free but nonadjacent. The middle matching has 3 edges.
>
> **(b) Using a maximum matching gives a minimum vertex cover.**
>
> ❌ Taking both endpoints still costs $2|M|$. A cover can need only $|M|$.
>
> Here ${|M|=3}$. The cover $\{1,3,5\}$ attains the lower bound.
>
> **(c) Taking 1 endpoint per matched edge always gives a cover.**
>
> ❌ An unmatched edge may have 2 unchosen ends.
>
> On the left, 2 vertices cannot cover the 3 disjoint edges.
>
> **(d) Taking both endpoints gives a tight factor of 2.**
>
> ✅ The middle matching gives ${6=2\,OPT}$. The upper bound is attained.
>
> **(e) Greedy by highest remaining degree also guarantees factor 2.**
>
> ❌ This is greedy set cover on edges. Ties can violate factor 2.
>
> ![Each orange bar is 1 vertex. Its dots give edges to the green vertices.](assets/cover-groups.svg)
>
> Each orange bar is 1 vertex. Each dot joins it to the green vertex above.
>
> With $j$ rows left, the top bars and green vertices have degree $j$.
>
> $\implies$ Greedy can take that whole row. Only the green degrees decrease.
>
> All 12 green vertices cover every edge.
>
> $$
> ALG=3+4+6+12=25>2\cdot12\ge2\,OPT.
> $$

### 6.2.4 Independent set

**(a) Complementing a cover**

An ==**independent set**== contains **no adjacent pair**.

✅ $S$ is a vertex cover ${\iff I=V\setminus S}$ is an independent set.

${|I|=n-|S|\implies OPT_{IS}=n-OPT_{VC}}$.

**(b) Approximation by the complement**

A **2-approximate cover** $S$ gives ${I=V\setminus S}$ with

$$
|S|\le2\,OPT_{VC}\implies |I|\ge n-2\,OPT_{VC}.
$$

- ❌ In general, ${|I|\ge\frac{OPT_{IS}}2}$. Even ${I=\varnothing}$ is possible.
- ✅ If ${OPT_{VC}\le\frac n3}$, then ${|I|\ge\frac n3\ge\frac{OPT_{IS}}3}$.

**(c) Maximum degree $\boldsymbol{d}$**

**Any maximal independent set $\boldsymbol{I}$ gives a ${\boldsymbol{(d+1)}}$-approximation.**

**Rule.** Pick an unmarked vertex. Mark it and all its neighbors. Repeat until done.

> Maximality $\implies$ every vertex outside $I$ has a neighbor in $I$.
>
> Each vertex of $I$ accounts for itself and at most $d$ neighbors.
>
> $$
> n\le(d+1)|I|\implies |I|\ge\frac{n}{d+1}\ge\frac{OPT_{IS}}{d+1}.
> $$

**Time.** ${O(n+m)}$ by scanning vertices once and skipping marked vertices.

> [!NOTE]
>
> **Q1. Given a 2-approximate vertex cover $\boldsymbol{S}$, take ${\boldsymbol{I=V\setminus S}}$.** *(Berkeley CS170 Spring 2020 Final Q1(p)iv–v · (a) Lec 13.1)*
>
> **(a) A minimum cover gives a maximum independent set. Check $\boldsymbol{K_5}$.**
>
> ✅ $S$ covers every edge ${\iff I}$ is independent. Their sizes sum to $n$.
>
> In $K_5$, every pair is adjacent ${\implies OPT_{IS}=1}$ and ${OPT_{VC}=5-1=4}$.
>
> **(b) A 2-approximate cover always gives ${\boldsymbol{|I|\ge\frac12 OPT_{IS}}}$.**
>
> ❌ For 2 vertices joined by 1 edge, ${S=V}$ gives ${I=\varnothing}$ and ${OPT_{IS}=1}$.
>
> ![The complement of the 2 endpoints is empty. 1 vertex by itself is independent.](assets/one-edge.svg)
>
> **(c) ${\boldsymbol{OPT_{VC}\le \frac n3\implies |I|\ge \frac{OPT_{IS}}3}}$.**
>
> ✅ ${|I|=n-|S|\ge n-2\,OPT_{VC}\ge\frac n3\ge\frac{OPT_{IS}}3}$.

> [!NOTE]
>
> **Q2. An undirected graph has maximum degree $\boldsymbol{d}$.** *(DPV 9.4)*
>
> **(a) Find a maximal independent set $\boldsymbol{I}$ in ${\boldsymbol{O(n+m)}}$.**
>
> Start with ${I=\varnothing}$ and every vertex unmarked.
>
> 1. Scan the vertices in any order. Skip marked vertices.
> 2. For each unmarked $v$, add $v$ to $I$ and mark $v$ and all its neighbors.
>
> **Feasibility.** Adding $v$ excludes all its neighbors.
>
> **Maximality.** Each skipped vertex has a neighbor in $I$.
>
> **Time.** $n$ mark tests and at most $2m$ adjacency entries ${\implies O(n+m)}$.
>
> **(b) The greedy scan always gives a maximum independent set.**
>
> ❌ Maximal forbids **adding** a vertex. A larger set can require replacements.
>
> Here $\{2,4\}$ is maximal and $\{1,3,5\}$ is larger.
>
> ![Choosing 2 and 4 excludes 1, 3 and 5. The 2 neighborhoods overlap at 3.](assets/independent.svg)
>
> **(c) Prove a ${\boldsymbol{(d+1)}}$-approximation.**
>
> **Value.** Count **new** marks. Vertex 2 marks $\{1,2,3\}$. Vertex 4 adds $\{4,5\}$.
>
> Each pick adds at most ${d+1}$ vertices. All $n$ end marked.
>
> $$
> \begin{aligned}
> n&\le(d+1)|I|\\
> \implies |I|&\ge\frac n{d+1}\ge\frac{OPT_{IS}}{d+1}.
> \end{aligned}
> $$

## 6.3 Packing and scheduling

### 6.3.1 Bin packing

Pack ${n\ge1}$ items of sizes ${0<a_i\le1}$ into the fewest unit bins.

**(a) First Fit**

**Rule.** Use the first bin with enough space. Open a new bin only if none fits.

**Value.** For $b$ bins with final loads $L_i$,

$$
L_i+L_j>1\quad(i\ne j)\qquad b<2\,OPT.
$$

$\implies$ At most 1 bin has load $\le\frac12$.

> *Proof.*
>
> 1. **2 bins** ${i<j}$. The first item $x$ in bin $j$ did not fit in bin $i$.
>
>    ![When x opened bin j it did not fit earlier. Both final loads are at least their earlier values.](assets/ff-bound.svg)
>
>    $$
>    \begin{aligned}
>    &L_i+x>1,\qquad L_j\ge x\\
>    \implies\ &L_i+L_j>1.
>    \end{aligned}
>    $$
>
> 2. **All bins.** For ${b\ge2}$, pair each bin with the next and the last with the first.
>
>    $$
>    \begin{aligned}
>    b&<(L_1+L_2)+\cdots+(L_b+L_1)\\
>     &=2\sum_{i=1}^n a_i\le2\,OPT.
>    \end{aligned}
>    $$
>
>    Each load occurs in 2 sums. For ${b=1}$, the packing is optimal.

**Time.** Check up to $n$ bins for each of $n$ items ${\implies O(n^2)}$.

**(b) 2 bins**

**NP-hard even for 2 bins.** Partition $\le_p$ bin packing.

For items scaled to total 2, fitting in 2 unit bins forces an equal split.

> [!NOTE]
>
> **Q1. First Fit, unit bins, ${\boldsymbol{0<a_i\le1}}$. Use the first bin with enough space.** *(Lec 13.1, MIT 6.046 Spring 2012 Final Q4, adapted)*
>
> **(a) Rounding total size up gives the optimum.**
>
> ❌ 3 items of size $0.6$ need 3 bins, yet ${\lceil1.8\rceil=2}$.
>
> **(b) At most 1 bin ends with load $\boldsymbol{\le \frac12}$.**
>
> ✅ For ${i\ne j}$, First Fit gives ${L_i+L_j>1}$. At most 1 load can be $\le\frac12$.
>
> **(c) Sorting largest first makes First Fit optimal.**
>
> ❌ Sorted input $0.4,0.4,0.3,0.3,0.3,0.3$.
>
> First Fit packs the 2 largest together. The remaining 4 items need 2 more bins.
>
> ${OPT=2}$ by packing ${0.4+0.3+0.3}$ twice.
>
> ![First Fit groups both 0.4 items together. The optimum pairs each with 2 items of size 0.3.](assets/pack-jobs.svg)
>
> **(d) First Fit uses at most ${\boldsymbol{OPT+1}}$ bins.**
>
> ❌ The guarantee is ${FF<2\,OPT}$. The extra bins can grow with $OPT$.
>
> Give 4 items of size $0.4$, then 4 of size $0.6$.
>
> $$
> FF=2+4=6,\qquad OPT=4\quad\text{(pair }0.4+0.6\text{)}.
> $$
>
> **(e) Prove NP-hardness even for the question “Do 2 bins suffice?”**
>
> **NP-hard.** Partition $\le_p$ bin packing. Let positive integers $k_i$ sum to $M$.
>
> 1. **Construction.** Set ${a_i=\frac{2k_i}{M}}$.
>
>    ${a_i>1\implies k_i>\frac M2}$. No split exists. Output 3 unit items (NO).
> 2. **Correctness.** Otherwise ${\sum_{i=1}^n a_i=2}$.
>
>    $$
>    \begin{aligned}
>    &\text{the items fit in 2 bins}\\
>    \iff\ &\text{both bins are full}\\
>    \iff\ &\exists I,\quad\sum_{i\in I} k_i=\frac M2.
>    \end{aligned}
>    $$
>
> 3. **Time.** $O(n)$ arithmetic operations. Each fraction uses ${O(\log(M+1))}$ bits.

### 6.3.2 Machine scheduling

**Goal.** Minimize the largest load on $m$ identical machines. Job lengths ${t_1,\ldots,t_n>0}$.

**(a) Least-loaded machine**

**Rule.** Assign each whole job to a least-loaded machine. Any job order works.

**Guarantee.** Let $j$ be the last job on a machine finishing last.

$$
ALG\le OPT+(1-\tfrac1m)t_j\le(2-\tfrac1m)OPT.
$$

**Time.** For ${2\le m\le n}$, a min-heap gives ${O(m+n\log m)}$.

**(b) 2 machines**

**Total length $\boldsymbol{S}$.** Smaller load ${x\le \frac S2}$, larger load ${S-x}$.

$\implies$ Minimize ${S-x}$ by maximizing $x$.

For integer times, use 0/1 knapsack with ${s_i=v_i=t_i}$ and capacity $\lfloor \frac S2\rfloor$.

> [!NOTE]
>
> **Q1. Minimize the largest load on $\boldsymbol{m}$ identical machines.** *(MIT 6.046 Final Q8, CMU 15-451 Lecture 19)*
>
> **Jobs have positive lengths $\boldsymbol{t_1,\ldots,t_n}$ and cannot be split.**
>
> **(a) Give 2 lower bounds.**
>
> $$
> OPT\ge\underbrace{\frac1m\sum_{i=1}^n t_i}_{\text{average load}},
> \qquad
> OPT\ge\underbrace{\max_{1\le i\le n} t_i}_{\text{longest job}}.
> $$
>
> **(b) The larger of these bounds always equals $\boldsymbol{OPT}$.**
>
> ❌ Whole jobs may force a load above both bounds.
>
> 3 jobs of length 2 on 2 machines $\implies$ average 3, minimum makespan 4.
>
> **(c) Assign each job to a least-loaded machine. Prove factor 2.**
>
> ![The machine that finishes last had the least load just before it received its last job.](assets/job-last.svg)
>
> **${\boldsymbol{ALG\le2\,OPT}}$.** Let $j$ be the last job on a machine finishing last.
>
> Just before placing $j$, that machine had the **least** load $L$.
>
> $$
> \begin{aligned}
> &L\le\text{average then}\le\frac1m\sum_{i=1}^n t_i\le OPT\\
> &t_j\le\max_{1\le i\le n} t_i\le OPT\\
> \implies\ &ALG=L+t_j\le 2\,OPT.
> \end{aligned}
> $$
>
> **(d) Sharpen the bound by excluding $\boldsymbol{j}$ from the average.**
>
> Before assigning $j$, all $m$ loads are at least $L$. Their sum excludes $j$.
>
> $$
> \begin{aligned}
> &mL\le\sum_{i=1}^n t_i-t_j\le m\,OPT-t_j\\
> \implies\ &L\le OPT-\frac{t_j}m\\
> \implies\ &ALG=L+t_j\le OPT+(1-\frac1m)t_j\\
> \implies\ &ALG\le (2-\frac1m)OPT\quad(t_j\le OPT).
> \end{aligned}
> $$
>
> **(e) Assigning the longest jobs first to a least-loaded machine is optimal.**
>
> ❌ Sorting by length still lets greedy separate jobs that should go together.
>
> 2 machines, jobs $3,3,2,2,2$. Greedy separates the 3s and gets loads $7,5$.
>
> Grouping the 3s gives loads $6,6$. The average is 6 ${\implies OPT=6}$.
>
> **(f) Implement the assignment rule.**
>
> **Min-heap** of loads. Extract the minimum and reinsert it after adding $t_i$.
>
> - ${2\le m\le n}$. Build once, update $n$ times ${\implies O(m+n\log m)}$.
> - ${m=1}$ or ${m>n}$. The assignment is direct, $O(n)$.

## 6.4 Metric TSP and variants

### 6.4.1 Double-tree algorithm

==**Metric TSP**==. Find a cheapest tour in a complete undirected graph.

Nonnegative weights satisfy the ==**triangle inequality**==.

$$
w(a,c)\le w(a,b)+w(b,c).
$$

**(a) Preorder tour**

**2-approximation.** Let $T$ be an MST and $H$ the cost of the returned tour.

$$
H\le2w(T)\le2\,OPT.
$$

1. **MST.** Find an MST $T$ by Prim. Choose any root.
2. **Preorder.** Run DFS. List each vertex on its **first visit**.
3. **Tour.** Join consecutive vertices in that order and return to the root.

**Time.** Prim with an array takes $O(n^2)$. DFS on the tree takes $O(n)$.

**(b) Preorder tour cost ${\boldsymbol{H\le2w(T)}}$**

> 1. **Walk.** DFS uses every edge of $T$ once in each direction. Cost $2w(T)$.
> 2. **Keep.** Mark each vertex's first visit and the final return to the root.
> 3. **Shortcut.** Join consecutive marks. Completeness gives the direct edge.
>
>    Skipping 1 unmarked visit $b$ between $a,c$ cannot increase cost.
>
>    $$
>    w(a,c)\le w(a,b)+w(b,c).
>    $$
>
>    Repeat until only marks remain $\implies$ the preorder tour costs ${H\le2w(T)}$.

> [!IMPORTANT]
>
> **Example. Shortcut $\boldsymbol{h,b,a,d}$ to $\boldsymbol{h,d}$**
>
> ![The tree, its DFS walk with every return, and the shortcut tour in first-visit order.](assets/dfs-tour.svg)
>
> The earlier visits to $b$ and $a$ are kept. Skip both return visits.
>
> $$
> \begin{aligned}
> w(h,d)&\le w(h,b)+w(b,d)\\
>       &\le w(h,b)+w(b,a)+w(a,d).
> \end{aligned}
> $$

**(c) MST cost ${\boldsymbol{w(T)\le OPT}}$**

> 1. **Delete.** Remove an edge $e$ from an optimal tour.
>
>    The path visits all vertices once $\implies$ a spanning tree of cost ${OPT-w(e)}$.
> 2. **Compare.** The MST minimizes cost over all spanning trees. Also ${w(e)\ge0}$.
>
>    $$
>    w(T)\le OPT-w(e)\le OPT.
>    $$

❌ **Nonnegative costs alone** guarantee ${H\le2w(T)}$.

Deleting an edge still gives a spanning tree. A shortcut can increase cost.

> [!NOTE]
>
> **Q1. Manhattan distances. An optimal tour $\boldsymbol{ABDFECA}$ has cost 20.** *(Pre-lecture, metric TSP)*
>
> ${w(PQ)=|x_P-x_Q|+|y_P-y_Q|}$. Let $T$ be an MST.
>
> ![City coordinates on the left and the given tour on the right. The edge CA costs 4.](assets/grid-tour.svg)
>
> **(a) Delete $\boldsymbol{CA}$ from the optimum. What does this prove about the MST?**
>
> **${\boldsymbol{w(T)\le16}}$.**
>
> 1. **Delete.** Removing $CA$ of weight ${3+1=4}$ leaves the path $ABDFEC$.
>
>    It visits every city once $\implies$ a spanning tree of weight ${20-4=16}$.
> 2. **Compare.** $T$ minimizes weight over all spanning trees ${\implies w(T)\le16}$.
>
> **(b) Find the MST and its preorder tour from $\boldsymbol{A}$. Break ties alphabetically.**
>
> 1. **Kruskal.** No pair is at distance 1. Only $CD$ is at distance 2.
>
>    Distance 3 gives $AB,BD,CE,DF$. None closes a cycle.
>
>    $\implies$ 5 edges connect all 6 cities. ${w(T)=2+4\cdot3=14}$.
> 2. **Preorder.** At $D$, visit $C$ before $F$. At $C$, visit $E$. Return to $D$.
>
>    $\implies$ First visits $A,B,D,C,E,F$. Close at $A$.
>
> ![Full tree walk of cost 28. Skipping later visits gives ABDCEFA of cost 24.](assets/walk6.svg)
>
> **(c) Account for the saving from 28 to 24 on $\boldsymbol{ABDCEFA}$.**
>
> $$
> \begin{aligned}
> E,C,D,F\ \to\ E,F&\qquad 3+2+3-4=4,\\
> F,D,B,A\ \to\ F,A&\qquad 3+3+3-9=0.
> \end{aligned}
> $$
>
> ${\implies H=2w(T)-4=24}$.
>
> **(d) A different root can break the factor 2 guarantee.**
>
> ❌ Any root gives the same DFS walk cost $2w(T)$. Shortcuts cannot increase it.

### 6.4.2 Steiner tree

**Goal.** Connect terminals $V'$ at minimum cost. Nonterminals are optional.

**2-approximation in a complete metric graph.** Return the MST on $V'$ alone.

$$
MST(V')\le2\,OPT.
$$

> DFS from a terminal in an optimal Steiner tree costs ${2\,OPT}$.
>
> Keep first visits to **terminals** and the return. Metric shortcuts never add cost.
>
> Open this tour. Its path spans $V'$, so it costs at least $MST(V')$.

**Time.** Prim on the terminals takes $O(|V'|^2)$.

> [!NOTE]
>
> **Q1. Minimize the cost of connecting terminals $\boldsymbol{V'}$, ${\boldsymbol{|V'|\ge2}}$, in a complete metric graph.** *(DPV 9.6)*
>
> **Extra vertices are allowed. Analyze the MST on $\boldsymbol{V'}$ alone.**
>
> ![Each drawn tree edge has unit length. DFS visits A,x,B,x,y,C,y,D,y,x,A. Keeping only terminals and deleting the closing edge leaves a path of cost 7.](assets/steiner.svg)
>
> **(a) The MST on the terminals is always optimal.**
>
> ❌ Distances count tree edges on the path. Sharing $x,y$ saves 2.
>
> - **With $\boldsymbol{x,y}$.** The 5 tree edges cost 5.
> - **Terminals only.** $AB,CD$ cost 2 each. Each link between the pairs costs 3.
>
>   $\implies$ Kruskal takes both pairs and 1 link. ${MST(V')=2+2+3=7}$.
>
> **(b) Prove ${\boldsymbol{MST(V')\le2\,OPT}}$. Let $\boldsymbol{T^*}$ be an optimal Steiner tree.**
>
> 1. **Walk.** DFS from a terminal uses each edge of $T^*$ once in each direction.
>
>    $\implies$ The full walk costs ${2\,OPT}$.
> 2. **Keep.** Mark each terminal's first visit and the final return to the root.
>
>    In the figure keep $A,B,C,D,A$. Skip all visits to $x,y$.
> 3. **Shortcut.** Replace each segment between marks by 1 edge.
>
>    Completeness gives the edge. Apply the triangle inequality per skipped visit.
>
>    $$
>    \begin{aligned}
>    w(BC)&\le w(Bx)+w(xC)\\
>         &\le w(Bx)+w(xy)+w(yC).
>    \end{aligned}
>    $$
>
>    These segments partition the walk $\implies$ the tour $R$ costs ${w(R)\le2\,OPT}$.
> 4. **Delete.** Remove the closing edge of $R$.
>
>    Each terminal occurs exactly once $\implies$ a spanning path on $V'$.
> 5. **Compare.** The MST minimizes cost over all spanning trees on $V'$.
>
>    $$
>    \underbrace{MST(V')}_{\text{minimum}}
>    \le w(\text{path})\le w(R)\le2\,OPT.
>    $$
>
> **Time.** Prim on the terminals takes $O(|V'|^2)$. Only the proof uses $T^*$.

### 6.4.3 3 tours

**Goal.** Partition all cities into 3 nonempty tours of minimum total cost.

**2-approximation in a complete metric graph.** Let $H$ be the total tour cost.

1. **Forest.** Delete the 2 heaviest MST edges to get a minimum forest $F$ of 3 trees.
2. **Tours.** Take the preorder tour of each tree. A singleton costs 0.

$$
H\le2w(F)\le2\,OPT.
$$

> [!NOTE]
>
> **Q1. Minimize the total cost of 3 disjoint tours covering a metric graph.** *(Berkeley CS170 Fall 2019 Final Q19)*
>
> **A singleton costs 0. 2 vertices use a round trip.**
>
> **(a) Any 2 MST edge deletions give a minimum forest with 3 trees.**
>
> ❌ Deleting $e,f$ leaves weight ${w(T)-w(e)-w(f)}$.
>
> For fixed $T$, minimize this by deleting the **2 heaviest** edges.
>
> Let $h$ be their total weight and $F$ the resulting forest.
>
> **(b) Prove this forest $\boldsymbol{F}$ is minimum.**
>
> ![Left, join any 3 components by 2 edges of T. Right, deleting 1 edge from each nontrivial tour gives a forest.](assets/g131q-tt-a.svg)
>
> **Claim.** ${w(F)\le w(F')}$ for every spanning forest $F'$ with 3 components.
>
> 1. Contract the trees of $F'$ into 3 vertices. $T$ still connects them.
> 2. Choose 2 edges of $T$ connecting those vertices. Their sum is at most $h$.
> 3. Adding them to $F'$ gives a spanning tree. Since $T$ is minimum,
>
>    $$
>    \begin{aligned}
>    w(T)&\le w(F')+h\\
>    \implies w(F)=w(T)-h&\le w(F').
>    \end{aligned}
>    $$
>
> **(c) Use a minimum forest $\boldsymbol{F}$ of 3 trees to give a 2-approximation.**
>
> **Rule.** Run DFS on each tree of $F$. Close each first-visit order into a tour.
>
> **Feasibility.** The 3 trees partition the vertices. All shortcut edges exist.
>
> **Value.** Let $H$ be the sum of the 3 tour costs.
>
> $$
> H\le2w(F)\le2\,OPT.
> $$
>
> 1. **${\boldsymbol{H\le2w(F)}}$.** DFS uses each edge once in each direction.
>
>    Triangle inequality $\implies$ no shortcut raises the cost.
> 2. **${\boldsymbol{w(F)\le OPT}}$.** Delete 1 edge of each nonsingleton optimal tour.
>
>    Each open tour is a path. Keep every singleton as a tree.
>
>    $\implies$ A spanning forest with 3 trees of cost $\le OPT$. $F$ is minimum.
>
> **Time.** Prim with an array takes $O(n^2)$. Deletion and 3 DFS runs take $O(n)$.

### 6.4.4 Christofides' algorithm

**Metric TSP.** A **$\boldsymbol{\frac32}$-approximation** uses

- an MST $T$,
- a minimum-weight perfect matching $M$ on the odd-degree vertices of $T$.

**Tour cost $\boldsymbol{H}$.** Shortcut an Euler tour of ${T+M}$. Keep duplicate edges in ${T+M}$.

$$
H\le \underbrace{w(T)}_{\le OPT}
   + \underbrace{w(M)}_{\le OPT/2}
   \le \tfrac32 OPT.
$$

> [!NOTE]
>
> **Q1. For metric TSP, analyze Christofides' algorithm.** *(Lec 13.1, Christofides)*
>
> **(a) Construct the tour and justify the Euler step.**
>
> 1. **MST.** Find an MST $T$. Let $O$ be its odd-degree vertices.
>
>    ${\sum_{v\in V}\deg_T(v)=2(n-1)}$ is even ${\implies |O|}$ is even.
> 2. **Matching.** Add a minimum-weight perfect matching $M$ on $O$.
>
>    Odd degrees rise by 1. The graph stays connected. All degrees are even.
> 3. **Tour.** Shortcut an Euler tour. Keep first visits and the closing return.
>
> **(b) Bound the matching cost.**
>
> ![Shortcuts leave the odd-degree vertices in cyclic order. Edges of each color form a perfect matching on those vertices.](assets/odd-match.svg)
>
> **${\boldsymbol{w(M)\le \frac{OPT}2}}$.**
>
> 1. Keep the vertices of $O$ in their order in an optimal tour.
>
>    Shortcut between consecutive kept vertices, including the return.
>
>    Triangle inequality $\implies$ cost at most $OPT$. For ${|O|=2}$ use a round trip.
> 2. Alternate 2 colors around the resulting cycle.
>
>    $|O|$ even $\implies$ each vertex sees 1 edge of each color.
>
>    $\implies$ The 2 colors give perfect matchings $M_1,M_2$.
>
>    $M$ minimizes matching weight, so
>
>    $$
>    2w(M)\le w(M_1)+w(M_2)\le OPT.
>    $$
>
> **(c) Bound the tour cost $\boldsymbol{H}$ using the MST $\boldsymbol{T}$ and matching $\boldsymbol{M}$.**
>
> **${\boldsymbol{H\le\frac32OPT}}$.**
>
> 1. **${\boldsymbol{H\le w(T)+w(M)}}$.** The Euler tour uses every edge of $T$ and $M$ once.
>
>    Triangle inequality $\implies$ each shortcut preserves or reduces its cost.
> 2. **${\boldsymbol{w(T)\le OPT}}$.** Delete 1 edge of an optimal tour.
>
>    The remaining path is a spanning tree ${\implies w(T)\le OPT}$ by minimality.
>
> $$
> H\le w(T)+w(M)\le OPT+\frac12 OPT=\frac32 OPT.
> $$

## 6.5 Approximation schemes

### 6.5.1 PTAS and FPTAS

**(a) PTAS and FPTAS definitions**

An ==**approximation scheme**== accepts ${0<\varepsilon<1}$. Its output satisfies

$$
\begin{aligned}
ALG&\le(1+\varepsilon)OPT &&\text{minimize},\\
ALG&\ge(1-\varepsilon)OPT &&\text{maximize}.
\end{aligned}
$$

| Scheme | Polynomial in | Example time |
|---|---|---|
| ==**PTAS**== | Input length $N$ for each **fixed** $\varepsilon$ | $N^{1/\varepsilon}$ |
| ==**FPTAS**== | Both $N$ and $\frac1{\varepsilon}$ | $\frac{N^2}{\varepsilon}$ |

✅ FPTAS $\implies$ PTAS. ❌ PTAS $\implies$ FPTAS.

${\varepsilon=\frac1N\implies N^{1/\varepsilon}=N^N}$, superpolynomial even though ${\frac1\varepsilon=N}$.

**(b) Converting maximization factors**

**Target.** ${ALG\ge \frac{OPT}{1+\delta}}$ for ${\delta>0}$. Set ${\varepsilon=\frac{\delta}{1+\delta}}$.

> $$
> 1-\varepsilon=\frac1{1+\delta}
> \iff\varepsilon=1-\frac1{1+\delta}=\frac{\delta}{1+\delta}.
> $$

### 6.5.2 Exactness and hardness

**(a) Exactness for integer objectives**

**Integer objective values.** Input length $N$. Polynomial bound ${0\le OPT\le p(N)}$.

**FPTAS ${\boldsymbol{\implies}}$ exact polynomial-time algorithm.**

> *Proof.* Take ${p(N)\ge1}$ and choose ${\varepsilon=\frac1{p(N)+1}}$.
>
> $$
> \begin{aligned}
> &|ALG-OPT|\le\varepsilon\,OPT\le\frac{p(N)}{p(N)+1}<1\\
> \implies\ &ALG=OPT\quad\text{by integrality}.
> \end{aligned}
> $$
>
> ${\frac1\varepsilon=p(N)+1}$ is polynomial in ${N\implies}$ the FPTAS runs in polynomial time.

**(b) Strong NP-hardness**

==**Strongly NP-hard**==. Still NP-hard with polynomially bounded numbers.

If these instances have **integer costs** and ${0\le OPT\le p(N)}$ for a polynomial ${p\ge1}$,

$$
\mathbf P\ne\mathbf{NP}\implies\text{no FPTAS}.
$$

> Otherwise ${\varepsilon=1/(p(N)+1)}$ would give an exact polynomial-time solver.

> [!NOTE]
>
> **Q1. Minimize nonnegative integer costs. Input length $\boldsymbol{N}$, ${\boldsymbol{ALG\le(1+\varepsilon)OPT}}$.** *(Lec 13.1, Berkeley CS170 · (b–c) integer-cost variants)*
>
> Assume ${\mathbf P\ne\mathbf{NP}}$.
>
> **(a) Running time $\boldsymbol{N^{1/\varepsilon}}$ gives both a PTAS and an FPTAS.**
>
> ❌ PTAS only. An FPTAS requires polynomial time in both $N$ and $\frac1{\varepsilon}$.
>
> ${\varepsilon=\frac1N\implies N^{1/\varepsilon}=N^N}$.
>
> For (b) and (c), let ${p(N)\ge1}$ be a known polynomial.
>
> **(b) For ${\boldsymbol{OPT\le p(N)}}$, can an FPTAS solve exactly in polynomial time?**
>
> ✅ Choose ${\varepsilon=\frac{1}{p(N)+1}}$. Then $\frac1{\varepsilon}$ is polynomial.
>
> $$
> OPT\le ALG\le OPT+\frac{OPT}{p(N)+1}<OPT+1.
> $$
>
> Integral costs ${\implies ALG=OPT}$.
>
> Assume ${OPT\le p(N)}$ on instances with polynomially bounded numbers.
>
> **(c) Can a strongly NP-hard problem with this bound admit an FPTAS?**
>
> ❌ The problem stays NP-hard on these inputs. An FPTAS would solve it exactly.
>
> **0/1 knapsack.** Maximize integer value. ${ALG\ge(1-\varepsilon)OPT}$.
>
> **(d) A small enough $\boldsymbol{\varepsilon}$ makes 0/1 knapsack exact in polynomial time.**
>
> ❌ ${\varepsilon\,OPT<1}$ forces exactness by integrality.
>
> It also requires ${\frac1\varepsilon>OPT}$, which can be exponential in the input length.
>
> If ${v_i\le p(n)}$, exact DP already costs ${O(n\sum_{i=1}^n v_i)=O(n^2p(n))}$.

### 6.5.3 Knapsack FPTAS

**Goal.** 0/1 knapsack, ${0<\varepsilon<1}$. Scale the positive integer values. Keep all sizes.

Discard items with ${s_i>S}$. Let $n$ count the remaining items.

If ${n=0}$, return $\varnothing$. Otherwise let $v_{\max}$ be the largest remaining value.

$$
ALG\ge(1-\varepsilon)OPT\qquad T=O(\frac{n^3}{\varepsilon}).
$$

**(a) Choosing the scale**

**Scale values to shrink the DP.** Replace ${1+\sum_i v_i}$ columns by ${1+\sum_i\hat v_i}$.

$$
\hat v_i=\left\lfloor\frac{v_i}{K}\right\rfloor,\qquad K=\frac{\varepsilon v_{\max}}n.
$$

> 1. **Loss per item.** ${K\hat v_i\le v_i<K(\hat v_i+1)}$.
>
>    ${\implies 0\le v_i-K\hat v_i<K}$.
> 2. **Loss per subset.** At most $n$ items $\implies$ total loss at most $nK$.
> 3. **Target.** Require ${nK\le\varepsilon\,OPT}$. The best single item fits.
>
>    $$
>    v_{\max}\le OPT
>    \implies nK\le\varepsilon v_{\max}\ \text{suffices}.
>    $$
>
>    Choose the largest such $K$ for the fewest columns.
>
>    $$
>    nK=\varepsilon v_{\max}\iff K=\frac{\varepsilon v_{\max}}n.
>    $$

**(b) Value DP on the scaled items**

1. **State.** $M[i,v]$ = minimum size from items $1,\ldots,i$ for scaled value **at least $\boldsymbol{v}$.**

   ${M[i,v]=0}$ for ${v\le0}$. ${M[0,v]=\infty}$ for ${v>0}$.
2. **Recurrence.** Skip $i$ or take it once. Taking it reduces the target by $\hat v_i$.

   $$
   M[i,v]=\min\begin{cases}
   M[i-1,v]&\text{skip},\\
   M[i-1,v-\hat v_i]+s_i&\text{take}.
   \end{cases}
   $$
3. **Order.** Fill rows ${i=1,\ldots,n}$. **Answer.** ${\hat V=\max\{v:M[n,v]\le S\}}$.
4. **Time.** $n$ rows to fill, ${1+\sum_{i=1}^n\hat v_i}$ columns, $O(1)$ per cell.

   $$
   \begin{aligned}
   \hat v_i&\le \frac{v_{\max}}K=\frac{n}{\varepsilon}\\
   \implies\sum_{i=1}^n\hat v_i&\le \frac{n^2}{\varepsilon}\\
   \implies T&=O(\frac{n^3}{\varepsilon}).
   \end{aligned}
   $$

**(c) Traceback**

Start at $(n,\hat V)$. Move up 1 row per step.

$$
\begin{cases}
M[i,v]=M[i-1,v]&\text{skip }i,\\
M[i,v]<M[i-1,v]&\text{take }i,\ v\gets\max(0,v-\hat v_i).
\end{cases}
$$

Return the selected items $\hat I$. Report their **original** total value $ALG$.

**(d) Approximation guarantee**

**${\boldsymbol{ALG\ge(1-\varepsilon)OPT}}$** for ${K=\frac{\varepsilon v_{\max}}n}$.

> **Feasibility.** Sizes and capacity stay fixed. Exactly the same subsets fit.
>
> **Value.** $I^*$ maximizes the original total. $\hat I$ maximizes the scaled total.
>
> $$
> \begin{aligned}
> ALG&=\sum_{i\in\hat I}v_i\\
> &\ge K\sum_{i\in\hat I}\hat v_i &&v_i\ge K\hat v_i\\
> &\ge K\sum_{i\in I^*}\hat v_i &&\hat I\text{ optimal for }\hat v\\
> &\ge OPT-nK &&\text{loss on }I^*\le nK\\
> &\ge(1-\varepsilon)OPT &&nK\le\varepsilon\,OPT.
> \end{aligned}
> $$

> [!NOTE]
>
> **Q1. 0/1 knapsack with $\boldsymbol{n}$ items, positive integer sizes and values.** *(Pre-lecture, knapsack scaling)*
>
> **The value DP has ${\boldsymbol{1+\sum_{i=1}^n v_i}}$ columns.**
>
> **(a) Multiply every value by 10. How does the table change?**
>
> **${\boldsymbol{10\times}}$ as many positive targets** for only $n$ extra decimal digits.
>
> ${\implies \Theta(n\sum_{i=1}^n v_i)}$ is pseudo-polynomial.
>
> **(b) It is safe to round down sizes and capacity as well as values.**
>
> ❌ The **feasible subsets** may change. Divide by 2 and round down.
>
> $$
> \underbrace{3+3>4}_{\text{infeasible}}\qquad
> \underbrace{1+1\le2}_{\text{rounded sizes fit}}.
> $$
>
> **(c) Rounding only the values always preserves the optimal set.**
>
> ❌ Feasibility is unchanged. Different subsets can lose different values.
>
> ${S=8}$. Items ${(s_i,v_i)=(6,100),(4,56),(4,49),(3,40)}$.
>
> Item 1 fits only alone. The best pair is 2 and 3.
>
> $$
> \begin{aligned}
> \varepsilon=\frac12&\implies K=\frac{\varepsilon v_{\max}}n=12.5\\
> &\implies \hat v=(8,4,3,3).
> \end{aligned}
> $$
>
> - **Scaled.** ${8>4+3\implies}$ take item 1.
> - **Original.** ${100<56+49\implies}$ items 2 and 3 are better.
>
> **(d) Decreasing $\boldsymbol{\varepsilon}$ shrinks the table.**
>
> ❌ Smaller $\varepsilon$ gives smaller $K$. No scaled value $\lfloor v_i/K\rfloor$ decreases.
>
> For the same items, ${\varepsilon=0.1}$ gives ${K=2.5}$ and ${\hat v=(40,22,19,16)}$.
>
> Positive targets grow from 18 to 97. Items 2 and 3 now win, ${22+19>40}$.

> [!NOTE]
>
> **Q2. 2 identical machines, $\boldsymbol{n}$ positive integer jobs totaling $\boldsymbol{S}$.** *(2-machine variant combining MIT 6.046 load balancing and Lec 13.1 knapsack)*
>
> **Minimize the larger load.**
>
> **(a) An exact polynomial algorithm would decide Partition.**
>
> ✅ A perfect split exists ${\iff OPT=\frac S2}$.
>
> **(b) Obtain a ${\boldsymbol{(1+\varepsilon)}}$-approximation using the knapsack FPTAS.**
>
> **Goal.** For the smaller load ${x\le \frac S2}$, minimize ${S-x\iff}$ maximize $x$.
>
> 1. Use job lengths as both sizes and values. Set capacity $\lfloor \frac S2\rfloor$.
> 2. Run the FPTAS. Put selected jobs on machine 1, the rest on machine 2.
>
> **Feasibility.** Each job goes to 1 machine. Capacity gives ${x\le S-x}$.
>
> **Value.** Let $x^*$ maximize the smaller load. Then ${x^*\le S-x^*=OPT}$.
>
> $$
> \begin{aligned}
> &x\ge(1-\varepsilon)x^*\quad\text{by the FPTAS}\\
> \implies\ &x^*-x\le\varepsilon x^*\le\varepsilon\,OPT\\
> \implies\ &ALG= S-x=OPT+(x^*-x)\\
> \implies\ &ALG\le(1+\varepsilon)OPT.
> \end{aligned}
> $$
>
> **Time.** $O(\frac{n^3}{\varepsilon})$ for knapsack and $O(n)$ for assignment.

## 6.6 Inapproximability

**(a) Exact reductions versus approximation**

❌ ${X\le_p Y\implies}$ an approximation ratio for $Y$ transfers to $X$.

The reduction preserves YES and NO. It need not preserve ratios of objective values.

| Problem | Polynomial guarantee if **${\boldsymbol{\mathbf P\ne\mathbf{NP}}}$** |
|---|---|
| Knapsack | FPTAS |
| Vertex cover, bin packing, metric TSP | Constant factor |
| Greedy set cover on $n$ elements | ${1+\ln n}$, no constant guarantee |
| General TSP | No constant factor |

**(b) General TSP**

**${\boldsymbol{\mathbf P\ne\mathbf{NP}\implies}}$ no polynomial-time constant-factor approximation.**

For factor ${a\ge1}$, give original edges cost 1 and nonedges cost ${1+2an}$.

> A polynomial-time approximation would decide Hamiltonian cycle.
>
> - **YES.** ${OPT=n\implies ALG\le an}$.
> - **NO.** Every tour uses a nonedge ${\implies ALG\ge OPT\ge n+2an>an}$.

**(c) Metric TSP**

**NP-hard even with costs 1 and 2.** Complete $G$. Charge 1 for edges, 2 for nonedges.

- Every detour costs at least 2 $\implies$ triangle inequality.
- ${OPT=n\iff G}$ has a Hamiltonian cycle.

❌ NP-hardness rules out a factor of 2. Metric TSP has a 2-approximation.

> [!NOTE]
>
> **Q1. Given $\boldsymbol{G}$ on ${\boldsymbol{n\ge3}}$ vertices, form a complete weighted graph.** *(Lec 13.1, MIT 6.046 Spring 2011 Practice Final Q1c–d, adapted)*
>
> Give each original edge cost 1 and each new edge cost ${1+C}$.
>
> ![With C equal to 1, the direct edge ties the detour. With a large penalty it costs more.](assets/metric-gap.svg)
>
> **(a) ${\boldsymbol{C=1}}$ proves metric TSP is NP-hard.**
>
> ✅ Maximum cost ${2\le}$ cost of any 2-edge detour $\implies$ metric.
>
> ${OPT=n\iff G}$ has a Hamiltonian cycle.
>
> **(b) Decide Hamiltonian cycle with a polynomial-time factor-$\boldsymbol{a}$ TSP solver.**
>
> **Return YES ${\boldsymbol{\iff ALG\le an}}$.** Round the constant ${a\ge1}$ up to an integer.
>
> 1. **Construction.** Set ${C=2an}$. Call the solver and let $ALG$ be its tour cost.
> 2. **Correctness.** $G$ has a Hamiltonian cycle ${\iff ALG\le an}$.
>
>    - ${(\Rightarrow)}$ An all-edge tour costs ${n\implies ALG\le a\,OPT=an}$.
>    - ${(\Leftarrow)}$ Without a Hamiltonian cycle, every tour uses a nonedge.
>
>      ${\implies ALG\ge OPT\ge n+C>an}$.
> 3. **Time.** $O(n^2)$ costs of $O(\log n)$ bits each, then 1 polynomial call.
>
> **(c) Even ${\boldsymbol{a=2^n}}$ is ruled out if ${\boldsymbol{\mathbf P\ne\mathbf{NP}}}$.**
>
> ✅ Even $2an$ has only $O(n)$ bits for ${a=2^n}$. The reduction is polynomial.
>
> **(d) The proof also rules out factor 2 for metric TSP.**
>
> ❌ A missing edge can cost ${1+C>2}$ while a 2-edge detour costs 2.
>
> **(e) Ordinary decision reductions preserve approximation factors.**
>
> ❌ Decision TSP $\le_p$ vertex cover only gives a reduction for **exact** answers.
>
> A factor 2 for general TSP would imply ${\mathbf P=\mathbf{NP}}$.
