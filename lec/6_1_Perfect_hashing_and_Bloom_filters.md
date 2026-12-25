# Lec 6.1–6.2: Balls into Bins, Perfect Hashing, Bloom Filters

## Exam Facts

- **Concentration bounds**: the more we know about $X$, the faster the bound decays as $a$ grows.

| Bound | Needs | Statement | Decay |
|---|---|---|---|
| Markov | $X \ge 0$, $a > 0$, and $E[X]$ | $\Pr[X \ge a] \le \frac{E[X]}{a}$ | $\frac{1}{a}$ |
| Chebyshev | $E[X]$, $\mathrm{Var}(X)$, and $a > 0$ | $\Pr[\lvert X - E[X] \rvert \ge a] \le \frac{\mathrm{Var}(X)}{a^2}$ | $\frac{1}{a^2}$ |
| Hoeffding | $S_n$, a sum of $n$ independent 0/1 variables | $\Pr[\lvert S_n - E[S_n] \rvert > a] < 2e^{-a^2/n}$ | $e^{-a^2/n}$ |

- **Union bound** and **counting with indicators**, for any events $A_j$, independent or not:

  $$
  \Pr\Big[\bigcup_{j=1}^{r} A_j\Big] \le \sum_{j=1}^{r} \Pr[A_j] \qquad X = \sum_{j=1}^{r} \mathbf 1\{A_j\} \implies E[X] = \sum_{j=1}^{r} \Pr[A_j]
  $$

- **Balls into bins**: $n$ balls, each thrown into one of $m$ bins uniformly and independently.

| Quantity | Value |
|---|---|
| expected load of a bin | $\frac{n}{m}$ |
| load of a bin | $\text{Bino}(n, \frac{1}{m}) \approx \text{Poisson}(\frac{n}{m})$ for large $n$, $m$ |
| expected number of empty bins | $m(1 - \frac{1}{m})^n \approx me^{-n/m}$ |
| expected throws until no bin is empty | $mH_m \approx m\ln m$ |
| expected number of colliding pairs | $\frac{1}{m}\binom{n}{2}$ |
| probability of no collision | $\prod_{j=1}^{n-1}(1 - \frac{j}{m}) \le e^{-n(n-1)/2m}$ |
| max load, $n = m$ | $\Theta(\frac{\ln n}{\ln\ln n})$ whp |
| max load, each ball to the emptier of 2 random bins | $\frac{\ln\ln n}{\ln 2} + O(1)$ whp |

- **Perfect hashing** of a static set $S$ of $n$ keys: **worst-case $\boldsymbol{O(1)}$ lookup**.
  - build: draw $h$ from a universal family, test it on $S$, redraw until it passes
  - the draws are independent, each passes with probability $p > \frac{1}{2}$, so the number of draws until the first pass has

    $$
    E[\text{draws}] = \frac{1}{p} < 2
    $$

| Scheme | Slots | Test on $S$ | Passes with probability $> \frac{1}{2}$ by |
|---|---|---|---|
| one level | $n^2$ | no collision | union bound: $\binom{n}{2}\frac{1}{n^2} < \frac{1}{2}$ |
| two levels | $n$ buckets<br>$n_i^2$ for bucket $i$ | level 1: $\sum_{i=1}^{n} n_i^2 \le 4n$<br>bucket $i$: no collision | Markov: $E[\sum_{i=1}^{n} n_i^2] < 2n$<br>the one-level bound, per bucket |

- Two levels:
  - $\le 5n$ slots, expected build time $O(n)$
  - a lookup costs 2 hashes and 1 comparison
- **Bloom filter**, $m$ bits, $k$ fully random hash functions, $n$ elements: "no" is always right, "yes" may be a false positive.

  $$
  \begin{aligned}
  p_0 &= \Big(1 - \frac{1}{m}\Big)^{kn} \approx e^{-kn/m} && \text{(a given bit is still 0)}\\
  f &\approx (1 - p_0)^k \approx (1 - e^{-kn/m})^k && \text{(false positive rate)}\\
  k_{opt} &= \frac{m}{n}\ln 2 && (p_0 = \tfrac{1}{2})\\
  f_{opt} &= 0.5^{k_{opt}} \approx 0.6185^{m/n}
  \end{aligned}
  $$

| Filter | Entry | Insert $x$ | Delete $x$ | "yes" for $y$ iff | False negatives |
|---|---|---|---|---|---|
| standard | 1 bit | $T[h_i(x)] \leftarrow 1$ | ❌ | $T[h_i(y)] = 1\ \forall i$ | ❌ |
| counting | 4-bit counter | $T[h_i(x)] \leftarrow T[h_i(x)] + 1$ | $T[h_i(x)] \leftarrow T[h_i(x)] - 1$ | $T[h_i(y)] > 0\ \forall i$ | ✅, after an overflow |

- Each operation costs $O(k)$: $k$ hashes and $k$ entries.
- **Applications** accept cheap false positives, such as an extra request to a peer that lacks the piece.
- **False negatives**, in the slides' applications, come from **a filter sent before the set grew, an overflowed counter decremented to 0, or a filter false positive in set reconciliation**.
- **Fair queue**: bin $i$ counts the queued packets $c(i)$ of the flows $F$ with $i \in h(F)$, and keeps a marking probability $p(i)$.

  $$
  p(i) \leftarrow \begin{cases} \min(1, p(i) + \delta) & \text{an arrival leaves } c(i) > t\\ \max(0, p(i) - \delta) & \text{a departure leaves } c(i) = 0\\ p(i) & \text{otherwise} \end{cases}
  $$

  $$
  \text{est}(F) = \min_{i \in h(F)} c(i) \qquad P(F) = \min_{i \in h(F)} p(i)
  $$

  → only a flow whose bins all have $p(i) > 0$ gets marked

