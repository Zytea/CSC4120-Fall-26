# Lec 4.0–4.1: AVL Trees and Interval Trees

## Exam Facts

- **Balanced BSTs**:
  - BST operations cost **$\boldsymbol{O(h)}$**, so a plain BST insert is **not** always $O(\log n)$:

    $$
    h = \begin{cases}\Theta(\log n) & \text{perfectly balanced}\\ \Theta(n) & \text{a path: keys inserted in sorted order}\end{cases}
    $$

  - **strategy**:
    1. **augment** every node with a **property**
    2. a **local invariant** on it
    3. **prove** the invariant forces **$\boldsymbol{h = \Theta(\log n)}$**
    4. **maintain** both under updates
- ==**AVL tree**==:
  - every node stores its **height**: **leaf $\boldsymbol{0}$, NIL $\boldsymbol{-1}$**
  - invariant at **every** node, as a root-only check misses deep imbalance:

    $$
    \lvert h(\text{left}[x]) - h(\text{right}[x]) \rvert \le 1
    $$

  - **$\boldsymbol{h = \Theta(\log n)}$**, from the fewest nodes $N_h$ of height $h$:

    $$
    \begin{gathered}
    N_h = 1 + N_{h-1} + N_{h-2} > 2N_{h-2}\\
    \Rightarrow\; 2^{h/2} \le n < 2^{h+1} \;\Rightarrow\; \log n - 1 < h \le 2\log n
    \end{gathered}
    $$

  - **rotations**: `right_rotate(B)` lifts $B$'s left child, `left_rotate(A)` lifts $A$'s right child
    - **$\boldsymbol{O(1)}$**, recomputing the **lower** node's height first
    - **keep the in-order order** and **can reduce the height**
  - **rebalance** at the **lowest violating node $\boldsymbol{x}$**, $y$ = its **taller child**, $y$ balanced only after a deletion:

| Case | $\boldsymbol{x}$ | $\boldsymbol{y}$ = taller child of $\boldsymbol{x}$ | Fix | New top |
|---|---|---|---|---|
| LL | left-heavy | left-heavy or balanced | `right_rotate(x)` | $y$ |
| RR | right-heavy | right-heavy or balanced | `left_rotate(x)` | $y$ |
| LR | left-heavy | right-heavy | `left_rotate(y)`, then `right_rotate(x)` | $z = \text{right}[y]$ |
| RL | right-heavy | left-heavy | `right_rotate(y)`, then `left_rotate(x)` | $z = \text{left}[y]$ |

- **Updates**, each walking up from the changed leaf:

| Update | Steps | Rebalances | Cost |
|---|---|---|---|
| insert | BST insert, then walk up | **$\boldsymbol{\le 1}$**: the subtree regains its pre-insert height | **$\boldsymbol{O(\log n)}$** |
| delete | BST delete, 2 children: the tutorial copies the **predecessor**, then walk up | up to $h$: they may **cascade to the root** | **$\boldsymbol{O(\log n)}$** |

- **BSTs vs heaps**, $N$ keys: a heap orders only **parent vs. children**:

| Operation | Heap | AVL tree |
|---|---|---|
| find | **$\boldsymbol{\Theta(N)}$** | **$\boldsymbol{O(\log N)}$** |
| sorted output | **$\boldsymbol{\Theta(N\log N)}$** | **$\boldsymbol{\Theta(N)}$** |

- **Sorting** $N$ keys:

| Sort $\boldsymbol{N}$ keys | Best | Worst |
|---|---|---|
| insertion sort | $\Theta(N)$ | $\Theta(N^2)$ |
| mergesort | $\Theta(N\log N)$ | $\Theta(N\log N)$ |
| heapsort | $\Theta(N\log N)$, distinct keys | $\Theta(N\log N)$ |
| BST: $N$ inserts + in-order | $\Theta(N\log N)$ | $\Theta(N^2)$: sorted input → path |
| AVL: $N$ inserts + in-order | $\Theta(N\log N)$ | $\Theta(N\log N)$ |

- ==**Interval tree**==:
  - closed $i$, $j$ **overlap** $\iff$ **$\boldsymbol{\textbf{low}[i] \le \textbf{high}[j]}$ and $\boldsymbol{\textbf{low}[j] \le \textbf{high}[i]}$**
  - a balanced BST **keyed on the low endpoint**, node $x$ storing the largest high endpoint in its subtree:

    $$
    m(x) = \max\big(\text{high}[x],\ m(\text{left}[x]),\ m(\text{right}[x])\big)
    $$

  - insert fixes $m$ on the way down, a rotation in $O(1)$ → insert, delete **$\boldsymbol{O(\log n)}$**
  - `interval_search(i)`, from the root until $x$ overlaps $i$ or $x = \text{NIL}$: one path, **$\boldsymbol{O(\log n)}$**:

    $$
    x \leftarrow \begin{cases}\text{left}[x] & \text{left}[x] \ne \text{NIL},\ \text{low}[i] \le m(\text{left}[x])\\ \text{right}[x] & \text{otherwise}\end{cases}
    $$

  - correct, as **taking only 1 of the 2 children is always safe**:
    - it goes right → nothing on the left reaches $\text{low}[i]$
    - it goes left and finds nothing → the interval ending at $m$ starts after $i$, and so does all of the right subtree
  - all $k$ overlaps: search, list, delete, repeat, re-insert: **$\boldsymbol{O(k\log n)}$**, ==**output-sensitive**==
    - best known: $O(k + \log n)$

