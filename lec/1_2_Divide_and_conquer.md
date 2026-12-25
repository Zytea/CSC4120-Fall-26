# Lec 1.2–1.3: Divide and Conquer, Recurrences, Peak Finding

## Exam Facts

- **Divide and conquer (D&C)**:
  - **steps**: 1) **divide** into **smaller** parts of the same type, 2) **conquer** each by a recursive call, 3) **combine**
  - **no parallelism** → the calls' times **add**:

    $$
    T(n) = \text{divide\_time}(n) + \sum_{i=1}^{k} T(n_i) + \text{combine\_time}(n), \qquad n_i < n
    $$

- **Sorting**:

| | Insertion sort | Mergesort |
|---|---|---|
| worst | $\Theta(n^2)$: input $n, \dots, 1$, $\frac{n(n-1)}{2}$ swaps | $\Theta(n\log n)$ |
| best | $\Theta(n)$: sorted input | $\Theta(n\log n)$: every input, sorted too |
| in place | ✅ | ❌: the merge writes a new array, $\Theta(n)$ extra |
| more | # swaps = # inversions<br>$k$-sorted list: $O(nk)$ | 4-way split: $4T(\frac{n}{4}) + \Theta(n)$, still $\Theta(n\log n)$ |

- **Solving a recurrence** = adding up the cost of every level of its recursion tree, the **level sums**:

  $$
  T(n) = \sum_{i = 0}^{\text{depth}} \text{cost of level } i, \qquad \text{a leaf costs } \Theta(1)
  $$

  - **expansion** = **recursion tree**:
    - unroll or draw the levels
    - replace every $O(1)$ by an explicit $c$ first
  - **master theorem** = the level sums of $aT(\frac{n}{b}) + f(n)$, done once for all
  - **substitution** **proves** a given bound by induction:
    1. the **exact** IH: $T(n) \le cn$, never $(c + 1)n$
    2. subtract a lower-order term if it fails by one
    3. ground the base cases
- **Geometric sum** $S = 1 + x + \dots + x^h$, constant $x > 0$:

  $$
  S = \begin{cases}\Theta(1) & x < 1\text{: the first term}\\ \Theta(h) & x = 1\text{: the \# of terms}\\ \Theta(x^h) & x > 1\text{: the last term}\end{cases}
  $$

- **Master theorem**, $T(n) = aT(\frac{n}{b}) + f(n)$, constants $a \ge 1$, $b > 1$:

  $$
  \log_b n \text{ levels}, \qquad \text{level } i \text{ costs } a^i f\Big(\frac{n}{b^i}\Big), \qquad L(n) = a^{\log_b n} = n^{\log_b a} \text{ leaves}
  $$

  - **always compare $\boldsymbol{f(n)}$ with $\boldsymbol{L(n)}$**:

| Case | Condition, constant $\boldsymbol{\varepsilon > 0}$ | Level costs, root → leaves | $\boldsymbol{T(n)}$ |
|---|---|---|---|
| 1. **leaves dominate** | $f = O(n^{\log_b a - \varepsilon})$ | grow geometrically | $\Theta(L)$ |
| 2. **roughly equal levels** | $f = \Theta(L\log^k n)$, $k > -1$ | level $i$: $\Theta\big(L(\log_b n - i)^k\big)$ | $\Theta(L\log^{k+1} n)$ |
| | $k = -1$ | the same, a harmonic sum | $\Theta(L\log\log n)$ |
| | $k < -1$ | the same, a convergent sum | $\Theta(L)$ |
| 3. **root dominates** | $f = \Omega(n^{\log_b a + \varepsilon})$ **and regularity** $af(\frac{n}{b}) \le sf(n)$, $s < 1$ | shrink geometrically | $\Theta(f)$ |

- **$\boldsymbol{f = n^d}$**:
  - regularity is automatic
  - compare $a$ with $b^d$:

    $$
    T(n) = aT(\frac{n}{b}) + n^d = \begin{cases}\Theta(n^d) & a < b^d\\ \Theta(n^d\log n) & a = b^d\\ \Theta(n^{\log_b a}) & a > b^d\end{cases}
    $$

- **General system**, $q$ calls:

  $$
  T(n) = \sum_{i=1}^{q} a_iT(g_i(n)) + f(n), \qquad N(n) = \sum_{i=1}^{q} a_iN(g_i(n))
  $$

  - the leaves $N(n)$, then $f$ against them:

| Calls | Leaves $\boldsymbol{N(n)}$ | The course's case |
|---|---|---|
| $T(b_in + h_i(n))$, $0 < b_i < 1$, $\lvert h_i(n) \rvert = O(\frac{n}{\log^2 n})$ | $n^p$, $\sum_{i=1}^{q} a_ib_i^p = 1$ | $aT(\frac{n}{b})$: $n^p = L$ |
| $T(n - c_i)$ | $r^n$, $\sum_{i=1}^{q} a_ir^{-c_i} = 1$ | $aT(n - c)$: expansion |
| $T(n^{1/b})$ | $(\log n)^{\log_b a}$ | $m = \log n$ |

- **Akra–Bazzi** for the factor calls, $s = \sum_{i=1}^{q} a_ib_i^d$ for $f = n^d$:

  $$
  T(n) = \Theta\Big(n^p\Big(1 + \int_1^n \frac{f(u)}{u^{p+1}}\,du\Big)\Big), \qquad f = n^d:\ \begin{cases}\Theta(n^d) & s < 1\\ \Theta(n^d\log n) & s = 1\\ \Theta(n^p) & s > 1\end{cases}
  $$

- **One subtracting call**:

  $$
  aT(n - c) + n^k = \begin{cases}\Theta(n^k) & a < 1\\ \Theta(n^{k+1}) & a = 1\\ \Theta(a^{n/c}) & a > 1\end{cases}
  $$

- **Floors, ceilings and constant shifts** inside $T(\cdot)$ never change the answer:
  - the $h_i(n)$ above
  - $U(n) = T(n + c)$ removes a shift

- **Standard answers**:

| $\boldsymbol{T(n)}$ | Solution | How |
|---|---|---|
| $T(\frac{n}{2}) + \Theta(1)$ | $\Theta(\log n)$ | case 2: binary search, 1D peak |
| $T(\frac{n}{2}) + \Theta(n)$ | $\Theta(n)$ | case 3: 2D peak, window frame |
| $2T(\frac{n}{2}) + \Theta(n)$ | $\Theta(n\log n)$ | case 2: mergesort |
| $3T(\frac{n}{2}) + \Theta(n)$ | $\Theta(n^{\log_2 3})$ | case 1 |
| $4T(\frac{n}{2}) + n$ | $\Theta(n^2)$ | case 1 |
| $2T(\frac{n}{2}) + n\log n$ | $\Theta(n\log^2 n)$ | case 2, $k = 1$ |
| $2T(\frac{n}{2}) + \frac{n}{\log n}$ | $\Theta(n\log\log n)$ | case 2, $k = -1$ |
| $2T(\frac{n}{2}) + 1$ | $\Theta(n)$ | case 1<br>exactly $n - 1$ for $T(1) = 0$ (DPV 2.12) |
| $T(n - 1) + n$ | $\Theta(n^2)$ | expansion |
| $2T(n - 1) + 1$ | $\Theta(2^n)$ | expansion |
| $T(\sqrt n) + 1$ | $\Theta(\log\log n)$ | $m = \log n$ |
| $2T(\sqrt n) + \log n$ | $\Theta(\log n\log\log n)$ | $m = \log n$ |
| $T(\frac{n}{3}) + T(\frac{2n}{3}) + cn$ | $\Theta(n\log n)$ | $s = \frac13 + \frac23 = 1$ |
| $T(\frac{n}{2}) + T(\frac{n}{4}) + T(\frac{n}{8}) + n$ | $\Theta(n)$ | $s = \frac78 < 1$ |
| $T(\frac{n}{2}) + T(\frac{n}{4}) + T(\frac{n}{8}) + \sqrt n$ | $\Theta(n^p)$, $p \approx 0.879$ | $s \approx 1.56 > 1$: $x + x^2 + x^3 = 1$, $x = 2^{-p}$ |

- **Peak**:
  - an element **not smaller** than its neighbours ($\le 2$ in 1D, $\le 4$ in 2D)
  - one always exists: the maximum
  - find **any** one:

| Algorithm | Time |
|---|---|
| 1D scan | worst $\Theta(n)$, best $\Theta(1)$, average $O(1)$ on random input |
| 1D D&C: recurse toward a larger neighbour of the middle | $T(\frac{n}{2}) + O(1) = \Theta(\log n)$ |
| 2D walk uphill, or the global max | $\Theta(n^2)$ |
| 2D column maxima + 1D | $\Theta(n^2)$ |
| 2D lazy column maxima | $\Theta(n\log n)$ |
| 2D **window frame**: boundary + middle row + middle column, $\approx 6n$ cells | $T(\frac{n}{2}) + cn = \Theta(n)$ |

- **Correct D&C reduction**:
  1. the subproblem **contains a solution** of the original
  2. its **termination condition** returns a solution of the original
     - the cross breaks this: **artificial boundary peaks**
     - so does testing every window cell instead of only the window max

| Question | Method |
|---|---|
| complexity of a D&C algorithm | $T(n) = aT(\frac{n}{b}) + \text{divide} + \text{combine}$, then solve it |
| merge $k$ sorted arrays of $n$ elements | in pairs: $\log k \times \Theta(nk) = \Theta(nk\log k)$<br>one at a time: $\sum_{i=2}^{k}\Theta(in) = \Theta(nk^2)$ |
| count the inversions | mergesort<br>outputting a right element while $r$ left ones wait adds $r$<br>$\Theta(n\log n)$ |
| search a sorted array of unknown length | probe $A[1], A[2], A[4], \dots$ until $\ge x$<br>then binary search that range: $O(\log n)$ |
| find $i$ with $A[i] = i$, $A$ sorted and distinct | binary search on $A[i] - i$, which is nondecreasing: $O(\log n)$ |
| $\Theta$ of $aT(\frac{n}{b}) + f(n)$ | master theorem: compare $f$ with $L = n^{\log_b a}$<br>check regularity in case 3 |
| $aT(n - c) + f(n)$ | expansion: $T(n) = \sum_{i=0}^{n/c} a^if(n - ic)$ |
| unequal parts, $\sum_{i=1}^{q} a_iT(b_in) + f(n)$ | $s = \sum_{i=1}^{q} a_ib_i^d$ vs 1, or Akra–Bazzi with $\sum_{i=1}^{q} a_ib_i^p = 1$ |
| $T(\sqrt n) + f(n)$ | $m = \log n$, $S(m) = T(2^m)$, then the master theorem |
| the allowed master theorem misses $f$ (no regularity, $f \ne n^d$) | sandwich $f_1 \le f \le f_2$, both covered<br>$T_{f_1} \le T \le T_{f_2}$, equal → $T$ |
| prove $T(n) \le g(n)$ (substitution) | induction:<br>1. the exact IH, with its own constant<br>2. short by a lower-order term → subtract one from the IH<br>3. ground the base cases |
| what went wrong in an expansion or induction | $\log n$ terms $O(1)$ summed as $O(1)$<br>or $T(n) \le cn + n$ taken for $T(n) \le cn$ |
| is a D&C reduction correct? | check both:<br>the subproblem holds a solution of the original<br>its termination condition returns one |
| average # steps of a scan on random input | $E[K] = \sum_{k=1}^{n} P(K \ge k)$ |
| majority element with equality tests only | pair up, drop unequal pairs, keep one of each equal pair<br>$T(\frac{n}{2}) + O(n) = O(n)$<br>then count the last candidate |

## 1. Divide and Conquer

- ==**Divide and conquer (D&C)**==: reduce the solution of a problem to solving **smaller** problems of the same type:
  1. **divide** the input into multiple smaller (usually disjoint) parts
  2. **conquer** each part separately, by recursive calls
  3. **combine** the results of the calls
- A **general-purpose** technique: recursion is easier than guessing a customized solution.
- Its running time is a ==**recurrence**==, with $T(n)$ = the **worst-case** running time on inputs of size $n$:

  $$
  T(n) = \text{divide\_time}(n) + \sum_{i=1}^{k} T(n_i) + \text{combine\_time}(n), \qquad n_i < n
  $$

  - **no parallelism**: the recursive calls run one after another → their times **add**
- ==**Recursion tree**==: one node per invocation.
  - a node costs only its invocation's own work, not its recursive calls ("paid to the bank")
  - $T(n)$ = the sum of all node costs
  - e.g. $T(n) = 2T(\frac{n}{2}) + 4n$: the root pays $4n$, each of its 2 children $\frac{4n}{2}$

## 2. Sorting

- ==**Sorting**==: output the permutation $B$ of the input array $A[0..n-1]$ with $B[0] \le B[1] \le \cdots \le B[n-1]$.
- ==**In place**==: $A$ itself is **modified into** $B$, with $O(1)$ extra space.

### 2.1 Insertion Sort

- **In place** (only swaps), not D&C: for $i = 1, \dots, n-1$, with $A[0..i-1]$ sorted, swap $A[i]$ left into its position:

```python
def insertion_sort(a):
    for i in range(1, len(a)):              # invariant: a[:i] is sorted
        j = i
        while j > 0 and a[j] < a[j - 1]:    # move a[i] left to its place
            a[j], a[j - 1] = a[j - 1], a[j]
            j -= 1
```

> Two bugs of the slide's code:
>
> - `for i in range(1, n-1)` never inserts the last element: `range` excludes its end
> - its sentinel `A[-1] = -∞` is the last element in Python: the test `j > 0` replaces it

- Worst case $T(n)$:
  - **at most** $O(n^2)$: 2 nested loops of $\le n$ steps each
  - **at least** $\Omega(n^2)$: the input $n, n-1, \dots, 2, 1$ makes $i$ comparisons and swaps at step $i$:

    $$
    \sum_{i=1}^{n-1} i = \frac{n(n-1)}{2} \quad\Rightarrow\quad T(n) = \Theta(n^2)
    $$

- Best case: a sorted input fails every `while` test at once → **$\boldsymbol{\Theta(n)}$**.
- ==**Inversion**==: a pair $i < j$ with $a[i] > a[j]$.
- Each swap removes exactly one inversion → # swaps = # inversions, time $\Theta(n + \#\text{inversions})$.

> [!NOTE]
>
> **Q. Suppose that our list of size $\boldsymbol{n}$ is being sorted with insertion sort, and each element is at most $\boldsymbol{k}$ away from its final position ($\boldsymbol{k}$-sorted list). What is the asymptotic complexity if a) $\boldsymbol{k = O(1)}$, b) $\boldsymbol{k = \frac{n}{2}}$, and why?** *(HW1, 2024 HW1)*
>
> Each element makes **$\boldsymbol{\le k}$ swaps** → $T(n) = O(n + nk)$:
>
> - $x$: the element at index $j$
> - $y$: any of the $j - k$ elements with final index $< j - k$
>
> $$
> \begin{aligned}
> & \text{final index of } x \ge j - k && (\le k \text{ away})\\
> \implies\ & y < x\\
> & y \text{ sits at index} < (j - k) + k = j && (\le k \text{ away})\\
> \implies\ & \text{all } j - k \text{ such } y \text{ are among the } j \text{ elements before } x\\
> \implies\ & \text{at most } j - (j - k) = k \text{ of them are larger}
> \end{aligned}
> $$
>
> **a) $\boldsymbol{k = O(1)}$**: $O(n)$, and the loop visits all $n$ elements → **$\boldsymbol{\Theta(n)}$**.
>
> **b) $\boldsymbol{k = \frac{n}{2}}$**: $O(n^2)$, and the input $\frac n2 + 1, \dots, n, 1, \dots, \frac n2$ is $\frac n2$-sorted with $(\frac n2)^2$ inversions → **$\boldsymbol{\Theta(n^2)}$**.

