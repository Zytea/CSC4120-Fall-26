# Lec 3.0: Sorting Lower Bounds and Linear-Time Sorting

## Exam Facts

- **Decision tree** of a comparison algorithm, one per input size $n$:
  - node $i{:}j$ compares $a_i$ with $a_j$
  - a leaf is an answer
  - **the worst-case # comparisons = the height $\boldsymbol{h}$**
- **Counting leaves**:
  - inputs needing different answers end at different leaves
  - a binary tree of height $h$ has $\le 2^h$ leaves

  $$
  L \text{ answers} \;\Rightarrow\; h \ge \lceil\log_2 L\rceil
  $$

| Problem | Answers $\boldsymbol{L}$ | Lower bound | Reached by |
|---|---|---|---|
| sorting | $n!$ | $\log_2 n! = \Theta(n\log n)$ | mergesort |
| searching a sorted array | $n + 1$ | $\Omega(\log n)$ | binary search |
| 1-D peak finding | $n$ | $\Omega(\log n)$ | the D&C peak finder |
| sorting only $N$ of the $n!$ orders | $N$ | $\log_2 N$: $\Omega(n\log n)$ for $\frac{n!}{2}$, $(n-1)!$, $\frac{n!}{2^n}$ | linear only if $N = 2^{O(n)}$ |

- A comparison sort in $o(n\log n)$ is **incorrect**, and one in $\Omega(n\log n)$ may or may not be correct.
- **Lower bound by reduction**: if $X$ plus $O(n)$ work sorts, $X$ needs $\Omega(n\log n)$ comparisons.
- **Linear-time sorting**: integer keys as **array indices**, never compared → the bound doesn't apply:

| Sort | Keys | Time |
|---|---|---|
| **counting sort**: append each element to list $b[\text{key}]$, concatenate | $\{0, \dots, k-1\}$ | $\Theta(n + k)$, $\Theta(n)$ iff $k = O(n)$ |
| **radix sort**: a stable sort per digit, least significant first | $< M$, base $k$, $d = \lceil\log_k M\rceil$ digits | $\Theta((n + k)d)$, base $k = n$: $\Theta(n\lceil\log_n M\rceil)$ |

  - radix sort with base $k = n$:

    $$
    \Theta(n\lceil\log_n M\rceil) = \begin{cases}\Theta(n) & M \le n^c\\ \Theta(n\log n)\text{, like mergesort} & M = n^{\log n}\end{cases}
    $$

- **Stable**: equal keys keep their input order.
  - counting sort is stable, and so is the CLRS version: counts → prefix sums → place **backwards**
  - mergesort is stable iff its merge takes the left element on ties (`<=`)
  - radix sort is correct **only with a stable digit sort**

| Question | Method |
|---|---|
| draw a decision tree | a node $i{:}j$ per comparison, a leaf per answer<br>height = worst-case # comparisons |
| enough information to know if a comparison sort with this $T(n)$ is correct? (Y/N) | solve $T(n)$: ✅ iff $T(n) = o(n\log n)$, which proves it incorrect<br>$\Omega(n\log n)$ proves nothing |
| lower bound for a problem solved by comparisons | count the answers $L$ → $h \ge \lceil\log_2 L\rceil$ |
| show that $X$ needs $\Omega(n\log n)$ comparisons | sorting = $X$ + $O(n)$ work → an $o(n\log n)$ $X$ would sort in $o(n\log n)$ |
| linear time on $N$ of the $n!$ input orders? | $h \ge \log_2 N$, linear needs $\log_2 N = O(n)$<br>$N = \frac{n!}{F}$ → $\log_2 n! - \log_2 F$<br>so $F = 2$, $n$, $2^n$ leave $\Theta(n\log n)$ |
| is this merge stable? | stable iff a tie takes the left element: `<=` ✅, `<` ❌ |
| counting sort, keys $< k$ | $\Theta(n + k)$ on every input: $\Theta(n)$ iff $k = O(n)$, e.g. $k = n^{1.5}$ → $\Theta(n^{1.5})$ |
| radix sort, keys $< M$ | base $k = n$, on every input, sorted too: $\Theta(n\lceil\log_n M\rceil) = \begin{cases}\Theta(n) & M \le n^c\\ \Theta(n\log n) & M = n^{\log n}\end{cases}$ |