| Question | Method |
|---|---|
| is a drawn tree AVL? | heights bottom-up: leaf $0$, NIL $-1$<br>then $\lvert h(\text{left}[x]) - h(\text{right}[x]) \rvert \le 1$ at **every** node |
| height bound of an AVL tree | $N_h = 1 + N_{h-1} + N_{h-2} > 2N_{h-2}$<br>$\Rightarrow 2^{h/2} \le n < 2^{h+1}$<br>$\Rightarrow \log n - 1 < h \le 2\log n$ |
| insert keys one by one, draw each tree | BST insert, then fix the lowest $x$ with $\lvert b(x) \rvert = 2$<br>$y$ = $x$'s taller child, $z$ = $y$'s: the middle of $x$, $y$, $z$ goes on top<br>$\le 1$ fix per insert, $O(\log n)$ |
| which tree does balancing give? | the middle of $x$, $y$, $z$ on top, the other two as its children<br>$A$–$D$ below them in in-order |
| delete a key, draw the tree | BST delete, 2 children: the predecessor or the successor takes its place<br>then fix every violating node up to the root<br>$O(\log n)$ |
| rebalances and time per update | insert: $\le 1$<br>delete: up to $h$<br>both $O(\log n)$ |
| sort with a BST, an AVL tree or a heap | BST: best $\Theta(N\log N)$, worst $\Theta(N^2)$ on sorted input (a path)<br>AVL, heapsort: $\Theta(N\log N)$ |
| heap vs balanced BST: find, sorted output | find: heap $\Theta(N)$, BST $O(\log N)$<br>sorted output: heap $\Theta(N\log N)$, BST $\Theta(N)$<br>a heap orders only parent $\ge$ children |
| do two closed intervals overlap? | $\text{low}[i] \le \text{high}[j]$ and $\text{low}[j] \le \text{high}[i]$ |
| compute $m$ | bottom-up, $O(1)$ per node:<br>$m(x) = \max(\text{high}[x], m(\text{left}[x]), m(\text{right}[x]))$, $m(\text{NIL}) = -\infty$ |
| trace `interval_search(i)` | from the root, $O(\log n)$: $x \leftarrow \begin{cases}\text{left}[x] & \text{left}[x] \ne \text{NIL},\ \text{low}[i] \le m(\text{left}[x])\\ \text{right}[x] & \text{otherwise}\end{cases}$<br>stop: $x$ overlaps $i$ (return $x$), or $x = \text{NIL}$ (none) |
| is skipping a subtree safe? | right: all of $L$ ends before $\text{low}[i]$<br>left, none in $L$: the $j$ ending at $m$ has $\text{low}[j] > \text{high}[i]$<br>and all of $R$ starts at $\ge \text{low}[j]$ |
| all $k$ overlaps | search, list, delete, repeat, then re-insert: $O(k\log n)$ |

## 1. Balanced BSTs

- A BST keeps the keys of $\text{left}[x]$ $\le \text{key}[x] \le$ the keys of $\text{right}[x]$.
- `find`, `insert`, `delete`, `next_larger`, … each walk one root-to-leaf path: **$\boldsymbol{O(h)}$**.
- **Height** $h(x)$: # edges from $x$ down to the deepest leaf of its subtree.
  - the tree's height $h$ is the root's
- The **shape** sets the cost:
  - **perfectly balanced**: $h = \lfloor \log n \rfloor$ → **$\boldsymbol{h = \Theta(\log n)}$**
  - **path**: $h = n - 1$ → **$\boldsymbol{h = \Theta(n)}$**
  - e.g. $\{1, \dots, 7\}$: searching 7 visits 7 nodes in the chain from sorted inserts, 3 in the balanced tree ($4 \to 6 \to 7$)

### 1.1 Balanced-BST Strategy

1. **Augment** every node **with some value** = **property of the node**
2. Define a **local invariant relation** on the property, e.g. between the values of sibling nodes
3. Show (prove) that the **invariant guarantees $\boldsymbol{\Theta(\log n)}$ height**
4. Design algorithms to **maintain the property and the invariant**

- AVL trees: 1) height, 2) sibling heights differ by $\le 1$, 3) a recurrence on the fewest nodes of height $h$, 4) rotations.

## 2. AVL Trees

### 2.1 Definition

- ==**AVL tree**==: a BST with
  - **property**: every node stores its **height** (an augmentation): **leaves $\boldsymbol{0}$**, **NIL $\boldsymbol{-1}$**
  - **invariant**: for **every** node $x$, the heights of its left and right child **differ by at most $\boldsymbol{1}$**

$$
b(x) = h(\text{left}[x]) - h(\text{right}[x]), \qquad \lvert b(x) \rvert \le 1
$$

- Every node has **both** subtrees: a missing child is NIL, of height $-1$.
- ==**Balance factor**== $b(x)$ = `get_balance(x)`: $x$ is ==**left-heavy**==, a ==**balanced node**== or ==**right-heavy**==:

  $$
  x \text{ is } \begin{cases}\text{left-heavy} & b(x) > 0\\ \text{balanced} & b(x) = 0\\ \text{right-heavy} & b(x) < 0\end{cases}
  $$

- $x$ **violates** iff $\lvert b(x) \rvert = 2$.
- $h(x) = 1 + \max\big(h(\text{left}[x]), h(\text{right}[x])\big)$: $O(1)$ per update.

```text
          41:3
     ┌─────┴─────┐
    20:2        65:1
 ┌───┴───┐     ┌─┘
11:0    29:1  50:0
       ┌─┘
      26:0
```

`key:height` of an AVL tree.

- **A root-only check is not enough** → the invariant must hold at **every node**:
  - root 50 with subtrees of height 3 and 3 can hide a chain $20 \to 15 \to 10 \to 5$ on its left
  - differences: 3 at 20, 2 at 15

### 2.2 Height Is $\Theta(\log n)$

- an AVL tree with $n$ nodes, height $h$
- $N_h$: the **fewest** nodes of an AVL tree of height $h$, $N_0 = 1$, $N_1 = 2$
- **Claim: $\boldsymbol{h = \Theta(\log n)}$**: $\log n - 1 < h \le 2\log n$.

*Proof.*

**Upper bound**
$$
\begin{aligned}
n \ge N_h =\ & 1 + N_{h-1} + N_{h-2} && \text{(subtrees of heights } h - 1 \text{ and, at least, } h - 2)\\
\gt\ & 2N_{h-2} && (N_{h-1} > N_{h-2})\\
\gt\ & 2^2 N_{h-4} && (N_{h-2} > 2N_{h-4})\\
\gt\ & \dots \ge 2^{h/2} && (N_0 = 1,\ N_1 = 2)\\
\implies\ & h \le 2\log n
\end{aligned}
$$