### 2.2 Mergesort

- Solve sort$(A[0..n-1])$ by solving sort$(A[0..\frac{n}{2}-1])$ and sort$(A[\frac{n}{2}..n-1])$, then combining → ==**mergesort**==:
  1. **divide** the data set in half
  2. **conquer**: sort each half recursively
  3. **merge** the results

```text
   9   3   4 220   1 │   3  10   5   8   7   2     divide in half
   1   3   4   9 220 │   2   3   5   7   8  10     sort each half recursively
   1   2   3   3   4   5   7   8   9  10 220       merge
```

```python
def merge_sort(a):
    if len(a) <= 1:
        return a
    mid = len(a) // 2
    return merge(merge_sort(a[:mid]), merge_sort(a[mid:]))

def merge(x, y):                      # x, y sorted
    z, i, j = [], 0, 0
    while i < len(x) and j < len(y):  # append the smaller front
        if x[i] <= y[j]:
            z.append(x[i]); i += 1
        else:
            z.append(y[j]); j += 1
    return z + x[i:] + y[j:]          # one list is used up: append the other's rest
```

- `merge` is correct: the smaller front is the smallest element left.
- `merge` costs $\Theta(k + l)$ for lengths $k$, $l$: $O(1)$ per output element.
- Time:
  1. **divide**:
     - $\Theta(n)$: the slices copy
     - $\Theta(1)$ with indices
  2. **recursion**: $2T(\frac{n}{2})$
  3. **merge**: $\Theta(n)$

  $$
  T(n) = 2T(\frac{n}{2}) + \Theta(n) = \Theta(n\log n)
  $$

> [!NOTE]
>
> **Q. Is splitting the array in half, sorting each half, and merging automatically cheaper than sorting directly — what has to be true for that to actually pay off?** *(pre-lecture)*
>
> ❌, not automatically: only if the **combine is cheap**:
>
> - merging two sorted halves costs $\Theta(n)$ → $T(n) = \Theta(n\log n)$
> - insertion sort on $[9, 7, 5, 3, 2, 1]$: $\frac{n(n-1)}{2} = 15$ shifts

> [!NOTE]
>
> **Q. Can mergesort be done "in place"?** *(slide question)*
>
> ❌, with this merge:
>
> - it writes its $k + l$ outputs into a new array → $\Theta(n)$ extra space
> - insertion sort is in place, but $\Theta(n^2)$

> [!NOTE]
>
> **Q. True or False, with a simple 2-line explanation: running merge sort on an array of size $\boldsymbol{n}$ which is already correctly sorted takes $\boldsymbol{O(n)}$ time.** *(2021 midterm)*
>
> ❌: **best = worst** $= \Theta(n\log n)$:
>
> - the split ignores the values → still $\log_2 n$ levels, each merging all $n$ elements
> - merging two sorted halves of size $k$ still takes $k$ comparisons

> [!NOTE]
>
> **Q. A $\boldsymbol{k}$-way merge: you have $\boldsymbol{k}$ sorted arrays of $\boldsymbol{n}$ elements each, to combine into one sorted array of $\boldsymbol{kn}$ elements.** *(DPV 2.19, Stanford online quiz 1, Stanford online final, CS3001 tutorial 3)*
>
> **(a) Merge the first two arrays, then merge in the third, then the fourth, and so on. What is the time complexity, in terms of $\boldsymbol{k}$ and $\boldsymbol{n}$?**
>
> **$\boldsymbol{\Theta(nk^2)}$**: the $j$-th merge outputs $(j + 1)n$ elements:
>
> $$
> \sum_{j=1}^{k-1} (j + 1)n = \Theta(nk^2)
> $$
>
> **(b) Give a more efficient solution, using divide and conquer.**
>
> **$\boldsymbol{\Theta(nk\log k)}$**: merge the arrays in pairs, then the results in pairs, and so on:
>
> - $\lceil\log_2 k\rceil$ rounds, as in mergesort's levels
> - each round touches all $nk$ elements once
>
> $$
> T(k) = 2T(\frac{k}{2}) + \Theta(nk) = \Theta(nk\log k)
> $$
>

> [!NOTE]
>
> **Q. Count the inversions of an array (pairs $\boldsymbol{i < j}$ with $\boldsymbol{a[i] > a[j]}$) in $\boldsymbol{O(n\log n)}$, by divide and conquer.** *(Stanford online PA1, Berkeley CS170 discussion 2)*
>
> - **Idea**: mergesort that also counts:
>   - inversions inside each half: recursively
>   - split inversions, one element per half:
>     - the merge outputs the right front $y$ before the rest $x[i:]$ of the left half
>     - $y$ is smaller than all $\lvert x \rvert - i$ of them: $\lvert x \rvert - i$ split inversions
>
> ```python
> def sort_and_count(a):                # returns (sorted a, # inversions)
>     if len(a) <= 1:
>         return a, 0
>     mid = len(a) // 2
>     x, cx = sort_and_count(a[:mid])
>     y, cy = sort_and_count(a[mid:])
>     z, i, j, split = [], 0, 0, 0
>     while i < len(x) and j < len(y):
>         if x[i] <= y[j]:
>             z.append(x[i]); i += 1
>         else:
>             z.append(y[j]); j += 1
>             split += len(x) - i          # y[j] < every remaining x
>     return z + x[i:] + y[j:], cx + cy + split
> ```
>
> - **Cost**: mergesort's recurrence, $\Theta(n\log n)$
> - counting split pairs by a double loop instead: $2T(\frac{n}{2}) + \Theta(n^2) = \Theta(n^2)$, no gain

### 2.3 Document Distance

