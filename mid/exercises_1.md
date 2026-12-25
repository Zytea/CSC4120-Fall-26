# Exercises: HW1–HW5 and the 2021 Midterm

Questions and answers as in the lecture notes, in the order of the HW and midterm PDFs.

## HW1

### Problem 1

> [!NOTE]
>
> **Q. Consider the following functions**
>
> **$\boldsymbol{f_1(n) = (\log_2(n))^2}$, $\boldsymbol{f_2(n) = \log_e(2^{\log_2(n)})}$, $\boldsymbol{f_3(n) = \log_2(n!)}$, $\boldsymbol{f_4(n) = 5^{(n + \log_2(n))}}$.**
>
> **Hint: $\boldsymbol{2^{\log_2(n)} = n}$, Stirling's approximation: $\boldsymbol{n! \approx \sqrt{2\pi n}\left(\frac{n}{e}\right)^n}$.** *(HW1, 2024 HW1)*
>
> **Question 1: Compute the tight asymptotic bounds $\boldsymbol{\Theta(\cdot)}$ for each of above functions.**
>
> $$
> \begin{aligned}
> f_1 &= \Theta(\log^2 n) &&\\
> f_2 &= \ln n = \Theta(\log n) && (2^{\log_2 n} = n)\\
> f_3 &= n\log n - n\log e + O(\log n) = \Theta(n \log n) && \text{(Stirling)}\\
> f_4 &= 5^n \cdot 5^{\log_2 n} = 5^n n^{\log_2 5} = \Theta(5^n n^{\log_2 5}) && \text{(power swap)}
> \end{aligned}
> $$
>
> - trap: $f_4 \ne \Theta(5^n)$, the factor $n^{\log_2 5}$ is unbounded
>
> **Question 2: Rank the above functions by increasing order of growth. Please include the comparison in your answer explicitly.**
>
> $f_2 \prec f_1 \prec f_3 \prec f_4$:
>
> $$
> \frac{f_2}{f_1} = \frac{\ln 2}{\log_2 n} \to 0, \qquad \frac{f_1}{f_3} = \Theta\!\left(\frac{\log n}{n}\right) \to 0, \qquad \frac{f_3}{f_4} \le \frac{n^2}{5^n} \to 0
> $$

### Problem 2

> [!NOTE]
>
> **Q. Consider the functions**
>
> **$\boldsymbol{f_1 = (n^{\frac{1}{\log_2(n)}})}$, $\boldsymbol{f_2 = (\log_2(n))!}$, $\boldsymbol{f_3 = \log_e(\log_e(n))}$, $\boldsymbol{f_4 = 2^{\sqrt{2\log_2(n)}}}$.**
>
> **Are the statements (a)-(c) true? Indicate the reason.** *(HW1, 2024 HW1)*
>
> Let $m = \log_2 n$.
>
> **(a) The asymptotic complexity of $\boldsymbol{f_1}$ is $\boldsymbol{\Theta(n^{\frac{1}{\log_2(n)}})}$. (T/F)**
>
> ✅: every function is $\Theta$ of itself.
>
> **(b) The asymptotic complexity of $\boldsymbol{f_1}$ is $\boldsymbol{O(1)}$. (T/F)**
>
> ✅: $f_1 = (2^m)^{1/m} = 2$ for $n > 1$.
>
> **(c) The asymptotic complexity of $\boldsymbol{f_2}$ is $\boldsymbol{\Theta([\log_2(n)]^{(\log_2(n) + 1/2)} \cdot e^{-\log_2(n)})}$. (T/F)**
>
> ✅: Stirling for $m!$, the constant $\sqrt{2\pi}$ absorbed by $\Theta$:
>
> $$
> m! \approx \sqrt{2\pi}\, m^{m + 1/2} e^{-m}
> $$
>
> **(d) Rank the above functions in term of increasing order of growth. Please include the comparison in your answer explicitly.**
>
> $f_1 \prec f_3 \prec f_4 \prec f_2$:
>
> - $f_1 = 2$, while $f_3 = \ln\ln n \to \infty$
> - $f_3 = \Theta(\log m)$ vs $f_4 = 2^{\sqrt{2m}}$: a log against an exponential, with $t = \sqrt{2m}$
> - $f_4 \prec f_2$, by the exponents:
>
>   $$
>   \log f_4 = \sqrt{2m} \prec \log f_2 = \log m! = \Theta(m\log m)
>   $$

### Problem 3