**Lower bound**
$$
\begin{aligned}
n \le\ & 2^0 + 2^1 + \dots + 2^h && (\le 2^d \text{ nodes at depth } d)\\
=\ & 2^{h+1} - 1\\
\implies\ & h > \log n - 1
\end{aligned}
$$

> [!NOTE]
>
> **Q. Which of the following AVL trees is balanced?** *(slide exercise, pre-lecture)*
>
> ```text
>     A          B            C            D
>         2        2              3            2
>       ┌─┘      ┌─┴─┐          ┌─┘          ┌─┴─┐
>       1        0   1          2            1   1
>     ┌─┴─┐          └─┐      ┌─┴─┐        ┌─┘   └─┐
>     0   0            0      0   1        0       0
>                                 └─┐
>                                   0
> ```
>
> Labels: each node's height. **B and D**:
>
> - A ❌: root: $h(\text{left}) = 1$ vs NIL $-1$, difference $2$
> - B ✅: root $0$ vs $1$, its right child $-1$ vs $0$
> - C ❌: root: $2$ vs NIL $-1$, difference $3$
> - D ✅: root $1$ vs $1$, each child $0$ vs $-1$

## 3. Rotations

```text
    B                            A
  ┌─┴──┐    right_rotate(B)    ┌─┴──┐
  A    c    ──────────────►    a    B
┌─┴─┐       ◄──────────────       ┌─┴─┐
a   b       left_rotate(A)        b   c
```

$a$, $b$, $c$ are subtrees: `right_rotate(B)` lifts $B$'s left child $A$, `left_rotate(A)` undoes it.

- Named by the **higher** node: $B$ in `right_rotate(B)`, $A$ in `left_rotate(A)`.
  - some sources name a rotation by the node that moves up instead
- Rotations **maintain the in-order ordering of keys**, before and after:

$$
x \in a,\ y \in b,\ z \in c \;\Rightarrow\; x \le A \le y \le B \le z
$$

- **$\boldsymbol{O(1)}$**: 3 links change:
  - $b$ moves from $A$ to $B$
  - the $A$–$B$ link flips
  - $B$'s parent now points to $A$
- Then the two rotated nodes' heights are recomputed, **the lower one first**: $B$, then $A$.
- Rotations **can reduce the height**:

```text
1:2                          2:1
 └─┐      left_rotate(1)    ┌─┴──┐
  2:1     ─────────────►   1:0  3:0
   └─┐
    3:0
```

`key:height`: the path $1 \to 2 \to 3$ of height 2 becomes a tree of height 1.

## 4. Insertion

- Insert the new node $u$ as in the simple BST, as a leaf: this **can create an imbalance**.
- Only $u$'s **ancestors** get a new subtree → only their heights change, only they can violate.
  - a node's height, like its `size`, depends only on its own two children
- **Work your way up** from $u$, updating heights:
  - at the **lowest violating node $\boldsymbol{x}$**, restore the balance
  - then move up the tree

### 4.1 Rebalancing Cases

- $x$: the lowest violating node, $y$: its taller child, $z$: $y$'s taller child
- $A$–$D$: subtrees
- the two steps $x \to y \to z$ name the case:

```text
LL                          RR
       x                     x
    ┌──┴┐         y         ┌┴──┐             y
    y   D       ┌─┴─┐       A   y           ┌─┴─┐
 ┌──┴┐      →   z   x          ┌┴──┐    →   x   z
 z   C         ┌┴┐ ┌┴┐         B   z       ┌┴┐ ┌┴┐
┌┴┐            A B C D            ┌┴┐      A B C D
A B                               C D

LR                          RL
      x                      x
 ┌────┴┐          z         ┌┴────┐           z
 y     D        ┌─┴─┐       A     y         ┌─┴─┐
┌┴─┐        →   y   x           ┌─┴┐    →   x   y
A  z           ┌┴┐ ┌┴┐          z  D       ┌┴┐ ┌┴┐
  ┌┴┐          A B C D         ┌┴┐         A B C D
  B C                          B C
```

- Each fix puts the **middle key** of $x$, $y$, $z$ on top, the other two as its children.
  - $A$–$D$ stay in in-order

| Case | $\boldsymbol{x}$ | $\boldsymbol{y}$ = taller child of $\boldsymbol{x}$ | Fix | New top |
|---|---|---|---|---|
| LL | left-heavy | left-heavy or balanced | `right_rotate(x)` | $y$ |
| RR | right-heavy | right-heavy or balanced | `left_rotate(x)` | $y$ |
| LR | left-heavy | right-heavy | `left_rotate(y)`, then `right_rotate(x)` | $z = \text{right}[y]$ |
| RL | right-heavy | left-heavy | `right_rotate(y)`, then `left_rotate(x)` | $z = \text{left}[y]$ |

- $y$ is **balanced only after a deletion**: after an insertion $y$'s subtree has just grown on one side.
- After an insertion the new top gets $x$'s height from before the insertion → **no ancestor changes**.

### 4.2 Insertion Traces

```text
insert 23: x = 29, LL      insert 55: x = 65, LR
        41                         41
   ┌────┴─────┐               ┌────┴─────┐
   20         65              20         55
┌──┴──┐     ┌─┘            ┌──┴──┐     ┌─┴─┐
11    26    50             11    26    50  65
    ┌─┴─┐                      ┌─┴─┐
    23  29                     23  29
```

`insert(23)`, then `insert(55)`, into the AVL tree of keys 41, 20, 65, 11, 29, 50, 26:

- 23 below 26 → `right_rotate(29)`
- 55 below 50 → `left_rotate(50)`, `right_rotate(65)`