| Question | Method |
|---|---|
| smallest $n$ with $E[\text{colliding pairs}] \ge 1$ | $\frac{n(n-1)}{2m} \ge 1$<br>$m = 365$: $n = 28$ |
| smallest $n$ with $\Pr[\text{collision}] \ge q$ | exact: $\prod_{j=1}^{n-1}(1 - \frac{j}{m}) \le 1 - q$<br>$m = 365$: 23 for $\frac{1}{2}$, 41 for 0.9<br>by hand, sufficient: $n(n-1) \ge 2m\ln\frac{1}{1-q}$ |
| some bin holds $\ge k$ of $n$ balls in $n$ bins | $\le n\binom{n}{k}\frac{1}{n^k} \le n(\frac{e}{k})^k$ |
| share of $H$ with no colliding pair, $h$ uniform on $H$ | $1 - \Pr[X \ge 1] \ge 1 - E[X]$, $X$ the colliding pairs |

## 1. Concentration Bounds

- A ==**concentration bound**== limits the probability that a random variable $X$ lies far from its mean, using little information about $X$:
  - **Markov's inequality**: only $E[X]$, for $X \ge 0$ and $a > 0$
  - ==**Chebyshev's inequality**==: $E[X]$ and $\mathrm{Var}(X) = E[(X - E[X])^2]$, for $a > 0$
  - ==**Hoeffding's inequality**==: $S_n = x_1 + \dots + x_n$, with $x_1, \dots, x_n \in \{0, 1\}$ independent

  $$
  \begin{aligned}
  \Pr[X \ge a] &\le \frac{E[X]}{a} && \text{(Markov)}\\
  \Pr\big[\lvert X - E[X] \rvert \ge a\big] &\le \frac{\mathrm{Var}(X)}{a^2} && \text{(Chebyshev)}\\
  \Pr\big[\lvert S_n - E[S_n] \rvert > a\big] &< 2e^{-a^2/n} && \text{(Hoeffding)}
  \end{aligned}
  $$

- Hoeffding for the sample mean $\frac{S_n}{n}$, with $a = n\alpha$ and $\mu = E[x_i]$ for every $i$:

  $$
  \Pr\Big[\Big\lvert \frac{S_n}{n} - \mu \Big\rvert > \alpha\Big] < 2e^{-\alpha^2 n}
  $$

- Two counting tools, for any events $A_1, \dots, A_r$, independent or not:
  - ==**union bound**==: the chance that some $A_j$ happens is at most the sum of their chances
  - ==**counting with indicators**==: $E[\mathbf 1\{A\}] = 1 \cdot \Pr[A] + 0 \cdot \Pr[\text{not } A] = \Pr[A]$, then linearity

  $$
  \Pr\Big[\bigcup_{j=1}^{r} A_j\Big] \le \sum_{j=1}^{r} \Pr[A_j] \qquad E\Big[\sum_{j=1}^{r} \mathbf 1\{A_j\}\Big] = \sum_{j=1}^{r} \Pr[A_j]
  $$

> [!NOTE]
>
> **Q. Hash table with chaining. $\boldsymbol{T}$ = cost of one lookup, and $\boldsymbol{E[T] = 2}$.** *((a) slide question, (b) pre-lecture)*
>
> | $T$ | 1 | 2 | 3 | 4 | 5 | 6 | 8 | 10 |
> |---|---|---|---|---|---|---|---|---|
> | **A** | 25% | 50% | 25% | 0 | 0 | 0 | 0 | 0 |
> | **B** | 61% | 15% | 9% | 6% | 4% | 2% | 2% | 1% |
>
> **(a) Question: if I only tell you $\boldsymbol{E[T] = 2}$, which distribution do you have?**
>
> **Cannot tell**: both have $E[T] = 2$, but their tails differ.
>
> $$
> \Pr_A[T \ge 4] = 0 \qquad \Pr_B[T \ge 4] = (6 + 4 + 2 + 2 + 1)\% = 15\%
> $$
>
> - all the mean guarantees is Markov, which both obey:
>
>   $$
>   \Pr[T \ge 4] \le \frac{E[T]}{4} = \frac{2}{4} = 50\%
>   $$
>
> **(b) $\boldsymbol{N}$ keys are stored in a chained hash table with $\boldsymbol{N}$ bins, using a random universal $\boldsymbol{h}$. Take a key $\boldsymbol{x}$ in the set and look it up. The lookup walks the chain in $\boldsymbol{x}$'s bin, which contains $\boldsymbol{x}$ itself and, on average, fewer than one other key. So the expected chain length is below 2. Complete the sentence: the probability that this lookup walks a chain of 10 or more keys is no more than** ==$\frac{1}{5}$==.
>
> $$
> \begin{aligned}
> \Pr_h[\text{length} \ge 10] &\le \frac{E_h[\text{length}]}{10} && (\text{Markov, length} \ge 0)\\
> &< \frac{2}{10} = \frac{1}{5} && (E_h[\text{length}] < 2)
> \end{aligned}
> $$

## 2. Balls into Bins

- $n$ balls, each thrown into one of $m$ bins uniformly and independently.
  - it models hashing $n$ keys into $m$ slots when each key's slot is uniform and independent of the others':
    - SUHA: $h$ fixed with $\Pr_k[h(k) = i] = \frac{1}{m}$ for every slot $i$, the keys drawn uniformly and independently from the universe $U$
    - or a fully random $h$, the keys fixed and distinct
- Expected counts, each a sum of indicators:

  $$
  \begin{aligned}
  E[\text{load of bin } i] &= \sum_{j=1}^{n} \Pr[\text{ball } j \text{ in bin } i] = n \cdot \frac{1}{m} = \frac{n}{m}\\
  E[\text{empty bins}] &= \sum_{i=1}^{m} \Pr[\text{bin } i \text{ empty}] = m\Big(1 - \frac{1}{m}\Big)^n && (n \text{ independent misses})\\
  &\approx me^{-n/m} && (1 - x \approx e^{-x})
  \end{aligned}
  $$

- The load $X$ of a bin is $\text{Bino}(n, \frac{1}{m})$, close to $\text{Poisson}(\lambda)$ with $\lambda = \frac{n}{m}$ when $n$ and $m$ are both large:

  $$
  \Pr[X = k] = \binom{n}{k}\Big(\frac{1}{m}\Big)^k\Big(1 - \frac{1}{m}\Big)^{n-k} \approx e^{-\lambda}\frac{\lambda^k}{k!}
  $$

### 2.1 Collisions and the Birthday Paradox