> [!NOTE]
>
> **Q. Let $\boldsymbol{f(n)}$ and $\boldsymbol{g(n)}$ be asymptotically non-negative functions. Prove that if $\boldsymbol{h(n) = \max\{f(n), g(n)\}}$, then $\boldsymbol{h(n) = \Theta(f(n) + g(n))}$.**
>
> **Hint: Use the basic definition of $\boldsymbol{\Theta}$-notation: for non-negative functions $\boldsymbol{f_1(n) = \Theta(f_2(n)) \Leftrightarrow \exists k_1, k_2 > 0, n_0}$ such that $\boldsymbol{k_1 f_2(n) \ge f_1(n) \ge k_2 f_2(n)}$, for $\boldsymbol{n \ge n_0}$.** *(HW1, 2024 HW1)*
>
> For $n \ge n_0$, where $f, g \ge 0$:
>
> $$
> \begin{aligned}
> \max\{f(n), g(n)\} \le\ & f(n) + g(n) && \text{(at most the sum)}\\
> \max\{f(n), g(n)\} \ge\ & \tfrac{1}{2}\big(f(n) + g(n)\big) && \text{(at least the average)}\\
> \implies\ & k_1 = 1,\ k_2 = \tfrac12
> \end{aligned}
> $$

### Problem 4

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

### Problem 5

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

### Problem 6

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

## HW2

### Problem 1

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

### Problem 2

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

### Problem 3

> [!NOTE]
>
> **Q. Consider the computational problem $\boldsymbol{P}$ for which we know two algorithms A1 and A2 that solve it. We know for A1 that its complexity is $\boldsymbol{\Theta(n \log n)}$ and for A2 that it is $\boldsymbol{\Theta(n^2)}$.**
>
> **Answer the questions below. Indicate the reason. For the problem $\boldsymbol{P}$, we know that its complexity is** *(HW2, 2024 HW2)*
>
> **(a) $\boldsymbol{O(n \log n)}$ (T/F)**
>
> ✅: A1 solves $P$ in $O(n \log n)$, and one algorithm suffices for an upper bound.
>
> **(b) $\boldsymbol{O(n^2)}$ (T/F)**
>
> ✅: by (a), as $n \log n = O(n^2)$, or by A2 alone.
>
> **(c) $\boldsymbol{\Omega(n \log n)}$ (T/F)**
>
> ❌: a lower bound needs **every** algorithm to be $\Omega(n\log n)$, and an unknown faster algorithm may exist.
>
> **(d) $\boldsymbol{\Omega(n^2)}$ (T/F)**
>
> ❌, and certainly false: A1 runs in $O(n \log n) = o(n^2)$.

### Problem 4

> [!NOTE]
>
> **Q. Answer the questions below. Indicate the reason.** *(HW2, 2024 HW2)*
>
> **(a) The most common algorithm to solve linear programs is the Simplex method. It is shown that it is has exponential complexity. Does this imply that it should never be used to solve large linear programs? (T/F)**
>
> ❌: "exponential" is the **worst case**, reached by **some** inputs only; Simplex has a polynomial **average** complexity.
>
> **(b) Simplex has proved in practice to work even for large programs. You guess this is because**
>
> **(i) its best case complexity is constant? (T/F)**
>
> ❌: the best case is one lucky input per size, nothing about the inputs met in practice.
>
> **(ii) its average complexity is polynomial? (T/F)**
>
> ✅: the average describes the typical input.

### Problem 5