> [!NOTE]
>
> **Q. Which of the following trees is the result of applying our balancing alg to the tree** *(slide exercise)*
>
> ```text
>     given           (1)             (2)              (3)
>        10                16              15               14
>     ┌──┴───┐          ┌──┴───┐        ┌──┴──┐          ┌──┴──┐
>     8      16         10     18       10    16         10    16
>          ┌─┴─┐      ┌─┴──┐          ┌─┴─┐   └─┐      ┌─┘   ┌─┴─┐
>          15  18     8    15         8   14    18     8     15  18
>        ┌─┘             ┌─┘
>        14              14
> ```
>
> **(2)**:
>
> - lowest violating $x = 10$: $h(8) = 0$ vs $h(16) = 2$
> - $y = 16$ is left-heavy: $h(15) = 1$ vs $h(18) = 0$
> - RL: `right_rotate(16)`, `left_rotate(10)` → $z = 15$ on top
> - (1) ❌: only `left_rotate(10)`: 16's children have heights $2$ and $0$
> - (3) ❌: a valid AVL tree with the same keys, but rotations at $x$ and $y$ put $x$, $y$ or $z$ on top, never 14

> [!NOTE]
>
> **Q. We are inserting 50,60,70,65,80,90,62,69 into an AVL tree that is initially empty. Show the result after each insertion (after the corresponding balancing operation if it is necessary).** *(2021 midterm)*
>
> Each tree under the key just inserted, after its rebalance:
>
> ```text
>     50    60      70:           65          80
>                   x = 50, RR
>     50    50        60             60          60
>           └─┐     ┌─┴─┐         ┌──┴──┐     ┌──┴──┐
>             60    50  70        50    70    50    70
>                                     ┌─┘         ┌─┴─┐
>                                     65          65  80
>
>     90:              62                 69
>     x = 60, RR
>          70                70                  70
>       ┌──┴──┐           ┌──┴───┐           ┌───┴────┐
>       60    80          60     80          60       80
>     ┌─┴─┐   └─┐      ┌──┴──┐   └─┐      ┌──┴──┐     └─┐
>     50  65    90     50    65    90     50    65      90
>                          ┌─┘                ┌─┴─┐
>                          62                 62  69
> ```
>
> - 70: $x = 50$, $h(\text{NIL}) = -1$ vs $h(60) = 1$, $y = 60$ right-heavy → RR: `left_rotate(50)`
> - 90: $x = 60$, $h(50) = 0$ vs $h(70) = 2$, $y = 70$ right-heavy ($h(65) = 0$ vs $h(80) = 1$) → RR: `left_rotate(60)`
> - every other insertion leaves all balances in $\{-1, 0, 1\}$

### 4.3 One Rebalance per Insertion

> [!NOTE]
>
> **Q. Why we need $\boldsymbol{\log(n)}$ time per insertion?** *(slide question, pre-lecture)*
>
> - the tree was balanced before the insertion, unbalanced after it
> - the new leaf's $+1$ height **propagates** up its path
> - $p$: an ancestor of the new leaf, of height $k + 1$ before the insertion
> - $(\cdot, \cdot)$: the heights of $p$'s other child and of its child on the path, which grows by 1
> - **Claim: at most 1 rebalance (1 or 2 rotations) per insertion.**
>
> *Proof.*
>
> **Case 1**
> $$
> \begin{aligned}
> (k, k - 1) \to (k, k) \implies\ & h(p) = k + 1 \text{ as before} && \text{(the shorter grew)}\\
> \implies\ & \text{dies out, no imbalance}
> \end{aligned}
> $$
>
> **Case 2**
> $$
> \begin{aligned}
> (k, k) \to (k, k + 1) \implies\ & \lvert b(p) \rvert = 1\text{: no violation} && \text{(either grew)}\\
> \implies\ & h(p): k + 1 \to k + 2\\
> \implies\ & \text{propagates one more level}
> \end{aligned}
> $$
>
> **Case 3**
> $$
> \begin{aligned}
> (k - 1, k) \to (k - 1, k + 1) \implies\ & p \text{ violates} && \text{(the taller grew)}\\
> \implies\ & p = x && \text{(case 2 below } p)\\
> \implies\ & \text{rebalance}\\
> \implies\ & h(\text{new top}) = k + 1 && \text{(as before)}\\
> \implies\ & \text{dies out}
> \end{aligned}
> $$
>
> - all repairs on the one path: a rotation relinks only $x$, $y$, $z$ and moves whole subtrees intact
> - time = the path: walk down, update heights back up, $O(1)$ rotations: **$\boldsymbol{O(h) = O(\log n)}$**

### 4.4 AVL Insertion in Python

> [!NOTE]
>
> **Q. Implement insert and right-rotate.** *(2024 PA2)*
>
> Recursive BST insert, then `rebalance` at every ancestor on the way back up.
>
> ```python
>     class Node:
>         def __init__(self, key):
>             self.key, self.left, self.right = key, None, None
>             self.height = 0                          # a new node is a leaf
>
>     def get_height(node):
>         return node.height if node else -1           # NIL: -1
>
>     def get_balance(node):                           # > 0: left-heavy, < 0: right-heavy
>         return get_height(node.left) - get_height(node.right) if node else 0
>
>     def update(node):
>         node.height = 1 + max(get_height(node.left), get_height(node.right))
>
>     def left_rotate(A):                              # A's right child B moves up
>         B = A.right
>         A.right, B.left = B.left, A                  # B's left subtree b moves to A
>         update(A); update(B)                         # lower node first
>         return B                                     # new subtree root, for A's parent
>
>     def right_rotate(B):                             # B's left child A moves up
>         A = B.left
>         B.left, A.right = A.right, B                 # A's right subtree b moves to B
>         update(B); update(A)
>         return A
>
>     def rebalance(x):
>         update(x)
>         if get_balance(x) > 1:                       # left-heavy by 2
>             if get_balance(x.left) < 0:              # LR: lift x.left's right child first
>                 x.left = left_rotate(x.left)
>             return right_rotate(x)                   # LL
>         if get_balance(x) < -1:                      # right-heavy by 2
>             if get_balance(x.right) > 0:             # RL
>                 x.right = right_rotate(x.right)
>             return left_rotate(x)                    # RR
>         return x
>
>     def AVL_insert(root, key):                       # returns the subtree's new root
>         if not root:
>             return Node(key)
>         if key < root.key:
>             root.left = AVL_insert(root.left, key)
>         else:
>             root.right = AVL_insert(root.right, key)
>         return rebalance(root)                       # each ancestor, bottom-up
> ```
>
> - **Correct**: `rebalance` meets the ancestors bottom-up, so it fixes the lowest violating one first.
> - **Cost**: one path down and back up, $O(1)$ per node: **$\boldsymbol{O(h) = O(\log n)}$**.