## 1. Comparison Sorts and Decision Trees

- ==**Comparison model**== (for sorting and searching): the algorithm accesses the input **only by comparisons**.
  - such as $a_i \le a_j$ or $A[i] < k$
  - cost = # comparisons
- ==**Comparison sort**==: **only uses comparisons** to determine the relative order of elements.
  - mergesort, insertion sort, quicksort: the best running time seen so far is $O(n\log n)$
- **Is $\boldsymbol{O(n\log n)}$ the best we can do?** → **decision trees** answer it.

### 1.1 Decision Tree

- ==**Decision tree**==: a **given** algorithm's recipe for sorting $n$ numbers $a_1, \dots, a_n$:
  - internal node $i{:}j$: compare $a_i$ to $a_j$, for $i, j \in \{1, 2, \dots, n\}$
  - left subtree: the next comparisons if $a_i \le a_j$
  - right subtree: the next comparisons if $a_i > a_j$
  - leaf: a permutation $\pi(1)\pi(2)\dots\pi(n)$: the ordering $a_{\pi(1)} \le a_{\pi(2)} \le \dots \le a_{\pi(n)}$ has been established

```text
                        1:2
           ≤ ┌───────────┴───────────┐ >
            2:3                     1:3
     ≤ ┌─────┴─────┐ >       ≤ ┌─────┴─────┐ >
      123         1:3         213         2:3
             ≤ ┌───┴───┐ >           ≤ ┌───┴───┐ >
              132     312             231     321
```

The slides' decision tree for $n = 3$: $3! = 6$ leaves, height 3.

It is insertion sort's: insert $a_2$, then $a_3$, from the right.

> Example: $(a_1, a_2, a_3) = (9, 4, 6)$:
>
> - 1:2: $9 > 4$, right
> - 1:3: $9 > 6$, right
> - 2:3: $4 \le 6$, left
> - leaf 231: $a_2 \le a_3 \le a_1$, i.e. $4 \le 6 \le 9$

### 1.2 Decision-Tree Model

- A decision tree can model the execution of **any** comparison sort:
  1. **one tree for each input size $\boldsymbol{n}$**
  2. a path from the root to a leaf = the trace of comparisons the algorithm performs on one input
  3. the running time, counted in comparisons, = the **length of the path** taken
  4. **worst-case running time = height of the tree**
- Other steps (moves, index arithmetic) only add time:

  → a lower bound on the height is a lower bound on the running time

## 2. Lower Bounds by Counting Leaves

### 2.1 Sorting Needs $\Omega(n\log n)$ Comparisons

> [!NOTE]
>
> **Q. Minimum height =** ==$\Omega(n\log n)$== *(slide question)*
>
> ==**Theorem**==: any decision tree that can sort $n$ elements must have **height $\boldsymbol{\Omega(n\log n)}$**.
>
> *Proof*, counting leaves (**hint: how many leaves are there?**):
>
> - $h$, $L_h$: the height and # leaves of a decision tree for problem size $n$
> - **$\boldsymbol{L_h \ge n!}$**: $n!$ possible permutations = **$\boldsymbol{n!}$ possible answers**
>   - two orders of $n$ distinct keys at one leaf get the same output permutation, wrong for one of them
> - **$\boldsymbol{L_h \le 2^h}$**, by induction on $h$: the root's two subtrees have height $\le h - 1$, so $L_h \le 2 \cdot 2^{h-1}$
> - Stirling: $n! \approx \sqrt{2\pi n}\,\big(\frac ne\big)^n$
>
> $$
> \begin{aligned}
> & n! \le L_h \le 2^h\\
> \implies\ & \boldsymbol{h \ge \log_2 n!}\\
> & \log_2 n! = n\log_2 n - n\log_2 e + O(\log n) = \Theta(n\log n) && \text{(Stirling)}\\
> \implies\ & \boldsymbol{h = \Omega(n\log n)}
> \end{aligned}
> $$