> [!NOTE]
>
> **Q. (DPV 2.22) You are given two sorted lists of size $\boldsymbol{m}$ and $\boldsymbol{n}$. Give an $\boldsymbol{O(\log m + \log n)}$ time algorithm for computing the $\boldsymbol{k}$th smallest element in the union of the two lists.** *(HW2, 2024 HW2)*
>
> - **Idea**: compare $a[\lfloor \frac{k}{2} \rfloor]$ with $b[\lceil \frac{k}{2} \rceil]$, two positions summing to $k$ (past the end: $+\infty$).
>   - the smaller one and everything before it in its list rank below $k$ → drop them, and $k$ halves
>
> ```python
> def kth_smallest(a, b, k):             # a, b sorted; 1 <= k <= len(a) + len(b)
>     INF = float('inf')
>     la = lb = 0                        # a[la:], b[lb:] still in play
>     while True:
>         if la == len(a): return b[lb + k - 1]
>         if lb == len(b): return a[la + k - 1]
>         if k == 1: return min(a[la], b[lb])
>         i, j = k // 2, k - k // 2      # i + j = k
>         x = a[la + i - 1] if la + i <= len(a) else INF   # past the end: +inf
>         y = b[lb + j - 1] if lb + j <= len(b) else INF
>         if x > y: lb, k = lb + j, k - j    # drop b's first j
>         else:     la, k = la + i, k - i    # drop a's first i
> ```
>
> - **Correct**, by ranks in the merged order, ties: $a$ first:
>   - $x$: $a$'s $i$-th remaining element, $y$: $b$'s $j$-th, $i + j = k$
>   - dropping $d$ elements that rank below the target lowers its rank by $d$
>
>   **Case 1**
>
>   $$
>   \begin{aligned}
>   x \le y \implies\ & \text{before } x\text{: only } a\text{'s first } i - 1,\ b\text{'s first } j - 1 && (b\text{'s rest} \ge y \ge x)\\
>   \implies\ & \operatorname{rank}(x) \le (i - 1) + (j - 1) + 1 = k - 1\\
>   \implies\ & \text{drop } a\text{'s first } i
>   \end{aligned}
>   $$
>
>   **Case 2**
>
>   $$
>   \begin{aligned}
>   x > y \implies\ & \text{before } y\text{: only } a\text{'s first } i - 1,\ b\text{'s first } j - 1 && (a\text{'s rest} \ge x > y)\\
>   \implies\ & \operatorname{rank}(y) \le k - 1\\
>   \implies\ & \text{drop } b\text{'s first } j
>   \end{aligned}
>   $$
>
> - **Cost**:
>
>   $$
>   \begin{aligned}
>   \text{time} &= O(\log k) && (O(1) \text{ per step, } k \to \lfloor \tfrac{k}{2} \rfloor \text{ or } \lceil \tfrac{k}{2} \rceil)\\
>   &\subseteq O(\log(m + n)) && (k \le m + n)\\
>   &\subseteq O(\log m + \log n) && (\log(m + n) \le 1 + \log m + \log n)
>   \end{aligned}
>   $$

### Problem 6

> [!NOTE]
>
> **Q. (DPV 2.8) Practice with the fast Fourier transform.** *(HW2, 2024 HW2)*
>
> **(a) What is the FFT of $\boldsymbol{(1, 0, 0, 0)}$? What is the appropriate value of $\boldsymbol{\omega}$ is this case? And of which sequence is $\boldsymbol{(1, 0, 0, 0)}$ the FFT?**
>
> - 4 entries → $n = 4$, **$\boldsymbol{\omega = e^{2\pi i/4} = i}$**, primitive: $i, i^2 = -1, i^3 = -i, i^4 = 1$
>   - the inverse uses $\omega^{-1} = -i$ and $\frac14$
> - FFT: $M_4(i)\,(1, 0, 0, 0)^T$ = column 0 of $M_4(i)$ = **$\boldsymbol{(1, 1, 1, 1)}$**: $A(x) = 1$ is $1$ at every point
> - $(1, 0, 0, 0)$ is the FFT of **$\boldsymbol{(\frac14, \frac14, \frac14, \frac14)}$**:
>
>   $$
>   \frac14\,\text{FFT}((1, 0, 0, 0), -i) = \frac14(1, 1, 1, 1)
>   $$
>
> **(b) Repeat for $\boldsymbol{(1, 0, 1, -1)}$.**
>
> - $\omega = i$ again, and the FFT is $A(x) = 1 + x^2 - x^3$ at $1, i, -1, -i$:
>
>   $$
>   \begin{aligned}
>   A(1) &= 1 + 1 - 1 = 1\\
>   A(i) &= 1 + i^2 - i^3 = 1 - 1 + i = i\\
>   A(-1) &= 1 + 1 + 1 = 3\\
>   A(-i) &= 1 + (-i)^2 - (-i)^3 = 1 - 1 - i = -i
>   \end{aligned}
>   $$
>
>   → FFT = **$\boldsymbol{(1, i, 3, -i)}$**
>
> - $(1, 0, 1, -1)$ is the FFT of $\frac14 M_4(-i)\,(1, 0, 1, -1)^T$, the rows of $M_4(-i)$ times $(1, 0, 1, -1)$:
>
>   $$
>   \tfrac14\,(1 + 1 - 1,\ 1 - 1 - i,\ 1 + 1 + 1,\ 1 - 1 + i) = (\tfrac14, -\tfrac i4, \tfrac34, \tfrac i4)
>   $$
>
>   → **$\boldsymbol{(\frac14, -\frac i4, \frac34, \frac i4)}$**
>
> - with $\omega = -i$, also primitive (numpy's convention, the 2024 solution's choice):
>   - the values come in the order $A(1), A(-i), A(-1), A(i)$
>   - FFT $= (1, -i, 3, i)$
>   - inverse $= (\frac14, \frac i4, \frac34, -\frac i4)$

### Problem 7

> [!NOTE]
>
> **Q. (DPV 2.9) Practice with polynomial multiplication by FFT.** *(HW2, 2024 HW2)*
>
> **(a) Suppose that you want to multiply the two polynomials $\boldsymbol{x + 1}$ and $\boldsymbol{x^2 + 1}$ using the FFT. Choose an appropriate power of two, find the FFT of the two sequences, multiply the results componentwise, and compute the inverse FFT to get the final result.**
>
> - **setup**: $\deg C = 1 + 2 = 3$ → 4 coefficients → **$\boldsymbol{n = 4}$, $\boldsymbol{\omega = i}$**
>   - padded sequences: $x + 1$ → $a = (1, 1, 0, 0)$, $x^2 + 1$ → $b = (1, 0, 1, 0)$
> - **FFTs** = the values at $1, i, -1, -i$:
>   - $\text{FFT}(a, i)$ = values of $1 + x$ = **$\boldsymbol{(2, 1 + i, 0, 1 - i)}$**
>   - $\text{FFT}(b, i)$ = values of $1 + x^2$ = **$\boldsymbol{(2, 0, 2, 0)}$**
>   - the official solution's last entry of $\text{FFT}(a)$, "$i - 1$", is a typo for $1 - i$
> - componentwise product: **$\boldsymbol{(4, 0, 0, 0)}$**
> - inverse FFT:
>
>   $$
>   \frac14\,\text{FFT}((4, 0, 0, 0), -i) = \frac14 \cdot 4 \cdot (\text{column 0 of } M_4(-i)) = (1, 1, 1, 1)
>   $$
>
> - **$\boldsymbol{(x + 1)(x^2 + 1) = 1 + x + x^2 + x^3}$**
>
> **(b) Repeat for the pair of polynomials $\boldsymbol{1 + x + 2x^2}$ and $\boldsymbol{2 + 3x}$.**
>
> - $\deg C = 2 + 1 = 3$ → **$\boldsymbol{n = 4}$, $\boldsymbol{\omega = i}$**, with $a = (1, 1, 2, 0)$ and $b = (2, 3, 0, 0)$
> - $\text{FFT}(a, i)$ by butterflies: $s = (1 + 2, 1 - 2) = (3, -1)$, $s' = (1 + 0, 1 - 0) = (1, 1)$
>
>   → $(3 + 1, -1 + i, 3 - 1, -1 - i)$ = **$\boldsymbol{(4, -1 + i, 2, -1 - i)}$**
>
> - $\text{FFT}(b, i)$ = values of $2 + 3x$ at $1, i, -1, -i$ = **$\boldsymbol{(5, 2 + 3i, -1, 2 - 3i)}$**
> - componentwise product:
>
>   $$
>   \begin{aligned}
>   4 \cdot 5 &= 20\\
>   (-1 + i)(2 + 3i) &= -2 - 3i + 2i + 3i^2 = -5 - i\\
>   2 \cdot (-1) &= -2\\
>   (-1 - i)(2 - 3i) &= -2 + 3i - 2i + 3i^2 = -5 + i
>   \end{aligned}
>   $$
>
>   → **$\boldsymbol{(20, -5 - i, -2, -5 + i)}$**
>
> - inverse FFT, butterflies with $\omega^{-1} = -i$, then $\mathbin{÷} 4$:
>
>   $$
>   \begin{aligned}
>   s &= (20 + (-2),\ 20 - (-2)) = (18, 22)\\
>   s' &= \big((-5 - i) + (-5 + i),\ (-5 - i) - (-5 + i)\big) = (-10, -2i)\\
>   r &= (18 - 10,\ 22 + (-i)(-2i),\ 18 + 10,\ 22 - (-i)(-2i)) = (8, 20, 28, 24)\\
>   \frac{r}{4} &= (2, 5, 7, 6)
>   \end{aligned}
>   $$
>
> - **$\boldsymbol{(1 + x + 2x^2)(2 + 3x) = 2 + 5x + 7x^2 + 6x^3}$**

## HW3

### Problem 1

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

### Problem 2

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

### Problem 3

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

### Problem 4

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

## HW4

### Problem 1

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

### Problem 2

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

### Problem 3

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

### Problem 4

> [!NOTE]
>
> **Q. Show the state of the vEB tree that stores $\boldsymbol{\{0, 2, 5, 6, 11, 12, 15\}}$, when $\boldsymbol{u = 16}$.** *(HW4, 2024 HW4)*
>
> 1. `V.min` $= 0$
> 2. deep part $\{2, 5, 6, 11, 12, 15\}$ = $(0, 2), (1, 1), (1, 2), (2, 3), (3, 0), (3, 3)$
>    - `cluster[0]` $= \{2\}$, `cluster[1]` $= \{1, 2\}$, `cluster[2]` $= \{3\}$, `cluster[3]` $= \{0, 3\}$
> 3. summary $\{0, 1, 2, 3\}$
>
> `V`: `min` 0, `max` 15
>
> | | `summary` | `cluster[0]` | `cluster[1]` | `cluster[2]` | `cluster[3]` |
> |---|---|---|---|---|---|
> | holds, from $S$ | clusters 0, 1, 2, 3 | 2 | 5, 6 | 11 | 12, 15 |
> | vEB(4) `min`, `max` | 0, 3 | 2, 2 | 1, 2 | 3, 3 | 0, 3 |
> | its `summary` | 0, 1 | empty | 1, 1 | empty | 1, 1 |
> | its `cluster[0]` | 1, 1 | empty | empty | empty | empty |
> | its `cluster[1]` | 0, 1 | empty | 0, 0 | empty | 1, 1 |
>
> - `cluster[0]` holds only 2 (0 is `V.min`), yet the summary has 0: 2 is in the deep part
> - the summary: min 0, deep part $\{1, 2, 3\} = (0, 1), (1, 0), (1, 1)$
>   - its `cluster[0]` $= \{1\}$, `cluster[1]` $= \{0, 1\}$, summary $\{0, 1\}$
> - `cluster[1]` $= \{1, 2\}$: min 1 (= 5), deep part $\{2\} = (1, 0)$ (= 6)
>   - its `cluster[1]` $= \{0\}$, summary $\{1\}$
> - `cluster[3]` $= \{0, 3\}$: min 0 (= 12), deep part $\{3\} = (1, 1)$ (= 15)
>   - its `cluster[1]` $= \{1\}$, summary $\{1\}$
> - `cluster[0]` and `cluster[2]`: one element each, header only

## HW5

### Problem 1

> [!NOTE]
>
> **Q. For each of the proposed hash functions given, determine whether they can be implemented and used as actual hash functions for a hash table with $\boldsymbol{N}$ slots. Indicate the reason.** *(HW5, 2024 HW5)*
>
> **(a) $\boldsymbol{h(k) = 0}$**
>
> ✅: deterministic and in range.
>
> → useless: every key collides in slot 0, so `search` takes $\Theta(n)$
>
> - the 2024 student solution answers No for the speed, but speed decides "good", not "usable"
>
> **(b) $\boldsymbol{h(k) =}$ `random(0, N)` (where `random(0, N)` gives a uniformly generated random number from $\boldsymbol{0}$ to $\boldsymbol{N - 1}$).**
>
> ❌: not deterministic, so `search(k)` finds $k$ only with probability $\frac{1}{N}$.
>
> **(c) $\boldsymbol{h(k) = k \bmod N}$.**
>
> ✅, the division method: deterministic, $O(1)$, and it spreads $U$ almost evenly over the slots.
>
> **(d) $\boldsymbol{h(k) = k \bmod (N - 2)}$ (Assume $\boldsymbol{N \ge 3}$).**
>
> ✅, but slots $N - 2$ and $N - 1$ stay empty: a table of $N - 2$ slots.
>
> **(e) $\boldsymbol{h(k) = f(k)}$ (where $\boldsymbol{f(N)}$ is a deterministic function that runs in $\boldsymbol{\Theta(N^2)}$ time and returns a value from $\boldsymbol{0}$ to $\boldsymbol{N - 1}$).**
>
> ✅, but impractical: every operation costs $\Theta(N^2)$, more than scanning all $N$ slots.

### Problem 2

> [!NOTE]
>
> **Q. Consider the hash function $\boldsymbol{h(k) = k \bmod m}$, where $\boldsymbol{m = 2^p - 1}$ and $\boldsymbol{k}$ is a character string interpreted in radix (base) $\boldsymbol{2^p}$. Show that if we can derive string $\boldsymbol{x}$ from string $\boldsymbol{y}$ by permuting its characters, then $\boldsymbol{x}$ and $\boldsymbol{y}$ hash to the same value.** *(HW5, 2024 HW5)*
>
> With $x = d_{\ell-1} \dots d_1 d_0$, characters $0 \le d_i < 2^p$:
>
> $$
> \begin{aligned}
> h(x) &= \Big(\sum_{i=0}^{\ell-1} d_i\,(2^p)^i\Big) \bmod (2^p - 1)\\
> &= \Big(\sum_{i=0}^{\ell-1} d_i\Big) \bmod (2^p - 1) && (2^p \equiv 1 \pmod{2^p - 1})\\
> &= h(y) && \text{(same characters, same sum)}
> \end{aligned}
> $$

### Problem 3

> [!NOTE]
>
> **Q. Comparing open addressing to traditional chaining implementations, are the following statements true under the same loading factor? Indicate the reason.** *(HW5, 2024 HW5)*
>
> **(a) In open addressing it takes on the average less time to do an unsuccessful search.**
>
> ❌: open addressing probes more once $n \ge 2$:
>
> $$
> \underbrace{1 + \frac{n}{m - n + 1}}_{\text{open addressing}} > \underbrace{1 + \frac{n}{m}}_{\text{chaining}} = 1 + \alpha \qquad (m - n + 1 < m)
> $$
>
> **(b) In open addressing insertions and deletions are faster.**
>
> ❌:
>
> - `insert`: chaining $O(1)$, open addressing up to $\frac{1}{1 - \alpha}$ probes on average
> - `delete`: both $O(1)$ once $k$ is found, but a `DELETED` mark slows later searches through its slot
>
> **(c) In open addressing we save storage space since we don't need pointers, so we can, for the same storage cost, build larger hash tables.**
>
> ✅: no pointers, so the same memory holds more slots, a lower $\alpha$ and fewer probes.
>
> **(d) Collisions (i.e., that when we insert a key we don't find an empty slot) are equally probable (under same loading factor, assuming the uniform hashing assumption)**
>
> ❌: open addressing collides more.
>
> - open addressing: the first probe hits one of the $n$ full slots, probability exactly $\alpha$
> - chaining, by Bernoulli's $(1 - x)^n > 1 - nx$ for $n \ge 2$:
>
> $$
> \begin{aligned}
> \Pr[\text{the new key's slot is nonempty}] &= 1 - \Big(1 - \frac{1}{m}\Big)^n\\
> &< 1 - \Big(1 - \frac{n}{m}\Big) = \alpha
> \end{aligned}
> $$

### Problem 4

> [!NOTE]
>
> **Q. (a) Consider a hash table of size $\boldsymbol{m = \sqrt{n}}$. Then under the uniform hashing assumption, as $\boldsymbol{n \to \infty}$, the number of empty slots tends to (i) a constant, (ii) zero, or (iii) infinity? Why?** *(HW5, 2024 HW5)*
>
> **(ii) zero**, reading the assumption as SUHA (balls into bins):
>
> $$
> \begin{aligned}
> E[Y] &= \sqrt{n}\,\Big(1 - \frac{1}{\sqrt{n}}\Big)^n \le \sqrt{n}\,e^{-\sqrt{n}} \to 0 && (1 - x \le e^{-x})\\
> \Pr[Y \ge 1] &\le E[Y] \to 0 && (Y \text{ a nonnegative integer})
> \end{aligned}
> $$
>
> **(b) If $\boldsymbol{m = cn}$, $\boldsymbol{c > 0}$, then as $\boldsymbol{n \to \infty}$, the number of empty slots tends to (i) a constant, (ii) zero, or (iii) infinity? Why?**
>
> **(iii) infinity**:
>
> $$
> E[Y] = cn\,\Big[\Big(1 - \frac{1}{cn}\Big)^{cn}\Big]^{1/c} \approx cn\,e^{-1/c} \to \infty
> $$
>
> **(c) If $\boldsymbol{m = n^a}$, $\boldsymbol{a > 1}$, then as $\boldsymbol{n \to \infty}$, the number of empty slots tends to (i) a constant, (ii) zero, or (iii) infinity? Why?**
>
> **(iii) infinity**:
>
> $$
> Y \ge n^a - n \to \infty \qquad (n \text{ keys fill at most } n \text{ slots})
> $$

### Problem 5

> [!NOTE]
>
> **Q. Let $\boldsymbol{H}$ be an open address hash table, initialized with 4 slots. Assume that the load factor cannot exceed 0.75, and assume that re-hashing is done by doubling.**
>
> **During each insertion of a new element into $\boldsymbol{H}$, suppose that the hash function used to generate a probe sequence is obtained via linear probing, based on the auxiliary hash function $\boldsymbol{h(k) = k \bmod m}$, where $\boldsymbol{m}$ equals the number of slots in the hash table.**
>
> **Draw the final open address hash table obtained after inserting into $\boldsymbol{H}$ the following integers 12, 43, 13, 88, 23, 26, 11, 5 in this given order.** *(HW5, 2024 HW5)*
>
> Before inserting $k$: if $\frac{n + 1}{m} > 0.75$, double $m$ and reinsert every key with the new $m$.
>
> ```text
> slot                    0  1  2  3
> insert 12, 43, 13      12 13  · 43   α = 3/4
>
> 88: 4/4 > 0.75 → double to m = 8, rehash 12 → 4, 13 → 5, 43 → 3
> slot                    0  1  2  3  4  5  6  7
> insert 88, 23, 26      88  · 26 43 12 13  · 23   α = 6/8
>
> 11: 7/8 > 0.75 → double to m = 16, rehash 88 → 8, 26 → 10, 43 → 11, 12 → 12, 13 → 13, 23 → 7
> slot                    0  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15
> insert 11, 5            ·  ·  ·  ·  ·  5  · 23 88  · 26 43 12 13 11  ·   α = 8/16
> 11: slots 11, 12, 13 taken → 14
> ```
>
> **Final table, $\boldsymbol{m = 16}$**, the other 8 slots empty:
>
> | slot | 5 | 7 | 8 | 10 | 11 | 12 | 13 | 14 |
> |---|---|---|---|---|---|---|---|---|
> | key | 5 | 23 | 88 | 26 | 43 | 12 | 13 | 11 |

### Problem 6

> [!NOTE]
>
> **Q. Collision Resolution Assume simple uniform hashing in the entire problem.** *(HW5, 2024 HW5)*
>
> **(a) Consider a hash table with $\boldsymbol{m}$ slots that uses chaining for collision resolution. The table is initially empty. What is the probability that, after 4 keys are inserted, there is a chain of size exactly 3?**
>
> $$
> \Pr = \underbrace{\binom{4}{3}}_{\text{which 3 keys}} \cdot \underbrace{m}_{\text{their slot}} \cdot \underbrace{\frac{1}{m^3}}_{\text{all 3 there}} \cdot \underbrace{\frac{m - 1}{m}}_{\text{the 4th elsewhere}} = \frac{4(m - 1)}{m^3}
> $$
>
> The cases are disjoint: 4 keys cannot form two chains of exactly 3.
>
> **(b) Consider a hash table with $\boldsymbol{m}$ slots that uses open addressing with linear probing. The table is initially empty. A key $\boldsymbol{k_1}$ is inserted into the table, followed by key $\boldsymbol{k_2}$, and then key $\boldsymbol{k_3}$. What is the probability that the total number of probes while inserting these keys is at least 4?**
>
> The total is 3 only if $k_2$ misses $k_1$'s slot and $k_3$ misses both full slots:
>
> $$
> \Pr[\ge 4] = 1 - \frac{m - 1}{m} \cdot \frac{m - 2}{m} = \frac{3m - 2}{m^2}
> $$
>
> **(c) Suppose you have a hash table where the load-factor $\boldsymbol{a}$ is related to the number $\boldsymbol{n}$ of elements in the table by the following formula: $\boldsymbol{a = 1 - \frac{1}{\sqrt{n}}}$. If you resolve collisions by open addressing, what is the expected time for an unsuccessful search in terms of $\boldsymbol{n}$?**
>
> **$\boldsymbol{\Theta(\sqrt{n})}$**, reading the assumption as uniform hashing, with $m = \frac{n}{a}$ and $n(1 - a) = \sqrt{n}$:
>
> $$
> E[\text{probes}] = \frac{m + 1}{m - n + 1} = \frac{n + a}{n(1 - a) + a} = \frac{n + a}{\sqrt{n} + a} = \Theta(\sqrt{n})
> $$

### Problem 7

> [!NOTE]
>
> **Q. Amortized analysis.** *(HW5, 2024 HW5)*
>
> **(a) For the case table doubling and halving, using the charging method (i.e., define the amortized cost by assigning appropriate additional cost to past operations) prove that the amortized cost both of insertions and deletions is $\boldsymbol{O(1)}$. Table doubling occurs when the number of stored elements $\boldsymbol{n}$ becomes $\boldsymbol{n = m}$, in which case $\boldsymbol{m \to 2n}$ with cost $\boldsymbol{\Theta(m)}$. Table halving occurs when the table becomes $\boldsymbol{\frac{1}{4}}$ full, i.e., $\boldsymbol{n = \frac{m}{4}}$, in which case $\boldsymbol{m \to 2n}$, incurring cost $\boldsymbol{\Theta(m)}$. Hint: the case of insertions is proved in the slides. Use the same idea to prove the case of deletions.**
>
> - costs: insert or delete $c_0$, doubling $2cm$, halving $\le cm$
> - $m$: the current size, built by the last resize **half full**, with $\frac{m}{2}$ elements
> - a resize charges the operations since the last resize:
>
> $$
> \begin{aligned}
> \text{doubling at } n = m \implies\ & \ge \frac{m}{2} \text{ inserts share } 2cm\text{: } \le 4c \text{ each}\\
> \text{halving at } n = \frac{m}{4} \implies\ & \ge \frac{m}{4} \text{ deletes share } cm\text{: } \le 4c \text{ each}
> \end{aligned}
> $$
>
> - an operation is charged only by the 1st resize after it → once
> - insert, delete **$\boldsymbol{\le c_0 + 4c = O(1)}$** $\forall m$
>
> Why $\frac{1}{4}$: halving as soon as $n < \frac{m}{2}$ thrashes.
>
> - right after a doubling, alternating delete and insert → a resize each time, $\Theta(n)$ each
>
> **(b) For the case of $\boldsymbol{2-3}$ trees use the charging method to prove that we can use amortized costs of $\boldsymbol{O(\log(n))}$ for insertion and $\boldsymbol{\emptyset}$ for deletions, where $\boldsymbol{n}$ is the size of the set of keys in the tree at the time of the insertion.**
>
> - insert or delete at size $n$: one root-to-leaf path, $\le c_2 \log n$
> - **rule**: a delete from size $n$ to $n - 1$ charges **the latest insert from $\boldsymbol{n - 1}$ to $\boldsymbol{n}$**
> - **Claim: each insert $\boldsymbol{I}$ is charged at most once.**
>
> *Proof.*
>
> $$
> \begin{aligned}
> I \text{ took the size } n - 1 \to n \implies\ & \text{only deletes from } n \text{ can charge } I\\
> \text{the first one charges } I \implies\ & \text{the size drops to } n - 1\\
> \text{a later delete from } n \implies\ & \text{a newer insert restored } n\text{: it is the latest}
> \end{aligned}
> $$
>
> - charged insert: $\le c_2 \log n + c_2 \log n$ (**same $\boldsymbol{n}$**) → **$\boldsymbol{2c_2 \log n = O(\log n)}$**
> - delete: $c - c = 0$ → **$\boldsymbol{\emptyset}$**
>
> ❌ charging the same key's insert: insert $x$ at size 1, $N - 1$ more keys, delete $x$ → $\Theta(\log N)$ on an insert priced $O(\log 1)$
>
> ❌ 2024 student solution, charging the latest insert of all: $N$ inserts, $N$ deletes → it is charged $N$ times

## Midterm 2021

Graph questions 2C, 3(k), 3(l) and Problem 7 are left out: graphs come after this midterm.

### Problem 1

#### A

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

#### B

> [!NOTE]
>
> **Q. Prove or disprove that $\boldsymbol{3^n = O(2^n)}$.** *(2021 midterm)*
>
> **Disprove**, by the limit test:
>
> $$
> \begin{aligned}
> \lim_{n \to \infty}\frac{3^n}{2^n} = \lim_{n \to \infty}\Big(\frac32\Big)^n = \infty \implies\ & 3^n = \omega(2^n)\\
> \implies\ & 3^n \ne O(2^n)
> \end{aligned}
> $$

#### C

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

### Problem 2

#### A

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

#### B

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

### Problem 3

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
> **(c) Given a hash table of size $\boldsymbol{n}$ with $\boldsymbol{n}$ elements, using chaining, the minimum element can always be found in $\boldsymbol{O(1)}$ time.**
>
> ❌: a hash table keeps **no order**, so finding the minimum scans every slot and chain: $\Theta(n)$.
>
> **(d) Running merge sort on an array of size $\boldsymbol{n}$ which is already correctly sorted takes $\boldsymbol{O(n)}$ time.**
>
> ❌: **best = worst** $= \Theta(n\log n)$:
>
> - the split ignores the values → still $\log_2 n$ levels, each merging all $n$ elements
> - merging two sorted halves of size $k$ still takes $k$ comparisons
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
> **(g) Consider a family of hash functions consisting of the single hash function $\boldsymbol{h(k) = k - 99}$, $\boldsymbol{k = 0, 1, \dots, 99}$. Suppose that the set of keys $\boldsymbol{U = \{0, \dots, 10\}}$. Is this family of hash functions universal?**
>
> ✅: $h$ is one-to-one on $U$, so no pair collides:
>
> $$
> \lvert \{h' \in H : h'(k_1) = h'(k_2)\} \rvert = 0 \le \frac{\lvert H \rvert}{m} \qquad \forall k_1 \ne k_2
> $$
>
> **(h) Consider the hash function defined earlier, a hash table of size $\boldsymbol{m = 100}$, and keys from $\boldsymbol{U = \{0, \dots, 10\}}$. Does this hash function satisfy the simple uniform hashing assumption?**
>
> ❌: reading the slot $k - 99 < 0$ as $99 - k$, the 11 keys reach only 11 of the 100 slots:
>
> $$
> \Pr_k[\text{slot } i] = \begin{cases} \frac{1}{11} & i = 89, \dots, 99\\ 0 \ne \frac{1}{100} & i = 0, \dots, 88 \end{cases}
> $$
>
> **(i) Inserting an element into a binary search tree of size $\boldsymbol{n}$ always takes $\boldsymbol{O(\log n)}$ time.** *(2021 midterm)*
>
> ❌: an insert takes $O(h)$, and an unbalanced BST can be a path, $h = n - 1$
>
> → inserting past its deepest leaf takes $\Theta(n)$
>
> **(j) Any two (possibly unbalanced) BSTs containing $\boldsymbol{n}$ elements each can be merged into a single balanced BST in $\boldsymbol{O(n)}$ time.**
>
> **(j) ✅**: the method below never uses balance: an in-order traversal costs $\Theta(n)$ whatever the shape.

### Problem 4

#### A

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

#### B and C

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

### Problem 5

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

### Problem 6

> [!NOTE]
>
> **Problem 6. Describe an efficient method to merge two balanced BSTs with $\boldsymbol{n}$ elements into a balanced BST. We expect your algorithm to run in $\boldsymbol{O(n)}$ time.** *(2021 midterm)*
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
