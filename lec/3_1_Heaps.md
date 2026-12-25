# Lec 3.1: Heaps

## Exam Facts

- **Priority queue** (ADT): fast access to the **largest key**:
  - **operations**: 1) `insert(S, x)`, 2) `max(S)`, 3) `extract_max(S)`, 4) `increase_key(S, x, k′)`
  - the min version: `min`, `extract_min`, `decrease_key`
  - **implementations**:

| Structure | `insert` | `max` | `extract_max` | `increase_key` |
|---|---|---|---|---|
| linear (unsorted) array | $O(1)$ | $\Theta(n)$ | $\Theta(n)$ | $O(1)$ |
| sorted array | $\Theta(n)$ | $O(1)$ | $O(1)$ | $\Theta(n)$ |
| **binary max-heap** | $O(\log n)$ | $O(1)$ | $O(\log n)$ | $O(\log n)$ |

- **Heap**: an **array** $a[1..n]$ as a **nearly complete binary tree**, with no pointers:

  $$
  \begin{gathered}
  \operatorname{parent}(i) = \Big\lfloor \frac{i}{2} \Big\rfloor, \qquad \operatorname{left}(i) = 2i, \qquad \operatorname{right}(i) = 2i + 1\\
  2^h \le n \le 2^{h+1} - 1 \;\Rightarrow\; h = \lfloor \log n \rfloor
  \end{gathered}
  $$

  - 0-based (course code): $\lfloor \frac{i - 1}{2} \rfloor$, $2i + 1$, $2i + 2$
  - leaves $\lfloor \frac{n}{2} \rfloor + 1, \dots, n$: $\lceil \frac{n}{2} \rceil$ of them
  - "node $i$" = index $i$, unless a question names nodes by key
- **Max-heap property** $a[\operatorname{parent}(i)] \ge a[i]$ (ties allowed) → the max at the root:
  - only a **partial order**:
    - the min of a max-heap: $\Theta(n)$, any leaf may hold it
    - a search: $\Theta(n)$ in the worst case
    - sorted output: $\Theta(n\log n)$
  - an ascending array is a min-heap, a descending one a max-heap, but a heap's array need not be sorted
- **Heap operations**:

| Operation | How | Cost |
|---|---|---|
| `max_heapify(a, i, n)`, **sift down** | both subtrees are heaps: swap with the **larger** child, repeat | $O(\log n)$ |
| `build_max_heap(a)` | `max_heapify` for $i = \lfloor \frac{n}{2} \rfloor, \dots, 1$ | $\Theta(n)$: $\sum_{h=0}^{\lfloor \log n \rfloor} \frac{n}{2^{h+1}}\,O(h) = O(n)$ |
| `heap_increase_key`, **sift up** | swap with the parent while it is **strictly** smaller | $O(\log n)$ |
| `max_heap_insert` | append $-\infty$, then sift up | $O(\log n)$ |
| `heap_extract_max` | output the element at $a[1]$, last element → root, then sift down | $O(\log n)$ |
| add $m$ keys, or merge two heaps | append all, then `build_max_heap` | $\Theta(n + m)$ |
| **heapsort** | `build_max_heap`<br>then $n - 1$ rounds: $a[1] \leftrightarrow a[n]$, $n \leftarrow n - 1$, `max_heapify(a, 1, n)` | $\Theta(n\log n)$ worst and best (distinct keys)<br>in place<br>**not stable**: $2_a, 1, 2_b \to 1, 2_b, 2_a$ |

- **Candidate heap**: in a min-heap the $j$-th smallest key is the root or a **child of one of the $\boldsymbol{j - 1}$ smaller keys**

  → keep those children in a small heap:

  - the $k$-th min in **$\boldsymbol{O(k\log k)}$**
  - the $\ell$ largest of $m$ max-heaps in **$\boldsymbol{O(m + \ell\log\ell)}$**

- The 42nd smallest in $O(1)$: a **max-heap of the 42 smallest + a min-heap of the rest**.

| Question | Method |
|---|---|
| array or heap for a priority queue | linear array: `insert` $O(1)$, `max` $\Theta(n)$<br>sorted array: the reverse<br>heap: all $O(\log n)$, `max` $O(1)$ |
| draw a heap, or read one as an array | slot $i$ = node $i$, level by level: children $2i$, $2i + 1$ |
| "node $k$" in a question | index $k$, unless the question says node = key |
| # elements vs height or depth | $2^h \le n \le 2^{h+1} - 1$ → $h = \lfloor \log n \rfloor$<br>at least $2^d$ elements with depth $d$ |
| min of a max-heap, or a search | any of the $\lceil \frac n2 \rceil$ leaves may hold the min<br>a target below every key checks all<br>$\Theta(n)$ |
| is this array a max-heap? | $a[\lfloor \frac i2 \rfloor] \ge a[i]$ for $2 \le i \le n$<br>each internal node $1..\lfloor \frac n2 \rfloor$ vs its children: $O(n)$ |
| trace `max_heapify(i)` | swap with the **larger** child while smaller, one row per swap<br>$O(\log n)$, one path down |
| trace `build_max_heap` | `max_heapify` for $i = \lfloor \frac n2 \rfloor, \dots, 1$, one row per call<br>$\Theta(n)$ in all |
| recursive build $\text{BMH}'$ | $T(n) = 2T(\frac n2) + O(\log n) = \Theta(n)$, master theorem case 1 |
| insert $m$ keys, or merge two heaps | append all, then `build_max_heap`: $\Theta(n + m)$ |
| trace `increase_key` or `insert` | swap up while $a[\operatorname{parent}(i)] < a[i]$, strictly: an equal parent stops it<br>$O(\log n)$ |
| trace `extract_max` | output $a[1]$, $a[1] \leftarrow a[n]$, $n \leftarrow n - 1$, then `max_heapify(1)`<br>$O(\log n)$ |
| trace a heapsort round | $a[1] \leftrightarrow a[n]$, $n \leftarrow n - 1$, then `max_heapify(1)`<br>$O(\log n)$ per round, $\Theta(n\log n)$ in all |
| heapsort: cost, space, stability | $\Theta(n\log n)$ best (distinct keys) and worst<br>in place<br>not stable |
| $k$-th min of a min-heap | candidate heap: pop the min, push its children<br>$\lvert C \rvert \le k + 1$ → $O(k\log k)$ |
| $\ell$ largest of $m$ max-heaps | candidate heap on $\mathcal{H}$ + the local heaps<br>$\le 4$ pushes per pop → $O(m + \ell\log\ell)$ |
| keep the $k$-th smallest at hand | max-heap of the $k$ smallest + min-heap of the rest<br>$O(1)$ query, $O(\log N)$ updates |

## 1. Priority Queues

- ==**Priority queue**==, an ADT (defined by its operations):
  - maintains a set $S$ of keyed elements
  - gives fast access to the element with the **highest priority** (largest key), **without re-scanning everything**
  - its operations:

| Operation | Effect |
|---|---|
| `insert(S, x)` | add element $x$ to $S$ |
| `max(S)` | return the element of largest key (no removal) |
| `extract_max(S)` | return **and remove** the element of largest key |
| `increase_key(S, x, k′)` | raise $x$'s key to $k'$ ($k' \ge$ current key) |

- ==**Min-priority queue**==: the **lowest** key has the highest priority: `min(S)`, `extract_min(S)`, `decrease_key(S, x, k′)`.
- An element = a **key** + satellite data, e.g. a student keyed by height:
  - operations compare keys only, so examples show just the key
  - **the output of `extract_max` is the element with the largest key**, not just the key
- Each array is slow where the other is fast:
  - **linear (unsorted)**:
    - `insert` $O(1)$ (append) and `increase_key` $O(1)$ at a known slot
    - `max` and `extract_max` **$\boldsymbol{\Theta(n)}$**: any entry may be the max
  - **sorted**:
    - `max` $O(1)$ (the last slot) and `extract_max` $O(1)$ (drop it)
    - `insert` and `increase_key` **$\boldsymbol{\Theta(n)}$**: binary search finds the slot in $O(\log n)$, but every later element shifts

> [!NOTE]
>
> **Q. What data structure supports *all four* in $\boldsymbol{O(\log n)}$?** *(slide question)*
>
> The **binary max-heap**:
>
> - `max`: read the root, **$\boldsymbol{O(1)}$**
> - `insert`, `extract_max`, `increase_key`: one root-to-leaf walk each, **$\boldsymbol{O(\log n)}$**, since the height is $\lfloor \log n \rfloor$

## 2. The Heap Data Structure

### 2.1 Array and Tree Views

- ==**Heap**==: an **array**, visualized as a ==**nearly complete binary tree**== (also called complete):
  - all levels full except possibly the lowest, which fills from the left

    → **no gaps**: slots $1, 2, \dots, n$ hold the nodes level by level, left to right

- **Navigate on the tree, but move on the array** → full tree information, **no pointers**:
  - a node's parent and children are found by index arithmetic
  - every move is a swap of two array slots
- ==**Max-heap property**==: **key of a node $\boldsymbol{\ge}$ keys of its children** (ties allowed):

  $$
  a[\operatorname{parent}(i)] \ge a[i], \qquad 2 \le i \le n
  $$

- By transitivity, a node is $\ge$ all its descendants → **the root $\boldsymbol{a[1]}$ holds a maximum**.
- ==**Min-heap property**==: $a[\operatorname{parent}(i)] \le a[i]$ → the root holds a minimum.

```text
keys a[i]                            indices i
                14                                   1               depth 0
        ┌───────┴───────┐                    ┌───────┴───────┐
        9               10                   2               3       depth 1
    ┌───┴───┐       ┌───┴───┐            ┌───┴───┐       ┌───┴───┐
    7       8       2       4            4       5       6       7   depth 2
  ┌─┴─┐   ┌─┘                          ┌─┴─┐   ┌─┘
  1   3   5                            8   9   10                    depth 3

i:   1   2   3   4   5   6   7   8   9  10  11  12  13  14
a:  14   9  10   7   8   2   4   1   3   5   ·   ·   ·   ·
    └────────── heap-size = 10 ──────────┘   └─ unused ──┘
```

One heap, two views: node $i$ of the tree is slot $i$ of the array, and the array may be longer than the heap.

### 2.2 Index Arithmetic

$$
\operatorname{parent}(i) = \left\lfloor \frac{i}{2} \right\rfloor, \qquad \operatorname{left}(i) = 2i, \qquad \operatorname{right}(i) = 2i + 1
$$

```python
def parent(i): return i // 2
def left(i):   return 2 * i
def right(i):  return 2 * i + 1
```

- Why:
  - level $d$ fills slots $2^d, \dots, 2^{d+1} - 1$
  - node $i = 2^d + p$ has $p$ nodes before it on its level

  $$
  \begin{aligned}
  \operatorname{left}(i) &= 2^{d+1} + 2p && (2 \text{ children per node before } i)\\
  &= 2i\\
  \operatorname{right}(i) &= 2i + 1
  \end{aligned}
  $$

- ==**Leaves**==: $\lfloor \frac{n}{2} \rfloor + 1, \dots, n$, since their left child $2i > n$.
  - internal nodes: $1, \dots, \lfloor \frac{n}{2} \rfloor$
  - $\lceil \frac{n}{2} \rceil$ leaves
- **0-based** arrays (course code `min_heap.py`, Python's `heapq`, the 2024 C++ traces):
  - $\operatorname{parent}(i) = \lfloor \frac{i - 1}{2} \rfloor$, children $2i + 1$, $2i + 2$
  - internal nodes $0, \dots, \lfloor \frac{n}{2} \rfloor - 1$
- "Node $i$" = the node at **index** $i$, unless a question says otherwise.

### 2.3 Height

- ==**Depth**== of a node: # edges from the root.
- ==**Height**== of a node: # edges on the longest downward path to a leaf (a leaf: 0).
  - the heap's height = the root's height = the largest depth
- **Height of a heap on $\boldsymbol{n}$ nodes: $\boldsymbol{h = \lfloor \log n \rfloor = \Theta(\log n)}$**:

  $$
  \begin{aligned}
  n =\ & (1 + 2 + \dots + 2^{h-1}) + (1 \text{ to } 2^h) && (\text{levels } 0, \dots, h - 1 \text{ full, then level } h)\\
  =\ & (2^h - 1) + (1 \text{ to } 2^h)\\
  \implies\ & 2^h \le n \le 2^{h+1} - 1\\
  \implies\ & h = \lfloor \log n \rfloor
  \end{aligned}
  $$

- Depth of **any** node $\le \lfloor \log n \rfloor$ → **any operation that walks a single root-to-leaf path costs $\boldsymbol{O(\log n)}$**.

> [!NOTE]
>
> **Q. With 7 elements, how many levels does the tree need? With 15? And in general, with exactly $\boldsymbol{2^h - 1}$ elements (for some whole number $\boldsymbol{h}$)?** *(pre-lecture)*
>
> **3, 4 and $\boldsymbol{h}$ levels**: $1 + 2 + \dots + 2^{h-1} = 2^h - 1$ nodes fill $h$ levels exactly.
>
> - $N$ elements: $\approx \log_2 N$ levels, a height of $h - 1$ edges

### 2.4 The heap-size Variable

- ==**heap-size**==: # array slots in the heap
  - the heap is the **prefix** $a[1..\text{heap-size}]$ → it shrinks and grows without resizing the array
  - heapsort keeps its sorted part behind it
- In the code below, `a[0]` is unused and `n` = heap-size.
  - `max_heap_insert` and `heap_extract_max` grow and shrink the list itself: heap-size = `len(a) - 1`

### 2.5 Partial Order

- Heap order is a ==**partial order**==: a node is ordered only against its **ancestors and descendants**.
  - never against siblings or cousins
- It is **just enough to find the max fast**:
  1. **`max`**: $a[1]$, **$\boldsymbol{O(1)}$**
  2. **min of a max-heap**: **$\boldsymbol{\Theta(n)}$**, every one of the $\lceil \frac{n}{2} \rceil$ **leaves** must be checked:
     - a node with a child is $\ge$ that child → a minimum sits at a leaf
     - lowering a leaf's key never breaks the property → **any** leaf can hold it
  3. **search, predecessor, successor**: **$\boldsymbol{\Theta(n)}$** in the worst case:
     - a subtree can be skipped only if its root is below the target
     - a target below every key checks all $n$
     - course code: `heap_find`, `heap_successor` scan the whole array
  4. **all keys in sorted order**: $n$ calls of `extract_max` = **$\boldsymbol{\Theta(n \log n)}$**
     - no faster: building the heap is $O(n)$, so a faster output would sort by comparisons in $o(n \log n)$

> A binary search tree also orders siblings, left subtree $\le$ node $\le$ right subtree:
>
> - search, predecessor, successor follow one path
> - in-order output takes $\Theta(n)$

> [!NOTE]
>
> **Q. Sorted and heap-ordered: is an ascending array a valid max-heap? A valid min-heap? Is a min-heap's array always sorted?** *(pre-lecture)*
>
> - $[8, 12, 20, 30, 40, 45]$ as a max-heap ❌: the root 8 is smaller than its children 12, 20
> - ascending → **min-heap** ✅: the children $a[2i], a[2i + 1]$ come after $a[i]$
>   - likewise, descending → max-heap
> - a min-heap need not be sorted ❌: $[8, 12, 20, 40, 45, 30]$ is a min-heap, as a node is compared only with its own children

## 3. Heap Operations

### 3.1 Two Primitives: Sift Down, Sift Up

- **Key idea**: every operation walks **one root-to-leaf path**, by one of two primitives:

| Primitive | Code, other name | Moves | Used by |
|---|---|---|---|
| ==**sift down**== | `max_heapify`, "trickle down" | a key too **small** for its slot, down | `build_max_heap`, `heap_extract_max`, `heapsort` |
| ==**sift up**== | the loop of `heap_increase_key`, "bubble up" | a key too **large** for its slot, up | `heap_increase_key`, `max_heap_insert` |

> The deck's key idea, "all five heap operations reduce to one primitive: `max_heapify`", is wrong:
>
> - `insert` and `increase_key` sift up and never call `max_heapify`

### 3.2 `max_heapify`: Sift Down

- **Assume**: the subtrees rooted at $\operatorname{left}(i)$ and $\operatorname{right}(i)$ are already max-heaps.
- **But**: $a[i]$ may violate the property: it may be smaller than a child.
- **Fix**: "trickle" $a[i]$ down the tree until the property is restored.

```python
def max_heapify(a, i, n):                # sift down a[i]; heap = a[1..n], a[0] unused
    l, r, largest = left(i), right(i), i
    if l <= n and a[l] > a[largest]: largest = l
    if r <= n and a[r] > a[largest]: largest = r
    if largest != i:                     # a[i] < a child: swap with the larger child
        a[i], a[largest] = a[largest], a[i]
        max_heapify(a, largest, n)       # recurse into the subtree a[i] moved to
```

- **Cost**: one $O(1)$ step per level → **$\boldsymbol{O(\textbf{height of } i) = O(\log n)}$**.

> [!NOTE]
>
> **Q. Why swap with the largest child, not either one arbitrarily?** *(slide question)*
>
> - The child that moves up becomes the parent of the **other** child.
>
> **Larger child**
>
> $$
> \begin{aligned}
> \text{new parent} \ge\ & \text{both children}\\
> \implies\ & \text{only the subtree that received } a[i] \text{ can still violate}\\
> \implies\ & \text{the violation moves } \textbf{down} \text{ one level, to a leaf at the latest}
> \end{aligned}
> $$
>
> **Smaller child**
>
> $$
> \begin{aligned}
> \text{new parent may be} <\ & \text{the other child}\\
> \implies\ & \text{the violation moves } \textbf{sideways} \text{ instead of down}\\
> \implies\ & \text{the subtree might never become a valid heap}
> \end{aligned}
> $$
>
> - below, swapping the root 5 with 11 would put 11 above 12

```text
before: a[1] = 5 violates            after max_heapify(a, 1, 10)
                5                                    12
        ┌───────┴───────┐                    ┌───────┴───────┐
        12              11                   8               11
    ┌───┴───┐       ┌───┴───┐            ┌───┴───┐       ┌───┴───┐
    8       7       9       4            6       7       9       4
  ┌─┴─┐   ┌─┘                          ┌─┴─┐   ┌─┘
  3   6   1                            3   5   1

i:          1    2    3    4    5    6    7    8    9   10
           [5]  12   11    8    7    9    4    3    6    1   5 < 12 = larger child: swap
           12   [5]  11    8    7    9    4    3    6    1   5 < 8 = larger child: swap
           12    8   11   [5]   7    9    4    3    6    1   5 < 6 = larger child: swap
           12    8   11    6    7    9    4    3   [5]   1   index 9 is a leaf: done
```

`max_heapify(a, 1, 10)` on $[5, 12, 11, 8, 7, 9, 4, 3, 6, 1]$, with [x] marking where the key 5 is.

## 4. Building a Heap

### 4.1 `build_max_heap`

- **Goal**: convert an arbitrary array $a[1..n]$ into a max-heap.
- **Observation**: $a[\lfloor \frac{n}{2} \rfloor + 1..n]$ are all leaves ($2i > n$), already trivially heaps.

  → the property can only be violated at nodes $1, \dots, \lfloor \frac{n}{2} \rfloor$

```python
def build_max_heap(a):                   # any array a[1..n] -> max-heap
    n = len(a) - 1                       # heap-size = length
    for i in range(n // 2, 0, -1):       # internal nodes n//2, ..., 1: bottom-up
        max_heapify(a, i, n)
```

- **Bottom-up, right-to-left**: before the call on $i$, every node $j > i$ roots a max-heap:

  $$
  \begin{aligned}
  \text{children } 2i,\ 2i + 1 > i \implies\ & \text{both subtrees of } i \text{ are max-heaps}\\
  \implies\ & \operatorname{max\_heapify}\text{'s assumption holds}\\
  \implies\ & i \text{ roots a max-heap after the call}\\
  \implies\ & \text{for } i = 1\text{: the whole array is a max-heap}
  \end{aligned}
  $$

```text
raw array a                          after build_max_heap(a)
                3                                    14
        ┌───────┴───────┐                    ┌───────┴───────┐
        9               2                    9               10
    ┌───┴───┐       ┌───┴───┐            ┌───┴───┐       ┌───┴───┐
    14      8       10      4            7       8       2       4
  ┌─┴─┐   ┌─┘                          ┌─┴─┐   ┌─┘
  1   7   5                            1   3   5

i:          1    2    3    4    5    6    7    8    9   10
start       3    9    2   14    8   10    4    1    7    5
i = 5       3    9    2   14   [8]  10    4    1    7    5   8 ≥ 5: no swap
i = 4       3    9    2  [14]   8   10    4    1    7    5   14 ≥ 1, 7: no swap
i = 3       3    9   10   14    8   [2]   4    1    7    5   2 ↔ 10
i = 2       3   14   10   [9]   8    2    4    1    7    5   9 ↔ 14
i = 1      14    9   10    7    8    2    4    1   [3]   5   3 ↔ 14, 9, 7: down 3 levels
```

$[3, 9, 2, 14, 8, 10, 4, 1, 7, 5]$ becomes $[14, 9, 10, 7, 8, 2, 4, 1, 3, 5]$, with [x] marking where the sifted key stops.

> The deck says the key 3 "trickles down 2 levels": it swaps 3 times, from depth 0 to depth 3.

### 4.2 Linear Time

- **Naive bound**: $\lfloor \frac{n}{2} \rfloor$ calls, $O(\log n)$ each → $O(n \log n)$: true, not tight.
- **Tighter**: **most nodes are near the bottom**, where `max_heapify` does almost no work:
  - at a node of height $h$ it costs $O(h)$
  - $\approx \frac{n}{2^{h+1}}$ nodes have height $h$: $\approx \frac{n}{2}$ leaves, $\frac{n}{4}$ nodes of height 1, …

  $$
  \begin{aligned}
  T(n) &\le \sum_{h=0}^{\lfloor \log n \rfloor} \frac{n}{2^{h+1}}\, c\,h &&\text{(nodes of height } h\text{, } O(h) \text{ each)}\\
  &< \frac{cn}{2} \sum_{h \ge 0} \frac{h}{2^h}\\
  &= cn &&\Big(S = \sum_{h \ge 0} \frac{h}{2^h}:\ S - \frac{S}{2} = \sum_{h \ge 1} \frac{1}{2^h} = 1\Big)
  \end{aligned}
  $$

- The $\lfloor \frac{n}{2} \rfloor$ calls give $\Omega(n)$ → **$\boldsymbol{\Theta(n)}$, not $\boldsymbol{\Theta(n \log n)}$**.
- **Bulk changes** are cheap: adding $m$ keys to a heap of $n$ keys:
  - $m$ calls of `max_heap_insert`: $O(m \log(n + m))$
  - append all $m$, then `build_max_heap` on all $n + m$: **$\boldsymbol{\Theta(n + m)}$**

> [!NOTE]
>
> **Q. Exercise — `Build_Max_Heap` via Divide & Conquer.**
>
> **Hint: what does $\boldsymbol{\textbf{BMH}'(i) = \{\textbf{BMH}'(\operatorname{left}(i));\ \textbf{BMH}'(\operatorname{right}(i));\ \textbf{Max\_Heapify}(i)\}}$ compute, and how does its recurrence compare with the $\boldsymbol{\Theta(n)}$ argument above?** *(slide exercise)*
>
> **1. Obtain an easy upper bound for `Build_Max_Heap` (BMH).**
>
> - $O(n \log n)$: $\lfloor \frac{n}{2} \rfloor$ calls of `max_heapify`, $O(\log n)$ each.
>
> **2. Write a recursive, divide-and-conquer version BMH′ for the same problem, and find its complexity via the Master Theorem.**
>
> - $\text{BMH}'(i)$ turns the subtree of $i$ into a max-heap: heapify both subtrees recursively, then sift down the root:
>
> ```python
> def build_max_heap_rec(a, i, n):         # makes the subtree of i a max-heap
>     if left(i) > n: return               # a leaf is already a heap
>     build_max_heap_rec(a, left(i), n)
>     build_max_heap_rec(a, right(i), n)
>     max_heapify(a, i, n)                 # both subtrees are heaps now
> ```
>
> - call `build_max_heap_rec(a, 1, len(a) - 1)`
> - correct by induction on the height: both subtrees are heaps → `max_heapify` makes the subtree of $i$ a heap
> - two subtrees of $\approx \frac{n}{2}$ nodes + one `max_heapify`, master theorem:
>   - $a = b = 2$, $L(n) = n^{\log_2 2} = n$
>
> $$
> \begin{aligned}
> T(n) &= 2T(\frac{n}{2}) + O(\log n)\\
> &= \Theta(n) && (\text{case 1: } f(n) = \log n = O(n^{1 - \varepsilon}))
> \end{aligned}
> $$
>
> - same as the $\Theta(n)$ argument above:
>   - the recursion tree of BMH′ is the heap itself, a node of height $h$ costing $O(h)$ → the same sum
>   - that sum also covers the unequal subtree sizes: the left one up to $\approx \frac{2n}{3}$
>
> **3. Compare the set of operations BMH′ and BMH perform on the same input — must they run in the same order?**
>
> - **same set**: both call `max_heapify` exactly **once per internal node**, each **after all its descendants**
> - **not the same order**, on $[3, 9, 2, 14, 8, 10, 4, 1, 7, 5]$:
>   - BMH calls $i = 5, 4, 3, 2, 1$ (decreasing index)
>   - BMH′ calls $i = 4, 5, 2, 3, 1$ (post-order)
> - same result: `max_heapify(a, i, n)` touches only the subtree of $i$
>
>   → each call sees the same subtree and makes the same swaps

> [!NOTE]
>
> **Q. For each of the following questions, circle either T (True) or F (False). There is no penalty for incorrect answers. Add a simple 2-line explanation that justifies your answer.** *(2021 midterm)*
>
> **(a) Given two heaps with $\boldsymbol{n}$ elements each, it is possible to construct a single heap comprising all $\boldsymbol{2n}$ elements in $\boldsymbol{O(n)}$ time.**
>
> ✅: copy both arrays into one ($O(n)$), then `build_max_heap` on the $2n$ keys: $\Theta(2n) = O(n)$.
>
> **(b) Building a heap with $\boldsymbol{n}$ elements can always be done in $\boldsymbol{O(n \log n)}$ time.**
>
> ✅: `build_max_heap` takes $\Theta(n) \subseteq O(n \log n)$ (even $n$ inserts take only $O(n \log n)$).
>
> **(e) We can always find the maximum in a min-heap in $\boldsymbol{O(\log n)}$ time.**
>
> ❌: the maximum sits at a leaf, and any of the $\lceil \frac{n}{2} \rceil$ leaves can hold it → $\Theta(n)$.
>
> The official solution says "anywhere in the bottom level": the leaves one level up can hold it too.
>
> **(f) In a heap of depth $\boldsymbol{d}$, there must be at least $\boldsymbol{2^d}$ elements. (Assume the depth of the first element (or root) is zero).**
>
> ✅: levels $0, \dots, d - 1$ are full and depth $d$ holds $\ge 1$ element:
>
> $$
> n \ge (2^d - 1) + 1 = 2^d
> $$
>

## 5. Increase-Key, Insert, Extract-Max

### 5.1 `heap_increase_key`: Sift Up

1. Set $x$'s key to $k'$ (assumed $\ge$ current key).
2. While $x$ beats its parent: swap $x$ up one level.
3. Stop once $x$'s parent is $\ge x$, or $x$ reaches the root.

```python
def heap_increase_key(a, i, key):        # sift up
    if key < a[i]:
        raise ValueError("new key is smaller than current key")
    a[i] = key
    while i > 1 and a[parent(i)] < a[i]: # strict <: stop at an equal parent
        a[i], a[parent(i)] = a[parent(i)], a[i]
        i = parent(i)
```

- Why sift up works:

  $$
  \begin{aligned}
  \text{a larger key} \implies\ & \text{it still beats its children}\\
  \implies\ & \text{only the edge to its } \textbf{parent} \text{ can break}\\
  \implies\ & \text{each swap moves that single violation one level up}
  \end{aligned}
  $$

- **Ties don't swap**: the loop needs $a[\operatorname{parent}(i)] < a[i]$.
- One path up → **$\boldsymbol{O(\log n)}$**.

```text
i:          1    2    3    4    5    6    7    8    9   10
           12    9   10    7    8    2    4    1  [11]   5   11 > 7 = a[4]: swap
           12    9   10  [11]   8    2    4    1    7    5   11 > 9 = a[2]: swap
           12  [11]  10    9    8    2    4    1    7    5   11 < 12 = a[1]: stop
```

`heap_increase_key(a, 9, 11)` on $[12, 9, 10, 7, 8, 2, 4, 1, 3, 5]$: two swaps, then a stop below the root.

> [!NOTE]
>
> **Q. Let $\boldsymbol{A}$ be a max heap represented by the following array: $\boldsymbol{[16, 14, 10, 8, 7, 9, 3, 2, 4, 1]}$.** *(heap exercises)*
>
> **(i) Draw this heap as a binary tree.**
>
> - slot $i$ = node $i$, level by level:
>
> ```text
>                 16
>         ┌───────┴───────┐
>         14              10
>     ┌───┴───┐       ┌───┴───┐
>     8       7       9       3
>   ┌─┴─┐   ┌─┘
>   2   4   1
> ```
>
> **(ii) Suppose we run `increase_key(A, 9, 15)` to increase the value of node 9 from 4 to 15. What does $\boldsymbol{A}$ become after the operation? Draw this new $\boldsymbol{A}$ as a binary tree.**
>
> - node 9 = index 9: here nodes are named by index
> - the property breaks at its parent, node 4 ($8 < 15$), then at node 2 ($14 < 15$):
>
> ```text
> i:          1    2    3    4    5    6    7    8    9   10
>            16   14   10    8    7    9    3    2  [15]   1   15 > 8 = A[4]: swap
>            16   14   10  [15]   7    9    3    2    8    1   15 > 14 = A[2]: swap
>            16  [15]  10   14    7    9    3    2    8    1   15 < 16 = A[1]: stop
>
>                 16
>         ┌───────┴───────┐
>         15              10
>     ┌───┴───┐       ┌───┴───┐
>     14      7       9       3
>   ┌─┴─┐   ┌─┘
>   2   8   1
> ```
>
> **(iii) What is this new $\boldsymbol{A}$ as an array?**
>
> **$\boldsymbol{A = [16, 15, 10, 14, 7, 9, 3, 2, 8, 1]}$**

### 5.2 `max_heap_insert`

1. Append $x$ at position heap-size + 1, as if its key were $-\infty$.
2. `heap_increase_key` it up to its real value: bubble up while it beats its parent.

```python
def max_heap_insert(a, key):
    a.append(float("-inf"))              # heap-size + 1: a new leaf of key -inf
    heap_increase_key(a, len(a) - 1, key)
```

- $-\infty$ keeps the heap valid and meets "new key $\ge$ current key".
- One path up → **$\boldsymbol{O(\log n)}$**.

```text
12 appended at index 11              after max_heap_insert(a, 12)
                14                                   14
        ┌───────┴───────┐                    ┌───────┴───────┐
        9               10                   12              10
    ┌───┴───┐       ┌───┴───┐            ┌───┴───┐       ┌───┴───┐
    7       8       2       4            7       9       2       4
  ┌─┴─┐   ┌─┴─┐                        ┌─┴─┐   ┌─┴─┐
  1   3   5   12                       1   3   5   8

i:          1    2    3    4    5    6    7    8    9   10   11
           14    9   10    7    8    2    4    1    3    5  [12]  12 > 8: swap
           14    9   10    7  [12]   2    4    1    3    5    8   12 > 9: swap
           14  [12]  10    7    9    2    4    1    3    5    8   12 < 14: stop
```

`max_heap_insert(a, 12)` on $[14, 9, 10, 7, 8, 2, 4, 1, 3, 5]$: two swaps, then $12 < 14$ at the root.

### 5.3 `heap_extract_max`

1. Save $a[1]$ (the max) to return.
2. Move the **last** element into the root and shrink heap-size by 1.
3. The root may now violate the property → sift it down.

```python
def heap_extract_max(a):                 # heap = a[1..n], n = len(a) - 1 >= 1
    m = a[1]                             # the max
    a[1] = a[-1]                         # last element -> root
    a.pop()                              # heap-size - 1
    max_heapify(a, 1, len(a) - 1)
    return m
```

- Why the **last** element:

  $$
  \begin{aligned}
  \text{the last slot is dropped} \implies\ & \text{the tree stays nearly complete}\\
  & \text{both subtrees of the root stay heaps}\\
  \implies\ & \operatorname{max\_heapify}\text{'s assumption holds}
  \end{aligned}
  $$

- $O(1)$ move/shrink + $O(\log n)$ sift down = **$\boldsymbol{O(\log n)}$**.
- `max` alone reads $a[1]$: $O(1)$.

```text
i:          1    2    3    4    5    6    7    8    9   10   11
           14   12   10    7    9    2    4    1    3    5    8   m = a[1] = 14
           [8]  12   10    7    9    2    4    1    3    5        a[1] = a[11], pop: heap-size 10
           12   [8]  10    7    9    2    4    1    3    5        8 < 12 = larger child: swap
           12    9   10    7   [8]   2    4    1    3    5        8 < 9: swap; 8 ≥ 5: done
```

`heap_extract_max` on $[14, 12, 10, 7, 9, 2, 4, 1, 3, 5, 8]$ returns 14, the last key 8 sinking past 12, then 9.

> [!NOTE]
>
> **Q. Remove the max 45 from $\boldsymbol{[45, 30, 40, 20, 12, 8, 15]}$: how would you fill the empty root and rearrange things so it's a valid max-heap again?** *(pre-lecture)*
>
> Move the last leaf, 15, into the root, then sift it down one path, $O(\log n)$: $15 < 40$ → swap, then $15 \ge 8$ → stop: **$\boldsymbol{[40, 30, 15, 20, 12, 8]}$**.

> [!NOTE]
>
> **Q. Let $\boldsymbol{A}$ be a max heap represented by the following array: $\boldsymbol{[8, 5, 7, 4, 3, 5, 3, 1, 2]}$. Assume that `A.heap_size = 9` initially.** *(heap exercises)*
>
> **(i) Draw this heap as a binary tree.**
>
> - slot $i$ = node $i$, level by level:
>
> ```text
>                 8
>         ┌───────┴───────┐
>         5               7
>     ┌───┴───┐       ┌───┴───┐
>     4       3       5       3
>   ┌─┴─┐
>   1   2
> ```
>
> **(ii) Suppose we run `extract_max(A)`. What is the output after running this operation?**
>
> **8**, the element with the largest key: here each element is an integer whose key is the integer itself.
>
> **(iii) The new $\boldsymbol{A}$ is still a max heap. Draw this new $\boldsymbol{A}$ as a binary tree. What is the new $\boldsymbol{A}$ as an array?**
>
> 1. `max = A[1] = 8`
> 2. `A[1] = A[9] = 2`, and `A.heap_size` becomes 8
> 3. `max_heapify(A, 1)` swaps 2 with the larger child 7, then calls `max_heapify(A, 3)`, which swaps 2 with 5:
>
> ```text
> i:          1    2    3    4    5    6    7    8    9
>             8    5    7    4    3    5    3    1    2   max = A[1] = 8
>            [2]   5    7    4    3    5    3    1        A[1] = A[9]; heap_size 8
>             7    5   [2]   4    3    5    3    1        2 < 7 = larger child: swap
>             7    5    5    4    3   [2]   3    1        2 < 5 = larger child: swap
>
>                 7
>         ┌───────┴───────┐
>         5               5
>     ┌───┴───┐       ┌───┴───┐
>     4       3       2       3
>   ┌─┘
>   1
> ```
>
> - **$\boldsymbol{A = [7, 5, 5, 4, 3, 2, 3, 1]}$**

### 5.4 Min-Heaps and Other Operations

- **Min-heap**: flip every comparison: same algorithms, same costs.
- **Decrease a key** of a max-heap: set it, then `max_heapify(a, i, n)`.
  - a smaller key can only break the edges to its children
  - in a min-heap, `decrease_key` sifts **up**
- **Delete slot $\boldsymbol{i}$**: move the last element into slot $i$ and shrink, then, in a max-heap, $O(\log n)$:

  $$
  \begin{cases}\text{sift up} & a[i] > a[\operatorname{parent}(i)]\\ \text{sift down: } \operatorname{max\_heapify}(a, i, n) & \text{otherwise}\end{cases}
  $$

- All take a **slot** $i$: finding a key's slot is a $\Theta(n)$ scan.

- The course code `min_heap.py` (min-heap, 0-based) deletes **by key** and sorts by repeated extraction:

```python
def heap_delete(self, x):                # delete key x: Θ(n) scan, then O(log n)
    pos = self._find(x)                  # linear scan, stopping at once for x = heap[0]
    if pos == len(self.heap) - 1:
        self.heap.pop()
        return
    self.heap[pos], self.heap[len(self.heap) - 1] = self.heap[len(self.heap) - 1], self.heap[pos]
    self.heap.pop()                      # the last item now fills slot pos
    if self.heap:
        if pos == 0:
            self.sift_down(pos)
        elif self.heap[pos] < self.heap[(pos - 1) // 2]:
            self.sift_up(pos)
        elif self.heap[pos] > self.heap[(pos - 1) // 2]:
            self.sift_down(pos)

def heap_extract_min(self):              # heap_delete(heap[0]): the scan stops at 0 → O(log n)
    ret = self.heap_min()
    self.heap_delete(ret)
    return ret

def heap_sort(self):                     # n extractions into a new list: Θ(n log n), not in place
    ret = []
    while self.heap:
        ret.append(self.heap_extract_min())
    self.heap = ret
    return ret
```

| This note: max-heap, 1-based | `min_heap.py`: min-heap, 0-based |
|---|---|
| `max_heapify(a, i, n)` | `sift_down(pos)` |
| sift up (`heap_increase_key`) | `sift_up(pos)` |
| `build_max_heap(a)` | `heap_heapify(lst)` |
| `max_heap_insert(a, key)` | `heap_insert(item)` |
| `heap_extract_max(a)` | `heap_extract_min()` |
| delete slot $i$ | `heap_delete(x)`, by key |
| `heapsort(a)` | `heap_sort()` |

## 6. Heapsort

### 6.1 From Selection Sort to Heapsort

- Naive selection-style sorting:
  1. find the maximum of $a[1..\text{last}]$: $\Theta(n)$, **the costly step**
  2. swap it into position last and decrement last
  3. repeat

  $$
  \underbrace{\Theta(n)}_{\text{find max}} \times \underbrace{\Theta(n)}_{\text{repetitions}} = \Theta(n^2)
  $$

- **The idea**: keep $a[1..\text{last}]$ as a **binary max-heap**:
  - step 1 is $O(1)$
  - keeping the heap consistent after each removal: $O(\log n)$

### 6.2 Algorithm and Cost

- ==**Heapsort**==:
  1. `build_max_heap(a)`: $\Theta(n)$
  2. $n - 1$ rounds, $n$ = the current heap-size:
     1. swap $a[1]$ (the max) with $a[n]$: $O(1)$
     2. decrement heap-size → the max is fixed in its final slot: $O(1)$
     3. `max_heapify(a, 1, n - 1)` to fix the new root: $O(\log n)$

```python
def heapsort(a):                         # sorts a[1..n] in place
    build_max_heap(a)
    for n in range(len(a) - 1, 1, -1):   # n = heap-size: n, n-1, ..., 2
        a[1], a[n] = a[n], a[1]          # max -> its final slot a[n]
        max_heapify(a, 1, n - 1)         # heap = a[1..n-1]
```

- **Before each round**, $n$ = the heap-size:
  - $a[1..n]$ is a max-heap of the $n$ smallest keys
  - $a[n + 1..]$ holds the largest keys, sorted
- $n - 1$ rounds suffice: the last key left in $a[1]$ is the minimum.

```text
n     heap a[1..n]       │   sorted            round
6     9  7  5  1  2  3   │                   after build_max_heap
5     7  3  5  1  2      │   9               9 ↔ 3, then 3 ↔ 7
4     5  3  2  1         │   7  9            7 ↔ 2, then 2 ↔ 5
3     3  1  2            │   5  7  9         5 ↔ 1, then 1 ↔ 3
2     2  1               │   3  5  7  9      3 ↔ 2, no swap
1     1                  │   2  3  5  7  9   2 ↔ 1: sorted
```

Heapsort on $[5, 2, 9, 1, 7, 3]$: each round fixes the current max behind the heap.

- **Cost**:

  $$
  T(n) = \underbrace{\Theta(n)}_{\text{build}} + (n - 1)\big(O(1) + O(\log n)\big) = O(n \log n)
  $$

- **In place**: the sorted output overwrites the input array (extra space $O(1)$).
- Matches the comparison-sort lower bound **$\boldsymbol{\Omega(n \log n)}$** → worst case **$\boldsymbol{\Theta(n \log n)}$**, asymptotically optimal.
- **Best case also $\boldsymbol{\Theta(n \log n)}$** (distinct keys): the input order doesn't help:
  - a descending input, already a max-heap, saves only the build's swaps
  - only equal keys help: all keys equal → no swap at all, $\Theta(n)$

> [!NOTE]
>
> **Q. Is Heap Sort Stable?** *(stable sort reading)*
>
> ❌: heap sorting $\{2, 1, 2\}$, with the equal keys marked $2_a$ (first) and $2_b$:
>
> ```text
> start             2a  1   2b
> build_max_heap    2a  1   2b      2b > 2a fails (equal keys): no swap
> round n = 3       2b  1 │ 2a      a[1] ↔ a[3]; 2b ≥ 1: no sift
> round n = 2       1 │ 2b  2a      a[1] ↔ a[2]: output 1, 2b, 2a
> ```
>
> - $2_b$ ends before $2_a$
> - cause: the swap of the root with the last slot jumps over every key in between

> [!NOTE]
>
> **Q. Answer the questions below. Indicate the reason.** *(HW3, 2024 HW3)*
>
> **(a) The array $\boldsymbol{[50, 45, 46, 28, 29, 37, 41, 17, 16, 13]}$ forms a heap. [T/F]**
>
> ✅, a max-heap: every internal node $i = 1, \dots, 5$ is $\ge$ its children:
>
> - $50 \ge 45, 46$, $45 \ge 28, 29$, $46 \ge 37, 41$, $28 \ge 17, 16$, $29 \ge 13$
>
> **(b) Consider the heap created from the array $\boldsymbol{[20, 15, 13, 8, 3, 10, 9, 4, 2, 1]}$. If the node with value 3 has its value increased to 15, then 1 swap must occur to convert the heap into a max heap. [T / F]**
>
> ❌: **no swap** occurs:
>
> - the array is already a max-heap, so building it changes nothing
> - the key 3 sits at index 5, with parent $a[2] = 15$
> - the new key 15 doesn't beat its parent 15: sift up needs $a[\operatorname{parent}(i)] < a[i]$, ties allowed
> - below it, $a[10] = 1 \le 15$
>
> **(c) We have a max-heap of $\boldsymbol{n}$ elements. The minimum total time taken if we want to insert $\boldsymbol{m}$ more elements to this heap is $\boldsymbol{O(m + n)}$. Assume that the end result must also be a max heap. [T / F]**
>
> ✅: append the $m$ keys, then `build_max_heap` on all $n + m$: $\Theta(n + m)$.
>
> - $m$ separate inserts cost $O(m \log(n + m))$, more than $n + m$ once $m$ is large
> - the 2024 student solution's ❌ (only $m$ inserts) misses the rebuild
>
> **(d) The smallest element in a max-heap can be found in time:**
>
> (a) $O(\log n)$
>
> (b) $O(\log \log n)$
>
> **(c) $\boldsymbol{O(n)}$**
>
> (d) $O(n^2)$
>
> The minimum sits at a leaf, and any of the $\lceil \frac{n}{2} \rceil$ leaves can hold it → every leaf must be checked: $\Theta(n)$.
>
> (d) is also an upper bound, but not tight.
>
> **(e) Consider the heap that is represented by the array $\boldsymbol{A = [5, 1, 4, 2, 18, 9, 10, 15, 8, 7]}$. Here, the term "node" refers to the key (value) stored at each position. Which of the following is true?**
>
> - **(i) It satisfies the max-heap property. [T/F]**
> - **(ii) It does not satisfy the max-heap property at node 5. [T/F]**
> - **(iii) It does not satisfy the max-heap property at node 1. [T/F]**
> - **(iv) It does not satisfy the max-heap property at node 2. [T/F]**
> - **(v) After we apply `build-max-heap` we get the heap $\boldsymbol{A' = [10, 8, 7, 9, 18, 15, 4, 2, 5, 1]}$. [T/F]**
> - **(vi) After we apply `build-max-heap` we get the heap $\boldsymbol{A' = [18, 15, 10, 8, 7, 9, 4, 2, 5, 1]}$. [T/F]**
> - **(vii) We run heap-sort on $\boldsymbol{A' = [18, 15, 10, 8, 7, 9, 4, 2, 5, 1]}$. Then just after the first invocation, the unsorted array is $\boldsymbol{[18, 8, 10, 5, 7, 9, 4, 2, 1]}$ and the sorted part is $\boldsymbol{[15]}$. [T/F]**
> - **(viii) We run heap-sort on $\boldsymbol{A' = [18, 15, 10, 8, 7, 9, 4, 2, 5, 1]}$. Then just after the first invocation, the unsorted array is $\boldsymbol{[15, 8, 10, 5, 7, 9, 4, 2, 1]}$ and the sorted part is $\boldsymbol{[18]}$. [T/F]**
> - **(ix) If we call `max-heap-insert[A, 6]` after we build the max-heap from $\boldsymbol{A}$, it will result in the new array $\boldsymbol{[18, 15, 10, 8, 7, 9, 4, 2, 5, 1, 6]}$. [T/F]**
> - **(x) If we call `max-heap-insert[A, 6]` after we build the max-heap from $\boldsymbol{A}$, it will result in the new array $\boldsymbol{[10, 8, 7, 9, 18, 15, 4, 2, 5, 1, 6]}$. [T/F]**
>
> Here "node $k$" = the node holding key $k$.
>
> True: **(iii), (iv), (vi), (viii), (ix)**.
>
> | Part | Verdict | Reason |
> |:---:|:---:|---|
> | (i) | ❌ | keys 1, 4, 2 (indices 2, 3, 4) are each smaller than a child |
> | (ii) | ❌ | node 5 is the root: $5 \ge 1, 4$ |
> | (iii) | ✅ | node 1 (index 2) has children 2 and 18 |
> | (iv) | ✅ | node 2 (index 4) has children 15 and 8 |
> | (v) | ❌ | not even a max-heap: the root 10 is below 18 |
> | (vi) | ✅ | trace below |
> | (vii) | ❌ | the first round fixes the max, 18, not 15 |
> | (viii) | ✅ | trace below |
> | (ix) | ✅ | 6 goes to index 11, whose parent $a[5] = 7 \ge 6$: no swap |
> | (x) | ❌ | it extends the non-heap of (v) |
>
> (vi) `build_max_heap(A)`, [x] = where the sifted key stops:
>
> ```text
> i:          1    2    3    4    5    6    7    8    9   10
> start       5    1    4    2   18    9   10   15    8    7
> i = 5       5    1    4    2  [18]   9   10   15    8    7   18 ≥ 7: no swap
> i = 4       5    1    4   15   18    9   10   [2]   8    7   2 ↔ 15
> i = 3       5    1   10   15   18    9   [4]   2    8    7   4 ↔ 10
> i = 2       5   18   10   15    7    9    4    2    8   [1]  1 ↔ 18, 7
> i = 1      18   15   10    8    7    9    4    2   [5]   1   5 ↔ 18, 15, 8
> ```
>
> (viii) the first heapsort round on $A'$: heap $a[1..9]$, sorted part $a[10] = 18$:
>
> ```text
> i:          1    2    3    4    5    6    7    8    9   10
>            18   15   10    8    7    9    4    2    5    1   A'
>            [1]  15   10    8    7    9    4    2    5   18   a[1] ↔ a[10]; heap-size 9
>            15   [1]  10    8    7    9    4    2    5   18   1 < 15: swap
>            15    8   10   [1]   7    9    4    2    5   18   1 < 8: swap
>            15    8   10    5    7    9    4    2   [1]  18   1 < 5: swap
> ```
>
> - the 2024 wording lacks the "node = key" sentence → read as indices:
>   - (ii) ❌: index 5 holds $18 \ge 7$
>   - (iii) ❌: index 1 holds $5 \ge 1, 4$
>   - (iv) ✅: index 2 holds $1 < 2, 18$

## 7. Selecting from a Heap

> [!NOTE]
>
> **Q. Present an $\boldsymbol{O(k \log k)}$ time algorithm to return the $\boldsymbol{k}$th minimum element of a min-heap $\boldsymbol{\mathcal{H}}$ of size $\boldsymbol{n}$ (i.e., $\boldsymbol{\mathcal{H}}$ is given to you), where $\boldsymbol{1 \le k \le n}$.** *(HW3, 2024 HW3)*
>
> - **Key fact** (min-heap): the $j$-th smallest key is the **root** or a **child of one of the $\boldsymbol{j - 1}$ smaller keys**
>   - its parent is $\le$ it, so the parent is among them
> - **Idea**: a ==**candidate heap**== $C$, a min-heap of the children of the keys already output:
>   1. $C = \{\text{root of } \mathcal{H}\}$
>   2. $k$ rounds: `extract_min` from $C$ = the next smallest key, then insert its children in $\mathcal{H}$ into $C$
> - $\mathcal{H}$ itself is only read.
>
> ```python
> import heapq
>
> def kth_min(h, k):                       # h[1..n]: a min-heap (h[0] unused), 1 <= k <= n
>     n = len(h) - 1
>     c = [(h[1], 1)]                      # candidate heap of (key, index in h)
>     for _ in range(k):
>         x, i = heapq.heappop(c)          # x = the next smallest key of h
>         for j in (2 * i, 2 * i + 1):     # its children become candidates
>             if j <= n:
>                 heapq.heappush(c, (h[j], j))
>     return x
> ```
>
> - **Correct**, by induction on the round $j$:
>   - before round $j$, $C$ holds exactly the keys not yet output whose parent was output (the root at first)
>
>   $$
>   \begin{aligned}
>   \text{key fact} \implies\ & \text{the } j\text{-th smallest is in } C\\
>   \implies\ & \text{round } j \text{ pops it} && (\text{every other key in } C \text{ is larger})
>   \end{aligned}
>   $$
>
> - **Cost**:
>   - $C$ starts with 1 entry and grows by $\le 1$ per round (1 pop, $\le 2$ pushes) → $|C| \le k + 1$
>   - $k$ rounds of $\le 3$ heap operations on $C$, each $O(\log k)$:
>
> $$
> T = O(k \log k), \text{ independent of } n
> $$
>
> - the key fact needs only "every node $\le$ its children"
>   - so it holds in any ==**heap-ordered tree**==, with any number of children per node

> [!NOTE]
>
> **Q. You are given $\boldsymbol{m}$ max-heaps, each containing $\boldsymbol{n}$ elements (think of them as data collected from $\boldsymbol{m}$ different experiments and kept separately). Can you find the $\boldsymbol{\ell}$ largest elements among the set $\boldsymbol{S}$ of all the $\boldsymbol{m \times n}$ elements of the above 'local' heaps in $\boldsymbol{O(m + \ell \log \ell)}$ time? Assume that $\boldsymbol{\ell < n}$.** *(HW3, 2024 HW3)*
>
> **(a) Discussion: Suppose you build a max-heap $\boldsymbol{\mathcal{H}}$ containing the numbers at the root of every local heap. This takes $\boldsymbol{O(m)}$ time. Then you (i) extract the root $\boldsymbol{u}$ of $\boldsymbol{\mathcal{H}}$ and post it as the largest element in $\boldsymbol{S}$, (ii) you extract it also from the corresponding local heap $\boldsymbol{\mathcal{H}_u}$ to which it was the root, and (iii) you add to $\boldsymbol{\mathcal{H}}$ the new root of $\boldsymbol{\mathcal{H}_u}$. It is clear that second-largest element of $\boldsymbol{S}$ is contained in $\boldsymbol{\mathcal{H}}$, and hence you can repeat the same procedure: post the root of $\boldsymbol{\mathcal{H}}$ as the second-largest element of $\boldsymbol{S}$, extract it from both $\boldsymbol{\mathcal{H}}$ and the local heap in which it was the root, etc. What is the complexity of this algorithm?**
>
> - $O(m + \ell(\log m + \log n))$:
>   - build $\mathcal{H}$ on the $m$ roots: $O(m)$
>   - each of the $\ell$ rounds, $O(\log m + \log n)$:
>     1. `extract_max` on $\mathcal{H}$: $O(\log m)$
>     2. `extract_max` on $\mathcal{H}_u$: $O(\log n)$
>     3. `insert` into $\mathcal{H}$: $O(\log m)$
>   - $\ell < n$ → no local heap runs empty
> - the $\ell \log n$ term, from repairing the big local heaps, breaks the bound when $n \gg \ell$
>
> **(b) Can you improve it by creating a max-heap where you insert at each step only the minimum number of relevant elements from the local heaps in which we are guaranteed to find the next maximum value? For example, if we like to find the first-largest element of $\boldsymbol{S}$, it is the root of $\boldsymbol{\mathcal{H}}$. If we like to find the second-largest element, then we need to consider the maximum among its children in $\boldsymbol{\mathcal{H}}$ (2 elements) and its children in the corresponding local heap (also 2 elements), a total of 4 elements. How about if we like the find the third-largest element of $\boldsymbol{S}$? which is now the minimal relevant set of elements? If we keep them in a max-heap, then this might do the job!**
>
> **Yes, $\boldsymbol{O(m + \ell \log \ell)}$**, never modifying the local heaps:
>
> - **idea**: all $mn$ elements form one heap-ordered tree $T$ → run the candidate heap on $T$
>   - $T$ = the edges of $\mathcal{H}$ + the edges of every local heap:
>     - every element keeps its 2 children in its local heap
>     - a root $r_u$, node $p$ of $\mathcal{H}$, also gets its 2 children in $\mathcal{H}$, up to 4 in all:
>
> ```text
> r_u = H[p] = H_u[1]; its children in T:
> ├── H[2p], H[2p+1]     its children in H: the roots of two other local heaps
> └── H_u[2], H_u[3]     its children in its own local heap
> ```
>
> - **3rd largest**: among the other 3 of the root's 4 children + the 2nd largest's children in $T$
>
> ```python
> import heapq
>
> def largest_of_heaps(hs, ell):           # hs[u][1..n]: m max-heaps (index 0 unused), ell < n
>     r = [None] + [(hs[u][1], u) for u in range(len(hs))]
>     build_max_heap(r)                    # H = r: max-heap of (root key, u), O(m)
>     m = len(r) - 1
>     p_of = {r[p][1]: p for p in range(1, m + 1)}   # u -> slot of hs[u]'s root in H
>     c = [(-r[1][0], r[1][1], 1)]         # candidate heap of (-key, u, i) = hs[u][i]
>     out = []
>     while len(out) < ell:
>         neg, u, i = heapq.heappop(c)     # the next largest element of S
>         out.append(-neg)
>         kids = [(u, j) for j in (2 * i, 2 * i + 1) if j < len(hs[u])]   # children in hs[u]
>         if i == 1:                       # a root: also its children in H
>             p = p_of[u]
>             kids += [(r[q][1], 1) for q in (2 * p, 2 * p + 1) if q <= m]
>         for v, j in kids:
>             heapq.heappush(c, (-hs[v][j], v, j))
>     return out
> ```
>
> - **Correct**:
>
>   $$
>   \begin{aligned}
>   \mathcal{H}, \mathcal{H}_u \text{ max-heaps} \implies\ & \text{every node of } T \text{ is} \ge \text{its children}\\
>   & \text{each element of } S \text{ appears once in } T\\
>   \implies\ & \text{the candidate-heap fact holds on } T\\
>   \implies\ & \text{the next largest is a child of an element already posted}
>   \end{aligned}
>   $$
>
> - **Cost**:
>   - $|C|$ starts at 1 and changes by $-1 + \le 4$ per round → $|C| \le 3\ell + 1$
>   - $\ell$ rounds of 1 pop + $\le 4$ pushes, each $O(\log \ell)$, after the $O(m)$ build of $\mathcal{H}$:
>
> $$
> T = O(m) + O(\ell \log \ell) = O(m + \ell \log \ell)
> $$
>
> - Also enough: start $C$ with all $m$ roots (`heapq.heapify`, $O(m)$) and push only local children:
>
>   $$
>   \begin{aligned}
>   \text{cost} &= O(m + \ell \log(m + \ell)) && (|C| \le m + \ell)\\
>   &= O(m + \ell \log \ell) && (\ell \log m \le \ell \log \ell + m)
>   \end{aligned}
>   $$
>
>   - the last step:
>
>     $$
>     \begin{aligned}
>     \ell \log m &= \ell \log \ell + \ell \log \frac{m}{\ell}\\
>     &\le \ell \log \ell + m && (\log_2 x \le x)
>     \end{aligned}
>     $$
>
> - The 2024 student solution uses this second algorithm, but its derivation is wrong:
>   - it derives the bound from the heap's average size being about $\ell$
>   - the heap keeps $\ge m - \ell$ entries throughout
>   - the bound holds by the inequality above

> [!NOTE]
>
> **Q. You have been asked by your boss to implement a priority queue type of data structure supporting the following 3 operations: ($\boldsymbol{N}$ is the size of the set of keys)** *(2021 midterm)*
>
> - **`insert(x)`: in time $\boldsymbol{O(\log N)}$,**
> - **`fortytwo()`: returns the 42nd smallest item in time $\boldsymbol{O(1)}$,**
> - **`delfortytwo()`: deletes the 42nd smallest item in time $\boldsymbol{O(\log n)}$.**
>
> **If there are less than 42 items, then we return or delete the largest among them.**
>
> **Note: In the general case we keep track and return the $\boldsymbol{k}$th smallest element for some fixed $\boldsymbol{k}$ (in our case $\boldsymbol{k = 42}$). This generalizes the typical priority queue where $\boldsymbol{k = 1}$.**
>
> **Explain (using pseudocode) how to implement the required functionality using one or more data structures that we have defined in the course. To simplify your code, assume that all operations take place when the system has many items, i.e., $\boldsymbol{N \ge 43}$. You don't have to include the logic of the special case of what happens if $\boldsymbol{N \le 42}$, and assume that there are always a 42nd and a 43d element in the set and that your data structures are correctly initialized.**
>
> **Hint: Use two heaps.**
>
> - **Idea**: two heaps:
>   - a **max-heap `low` of the 42 smallest** keys: its root is the 42nd smallest
>   - a **min-heap `high` of the rest**: its root is the 43rd
>
> ```python
> import heapq
>
> K = 42
> low = []                                 # max-heap of the K smallest (keys negated)
> high = []                                # min-heap of the rest
>
> def insert(x):
>     heapq.heappush(low, -x)
>     if len(low) > K:                     # keep exactly the K smallest in low
>         heapq.heappush(high, -heapq.heappop(low))
>
> def fortytwo():
>     return -low[0]                       # the max of the K smallest = the K-th smallest
>
> def delfortytwo():
>     x = -heapq.heappop(low)
>     if high:                             # refill low with the smallest of the rest
>         heapq.heappush(low, -heapq.heappop(high))
>     return x
> ```
>
> - **Correct**: `low` always holds the $\min(N, 42)$ smallest keys, `high` the rest.
>
> **`insert(x)`**
>
> $$
> \begin{aligned}
> \text{the 42 smallest of the new set} \subseteq\ & \texttt{low} + x\\
> \implies\ & \text{moving their max to } \texttt{high} \text{ keeps the claim}
> \end{aligned}
> $$
>
> **`delfortytwo()`**
>
> $$
> \begin{aligned}
> \texttt{low}\text{'s max leaves} \implies\ & \text{the next smallest key is } \texttt{high}\text{'s min}\\
> \implies\ & \text{moving it to } \texttt{low} \text{ keeps the claim}
> \end{aligned}
> $$
>
> **$\boldsymbol{N \le 42}$**
>
> $$
> \begin{aligned}
> \texttt{high} \text{ is empty} \implies\ & \texttt{low} \text{ holds everything}\\
> \implies\ & \texttt{fortytwo} \text{ returns the largest}\\
> & \texttt{delfortytwo} \text{ deletes the largest, as required}
> \end{aligned}
> $$
>
> - **Cost**:
>   - `insert`: $O(\log 42) + O(\log N) = O(\log N)$
>   - `fortytwo`: read `low`'s root, **$\boldsymbol{O(1)}$**
>   - `delfortytwo`: 2 pops + 1 push: $O(\log N)$
>   - a general fixed $k$: $O(\log k + \log N)$, the same design