> [!NOTE]
>
> **Q. Document distance: the "distance" between two text files is the angle between their word frequency vectors, $\boldsymbol{d(x, y) = \arccos\left(\frac{\operatorname{innerProduct}(x, y)}{\operatorname{norm}(x) \cdot \operatorname{norm}(y)}\right)}$.** *(2024 PA1)*
>
> $W$ = # words, $\ell$ = # lines, $m$ = # distinct words of a file.
>
> **1. Run the code and report the running time. For each of the following changes, compare the running time, analyze why we get improvement (or why not), identify it using `cProfile`:**
>
> The given code turns a file's lines into its words, then into a vector of `[word, freq]` pairs.
>
> `cProfile` puts the time in these three:
>
> ```python
>     def get_words_from_line_list(L):       # Θ(Wℓ)
>         word_list = []
>         for line in L:
>             words_in_line = get_words_from_string(line)
>             word_list = word_list + words_in_line   # a new list: copies every word so far
>         return word_list
>
>     def count_frequency(word_list):        # Θ(Wm): a linear search per word
>         L = []
>         for new_word in word_list:
>             for entry in L:
>                 if new_word == entry[0]:
>                     entry[1] = entry[1] + 1
>                     break
>             else:
>                 L.append([new_word, 1])
>         return L
>
>     def inner_product(L1, L2):             # Θ(m1·m2): every pair of entries
>         sum = 0.0
>         for word1, count1 in L1:
>             for word2, count2 in L2:
>                 if word1 == word2:
>                     sum += count1 * count2
>         return sum
> ```
>
> **2. Change concatenate to extend in `get_words_from_line_list`.**
>
> ```python
>     def get_words_from_line_list(L):       # Θ(W)
>         word_list = []
>         for line in L:
>             words_in_line = get_words_from_string(line)
>             word_list.extend(words_in_line)  # appends in place
>         return word_list
> ```
>
> $$
> \sum_{i=1}^{\ell}(w_1 + \cdots + w_i) = \Theta(W\ell) \;\to\; \sum_{i=1}^{\ell} w_i = W, \qquad w_i = \#\text{words in line } i
> $$
>
> **3. Sort the document vector.**
>
> `insertion_sort` each vector by word: $\Theta(m^2)$.
>
> `inner_product` then walks both like a merge: $\Theta(m_1m_2) \to \Theta(m_1 + m_2)$.
>
> ```python
>     def inner_product(L1, L2):             # L1, L2 sorted by word
>         sum, i, j = 0.0, 0, 0
>         while i < len(L1) and j < len(L2):
>             if L1[i][0] == L2[j][0]:       # a common word
>                 sum += L1[i][1] * L2[j][1]
>                 i, j = i + 1, j + 1
>             elif L1[i][0] < L2[j][0]:      # only in L1
>                 i += 1
>             else:                          # only in L2
>                 j += 1
>         return sum
> ```
>
> **4. Change sorting from insertion sort to merge sort. Implement merge sort.**
>
> `merge_sort` on the pairs, comparing the words `A[i][0]`: $\Theta(m^2) \to \Theta(m\log m)$.
>
> **5. Use dictionaries instead of lists. Implement the algorithm using dictionaries instead of lists.**
>
> A dict is a hash table, $O(1)$ expected per lookup: no linear search, and no sort.
>
> ```python
>     def count_frequency(word_list):        # Θ(W) expected
>         freq = {}
>         for w in word_list:
>             freq[w] = freq.get(w, 0) + 1
>         return freq
>
>     def inner_product(d1, d2):             # Θ(m2) expected: one pass, lookups in d1
>         return sum(c * d1[w] for w, c in d2.items() if w in d1)
> ```
>
> | Version | `get_words_from_line_list` | `count_frequency` | Sort | `inner_product` |
> |---|---|---|---|---|
> | 1. given | $\Theta(W\ell)$ | $\Theta(Wm)$ | none | $\Theta(m_1m_2)$ |
> | 2. `extend` | $\Theta(W)$ | $\Theta(Wm)$ | none | $\Theta(m_1m_2)$ |
> | 3. sorted | $\Theta(W)$ | $\Theta(Wm)$ | $\Theta(m^2)$ | $\Theta(m_1 + m_2)$ |
> | 4. merge sort | $\Theta(W)$ | $\Theta(Wm)$ | $\Theta(m\log m)$ | $\Theta(m_1 + m_2)$ |
> | 5. dict | $\Theta(W)$ | $\Theta(W)$ expected | none | $\Theta(m_2)$ expected |
>
> → 3 and 4 barely change the total: `count_frequency`'s $\Theta(Wm)$ dominates until 5.

## 3. Solving Recurrences

- Solving = writing $T(n)$ in ==**closed form**==, with no $T$ on the right side.
- Base cases, on small fixed $n$, cost $\Theta(1)$.
- ==**Level sums**==: the cost of each level of the recursion tree, added over all levels.
  - **expansion** = the **recursion tree**, one method that computes them
    - the slides: "by expansion: the recursion tree method"
  - the **master theorem** = the level sums of $aT(\frac{n}{b}) + f(n)$, done once for all
  - **substitution** instead proves a given bound, by induction

### 3.1 Geometric Sums and Logarithms

- With a constant $x > 0$ and $h = h(n)$ increasing in $n$:

  $$
  S = 1 + x + x^2 + \cdots + x^h = \frac{x^{h+1} - 1}{x - 1} \qquad (x \ne 1)
  $$

| $\boldsymbol{x}$ | Bound | $\boldsymbol{S}$ |
|:---:|:---:|---|
| $x < 1$ | $1 \le S \le \frac{1}{1-x}$ | $\Theta(1)$: $\Theta$ of the **first** term |
| $x = 1$ | $S = h + 1$ | $\Theta(h)$ |
| $x > 1$ | $x^h \le S < \frac{x^{h+1}}{x-1} = \frac{x}{x-1}x^h$ | $\Theta(x^h)$: $\Theta$ of the **last** term |

- $n$ can be divided by $b$ about $\log_b n$ times until what is left is less than $b$.
- The base doesn't matter inside $\Theta$:

  $$
  \log_a n = \log_a b\,\log_b n = \Theta(\log n)
  $$

- An $a$-ary tree of depth $\log_b n$ has $L$ leaves, by the **power swap** $x^{\log_a y} = y^{\log_a x}$:

  $$
  L = a^{\log_b n} = n^{\log_b a}
  $$

### 3.2 Expansion

- ==**Expansion**== (iterating the recurrence):
  - substitute the recurrence into itself until the base case, then sum what accumulated
  - each substitution adds one **level** of the recursion tree
  - **replace every $\boldsymbol{O(\cdot)}$ by an explicit constant first**

> [!NOTE]
>
> **Q. We shall prove using the expansion method that in our example recurrence $\boldsymbol{T(n) = T(\frac{n}{2}) + O(1)}$, $\boldsymbol{T(n) = O(1)}$. In the next steps we use the obvious property that summing two terms bounded by some constants gives a term that is also bounded by a constant, i.e., $\boldsymbol{O(1) + O(1) = O(1)}$.**
>
> $$
> \begin{aligned}
> T(n) &= T(\frac{n}{2}) + O(1) = \big(T(\frac{n}{4}) + O(1)\big) + O(1) = T(\frac{n}{4}) + O(1)\\
>      &= \cdots = T(1) + O(1) = O(1) + O(1) = O(1)
> \end{aligned}
> $$
>
> **What went wrong here?** *(Recitation 2)*
>
> **The expansion step**:
>
> - $O(1)$ means one constant $c$ for all $n$
> - each step adds its own constant, and the $\log n$ of them add up to $\Theta(\log n)$
>
> With an explicit $c$:
>
> $$
> \begin{aligned}
> T(n) &\le T(\frac{n}{2}) + c \le T(\frac{n}{4}) + 2c \le \cdots \le T(\frac{n}{2^i}) + ic\\
>      &\le T(1) + c\log n = O(\log n)
> \end{aligned}
> $$

> [!NOTE]
>
> **Q. The expansion method: for $\boldsymbol{T(n) = 2T(\frac{n}{2}) + O(n)}$, write $\boldsymbol{O(n)}$ as $\boldsymbol{\le cn}$ and expand until a pattern emerges: $\boldsymbol{T(n) \le 2^kT(\frac{n}{2^k}) + kcn}$; with $\boldsymbol{k = \log_2 n}$, $\boldsymbol{T(n) \le nT(1) + cn\log_2 n = O(n\log n)}$.** *(DPV 2.3)*
>
> **(a) Do the same for $\boldsymbol{T(n) = 3T(\frac{n}{2}) + O(n)}$. What is the general $\boldsymbol{k}$-th term, and which $\boldsymbol{k}$ gives the answer?**
>
> $$
> \begin{aligned}
> T(n) &\le 3T(\frac{n}{2}) + cn \le 9T(\frac{n}{4}) + \tfrac32 cn + cn \le \cdots &&\\
>      &\le 3^kT\Big(\frac{n}{2^k}\Big) + cn\sum_{i=0}^{k-1}\Big(\frac32\Big)^i && \text{(}k\text{-th term)}\\
>      &\le n^{\log_2 3}T(1) + 2cn\Big(\frac32\Big)^{\log_2 n} = O(n^{\log_2 3}) && (k = \log_2 n,\ 3^{\log_2 n} = n^{\log_2 3})
> \end{aligned}
> $$
>
> **(b) Now try $\boldsymbol{T(n) = T(n - 1) + O(1)}$, which the master theorem does not cover.**
>
> $$
> \begin{aligned}
> T(n) &\le T(n - k) + kc\\
>      &\le T(1) + (n - 1)c = O(n) && (k = n - 1)
> \end{aligned}
> $$

- ==**Binary search**== for $x$ in a sorted $A[1..n]$: compare $x$ with $A[\frac{n}{2}]$, then recurse on the half that can hold $x$:

  $$
  T(n) = T(\frac{n}{2}) + \Theta(1) = \Theta(\log n)
  $$

> [!NOTE]
>
> **Q. An infinite array $\boldsymbol{A}$ holds integers in sorted order in its first $\boldsymbol{n}$ cells, and $\boldsymbol{\infty}$ in the rest; $\boldsymbol{n}$ is not given. Describe an algorithm that takes an integer $\boldsymbol{x}$ and finds a position of $\boldsymbol{x}$, if any, in $\boldsymbol{O(\log n)}$ time.** *(DPV 2.16)*
>
> 1. probe $A[1], A[2], A[4], \dots$ until $A[2^k] \ge x$ ($\infty$ counts): $k = \lceil\log_2 n\rceil + O(1)$ probes
> 2. binary search $A[2^{k-1} + 1..2^k]$, a range of length $2^{k-1} < 2n$
>
> → $O(\log n)$ in total, without knowing $n$

> [!NOTE]
>
> **Q. Given a sorted array of distinct integers $\boldsymbol{A[1..n]}$, find out whether some index $\boldsymbol{i}$ has $\boldsymbol{A[i] = i}$. Give a divide-and-conquer algorithm that runs in time $\boldsymbol{O(\log n)}$.** *(DPV 2.17, Stanford online theory problems)*
>
> **Binary search on $\boldsymbol{B[i] = A[i] - i}$**, which is nondecreasing, for the value 0:
>
> $$
> A[i+1] \ge A[i] + 1 \;\Rightarrow\; B[i+1] = A[i+1] - (i + 1) \ge A[i] - i = B[i]
> $$
>
> $$
> \begin{cases} \text{found} & A[mid] = mid\\ \text{search right} & A[mid] < mid\text{: } B \le B[mid] < 0 \text{ on } 1..mid\\ \text{search left} & A[mid] > mid\end{cases}
> $$

### 3.3 Recursion Tree

- The expansion drawn level by level: **sum each level, then sum all levels**.
- ==**Unreliable**==, like any method that uses "…": easy to use informally and incorrectly.

  → a bound it gives is **proved** by substitution

**Mergesort**, $T(n) = 2T(\frac{n}{2}) + cn$:

```text
                   cn                       → cn
               /        \
          cn/2            cn/2              → cn
         /    \          /    \
     cn/4      cn/4  cn/4      cn/4         → cn       log n levels
      ⋮                          ⋮
    T(1) T(1)    ⋯    ⋯     T(1) T(1)       → n T(1)   n leaves
```

$$
T(n) = (cn)\log n + nT(1) = \Theta(n\log n)
$$

**$\boldsymbol{T(n) = T(\frac{n}{4}) + T(\frac{n}{2}) + n^2}$**, **without constructing the exact tree**:

```text
                      n²                       → n²
                  /        \
         (n/4)²                (n/2)²          → (5/16) n²
        /      \              /      \
 (n/16)²        (n/8)²  (n/8)²        (n/4)²   → (5/16)² n²
    ⋮                                             ⋮
   Θ(1)
```