## 5. Deletion

- BST `delete` first:
  - $\le 1$ child → the child, or NIL, takes its place
  - 2 children → **replace its key by the largest key in its left subtree**, as the AVL tutorial does
    - then delete that node, the predecessor: it has no right child
  - the successor, `next_larger`, works symmetrically, and the two can give different trees
- **Work up** from the removed node's parent to the root, updating heights.
- Rebalance every violating node with the same 4 cases: $y$ may now be **balanced** (LL or RR).
- A rebalance can leave the subtree **1 shorter** than before the deletion → its parent may now violate:

  $$
  \text{the subtree's height} = \begin{cases} \text{unchanged: stop} & y \text{ balanced}\\ \text{1 less: check the parent} & \text{otherwise} \end{cases}
  $$

  → **keep checking up to the root**: up to $O(\log n)$ rebalances, still **$\boldsymbol{O(\log n)}$** time
- In balanced BSTs **all operations take $\boldsymbol{O(\log n)}$** time.
- The balance is **maintained** in $O(\log n)$ per insertion or deletion.

```python
def AVL_delete(root, key):
    if not root:
        return root
    if key < root.key:
        root.left = AVL_delete(root.left, key)
    elif key > root.key:
        root.right = AVL_delete(root.right, key)
    elif not root.left or not root.right:        # 0 or 1 child: the child takes its place
        return root.left or root.right
    else:                                        # 2 children: copy the predecessor, delete it
        pred = root.left
        while pred.right:
            pred = pred.right
        root.key = pred.key
        root.left = AVL_delete(root.left, pred.key)
    return rebalance(root)                       # every node on the path, bottom-up
```

> [!NOTE]
>
> **Q. Insert 14, 17, 11, 7, 53, 4, 13 into an empty AVL tree. Now insert 12. Now insert 8.**
>
> **Now remove 53. Remove 11, replace it with the largest in its left branch. Remove 8.** *(AVL tutorial)*
>
> 14, 17, 11, 7, 53 cause no violation → the tree after each later step, with its lowest violating $x$:
>
> ```text
>     insert 4: x = 11, LL    insert 13         insert 12: x = 11, RL
>          14                       14                14
>       ┌──┴──┐                 ┌───┴───┐         ┌───┴────┐
>       7     17                7       17        7        17
>     ┌─┴─┐   └─┐             ┌─┴─┐     └─┐     ┌─┴──┐     └─┐
>     4   11    53            4   11      53    4    12      53
>                                 └─┐              ┌─┴─┐
>                                   13             11  13
>
>     insert 8: x = 7, RL    remove 53: x = 14, LL
>             14                   11
>         ┌───┴────┐           ┌───┴───┐
>         11       17          7       14
>       ┌─┴──┐     └─┐       ┌─┴─┐  ┌──┴──┐
>       7    12      53      4   8  12    17
>     ┌─┴─┐  └─┐                    └─┐
>     4   8    13                     13
>
>     remove 11          remove 8: x = 7, RL
>          8                 12
>       ┌──┴──┐            ┌─┴──┐
>       7     14           7    14
>     ┌─┘  ┌──┴──┐       ┌─┘  ┌─┴─┐
>     4    12    17      4    13  17
>          └─┐
>            13
> ```
>
> - **inserts**:
>   - 4: at 11, $h(7) = 1$ vs NIL $-1$, $y = 7$ left-heavy → `right_rotate(11)`
>   - 12: at 11, NIL $-1$ vs $h(13) = 1$, $y = 13$ left-heavy → `right_rotate(13)`, `left_rotate(11)`
>   - 8: at 7, $h(4) = 0$ vs $h(12) = 2$, $y = 12$ left-heavy ($h(11) = 1$ vs $h(13) = 0$) → `right_rotate(12)`, `left_rotate(7)`
> - **removals**:
>   - 53: at 14, $h(11) = 2$ vs $h(17) = 0$, $y = 11$ **balanced** → `right_rotate(14)`
>   - 11: 8, the largest in its left branch, replaces it: no violation
>   - 8: 7 replaces it, 4 moves up → at 7, $h(4) = 0$ vs $h(14) = 2$, $y = 14$ left-heavy → `right_rotate(14)`, `left_rotate(7)`

> [!NOTE]
>
> **Q. Build an AVL tree with the following values: 15, 20, 24, 10, 13, 7, 30, 36, 25.**
>
> **Extra exercise: remove 24, remove 20.** *(AVL tutorial)*
>
> 15, 20 cause no violation → each tree under the key just inserted or removed, after its rebalance:
>
> ```text
>     24: x = 15, RR    10          13: x = 15, LR    7: x = 20, LL
>       20                  20           20                13
>     ┌─┴─┐               ┌─┴─┐       ┌──┴──┐           ┌──┴──┐
>     15  24              15  24      13    24          10    20
>                       ┌─┘         ┌─┴─┐             ┌─┘   ┌─┴─┐
>                       10          10  15            7     15  24
>
>     30                36: x = 24, RR      25: x = 20, RL
>          13                13                   13
>       ┌──┴──┐           ┌──┴───┐            ┌───┴────┐
>       10    20          10     20           10       24
>     ┌─┘   ┌─┴─┐       ┌─┘   ┌──┴──┐       ┌─┘     ┌──┴──┐
>     7     15  24      7     15    30      7       20    30
>               └─┐               ┌─┴─┐           ┌─┘   ┌─┴─┐
>                 30              24  36          15    25  36
>
>     remove 24             remove 20: x = 15, RR
>          13                    13
>       ┌──┴───┐              ┌──┴───┐
>       10     20             10     30
>     ┌─┘   ┌──┴──┐         ┌─┘   ┌──┴──┐
>     7     15    30        7     15    36
>               ┌─┴─┐             └─┐
>               25  36              25
> ```
>
> - **inserts**:
>   - 24: at 15, NIL $-1$ vs $h(20) = 1$ → `left_rotate(15)`
>   - 13: at 15, $h(10) = 1$ vs NIL $-1$, $y = 10$ right-heavy → `left_rotate(10)`, `right_rotate(15)`
>   - 7: at 20, $h(13) = 2$ vs $h(24) = 0$ → `right_rotate(20)`
>   - 36: at 24, NIL $-1$ vs $h(30) = 1$ → `left_rotate(24)`
>   - 25: at 20, $h(15) = 0$ vs $h(30) = 2$, $y = 30$ left-heavy → `right_rotate(30)`, `left_rotate(20)`
> - **removals** (copying the predecessor):
>   - 24: 20 replaces it, 15 moves up: no violation
>   - 20: 15 replaces it → at 15, NIL $-1$ vs $h(30) = 1$, $y = 30$ **balanced** → `left_rotate(15)`
>   - with the successor instead, also valid: 25 replaces 24, then 20's only child 15 takes its place: no rotation

## 6. BSTs vs Heaps for Sorting and Search

> [!NOTE]
>
> **Q. Answer the questions below. Indicate the reason.** *(HW4, 2024 HW4)*
>
> **(a) We have seen a few different methods to obtain a sorted sequence of integers. Given an array of $\boldsymbol{N}$ elements to be sorted, what are the best- and worst-case runtimes for the following sorting methods? (The time for building a data structure should be considered.)**
>
> - **(i) Insertion Sort**
> - **(ii) Merge Sort**
> - **(iii) Heap Sort**
> - **(iv) In-order traversal of BST**
> - **(v) In-order traversal of AVL Tree**
>
> | Method | Best | Worst |
> |---|---|---|
> | (i) insertion sort | $\Theta(N)$: sorted input, 1 comparison per key | $\Theta(N^2)$: reverse-sorted, $\sum_{i=1}^{N} (i - 1) = \frac{N(N-1)}{2}$ shifts |
> | (ii) mergesort | $\Theta(N\log N)$ | $\Theta(N\log N)$: $T(N) = 2T(\frac{N}{2}) + \Theta(N)$ for every input |
> | (iii) heapsort | $\Theta(N\log N)$ | $\Theta(N\log N)$: `build_max_heap` $O(N)$ + $N - 1$ in-place rounds, $O(\log N)$ each |
> | (iv) BST: $N$ inserts + in-order | $\Theta(N\log N)$: balanced shape, inserts cost $\sum_{i=1}^{N} \lfloor \log i \rfloor$ | $\Theta(N^2)$: sorted input → path, $\sum_{i=1}^{N} (i - 1)$ |
> | (v) AVL: $N$ inserts + in-order | $\Theta(N\log N)$ | $\Theta(N\log N)$: each insert $\Theta(\log i)$ |
>
> - the in-order traversal adds $\Theta(N)$: each node once
> - (ii): master theorem, case 2: $f = \Theta(N) = \Theta(N^{\log_2 2})$
> - (iii) best: with distinct keys every input costs $\Omega(N\log N)$
>   - a descending input, already a max-heap, saves only the build's swaps
> - (iv) best: a balanced shape, from median-first order, $\sum_{i=1}^{N} \lfloor \log i \rfloor = \Theta(N\log N)$
>   - no shape does better: at most $2^d$ nodes have depth $d$ → the $N$ depths sum to $\Omega(N\log N)$
> - (v): every AVL insert costs $\Theta(\log i)$: its walk ends at a NIL
>   - ==each step down lowers the height by $\le 2$== → every NIL lies at depth $\ge \frac{h + 1}{2}$
>
> **(b) You are given a list of $\boldsymbol{N}$ numbers and you like to design a sorting algorithm that uses BSTs. In particular, you construct a corresponding BST by inserting the keys of the list one by one, and then output the nodes using an in-order traversal of the tree. Then the complexity is**
>
> a) $\Theta(N)$
>
> b) $\Theta(N \log N)$
>
> **c) $\boldsymbol{\Theta(N^2)}$**: an upper bound must hold for **every** list, a lower bound needs **one** list of each size:
>
> - $O(N^2)$: insert $i$ walks $\le i - 1$ nodes → every list takes $\le \sum_{i=1}^{N} (i - 1) = \frac{N(N-1)}{2}$
> - $\Omega(N^2)$: a sorted list makes the BST a path, insert $i$ walks exactly $i - 1$ nodes
> - b) ❌: the sorted list breaks $O(N\log N)$; $\Theta(N\log N)$ is only the best case, (a)(iv)
>
> **(c) Suppose that in (b) you use a balanced BST instead. Then the complexity is**
>
> a) $\Theta(N)$
>
> **b) $\boldsymbol{\Theta(N \log N)}$**
>
> c) $\Theta(N^2)$
>
> $N$ inserts of $O(\log N)$ each + an $O(N)$ traversal, and no comparison sort beats the $\Omega(N\log N)$ lower bound.
>
> **(d) We have $\boldsymbol{N}$ keys already stored as a Max-Heap and as an AVL tree. Since both have a maximum depth of $\boldsymbol{O(\log N)}$, searching if $\boldsymbol{k}$ is in the set of keys takes the same time complexity (T/F).**
>
> ❌:
>
> - AVL tree: one path, $O(\log N)$
> - max-heap: orders only parent $\ge$ children, so $k <$ a node's key doesn't tell which child holds $k$
>   - both subtrees are searched: $\Theta(N)$
>   - e.g. $k$ absent and below every key: all $N$ nodes checked
>
> **(e) A Max-heap captures the same information as a balanced BST regarding the ordering of the keys of the nodes (T/F).**
>
> ❌:
>
> - max-heap: each node $\ge$ its descendants, siblings unordered
>   - e.g. $[3, 1, 2]$ and $[3, 2, 1]$ are both max-heaps of $\{1, 2, 3\}$
> - BST: left subtree $\le$ node $\le$ right subtree at every node → the in-order traversal gives the total order
>
> **(f) Outputing the keys in increasing order from a given Min-Heap and a balanced BST take the same time complexity (T/F).**
>
> ❌:
>
> - balanced BST: in-order traversal, $\Theta(N)$
> - min-heap: $N$ calls of `extract_min()`, $\Theta(N\log N)$
>   - no heap method is faster: a heap is built in $O(N)$
>   - so a faster sorted output would sort in $o(N\log N)$ comparisons

