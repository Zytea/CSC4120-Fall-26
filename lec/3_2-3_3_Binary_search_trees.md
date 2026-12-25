# Lec 3.2–3.3: Data Structures and Binary Search Trees

## Exam Facts

- **Data structure**: algorithms for storing and retrieving information:
  - **updates**: `insert(x)`, `delete(x)`
  - **queries**: `min()`, `max()`, `find(x)`
- **ADT vs data structure**:
  - **ADT** = values + operations, the **what**
  - a data structure = an algorithm per operation, the **how**

  → one ADT, different data structures, and **trade-offs: prioritize the most frequent operations**

- **Runway reservation**, $R$ = the future landing times, $n = \lvert R \rvert$:

  $$
  t \text{ valid} \iff t \ge \text{now},\quad \operatorname{pred}(t) \le t - 3,\quad \operatorname{succ}(t) \ge t + 3
  $$

  - sorted Python list:
    - `insert` $\Theta(n\log n)$: scan + re-sort
    - `land` $\Theta(n)$: `R[1:]` copies
  - `insert` and the 3-minute check, by structure:

| Structure | `insert` | pred/succ of the inserted key |
|---|---|---|
| sorted linked list | $O(n)$ | $O(1)$ |
| sorted array | $O(n)$ | $O(1)$ |
| heap | $O(\log n)$ | $O(n)$ |
| **balanced BST** | $O(\log n)$ | $O(\log n)$ |