- The children of a node of size $m$ cost $(\frac m4)^2 + (\frac m2)^2 = \frac{5}{16}m^2$ → the level costs **decrease** geometrically:

  $$
  n^2\left(1 + \frac{5}{16} + \Big(\frac{5}{16}\Big)^2 + \cdots\right) = \frac{16}{11}n^2
  $$

- leaves: 2 children per node, depth $\le \log_2 n$ → $\le n$ leaves, $O(n)$
- the root alone costs $n^2$ → **$\boldsymbol{T(n) = \Theta(n^2)}$**

**$\boldsymbol{T(n) = 4T(\frac{n}{2}) + n}$**:

- level $k$ has $4^k$ nodes of size $\frac{n}{2^k}$, costing $2^kn$
- the level costs **increase**: the $n^2$ leaves dominate

$$
T(n) = n\left(1 + 2 + \cdots + 2^{\log_2 n - 1}\right) + T(1)\,n^{\log_2 4} = \Theta(n^2)
$$

### 3.4 Substitution

- ==**Substitution method**==, the most general method: **prove a given bound by induction** on $n$:
  1. **IH**: the bound holds for every smaller argument
  2. **substitute** the IH into the recurrence and derive the **same** bound for $n$
  3. **solve** for the constants, and ground the base cases
- Induction is the basic way to prove an inequality about a recursively defined $T$.
- Replace $O$, $\Theta$ in the recurrence by explicit constants.
- Give the bound its own constant, never the recurrence's $c$.

**Mergesort**, $T(n) = 2T(\frac{n}{2}) + c_0n$, IH $T(x) \le c_1x\log x$ for $x < n$:

$$
\begin{aligned}
T(n) &\le 2c_1\tfrac n2\log\tfrac n2 + c_0n && \text{(IH)}\\
     &= c_1n\log n - (c_1 - c_0)n && (\log\tfrac n2 = \log n - 1)\\
     &\le c_1n\log n && \text{if } c_1 \ge c_0
\end{aligned}
$$

- **Base cases**: $c_1n\log n = 0$ at $n = 1$ → start at $n_0 = 2$.
  - e.g. $T(1) = 1$, $T(n) = 2T(\lfloor \frac{n}{2}\rfloor) + n$:
    - every chain passes through $n = 2$ or $3$
    - $c_1 = 2$ covers both: $T(2) = 4 \le 2 \cdot 2\log 2$, $T(3) = 5 \le 2 \cdot 3\log 3$

**Strengthen the hypothesis**: $T(n) = 4T(\frac{n}{2}) + n$, to prove $O(n^2)$:

- IH $T(k) \le ck^2$ gives $T(n) \le cn^2 + n$:
  - "$= O(n^2)$" is **wrong**: the IH itself, $T(n) \le cn^2$, must be proved
- IH **minus a lower-order term**, $T(k) \le c_1k^2 - c_2k$:

  $$
  \begin{aligned}
  T(n) &\le 4\left(c_1\tfrac{n^2}{4} - c_2\tfrac n2\right) + n\\
       &= c_1n^2 - c_2n - (c_2 - 1)n\\
       &\le c_1n^2 - c_2n && \text{if } c_2 \ge 1
  \end{aligned}
  $$

**$\boldsymbol{O}$ and $\boldsymbol{\Omega}$ separately**: $T(n) = 2T(\frac{n}{2}) + \Theta(n^2)$ means

$$
2T(\frac{n}{2}) + c'n^2 \le T(n) \le 2T(\frac{n}{2}) + cn^2
$$

- $O$, with IH $T(x) \le bx^2$, and $\Omega$, with IH $T(x) \ge b'x^2$:

  $$
  \begin{aligned}
  T(n) &\le \Big(\frac b2 + c\Big)n^2 \le bn^2 && \iff b \ge 2c\\
  T(n) &\ge \Big(\frac{b'}2 + c'\Big)n^2 \ge b'n^2 && \iff b' \le 2c'
  \end{aligned}
  $$

> [!IMPORTANT]
>
> - **Prove the exact form of the IH**: for $T(n) = 2T(\lfloor \frac{n}{2}\rfloor) + n$, this proves nothing:
>
>   $$
>   T(n) \le 2c\lfloor \frac{n}{2}\rfloor + n \le cn + n = O(n)
>   $$
>
>   - we needed $T(n) \le cn$, not $(c+1)n$: the extra $n$'s add up over the levels to the true $\Theta(n\log n)$
> - **A weaker bound also goes through**, true but **not tight**: $T(n) = 4T(\frac{n}{2}) + n$ with IH $T(k) \le ck^3$

> [!NOTE]
>
> **Q. Consider the recurrence $\boldsymbol{T(n) = T(n-2) + 2\log n}$. Prove using the substitution method that $\boldsymbol{T(n) = O(n\log n)}$.** *(2021 midterm)*
>
> IH: $T(k) \le ck\log k$ for $2 \le k < n$:
>
> $$
> \begin{aligned}
> T(n) &\le c(n-2)\log(n-2) + 2\log n && \text{(IH)}\\
>      &\le c(n-2)\log n + 2\log n && (\log(n-2) \le \log n)\\
>      &= cn\log n - (2c - 2)\log n \le cn\log n && \text{if } c \ge 1
> \end{aligned}
> $$
>
> - base: $n\log n = 0$ at $n = 1$ → ground at $n = 2, 3$
>   - every chain $n \to n - 2 \to \cdots$ passes through one of them
>   - take $c$ large enough that $T(2) \le 2c$ and $T(3) \le 3c\log 3$
> - tight: the first $\frac{n}{4}$ terms are each $\ge 2\log\frac n2$ → $T(n) \ge \frac n2\log\frac n2 = \Omega(n\log n)$

## 4. Master Theorem

### 4.1 Where $L(n)$ Comes From

- $T(n) = aT(\frac{n}{b}) + n^d$: level $i$ has $a^i$ nodes of size $\frac{n}{b^i}$, with $s = \frac{a}{b^d}$:

| Level | # nodes | Cost of level |
|:---:|:---:|:---:|
| $0$ | $1$ | $n^d$ |
| $1$ | $a$ | $a(\frac{n}{b})^d = s\,n^d$ |
| $i$ | $a^i$ | $s^in^d$ |
| $\log_b n$ | $a^{\log_b n} = L(n)$ | $L(n) \times 1$ |

$$
\text{Total cost} = \left(1 + s + s^2 + \cdots + s^{\log_b n}\right)n^d, \qquad s = \frac{a}{b^d}
$$

- $s$ = the **ratio between consecutive levels**: $a$ times more nodes, each $b^d$ times cheaper.
- A geometric sum with last term $s^{\log_b n}n^d = L(n)$:

  $$
  \text{Total cost} = \begin{cases}\Theta(L) & s > 1\text{: the leaves dominate}\\ \Theta(n^d\log n) & s = 1\text{: all levels equal}\\ \Theta(n^d) & s < 1\text{: the root dominates}\end{cases}
  $$
- $L = n^{\log_b s}\,n^d$ → $f = n^d$ and $L$ differ by a **polynomial** factor $n^{\pm\varepsilon}$ whenever $s \ne 1$.

> The slides here:
>
> - write the exponent as $k$: $n^k$, $s = \frac{a}{b^k}$
> - number the outcomes $f > L$, $f = L$, $f < L$ as "case 1, 2, 3"
>
> In the theorem and in answers, case 1 is $f < L$ (leaves dominate).

### 4.2 Statement

- Form: $T(n) = aT(\frac{n}{b}) + f(n)$, **constants** $a \ge 1$, $b > 1$, $f$ **asymptotically positive**.
  - $\log_b n$ levels and $L = n^{\log_b a}$ leaves

| Case | Condition, for a constant $\boldsymbol{\varepsilon > 0}$ | Level costs, root → leaves | $\boldsymbol{T(n)}$ |
|---|---|---|:---:|
| **1. Leaves dominate** | $f(n) = O(n^{\log_b a - \varepsilon})$ | increase geometrically: the leaves hold a constant fraction | $\Theta(L)$ |
| **2. Roughly equal levels** | $f(n) = \Theta(L\log^k n)$, $k > -1$ | level $i$ costs $\Theta\big(L(\log_b n - i)^k\big)$ | $\Theta(L\log^{k+1} n)$ |
| | $k = -1$ | the same, a harmonic sum | $\Theta(L\log\log n)$ |
| | $k < -1$ | the same, a convergent sum | $\Theta(L)$ |
| **3. Root dominates + regularity** | $f(n) = \Omega(n^{\log_b a + \varepsilon})$ **and** $af(\frac{n}{b}) \le s\,f(n)$, $s < 1$ | decrease geometrically: the root holds a constant fraction | $\Theta(f(n))$ |

- **Always compare $\boldsymbol{f(n)}$ with $\boldsymbol{L(n)}$.**
- Cases 1 and 3 need a **polynomial** gap: a factor $n^\varepsilon$, not just "smaller" or "larger".
- Case 2 for any real $k$, from the level sums:
  - level $i$ has $a^i$ nodes of size $\frac{n}{b^i}$
  - each costs $\Theta\big(\frac{L}{a^i}\log^k\frac{n}{b^i}\big)$ → the level costs $\Theta(L\,j^k)$, with $j = \log_b n - i$

  $$
  T(n) = \Theta\Big(L\sum_{j=1}^{\log_b n} j^k\Big) + \Theta(L) = \begin{cases}\Theta(L\log^{k+1} n) & k > -1\\ \Theta(L\log\log n) & k = -1 \text{: harmonic}\\ \Theta(L) & k < -1 \text{: convergent}\end{cases}
  $$

> The slides:
>
> - state case 2 for $k = 0, 1$ only
> - write cases 1 and 3 as $f = O(L^{1-\epsilon})$ and $f = \Omega(L^{1+\epsilon})$
>   - the same for $a > 1$
>   - for $a = 1$ ($L = 1$) use $n^{\mp\varepsilon}$, or $f = \Theta(1)$ (binary search) would wrongly fit case 1

> [!IMPORTANT]
>
> ==**Regularity condition**==, case 3 only: the children of a node cost at most $s < 1$ times the node, for all large $n$:
>
> $$
> af(\frac{n}{b}) \le s\,f(n)
> $$
>
> - automatic for $f = n^d$: $af(\frac{n}{b}) = \frac{a}{b^d}f(n)$, and $\frac{a}{b^d} < 1$ in case 3
> - check it for any other $f$

| $\boldsymbol{T(n)}$ | $\boldsymbol{L(n)}$ | $\boldsymbol{f(n)}$ vs $\boldsymbol{L(n)}$ | Case → $\boldsymbol{T(n)}$ |
|---|:---:|---|:---:|
| $2T(\frac{n}{3}) + n$ | $n^{\log_3 2}$ | $n = \Omega(n^{\log_3 2 + \varepsilon})$<br>$2 \cdot \frac n3 = \frac23 n$ | 3 → $\Theta(n)$ |
| $2T(\frac{n}{2}) + n\log n$ | $n$ | $n\log n = \Theta(L\log^1 n)$ | 2, $k = 1$ → $\Theta(n\log^2 n)$ |

- $2T(\frac{n}{2}) + n\log n$ is not case 3: $n\log n$ is larger than $L = n$, but not **polynomially** larger.
  - $\frac{\log n}{n^\varepsilon} \to 0$ for every $\varepsilon > 0$

> [!NOTE]
>
> **Q. Use the master theorem to solve the following recurrence: Exercises 1–5.** *(master theorem exercises)*
>
> | Ex. | $\boldsymbol{T(n)}$ | $\boldsymbol{a}$, $\boldsymbol{b}$ | $\boldsymbol{L(n)}$ | $\boldsymbol{f(n)}$ vs $\boldsymbol{L(n)}$ | Case → $\boldsymbol{T(n)}$ |
> |:---:|---|:---:|:---:|---|:---:|
> | 1 | $9T(\frac{n}{3}) + n$ | $9$, $3$ | $n^{\log_3 9} = n^2$ | $n = O(n^{2-\varepsilon})$, $\varepsilon = 1$ | 1 → $\Theta(n^2)$ |
> | 2 | $T(\frac{2n}{3}) + \Theta(1)$ | $1$, $\frac32$ | $n^{\log_{3/2} 1} = n^0 = 1$ | $1 = \Theta(n^0)$ | 2 → $\Theta(\log n)$ |
> | 3 | $3T(\frac{n}{4}) + n\log n$ | $3$, $4$ | $n^{\log_4 3} \approx n^{0.793}$ | $n\log n = \Omega(n^{0.793 + \varepsilon})$, $\varepsilon \approx 0.2$<br>$3\frac n4\log\frac n4 \le \frac34 n\log n$ | 3 → $\Theta(n\log n)$ |
> | 4 | $4T(\frac{n}{2}) + n^2$ | $4$, $2$ | $n^{\log_2 4} = n^2$ | $n^2 = \Theta(n^2)$ | 2 → $\Theta(n^2\log n)$ |
> | 5 | $7T(\frac{n}{3}) + \Theta(n^2)$ | $7$, $3$ | $n^{\log_3 7} \approx n^{1.771}$ | $n^2 = \Omega(n^{1.771 + \varepsilon})$, $\varepsilon \approx 0.229$<br>$7(\frac n3)^2 = \frac79 n^2$ | 3 → $\Theta(n^2)$ |
>
> Ex. 2: $T(\frac{2n}{3})$ divides $n$ by $b = \frac32$, and $a = 1$ gives a single leaf.

> [!NOTE]
>
> **Q. Give the solution in $\boldsymbol{\Theta(\cdot)}$ of each of the recurrences (apply Master Theorem):** *(2021 midterm)*
>
> $a = 3$, $b = 2$, $L = n^{\log_2 3}$; $f = n^d$ → compare $a = 3$ with $b^d = 2^d$.
>
> **a) $\boldsymbol{T(n) = 3T(\frac{n}{2}) + 1}$**
>
> $d = 0$, $3 > 2^0$: case 1 → **$\boldsymbol{\Theta(n^{\log_2 3})}$**.
>
> **b) $\boldsymbol{T(n) = 3T(\frac{n}{2}) + n}$**
>
> $d = 1$, $3 > 2^1$: case 1 → **$\boldsymbol{\Theta(n^{\log_2 3})}$**.
>
> **c) $\boldsymbol{T(n) = 3T(\frac{n}{2}) + n^2}$**
>
> $d = 2$, $3 < 2^2$: case 3, with regularity $3(\frac n2)^2 = \frac34n^2$ → **$\boldsymbol{\Theta(n^2)}$**.

