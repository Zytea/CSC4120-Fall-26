# Lec 1.0–1.1: Asymptotic Complexity

## Exam Facts

- **Running time** ($\log = \log_2$): the worst case over all inputs of size $n$:

  $$
  T(n) = \max_{x:\ \lvert x \rvert = n} \operatorname{time}(A, x)
  $$

- **Definitions** ($c, c_1, c_2 > 0$ and $n_0$: constants, independent of $n$):

  $$
  \begin{aligned}
  f = O(g) &\iff \exists c, n_0:\ f(n) \le c\,g(n) \quad \forall n \ge n_0 && \text{at most as fast}\\
  f = \Omega(g) &\iff \exists c, n_0:\ f(n) \ge c\,g(n) \quad \forall n \ge n_0 && \text{at least as fast}\\
  f = \Theta(g) &\iff \exists c_1, c_2, n_0:\ c_1 g(n) \le f(n) \le c_2 g(n) \quad \forall n \ge n_0 && O \text{ and } \Omega\\
  f = o(g) &\iff \forall c\ \exists n_0:\ f(n) < c\,g(n) \quad \forall n \ge n_0 && \text{strictly slower}\\
  f = \omega(g) &\iff \forall c\ \exists n_0:\ f(n) > c\,g(n) \quad \forall n \ge n_0 && \text{strictly faster}
  \end{aligned}
  $$

  - "$=$" means "$\in$", one-way: $n = O(n^2)$, never $O(n^2) = n$
- **Limit test**, $L = \lim_{n \to \infty} \frac{f(n)}{g(n)}$:

| $\boldsymbol{L}$ | $\boldsymbol{o}$ | $\boldsymbol{O}$ | $\boldsymbol{\Theta}$ | $\boldsymbol{\Omega}$ | $\boldsymbol{\omega}$ |
|---|---|---|---|---|---|
| $0$ | ✅ | ✅ | ❌ | ❌ | ❌ |
| $0 < L < \infty$ | ❌ | ✅ | ✅ | ✅ | ❌ |
| $\infty$ | ❌ | ❌ | ❌ | ✅ | ✅ |

- With no limit, bound $\frac{f}{g}$ directly or sandwich $f$ between envelopes.
- **Hierarchy**, $f \prec g$ meaning $f = o(g)$, for $0 < \varepsilon < 1 < k$ and $1 < a < b$:

  $$
  1 \prec \log\log n \prec \log n \prec \log^k n \prec n^\varepsilon \prec n \prec n\log n \prec n^k \prec a^n \prec b^n \prec n! \prec n^n
  $$

- **Rules**:

| Rule | Formula |
|---|---|
| sum | $f + g = \Theta(\max(f, g))$ |
| product | $f_1 = O(g_1),\ f_2 = O(g_2) \Rightarrow f_1 f_2 = O(g_1 g_2)$ |
| log base | $\log_a n = \dfrac{\log_b n}{\log_b a} = \Theta(\log n)$ |
| exponential base | $a^n = o(b^n)$ for $a < b$<br>$2^{n+1} = \Theta(2^n)$, but $2^{2n} = \omega(2^n)$ |
| power swap | $a^{\log_b n} = n^{\log_b a}$ |
| factorial | $n! \approx \sqrt{2\pi n}\,(\frac{n}{e})^n$<br>$\log n! = \Theta(n\log n)$ |
| geometric sum | $\sum_{i=0}^{n} c^i = \begin{cases}\Theta(1) & c < 1\\ \Theta(n) & c = 1\\ \Theta(c^n) & c > 1\end{cases}$ |
| polynomial sum | $\sum_{i=1}^{n} i^k = \Theta(n^{k+1})$ |

- **Bounds** and what proves them:

| | upper bound $\boldsymbol{O(f)}$ | lower bound $\boldsymbol{\Omega(f)}$ |
|---|---|---|
| algorithm, $T(n)$ | **every** input of size $n$ | **one** input of each size $n$ |
| problem | **one** algorithm | **every** algorithm |