- **BST property**: left subtree $\le \text{key}[x] \le$ right subtree → **in-order traversal = sorted order**, $\Theta(n)$.
- `find`, `find_min`, `find_max`, `insert`, `next_larger`, `delete`: **one root-to-leaf walk, $\boldsymbol{O(h)}$**, which is **$\boldsymbol{O(\log n)}$ only on a balanced BST**:

  $$
  \begin{gathered}
  O(h) = \begin{cases} O(\log n) & \text{balanced, e.g. AVL: } h = \Theta(\log n)\\ O(n) & \text{a path, e.g. sorted inserts: } h = n - 1\end{cases}\\
  \operatorname{next\_larger}(x) = \begin{cases}\min(\text{right}[x]) & \text{right}[x] \ne \text{NIL}\\ \text{the lowest ancestor } y \text{ with } x \in \text{left}[y] & \text{otherwise}\end{cases}\\
  \operatorname{delete}(x) = \begin{cases}\text{its child, or NIL, takes } x\text{'s place} & \le 1 \text{ child}\\ \text{key}[x] \leftarrow \text{key}[y], \text{ then } \operatorname{delete}(y) & 2 \text{ children},\ y = \min(\text{right}[x])\end{cases}
  \end{gathered}
  $$

  - no such ancestor → NIL: $x$ is the max
  - $y$ has **no left child** → $\operatorname{delete}(y)$ is the first case
  - **sorted list → balanced BST in $\boldsymbol{\Theta(n)}$**: the middle key as the root, recurse on the halves, $h = \lfloor \log n \rfloor$
  - **merge any 2 BSTs** into a balanced one: in-order + merge + build, $O(n)$
- **Augmentation**: a field computable from the node and its 2 children → **$\boldsymbol{O(1)}$ per touched node**, every operation stays $O(h)$:

| Field | Recurrence | Gives, in $\boldsymbol{O(h)}$ |
|---|---|---|
| $\mathrm{size}(x)$ | $\mathrm{size}(\text{left}) + \mathrm{size}(\text{right}) + 1$ | `rank`, the count in $[t_1, t_2]$, `select(i)` |
| $\mathrm{aug}(x)$ | $\mathrm{aug}(\text{left}) + \mathrm{aug}(\text{right}) + \mathrm{has\_space}(x)$ | the next landing slot $z + 3$, $z$ = the first key $> t - 3$ with a space |

- **Rank** of node $x$, one walk up:

  $$
  \operatorname{rank}(x) = \mathrm{size}(\text{left}[x]) + 1 + \sum_{y:\ x \in \text{right}[y]} \big(\mathrm{size}(\text{left}[y]) + 1\big)
  $$

- **Space flag**, whether $\text{key}[x] + 3$ is a valid landing time:

  $$
  \mathrm{has\_space}(x) = \begin{cases} 1 & x = \max \text{ or } \operatorname{succ}(x) - \text{key}[x] \ge 6\\ 0 & \text{otherwise} \end{cases}
  $$
  
- Listing the keys in $[t_1, t_2]$ needs no field: pruned in-order, **$\boldsymbol{O(k + h)}$**.

| $\boldsymbol{\Theta}$ cost | Sorted linked list | Linear array | Sorted array | Heap | AVL | vEB, keys $\boldsymbol{< u}$ |
|---|---|---|---|---|---|---|
| `insert` | $n$ | $1$ | $n$ | $\log n$ | $\log n$ | $\log\log u$ |
| `delete` | $n$ | $n$ | $n$ | $\log n$ at its index, $n$ from a key | $\log n$ | $\log\log u$ |
| `find` | $n$ | $n$ | $\log n$ | $n$ | $\log n$ | $\log\log u$ |
| `min` | $1$ | $n$ | $1$ | $1$ | $\log n$ | $1$ |
| `extract_min` | $1$ | $n$ | $1$ | $\log n$ | $\log n$ | $\log\log u$ |
| `predecessor`, `successor` of a key | $n$ | $n$ | $\log n$ | $n$ | $\log n$ | $\log\log u$ |

| Question | Method |
|---|---|
| cost of the sorted-list runway code | `insert`: conflict scan $\Theta(n)$ + re-sort $\Theta(n\log n)$<br>`land`: `R[1:]` copies, $\Theta(n)$ |
| pred and succ of $t$ in a given structure | sorted list or array: the neighbors of $t$'s spot<br>heap: a scan, $\Theta(n)$<br>BST: pred = the last node where $t$'s search goes right<br>succ = the last where it goes left, $O(h)$ |
| draw the BST of an insertion order | each key walks down from the root and attaches where it falls off<br>$O(h)$ per key |
| pre-, in-, post-order of a drawn tree | the node before, between or after its subtrees, recursively<br>in-order of a BST = sorted: $\Theta(n)$ |
| `next_larger(x)` on a drawn tree | $\begin{cases}\min(\text{right}[x]) & \text{right}[x] \ne \text{NIL}\\ \text{the lowest ancestor } y \text{ with } x \in \text{left}[y] & \text{otherwise}\end{cases}$, $O(h)$: one path down or up |
| `delete(x)` on a drawn tree | $\begin{cases}\text{its child, or NIL, takes } x\text{'s place} & \le 1 \text{ child}\\ \text{key}[x] \leftarrow \text{key}[y],\ \operatorname{delete}(y),\ y = \min(\text{right}[x]) & 2 \text{ children}\end{cases}$, $O(h)$ |
| cost of a BST operation | one root-to-leaf walk: $O(h) = \begin{cases} O(\log n) & \text{balanced}\\ O(n) & \text{a path, e.g. sorted inserts}\end{cases}$ |
| balanced BST from sorted keys | middle key as the root, recurse:<br>$T(n) = 2T(\frac n2) + O(1) = \Theta(n)$, $h = \lfloor\log n\rfloor$ |
| merge two BSTs into a balanced one | in-order each + merge + build: $\Theta(n)$ |
| runway operations in $O(\log n)$ | balanced BST: the check = pred and succ in one walk<br>valid iff both $\ge 3$ away<br>then insert or delete + rebalance |
| list the keys in $[t_1, t_2]$ | pruned in-order, skipping the subtrees outside: $O(k + h)$ |
| rank of node $x$ | one walk up, $O(h)$:<br>$\mathrm{size}(\text{left}[x]) + 1 + \sum_{y:\ x \in \text{right}[y]} \big(\mathrm{size}(\text{left}[y]) + 1\big)$ |
| count the keys in $[t_1, t_2]$ | $\operatorname{rank}(x_{\text{last}}) - \operatorname{rank}(x_{\text{first}}) + 1$: $O(h)$ whatever $k$ |
| $i$-th smallest key | $r = \mathrm{size}(\text{left}[x]) + 1$: $\operatorname{select}(x, i) = \begin{cases} x & i = r\\ \operatorname{select}(\text{left}[x], i) & i < r\\ \operatorname{select}(\text{right}[x], i - r) & i > r\end{cases}$, $O(h)$ |
| next valid landing slot | $y$ = the largest key $\le t$, $x$ = the smallest $> t$<br>$a$ = the first of $x$ and its ancestors reached from a left child<br>with $\mathrm{aug}(a) - \mathrm{aug}(\text{left}[a]) \ge 1$:<br>$\operatorname{next\_valid}(t) = \begin{cases} \max(T) + 3 & x = \text{NIL}\\ y + 3 & x - t \ge 3,\ \mathrm{has\_space}(y)\\ a + 3 & \mathrm{has\_space}(a)\\ \operatorname{leftmost\_space}(\text{right}[a]) + 3 & \text{otherwise} \end{cases}$<br>$\operatorname{leftmost\_space}$, node by node: $\begin{cases}\text{go left} & \mathrm{aug}(\text{left}) \ge 1\\ \text{stop here} & \mathrm{aug}(\text{left}) = 0,\ \mathrm{has\_space}\\ \text{go right} & \mathrm{aug}(\text{left}) = 0,\ \text{no space}\end{cases}$<br>one walk up and one down: $O(h)$ |
| keep $\mathrm{size}$, $\mathrm{aug}$ after an insert | $\mathrm{size} + 1$ on the path<br>$\mathrm{has\_space}$ of the new node and of its predecessor<br>then $\mathrm{aug}$ up the path: $O(1)$ per node, $O(h)$ |
| choose a structure for given operations | the $\Theta$ cost table, prioritizing the most frequent operations |

## 1. Data Structures and ADTs

- ==**Data structure**==: a collection of algorithms for **storing and retrieving** information.
  - ==**updates**==: the operations that **store** information, e.g. `insert(x)`, `delete(x)`
  - ==**queries**==: the operations that **retrieve** information, e.g. `min()`, `max()`, `find(x)`
- Each element has a ==**key**==, used to organize and find it, plus associated data, which the examples omit.
- ==**Abstract data type (ADT)**==: an interface specification.
  - a class of objects whose logical behavior is defined by a set of **values** and a set of **operations**

| | ADT | Data structure |
|---|---|---|
| Specifies | **what**: the allowed operations on the stored data | **how**: a specific algorithm for each operation |
| Example | priority queue | heap, sorted array, AVL tree |

- **ADTs are implemented by different data structures.**
- More ADTs:
  - List: `get(int index)`, `insert()`, `remove()`
  - Stack: `push()`, `pop()`, `peek()`
  - Queue: `enqueue()`, `dequeue()`, `peek()`
- **Priority queue** (ADT), min version, highest priority = **lowest key**:
  - `insert(S, x)`, `min(S)`, `extract_min(S)`, `decrease_key(S, x, k′)` ($k'$ below $x$'s key)
  - implemented by a heap, a sorted array or an AVL tree

## 2. The Runway Reservation Problem

### 2.1 Problem

- A single runway with reservations for landings: keep the set $R$ of **future landing times**, $n = \lvert R \rvert$.
- Operations:
  1. **request to land at $\boldsymbol{t}$**: add $t$ to $R$ if $t$ is not past and no other landing is scheduled within **$\boldsymbol{< 3}$ minutes** of $t$
  2. **land**: the next plane is the min of $R$, whose reservation is removed when it lands
- **A new requirement**: the 3-minute check uses `predecessor(x)` and `successor(x)`, the nearest times on both sides of $t$:

$$
t \text{ valid} \iff t \ge \text{now},\quad \operatorname{pred}(t) \le t - 3,\quad \operatorname{succ}(t) \ge t + 3
$$

- A missing $\operatorname{pred}(t)$ or $\operatorname{succ}(t)$ never conflicts.
- ==**Predecessor/successor ADT**==: `insert(x)`, `delete(x)`, `predecessor(x)` = the next smaller key, `successor(x)` = the next larger key.

$R = (41, 46, 49, 56)$, now $= 37$:

| Request $\boldsymbol{t}$ | Check | |
|---|---|---|
| 44 | $46 - 44 = 2 < 3$: 46 is in $R$ | ❌ |
| 53 | $53 - 49 = 4 \ge 3$, $56 - 53 = 3 \ge 3$ | ✅ |
| 20 | $20 < 37$: already past | ❌ |

### 2.2 Sorted Python List

- The very simple algorithm: keep $R$ as a **sorted list**, in Python a variable-size array.

```python
now, R = 37, []                            # R: the landing times, sorted

def insert(t):
    global R
    if t < now:
        return "error"
    for i in range(len(R)):                # check for conflict
        if abs(t - R[i]) < 3:
            return "error"
    R.append(t)                            # if OK, append and re-sort
    R = sorted(R)

def land():
    global R
    t = R[0]                               # find and remove the minimum
    if t != now:
        return "error"
    R = R[1:]
```

> [!NOTE]
>
> **Q. For the sorted-list algorithm above:** *(slide question, runway reading)*
>
> - **What is the complexity of this algorithm?**
>
>   - `insert(t)`: **$\boldsymbol{\Theta(n \log n)}$**: conflict scan $\Theta(n)$, append $O(1)$, re-sort $\Theta(n \log n)$ with a general sort such as mergesort
>   - `land`: **$\boldsymbol{\Theta(n)}$**: `R[0]` is $O(1)$, but `R[1:]` copies the other $n - 1$ times
>
> - **Can we do better?**
>
>   ✅:
>
>   - inserting $t$ at its sorted place, e.g. in a sorted linked list, costs **$\boldsymbol{\Theta(n)}$**
>   - a balanced BST does every operation in **$\boldsymbol{O(\log n)}$**

### 2.3 Sorted Linked List, Sorted Array, Heap or BST

- `insert(53)` and the 3-minute check, i.e. pred/succ of 53, in each structure:

| Structure | `insert(53)` | pred/succ of 53 |
|---|---|---|
| Sorted linked list<br>41 → 46 → 49 → 56 | **find the spot: $\boldsymbol{O(n)}$**, walk from the head: $41, 46, 49 < 53 < 56$<br>splice it in: $O(1)$, relink 2 pointers, nothing shifts | its neighbors, already linked: **$\boldsymbol{O(1)}$** |
| Sorted array<br>41 46 49 56 60 | find the spot: $O(\log n)$, binary search<br>**shift everything after it: $\boldsymbol{O(n)}$** | `a[i-1]`, `a[i+1]`, adjacent slots: **$\boldsymbol{O(1)}$** |
| Heap, partially sorted<br>41 49 46 63 56 60 | append as a new leaf, sift up: $46 \le 53$, stays<br>**$\boldsymbol{O(\log n)}$**: one root-to-leaf path | **$\boldsymbol{O(n)}$**: no left-right order, 49 sits before 46 → scan |
| **Balanced BST** | one root-to-leaf walk, 3 comparisons: **$\boldsymbol{O(\log n)}$** | on (or just off) the search path: **$\boldsymbol{O(\log n)}$** |

```text
 min-heap after insert(53)          balanced BST after insert(53)
           41                               49
        /      \                          /     \
     49          46                     46         60
    /  \        /  \                   /          /  \
  63    56    60    53               41          56   63
                                                /
 array: 41 49 46 63 56 60 53                   53
```

- heap: 53 joins as the last leaf, below 46
- BST: $53 > 49$ right, $53 < 60$ left, $53 < 56$ left
  - $\operatorname{pred}(53) = 49$: the last right turn
  - $\operatorname{succ}(53) = 56$: the last left turn

- Other options:
  - unsorted list or array: the 3-minute check scans, $O(n)$
  - Python set or dictionary: `insert` $O(1)$, but no order → the check takes $\Omega(n)$
  - integer times in $[0, M]$: an array $A[0..M]$ indexed by time, $A[t] = \mathbf 1\{t \text{ reserved}\}$
    - `insert` and the check $O(1)$, but useless for arbitrary-precision times
- Every option is fast at one thing and slow at the other:
  - sorted list and array: fast `predecessor`/`successor`, slow `insert`
  - heap: fast `insert`, slow `predecessor`/`successor`
- **Need: fully sorted lists that allow fast insertion → need balanced BSTs!**
  - both $O(\log n)$, **but only if the tree stays** ==**balanced**==: height $h = O(\log n)$

### 2.4 Range Queries

- Basic operations: `insert(x)`, `find_min()`, `delete_min()`, `predecessor(x)`, `successor(x)`.
- Additional: given $t_1 < t_2$, **find**, or **count**, the scheduled landing times in $[t_1, t_2]$.
- **Which is the appropriate data structure? Binary search trees!**

## 3. Binary Search Trees

### 3.1 Definition

- Fast insertion must **find the place** and **insert** in $O(\log n)$ each.
  - no linear structure can → a **branching structure that encodes the ordering**
- Each node $x$ stores:
  - $\text{key}[x]$: its value
  - $\text{left}[x]$, $\text{right}[x]$: pointers to its children, NIL (`None`) if absent
  - $p[x]$: a pointer to its parent, NIL for the ==**root**==

```python
class Node:
    def __init__(self, key, p=None):
        self.key, self.p = key, p          # key[x], p[x]
        self.left = self.right = None      # left[x], right[x]
```

- ==**BST property**==, for every node $x$:
  - every key $y$ in the **left** subtree of $x$: $y \le \text{key}[x]$
  - every key $y$ in the **right** subtree of $x$: $y \ge \text{key}[x]$
- This **local** property, applied everywhere, gives a **global ordering**.
- **Tree terms**:
  - ==**depth**== of a node: # edges from the root to it
  - ==**leaf**==: a node without children
  - ==**height**== of a node: # edges from it down to the deepest leaf of its subtree, 0 for a leaf
  - **height of a tree** $h$ = the height of its root = its maximum depth

```text
      10         depth 0   height(10) = 3 = h
    /    \
   5      12     depth 1   height(5) = 2, height(12) = 0
  / \
 1   6           depth 2   height(1) = 0, height(6) = 1
      \
       7         depth 3   height(7) = 0
```

The running example: inserting 10, 12, 5, 1, 6, 7 in this order grows this tree.

### 3.2 Traversals

- ==**Traversal**==: a recursive way to output all the nodes of a tree:
  - ==**pre-order**==: node, left subtree, right subtree
  - ==**in-order**==: left subtree, node, right subtree
  - ==**post-order**==: left subtree, right subtree, node

```text
       F          pre-order:    F B A D C E G I H
     /   \        in-order:     A B C D E F G H I
   B       G      post-order:   A C E D B H I G F
  / \       \
 A   D       I
    / \     /
   C   E   H
```

> Walk around the tree counterclockwise from the root's left side, and list each node:
>
> - pre-order: when passing its left side
> - in-order: below it
> - post-order: on its right side

- **Key fact: an in-order traversal of a BST outputs the keys in sorted order.**
  - by induction on the tree:
    - in-order of the left subtree $\le \text{key}[x] \le$ in-order of the right subtree
    - both are already sorted
  - **$\boldsymbol{\Theta(n)}$**: each node is visited once

```python
def inorder(x, out):                       # left subtree, node, right subtree
    if x:
        inorder(x.left, out)
        out.append(x.key)
        inorder(x.right, out)
```

### 3.3 Find, Min, Max and Insert

- **All of them: one walk from the root, following the BST property** → **$\boldsymbol{O(h)}$**.

```python
def find(x, k):                            # node with key k in x's subtree; None if absent
    if x is None or k == x.key:
        return x
    if k < x.key:
        return find(x.left, k)
    return find(x.right, k)

def find_min(x):                           # keep going left; find_max: keep going right
    while x.left:
        x = x.left
    return x
```

- `find(6)`: $6 < 10$ → left, $6 > 5$ → right, found.
- Min = 1, max = 12 in the running example.
  - the min has **no left child**, but it may have a right child: it need not be a leaf
- `insert(k)`: walk down exactly like `find`, and where the walk **falls off the tree** (reaches NIL), attach the new node as a leaf.

```python
def insert(x, k, p=None):                  # insert key k into x's subtree; returns its root
    if x is None:
        return Node(k, p)                  # fell off the tree: attach the new leaf here
    if k < x.key:
        x.left = insert(x.left, k, x)
    else:
        x.right = insert(x.right, k, x)
    return x
```

- `insert(8)`: $8 < 10$, $8 > 5$, $8 > 6$, $8 > 7$ → a new leaf as the right child of 7.

> [!NOTE]
>
> **Q. Build the BST from the sequence of insertions 10, 1, 9, 8, 7, 11** *(BST tutorial)*
>
> ```text
>             10
>           /    \
>          1      11
>           \
>            9
>           /
>          8
>         /
>        7
> ```
>
> - each key walks down from 10 and attaches where it falls off, e.g. 7: $7 < 10$, $7 > 1$, $7 < 9$, $7 < 8$ → left of 8
> - height 4 for 6 keys: the **insertion order**, not only the set of keys, decides the shape

### 3.4 Successor and Predecessor

- ==**`next_larger(x)`**== = the ==**successor**== of $x$: the node with the next larger key = the next node in in-order.
- `next_smaller(x)` = the ==**predecessor**==, the mirror image:

  $$
  \begin{gathered}
  \operatorname{next\_larger}(x) = \begin{cases}\min(\text{right}[x]) & \text{right}[x] \ne \text{NIL}\\ \text{the lowest ancestor } y \text{ with } x \in \text{left}[y] & \text{otherwise}\end{cases}\\
  \operatorname{next\_smaller}(x) = \begin{cases}\max(\text{left}[x]) & \text{left}[x] \ne \text{NIL}\\ \text{the lowest ancestor } y \text{ with } x \in \text{right}[y] & \text{otherwise}\end{cases}
  \end{gathered}
  $$

- No such ancestor → NIL: $x$ is the max (the min for `next_smaller`).
- Case 2 on a drawing: **climb while $\boldsymbol{x}$ is a right child**, then one step up: $y$ (`next_smaller`: while a left child).
- **$\boldsymbol{O(h)}$**: one path down (case 1) or one path up (case 2).

> [!NOTE]
>
> **Q. Substitute the `?`, `X` symbols to design a correct algorithm, with `X` = blank, `findmin` or `findmax`:** *(BST tutorial)*
>
> ```c
>     next-larger(x):
>      • If right[x] ≠ NIL then
>          return findmin(right[x])        ← X = findmin
>      • Otherwise
>          y <- p[x]
>          While y≠NIL and x=right[y] do
>            • x <- y                      ← y
>            • y <- p[y]                   ← y
>          Return y                        ← y
> ```
>
> **`X` = `findmin`, every blank = `y`**, in Python:
>
> ```python
>     def next_larger(x):                        # successor of node x; None if x is the max
>         if x.right:                            # case 1: min of the right subtree
>             return find_min(x.right)
>         y = x.p                                # case 2: climb while x is a right child
>         while y and x is y.right:
>             x = y
>             y = y.p
>         return y                               # first ancestor reached from a left child
> ```

> [!NOTE]
>
> **Q. `next-larger(5)`, `next-larger(7)`, `next-larger(1)`: 3 cases to consider!** *(BST tutorial)*
>
> ```text
>               10
>             /    \
>            5      12
>           / \
>          1   6
>             / \
>           5.5  7
>           /
>         5.3
> ```
>
> - `next_larger(5)` = **5.3**: case 1, the min of 5's right subtree: 6 → 5.5 → 5.3
> - `next_larger(7)` = **10**: case 2, climbing: 7 and 6 are right children (keep going), 5 is a left child (stop) → its parent 10
> - `next_larger(1)` = **5**: case 2, at once: 1 is a left child → its parent 5

### 3.5 Deletion

> [!NOTE]
>
> **Q. Deletions: deletion of internal nodes is more tricky.**
>
> **Delete 5. Exercise: think of a general algorithm** *(BST tutorial)*
>
> ```text
>      before: delete(5)         after
>                  10                        10
>                /    \                     /   \
>               5       12               5.3      12
>             /    \                   /     \
>           1        6                1        6
>          / \      / \              / \      / \
>        0.5  2   5.5  7           0.5  2   5.5  7
>                 /                         /
>               5.3                       5.4
>                 \
>                 5.4
> ```
>
> $$
> \operatorname{delete}(x) = \begin{cases}\text{its child, or NIL, takes } x\text{'s place} & \le 1 \text{ child}\\ \text{key}[x] \leftarrow \text{key}[y], \text{ then } \operatorname{delete}(y) & 2 \text{ children},\ y = \min(\text{right}[x])\end{cases}
> $$
>
> - $y$ = `next_larger(x)`:
>
>   $$
>   \begin{aligned}
>   y \text{ is the leftmost node of } \text{right}[x] \implies\ & \boldsymbol{y} \textbf{ has no left child}\\
>   \implies\ & \operatorname{delete}(y) \text{ is the first case}
>   \end{aligned}
>   $$
>
> - $y = \max(\text{left}[x])$, with no right child, works symmetrically
>
> ```python
> def delete(root, x):                       # remove node x; returns the root
>     if x.left and x.right:                 # 2 children:
>         y = find_min(x.right)              #   y = next_larger(x): no left child
>         x.key = y.key                      #   y takes x's place (its key moves up)
>         x = y                              #   then remove y's old node
>     c = x.left or x.right                  # 0 or 1 child: c takes x's place (right[y] for y)
>     if c:
>         c.p = x.p
>     if x.p is None:
>         return c
>     if x is x.p.left:
>         x.p.left = c
>     else:
>         x.p.right = c
>     return root
> ```
>
> - delete 5: $y = \min(\text{right}[5]) = 5.3$
>   1. 5.3 into 5's node
>   2. $\operatorname{delete}(5.3)$: its child 5.4 takes its place, under 5.5
> - delete 50, the tutorial's tricky case: $y = 60 \ne \text{right}[50] = 80$
>   1. 60 into 50's node
>   2. $\operatorname{delete}(60)$: its child 63 takes its place, under 65
>
>   ```text
>   before: delete(50)        after
>           50                        60
>         /    \                    /    \
>       30      80                30      80
>      /  \    /  \              /  \    /  \
>     20  40  65  90            20  40  65  90
>            /                         /
>          60                        63
>            \
>             63
>   ```
> - **$\boldsymbol{O(h)}$**: finding $y$ is one walk down

### 3.6 Height Decides the Cost

> [!NOTE]
>
> **Q. We have seen insertion, deletion(?), search, `findmin`, etc.** *(BST tutorial)*
>
> ```text
>      balanced: h = O(log n)             skewed: h = n − 1
>           10                            1
>         /    \                           \
>        5      12                          5
>       / \                                  \
>      1   6                                  6
>                                              \
>                                               7
>                                                \
>                                                 10
>                                                   \
>                                                    12
> ```
>
> - **How much time does any of this take?**
>
>   **$\boldsymbol{O(h)}$ in the worst case, for all of them**: every operation walks a single root-to-leaf path
>
>   → **the height really matters**
>
> - **After we insert $\boldsymbol{n}$ elements, what is the worst possible BST height?**
>
>   **$\boldsymbol{n - 1}$**: inserting 1, 5, 6, 7, 10, 12 in **sorted order** makes a path
>
>   → **worst case $\boldsymbol{O(n)}$ per operation**, so still $O(n)$ for the runway operations
>
> - **How to remedy that?**
>
>   **Balanced BSTs**: keep $h = O(\log n)$ at all times, spending no more than $O(\log n)$ per operation, e.g. AVL trees

> [!NOTE]
>
> **Q. For each of the following questions, circle either T (True) or F (False). There is no penalty for incorrect answers. Add a simple 2-line explanation that justifies your answer.**
>
> **(i) Inserting an element into a binary search tree of size $\boldsymbol{n}$ always takes $\boldsymbol{O(\log n)}$ time.** *(2021 midterm)*
>
> ❌: an insert takes $O(h)$, and an unbalanced BST can be a path, $h = n - 1$
>
> → inserting past its deepest leaf takes $\Theta(n)$

### 3.7 Balanced BSTs from Sorted Lists

> [!NOTE]
>
> **Q. Build a balanced binary search tree from a sorted list in $\boldsymbol{O(n)}$ time. This time, by balanced binary search tree we mean that its height is $\boldsymbol{O(\log n)}$.**
>
> **Note that, given a list of $\boldsymbol{n}$ numbers, we can build a binary search tree containing these numbers by starting with an empty tree and inserting the numbers from the list one by one into the tree. By employing appropriate rebalancing procedures, e.g. as in AVL-trees, the total time needed to build this tree will be $\boldsymbol{O(n \log n)}$. Now, assume that the elements in this list of $\boldsymbol{n}$ numbers given to you are already sorted. Show how to construct in $\boldsymbol{O(n)}$ time a binary search tree containing these numbers that is balanced.** *(HW4, 2024 HW4)*
>
> **Idea**: the middle key becomes the root, then recurse on the left half and the right half.
>
> ```python
>     def build(a, lo, hi, p=None):              # BST of the sorted keys a[lo..hi]
>         if lo > hi:
>             return None
>         mid = (lo + hi) // 2
>         x = Node(a[mid], p)                    # middle key as the root
>         x.left = build(a, lo, mid - 1, x)      # smaller half: left subtree
>         x.right = build(a, mid + 1, hi, x)     # larger half: right subtree
>         return x
> ```
>
> `build(a, 0, n - 1)` returns the root.
>
> - **BST**: $a$ is sorted, so at every call:
>   - every key left of $a[\text{mid}]$ is $\le a[\text{mid}]$
>   - every key right of it is $\ge a[\text{mid}]$
> - **Balanced**:
>
>   $$
>   \begin{aligned}
>   \text{halves of } \lfloor \frac{n-1}{2} \rfloor \text{ and } \lfloor \frac{n}{2} \rfloor \text{ keys} \implies\ & h(n) = 1 + h(\lfloor \frac{n}{2} \rfloor),\ h(1) = 0\\
>   \implies\ & \boldsymbol{h = \lfloor \log n \rfloor}
>   \end{aligned}
>   $$
>
>   - every node's subtrees differ in height by $\le 1$
> - **Cost**:
>
>   $$
>   \begin{aligned}
>   T(n) &= 2T(\frac{n}{2}) + O(1)\\
>   &= \boldsymbol{\Theta(n)} && (\text{master theorem, case 1: } f = O(1) = O(n^{\log_2 2 - \varepsilon}))
>   \end{aligned}
>   $$
>
> - Pass indices, not slices: copying the halves costs $\Theta(n)$ per level, $\Theta(n \log n)$ in total.

> [!NOTE]
>
> **Q. For each of the following questions, circle either T (True) or F (False). There is no penalty for incorrect answers. Add a simple 2-line explanation that justifies your answer.**
>
> **(j) Any two (possibly unbalanced) BSTs containing $\boldsymbol{n}$ elements each can be merged into a single balanced BST in $\boldsymbol{O(n)}$ time.**
>
> **Problem 6. Describe an efficient method to merge two balanced BSTs with $\boldsymbol{n}$ elements into a balanced BST. We expect your algorithm to run in $\boldsymbol{O(n)}$ time.** *(2021 midterm)*
>
> **(j) ✅**: the method below never uses balance: an in-order traversal costs $\Theta(n)$ whatever the shape.
>
> **Problem 6**:
>
> 1. in-order traversal of each tree → two sorted lists of $n$ keys: $O(n)$
> 2. merge the two lists, as in mergesort → one sorted list of $2n$ keys: $O(n)$
> 3. build a balanced BST from it, middle key as the root: $O(n)$, $h = \lfloor \log 2n \rfloor$
>
> ```python
> from heapq import merge
>
> def merge_bsts(r1, r2):                    # any two BSTs -> one balanced BST
>     a, b = [], []
>     inorder(r1, a)                         # 2 sorted lists: O(n)
>     inorder(r2, b)
>     c = list(merge(a, b))                  # heapq.merge of 2 sorted lists: O(n)
>     return build(c, 0, len(c) - 1)         # O(n)
> ```

## 4. Runway System on a Balanced BST

```text
        49
      /     \
    46        79
   /         /  \
 43        64    83
```

The landings 43, 46, 49, 64, 79, 83 as the keys of a balanced BST.

> [!NOTE]
>
> **Q. Explain how to implement the runway reservation system such that all operations – checking whether a request to land at time $\boldsymbol{t}$ is valid, inserting a landing time into the system, and deleting a landing time from the system – take $\boldsymbol{O(\log n)}$ time, where $\boldsymbol{n}$ is the total number of scheduled landing times in the system before the operation. Remember, a requested time $\boldsymbol{t}$ is valid if there are no scheduled landings within $\boldsymbol{< 3}$ minutes of $\boldsymbol{t}$. Give algorithms for the three operations and analyze their running time.** *(runway tutorial)*
>
> Store the landing times as the keys of a **balanced BST**, $h = O(\log n)$:
>
> - e.g. an AVL tree: it restores the balance after each insert and delete in $O(\log n)$
>
> - **Check $\boldsymbol{t}$**: walk down as if inserting $t$ → one walk: **$\boldsymbol{O(\log n)}$**
>   - $\operatorname{pred}(t)$ = the last node where the walk turned right, $\operatorname{succ}(t)$ = the last where it turned left
>   - $t$ is valid iff both are $\ge 3$ away
>
> ```python
> def pred_succ(x, t):                       # largest key <= t, smallest key > t
>     y = s = None
>     while x:
>         if x.key <= t:
>             y, x = x, x.right              # turn right: x is the best pred so far
>         else:
>             s, x = x, x.left               # turn left: x is the best succ so far
>     return y, s
>
> def valid(root, t, now):                   # no landing within < 3 minutes of t
>     y, s = pred_succ(root, t)
>     return t >= now and (y is None or t - y.key >= 3) and (s is None or s.key - t >= 3)
> ```
>
> - **Insert $\boldsymbol{t}$**: BST `insert`, then rebalance: **$\boldsymbol{O(\log n)}$**, with the 3-minute check during the same walk
> - **Delete $\boldsymbol{t}$**: BST `delete`, then rebalance: **$\boldsymbol{O(\log n)}$**
>   - a plane lands: `delete_min()`: `find_min`, then delete that node, which has no left child
> - These bounds hold **only if the tree stays balanced**.

> [!NOTE]
>
> **Q. Find scheduled landings in a predefined interval.**
>
> **Given two times $\boldsymbol{t_1}$ and $\boldsymbol{t_2}$ with $\boldsymbol{t_1 < t_2}$, give an algorithm that prints all the scheduled landing times that are (inclusively) between $\boldsymbol{t_1}$ and $\boldsymbol{t_2}$. If the total number of such landing times is $\boldsymbol{k}$, then the running time of your algorithm should be $\boldsymbol{O(k + \log n)}$.** *(runway tutorial)*
>
> **Idea**: an in-order traversal that skips every subtree lying wholly outside $[t_1, t_2]$.
>
> ```python
>     def report(x, t1, t2):                     # print the keys in [t1, t2], sorted
>         if x is None:
>             return
>         if t1 <= x.key <= t2:
>             report(x.left, t1, t2)
>             print(x.key)
>             report(x.right, t1, t2)
>         elif x.key > t2:                       # right subtree > t2: skip it
>             report(x.left, t1, t2)
>         else:                                  # x.key < t1, left subtree < t1: skip it
>             report(x.right, t1, t2)
> ```
>
> - **Correct**:
>   - it skips only subtrees with every key outside $[t_1, t_2]$
>   - it prints only keys inside, in in-order, i.e. sorted
> - **Cost**:
>
>   $$
>   \begin{aligned}
>   \text{a visited key} \notin [t_1, t_2] \implies\ & \text{it lies on the search path of } t_1 \text{ or of } t_2\\
>   \implies\ & \le 2 \text{ per level: } O(h) \text{ in total}\\
>   \text{plus the } k \text{ printed keys} \implies\ & O(k + h) = \boldsymbol{O(k + \log n)} \text{ on the balanced BST}
>   \end{aligned}
>   $$

## 5. Augmented BSTs

### 5.1 Subtree Size

- A plain BST does `find`, `insert`, `delete`, min, max, `predecessor`, `successor` in $O(h)$, but **cannot answer in $\boldsymbol{O(h)}$**:
  - which element is the $k$-th smallest?
  - how many elements are $\le x$?
  - where is the next open landing slot?

- ==**Augmentation**==: store at each node one extra field about its subtree:
  1. **pick one extra field**, something about the node's whole subtree
  2. **computable** from the node's own key and its 2 children's stored values
  3. **kept updated** in $O(1)$ extra work per node touched by an insert, a delete or a balancing step

     → every operation stays $O(h)$
- ==**Subtree size**==:

$$
\mathrm{size}(x) = \mathrm{size}(\text{left}[x]) + \mathrm{size}(\text{right}[x]) + 1, \qquad \mathrm{size}(\text{NIL}) = 0
$$

- Keep it consistent:
  - `insert`: $+1$ on every node of the search path
  - `delete`: $-1$ on the path from the removed node up to the root

```text
 before: key:size                          after insert(0)
              8:9                                8:10
            /     \                            /      \
        3:5         10:3                   3:6         10:3
       /   \            \                 /   \            \
    1:1     6:3         14:2           1:2     6:3         14:2
           /   \       /              /       /   \       /
        4:1     7:1 13:1            0:1    4:1     7:1 13:1
```

`insert(0)` walks 8 → 3 → 1: their sizes grow by 1, and the new leaf 0 gets size 1.

### 5.2 Rank and Range Counts

- ==**`rank(t)`**== = # keys $\le t$: "how many planes are scheduled to land at times $\le t$?"
  - for a node $x$: its position in sorted order
- Walk down as if searching for $t$:
  - branch **right**, or found $t$: add $\mathrm{size}(\text{left}) + 1$, the node itself and its left subtree
  - branch **left**: add nothing

$$
\operatorname{rank}(t) = \sum_{\substack{y \text{ on the search path of } t \\ \text{key}[y] \le t}} \big(\mathrm{size}(\text{left}[y]) + 1\big)
$$

```python
def size(x):
    return x.size if x else 0

def rank(x, t):                            # number of keys <= t in x's subtree
    k = 0
    while x:
        if x.key <= t:                     # branch right (or found t):
            k += size(x.left) + 1          #   x and its left subtree are <= t
            x = x.right
        else:                              # branch left: add nothing
            x = x.left
    return k

def os_rank(root, x):                      # rank of node x, bottom-up (the tutorial's OS-RANK)
    r = size(x.left) + 1                   # x and its left subtree
    y = x
    while y is not root:
        if y is y.p.right:                 # climbed from a right child:
            r += size(y.p.left) + 1        #   the parent and its left subtree
        y = y.p
    return r
```

- `rank` walks down for a key $t$, also one not in the tree.
- `os_rank` walks up from a node $x$, as the tutorial does: the same sum.
- **$\boldsymbol{O(h)}$**: one walk.

```text
         49:6            key:size
        /     \
    46:2       79:3
   /          /    \
43:1       64:1    83:1
```

$\operatorname{rank}(79)$: at 49 branch right, $+\mathrm{size}(46) + 1 = 3$, then at 79 found, $+\mathrm{size}(64) + 1 = 2$ → **5**.

> [!NOTE]
>
> **Q. Count the number of landings in a certain interval.**
>
> **Given two times $\boldsymbol{t_1}$ and $\boldsymbol{t_2}$ with $\boldsymbol{t_1 < t_2}$, give an algorithm to count the number (not the actual times) of scheduled landing times that are (inclusively) between $\boldsymbol{t_1}$ and $\boldsymbol{t_2}$ in $\boldsymbol{O(\log n)}$ time, independent of the number of such landing times. You are allowed to augment the binary search tree nodes.** *(runway tutorial)*
>
> Augment every node with $\mathrm{size}$:
>
> - $x_{\text{first}}$ = the smallest key $\ge t_1$
> - $x_{\text{last}}$ = the largest key $\le t_2$
>
> $$
> \begin{aligned}
> \#[t_1, t_2] &= \operatorname{rank}(t_2) - \operatorname{rank}(t_1) + \mathbf 1\{t_1 \in R\} && (\text{keys in } (t_1, t_2], \text{ then } t_1)\\
> &= \operatorname{rank}(x_{\text{last}}) - \operatorname{rank}(x_{\text{first}}) + 1
> \end{aligned}
> $$
>
> ```python
> def count(root, t1, t2):                   # number of keys in [t1, t2]
>     return rank(root, t2) - rank(root, t1) + (find(root, t1) is not None)
> ```
>
> - **$\boldsymbol{O(h) = O(\log n)}$**: 3 walks in the balanced BST, **whatever the number $\boldsymbol{k}$ of landings in the range**
>   - listing them costs $O(k + \log n)$

### 5.3 Select

- `rank` asks "**what's my position?**", ==**`select(i)`**== asks "**who's in position $\boldsymbol{i}$?**", the $i$-th smallest key.

> [!NOTE]
>
> **Q. Given a binary search tree $\boldsymbol{t}$, find its $\boldsymbol{i}$th smallest element in $\boldsymbol{O(h)}$ time, where $\boldsymbol{h}$ is the height of the tree.**
>
> **Hint: Use augmentation: for each node $\boldsymbol{x}$, store the attribute $\boldsymbol{\mathrm{size}[x] = \mathrm{size}[\textbf{left}[x]] + \mathrm{size}[\textbf{right}[x]] + 1}$, i.e., the size of the subtree rooted at $\boldsymbol{x}$.** *(HW4, 2024 HW4)*
>
> **Idea**: $r = \mathrm{size}(\text{left}[x]) + 1$ is the rank of $x$ inside its own subtree.
>
> - one comparison of $i$ with $r$, instead of a scan, tells where the answer is
>
> ```python
>     def select(x, i):                          # node of the i-th smallest key, 1 <= i <= size(x)
>         r = size(x.left) + 1                   # rank of x inside its own subtree
>         if i == r:
>             return x
>         if i < r:
>             return select(x.left, i)
>         return select(x.right, i - r)          # skip x and its left subtree
> ```
>
> `select(root, i)` returns the answer.
>
> - **Correct**: $\text{left}[x]$ holds exactly the $r - 1$ keys smaller than $x$
>
>   → each case keeps the answer = the $i$-th smallest key of the current subtree:
>
>   $$
>   \operatorname{select}(x, i) = \begin{cases} x & i = r\\ \operatorname{select}(\text{left}[x], i) & i < r\\ \operatorname{select}(\text{right}[x], i - r) & i > r\text{: skip } r \text{ keys}\end{cases}
>   $$
>
> - **Cost**: $O(1)$ per level, one step down → **$\boldsymbol{O(h)}$**
>   - keeping $\mathrm{size}$: $\pm 1$ along the update path, so `insert` and `delete` stay $O(h)$

> [!NOTE]
>
> **Q. `select`: Which plane lands 4th? Given the rank $\boldsymbol{i = 4}$ (not a landing time!) — find that element.** *(augmentation tutorial)*
>
> ```text
>              10:6
>            /     \
>         5:4       12:1
>        /   \
>     1:1     6:2
>                \
>                 7:1
> ```
>
> | At | $\boldsymbol{r = \mathrm{size}(\textbf{left}) + 1}$ | Compare | Next |
> |---|---|---|---|
> | 10 | $\mathrm{size}(5) + 1 = 5$ | $i = 4 < 5$ | left, $i = 4$ |
> | 5 | $\mathrm{size}(1) + 1 = 2$ | $i = 4 > 2$ | right, $i = 4 - 2 = 2$ |
> | 6 | $0 + 1 = 1$ | $i = 2 > 1$ | right, $i = 2 - 1 = 1$ |
> | 7 | $0 + 1 = 1$ | $i = 1 = r$ | found |
>
> **The 4th plane to land is 7**.

### 5.4 Next Available Landing Slot

- New requirement: given an invalid $t$, find the next available landing slot **without scanning every landing**.
- ==**$\boldsymbol{\mathrm{has\_space}(x)}$**==: whether $\text{key}[x] + 3$ is a valid landing time, decided by the gap to **its own successor**:

  $$
  \mathrm{has\_space}(x) = \begin{cases} 1 & x = \max \text{ or } \operatorname{succ}(x) - \text{key}[x] \ge 6\\ 0 & \text{otherwise} \end{cases}
  $$

  - a new landing in the gap needs $\ge 3$ on both sides → $\text{key}[x] + 3$ fits iff $\operatorname{succ}(x) - \text{key}[x] \ge 6$
  - **the max always has a space**: max + 3 is always valid
- ==**$\boldsymbol{\mathrm{aug}(x)}$**== = # nodes with a space in $x$'s subtree:

$$
\mathrm{aug}(x) = \mathrm{aug}(\text{left}[x]) + \mathrm{aug}(\text{right}[x]) + \mathrm{has\_space}(x)
$$

- $\mathrm{size}$ is unconditional: every node adds 1.
- $\mathrm{aug}$ is conditional: a node adds 1 only if its own gap is wide enough.
- **$\boldsymbol{\mathrm{aug}(x) = 0}$ certifies that $\boldsymbol{x}$'s whole subtree has no usable gap → skip it**:
  - "check every gap", $O(n)$ → "check one number per node, follow only the branch that matters", $O(h) = O(\log n)$ balanced

```text
            40:2            key:aug, * = has_space
          /     \
      16*:1      46:1
      /         /    \
   10:0      43:0     49*:1
       \
        13:0
```

The augmentation tutorial's landings 10, 13, 16, 40, 43, 46, 49: $40 - 16 = 24 \ge 6$ gives 16 a space, and 49 is the max.

> [!NOTE]
>
> **Q. Find the next available landing slot.**
>
> **Given a requested time $\boldsymbol{t}$ which is invalid, give an $\boldsymbol{O(\log n)}$-time algorithm to find the smallest time $\boldsymbol{t_2}$ such that $\boldsymbol{t_2 > t}$ and $\boldsymbol{t_2}$ is valid. You are allowed to augment the binary search tree nodes.** *(runway tutorial)*
>
> **Idea**: the answer is **$\boldsymbol{z + 3}$ for the first key $\boldsymbol{z > t - 3}$ with a space**.
>
> - $\mathrm{aug}$ finds $z$ with one walk up and one walk down
> - $y$ = the largest key $\le t$, $x$ = the smallest key $> t$: where $t$ would be inserted
> - $a$ = the first of $x$ and its ancestors reached **from a left child** with:
>
>   $$
>   \mathrm{aug}(a) - \mathrm{aug}(\text{left}[a]) \ge 1\text{: a space in } a \text{ itself or in its right subtree}
>   $$
>
> $$
> \operatorname{next\_valid}(t) = \begin{cases} \max(T) + 3 & x = \text{NIL}\\ y + 3 & x - t \ge 3,\ \mathrm{has\_space}(y)\\ a + 3 & \mathrm{has\_space}(a)\\ \operatorname{leftmost\_space}(\text{right}[a]) + 3 & \text{otherwise} \end{cases}
> $$
>
> - $y + 3$: $t$ conflicts only with $y$, whose gap is wide
> - $a$:
>   - an ancestor reached from a right child is $< x$, already covered → skipped
>   - the climb ends by the root at the latest, as the max has a space
> - leftmost space, node by node:
>
>   $$
>   \begin{cases}\text{go left} & \mathrm{aug}(\text{left}) \ge 1\\ \text{stop here} & \mathrm{aug}(\text{left}) = 0,\ \mathrm{has\_space}\\ \text{go right} & \mathrm{aug}(\text{left}) = 0,\ \text{no space}\end{cases}
>   $$
>
> ```python
> def aug(x):
>     return x.aug if x else 0
>
> def leftmost_space(x):                     # first node with a space in x's subtree
>     while True:
>         if aug(x.left) >= 1:               # a space on the left: go left
>             x = x.left
>         elif x.has_space:                  # else x itself
>             return x
>         else:                              # else it is on the right
>             x = x.right
>
> def next_valid(root, t):                   # smallest valid time > t, for an invalid t
>     y, x = pred_succ(root, t)              # y <= t < x
>     if x is None:                          # case 1: t > max(T)
>         return y.key + 3
>     if x.key - t >= 3 and y.has_space:     # case 2: t conflicts only with y
>         return y.key + 3
>     while aug(x) - aug(x.left) == 0:       # case 4: no space in x nor in right[x]
>         while x is x.p.right:              #   climb past the ancestors < x
>             x = x.p
>         x = x.p                            #   first ancestor > x: test case 3 there
>     if x.has_space:                        # case 3: a space in x or right[x]
>         return x.key + 3
>     return leftmost_space(x.right).key + 3
> ```
>
> - **Correct**:
>   - $K$ = the keys in $(t - 3, z]$: all but $z$ have no space, so their gaps are $< 6$
>
>   $$
>   \begin{aligned}
>   \text{gaps} < 6 \implies\ & \text{every time in } (t, z + 3) \text{ is within} < 3 \text{ of a key in } K\\
>   \operatorname{succ}(z) \ge z + 6 \implies\ & z + 3 \text{ is valid}
>   \end{aligned}
>   $$
>
>   - the cases meet the keys $> t - 3$ in sorted order:
>     1. $y$ (case 2)
>     2. $x$, $\text{right}[x]$
>     3. each ancestor above, with its right subtree
> - The $y + 3$ case is never rechecked at an ancestor $a$, the notes' "why we don't need to check case b?":
>   - the gap before $a$ starts at $\operatorname{pred}(a)$, the max of the part already checked
> - **Cost**: `pred_succ`, the climb and the descent each follow one path → **$\boldsymbol{O(h) = O(\log n)}$**.
>
> In the tree above:
>
> | $\boldsymbol{t}$ | $\boldsymbol{y}$, $\boldsymbol{x}$ | Case | Answer |
> |---|---|---|---|
> | 30 | 16, 40 | valid already: $30 - 16 \ge 3$ and $40 - 30 \ge 3$ | 30 |
> | 50 | 49, none | $x$ = NIL | $49 + 3 = 52$ |
> | 17 | 16, 40 | $40 - 17 \ge 3$ and $\mathrm{has\_space}(16)$ | $16 + 3 = 19$ |
> | 44 | 43, 46 | $46 - 44 < 3$<br>→ $a = 46$, no space at 46<br>→ the leftmost space in $\text{right}[46]$: 49 | $49 + 3 = 52$ |
> | 11 | 10, 13 | $13 - 11 < 3$, no space at or right of 13<br>→ climb past 10 to $a = 16$, $\mathrm{has\_space}(16)$ | $16 + 3 = 19$ |
>
> **Upkeep**: inserting $t'$ between $p$ and $s$ changes only $\mathrm{has\_space}(p)$: its successor becomes $t'$.
>
> 1. set $\mathrm{has\_space}(t')$ from $s - t'$
> 2. recompute $\mathrm{has\_space}(p)$
> 3. recompute $\mathrm{aug}$ up to the root, like $\mathrm{size}$
>    - that walk passes through $p$, an ancestor of the new leaf
>
> - a repair insertion at $p + 3$ always flips $\mathrm{has\_space}(p)$ from 1 to 0: the new gap is 3
> - e.g. inserting 52, the answer for $t = 44$:
>   - its predecessor 49 was the max, $\mathrm{has\_space}(49) = 1$ by the max rule, now $52 - 49 = 3 < 6$ → 0
>   - the new max 52 gets 1
>   - $\mathrm{aug}$ is recomputed at 49, 46, 40
> - deleting $d$ changes only $\mathrm{has\_space}(\operatorname{pred}(d))$: its gap now reaches $\operatorname{succ}(d)$
>   - recompute $\mathrm{aug}$ up from it and from $d$'s old position

## 6. Cost Comparison

> [!NOTE]
>
> **Q. What is the complexity of the operations of a priority queue if we use an array to store the elements? Assume that we start with an empty set $\boldsymbol{S}$ and keep elements**
>
> **(i) Unsorted, in the order they arrive, or**
>
> **(ii) Always sorted in decreasing order.**
>
> **Fill the table for cases (i) and (ii) when there are $\boldsymbol{n}$ elements.** *(slide exercise)*
>
> **Q. Questions 2 - 5 ask about the $\boldsymbol{\Theta()}$ complexity of the following operations: i) `insert(x)` ii) `delete_max()` iii) `find_max()` (for the Priority Queue ADT) iv) `delete(x)` v) `predecessor(x)` vi) `successor(x)` (for the Predecessor/Successor ADT).**
>
> **a. In the case of a sorted linked list implementation, what is the complexity of operations i-vi above?**
>
> **b. In the case of a sorted array implementation, what is the complexity of operations i-vi above?**
>
> **c. In the case of a max-heap implementation, what is the complexity of operations i-vi above?**
>
> **d. In the case of an AVL tree implementation, what is the complexity of operations i-vi above?** *(runway reading)*
>
> In $\Theta(\cdot)$:
>
> - a max operation costs what its min version costs, with a max-heap and the max at the sorted end
>
> | Operation | Sorted linked list | (i) Linear array | (ii) Sorted array | Heap | AVL | vEB |
> |---|---|---|---|---|---|---|
> | `insert(x)` | $n$ | $1$ | $n$ | $\log n$ | $\log n$ | $\log\log u$ |
> | `delete(x)` | $n$ | $n$ | $n$ | $\log n$ | $\log n$ | $\log\log u$ |
> | `find(x)` | $n$ | $n$ | $\log n$ | $n$ | $\log n$ | $\log\log u$ |
> | `min()`, `find_max()` | $1$ | $n$ | $1$ | $1$ | $\log n$ | $1$ |
> | `extract_min()`, `delete_max()` | $1$ | $n$ | $1$ | $\log n$ | $\log n$ | $\log\log u$ |
> | `predecessor(x)`, `successor(x)` | $n$ | $n$ | $\log n$ | $n$ | $\log n$ | $\log\log u$ |
>
> - **sorted linked list**: $x$ is given as a key → walk to it, $\Theta(n)$, even for `predecessor`/`successor`
>   - the min is the head
>   - the header also points to the last node, the max, which back pointers unlink in $O(1)$
> - **(i) linear array**: append at the end, $O(1)$, while every other operation scans all $n$ elements
> - **(ii) sorted array**:
>   - binary search finds $x$, its neighbors and the slot: $\log n$
>   - `insert` and `delete` shift up to $n$ elements
>   - the last element is the min, kept in decreasing order, or the max, in increasing order
>   - read it, or shrink the size by 1, in $O(1)$
> - **heap**: the min is the root, and `insert` and `extract_min` follow one root-to-leaf path
>   - `delete(x)` in $\log n$ needs $x$'s position, and a key must first be found: $\Theta(n)$
>   - heap order says nothing about left vs right → `find`, `predecessor` and `successor` scan everything
> - **AVL**: a BST of height $\Theta(\log n)$, whose `min()` walks down the left side
> - **vEB** (van Emde Boas tree, a later topic): integer keys in $\{0, \dots, u - 1\}$
>   - $\Theta(\log\log u)$ per operation, $= \Theta(\log\log n)$ when $u = n^{O(1)}$
>   - its min kept at the top: `min()` $O(1)$
>
> Three cells of the answer keys are wrong:
>
> - the slide's $\Theta(n)$ for the sorted array's `extract_min()`
>   - in decreasing order the min is the last element, removed in $\Theta(1)$ by shrinking the size
> - the reading's $\Theta(n)$ for the sorted array's `delete_max()`
>   - it counts a reallocation on every size change
>   - that would also make the linear array's `insert` $\Theta(n)$
> - the slide's $\Theta(\log\log n)$ for the vEB's `min()`
>   - the min sits in the header, $\Theta(1)$