- Balls $i < j$ ==**collide**== when they land in the same bin, which happens with probability $\frac{1}{m}$.
- The number $X$ of colliding pairs, and the probability of none:

  $$
  \begin{aligned}
  E[X] &= \sum_{1 \le i < j \le n} \Pr[i, j \text{ collide}] = \frac{1}{m}\binom{n}{2} && \text{(indicators)}\\
  \Pr[X = 0] &= \prod_{j=1}^{n-1}\Big(1 - \frac{j}{m}\Big) && (\text{ball } j + 1 \text{ avoids } j \text{ used bins})\\
  &\le \exp\Big(-\sum_{j=1}^{n-1}\frac{j}{m}\Big) = e^{-n(n-1)/2m} && (1 - x \le e^{-x})
  \end{aligned}
  $$

- So, with Markov on the right:

  $$
  1 - e^{-n(n-1)/2m} \le \Pr[X \ge 1] \le E[X] = \frac{n(n-1)}{2m}
  $$

  → **collisions become likely once $\boldsymbol{n = \Theta(\sqrt{m})}$**, far below $m$
- e.g. $m = 365$: a shared birthday has probability 0.476 with 22 people and 0.507 with 23, from

  $$
  \Pr[X \ge 1] = 1 - \prod_{j=1}^{n-1}\Big(1 - \frac{j}{365}\Big)
  $$

> [!NOTE]
>
> **Q. Birthday question: if balls are people and bins are days of the year, how many people we need to have average number of "birthday collisions" = 1? (i.e., on the average there is one pair of people having bday on the same day).** *(balls and bins tutorial)*
>
> **$\boldsymbol{n = 28}$**:
>
> $$
> \begin{aligned}
> E[X] &= \frac{1}{365}\binom{n}{2} \ge 1\\
> \iff n(n-1) &\ge 730\\
> \iff n &\ge 28 && (27 \cdot 26 = 702 < 730 \le 756 = 28 \cdot 27)
> \end{aligned}
> $$

> [!NOTE]
>
> **Q. There are $\boldsymbol{m}$ balls and $\boldsymbol{n}$ bins. Each ball is independently thrown into a bin that is chosen uniformly at random.**
>
> **The number of colliding pairs $\boldsymbol{X}$ has $\boldsymbol{E[X] = \binom{m}{2}\frac{1}{n}}$. Note that for $\boldsymbol{m = \sqrt{2n}}$, we have $\boldsymbol{E[X] = 1}$.** *(balls and bins reading)*
>
> **(a) The "average number of collisions" at $\boldsymbol{m = \sqrt{2n}}$ is 1, but how does the probability of this event behave like?**
>
> **About 0.63**, not close to 1:
>
> $$
> \begin{aligned}
> \Pr[\text{at least one collision}] &\approx 1 - e^{-m(m-1)/2n} && (1 - x \approx e^{-x})\\
> &\approx 1 - e^{-1} \approx 0.63 && (m(m - 1) \approx 2n)
> \end{aligned}
> $$
>
> **(b) There are $\boldsymbol{m}$ people in a room. Assume that the birthday of people are distributed uniformly at random over the 365 days in the year. What is the number of people $\boldsymbol{m}$ that ensures that two people share a birthday with probability 0.9?**
>
> **$\boldsymbol{m = 41}$**: a shared birthday has probability 0.891 with 40 people and 0.903 with 41, from
>
> $$
> \Pr[\text{no shared birthday}] = \prod_{j=1}^{m-1}\Big(1 - \frac{j}{365}\Big) \le 0.1
> $$
>
> - by hand, the bound $e^{-m(m-1)/730}$ guarantees 0.9 from $m = 42$:
>
>   $$
>   e^{-m(m-1)/730} \le 0.1 \iff m(m-1) \ge 730\ln 10 \approx 1681 \iff m \ge 42
>   $$

### 2.2 Maximum Load

- ==**whp**== (with high probability) means, for some constant $c \ge 1$:

  $$
  \Pr[\text{event}] \ge 1 - \frac{1}{n^c}
  $$

- The ==**max load**== $L$ is the number of balls in the fullest bin; from here on $n = m$.
- With $\lambda = 1$, the load $X$ of a bin has:

  $$
  \Pr[X = k] \approx \frac{e^{-1}}{k!}
  $$

  - most bins hold at most 2 balls:

    $$
    \Pr[X \le 2] \approx e^{-1}\Big(1 + 1 + \frac{1}{2}\Big) \approx 0.92
    $$

  - the expected number of bins with $k$ balls falls below 1 once $k! > \frac{n}{e}$, so $L$ is about the $k$ with $k! \approx \frac{n}{e}$:

    $$
    E[\text{bins with } k \text{ balls}] = n\Pr[X = k] \approx \frac{ne^{-1}}{k!}
    $$

    $$
    \begin{aligned}
    k! \approx \frac{n}{e} \implies\ & k\ln k \approx \ln n - 1 \approx \ln n && (\text{Stirling: } \ln k! \approx k\ln k)\\
    \implies\ & \ln k \approx \ln\ln n && (\text{take } \ln\text{, drop } \ln\ln k \ll \ln k)\\
    \implies\ & L \approx k \approx \frac{\ln n}{\ln k} \approx \frac{\ln n}{\ln\ln n} && (\text{row 1 over } \ln k\text{, then row 2})
    \end{aligned}
    $$

  - e.g. $n = 10^6$: $9! = 362880 \approx \frac{n}{e} \approx 367879$, so $L \approx 9$
  - whp the max load is within $\pm 1$ of this $k$
- This is no guarantee, since all $n$ balls can land in one bin:

  $$
  \Pr[\text{all in one bin}] = n \cdot \Big(\frac{1}{n}\Big)^n = n^{-(n-1)} > 0
  $$

- **The max load is $\boldsymbol{O(\frac{\ln n}{\ln\ln n})}$ whp**, with $t = \frac{4\ln n}{\ln\ln n}$ and $n$ large:

  $$
  \Pr[L \ge t] < \frac{1}{n^2}
  $$

**Step 1**: one bin:

$$
\begin{aligned}
\Pr[\text{bin } i \text{ has} \ge k] &= \Pr\Big[\bigcup_{B:\ k \text{ balls}} \{\text{all of } B \text{ land in bin } i\}\Big]\\
&\le \sum_{B:\ k \text{ balls}} \Big(\frac{1}{n}\Big)^k = \binom{n}{k}\frac{1}{n^k} && \text{(union bound)}
\end{aligned}
$$