- Known algorithms give **no lower bound** for the problem.
- Simplex: exponential worst case, fast in practice ← its **average** case, not its best case.

| Question | Method |
|---|---|
| tight $\Theta$ of a formula | dominant term<br>rewrite logs and exponents first ($a^{\log_b n} = n^{\log_b a}$, Stirling) |
| compare or rank $f$, $g$<br>prove or disprove $f = O(g)$, $\Omega(g)$, $\Theta(g)$ | **limit test** on $\frac{f}{g}$ after cancelling common factors<br>the limit from the **hierarchy**, L'Hôpital, $m = \log n$, or $\log f$ vs $\log g$ |
| asked for $c$, $n_0$, or "from the definition" | exhibit $c$, $n_0$<br>to disprove, show $\frac{f}{g}$ unbounded |
| a property of abstract $f$, $g$ | the definition: add the $c$'s, take the larger $n_0$<br>❌ by a counterexample |
| oscillating $f$ (no limit) | sandwich between envelopes<br>a leading coefficient returning to 0 rules out $\Theta(n^a)$ |
| $T(n) = \Theta(f)$ for an algorithm | $O$ for all inputs, plus one bad input per size |
| T/F on a problem's complexity | upper: one algorithm<br>lower: all algorithms |

## 1. Running Time

- ==**Execution time**== $\operatorname{time}(A, x)$: the # **basic steps** of algorithm $A$ on input $x$, in a simple machine model.
  - **not unique**: it depends on the computer and on the particular input
- ==**Worst-case running time**==, the "conservative" definition:

  $$
  T(n) = \max_{x:\ \lvert x \rvert = n} \operatorname{time}(A, x)
  $$

  - well defined, but **we must find the worst input** of size $n$
- Running example: **does a list $\boldsymbol{a_1, \dots, a_n}$ contain $\boldsymbol{k}$?**
- ==**Linear search**== checks $a_i = k$ one by one.
  - $k = a_1$: 1 step
  - $k$ absent: $n$ steps, the worst input → $T(n) = n$

> [!NOTE]
>
> **Q. Alg 1 has $\boldsymbol{T_1(n) = 2n + 20}$, Alg 2 has $\boldsymbol{T_2(n) = n^2}$.** *(slide question)*
>
> - **Which is better to use?**
>
>   **Alg 1**: $\Theta(n)$ beats $\Theta(n^2)$ for large inputs.
>
> - **How about if $\boldsymbol{T_1(n) = 10000n + 20}$?**
>
>   **Alg 1** still: the constant only moves the crossover.

## 2. Asymptotic Notation

- Goal: the **growth** of $T(n)$ as $n \to \infty$.
- ==**Asymptotic complexity**==: only the **rate of growth**, i.e. the **dominant term**.
  - forget its multiplicative constant and the lower-order terms

  → instruction sets and compiler optimizations become irrelevant: they change only constants

### 2.1 The Five Notations

For ==**asymptotically nonnegative**== $f$, $g$ ($\ge 0$ for all large $n$), with **constants** $c, c_1, c_2 > 0$ and $n_0$, independent of $n$:

$$
\begin{aligned}
f = O(g) &\iff \exists c, n_0:\ f(n) \le c\,g(n) \quad \forall n \ge n_0 && \textbf{at most} \text{ as fast}\\
f = \Omega(g) &\iff \exists c, n_0:\ f(n) \ge c\,g(n) \quad \forall n \ge n_0 && \textbf{at least} \text{ as fast}\\
f = \Theta(g) &\iff \exists c_1, c_2, n_0:\ c_1 g(n) \le f(n) \le c_2 g(n) \quad \forall n \ge n_0 && \textbf{as fast}\\
f = o(g) &\iff \forall c\ \exists n_0:\ f(n) < c\,g(n) \quad \forall n \ge n_0 && \textbf{strictly slower}\\
f = \omega(g) &\iff \forall c\ \exists n_0:\ f(n) > c\,g(n) \quad \forall n \ge n_0 && \textbf{strictly faster}
\end{aligned}
$$