- Every comparison sort needs **$\boldsymbol{\Omega(n\log n)}$ comparisons in the worst case**:
  - mergesort, $\Theta(n\log n)$, is **asymptotically optimal**
  - a comparison sort running in **$\boldsymbol{o(n\log n)}$ cannot be correct**:

    $$
    \begin{aligned}
    \text{fewer than } \log_2 n! \text{ comparisons} \implies\ & \text{two input orders share a leaf}\\
    \implies\ & \text{one of them is output wrongly}
    \end{aligned}
    $$

- The bound is on the **worst case**, the height:
  - one path can be short: insertion sort makes $n - 1$ comparisons on a sorted input

> [!NOTE]
>
> **Q. B. Bob give Alice a comparison-based sorting algorithm that runs in $\boldsymbol{T(n) = 4T(\frac{n}{5}) + 5n\log\log n}$. Is there enough information to know if Bob's algorithm is correct? Y/N. Justify.** *(2021 midterm)*
>
> ✅: it is **not correct**.
>
> - master theorem, case 3: $L(n) = n^{\log_5 4}$ with $\log_5 4 < 1$, and $f(n) = 5n\log\log n = \Omega(n^{\log_5 4 + \varepsilon})$
> - regularity: $4f(\frac n5) = 4n\log\log\frac n5 \le \frac45 f(n)$
>
> $$
> \begin{aligned}
> T(n) =\ & \Theta(n\log\log n)\\
> =\ & o(n\log n)\\
> \implies\ & \text{below the } \Omega(n\log n) \text{ worst case of every correct comparison sort}
> \end{aligned}
> $$
>
> **C. Same as B) above but $\boldsymbol{T(n) = 7T(\frac{n}{6}) + \frac{n}{58}}$. Y/N. Justify.**
>
> ❌: no conclusion.
>
> - master theorem, case 1: $L(n) = n^{\log_6 7}$ with $\log_6 7 > 1$, and $f(n) = \frac{n}{58} = O(n^{\log_6 7 - \varepsilon})$
> - the lower bound rules out only faster comparison sorts
>
> $$
> \begin{aligned}
> T(n) =\ & \Theta(n^{\log_6 7})\\
> =\ & \omega(n\log n) && (\log_6 7 > 1)\\
> \implies\ & \text{this one may or may not be correct}
> \end{aligned}
> $$

### 2.2 Searching Needs $\Omega(\log n)$ Comparisons