**Step 2**: $k = \lceil t \rceil$, since a bin holds $\ge t$ balls iff it holds $\ge \lceil t \rceil$; by Step 1, $\binom{n}{k} \le (\frac{en}{k})^k$, and $(\frac{e}{x})^x$ decreasing for $x > 1$:

$$
\Pr[\text{bin } i \text{ has} \ge t] \le \binom{n}{k}\frac{1}{n^k} \le \Big(\frac{e}{k}\Big)^k \le \Big(\frac{e}{t}\Big)^t < e^{-3\ln n} = \frac{1}{n^3}
$$

The last step, through the log, with $t = \frac{4\ln n}{\ln\ln n}$:

$$
\begin{aligned}
\ln\Big(\frac{e}{t}\Big)^t &= t(1 - \ln t)\\
&= \frac{4\ln n}{\ln\ln n}(1 - \ln 4 - \ln\ln n + \ln\ln\ln n)\\
&= -4\ln n + 4\ln n \cdot \frac{1 - \ln 4 + \ln\ln\ln n}{\ln\ln n}\\
&< -3\ln n && (\text{large } n\text{: the fraction} \to 0)
\end{aligned}
$$

**Step 3**: the union bound over the $n$ bins:

$$
\Pr\Big[\bigcup_{i=1}^{n}\{\text{bin } i \text{ has} \ge t\}\Big] \le \sum_{i=1}^{n} \Pr[\text{bin } i \text{ has} \ge t] < n \cdot \frac{1}{n^3} = \frac{1}{n^2}
$$

- whp also $L \ge \frac{\ln n}{\ln\ln n}$, so

  $$
  L = \Theta\Big(\frac{\ln n}{\ln\ln n}\Big) \text{ whp}
  $$

> [!NOTE]
>
> **Q. We hash (uniformly) $\boldsymbol{n}$ items in $\boldsymbol{m}$ slots: each ball is thrown into one of $\boldsymbol{m}$ bins, chosen uniformly at random.**
>
> **Questions: Use the internet for help with solutions.** *(Hashing I slide question, balls and bins reading)*
>
> **(a) how many balls I need to through on average so that all bins have at least one ball?**
>
> **$\boldsymbol{mH_m \approx m\ln m}$**, the ==**coupon collector**== problem:
>
> - $X_i$: the throws while $i - 1$ bins are non-empty
> - each throw then hits an empty bin with probability $p_i = \frac{m - i + 1}{m}$, independently, so $X_i$ counts the trials until the first success: $E[X_i] = \frac{1}{p_i}$
>
> $$
> \begin{aligned}
> E\Big[\sum_{i=1}^{m} X_i\Big] &= \sum_{i=1}^{m} \frac{1}{p_i} && \Big(\text{linearity, } E[X_i] = \frac{1}{p_i}\Big)\\
> &= \sum_{i=1}^{m} \frac{m}{m - i + 1} = m\sum_{j=1}^{m} \frac{1}{j} && (j = m - i + 1)\\
> &= mH_m \approx m\ln m && \Big(H_m = \sum_{j=1}^{m} \frac{1}{j} \approx \ln m\Big)
> \end{aligned}
> $$
>
> **(b) How many balls need to be thrown so that every bin has at least r balls?**
>
> **$\boldsymbol{m\ln m + (r - 1)\,m\ln\ln m + O(m)}$**: after $s$ throws, a bin's load $X$ is about $\text{Poisson}(\lambda)$ with $\lambda = \frac{s}{m}$:
>
> $$
> \Pr[X = j] = \binom{s}{j}\Big(\frac{1}{m}\Big)^j\Big(1 - \frac{1}{m}\Big)^{s-j} \approx e^{-\lambda}\frac{\lambda^j}{j!}
> $$
>
> - in $\sum_{j=0}^{r-1} e^{-\lambda}\frac{\lambda^j}{j!}$, term $j$ is $\frac{\lambda}{j} > 1$ times term $j - 1$ ($j < r < \lambda$): the last of the $r$ terms is the largest
> - with $\lambda = \ln m + (r - 1)\ln\ln m + c$, the union bound over the $m$ bins gives
>
> $$
> \begin{aligned}
> \Pr[\text{some bin has} < r] &\le m\Pr[X < r] && \text{(union bound)}\\
> &\approx m\sum_{j=0}^{r-1} e^{-\lambda}\frac{\lambda^j}{j!} && \text{(Poisson)}\\
> &\le r \cdot m\,e^{-\lambda}\frac{\lambda^{r-1}}{(r-1)!} && \text{(the last term is the largest)}\\
> &= \frac{r\,e^{-c}}{(r-1)!}\Big(\frac{\lambda}{\ln m}\Big)^{r-1} && \Big(e^{-\lambda} = \frac{1}{m} \cdot \frac{1}{(\ln m)^{r-1}} \cdot e^{-c}\Big)\\
> &\to \frac{r\,e^{-c}}{(r-1)!} && \Big(\frac{\lambda}{\ln m} \to 1\Big)
> \end{aligned}
> $$
>
> - a large constant $c$ makes this small: $s = m\lambda$ throws suffice
> - with $-c$ in place of $c$, the last term alone leaves many bins short on average:
>
>   $$
>   E[\text{bins with} < r] = m\Pr[X < r] \ge m\,e^{-\lambda}\frac{\lambda^{r-1}}{(r-1)!} \to \frac{e^{c}}{(r-1)!}
>   $$
>
> **(c) suppose I throw $\boldsymbol{n}$ balls in $\boldsymbol{n}$ bins. How many balls I expect to see in the most "busy" bin?**
>
> **About $\boldsymbol{\frac{\ln n}{\ln\ln n}}$**: the typical value is the $k$ with $k! \approx \frac{n}{e}$, and Step 3 bounds the mean, since $L \le n$:
>
> $$
> E[L] \le t + n\Pr[L \ge t] < t + \frac{1}{n} = O\Big(\frac{\ln n}{\ln\ln n}\Big)
> $$

### 2.3 The Power of Two Choices