<img src="assets/lec1.1-def-theta.png" alt="f = Θ(g): for n ≥ n0, f(n) stays between c1·g(n) and c2·g(n)" style="zoom:33%;" /><img src="assets/lec1.1-def-bigo.png" alt="f = O(g): for n ≥ n0, f(n) stays below c·g(n)" style="zoom:33%;" /><img src="assets/lec1.1-def-omega.png" alt="f = Ω(g): for n ≥ n0, f(n) stays above c·g(n)" style="zoom:33%;" />

Left to right: $\Theta$, $O$, $\Omega$; only $n \ge n_0$ counts.

- **$\boldsymbol{\Theta \iff O}$ and $\boldsymbol{\Omega}$**: take the larger of the two $n_0$.
- $O$, $\Omega$, $\Theta$ need **one** valid pair $c$, $n_0$.
- $o$, $\omega$ need **every** $c$, with $n_0$ depending on $c$.
  - $2n = o(n^2)$, but $2n \ne o(n)$: $c = 1$ fails
- $o$ is **strictly slower**, never $\Theta$:

  $$
  f = o(g) \Rightarrow f = O(g) \text{ and } f \ne \Omega(g)
  $$

- **Duality**:

  $$
  f = O(g) \iff g = \Omega(f), \qquad f = o(g) \iff g = \omega(f)
  $$

- Ranking "by increasing order of growth" = a chain of $o$: $f_1 \prec f_2$ means $f_1 = o(f_2)$.

> [!NOTE]
>
> **Q. Exercises:** *(Recitation 1)*
>
> - $x =$ ==$O$== $(x^2)$, $c =$ ==$1$==, $n_0 =$ ==$1$==
> - $x =$ ==$\Omega$== $(\log(x))$, $c =$ ==$1$==, $n_0 =$ ==$1$==
> - $x^3 =$ ==$O$== $(2^x)$, $c =$ ==$1$==, $n_0 =$ ==$10$==

### 2.2 "$=$" Means "$\in$"

- ==**$\boldsymbol{\Theta(g)}$**==, $O(g)$, $\Omega(g)$: **sets** of functions growing **as fast as**, **at most as fast as**, **at least as fast as** $g$.
  - $f = O(g)$ means $f \in O(g)$: **one-way**, $n = O(n^2)$ but never "$O(n^2) = n$"
  - in an expression, the set stands for one anonymous member:

    $$
    T(n) = g(n) + O(n^2) \iff T(n) - g(n) \in O(n^2)
    $$

- $O$, $\Omega$, $\Theta$ compare **rates** as $\le$, $\ge$, $=$ compare numbers, e.g. on the slide:

  $$
  \begin{gathered}
  100n^2 + 5n - 5 = 0.1n^2 + 100n^{1.9} - 5 = \Theta(n^2)\\
  n^{1.5} = O(n^2), \qquad 2^n = \Omega(n^{1.5})
  \end{gathered}
  $$

- **$\boldsymbol{O}$ and $\boldsymbol{\Omega}$ alone may be loose**: $2n^{1.5} - 5 = O(n^2)$ is true, yet its rate is $n^{1.5}$.

  → only $\Theta$ fixes the rate

- Constants inside are irrelevant: $O(5n) = O(n)$, $\Omega(2) = \Omega(1)$, and $\Theta(1)$ = between two positive constants.

### 2.3 Sum and Product Rules

- ==**Sum rule**==: a sum is $\Theta$ of its dominant term, so phases run one after another cost $\Theta$ of the slowest:

  $$
  f + g = \Theta(\max(f, g))
  $$

- ==**Product rule**==, so nested loops multiply:

  $$
  f_1 = O(g_1),\ f_2 = O(g_2) \Rightarrow f_1 f_2 = O(g_1 g_2)
  $$