## 7. Interval Trees

### 7.1 Overlap Queries

- **Goal**: maintain a **dynamic set of intervals**, such as time intervals.
- **Query**: for a given query interval $i$, find **an** interval in the set that **overlaps** $i$, or report none.
- $i = [\text{low}[i], \text{high}[i]]$, closed: two intervals overlap unless one lies entirely left of the other:

$$
i \text{ and } j \text{ overlap} \iff \text{low}[i] \le \text{high}[j] \ \text{ and } \ \text{low}[j] \le \text{high}[i]
$$

```text
         ├────────┤ [7,10]
   ├─────────────────┤ [5,11]          ├─────┤ [17,19]
├───────────┤ [4,8]              ├────────┤ [15,18]   ├──┤ [22,23]
4  5  6  7  8  9  10 11 12 13 14 15 16 17 18 19 20 21 22 23
```

The slides' six intervals: a query $[14,16]$ meets only $[15,18]$, a query $[12,14]$ none.

- Brute force: test all $n$ intervals, $O(n)$.
- A BST keyed on the **start** alone fails on **long intervals**:
  - root $[60,65]$, left $[30,35]$ above $[0,100]$, right $[200,205]$
  - the query $[90,95]$ goes right ($90 > 60$), then left to NIL, missing $[0,100]$