> [!NOTE]
>
> **Q. Suppose $\boldsymbol{n = m}$: $\boldsymbol{n}$ balls are thrown into $\boldsymbol{n}$ bins, each into a bin chosen uniformly at random.**
>
> **The Proposition says that the most loaded bin is "about" $\boldsymbol{\frac{\ln n}{\ln\ln n}}$. Let's suppose that before inserting a ball, we pick two bins at random and chose the less loaded one.** *(balls and bins tutorial)*
>
> **(a) How is the distribution of the maximum load in this system?**
>
> **$\boldsymbol{\frac{\ln\ln n}{\ln 2} + O(1)}$ whp**, exponentially smaller than $\frac{\ln n}{\ln\ln n}$.
>
> - $\beta_i$: the number of bins with $\ge i$ balls at the end
> - the ==**height**== of a ball: one more than the number of balls already in its bin when it is placed
> - a ball lands at height $i + 1$ only if both its bins hold $\ge i$ balls: probability $\le (\frac{\beta_i}{n})^2$
> - each bin with $\ge i + 1$ balls holds one ball at height $i + 1$; replacing each count by its expected value ($\lesssim$: at most, in this approximation) gives:
>
> $$
> \begin{aligned}
> \frac{\beta_4}{n} &\le \frac{1}{4} && (4\beta_4 \le n)\\
> \frac{\beta_{i+1}}{n} &\lesssim \Big(\frac{\beta_i}{n}\Big)^2 && (\text{height } i + 1 \implies \text{both bins} \ge i)\\
> \implies \frac{\beta_{4+j}}{n} &\lesssim \Big(\frac{1}{4}\Big)^{2^j} = 2^{-2^{j+1}} && (\text{square } j \text{ times})
> \end{aligned}
> $$
>
> - so $\beta_{4+j} \lesssim n \cdot 2^{-2^{j+1}}$: once this is below 1, fewer than one bin is expected to reach $4 + j$ balls (the full proof turns this into whp):
>
> $$
> \begin{aligned}
> n \cdot 2^{-2^{j+1}} < 1 \iff\ & 2^{2^{j+1}} > n \iff j + 1 > \log_2\log_2 n\\
> \implies\ & L \le 3 + \log_2\log_2 n && (j = \lfloor \log_2\log_2 n \rfloor)\\
> \implies\ & L \le \frac{\ln\ln n}{\ln 2} + O(1) && \Big(\log_2 x = \frac{\ln x}{\ln 2}\Big)
> \end{aligned}
> $$
>
> **A small amount of information makes a big difference in load balancing.**
>
> **(b) Hashing: use 2 hash functions instead of one, choose the slot with the smallest number of collisions. Can we do insertions in $\boldsymbol{O(1)}$?**
>
> ✅ if each slot stores the length of its chain:
>
> 1. compute $h_1(k)$ and $h_2(k)$
> 2. compare the two stored lengths
> 3. append $k$ to the shorter chain and add 1 to its length

## 3. Perfect Hashing

### 3.1 A Worst-Case Guarantee

- Three levels of guarantee for the time $T$ of a lookup, $n$ keys in $n$ slots:

| Guarantee | Bound | By |
|---|---|---|
| on average | $E[T] < 2$ | $h$ drawn from a universal family |
| whp | the longest chain $\approx \frac{\ln n}{\ln\ln n}$ | $h$ fully random: the keys land like balls in bins |
| always | $T \le c$, no luck involved | perfect hashing |

- For keys not known in advance, random hashing reaches only the first two levels: a fully random $h$ reaches whp, a universal $h$ only the average.
- For a ==**static**== set of keys, known before the build and never changed, "always" is possible: look at the keys, draw $h$, test it on them, redraw if it fails.

  → **the randomness does not disappear**: it moves from lookup time to build time, and no lookup involves probability
- ==**Perfect hashing**==: a hash table for a static set $S$ whose lookups take $O(1)$ time in the worst case.
  - the keys must end in distinct slots, but a first level may have collisions, as in the two-level scheme
- ==**Set membership problem**==: given a set $S$, answer "$x \in S$?" for any key $x$.
  - perfect hashing answers it exactly for a static $S$: every chain holds at most a fixed number of keys, say one
  - a Bloom filter answers it with a few bits per element, but a "yes" may be wrong

### 3.2 One Level: $n^2$ Slots

- ==**Collision indicator**== of keys $x, y \in S$; with $h$ drawn uniformly from a universal family $H$, two keys collide with probability at most $\frac{1}{m}$:

  $$
  C_{xy} = \mathbf 1\{h(x) = h(y)\} \qquad \Pr_h[C_{xy} = 1] \le \frac{1}{m} \quad (x \ne y)
  $$

- **With $\boldsymbol{m = n^2}$ slots, no two keys collide with probability $\boldsymbol{> \frac{1}{2}}$**:

  $$
  \begin{aligned}
  \Pr_h[\text{some collision}] &= \Pr_h\Big[\bigcup_{x, y \in S,\, x < y}\{C_{xy} = 1\}\Big]\\
  &\le \sum_{x, y \in S,\, x < y} \Pr_h[C_{xy} = 1] && \text{(union bound)}\\
  &\le \binom{n}{2}\frac{1}{n^2} = \frac{n - 1}{2n} < \frac{1}{2} && (h \text{ universal})
  \end{aligned}
  $$

- Redraw until no two keys collide: the draws are independent and each passes with probability $p > \frac{1}{2}$, so the number of trials until the first success averages

  $$
  E[\text{draws}] = \frac{1}{p} < 2
  $$

  → fewer than **2 draws** on average, but the table has $n^2$ slots