- **Constant factor** $c > 0$: $c \cdot f = \Theta(f)$.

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

## 3. Comparing Growth Rates

### 3.1 Limits and the Growth Hierarchy

- ==**Limit test**==, for $f, g > 0$ and $L = \lim_{n \to \infty} \frac{f(n)}{g(n)}$:

  $$
  \begin{aligned}
  L < \infty \implies\ & f = O(g),\ c = L + 1 && (\tfrac{f}{g} \le L + 1 \text{ eventually})\\
  L > 0 \implies\ & f = \Omega(g),\ c = \tfrac{L}{2} && (\tfrac{f}{g} \ge \tfrac{L}{2} \text{ eventually})
  \end{aligned}
  $$

  - the tightest relation:

    $$
    f = \begin{cases} o(g) & L = 0\\ \Theta(g) & 0 < L < \infty\\ \omega(g) & L = \infty\end{cases}
    $$

  - a limit proves the relation outright, its $c$ and $n_0$ included
  - explicit $c$, $n_0$ are needed only when a question asks for them, or when $\frac{f}{g}$ has no limit

- **$\boldsymbol{\Theta}$ needs no limit**: $(2 + \sin n)\,n = \Theta(n)$, as $n \le (2 + \sin n)\,n \le 3n$.
- ==**Key limits**==, for $a, b > 1$ and $k, r > 0$:

  $$
  \lim_{n \to \infty} \frac{n^r}{a^n} = 0, \qquad \lim_{n \to \infty} \frac{(\log_b n)^k}{n^r} = 0
  $$

  → the textbook's rules:

  1. multiplicative constants can be omitted: $14n^2 \to n^2$
  2. $n^a$ dominates $n^b$ if $a > b$
  3. any exponential dominates any polynomial: $3^n$ dominates $n^5$ (and $2^n$)
  4. any polynomial dominates any power of a logarithm: $n$ dominates $(\log n)^3$
- ==**Growth hierarchy**==, $f \prec g$ meaning $f = o(g)$, for $0 < \varepsilon < 1 < k$ and $1 < a < b$:

  $$
  1 \prec \log\log n \prec \log n \prec \log^k n \prec n^\varepsilon \prec n \prec n \log n \prec n^k \prec a^n \prec b^n \prec n! \prec n^n
  $$

- **Techniques** when the hierarchy doesn't apply at once:
  - cancel common factors: $n \log\log n$ vs $n^{1.5}$ becomes $\log\log n$ vs $n^{0.5}$
  - L'Hôpital when $f, g \to \infty$:

    $$
    \lim_{n \to \infty} \frac{\ln n}{n^r} = \lim_{n \to \infty} \frac{n^{-1}}{r n^{r-1}} = \lim_{n \to \infty} \frac{1}{r n^r} = 0
    $$

  - substitute $m = \log n$: $n^{0.1}$ vs $(\log n)^{10}$ becomes $2^{0.1m}$ vs $m^{10}$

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

### 3.2 Logs, Exponentials, Factorials

- ==**Change of base**==, so every base gives $\Theta(\log n)$:

  $$
  \log_a n = \frac{\log_b n}{\log_b a}, \qquad \log(n^k) = k \log n = \Theta(\log n), \qquad \log 2n = 1 + \log n
  $$

  - notation: $\log^k n = (\log n)^k$, $\log\log n = \log(\log n)$
- ==**Powers**==:

  $$
  a^{\log_b n} = n^{\log_b a}, \qquad b^{\log_b n} = n, \qquad n^{1/\log_b n} = b
  $$

- **Exponentials**: the base matters, an additive shift in the exponent doesn't:

  $$
  2^{n+1} = 2 \cdot 2^n = \Theta(2^n), \qquad 4^n = 2^{2n} = \omega(2^n), \qquad 2^{n/2} = o(2^n)
  $$