- Scan a row:
  - the linear array wins `insert`, $\Theta(1)$, and loses everything else
  - the heap is fast at `insert`, `min`, `extract_min`, but scans for `find`, `predecessor`, `successor`
  - AVL is the steady all-rounder
  - vEB wins almost everywhere, at the cost of needing a **bounded key range**
- **Different applications impose different requirements** on the design of data structures:
  - different data structures change the efficiency of operations
  - **challenge**: design a data structure that works well for a set of operations
  - usually there are **trade-offs** → **prioritize the most frequent operations**

> [!NOTE]
>
> **Q. In this section, we compare the running time of multiple operations (`insert`, `delete`, `find`, `min`, `extract_min`, `successor`) of the data structures we discussed before (linked list, linear array, sorted array, heap, AVL tree and vEB tree). Let the universe be integers from 0 to 9999. We first build each structure with 5000 numbers randomly selected from the universe. We then randomly select one number from the universe and do the operations. This process is repeated for 20000 times and we compare the running time.**
>
> **Run the code, find the running time (cumtime) of the operations, and fill in the table. Explain what you find (if you are willing to do so).** *(2024 PA2)*
>
> The given classes depart from the $\Theta$ table in four methods:
>
> ```python
>     class LinkedList:                          # unsorted, head pointer only
>         def LL_insert(self, key):              # walks to the tail: Θ(n)
>             if not self.head:
>                 self.head = LLNode(key)
>             else:
>                 cur = self.head
>                 while cur.next:
>                     cur = cur.next
>                 cur.next = LLNode(key)
>
>     class SortedArray:                         # increasing order
>         def SA_insert(self, x):                # linear scan for the slot + right shift: Θ(n)
>             if not self.size < len(self.lst):
>                 self.lst.append(x)
>             pos = self.size
>             self.size += 1
>             for i in range(self.size - 1):     # the first key > x
>                 if self.lst[i] > x:
>                     pos = i
>                     break
>             for i in reversed(range(pos + 1, self.size)):
>                 self.lst[i] = self.lst[i - 1]
>             self.lst[pos] = x
>
>         def SA_delete(self, x):                # binary search, then left shift: Θ(n)
>             idx = self._find(x)
>             for i in range(idx, self.size - 1):
>                 self.lst[i] = self.lst[i + 1]
>             self.size -= 1
>
>         def SA_extract_min(self):              # SA_delete(lst[0]) shifts all n left: Θ(n)
>             ret = self.SA_min()
>             self.SA_delete(ret)
>             return ret
>
>     class MinHeap:
>         def heap_delete(self, x):              # _find, a linear scan: Θ(n), but O(1) for x = heap[0]
>             pos = self._find(x)
>             if pos == len(self.heap) - 1:
>                 self.heap.pop()
>                 return
>             self.heap[pos] = self.heap.pop()   # the last item fills the hole, then sifts: O(log n)
>             if pos == 0 or self.heap[pos] > self.heap[(pos - 1) // 2]:
>                 self.sift_down(pos)
>             elif self.heap[pos] < self.heap[(pos - 1) // 2]:
>                 self.sift_up(pos)
>
>         def heap_extract_min(self):            # heap_delete(heap[0]): O(log n)
>             ret = self.heap_min()
>             self.heap_delete(ret)
>             return ret
> ```
>
> - `LA_insert` writes `lst[size]`: $O(1)$
> - `SA_find`, `SA_successor` binary-search: $\Theta(\log n)$
> - `SA_min`, `heap_min` read one end: $O(1)$
> - every other `LL_`, `LA_` and `heap_` method scans: $\Theta(n)$
>
> cumtime in seconds from the notebook's stored run, $\Theta(n)$ cells in bold:
>
> - `min`, `delete`: 40000 calls each, half inside `extract_min`
> - `insert`: 45000 calls
> - the others: 20000 calls
>
> | operation | Linked List | Linear array | Sorted array | Heap | AVL tree | VEB tree |
> |---|---|---|---|---|---|---|
> | `insert` | **11.69** | 0.08 | **12.93** | 0.22 | 1.57 | 0.74 |
> | `delete` | **15.46** | **9.34** | **10.36** | **3.60** | 1.18 | 0.88 |
> | `find` | **5.59** | **3.24** | 0.07 | **3.17** | 0.13 | 0.31 |
> | `min` | **13.85** | **8.62** | 0.02 | 0.01 | 0.25 | 0.01 |
> | `extract_min` | **15.20** | **8.65** | **6.90** | 0.33 | 0.72 | 0.49 |
> | `successor` | **8.69** | **6.27** | 0.08 | **5.94** | 0.20 | 0.51 |
>
> - **Every $\boldsymbol{\Theta(n)}$ operation takes 3.2–15.5 s, every other one $\boldsymbol{\le 1.6}$ s**: the times follow the $\Theta$ table.
> - **AVL and vEB are fast at everything.**
> - The notebook's own table is wrong:
>   - its columns are shifted: its "Linear array" `find`, `min`, `successor` are the sorted array's
>   - some cells are tottimes, e.g. heap `delete` 0.179
>
>   → its claim that the linear array is fast at `min` and `find` is false