> [!NOTE]
>
> **Q. $\boldsymbol{N = 10}$ fixed keys and a hash table with $\boldsymbol{M = 100}$ bins. A random $\boldsymbol{h}$ is chosen from a universal family, which means any two different keys land in the same bin with probability at most $\boldsymbol{\frac{1}{M}}$. Let $\boldsymbol{X}$ be the number of colliding pairs, meaning pairs of keys that land in the same bin. There are 45 pairs of keys in total.** *(pre-lecture)*
>
> **(a) Complete the sentence: on average, the number of colliding pairs, $\boldsymbol{X}$, is no more than** ==0.45==.
>
> $$
> \begin{aligned}
> E[X] &= \sum_{1 \le i < j \le 10} \Pr_h[\text{keys } i, j \text{ collide}] && (\text{linearity, } \tbinom{10}{2} = 45 \text{ pairs})\\
> &\le 45 \cdot \frac{1}{100} = 0.45 && (h \text{ universal})
> \end{aligned}
> $$
>
> **(b) Imagine listing every hash function in the family and counting its colliding pairs $\boldsymbol{X}$. The average of that list is below $\boldsymbol{\frac{1}{2}}$. Could every $\boldsymbol{h}$ on the list have at least one collision?**
>
> ❌: the average of the list would then be at least 1.
>
> - so some $h$ has no collision: an ==**averaging argument**== (the probabilistic method) proves it exists without constructing it
>
> **(c) We know the average of $\boldsymbol{X}$ is below $\boldsymbol{\frac{1}{2}}$, and $\boldsymbol{X}$ can never be negative. Complete the sentence: the fraction of the hash functions $\boldsymbol{h}$ with $\boldsymbol{X}$ at least 1 is less than** ==$\frac{1}{2}$==.
>
> $$
> \begin{aligned}
> \text{fraction with } X \ge 1 &= \Pr_h[X \ge 1] && (h \text{ uniform on the family})\\
> &\le \frac{E[X]}{1} < \frac{1}{2} && (\text{Markov, } X \ge 0)
> \end{aligned}
> $$
>
> **(d) A class has an average exam score of exactly 40 out of 100, and nobody scored below 0. We pick one student uniformly at random. Complete the sentence: the probability that the chosen student scored 80 or more is no more than** ==$\frac{1}{2}$==. **Equivalently, the fraction of the class with a score of 80 or more is no more than** ==$\frac{1}{2}$==.
>
> $$
> \begin{aligned}
> \Pr[\text{score} \ge 80] &\le \frac{40}{80} = \frac{1}{2} && (\text{Markov, score} \ge 0)
> \end{aligned}
> $$

### 3.3 Two Levels: $O(n)$ Slots

- A **tree of hash tables of depth 2**:
  - level 1 hashes the $n$ keys into $n$ buckets with $h$, collisions allowed
  - level 2 gives bucket $i$, holding $n_i$ keys, its own table $T_i$ of $n_i^2$ slots and its own $h_i$, redrawn until its keys do not collide

<img src="assets/lec6.1-two-level.png" alt="Keys x1..xn hashed by h into n buckets; bucket i hashed by h_i into n_i squared slots" style="zoom:30%;" />

The figure's $N$ is $n$, the number of keys.

- **Build**:
  1. draw $h$ until $\sum_{i=1}^{n} n_i^2 \le 4n$: fewer than 2 draws on average, $O(n)$ each
  2. for each bucket $i$, draw $h_i$ until its keys do not collide: fewer than 2 draws on average, $O(n_i^2)$ each
- Build time, on average, and space, always:

  $$
  O\Big(n + \sum_{i=1}^{n} n_i^2\Big) = O(n) \text{ time} \qquad n + \sum_{i=1}^{n} n_i^2 \le 5n \text{ slots}
  $$

- `find(x)`: **2 hashes, 1 comparison**:

  $$
  x \in S \iff n_i \ge 1 \text{ and } T_i[h_i(x)] = x, \qquad i = h(x)
  $$

- **Level 1 passes with probability $\boldsymbol{> \frac{1}{2}}$**: with $m = n$ and $h$ universal,

  $$
  \Pr_h\Big[\sum_{i=1}^{n} n_i^2 \ge 4n\Big] < \frac{1}{2}
  $$

**Step 1**: keys in different buckets do not collide, and the $n_i$ keys of bucket $i$ form $n_i^2$ colliding ordered pairs, $x = y$ included:

$$
\sum_{i=1}^{n} n_i^2 = \sum_{x \in S}\sum_{y \in S} C_{xy}
$$

**Step 2**: expectation, then Markov:

$$
\begin{aligned}
E_h\Big[\sum_{i=1}^{n} n_i^2\Big] &= E_h\Big[\sum_{x \in S}\sum_{y \in S} C_{xy}\Big] && \text{(Step 1)}\\
&= n + \sum_{x \in S}\sum_{y \in S,\, y \ne x} E_h[C_{xy}] && (C_{xx} = 1\text{, linearity})\\
&\le n + \frac{n(n - 1)}{m} = 2n - 1 < 2n && (h \text{ universal, } m = n)\\
\Pr_h\Big[\sum_{i=1}^{n} n_i^2 \ge 4n\Big] &< \frac{2n}{4n} = \frac{1}{2} && \text{(Markov)}
\end{aligned}
$$

- The structure is static: built once, for a given set of keys.

> Not covered: a generalization allows inserting new keys; a collision in the first-level table may force a rehash, still $O(1)$ amortized per operation.

## 4. Bloom Filters

- **Goal**: insertions and membership queries on a set $S$ with a few bits per element, without storing the elements.
- A (standard) ==**Bloom filter**== for $S = \{x_1, \dots, x_n\}$:
  - an array $T$ of $m$ bits, all 0 at the start
  - $k$ independent fully random hash functions $h_1, \dots, h_k$ into $\{1, \dots, m\}$: over their draw, each $h_i(x)$ is equally likely to be any of the $m$ bits, independently for every $i$ and $x$
  - insert $x$:

    $$
    T[h_i(x)] \leftarrow 1 \qquad i = 1, \dots, k
    $$

  - query $y$:

    $$
    \begin{cases} \text{answer “no”, always right} & T[h_i(y)] = 0 \text{ for some } i\\ \text{answer “yes”, possibly wrong} & T[h_i(y)] = 1 \text{ for all } i \end{cases}
    $$

  - a ==**false positive**== is a "yes" for some $y \notin S$; a ==**false negative**== is a "no" for some $y \in S$

> The slide calls this assumption SUHA, but here the $h_i$ are random and the elements fixed, the reverse of SUHA's fixed $h$ and random keys.

<img src="assets/lec6.2-bloom-example.png" alt="12-bit Bloom filter, 3 hash functions: inserts x1, x2, queries y1, y2, y3" style="zoom:30%;" />