- ==**Compare exponents**==: write $f = 2^{F(n)}$, $g = 2^{G(n)}$:

  $$
  f = \begin{cases} o(g) & F - G \to -\infty\\ \omega(g) & F - G \to +\infty\\ \Theta(g) & F - G \text{ bounded}\end{cases}
  $$

  - **trap**: $F = \Theta(G)$ is not enough: $2n = \Theta(n)$, yet $2^{2n} \ne O(2^n)$
- ==**Stirling**== (the ratio $\to 1$):
  $$
  n! \approx \sqrt{2\pi n}\left(\frac{n}{e}\right)^n, \qquad \log n! = n \log n - n \log e + O(\log n) = \Theta(n \log n)
  $$
  
  - without Stirling, from $(\frac n2)^{n/2} \le n! \le n^n$:
  
    $$
    \frac{n}{2}\log\frac{n}{2} \le \log n! \le n \log n
    $$

> [!NOTE]
>
> **Q. Compute simple, tight asymptotic bounds for $\boldsymbol{f(n)}$, where $\boldsymbol{f(n)}$ is the following:** *(Recitation 1)*
>
> - **$\boldsymbol{10^{80}}$ (the number of atoms in the universe)**
>
>   $\Theta(1)$: a constant.
>
> - **$\boldsymbol{\log_{\ln(5)}(\log^{\log(100)} n)}$**
>
>   $\Theta(\log\log n)$, a constant times $\log\log n$:
>
>   $$
>   \log_{\ln 5}\big((\log n)^{\log 100}\big) = \frac{\log 100}{\log \ln 5} \cdot \log\log n
>   $$
>
> - **$\boldsymbol{(20n)^7}$**
>
>   $\Theta(n^7)$: $(20n)^7 = 20^7 n^7$.
>
> - **$\boldsymbol{5^{\log(3)} n^3 + 10^{80} n^2 + \log(3) n^{3.1} + 6006}$**
>
>   $\Theta(n^{3.1})$: the highest power, whatever the coefficients.
>
> - **$\boldsymbol{\log\binom{n}{\frac n2}}$ (hint: use Stirling's approximation, $\boldsymbol{n! \approx \sqrt{2\pi n}\left(\frac{n}{e}\right)^n}$)**
>
>   $\Theta(n)$:
>
>   $$
>   \begin{aligned}
>   \binom{n}{\frac n2} = \frac{n!}{\big((\frac n2)!\big)^2} \approx\ & 2^n\sqrt{\frac{2}{\pi n}} && \text{(Stirling)}\\
>   \implies \log\binom{n}{\frac n2} =\ & n - \frac{1}{2}\log\frac{\pi n}{2} + o(1)
>   \end{aligned}
>   $$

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

> [!NOTE]
>
> **Q. In each of the following situations, indicate whether $\boldsymbol{f = O(g)}$, or $\boldsymbol{f = \Omega(g)}$, or both (in which case $\boldsymbol{f = \Theta(g)}$).** *(DPV 0.1)*
>
> | | $\boldsymbol{f(n)}$ | $\boldsymbol{g(n)}$ | Answer | Key step |
> |---|---|---|---|---|
> | (a) | $n - 100$ | $n - 200$ | $\Theta$ | both $\Theta(n)$ |
> | (b) | $n^{1/2}$ | $n^{2/3}$ | $O$ | smaller power |
> | (c) | $100n + \log n$ | $n + (\log n)^2$ | $\Theta$ | both $\Theta(n)$ |
> | (d) | $n \log n$ | $10n \log 10n$ | $\Theta$ | $10n(\log 10 + \log n) = \Theta(n \log n)$ |
> | (e) | $\log 2n$ | $\log 3n$ | $\Theta$ | $1 + \log n$ vs $\log 3 + \log n$ |
> | (f) | $10 \log n$ | $\log(n^2)$ | $\Theta$ | $\log(n^2) = 2\log n$ |
> | (g) | $n^{1.01}$ | $n \log^2 n$ | $\Omega$ | $n^{0.01}$ vs $\log^2 n$ |
> | (h) | $\frac{n^2}{\log n}$ | $n(\log n)^2$ | $\Omega$ | $n$ vs $\log^3 n$ |
> | (i) | $n^{0.1}$ | $(\log n)^{10}$ | $\Omega$ | polynomial vs power of log |
> | (j) | $(\log n)^{\log n}$ | $\frac{n}{\log n}$ | $\Omega$ | $(\log n)^{\log n} = n^{\log\log n}$ beats every polynomial |
> | (k) | $\sqrt{n}$ | $(\log n)^3$ | $\Omega$ | polynomial vs power of log |
> | (l) | $n^{1/2}$ | $5^{\log_2 n}$ | $O$ | $5^{\log_2 n} = n^{\log_2 5}$, a power above $\frac12$ |
> | (m) | $n 2^n$ | $3^n$ | $O$ | $n(\frac{2}{3})^n \to 0$ |
> | (n) | $2^n$ | $2^{n+1}$ | $\Theta$ | $2^{n+1} = 2 \cdot 2^n$ |
> | (o) | $n!$ | $2^n$ | $\Omega$ | hierarchy: $a^n \prec n!$ |
> | (p) | $(\log n)^{\log n}$ | $2^{(\log_2 n)^2}$ | $O$ | exponents $m\log m$ vs $m^2$, $m = \log n$ |
> | (q) | $\sum_{i=1}^{n} i^k$ | $n^{k+1}$ | $\Theta$ | polynomial sum |

### 3.3 Sums

- ==**Geometric series**==, $\Theta$ of its largest term:
  $$
  \sum_{i=0}^{n} x^i = \frac{1 - x^{n+1}}{1 - x} \quad (x \ne 1), \qquad \sum_{i=0}^{\infty} x^i = \frac{1}{1 - x} \quad (\lvert x \rvert < 1)
  $$
  
- ==**Polynomial sums**==, for a constant $k \ge 0$:

  $$
  \begin{aligned}
  \sum_{i=1}^{n} i^k \ge\ & \frac{n}{2}\Big(\frac{n}{2}\Big)^k && \text{(the top } \tfrac{n}{2} \text{ terms, each} \ge (\tfrac{n}{2})^k)\\
  \sum_{i=1}^{n} i^k \le\ & n \cdot n^k && (n \text{ terms, each} \le n^k)\\
  \implies \sum_{i=1}^{n} i^k =\ & \Theta(n^{k+1})
  \end{aligned}
  $$

  - exactly, for $k = 1$:

    $$
    1 + 2 + \dots + n = \frac{n(n+1)}{2}
    $$

> [!NOTE]
>
> **Q. Show that, if $\boldsymbol{c}$ is a positive real number, then $\boldsymbol{g(n) = 1 + c + c^2 + \cdots + c^n}$ is:** *(DPV 0.2)*
>
> **The moral: in big-$\boldsymbol{\Theta}$ terms, the sum of a geometric series is simply the first term if the series is strictly decreasing, the last term if the series is strictly increasing, or the number of terms if the series is unchanging.**
>
> **(a) $\boldsymbol{\Theta(1)}$ if $\boldsymbol{c < 1}$.**
>
> $$
> 1 \le g(n) \le \sum_{i \ge 0} c^i = \frac{1}{1 - c}
> $$
>
> **(b) $\boldsymbol{\Theta(n)}$ if $\boldsymbol{c = 1}$.**
>
> $$
> g(n) = n + 1
> $$
>
> **(c) $\boldsymbol{\Theta(c^n)}$ if $\boldsymbol{c > 1}$.**
>
> $$
> c^n \le g(n) = \frac{c^{n+1} - 1}{c - 1} < \frac{c}{c - 1} \cdot c^n
> $$

### 3.4 Oscillating Functions

- No limit → **sandwich** $f$ between simpler bounds.
- A coefficient **bounded away from 0** is harmless:

  $$
  (2 + \sin n)\,n^2 = \Theta(n^2)
  $$

- A **leading coefficient that keeps returning to 0** rules out every $\Theta(n^a)$.

> [!NOTE]
>
> **Q. Some important properties of growth of functions.**
>
> **For $\boldsymbol{a, b > 1}$, $\boldsymbol{k, r > 0}$, $\boldsymbol{\lim_{n \to \infty} \frac{n^r}{a^n} = 0}$, $\boldsymbol{\lim_{n \to \infty} \frac{(\log_b n)^k}{n^r} = 0}$.**
>
> **Fill in $\boldsymbol{\Theta}$, $\boldsymbol{O}$ or $\boldsymbol{\Omega}$:** *(slide exercise)*
>
> - $(1.01)^n =$ ==$\Omega$== $(n^{10} \log n)$
>
>   an exponential beats every polynomial, as $n^{10}\log n \le n^{11}$
>
> - $n \log\log n =$ ==$O$== $(n^{1.5})$
>
>   cancel $n$ → $\log\log n \prec n^{0.5}$
>
> - $n^2 + n(\log n)^2 =$ ==$\Theta$== $(n^2)$
>
>   the dominant term is $n^2$
>
> - $f(n) = (1 + \sin(n + 10))n^2 + 2n^{1.5} + 10 =$ ==$\Omega$== $(n^{1.5})$, $=$ ==$O$== $(n^2)$, $= \Theta($==$(1 + \sin(n + 10))n^2 + n^{1.5}$==$)$
>
>   the bounds, as $0 \le 1 + \sin(n + 10) \le 2$:
>
>   $$
>   2n^{1.5} + 10 \le f(n) \le 2n^2 + 2n^{1.5} + 10
>   $$
>
>   <img src="assets/lec1.1-oscillation.png" alt="f(n) = (1+sin(n+10))n² + 2n^1.5 + 10 oscillating between the lower envelope 2n^1.5 + 10 and the upper envelope 2n² + 2n^1.5 + 10" style="zoom:30%;" />
>
>   $f(n)$ swings between its two envelopes forever:
>
>   - both bounds are tight
>   - $\Theta$ keeps the factor $1 + \sin(n + 10)$
>   - no $\Theta(n^a)$ exists:
>
>     $$
>     \begin{aligned}
>     a < 2 \implies\ & f \ne O(n^a) && (f(n) \ge n^2 \text{ whenever } \sin(n + 10) \ge 0)\\
>     a = 2 \implies\ & f \ne \Omega(n^2) && (\inf_n \big(1 + \sin(n + 10)\big) = 0)\\
>     a > 2 \implies\ & f \ne \Omega(n^a) && (f = O(n^2))
>     \end{aligned}
>     $$

## 4. Complexity of Algorithms

### 4.1 Growth Classes

- $\Theta(\log n)$ **great**, $\Theta(n)$ **good**, $\Theta(n^2), \Theta(n^3), \dots$ in between, $\Theta(2^n)$ **bad**.
- **A faster computer does not save an exponential algorithm** (A: $10^6$ ops/s, B: $\sim 10^7 \times$ faster):

| $\boldsymbol{n}$ | $\boldsymbol{n^2}$ on A | $\boldsymbol{n^3}$ on A | $\boldsymbol{n^3}$ on B | $\boldsymbol{2^n}$ on A | $\boldsymbol{2^n}$ on B |
|---|---|---|---|---|---|
| $10^2$ | 10 ms | 1 s | 100 ns | $4 \times 10^{16}$ yrs | $4 \times 10^9$ yrs |
| $10^6$ | **11.6 days** | 32,000 yrs | **~28 hrs** | $10^{300000}$ yrs | $10^{300000}$ yrs |

### 4.2 Proving Bounds on $T(n)$

- $T(n)$ is often **hard to know** → prove bounds.
- **$\boldsymbol{T(n) = O(f(n))}$**: **for all** inputs of size $n$, the time is $\le c \cdot f(n)$ ($n \ge n_0$).

  → the time grows at most as fast as $f(n)$

- **$\boldsymbol{T(n) = \Omega(f(n))}$**: **there is an** input of each size $n$ taking time $\ge c \cdot f(n)$.

  → the worst-case time grows at least as fast as $f(n)$

> [!NOTE]
>
> **Q. Why for $\boldsymbol{O(f(n))}$ I need to prove "for all inputs", and for $\boldsymbol{\Omega(f(n))}$ I need to prove that "there exist one input".** *(slide question)*
>
> $T(n)$ is a max over the inputs of size $n$:
>
> $$
> \begin{aligned}
> \max_{x:\ \lvert x \rvert = n} \operatorname{time}(A, x) \le c f(n) \iff\ & \forall x,\ \lvert x \rvert = n: \operatorname{time}(A, x) \le c f(n)\\
> \max_{x:\ \lvert x \rvert = n} \operatorname{time}(A, x) \ge c f(n) \iff\ & \exists x,\ \lvert x \rvert = n: \operatorname{time}(A, x) \ge c f(n)
> \end{aligned}
> $$

- ==**Recipe for $\boldsymbol{T(n) = \Theta(f(n))}$**==:
  1. show $T(n) = O(f(n))$: an argument valid for **all** inputs
  2. **construct one input** of each size $n$ taking $\Omega(f(n))$
- Linear search, $T(n) = \Theta(n)$:
  1. every input checks each $a_i$ at most once → $O(n)$
  2. $k$ absent → $n$ checks → $\Omega(n)$

### 4.3 Worst, Average and Best Case

| Case | Definition | Use |
|---|---|---|
| ==**Worst**== | $\max_{\lvert x \rvert = n} \operatorname{time}(A, x) = T(n)$ | a **guarantee** for every input<br>the default "complexity" |
| ==**Average**== | $E[\operatorname{time}(A, X)]$, $X$ of size $n$ from an assumed distribution | **typical** behavior |
| ==**Best**== | $\min_{\lvert x \rvert = n} \operatorname{time}(A, x)$ | the luckiest input only: says little |

- best $\le$ average $\le$ worst, and $O$, $\Omega$, $\Theta$ apply to each case.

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

## 5. Complexity of Problems

- ==**Complexity of a problem**==: the worst-case complexity of the **best possible** algorithm.
  - over **all** algorithms, including ones not yet found
- Each known algorithm → an **upper** bound for $P$, the fastest known giving the best one.
- Known algorithms → **no lower bound**: a faster one may exist.
  - an algorithm's $\Theta(g)$ bounds only that algorithm
  - $P = \Omega(f)$ is **false** once some algorithm for $P$ runs in $o(f)$
- Searching an unsorted list is $\Theta(n)$:
  1. linear search → $O(n)$
  2. $\Omega(n)$:

     $$
     \begin{aligned}
     \text{an algorithm skips some } a_i \implies\ & \text{it fails when } k = a_i\\
     \implies\ & \text{every algorithm reads all } n
     \end{aligned}
     $$

> [!NOTE]
>
> **Q. Sorting $\boldsymbol{n}$ numbers:** *(slide question)*
>
> - **How to define the complexity of sorting $\boldsymbol{n}$ numbers?**
>
>   We need **at least** $n\log n$ and **at most** $n\log n$ to solve it with **any** algorithm: the worst case of the best algorithm is $\Theta(n \log n)$.
>
> - **How to prove that the sorting problem has complexity $\boldsymbol{n \log n}$?**
>
>   1. **upper bound**: there **exists** an algorithm solving it in $O(n\log n)$, e.g. mergesort
>   2. **lower bound**: **every** algorithm needs $\Omega(n \log n)$, proved for comparison sorts by counting the leaves of a decision tree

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