- A start time doesn't tell **how far an interval extends** → store each subtree's furthest end, $m$.

### 7.2 Augmentation: Max High Endpoint

- ==**Augmentation methodology**==, applied:
  1. **choose an underlying data structure**: a balanced BST **keyed on the low (left) endpoint**
     - AVL, or the slides' red-black tree
  2. **determine additional information** to store, in each node $x$:
     - its interval
     - ==**$\boldsymbol{m(x)}$**== = the **largest value in the subtree rooted at $\boldsymbol{x}$**, **among the right endpoints of the intervals**
  3. **verify that it can be maintained** for modifying operations
  4. **develop new operations** that use it: `interval_search`

$$
m(x) = \max\big(\text{high}[x],\ m(\text{left}[x]),\ m(\text{right}[x])\big), \qquad m(\text{NIL}) = -\infty
$$

```text
                [17,19]:23
          ┌─────────┴─────────┐
      [5,11]:18           [22,23]:23
   ┌──────┴───────┐
[4,8]:8       [15,18]:18
             ┌────┘
         [7,10]:10
```

`[low,high]:m`, in-order = sorted by the low endpoint.

> - This tree is a red-black tree: as an AVL tree its root would violate ($h = 2$ vs $0$).
> - The search below needs only the BST order and $m$.

> [!NOTE]
>
> **Q. Compute $\boldsymbol{m[x]}$ bottom-up for every node: root $\boldsymbol{[30, 40]}$, children $\boldsymbol{[10, 55]}$ and $\boldsymbol{[60, 65]}$, and $\boldsymbol{[50, 70]}$ the left child of $\boldsymbol{[60, 65]}$.** *(pre-lecture)*
>
> Leaves: $m = 55$ and $70$ → $m([60, 65]) = \max(65, 70) = 70$ → root: $m([30, 40]) = \max(40, 55, 70) =$ **70**.

### 7.3 Maintaining $m$

- **Insert**: walk down as in a BST, **fixing $\boldsymbol{m}$ on the way down**:
  - each node $x$ on the path: $m(x) \leftarrow \max\big(m(x), \text{high}[\text{new}]\big)$
  - the new leaf: $m = \text{high}[\text{new}]$
- **Rotations**: only the two rotated nodes get new subtrees → **fixup $\boldsymbol{= O(1)}$ per rotation**.
  - recompute their $m$ from their children, the lower one first
- **Total insert time $\boldsymbol{O(\log n)}$**, and **delete is similar**: recompute $m$ on the path up.

```text
    [11,15]:30                   [6,20]:30
    ┌───┴────┐    right_rotate   ┌───┴────┐
[6,20]:30   c:19  ───────────►  a:30  [11,15]:19
 ┌──┴──┐                               ┌──┴──┐
a:30  b:14                            b:14  c:19
```

`right_rotate([11,15])`:

- $[11,15]$ keeps only $b$ and $c$ → $m = \max(15, 14, 19) = 19$
- the new top $[6,20]$: $m = \max(20, 30, 19) = 30$

- In the AVL code:
  - the node holds its interval
  - `AVL_insert` compares `low` and creates `Node(low, high)`
  - the 2-children delete copies the whole interval: `key`, `low`, `high`
  - `update` also recomputes $m$ → `left_rotate`, `right_rotate` and `rebalance` keep $m$ right unchanged:

```python
class Node:                                      # interval-tree node, keyed on low
    def __init__(self, low, high):
        self.key, self.low, self.high = low, low, high
        self.left = self.right = None
        self.height, self.m = 0, high            # a leaf: m = high

def get_m(node):
    return node.m if node else float("-inf")     # m(NIL) = -inf

def update(node):                                # interval tree: height and m
    node.height = 1 + max(get_height(node.left), get_height(node.right))
    node.m = max(node.high, get_m(node.left), get_m(node.right))
```