With $k = 3$: $y_1$ hits a 0, so "no". $y_2$ finds its 3 bits set, so "yes". The 3 bits of $y_3$ were all set by $x_1$ and $x_2$, though $y_3 \notin S$: a false positive.

- **No false negatives**: every member set all of its own bits.
- **No deletions**: clearing a bit could clear a bit that another member needs, which creates false negatives.
- **Assume $\boldsymbol{kn < m}$**: the $kn$ insert steps set at most $kn$ bits, so with $kn \ge m$ they can cover the whole array, and then every query answers "yes".
- An insert or a query costs $k$ hashes and $k$ bit accesses: **$\boldsymbol{O(k)}$**, independent of $n$.

### 4.1 False Positive Rate

- After $n$ inserts, a given bit is still 0 iff all $kn$ values $h_i(x_j)$ miss it, each with probability $1 - \frac{1}{m}$, independently:

  $$
  p_0 = \Big(1 - \frac{1}{m}\Big)^{kn} \approx e^{-kn/m}
  $$

- The ==**false positive rate**== $f$ is the probability, over the draw of $h_1, \dots, h_k$, that a fixed $y \notin S$ finds all its $k$ bits set; treating these bits as independent,

  $$
  f \approx (1 - p_0)^k \approx (1 - e^{-kn/m})^k
  $$

- A larger $k$ has two opposite effects:
  - a non-member must find more bits set, which lowers $f$
  - the array holds more 1s, which raises $f$
- The best $k$: write $\ln f$ through $p_0$, using $k = \frac{m}{n}\ln\frac{1}{p_0}$ from $p_0 = e^{-kn/m}$:

  $$
  \ln f = k\ln(1 - p_0) = -\frac{m}{n}\ln\frac{1}{p_0}\,\ln\frac{1}{1 - p_0}
  $$

  - set the derivative to 0 and plug in $p_0 = \frac{1}{2}$, so $\frac{kn}{m} = \ln 2$:

    $$
    \begin{aligned}
    \frac{d\ln f}{dk} &= \ln(1 - p_0) + \frac{kn}{m}\cdot\frac{p_0}{1 - p_0} && \Big(\text{product rule, } \frac{dp_0}{dk} = -\frac{n}{m}p_0\Big)\\
    &= \ln\frac{1}{2} + \ln 2 \cdot 1 = 0 && \Big(p_0 = \frac{1}{2}\Big)
    \end{aligned}
    $$

  - this zero is the minimum of $f$, as the slide's plot shows: **half the bits stay 0**

    $$
    \begin{aligned}
    e^{-k_{opt}n/m} = \frac{1}{2} &\iff k_{opt} = \frac{m}{n}\ln 2\\
    f_{opt} = \Big(\frac{1}{2}\Big)^{k_{opt}} &= \Big(\frac{1}{2}\Big)^{\frac{m}{n}\ln 2} = \big(e^{-(\ln 2)^2}\big)^{m/n} \approx 0.6185^{m/n}
    \end{aligned}
    $$

> [!NOTE]
>
> **Q. We have a set $\boldsymbol{S}$ of $\boldsymbol{10^9}$ e-mail addresses, where the typical e-mail address is 20 bytes.**
>
> **Requires 20 Gbytes of memory. Too expensive to store in main memory.**
>
> **We can afford 1 Gbyte of memory, which is approximately $\boldsymbol{10^9}$ bytes or $\boldsymbol{8 \times 10^9}$ bits.** *((a) pre-lecture, (b) slide question)*
>
> **(a) Roughly how many bits of memory can we afford per address?**
>
> ==8==:
>
> $$
> \frac{8 \times 10^9 \text{ bits}}{10^9 \text{ addresses}} = 8 \text{ bits}
> $$
>
> **(b) How can we put $\boldsymbol{S}$ in main memory to query it?**
>
> **Store a Bloom filter of $\boldsymbol{S}$**: we only need to answer membership queries, never to read the addresses back. With $\frac{m}{n} = 8$, the false positive rate for $k$ hash functions is
>
> $$
> f \approx (1 - e^{-k/8})^k
> $$
>
> | $\boldsymbol{k}$ | 1 | 2 | 5 or 6 | 8 |
> |---|---|---|---|---|
> | $\boldsymbol{f}$ | 11.75% | 4.9% | **2.2%**, the best: $k_{opt} = 8\ln 2 \approx 5.5$ | 2.5% |

### 4.2 Counting Bloom Filters

- A ==**counting Bloom filter**== replaces each bit with a small counter:

  $$
  T[h_i(x)] \leftarrow \begin{cases} T[h_i(x)] + 1 & \text{insert } x\\ T[h_i(x)] - 1 & \text{delete } x \end{cases} \qquad i = 1, \dots, k
  $$

  $$
  \text{query } y: \begin{cases} \text{“no”} & T[h_i(y)] = 0 \text{ for some } i\\ \text{“yes”} & T[h_i(y)] > 0 \text{ for all } i \end{cases}
  $$

- 4 bits per counter make overflow rare in practice.
- An overflowed counter stays at its maximum, so later deletions can bring it to 0 while members still map to it: **false negatives**.

## 5. Applications

- To disclose a set (resources, files, network addresses), send its Bloom filter: the bit array and the hash functions.
- It suits applications where false positives cost little and false negatives cost much.

> [!NOTE]
>
> **Q. Distributed caching (of web pages): on a cache miss a proxy server needs to determine if another proxy cache holds the desired Web page. Proxies send periodically Bloom filters that represent the content of their cache, instead of URL lists.**
>
> **Each cache maintains a counting Bloom filter (because of dynamic content), broadcasts periodically a simple Bloom filter to other proxies. Possible false positives and false negatives (why?).** *(slide question)*
>
> - **False positive**, the proxy asked does not have the page:
>   - other pages set all $k$ bits of the requested page
>   - the page was evicted after the last broadcast
> - **False negative**, the proxy has the page but its filter says no:
>   - the page was cached after the last broadcast
>   - an overflowed counter was decremented to 0, clearing a bit of a cached page

- **P2P file location**: a peer's filter of the pieces it holds replaces the list of their full ids.
  - a false positive sends an extra request, so a fallback way to locate the piece elsewhere is needed