> [!NOTE]
>
> **Q. Consider the following sorting algorithm: we split the array into four equal-size pieces, then recursively sort each piece, and then merge them into one sorted array. The complexity is (choose one)** *(2021 midterm)*
>
> a) $\Theta(n^2)$
>
> **b) $\boldsymbol{\Theta(n\log n)}$**
>
> c) $\Theta(n\log\log n)$
>
> d) none of the above
>
> **b)**: merging 4 sorted lists is $\Theta(n)$ (two rounds of 2-way merges), and $a = b = 4$, $L = n$, $f = \Theta(L)$ → case 2:
>
> $$
> T(n) = 4T(\frac{n}{4}) + \Theta(n) = \Theta(n\log n)
> $$

> [!NOTE]
>
> **Q. How many lines, as a function of $\boldsymbol{n}$ (in $\boldsymbol{\Theta(\cdot)}$ form), does the following program print? Write a recurrence and solve it. You may assume $\boldsymbol{n}$ is a power of 2.** *(DPV 2.12)*
>
> ```python
>     def f(n):
>         if n > 1:
>             print("still going")
>             f(n // 2)
>             f(n // 2)
> ```
>
> **$\boldsymbol{n - 1 = \Theta(n)}$**: one line per call with $n > 1$, the internal nodes of a binary tree with $n$ leaves:
>
> $$
> \begin{gathered}
> T(n) = 2T(\frac{n}{2}) + 1, \quad T(1) = 0 \;\Rightarrow\; T(n) = n - 1\\
> \text{master theorem, case 1: } L = n
> \end{gathered}
> $$

### 4.3 When It Does Not Apply

- The form must fit: a **constant** number $a \ge 1$ of subproblems, all of the **same** size $\frac{n}{b}$, $b > 1$ constant.
  - not $T(n - 1)$, $T(\sqrt n)$, $T(\frac{n}{3}) + T(\frac{2n}{3})$ → level sums, Akra–Bazzi for unequal parts, or a change of variables
- $f$ can fit no case: neither polynomially smaller or larger than $L$, nor $\Theta(L\log^k n)$ → sum the levels directly.
- **Regularity can fail** even when $f$ is polynomially larger than $L$: the theorem then says nothing.
  - sandwich $f$ between two master recurrences
- Floors, ceilings and constant shifts inside $T(\cdot)$ don't change the answer:
  - $U(x) = T(x + c)$ removes a shift
  - Akra–Bazzi allows any $|h_i(n)| = O(\frac{n}{\log^2 n})$

### 4.4 The General System

- With $q$ calls, the leaves $N(n)$ solve the recurrence without $f$:

  $$
  T(n) = \sum_{i=1}^{q} a_iT\big(g_i(n)\big) + f(n), \qquad N(n) = \sum_{i=1}^{q} a_iN\big(g_i(n)\big)
  $$

  - the level sums compare $f$ with them: the root, every level, or the leaves dominates

| Calls $\boldsymbol{T(g_i(n))}$ | Leaves $\boldsymbol{N(n)}$ | The course's special case |
|---|---|---|
| $g_i(n) = b_in + h_i(n)$, $0 < b_i < 1$ | $n^p$, $\sum_{i=1}^{q} a_ib_i^p = 1$ | $aT(\frac{n}{b})$: $p = \log_b a$, $n^p = L$ |
| $g_i(n) = n - c_i$ | $r^n$, $\sum_{i=1}^{q} a_ir^{-c_i} = 1$ | $aT(n - c)$: expansion |
| $g(n) = n^{1/b}$ | $(\log n)^{\log_b a}$ | $m = \log n$, then the master theorem |

- ==**Akra–Bazzi**==, in Leighton's form:
  - constants $a_i > 0$, $0 < b_i < 1$
  - $f$ grows polynomially: $f(u) = \Theta(f(n))$ for $u \in [b_in, n]$, as $n^d\log^k n$ does

  $$
  \begin{gathered}
  T(n) = \sum_{i=1}^{q} a_iT\big(b_in + h_i(n)\big) + f(n), \qquad |h_i(n)| = O\Big(\frac{n}{\log^2 n}\Big)\\
  \sum_{i=1}^{q} a_ib_i^p = 1 \;\Rightarrow\; T(n) = \Theta\Big(n^p\Big(1 + \int_1^n \frac{f(u)}{u^{p+1}}\,du\Big)\Big)
  \end{gathered}
  $$

  - $h_i$: floors, ceilings and constant shifts never change the answer
  - the integral is the level sum in continuous form
- $f = n^d$: consecutive levels change by the ratio $s = \sum_{i=1}^{q} a_ib_i^d$:

  $$
  T(n) \approx \big(1 + s + s^2 + \cdots\big)\,n^d
  $$

  - $s > 1 \iff d < p$:

| $\boldsymbol{s}$ | $\boldsymbol{d}$ vs $\boldsymbol{p}$ | Dominates | $\boldsymbol{T(n)}$ |
|---|---|---|---|
| $s < 1$ | $d > p$ | the root | $\Theta(n^d)$ |
| $s = 1$ | $d = p$ | every level | $\Theta(n^d\log n)$ |
| $s > 1$ | $d < p$ | the leaves | $\Theta(n^p)$ |

- One term, $aT(\frac{n}{b})$: $s = \frac{a}{b^d}$, $p = \log_b a$ → the master theorem.

| Recurrence | $\boldsymbol{s}$ | $\boldsymbol{p}$, $\boldsymbol{x = 2^{-p}}$ | Solution |
|---|---|---|---|
| $T(\frac{n}{3}) + T(\frac{2n}{3}) + n$ | $\frac13 + \frac23 = 1$ | $1$ | $\Theta(n\log n)$ |
| $T(\frac{n}{2}) + T(\frac{n}{4}) + T(\frac{n}{8}) + n$ | $\frac12 + \frac14 + \frac18 = \frac78$ | $x + x^2 + x^3 = 1$: $p \approx 0.879$ | $\Theta(n)$ |
| $T(\frac{n}{2}) + T(\frac{n}{4}) + T(\frac{n}{8}) + \sqrt n$ | $\sqrt{\frac12} + \sqrt{\frac14} + \sqrt{\frac18} \approx 1.56$ | $p \approx 0.879$ | $\Theta(n^p)$ |
| $T(\frac{n}{2}) + 2T(\frac{n}{4}) + 3T(\frac{n}{8}) + n$ | $\frac12 + \frac24 + \frac38 = \frac{11}{8}$ | $x + 2x^2 + 3x^3 = 1$: $p \approx 1.248$ | $\Theta(n^p)$ |

- **Substitution** for $s > 1$, IH $T(k) \le ck^p - ek^d$:

  $$
  \begin{aligned}
  T(n) &\le \sum_{i=1}^{q} a_i\big(c(b_in)^p - e(b_in)^d\big) + n^d\\
       &= cn^p - (es - 1)n^d\\
       &\le cn^p - en^d && \iff e(s - 1) \ge 1
  \end{aligned}
  $$

- **Subtracting**, $T(n) = \sum_{i=1}^{q} a_iT(n - c_i) + f(n)$: the leaves grow like $r^n$, the root of $\sum_{i=1}^{q} a_ir^{-c_i} = 1$
  - e.g. $r = \varphi$ for $T(n - 1) + T(n - 2)$, from $r^2 = r + 1$
- One subtracting call, $T(n) = aT(n - c) + n^k$, by expansion:

  $$
  T(n) = \sum_{i=0}^{n/c} a^i(n - ic)^k = \begin{cases}\Theta(n^k) & a < 1\\ \Theta(n^{k+1}) & a = 1\\ \Theta(a^{n/c}) & a > 1\end{cases}
  $$

### 4.5 Change of Variables

- $T(\sqrt n)$: the shrink factor $\sqrt n$ is no constant $b$ → set $m = \log_2 n$, $S(m) = T(2^m)$
  - a square root halves $m$: $T(\sqrt n) = S(\frac{m}{2})$

> [!NOTE]
>
> **Q. Solve $\boldsymbol{T(n) = T(\sqrt n) + 1}$ and give a $\boldsymbol{\Theta}$ bound.** *(HW1, 2024 HW1)*
>
> $$
> \begin{aligned}
> S(m) &= T(2^m) = T(2^{m/2}) + 1 = S(\frac{m}{2}) + 1 && (m = \log_2 n)\\
>      &= \Theta(\log m) && (\text{case 2: } a = 1,\ b = 2)\\
> T(n) &= S(\log_2 n) = \Theta(\log\log n) &&
> \end{aligned}
> $$
>
> - the base case is a range such as $n \le 2$: square roots of $n > 1$ never reach 1