### 7.4 Interval Search

- **Key idea: recurse on a single subtree**.
- **Potential problem**: choosing a subtree without an overlap while the other subtree has one.

```python
def interval_search(root, i):                    # i = (low, high)
    x = root
    while x and (i[0] > x.high or x.low > i[1]): # i and x's interval don't overlap
        if x.left and i[0] <= x.left.m:          # some interval on the left reaches low(i)
            x = x.left
        else:
            x = x.right
    return x                                     # None: no interval overlaps i
```

> The slides' shorthand "go L if left[I] < m" needs $\le$:
>
> - with $\text{low}[I] = m$, the interval ending at $m$ touches $I$
> - root $[10,12]$, left child $[1,5]$, $I = [5,6]$: "$<$" goes right and returns NIL

| $\boldsymbol{x}$ | `interval_search([14,16])` | `interval_search([12,14])` |
|---|---|---|
| $[17,19]$ | ❌, $14 \le m = 18$ → left | ❌, $12 \le 18$ → left |
| $[5,11]$ | ❌, $14 > m = 8$ → right | ❌, $12 > 8$ → right |
| $[15,18]$ | ✅ → return $[15,18]$ | ❌, $12 > m = 10$ → right |
| NIL | | return NIL: **no interval overlaps $\boldsymbol{[12,14]}$** |

❌ / ✅: whether $x$'s interval overlaps the query, $m = m(\text{left}[x])$.

### 7.5 Analysis and Listing All Overlaps

- Time **$\boldsymbol{O(h) = O(\log n)}$**: `interval_search` follows a simple path down the tree.
  - constant work at each level
- **List all** overlapping intervals:
  1. search, list, delete, repeat until the search returns NIL
  2. insert them all again at the end
- $k$ = the total number of overlapping intervals: $k + 1$ searches, $k$ deletions, $k$ insertions → **$\boldsymbol{O(k\log n)}$**.
- ==**Output-sensitive**== bound: it depends on the size $k$ of the output.

> Best known: $O(k + \log n)$, with other structures.

### 7.6 Correctness

- query $i = [a, b]$, current node $x$
- $L$, $R$: the intervals in $x$'s left and right subtrees, $m(L) = m(\text{left}[x])$
- **solution**: an interval that overlaps $i$
- **Claim: taking only 1 of the 2 children is always safe**: the search ends at a solution, or at NIL when none exists.

*Proof.*

**Case 1**
$$
\begin{aligned}
\text{goes right} \iff\ & \text{①}\ \text{left}[x] = \text{NIL}, \text{ or}\\
& \text{②}\ m(L) < a\\
\iff\ & \text{high}[j] \le m(L) < a \quad \forall j \in L\\
\implies\ & \text{no solution in } L
\end{aligned}
$$

**Case 2**
$$
\begin{aligned}
\text{goes left} \iff\ & m(L) \ge a\\
\iff\ & \exists\, j \in L \text{ s.t. } \text{high}[j] = m(L) \ge a\\
\text{no solution in } L \implies\ & \text{low}[j] > b && (j \cap i = \emptyset)\\
\implies\ & \forall r \in R:\ \text{low}[r] \ge \text{low}[x] \ge \text{low}[j] > b && \text{(BST order)}\\
\implies\ & \text{no solution in } R
\end{aligned}
$$

> [!NOTE]
>
> **Q. Search for some matching with $\boldsymbol{I = [8, 12]}$; $\boldsymbol{m = 14 > 8}$. Suppose the alg chooses $\boldsymbol{L}$: can it be the wrong choice?**
>
> **Wrong choice: there is no matching on $\boldsymbol{L}$, and there is a matching on $\boldsymbol{R}$.** *(slide question)*
>
> ❌, case 2 with $I = [8, 12]$ and $J$ = the interval in $L$ ending at $m = 14$:
>
> $$
> \begin{aligned}
> \text{no matching in } L \implies\ & \text{low}[J] > 12\\
> \implies\ & \forall r \in R:\ \text{low}[r] \ge \text{low}[x] \ge \text{low}[J] > 12\\
> \implies\ & \text{no matching in } R
> \end{aligned}
> $$

> [!NOTE]
>
> **Q. Insert: $\boldsymbol{[15,17]}$: don't insert in LST. correct? $\boldsymbol{[5,6]}$: insert in LST. correct?** *(slide question)*
>
> ```text
>                    [12,14]:24
>             ┌──────────┴──────────┐
>         [8,10]:11             [18,20]:24
>        ┌────┴────┐          ┌─────┴─────┐
>     [1,4]:4  [9,11]:11  [13,16]:16  [19,24]:24
> ```
>
> ```text
>     ├────────┤           ├─────┤     ├─────┤ root      ├─────┤
>                             ├─────┤     ├────────┤        ├──────────────┤
>                 ├──┤ [5,6]                    ├─────┤ [15,17]
>     1  2  3  4  5  6  7  8  9  10 11 12 13 14 15 16 17 18 19 20 21 22 23 24
> ```
>
> Both ✅: before a new interval is booked, `interval_search` looks for an overlap.
>
> - LST = the root's left subtree, $m = 11$
> - **$\boldsymbol{[15,17]}$**: $15 > 11$ → every LST interval ends before 15: skipping the LST is safe
>   - right: $[18,20]$ ❌
>   - $15 \le m = 16$ → $[13,16]$ ✅: a conflict
> - **$\boldsymbol{[5,6]}$**: $5 \le 11$ → into the LST
>   - $[8,10]$ ❌, $5 > m = 4$ → $[9,11]$ ❌, its children NIL → NIL
>   - NIL is right: $[9,11]$, the interval reaching $m = 11$, starts at $9 > 6$
>   - and the whole right subtree starts at $\ge 12$ → $[5,6]$ is free
> - Inserting them afterwards follows the keys, $m$ fixed on the way down:
>   - $[15,17]$ goes right: $15 > 12$
>   - $[5,6]$ left: $5 < 12$