- ==**Set reconciliation**== in P2P: peer $b$ sends peer $a$ a filter of its pieces $S_b$, and $a$ sends back every piece of $S_a$ the filter reports absent.
  - a false positive of the filter withholds a piece of $S_a - S_b$: a **false negative** of the reconciliation
- **Routing**: a node's filter of the nodes it reaches, or a packet's filter of its route or of the routers it passed (loop detection).
  - a false positive costs an extra path traversal, or a falsely detected loop
- A ==**flow**== $F$ is a (source, destination) pair; a counting filter maps it to $k$ of its $m$ counters, $h(F) = \{h_1(F), \dots, h_k(F)\}$.
- **Recording heavy flows**, the flows that carry the most bytes: the counters $y_i$ hold byte volumes, and a packet of $x$ bytes from flow $F$ adds $x$ to every $y_i$, $i \in h(F)$.
  - the estimate of $F$'s volume is the smallest counter, never below the truth, since other flows only add to the counters

    $$
    \text{vol}(F) = \min_{i \in h(F)} y_i
    $$

  - ==**conservative update**==: raise no counter above the new estimate:

    $$
    y_i \leftarrow \max\Big(y_i,\ \min_{j \in h(F)} y_j + x\Big) \qquad \forall i \in h(F)
    $$

    → counters 8, 4, 2 and $x = 4$: the new estimate is $2 + 4 = 6$, so 4 and 2 rise to 6, and 8 stays

## 6. Fair Queue Management

- **Setting**: many flows share one router queue.
- **Problem**: when the queue is full and a packet arrives, whose packets do we discard?
  - **goal**: penalize the flows that contribute most to congestion, those that keep many packets queued for a long time
  - **constraint**: with millions of flows and little memory, we keep no state per flow
- **Technique**: mark packets with a probability that grows while their flow keeps the queue loaded, and discard marked packets first.
  - **tool**: a counting Bloom filter that maps each flow $F$ to its $k$ bins $h(F)$
  - $c(i)$ = the number of queued packets whose flows map to bin $i$

> [!NOTE]
>
> **Q. Many flows share one router queue. When the queue is full and a packet arrives, whose packets do we discard? The goal is to penalize the flows that "contribute most to congestion": those that keep many packets in the queue for a long time.**
>
> **We don't want to discard a packet at random. Why?** *(slide question)*
>
> Random discarding gives **every packet the same drop probability**, light flow or heavy, while the goal is a **higher** drop probability for the flows that keep many packets queued:
>
> - a light flow loses the same fraction of its packets as a heavy one
> - a flow that slows down after losses, as TCP does, yields its share to one that ignores them

- A flow's queued packets are estimated by the smallest counter of its bins:

  $$
  \text{est}(F) = \min_{i \in h(F)} c(i)
  $$

> [!NOTE]
>
> **Q. A counting Bloom filter maps each flow $\boldsymbol{F}$ to $\boldsymbol{k}$ of $\boldsymbol{m}$ bins, $\boldsymbol{h(F)}$. Bin $\boldsymbol{i}$ counts $\boldsymbol{c(i)}$, the queued packets of the flows that map to it, and a flow's queued packets are estimated by $\boldsymbol{\text{est}(F) = \min_{i \in h(F)} c(i)}$.**
>
> **Each bin $\boldsymbol{i}$ also keeps a marking probability $\boldsymbol{p(i)}$, used to mark packets. How should $\boldsymbol{p(i)}$ be set over time?** *(slide question)*
>
> $p(i)$ changes only when a packet of a flow $F$ with $i \in h(F)$ arrives or departs, with threshold $t$ and step $\delta$:
>
> $$
> c(i) \leftarrow \begin{cases} c(i) + 1 & \text{arrival}\\ c(i) - 1 & \text{departure} \end{cases}
> $$
>
> $$
> p(i) \leftarrow \begin{cases} \min(1, p(i) + \delta) & \text{an arrival leaves } c(i) > t\\ \max(0, p(i) - \delta) & \text{a departure leaves } c(i) = 0\\ p(i) & \text{otherwise} \end{cases}
> $$

- A bin behaves in one of three regimes:

| Regime | Counter $c$ | Marking probability $p$ | Example |
|---|---|---|---|
| congested | stays above $t$ | keeps rising, up to 1 | a flood that ignores marking |
| normal | stays between 1 and $t$ | stays put | ordinary traffic |
| idle | keeps returning to 0 | decays to 0 | a light flow sending single packets |

- **Marking**: a packet of flow $F$ is marked with probability

  $$
  P(F) = \min_{i \in h(F)} p(i)
  $$

  → **a flow is penalized, $\boldsymbol{P(F) > 0}$, only if all its bins have $\boldsymbol{p(i) > 0}$**, which only arrivals leaving $c(i) > t$ create
- e.g. $m = 6$ bins, $k = 2$, $t = 4$, counters $c(1), \dots, c(6) = 6, 2, 2, 8, 0, 2$: only bins 1 and 4 exceed $t$, with $p(1) = 0.6$, $p(4) = 0.7$, and $p(i) = 0$ in the other bins:

| Flow | Queued | $\boldsymbol{h(F)}$ | $\boldsymbol{\text{est}(F)}$ | $\boldsymbol{P(F)}$ |
|---|---|---|---|---|
| F1 | 6 | $\{1, 4\}$ | $\min(6, 8) = 6$ | $\min(0.6, 0.7) = 0.6$, penalized |
| F2 | 2 | $\{2, 4\}$ | $\min(2, 8) = 2$ | $\min(0, 0.7) = 0$, protected |
| F3 | 2 | $\{3, 6\}$ | $\min(2, 2) = 2$ | $\min(0, 0) = 0$, light |

Bin 4 is shared by F1 and F2 and counts 8, but the min takes F2's other bin, so the collision does no harm.

- **Feedback loop**: marking slows down a heavy flow that reacts to losses, as TCP does, so its bins drain and $p(i)$ comes back down; a flow that ignores marking pushes $p(i)$ up to 1.
- **Errors are cheap**: an innocent flow looks guilty only if all its $k$ bins have $p(i) > 0$, set by other flows' arrivals, and then costs an occasional extra discard.
- Each packet costs $k$ hash operations and $k$ counter accesses, with no state per flow.