> [!NOTE]
>
> **Q. Are the following statements true? Indicate the reason.** *(HW1, 2024 HW1)*
>
> **(a) The solution of $\boldsymbol{T(n) = T(n-1) + n}$ is $\boldsymbol{O(n^2)}$. (T/F)**
>
> ✅, by expansion:
>
> $$
> \begin{aligned}
> T(n) &= T(n-2) + (n-1) + n = \cdots = T(1) + \sum_{i=2}^{n} i\\
>      &= T(1) + \frac{n(n+1)}{2} - 1 = \Theta(n^2)
> \end{aligned}
> $$
>
> **(b) The solution of $\boldsymbol{T(n) = 2T(n-1) + 1}$ is $\boldsymbol{O(n\log n)}$ (T/F) or $\boldsymbol{O(2^n)}$ (T/F).**
>
> $O(n\log n)$ ❌, $O(2^n)$ ✅, by expansion:
>
> $$
> \begin{aligned}
> T(n) &= 2^kT(n-k) + 2^k - 1\\
>      &= 2^{n-1}T(1) + 2^{n-1} - 1 = 2^n - 1 && (k = n - 1,\ T(1) = 1)
> \end{aligned}
> $$
>
> - two calls on $n - 1$ make a tree of depth $n$, not $\log n$ as two calls on $\frac{n}{2}$ do
>
> **(c) The recurrence $\boldsymbol{T(n) = T(\frac n3) + T(\frac{2n}{3}) + cn}$ ($\boldsymbol{c > 0}$) is (I) $\boldsymbol{\Omega(n\log n)}$ (T/F) (II) $\boldsymbol{O(n\log n)}$ (T/F).**
>
> (I) ✅, (II) ✅: $T(n) = \Theta(n\log n)$.
>
> - recursion tree: the child sizes add up to $\frac n3 + \frac{2n}{3} = n$ → every **complete** level costs $cn$:
>   - the shortest path ($\times\frac13$ per level) gives $\log_3 n$ complete levels → $T(n) \ge cn\log_3 n$
>   - the longest path ($\times\frac23$) gives $\le \log_{3/2} n$ levels → $T(n) \le cn\log_{3/2} n + O(n)$
> - substitution confirms it, with IH $T(x) \le dx\log x$:
>
>   $$
>   \begin{aligned}
>   T(n) &\le dn\log n - d\left(\log 3 - \tfrac23\right)n + cn\\
>        &\le dn\log n && \iff d \ge \frac{c}{\log 3 - \tfrac23}
>   \end{aligned}
>   $$
>
> **(d) The recurrence $\boldsymbol{T(n) = 4T(\frac n2) + cn^2\sqrt n}$ ($\boldsymbol{c > 0}$) is (I) $\boldsymbol{\Theta(n^2)}$ (T/F) (II) $\boldsymbol{\Theta(n^2\sqrt n)}$ (T/F).**
>
> (I) ❌, (II) ✅: $L = n^2$, $f = cn^{2.5} = \Omega(n^{2 + 1/2})$, with regularity $4f(\frac n2) = \frac{1}{\sqrt2}f(n)$ → case 3: $\Theta(n^2\sqrt n)$.
>
> **(e) The recurrence $\boldsymbol{T(n) = T(\frac n2) + T(\frac n4) + T(\frac n8) + n}$ is (I) $\boldsymbol{\Theta(n\log n)}$ (T/F) (II) $\boldsymbol{\Theta(n)}$ (T/F).**
>
> (I) ❌, (II) ✅:
>
> - the child sizes add up to $\frac78$ of the parent → level $i$ costs $\le (\frac78)^in$
> - total $\le 8n$, and the root alone costs $n$
> - substitution confirms it, with IH $T(x) \le dx$:
>
>   $$
>   \begin{aligned}
>   T(n) &\le d\Big(\frac n2 + \frac n4 + \frac n8\Big) + n\\
>        &= \Big(\frac{7d}{8} + 1\Big)n\\
>        &\le dn && \iff d \ge 8
>   \end{aligned}
>   $$

> [!NOTE]
>
> **Q. You are choosing between three algorithms:**
>
> - **A divides a problem into five subproblems of half the size, recursively solves each, and combines the solutions in linear time**
> - **B solves a problem of size $\boldsymbol{n}$ by recursively solving two subproblems of size $\boldsymbol{n - 1}$ and combining the solutions in constant time**
> - **C divides a problem of size $\boldsymbol{n}$ into nine subproblems of size $\boldsymbol{\frac{n}{3}}$, recursively solves each, and combines the solutions in $\boldsymbol{O(n^2)}$ time**
>
> **What are their running times (in big-$\boldsymbol{O}$ notation), and which would you choose?** *(DPV 2.4)*
>
> **C**:
>
> $$
> \begin{aligned}
> A &: 5T(\frac{n}{2}) + O(n) = O(n^{\log_2 5}) && (5 > 2^1\text{: case 1})\\
> B &: 2T(n - 1) + O(1) = O(2^n) && \text{(expansion)}\\
> C &: 9T(\frac{n}{3}) + O(n^2) = O(n^2\log n) && (9 = 3^2\text{: case 2})
> \end{aligned}
> $$
>
> - C wins: $n^2\log n \prec n^{\log_2 5} \approx n^{2.32}$

> [!NOTE]
>
> **Q. Solve the following recurrence relations and give a $\boldsymbol{\Theta}$ bound for each of them.** *(DPV 2.5)*
>
> | | $\boldsymbol{T(n)}$ | Method | $\boldsymbol{\Theta}$ |
> |---|---|---|---|
> | (a) | $2T(\frac{n}{3}) + 1$ | $2 > 3^0$: case 1 | $n^{\log_3 2}$ |
> | (b) | $5T(\frac{n}{4}) + n$ | $5 > 4^1$: case 1 | $n^{\log_4 5}$ |
> | (c) | $7T(\frac{n}{7}) + n$ | $7 = 7^1$: case 2 | $n\log n$ |
> | (d) | $9T(\frac{n}{3}) + n^2$ | $9 = 3^2$: case 2 | $n^2\log n$ |
> | (e) | $8T(\frac{n}{2}) + n^3$ | $8 = 2^3$: case 2 | $n^3\log n$ |
> | (f) | $49T(\frac{n}{25}) + n^{3/2}\log n$ | $L = n^{\log_{25} 49}$, $\log_{25} 49 < \frac32$: case 3, regularity $\frac{49}{125} < 1$ | $n^{3/2}\log n$ |
> | (g) | $T(n - 1) + 2$ | expansion | $n$ |
> | (h) | $T(n - 1) + n^c$, $c \ge 1$ | expansion: $\sum_{i=1}^{n} i^c$ | $n^{c+1}$ |
> | (i) | $T(n - 1) + c^n$, $c > 1$ | expansion: geometric sum, last term | $c^n$ |
> | (j) | $2T(n - 1) + 1$ | expansion: $2^n - 1$ | $2^n$ |
> | (k) | $T(\sqrt n) + 1$ | $m = \log n$: $S(m) = S(\frac{m}{2}) + 1$ | $\log\log n$ |
>
> (f): the $\log n$ factor stays, as in case 3 $T = \Theta(f)$.

> [!NOTE]
>
> **Q. Master Theorem: if $\boldsymbol{T(1) = O(1)}$, give asymptotic upper and lower bounds for $\boldsymbol{T(n)}$ in each of the following recurrences. Make your bounds as tight as possible, and justify your answers.**
>
> **Note: you are only allowed to use the following version of the Master theorem, which is a slightly generalized one compared with that in the course slides and it is stated below. More generalized versions of the Master theorem are not allowed to be directly used.**
>
> **Let $\boldsymbol{T(n)}$ be a monotonically increasing function that satisfies $\boldsymbol{T(n) = aT(\frac{n}{b}) + f(n)}$, $\boldsymbol{T(1) = c}$, where $\boldsymbol{a \ge 1}$, $\boldsymbol{b \ge 2}$, $\boldsymbol{c > 0}$. If $\boldsymbol{f(n)}$ is $\boldsymbol{\Theta(n^d)}$ where $\boldsymbol{d \ge 0}$, then $\boldsymbol{T(n) = \Theta(n^d)}$ if $\boldsymbol{a < b^d}$, $\boldsymbol{\Theta(n^d\log n)}$ if $\boldsymbol{a = b^d}$, $\boldsymbol{\Theta(n^{\log_b a})}$ if $\boldsymbol{a > b^d}$.**
>
> **In this assignment $\boldsymbol{\lg n = \log n = \log_2 n}$ and $\boldsymbol{T(n) = O(1)}$ for sufficiently small $\boldsymbol{n}$.** *(DDA6050 A1)*
>
> **(a) $\boldsymbol{T(n) = 3T(\frac{n}{2}) + n^2}$**
>
> $a = 3 < b^d = 2^2$ → **$\boldsymbol{\Theta(n^2)}$**.
>
> **(b) $\boldsymbol{T(n) = 2T(\frac{n}{2}) + \frac{n}{\lg n}}$**
>
> $f$ is not $\Theta(n^d)$ → sum the levels, a harmonic sum, as in case 2 with $k = -1$:
>
> - $n = 2^m$
> - level $i$: $2^i$ nodes of size $\frac{n}{2^i}$
>
> $$
> \begin{aligned}
> T(n) &= n\,T(1) + \sum_{i=0}^{m-1} 2^i\,\frac{2^{-i}n}{\lg(2^{-i}n)}\\
>      &= n\left(T(1) + \sum_{j=1}^{\lg n}\frac1j\right) = \Theta(n\lg\lg n)
> \end{aligned}
> $$
>
> **(c) $\boldsymbol{T(n) = 5T(\frac{n}{4}) + n(\lg n)^2}$**
>
> $f$ is not $\Theta(n^d)$ → sandwich it:
>
> - $n \le n\lg^2 n \le n^{1.1}$ for large $n$, and a larger $f$ gives a larger $T$
> - $5T(\frac{n}{4}) + n$ ($5 > 4^1$) and $5T(\frac{n}{4}) + n^{1.1}$ ($5 > 4^{1.1}$) are both $\Theta(n^{\log_4 5})$
>
>   → **$\boldsymbol{\Theta(n^{\log_4 5})}$**, as the course's case 1 gives
>
> **(d) $\boldsymbol{T(n) = 3T(\frac{n}{3} - 3) + \frac{n}{3}}$**
>
> Shift: $U(n) = T(n - \frac92)$:
>
> $$
> \begin{aligned}
> U(n) &= 3T\left(\tfrac n3 - \tfrac32 - 3\right) + \tfrac n3 - \tfrac32\\
>      &= 3T\left(\tfrac n3 - \tfrac92\right) + \tfrac n3 - \tfrac32\\
>      &= 3U\left(\tfrac n3\right) + \Theta(n)\\
>      &= \Theta(n\log n) && (a = 3 = b^d)
> \end{aligned}
> $$
>
> → **$\boldsymbol{T(n) = U(n + \frac92) = \Theta(n\log n)}$**.
>
> **(e) $\boldsymbol{T(n) = 2T(\sqrt n) + \log n}$**
>
> $m = \lg n$, $S(m) = T(2^m)$:
>
> $$
> \begin{aligned}
> & S(m) = 2S(\frac{m}{2}) + m = \Theta(m\log m) && (a = 2 = b^d)\\
> \Rightarrow\; & T(n) = \Theta(\log n\log\log n)
> \end{aligned}
> $$