> [!NOTE]
>
> **Q. Construct a decision tree for binary search (instead for sorting): decide if $\boldsymbol{k}$ is in the list $\boldsymbol{A[0], A[1], A[2]}$ where $\boldsymbol{A[0] < A[1] < A[2]}$.**
>
> **Possible answers: $\boldsymbol{\{k = A[0], k = A[1], k = A[2], \textbf{No}\}}$.**
>
> **General case: Since we need at least $\boldsymbol{n + 1}$ answers, i.e., $\boldsymbol{\ge n + 1}$ leaves, what is the minimum height of such a decision tree?** *(slide exercise, DPV 2.18)*
>
> - **Decision tree** (the slides' solution), comparing $k$ with the keys:
>
> ```text
>                          A[1] < k ?
>              N ┌──────────────┴──────────────┐ Y
>           A[0] < k ?                    A[2] < k ?
>       N ┌──────┴───────┐ Y          N ┌──────┴──────┐ Y
>    A[0] = k ?     A[1] = k ?     A[2] = k ?        No
>   N ┌───┴───┐ Y  N ┌───┴───┐ Y  N ┌───┴───┐ Y
>    No   k = A[0]  No   k = A[1]  No   k = A[2]
> ```
>
> - **height 3**, 7 leaves: a found leaf per key, a "No" leaf per gap ($k < A[0]$, between two keys, $k > A[2]$)
>
> - 4 answers → $h \ge \lceil\log_2 4\rceil = 2$, not reached:
>
>   $$
>   \begin{aligned}
>   \text{any first comparison} \implies\ & \text{one side still has} \ge 3 \text{ possible answers}\\
>   \implies\ & \text{one more test splits them } 2 + 1 \text{ at best}\\
>   \implies\ & h \ge 3
>   \end{aligned}
>   $$
>
> - **General case**: $\ge n + 1$ leaves → **$\boldsymbol{h \ge \lceil\log_2(n+1)\rceil = \Omega(\log n)}$**
>
>   binary search makes $O(\log n)$ comparisons → searching is **$\boldsymbol{\Theta(\log n)}$** in the comparison model

### 2.3 Constructing a Lower Bound

- ==**Lower bound by counting leaves**==, for any problem solved by comparisons:
  1. **height of the tree = worst-case running time** = complexity of the algorithm
  2. inputs that need **different answers** end at **different leaves** → count them: $L$
  3. **any tree with $\boldsymbol{\ge L}$ leaves has height $\boldsymbol{h \ge \log_2 L}$**: $\lceil\log_2 L\rceil$ is the minimum, reached by a balanced tree
- It covers **every** algorithm of the model → a lower bound for the **problem**.
- ==**Lower bound by reduction**==: if $X$ plus $O(n)$ extra work sorts, then $X$ needs $\Omega(n\log n)$ comparisons.

  $$
  \begin{aligned}
  X \text{ in } o(n\log n) \implies\ & \text{sorting in } o(n\log n) + O(n) = o(n\log n)\\
  \implies\ & \text{below the } \Omega(n\log n) \text{ lower bound for sorting}
  \end{aligned}
  $$

> [!NOTE]
>
> **Q. Which is the smallest height of a binary tree with 4 leaves?** *(slide question)*
>
> - **$\boldsymbol{h = \log_2 4 = 2}$**, reached only by the balanced tree
> - every other tree with 4 leaves is taller:
>
> ```text
>           h = 2       h = 3        h = 6
> depth 0      ○         ○            ○
>            ┌─┴─┐     ┌─┴─┐          │
> depth 1    ○   ○     ●   ○          ○
>           ┌┴┐ ┌┴┐      ┌─┴─┐        │
> depth 2   ● ● ● ●      ●   ○        ○
>                          ┌─┴─┐      │
> depth 3                  ●   ●      ○
>                                   ┌─┴─┐
> depth 4                           ●   ○
>                                     ┌─┴─┐
> depth 5                             ●   ○
>                                       ┌─┴─┐
> depth 6                               ●   ●
> ```
>
> - ○ internal node, ● leaf: the slides' three binary trees with $L = 4$ leaves

> [!NOTE]
>
> **Q. Answer the questions below. Indicate the reason.** *(HW3, 2024 HW3)*
>
> **(a) So far we have used the decision tree method to compute lower bounds for sorting problems. Can we use the same method to show to obtain a lower bound for the 1-D peak finding problem (T/F)? The lower bound we obtain is (a) $\boldsymbol{\log(\log n)}$ (T/F), (b) $\boldsymbol{\log n}$ (T/F)**
>
> ✅, the method applies:
>
> - a 1-D peak finder returns any $A[i]$ not smaller than its neighbor(s)
> - it accesses $A$ only by comparing entries → a binary decision tree, a leaf per returned index
> - $P_i$: the input that increases strictly up to $i$ and decreases strictly after it
>
> $$
> \begin{aligned}
> i \text{ is the } \textbf{only} \text{ peak of } P_i \implies\ & \text{some leaf returns } i, \text{ for each } i\\
> \implies\ & \boldsymbol{n} \textbf{ answers}\text{: } \ge n \text{ leaves}\\
> \implies\ & \boldsymbol{h \ge \lceil\log_2 n\rceil}
> \end{aligned}
> $$
>
> - $\log(\log n)$ ❌: the method gives the stronger $\log n$
> - $\log n$ ✅, and **tight**: the D&C peak finder takes $T(n) = T(\frac{n}{2}) + \Theta(1) = \Theta(\log n)$
>   - it checks the middle element, then recurses into a half with a larger neighbor
> 
>**(b) There is a comparison sort whose running time is linear if we restrict our input space to be half of the $\boldsymbol{n!}$ possible inputs of length $\boldsymbol{n}$? (T/F)**
> 
> ❌:
>
> - $N$: the number of allowed orders of $n$ distinct keys
>
> $$
> \begin{aligned}
> N \text{ orders} \implies\ & N \text{ different output permutations}\\
> \implies\ & N \text{ leaves}\\
> \implies\ & h \ge \log_2 N = \log_2\frac{n!}{2} = \log_2 n! - 1 = \Omega(n\log n)
> \end{aligned}
> $$
> 
>**(c) There is a comparison sort whose running time is linear if we restrict our input space to be $\boldsymbol{\frac{1}{n}}$ of the $\boldsymbol{n!}$ possible inputs of length $\boldsymbol{n}$? (T/F)**
> 
> ❌: $h \ge \log_2\frac{n!}{n} = \log_2 (n-1)! = \Omega(n\log n)$
> 
>**(d) There is a comparison sort whose running time is linear if we restrict our input space to be $\boldsymbol{\frac{1}{2^n}}$ of the $\boldsymbol{n!}$ possible inputs of length $\boldsymbol{n}$? (T/F)**
> 
> ❌:
>
> $$
> \begin{aligned}
> h \ge \log_2\frac{n!}{2^n} &= \log_2 n! - n\\
> &= n\log_2 n - n\log_2 e - n + O(\log n) && \text{(Stirling)}\\
> &= \Theta(n\log n)
> \end{aligned}
> $$
> 
> In general, $N = \frac{n!}{F}$ allowed inputs lower the bound by only $\log_2 F$:
>
> $$
> \begin{aligned}
> & h \ge \log_2\frac{n!}{F} = \log_2 n! - \log_2 F\\
> \text{linear time} \implies\ & \log_2 N = O(n)\\
> \iff\ & \text{only } N = 2^{O(n)} \text{ allowed inputs}
> \end{aligned}
> $$

## 3. Linear-Time Sorting

### 3.1 Sorting Without Comparisons

> [!NOTE]
>
> **Q. If keys are ("small") integers in $\boldsymbol{\{0, 1, \dots, k - 1\}}$, is it possible to sort them without comparing them?** *(slide question)*
>
> ✅: use each key as an **array index**:
>
> - one step `b[key]` branches $k$ ways, a comparison 2 ways → the **lower bound of $\boldsymbol{\Omega(n\log n)}$ does not apply**
> - the gain comes from the problem's **special structure**: small integer keys
> - **if $\boldsymbol{k \le n^c}$, we can sort in $\boldsymbol{O(n)}$ time**: counting sort for $k = O(n)$, radix sort with base $n$ beyond

> $k \sim n^c$: if we have more keys, these are usually larger numbers.

### 3.2 Counting Sort

- ==**Counting sort**==:
  - given: an array $A[0], \dots, A[n-1]$ of **$\boldsymbol{n}$ keys**, integers in $\{0, 1, \dots, \mathbf{k-1}\}$
  - $b$ = array of **$\boldsymbol{k}$ empty lists** (linked, or Python lists)
  - append each element to the list of its key, then concatenate the lists in key order

```python
def counting_sort(a, k, key=lambda x: x):    # key(x) in {0, ..., k - 1}
    b = [[] for _ in range(k)]                # k empty lists: O(k)
    for x in a:                               # n appends of O(1): O(n)
        b[key(x)].append(x)                   # equal keys keep input order
    out = []
    for i in range(k):                        # O(sum(1 + len(b[i]))) = O(k + n)
        out.extend(b[i])
    return out
```

- `key(x)`: the key of record `x` (`x` itself for bare integers) → sorts records, and digits in radix sort.
- **Correct**:

  $$
  \begin{aligned}
  & b[i] \text{ holds exactly the elements with key } i\\
  \implies\ & b[0], b[1], \dots, b[k-1] \text{ concatenated are in key order}
  \end{aligned}
  $$

```text
a = [2₁, 5, 9, 8, 2₂]          n = 5, keys in {0, …, 9}: k = 10

b[0]  []            b[5]  [5]
b[1]  []            b[6]  []
b[2]  [2₁, 2₂]      b[7]  []
b[3]  []            b[8]  [8]
b[4]  []            b[9]  [9]

out = [2₁, 2₂, 5, 8, 9]
```

The slides' example: $2_1$ stays before $2_2$ ("stable sorting").

$$
\underbrace{O(k)}_{\text{create } b} + \underbrace{O(n)}_{n \text{ appends}} + \underbrace{O\Big(\sum_{i=0}^{k-1}\big(1 + \lvert b[i]\rvert\big)\Big)}_{=\,O(k+n)} \;\Rightarrow\; \text{total time } \Theta(n+k)
$$

- **$\boldsymbol{= \Theta(n)}$ if $\boldsymbol{k = O(n)}$**

> [!NOTE]
>
> **Q. Show that any array of integers $\boldsymbol{x[1 \dots n]}$ can be sorted in $\boldsymbol{O(n + M)}$ time, where $\boldsymbol{M = \max_{1 \le i \le n} x_i - \min_{1 \le i \le n} x_i}$. For small $\boldsymbol{M}$, this is linear time: why doesn't the $\boldsymbol{\Omega(n\log n)}$ lower bound apply in this case?** *(DPV 2.20)*
>
> ```py
> counting_sort(a, M + 1, key=lambda x: x - m)
> ```
>
> 1. one scan finds $m = \min_{1 \le i \le n} x_i$: $O(n)$
> 2. counting sort on the keys $x_i - m \in \{0, \dots, M\}$, $k = M + 1$: $O(n + M)$
>
> The bound covers comparisons only:
>
> - `b[x - m]` is an $(M + 1)$-way branch on the key's value, never a comparison

### 3.3 Stability

- ==**Stable**== sort: elements with the **same key** appear in the output **in the same order as in the input**:

  $$
  \text{key}(a[i]) = \text{key}(a[j]),\ i < j \;\Rightarrow\; a[i] \text{ before } a[j] \text{ in the output}
  $$

  - matters when **satellite data** are carried with the keys (records sorted by one field)
  - **radix sort needs it**: its digit sorts must be stable
- The slides' counting sort is **stable**: it appends in input order, and `extend` keeps each list's order.
- ==**Counting sort, CLRS version**==: $k$ counters instead of lists:
  - after prefix sums, $c[j]$ = # keys $\le j$ = the end of key $j$'s slots in the output
  - total $O(n + k + n) = O(n + k)$

```python
def counting_sort_clrs(a, k, key=lambda x: x):   # key(x) in {0, ..., k - 1}
    c = [0] * k
    for x in a:                               # c[j] = # keys == j: O(n)
        c[key(x)] += 1
    for j in range(1, k):                     # c[j] = # keys <= j: O(k)
        c[j] += c[j - 1]
    out = [None] * len(a)
    for x in reversed(a):                     # backwards: O(n)
        c[key(x)] -= 1                        # the last free slot for key(x)
        out[c[key(x)]] = x
    return out
```

```text
a = [4₁, 1, 3₁, 4₂, 3₂]       keys in {0, …, 4}: k = 5

j                0   1   2   3   4
# keys = j       0   1   0   2   2
c: # keys ≤ j    0   1   1   3   5

x    c[x] -= 1   out[0] … out[4]
3₂   2           ·   ·   3₂  ·   ·
4₂   4           ·   ·   3₂  ·   4₂
3₁   1           ·   3₁  3₂  ·   4₂
1    0           1   3₁  3₂  ·   4₂
4₁   3           1   3₁  3₂  4₁  4₂
```

The stable sort reading's example, scanned from the last element.

- **Backwards + decrement**: the **last** of equal keys takes the **last** slot → stable
  - $3_1$ in $\text{out}[1]$ before $3_2$ in $\text{out}[2]$
  - a forward scan with decrements would reverse equal keys
- Counting alone, then writing each key $j$ $c[j]$ times, also sorts bare keys in $O(n + k)$.
  - but it creates new keys instead of moving the input's elements: no records carried, **not stable yet**

> [!NOTE]
>
> **Q. Is Merge Sort Stable? Merge sort can be stable as long as the merge operation is implemented properly. Is the merge sort in `docdist6` stable?** *(stable sort reading)*
>
> ```python
>     def merge_sort(A):
>       n = len(A)
>       if n==1:
>         return A
>       mid = n//2
>       L = merge_sort(A[:mid])
>       R = merge_sort(A[mid:])
>       return merge(L,R)
>
>     def merge(L,R):
>       i = 0
>       j = 0
>       answer = []
>       while i<len(L) and j<len(R):
>         if L[i]<R[j]:               # line 15
>           answer.append(L[i])
>           i += 1
>         else:
>           answer.append(R[j])
>           j += 1
>       if i<len(L):
>         answer.extend(L[i:])
>       if j<len(R):
>         answer.extend(R[j:])
>       return answer
> ```
>
> ❌, due to the comparison at line 15:
>
> - on a tie `L[i]<R[j]` is false → `R[j]`, the later element in the input, goes first
>
> - with `L[i]<=R[j]`, a tie takes the element of `L`, the earlier one, first → **stable**

### 3.4 Radix Sort

- Sort $n$ integers, using a ==**radix (base) $\boldsymbol{k}$ representation**== of an integer $x$:

$$
\begin{gathered}
x = a_{d-1}k^{d-1} + \dots + a_1 k + a_0 \;\to\; a_{d-1}a_{d-2}\dots a_0, \qquad a_i \in \{0, \dots, k-1\}\\
a_t = \Big\lfloor \frac{x}{k^t} \Big\rfloor \bmod k
\end{gathered}
$$

- **Tradeoff**: larger $k$ → **smaller # of digits $\boldsymbol{d}$**, but a **larger range $\boldsymbol{k}$** of digit values.
- ==**Radix sort**==: digit-by-digit sort, on the **least-significant digit first**.
  - each pass: an auxiliary **stable sort** on that digit, counting sort

```python
def radix_sort(a, k, d):                      # integers in {0, ..., k**d - 1}, base k
    for t in range(d):                        # digit a_t = x // k**t % k, least significant first
        a = counting_sort(a, k, key=lambda x: x // k**t % k)   # stable pass on a_t
    return a
```

```text
input     on a₀     on a₁     on a₂
          (ones)    (tens)    (hundreds)
329       720       720       329
457       355       329       355
657       436       436       436
839       457       839       457
436       657       355       657
720       329       457       720
355       839       657       839
```

The slides' trace: each column is the previous one, stably sorted on one more digit.

457 stays before 657 in both passes that tie them: ones 7, tens 5.

- ==**Correctness**==, by induction on the digit position $t$:
  - **claim**: after the passes on $a_0, \dots, a_{t-1}$, the numbers are **correctly** sorted by their low-order $t$ digits
    - the low-order $t$ digits of $x$: $x \bmod k^t$
  - $t = 1$: the pass on $a_0$ sorts by $a_0$
  - $t \to t + 1$: assume the numbers are correctly sorted by their low-order $t$ digits (IH)
    - take two numbers after the pass on digit $a_t$

**Case 1**

$$
\begin{aligned}
\text{they differ in } a_t \implies\ & \text{put in the order of } a_t\\
\implies\ & \text{correct}
\end{aligned}
$$

**Case 2**

$$
\begin{aligned}
\text{equal in } a_t \implies\ & \text{the same order as by the previous } t \text{ digits} && \text{(stable)}\\
\implies\ & \text{correct} && \text{(IH)}
\end{aligned}
$$

> Example, the pass on $a_2$: 329 before 720 ($3 < 7$), 436 before 457 (both 4, kept as $36 < 57$).

- both cases: correctly sorted by the low-order $t + 1$ digits
- $t = d$: sorted by all $d$ digits → **sorted**

> [!IMPORTANT]
>
> The digit sort **must be stable**:
>
> - an unstable pass on $a_2$ may output 457 before 436, both with $a_2 = 4$
> - it would undo the order of the lower digits

> Least significant first, as the **last pass decides**: most significant first ends sorted by the ones digit.

### 3.5 Running Time and Choice of Base

- Given $n$ integers, each $< M$, in base $k$:
  - each has $d = \lceil\log_k M\rceil$ digits, a digit in $\{0, 1, \dots, k-1\}$ (e.g. $M = 1000$, $k = 10$: $d = 3$)
  - **counting sort** as the auxiliary stable sort: **$\boldsymbol{\Theta(n + k)}$ per digit**

$$
T = \Theta\big((n+k)d\big) = \Theta\big((n+k)\log_k M\big)
$$

- **Total time minimized for $\boldsymbol{k = n}$**, up to a constant factor:

**Case 1**

$$
\begin{aligned}
k \le n \implies\ & (n+k)\log_k M\\
\ge\ & n\log_k M\\
\ge\ & n\log_n M && (\log_k M \ge \log_n M)
\end{aligned}
$$

**Case 2**

$$
\begin{aligned}
k \ge n \implies\ & (n+k)\log_k M\\
\ge\ & k\log_k M = \frac{k}{\ln k}\ln M\\
\ge\ & \frac{n}{\ln n}\ln M && \big(\tfrac{k}{\ln k}\ \uparrow\big)\\
=\ & n\log_n M
\end{aligned}
$$

- $k = n$ costs $2n\lceil\log_n M\rceil$:

$$
T = \Theta(n\lceil\log_n M\rceil) = \Theta(n) \quad \text{if } M \le n^c \text{ for some constant } c > 0
$$

- **In practice we expect $\boldsymbol{M}$ to grow as $\boldsymbol{n}$ grows, and we assume $\boldsymbol{M < n^c}$**, so both sort in $\Theta(n)$:
  - $M = O(n)$: counting sort
  - any $M = O(n^c)$: radix sort with base $k = n$

> [!NOTE]
>
> **Q. Remember that in radix sort the complexity is $\boldsymbol{\Theta((n+k)d)}$. I assume that you are familiar with counting sort and radix sort and what the various parameters represent, otherwise you can re-derive them from scratch with simple arguments.**
>
> **Choose one or more correct statements:**
>
> a) Counting sort has complexity $\Theta(n)$ when $k$ (the maximum value of the keys) grows as $O(n^{1.5})$.
>
> **b) Counting sort has complexity $\boldsymbol{\Theta(n)}$ when $\boldsymbol{k}$ is $\boldsymbol{O(1)}$.**
>
> **c) In radix sort $\boldsymbol{k, d}$ are parameters to be determined and increasing $\boldsymbol{k}$ decreases $\boldsymbol{d}$.**
>
> d) Radix sort is not applicable if the maximum value $M$ of a key is increasing faster than a polynomial in $n$.
>
> **e) Radix sort is asymptotically more efficient than mergesort if $\boldsymbol{M}$ grows $\boldsymbol{O(n^c)}$ but has same complexity if $\boldsymbol{M}$ grows $\boldsymbol{\Theta(n^{\log n})}$.**
>
> f) if the keys are sorted, then radix sort takes $O(n)$ time. *(2021 midterm)*
>
> a) ❌: $\Theta(n + k)$ with $k = n^{1.5}$ is $\Theta(n^{1.5})$; $\Theta(n)$ needs $k = O(n)$
>
> b) ✅: $\Theta(n + k) = \Theta(n)$
>
> c) ✅: we choose the base $k$; then $d = \lceil\log_k M\rceil$ falls as $k$ grows, the tradeoff
>
> d) ❌: radix sort sorts any integers, only slower for larger $M$: $\Theta(n\log_n M)$
>
> e) ✅: best base $k = n$, against mergesort's $\Theta(n\log n)$:
>
> $$
> \Theta(n\log_n M) = \begin{cases}\Theta(n) & M = O(n^c)\\ \Theta(n\log n)\text{, the same} & M = \Theta(n^{\log n}),\ \log_n M = \log n\end{cases}
> $$
>
> f) ❌: every pass scans all keys whatever their order: $\Theta((n+k)d)$, e.g. $\Theta(n\log n)$ for sorted keys $< n^{\log n}$