## 5. Peak Finding

### 5.1 1D Peak Finding

- ==**Peak**== of an array $A[1..n]$: an element $A[i]$ **not smaller** than its neighbour(s):

  $$
  A[i] \text{ is a peak} \iff \begin{cases} A[i] \ge A[i-1] \text{ and } A[i] \ge A[i+1] & 1 < i < n\\ A[1] \ge A[2] & i = 1\\ A[n] \ge A[n-1] & i = n\end{cases}
  $$
- ==**Peak finding problem**==: find **any** peak, and one always exists: the maximum.

**Algorithm I: scan** the array from left to right, compare each $A[i]$ with its neighbours, exit at the first peak:

- worst case $\Theta(n)$: an increasing array
- best case $\Theta(1)$

**Algorithm II: divide and conquer**: compare the middle element with its neighbours:

$$
\begin{cases} \text{search for a peak in } A[1..\tfrac{n}{2}-1] & A[\frac{n}{2}-1] > A[\frac{n}{2}]\\ \text{search for a peak in } A[\tfrac{n}{2}+1..n] & A[\frac{n}{2}-1] \le A[\frac{n}{2}] < A[\frac{n}{2}+1]\\ A[\tfrac{n}{2}] \text{ is a peak} & A[\frac{n}{2}] \ge A[\frac{n}{2}-1],\ A[\frac{n}{2}+1]\end{cases}
$$

```python
def one_dim_peak_finding(a, lo=0, hi=None):     # a peak of a[lo..hi]; bounds, as a slice copies
    if hi is None:
        hi = len(a) - 1
    mid = (lo + hi) // 2
    if mid > lo and a[mid - 1] > a[mid]:        # left neighbour larger: go left
        return one_dim_peak_finding(a, lo, mid - 1)
    if mid < hi and a[mid + 1] > a[mid]:        # right neighbour larger: go right
        return one_dim_peak_finding(a, mid + 1, hi)
    return a[mid]                               # not smaller than its neighbours
```

> [!NOTE]
>
> **Q. When is this correct?** *(slide question, pre-lecture)*
>
> 1. **the subproblem has a peak of the original problem**
> 2. **no extra peaks are introduced in the subproblem**
>
> Both hold for the left half $H = A[1..\frac{n}{2}-1]$ (the right one is symmetric):
>
> $$
> \begin{aligned}
> & \text{every element of } H \text{ keeps its neighbours, except } A[\tfrac{n}{2}-1]\\
> & A[\tfrac{n}{2}-1] \text{ loses only } A[\tfrac{n}{2}] < A[\tfrac{n}{2}-1]\\
> \implies\ & \text{a peak of } H \text{ is a peak of } A && \text{(2.)}\\[8pt]
> & H \text{ is nonempty: its maximum is a peak of } H\\
> \implies\ & \text{a peak of } A \text{ lies in } H && \text{(1., by 2.)}
> \end{aligned}
> $$

- Complexity: one comparison step, then one half remains:

  $$
  \begin{gathered}
  T(n) = T(\frac{n}{2}) + O(1) = \Theta(\log n)\\
  \text{master theorem, case 2: } a = 1,\ b = 2,\ L = 1
  \end{gathered}
  $$

> [!NOTE]
>
> **Q. Can a clever recursive algorithm find all the peaks without looking at $\boldsymbol{\Theta(n)}$ elements — the same way we beat $\boldsymbol{\Theta(n)}$ for finding just one?** *(pre-lecture)*
>
> ❌: $[1, 3, 1, 3, \dots, 3, 1]$ has $\Theta(n)$ peaks → just writing the output takes $\Omega(n)$, so a scan is optimal.

> [!NOTE]
>
> **Q. Consider the simple algorithm for finding a peak in a 1D array $\boldsymbol{A}$ of size $\boldsymbol{n}$, where we check each element $\boldsymbol{A[i]}$ in the order of increasing index. Answer the questions below. Indicate the reason.** *(HW2, 2024 HW2)*
>
> **(a) If the elements of $\boldsymbol{A}$ are already sorted in decreasing order (i.e., $\boldsymbol{A[i] \ge A[i+1]}$), then the complexity of the algorithm is:**
>
> **(i) $\boldsymbol{\Theta(1)}$ (T/F) (ii) $\boldsymbol{\Theta(n)}$ (T/F) (iii) $\boldsymbol{O(n)}$ (T/F) (iv) $\boldsymbol{\Omega(1)}$ (T/F) (v) $\boldsymbol{\Omega(2)}$ (T/F) (vi) $\boldsymbol{\Omega(n)}$ (T/F)**
>
> $A[1] \ge A[2]$ → the first check finds a peak: a constant number of steps for every $n$:
>
> - (i) $\Theta(1)$ ✅
> - (ii) $\Theta(n)$ ❌: a constant is not $\ge cn$
> - (iii) $O(n)$ ✅: an upper bound, not tight
> - (iv) $\Omega(1)$ ✅
> - (v) $\Omega(2)$ ✅: $= \Omega(1)$, constant factors are absorbed
> - (vi) $\Omega(n)$ ❌: a constant is not $\ge cn$
>
> **(b) Assume that the values of the elements are chosen with equal probability from the set of two numbers, say $\boldsymbol{\{0, 1\}}$. Then the average number of steps our algorithm takes is (i) $\boldsymbol{O(1)}$ (T/F) (ii) $\boldsymbol{O(n)}$ (T/F) (iii) $\boldsymbol{\Theta(n)}$ (T/F)**
>
> (i) ✅, (ii) ✅, (iii) ❌: the average (expected number of checks) is a constant for every $n \ge 2$:
>
> - $A[1]$ fails only if $A[1] = 0$ and $A[2] = 1$: probability $\frac14$
> - then $A[2] = 1$, the largest value, is a peak:
>
>   $$
>   \mathbb{E}[\text{steps}] = 1 \cdot \frac34 + 2 \cdot \frac14 = \frac54
>   $$
>
> **(c) Assume that the values of the $\boldsymbol{n}$ elements are integers chosen with equal probability from $\boldsymbol{(-\infty, +\infty)}$, and hence we can for simplicity assume that for any given number $\boldsymbol{A[i]}$ the value of $\boldsymbol{A[i+1]}$ is with probability $\boldsymbol{\frac{1}{2}}$ larger. Then the average number of steps our algorithm takes is (i) $\boldsymbol{O(1)}$ (T/F) (ii) $\boldsymbol{O(n)}$ (T/F) (iii) $\boldsymbol{\Theta(n)}$ (T/F)**
>
> (i) ✅, (ii) ✅, (iii) ❌:
>
> - the scan reaches $A[k+1]$ iff $A[1] < A[2] < \cdots < A[k+1]$
> - independent values make all $(k+1)!$ orders of $A[1..k+1]$ equally likely
>
> $$
> \begin{aligned}
> \mathbb{E}[\text{steps}] &= \sum_{k=0}^{n-1}\Pr\big(A[1] < \cdots < A[k+1]\big)\\
>                          &= \sum_{k=0}^{n-1}\frac{1}{(k+1)!} < e - 1 \approx 1.72
> \end{aligned}
> $$
>
> - the worst case stays $\Theta(n)$, on an increasing input: only the average is constant
> - the HW2 solution's $(\frac12)^k$, with $\mathbb{E} = 2$, is **wrong**: the comparisons are not independent coin tosses
>   - $A[2] > A[1]$ makes $A[2]$ likely large
>   - e.g. $\Pr(A[1] < A[2] < A[3]) = \frac16$, not $\frac14$

### 5.2 2D Peak Finding: Brute Force and Column Maxima

- Square 2D array $A[1..n, 1..n]$: **size of the problem** $= n$ = # rows or columns.
- $A[i, j]$ is a ==**2D peak**== if it is **not smaller** than **any** of its (at most 4) neighbours.

**Algorithm 1: brute force**, **$\boldsymbol{\Theta(n^2)}$**:

- keep walking higher: move to a larger neighbour until there is none
- or find the maximum element

> [!NOTE]
>
> **Q. Why not use traditional hill-climbing instead of 2-D PF? Having reached a certain element of the original square, move to the neighbour that is strictly larger, and keep repeating it until this is not any more possible (hence we reached a peak). Unfortunately this takes $\boldsymbol{\Omega(n^2)}$ time (try to construct an example to justify that).** *(Recitation 2)*
>
> A "snake" of increasing values separated by 0s, with the walk starting at $1$:
>
> ```text
> 1   2   3   4   5
> 0   0   0   0   6
> 11  10  9   8   7
> 12  0   0   0   0
> 13  14  15  16  17
> ```
>
> - from $1$, the only larger neighbour is always the next value
>
>   → the walk visits every snake cell: $\approx \frac{n^2}{2}$ steps, $\Omega(n^2)$
>
> - the values increase → no cell is visited twice: $O(n^2)$

**Algorithm 2: use the 1D algorithm**:

1. for each column $j$, find its **global maximum** $B[j]$
2. apply the 1D peak finder to find a peak of $B[1..n]$, say $B[j]$

```python
def two_dim_peak_finding_use_one_dim(a):
    b = [max(row[j] for row in a) for j in range(len(a[0]))]    # column maxima: Θ(n²)
    return one_dim_peak_finding(b)                              # Θ(log n)
```

- Running time **$\boldsymbol{\Theta(n^2)}$**: computing $B$ reads all $n^2$ elements.
- Correct:

  $$
  \begin{aligned}
  & B[j] \ge B[j \pm 1] && \text{(a 1D peak)}\\
  & \text{each } B[k] \text{ is the max of column } k\\
  \implies\ & B[j] \ge \text{every element of columns } j - 1,\ j,\ j + 1\\
  \implies\ & B[j] \ge \text{its neighbours: a 2D peak}
  \end{aligned}
  $$

**Algorithm 3: be "lazy" in the 1D algorithm**: **compute $\boldsymbol{B[j]}$ only when needed**.

- the 1D peak finder checks only $O(\log n)$ entries of $B$
- $O(\log n)$ column maxima of $O(n)$ each → **$\boldsymbol{\Theta(n\log n)}$**

### 5.3 2D Peak Finding: Cross vs. Window Frame

- **Idea**: check whether a peak is among $O(n)$ elements, else recurse on **one** problem of size $\frac{n}{2}$:

  $$
  T(n) = T(\frac{n}{2}) + cn = \Theta(n)
  $$

  - 2 subproblems would give $2T(\frac{n}{2}) + cn = \Theta(n\log n)$
- **What elements are useful to check?**

**Try the cross** (middle row + middle column):

1. find the global max $M$ of the elements on the cross
2. if $M$ is a peak: done (==**termination condition**==)
3. else: of the 2 candidate sub-squares next to $M$, recurse on the one with $M$'s higher neighbour not on the cross

- The chosen sub-square always contains a peak of the large square:
  - walk uphill from that neighbour $v > M$
  - every cross element is $\le M < v$ → the walk never steps onto the cross
- **Correct? No**: the termination condition may identify a wrong global peak:

```text
 col     0  1  2   3   4  5  6
 row 0   0  0  0 │ 1 │ 0  0  0
 row 1   0  0  0 │ 1 │ 0  0  0
 row 2   0  0  0 │ 1 │ 0  0  5
       ──────────┼───┼─────────
 row 3   1  1  1 │ 1 │ 1  1 10    ← cross max M = 10
       ──────────┼───┼─────────
 row 4   0  0  0 │ 1 │ 3  1 12    ← 12 > M: sub-square rows 4–6, cols 4–6
 row 5   0  0  0 │ 6 │(4) 1  1    ← its cross max 4 ≥ 3, 2, 1: returned
 row 6   0  0  0 │ 1 │ 2  1  0
```

- the crosses: row and column 3 for $A$, row and column 5 for the sub-square
- the returned $4$ is smaller than its neighbour $6$ on the old cross: not a peak of $A$ ($12$ is)

- **Problem!** The subproblem contains a global peak, but also "local" peaks **artificially created at its boundaries**.
  - recursing may return such a local peak, not a global one

> [!NOTE]
>
> **Q. Grid rows $\boldsymbol{(9, 4, 1)}$, $\boldsymbol{(1, 1, 1)}$, $\boldsymbol{(2, 3, 1)}$, $\boldsymbol{(1, 1, 1)}$, up to 4 neighbors: the middle column's max $\boldsymbol{M = 4}$ is not a peak. Which half holds a peak of the whole grid, and is the left column's 2 a peak?** *(pre-lecture)*
>
> - the **left half**: $9 > M$, and walking uphill from 9 never enters the middle column, whose values are all $\le M$
> - 2 is a peak of the left column alone, but not of the grid: 3 lies to its right
>
>   → the cut **creates fake peaks**: "no extra peaks are introduced" holds in 1D, fails in 2D

**Solution: define a "window" type of frame**:

- ==**Window frame**==: the outer boundary + the middle row + the middle column: 3 rows and 3 columns, $\approx 6n$ elements.
  - its 4 panes are the $\frac n2 \times \frac n2$ candidate sub-squares

1. find the global max $M$ **on the window frame**
2. if $M$ is a peak: done (termination condition)
3. else: of the candidate sub-squares next to $M$, recurse on the one with $M$'s **largest** neighbour not on the frame
   - that sub-square gets its own window frame

- ==**Claim 1**==: the sub-square chosen by the above procedure (if any) always contains a peak of the large square.
  - the same uphill walk as for the cross
- ==**Claim 2**==: the termination condition identifies a global peak correctly.

*Proof of Claim 2.*

- $M$: the max of the old frame
- $v > M$: $M$'s largest neighbour off the frame
- $M'$: the max of the chosen pane's own frame
- outside neighbours: the cells next to the pane but outside it, all on the old frame

$$
\begin{aligned}
& v \text{ is on the pane's boundary, so on its frame}\\
\implies\ & M' \ge v > M \ge \text{every outside neighbour}\\
\implies\ & \text{if } M' \ge \text{its neighbours inside the pane, it is a true peak of } A
\end{aligned}
$$

- the frame maxima increase level by level → this holds at every depth

<img src="assets/lec1.3-window-frame.png" alt="Window frame of an n by n square with four n/2 panes; frame max 10 above 11 in the bottom-right pane, whose own frame holds 13 next to 9 on the old frame" style="zoom:40%;" />

- yellow: the frame of $A$, max $M = 10$
- pink: the bottom-right pane's own frame, holding $v = 11$ → $M' \ge 11$, here $13$
- $9$: $13$'s outside neighbour, on the old frame → $\le 10$

```python
def two_dim_peak_finding(a, r0=0, r1=None, c0=0, c1=None):   # a peak of a[r0..r1][c0..c1]
    if r1 is None:
        r1, c1 = len(a) - 1, len(a[0]) - 1
    rm, cm = (r0 + r1) // 2, (c0 + c1) // 2
    frame = [(i, j) for i in (r0, rm, r1) for j in range(c0, c1 + 1)] \
          + [(i, j) for j in (c0, cm, c1) for i in range(r0, r1 + 1)]
    i, j = max(frame, key=lambda p: a[p[0]][p[1]])            # M: max on the window frame
    nbrs = [(x, y) for x, y in ((i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1))
            if r0 <= x <= r1 and c0 <= y <= c1]
    x, y = max(nbrs, key=lambda p: a[p[0]][p[1]], default=(i, j))
    if a[x][y] <= a[i][j]:
        return a[i][j]                                         # M is a peak: done
    r0, r1 = (r0 + 1, rm - 1) if x < rm else (rm + 1, r1 - 1)  # the pane holding the
    c0, c1 = (c0 + 1, cm - 1) if y < cm else (cm + 1, c1 - 1)  # neighbour > M
    return two_dim_peak_finding(a, r0, r1, c0, c1)
```

- The peak test looks only inside the current sub-array: by Claim 2, enough for the frame max.

> [!NOTE]
>
> **Q. Try to construct an example where 2-D PF takes $\boldsymbol{\Omega(n)}$ time so that you prove that its complexity is $\boldsymbol{\Theta(n)}$.** *(Recitation 2)*
>
> **Every input**: the first iteration finds the max among the $\approx 6n$ elements of the window → $\Omega(n)$.
>
> Upper bound: one subproblem of side $\frac n2$ after $\Theta(n)$ work:
>
> $$
> \begin{gathered}
> T(n) = T\Big(\frac n2\Big) + \Theta(n) = \Theta(n)\\
> \text{master theorem, case 3: } a = 1,\ b = 2,\ L = 1
> \end{gathered}
> $$

> [!IMPORTANT]
>
> When we reduce the solution of a larger problem to the solution of a smaller problem, we need to make sure that:
>
> 1. the smaller problem has solutions of the larger problem (it may have more solutions)
>    - cross ✅, window frame ✅
> 2. the solution found by the termination condition in the smaller problem is also a solution of the larger problem
>    - cross ❌, window frame ✅: only the frame max is trusted

> [!NOTE]
>
> **Q. Suppose we change slightly the 2D peak finding algorithm for a $\boldsymbol{n \times n}$ array $\boldsymbol{A}$ of integers. We consider the elements of the window (of the 3 rows and the 3 columns as before) and check if any of these is a peak. If yes, then we are done (we found a global peak). Else we consider the maximum element $\boldsymbol{M}$ among these and choose the order $\boldsymbol{\frac{n}{2} \times \frac{n}{2}}$ sub-array $\boldsymbol{A'}$ that contains an element next to $\boldsymbol{M}$ that is strictly greater than $\boldsymbol{M}$ (as before). Then we repeat the procedure for the array $\boldsymbol{A'}$.**
>
> **Answer the questions below. Indicate the reason.** *(HW2, 2024 HW2)*
>
> "Is a peak" is tested inside $A'$: the procedure repeats on $A'$ alone.
>
> Tested against $A$ (as in Recitation 2), every report would be a true peak.
>
> **(a) The algorithm is correct, i.e., it always finds a true global peak (a peak of the original matrix $\boldsymbol{A}$) (T/F)**
>
> ❌: by (b), it can report an element that is not a peak of $A$.
>
> **(b) The termination condition might report a peak which is not a true global peak (T/F)**
>
> ✅: Claim 2 protects only the window **max** $M' \ge v > M$:
>
> - $x$: any other window element on the boundary of $A'$
>   - its neighbour $y$ outside $A'$ is on the old window: $y \le M$, but nothing forces $y \le x$
> - if $x \ge$ its neighbours inside $A'$, the test accepts a fake peak, like the cross's $4$ next to $6$
>
> **(c) The algorithm might terminate without reporting a peak. (T/F)**
>
> ❌: it always reports an element:
>
> $$
> \begin{aligned}
> & \text{no window element passes}\\
> \implies\ & M \text{ fails}\\
> \implies\ & M \text{ has a strictly larger neighbour, off the window}\\
> \implies\ & \text{the recursion goes on with a smaller sub-array}
> \end{aligned}
> $$
>
> - once a side is $\le 3$, the window covers it all, and its max passes → reported
>
> **(d) The complexity of the algorithm is (i) $\boldsymbol{\Theta(n\log n)}$ (T/F) (ii) $\boldsymbol{\Theta(n^2)}$ (T/F) (iii) $\boldsymbol{\Theta(n)}$ (T/F)**
>
> (i) ❌, (ii) ❌, (iii) ✅:
>
> - each round tests the $\approx 6n$ window elements against $\le 4$ neighbours each:
>
>   $$
>   \begin{gathered}
>   T(n) = T(\frac{n}{2}) + \Theta(n) = \Theta(n)\\
>   \text{master theorem, case 3}
>   \end{gathered}
>   $$
>
> - an input with no peak on the first window checks all of them → $\Omega(n)$

> [!NOTE]
>
> **Q. What did we learn about the complexity of the Peak-Finding problem?** *(Recitation 2)*
>
> - Each algorithm gives an **upper bound** for the problem:
>   - 1D: $O(\log n)$, by D&C
>   - 2D: $O(n)$, by the window frame
> - A **lower bound** for the problem must hold for every algorithm:
>   - 1D:
>
>     $$
>     \begin{aligned}
>     & \text{each of the } n \text{ positions is the only peak of some input}\\
>     & k \text{ comparisons tell apart at most } 2^k \text{ cases}\\
>     \implies\ & \ge \log_2 n \text{ comparisons}\\
>     \implies\ & \text{1D peak finding is } \Theta(\log n)
>     \end{aligned}
>     $$
>
>   - the window frame's $\Omega(n)$ bounds that algorithm only

> [!NOTE]
>
> **Q. An array $\boldsymbol{A[1..n]}$ has a majority element if more than half of its entries are the same. Tell whether $\boldsymbol{A}$ has one and, if so, find it; the elements have no order, but "is $\boldsymbol{A[i] = A[j]}$?" takes constant time.** *(DPV 2.23)*
>
> **(a) Show how to solve this in $\boldsymbol{O(n\log n)}$ time. Hint: split $\boldsymbol{A}$ into halves $\boldsymbol{A_1}$ and $\boldsymbol{A_2}$; does knowing their majority elements help?**
>
> - a majority $x$ of $A$ is a majority of $A_1$ or of $A_2$
>   - otherwise it fills at most half of each, so at most half of $A$
> - recurse on both halves, then count each of the $\le 2$ candidates in $A$: $O(n)$
>
> $$
> T(n) = 2T(\frac{n}{2}) + O(n) = O(n\log n)
> $$
>
> **(b) Give a linear-time algorithm. Hint: pair up the elements; discard both elements of an unequal pair, keep one of an equal pair. Show that at most $\boldsymbol{\frac{n}{2}}$ elements are left, and that they have a majority element iff $\boldsymbol{A}$ does.**
>
> - $\le \frac n2$ left: one per pair at most
> - $A$ has majority $x$ → $x$ is the majority of what is left:
>   - $a$ pairs $x$–$x$, $b$ pairs $x$–other, $e$ equal pairs of non-$x$
>
>   $$
>   \begin{aligned}
>   & 2a + b > b + 2e && \text{(the } x\text{'s outnumber the rest)}\\
>   \implies\ & a > e && (a \text{ copies of } x \text{ kept, } e \text{ others})
>   \end{aligned}
>   $$
>
> - the converse **fails**: $[1, 1, 2, 3]$ leaves $[1]$, yet $A$ has no majority → **count the final candidate in $\boldsymbol{A}$**
> - odd $n$: count the leftover element first, and drop it unless it is a majority
>
> $$
> T(n) = T(\frac{n}{2}) + O(n) = O(n)
> $$
