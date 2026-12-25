# Lec 6.0: Amortized Analysis

## Exam Facts

- **Amortized cost** $a(t)$ vs **actual cost** $c(t)$, on every sequence **from the initial state**, $\forall t$:

  $$
  \sum_{t'=1}^{t} c(t') \le \sum_{t'=1}^{t} a(t') \iff \text{bank } B(t) = \sum_{t'=1}^{t} a(t') - \sum_{t'=1}^{t} c(t') \ge 0 \qquad (*)
  $$

  - **$\boldsymbol{O(1)}$ amortized**: $a(t) \le c_a$, a constant for all $n$ → $\sum_{t'=1}^{t} c(t') \le c_a t$
  - prices fail ❌ if one sequence reaches $B(t) < 0$
- **4 methods** prove the same idea, $B(t) \ge 0$, and convert into each other → pick the easiest to write:

| Method | Fits when | Proof |
|---|---|---|
| aggregate | one operation type, $T(n)$ in closed form | $a \ge \frac{T(n)}{n}$ $\forall n$<br>$T(n)$ = worst total of $n$ operations of type $op$ |
| accounting | sparse expensive steps<br>a fixed price asked: "pay $c_a$, accumulate funds" | price = normal cost + coin $x$, $x$ → bank<br>bank at each expensive step $\ge$ its extra cost → solve for $x$ |
| charging | expensive steps, each caused by known past operations | charge cost $C$ to the $\ge k$ past operations causing it<br>each charged at most once: $\le \frac{C}{k}$ extra, in any history, the same bound for all $n$ |
| potential | the future cost is a count on the state<br>each operation changes it predictably | $\Phi$ = that count $\times$ unit cost<br>$c + \Delta\Phi \le c_a$ for every operation, from every state |

- A question naming a method gets **that method's proof**: accounting tracks the bank, charging tracks the charges and shows each operation is charged at most once.
- **Potential**: $B(t) = \Phi(DS(t)) - \Phi(DS(0))$, so (*) needs **$\boldsymbol{\Phi(DS(t)) \ge \Phi(DS(0))}$** $\forall t$, usually via $\Phi \ge 0 = \Phi(DS(0))$:

  $$
  \begin{aligned}
  a(t) &= c(t) + \Phi(DS(t)) - \Phi(DS(t - 1))\\
  \sum_{t=1}^{T} a(t) &= \sum_{t=1}^{T} c(t) + \Phi(DS(T)) - \Phi(DS(0)) \ge \sum_{t=1}^{T} c(t)
  \end{aligned}
  $$

  - accounting fixes the prices, and the bank follows; potential fixes $\Phi$ on the state, and $a = c + \Delta\Phi$ follows

| Problem | Method | $\boldsymbol{a}$ |
|---|---|---|
| table doubling | aggregate: $T(n) = c_0 n + c\,(2 + 4 + \dots + 2^{i+1}) < (c_0 + 4c)\,n$, $2^i \le n < 2^{i+1}$<br>accounting: bank $\ge \frac{n}{2}x$ at a doubling, $\frac{n}{2}x \ge 2cn$ → $x = 4c$<br>charging: $2cn$ charged to the $\ge \frac{n}{2}$ inserts since the last doubling<br>at most once each: $\le 4c$ | insert **$\boldsymbol{c_0 + 4c}$** |
| + halving at $n = \frac{m}{4}$ | charging: $\frac{cm}{2}$ (builds $\frac{m}{2}$ slots) charged to the $\ge \frac{m}{4}$ deletes since the last resize<br>at most once each: $\le 2c$ | delete **$\boldsymbol{c_0 + 2c}$**, insert still **$\boldsymbol{c_0 + 4c}$** |
| 2-3 tree, slide 7 | count: $t$ creations, $i$ inserts, $d \le i$ deletes | creation **$\boldsymbol{c_1}$**, insert **$\boldsymbol{2c_2 \log n^*}$**, delete **$\boldsymbol{0}$** |
| 2-3 tree insert, delete | charging: a delete from size $n$ charges<br>the latest insert that made the size $n$ | insert **$\boldsymbol{2c_2 \log n}$**, delete **$\boldsymbol{0}$** |
| stack, 5 memory slots | potential: $\Phi$ = # items | push **2**, empty **0** |
| binary counter | potential: $\Phi$ = # 1 bits | increment **2**<br>$n$ increments: $\le 2n$ flips |
| counter with reset | potential: $\Phi = \#\text{1 bits} + \text{top} + 1$ | increment **3**, reset **$\boldsymbol{\le 0}$** |
| 2-3 tree insert, splits | potential: $\Phi$ = # full nodes | **$\boldsymbol{\le 1}$** split<br>$n$ inserts from an empty tree: $\le n - 1$ splits |
| queue from 2 stacks | potential: $\Phi = 2\lvert S_1 \rvert$ | enqueue **3**, dequeue **1** |
| days, $c(i) = \begin{cases} i & i = 2^j\\ 1 & \text{otherwise}\end{cases}$ | aggregate: $T(n) < 3n$ | **3** per day |

## 1. Amortized Cost

- Worst case per operation $\times$ # operations: **too pessimistic** when costly operations are balanced by cheap ones.
- **No probability**: a worst-case bound on the average over every sequence, unlike an expected cost.
- ==**Actual cost**== $c(t)$: the cost of the operation performed at time $t$; it can depend on the state, e.g., on $n$ = # elements stored at time $t$.
- ==**Amortized cost**== $a(t)$: what we pay for the operation at time $t$ instead of $c(t)$; unspent money → ==**bank**==:

  $$
  B(t) = \sum_{t'=1}^{t} a(t') - \sum_{t'=1}^{t} c(t')
  $$

  - usually one fixed price per operation type; the potential method's $a(t) = c(t) + \Delta\Phi$ varies, only its bound is fixed
  - $a(t) > c(t)$: the operation stores credit in the bank
  - $a(t) < c(t)$: it uses credit, the bank pays the difference
- Requirement (*), on every sequence **from the initial state**:

  $$
  B(t) \ge 0 \quad \forall t \qquad (*)
  $$

- ==**Amortized bound**==: one price per operation type satisfying (*), any mix of types.
  - many price vectors work, each needing a proof
- ==**$\boldsymbol{O(1)}$ amortized**==: $a(t) \le c_a$ $\forall t$, $c_a$ a constant, the same for every sequence and every $n$; by (*):

  $$
  \sum_{t'=1}^{t} c(t') \le \sum_{t'=1}^{t} a(t') \le c_a t
  $$

## 2. Costs That Depend on the History

### 2.1 Table Doubling

- $n$ elements, $m$ slots, **double $\boldsymbol{m}$ when an insert makes $\boldsymbol{n = m}$**
- constants: $c_0$ = a normal insert, $c$ = per slot of a newly built table (a number, not the function $c(t)$):

  $$
  c(\text{insert}) = \begin{cases} c_0 & \text{no doubling}\\ c_0 + 2cn & \text{builds the table of } 2n \text{ slots} \end{cases}
  $$

- `delete`: $O(1)$, taken as $c_0$ like a normal insert (the slides price only inserts); no halving before HW5(a)

### 2.2 2-3 Trees

- ==**2-3 tree**==: search tree, every internal node has **1 key, 2 children** or **2 keys, 3 children**, every leaf has 1 or 2 keys, all leaves on one level.
  - 2 keys: ==**full**== = a ==**3-node**==, leaves included
  - balanced: an insert or delete walks one root-to-leaf path, time **$\boldsymbol{\le c_2 \log n}$**, $c_2$ a constant
- `insert(x)`: add $x$ to the leaf where its search ends.
  - 3 keys → ==**split**==: the middle key moves up to the parent, the other 2 become 1-key nodes
  - a split can overflow the parent → repeated upward
  - a root split adds a level
- **Split cost** = # splits per insert: $0$ to $O(\log n)$.

<img src="assets/lec6.0-23-tree-inserts.png" alt="2-3 tree inserts: 4 costs 0 splits, 10 splits [6 9 10] once, 1 splits [1 2 4] and then the root [2 5 9], 2 splits" style="zoom:30%;" />

> [!NOTE]
>
> **Q. For any sequence of 2-3 tree operations, we can say that 2-3 trees achieve:**
>
> - **$\boldsymbol{O(1)}$ amortized cost per empty tree creation**
> - **$\boldsymbol{O(\log n^*)}$ amortized cost per insert, $\boldsymbol{n^*}$ = max # of keys at any time**
> - **$\boldsymbol{\emptyset}$ amortized cost per delete**
>
> **Why is this correct? Assume any sequence with $\boldsymbol{t}$ creations, $\boldsymbol{i}$ insertions, $\boldsymbol{d}$ deletions, $\boldsymbol{d \le i}$. Then, actual cost is $\boldsymbol{\le tc_1 + (i + d)c_2 \log n^* \le tc_1 + i\,2c_2 \log n^* + d\,\emptyset}$.**
>
> **You agree that we always have this inequality for the appropriate constants $\boldsymbol{c_1, c_2}$?** *(slide question)*
>
> ✅, with $\emptyset = 0$:
>
> - here $t$ counts creations, each $\le c_1$; an insert or delete walks one path, $\le c_2 \log n^*$
>
> $$
> \begin{aligned}
> \text{actual} &\le tc_1 + (i + d)\,c_2 \log n^* && (\text{creations, one path each})\\
> &\le tc_1 + i\,2c_2 \log n^* && (d \le i)\\
> &= \text{total amortized} && (a_{tr} = c_1,\ a_{in} = 2c_2 \log n^*,\ a_d = 0)
> \end{aligned}
> $$
>
> - every prefix is such a sequence → (*)

## 3. Four Methods

- One idea, prove $B(t) \ge 0$, written 4 ways that convert into each other → pick the easiest to write.

### 3.1 Aggregate

- ==**Aggregate**==: price one type $op$ by its worst average, $a \ge \frac{T(n)}{n}$ $\forall n$.
- $T(n)$ = worst total actual cost of $n$ operations of type $op$, from the initial state, other types interleaved:

  $$
  a \ge \frac{T(n)}{n} \quad \forall n \iff \text{the first } t \text{ operations of type } op \text{ cost} \le at \quad \forall t
  $$

- CLRS 17.1: one $T(n)$ over all types, the same $\frac{T(n)}{n}$ for every operation
- Table doubling from 1 slot, $n$ inserts, $2^i \le n < 2^{i+1}$, no deletes (they only delay doublings, so this is the worst case):
  - doublings at sizes $1, 2, \dots, 2^i$; the one at size $2^j$ builds $2^{j+1}$ slots for $c \cdot 2^{j+1}$

  $$
  \begin{aligned}
  T(n) &= c_0 n + c\,(2 + 4 + \dots + 2^{i+1}) && (c_0 \text{ per insert, plus the doublings})\\
  &= c_0 n + c\,(2^{i+2} - 2) && (\text{geometric sum})\\
  &< c_0 n + 4c \cdot 2^i && (\text{drop } -2c,\ 2^{i+2} = 4 \cdot 2^i)\\
  &\le (c_0 + 4c)\,n && (2^i \le n)
  \end{aligned}
  $$

  → $\frac{T(n)}{n} < c_0 + 4c$ $\forall n$: insert **$\boldsymbol{c_0 + 4c}$**

### 3.2 Accounting

- ==**Accounting**==: fix a price per operation type in advance; the bank pays whenever an operation's price is below its actual cost.
  - slide 11's recipe: price = normal cost + a coin $x = \Theta(1)$
  - normal operation: $x$ → bank
  - expensive operation: its extra cost is paid from the bank
- **Compute $\boldsymbol{x}$**: the bank at each expensive step $\ge$ its extra cost → $B(t) \ge 0$ on any history.

> The deck names the coin $c$; here $x$, as $c$ is the per-slot cost.

> [!NOTE]
>
> **Q. $\boldsymbol{n}$ elements in a table of $\boldsymbol{m}$ slots. Approach: as $\boldsymbol{n}$ grows, double $\boldsymbol{m}$ when insertion occurs causing $\boldsymbol{n = m}$.**
>
> - **Cost of normal insertion: $\boldsymbol{c_0}$.**
> - **Cost of insertion when it needs to build table of size $\boldsymbol{2n}$: $\boldsymbol{c_0 + 2n\,c}$.**
>
> **Do we have $\boldsymbol{O(1)}$ amortized cost? I.e., can I pay some fixed $\boldsymbol{\$c_a}$ per insertion and accumulate enough funds to cover the table doubling cost when it occurs?** *(slide question)*
>
> ✅ by accounting, coin $x$ per insert, doublings paid from the bank $B$:
>
> - between doublings, $B$ only grows: inserts add $x$, deletes pay their own $c_0$
> - a later doubling at $n = m$: the table of $n$ slots was built half full, with $\frac{n}{2}$ elements:
>
> $$
> \begin{aligned}
> \tfrac{n}{2} \to n \text{ elements} \implies\ & \ge \tfrac{n}{2} \text{ inserts since then} && (\text{more with deletes})\\
> \implies\ & B \ge \tfrac{n}{2}\,x \text{ at this doubling} && (B \ge 0 \text{ after the last one})\\
> B \ge 2cn \impliedby\ & \tfrac{n}{2}\,x \ge 2cn \iff x \ge 4c
> \end{aligned}
> $$
>
> - 1st doubling, from 1 empty slot: $B = x = 4c \ge 2c$
>
> → **$\boldsymbol{c_a = c_0 + 4c}$**: by induction, $B \ge 0$ after every doubling, so $B(t) \ge 0$ on any history.

### 3.3 Charging

- ==**Charging**==: an operation charges cost to the past operations responsible for it, never future ones:

  $$
  a = c - \text{charges to past ops} + \text{charges by future ops}
  $$

  → (*) on every prefix: a charge made inside it lands inside it (the total is unchanged), a charge from a later operation only adds:

  $$
  \sum_{t'=1}^{t} a(t') = \sum_{t'=1}^{t} c(t') + \text{charges by operations after } t \ge \sum_{t'=1}^{t} c(t')
  $$

- Prove: in any history, the charge any operation receives is bounded, the same bound for all $n$: $\le 4c$ per insert in table doubling, $\le c_2 \log n$ per insert in 2-3 trees (HW5(b)).
- Table doubling: a doubling at $n$ elements costs $2cn$, charged to the $\ge \frac{n}{2}$ inserts since the previous one ($\frac{n}{2} \to n$ elements), each at most once:

  $$
  \text{charge per insert} \le \frac{2cn}{\frac{n}{2}} = 4c
  $$

> [!NOTE]
>
> **Q. Amortized analysis.** *(HW5, 2024 HW5)*
>
> **(a) For the case table doubling and halving, using the charging method (i.e., define the amortized cost by assigning appropriate additional cost to past operations) prove that the amortized cost both of insertions and deletions is $\boldsymbol{O(1)}$. Table doubling occurs when the number of stored elements $\boldsymbol{n}$ becomes $\boldsymbol{n = m}$, in which case $\boldsymbol{m \to 2n}$ with cost $\boldsymbol{\Theta(m)}$. Table halving occurs when the table becomes $\boldsymbol{\frac{1}{4}}$ full, i.e., $\boldsymbol{n = \frac{m}{4}}$, in which case $\boldsymbol{m \to 2n}$, incurring cost $\boldsymbol{\Theta(m)}$. Hint: the case of insertions is proved in the slides. Use the same idea to prove the case of deletions.**
>
> - **after every resize the table is half full**: a doubling at $n = m$ builds $2m$ slots, a halving at $n = \frac{m}{4}$ builds $\frac{m}{2}$ slots
> - let $m$ = the size the last resize built, so $n = \frac{m}{2}$ right after it:
>   - the next doubling (at $n = m$) needs $\ge \frac{m}{2}$ inserts since then
>   - the next halving (at $n = \frac{m}{4}$) needs $\ge \frac{m}{4}$ deletes since then
> - start, an empty 1-slot table: the 1st doubling (at $n = 1$) costs $2c$, charged to its 1 insert
> - **charge** each resize to those operations, each charged at most once (by the next resize), with a resize costing $c$ per new slot:
>
> $$
> \text{doubling: } \frac{2cm}{\frac{m}{2}} = 4c \qquad \text{halving: } \frac{\frac{cm}{2}}{\frac{m}{4}} = 2c
> $$
>
> - → insert **$\boldsymbol{\le c_0 + 4c}$**, delete **$\boldsymbol{\le c_0 + 2c}$**: both $O(1)$ amortized
>
> **(b) For the case of $\boldsymbol{2-3}$ trees use the charging method to prove that we can use amortized costs of $\boldsymbol{O(\log(n))}$ for insertion and $\boldsymbol{\emptyset}$ for deletions, where $\boldsymbol{n}$ is the size of the set of keys in the tree at the time of the insertion.**
>
> - an insert from $n - 1$ to $n$ keys, or a delete from $n$ to $n - 1$: one root-to-leaf path in a tree of $\le n$ keys, $\le c_2 \log n$
> - **rule**: a delete from size $n$ to $n - 1$ charges **the latest insert from $\boldsymbol{n - 1}$ to $\boldsymbol{n}$**
> - **each insert is charged at most once**: after a delete from $n$ charges it, the size is $n - 1$; a later delete from $n$ needs a newer insert from $n - 1$ to $n$, which is then the latest
> - an insert from $n - 1$ to $n$ is charged by at most one delete, from the **same size $\boldsymbol{n}$**; a delete charges its whole cost:
>
> $$
> \begin{aligned}
> a_{\text{insert}} &\le c_2 \log n + c_2 \log n = 2c_2 \log n && (\text{own path} + \text{one delete})\\
> a_{\text{delete}} &= c(t) - c(t) = 0 && (\text{whole cost charged})
> \end{aligned}
> $$
>
> - → insert **$\boldsymbol{O(\log n)}$**, delete **$\boldsymbol{\emptyset}$**
>
> ❌ charging the same key's insert: insert $x$ at size 1, $N - 1$ more keys, delete $x$ → $\Theta(\log N)$ on an insert priced for size 1, a constant
>
> ❌ 2024 student solution, charging the latest insert of all: $N$ inserts, $N$ deletes → it is charged $N$ times

### 3.4 Potential

- ==**Potential**== $\Phi(DS) \ge 0$: the bank written as a function of the data structure's configuration $DS$; $DS(t)$ = the configuration after operation $t$, $DS(0)$ = the initial one.
- Amortized cost = actual cost + $\Delta\Phi$:

  $$
  a(t) = c(t) + \underbrace{\Phi(DS(t)) - \Phi(DS(t-1))}_{\Delta\Phi}
  $$

  - $\Delta\Phi > 0$: pay more than $c(t)$, the bank grows
  - $\Delta\Phi < 0$: pay less than $c(t)$, the bank pays
- **Telescoping**:

  $$
  \begin{aligned}
  \sum_{t=1}^{T} a(t) &= \sum_{t=1}^{T} c(t) + \Phi(DS(T)) - \Phi(DS(0))\\
  &\ge \sum_{t=1}^{T} c(t) && (\Phi(DS(T)) \ge \Phi(DS(0)))
  \end{aligned}
  $$

- (*) holds iff $\Phi$ never ends below its start: $\Phi(DS(T)) \ge \Phi(DS(0))$ $\forall T$
  - usual check: $\Phi \ge 0$ and $\Phi(DS(0)) = 0$, then $B(T) = \Phi(DS(T))$
- **$\boldsymbol{a(t) = O(1)}$** $\impliedby$ $c(t) + \Delta\Phi \le c_a$ $\forall t$: every operation type, from every state.
- $\Phi$ is read off the state, "part of the solution": the count of what makes future operations expensive.
  - fits a regular pattern: every operation changes the count predictably
  - accounting fixes the prices, and the bank follows; potential fixes $\Phi$ on the state, and $a = c + \Delta\Phi$ follows

## 4. Potential Examples

### 4.1 Stack and 5 Memory Slots

- Stack, starting empty: `push` adds 1 item, $c = 1$; `empty` removes all $s$ items, $c = s$.
- 5 memory slots = the stack with capacity 5: an insert into 5 full slots empties all 5 first, $c = 5 + 1 = 6$.
- $\Phi$ = # items $\ge 0$, $0$ at the start (empty):

| Operation | $\boldsymbol{c}$ | $\boldsymbol{\Delta\Phi}$ | $\boldsymbol{a}$ |
|---|---|---|---|
| `push`, insert into a free slot | $1$ | $+1$ | $2$ |
| `empty` on $s$ items | $s$ | $-s$ | $0$ |
| insert into 5 full slots | $5 + 1$ | $-5 + 1$ | $2$ |

<img src="assets/lec6.0-five-slots.png" alt="5 slots over 11 inserts: Phi rises by 1 per insert and falls by 4 at inserts 6 and 11, where c = 6 and a = 2" style="zoom:30%;" />

- the figure's "charge" = the amortized cost $a(t)$, not a charging-method charge

> [!NOTE]
>
> **Q. Consider a stack that starts empty and supports two operations. Push puts one item on top, at cost 1. Empty removes all the items from the stack, and costs the number of items it removes (so it costs 0 on an empty stack). We perform a sequence of $\boldsymbol{n}$ operations.** *(pre-lecture)*
>
> **(a) A single empty can cost nearly $\boldsymbol{n}$. So if we just multiply the worst cost of one operation by the number of operations, complete the sentence: the total cost of $\boldsymbol{n}$ operations is** ==$O(n^2)$==.
>
> $$
> \underbrace{n}_{\text{operations}} \cdot \underbrace{n}_{\text{worst cost of one}} = O(n^2)
> $$
>
> **(b) Look at an actual run, starting from an empty stack: push 8 times, then empty, then push 2 more times, then empty again. What is the total actual cost of these 12 operations?**
>
> $$
> \underbrace{8}_{\text{8 pushes}} + \underbrace{8}_{\text{empty}} + \underbrace{2}_{\text{2 pushes}} + \underbrace{2}_{\text{empty}} = 20
> $$
>
> **(c) In every sequence of operations on this stack, each item is pushed exactly once. An empty can remove an item, but an item can only be removed once. Complete the sentence: in any sequence, the total cost is no more than** ==2== **times the number of pushes.**
>
> Each item costs 1 to push and at most 1 to remove.
>
> **The goal: give each type of operation a fixed price, one number for push and one for empty, decided in advance. Whenever we perform an operation, we pay its price instead of its actual cost. For every possible sequence of operations, the total of the prices we pay must be at least the total actual cost.**
>
> **(d) Every operation pays its price. If the price is more than the actual cost, the extra coins go into a bank. If the price is less than the actual cost, the operation takes the difference from the bank. Give empty a price of 0, so it must be paid entirely from the bank, and let push pay more than its own cost. What is the smallest price for push such that the prices cover the actual cost in every possible sequence?**
>
> **2**: one coin pays the push, and one stays in the bank for the item's removal → $B$ = # items on the stack $\ge 0$ in every sequence.
>
> A price $p < 2$ fails on $k$ pushes and one empty:
>
> $$
> \underbrace{kp}_{\text{prices}} < \underbrace{k + k}_{\text{actual cost}} = 2k
> $$

### 4.2 Binary Counter

- `increment`: the $r$ trailing 1s → 0, one 0 → 1: **$\boldsymbol{c = 1 + r}$** flips, up to $\Theta(\log n)$ after $n$ increments from 0 (value $n$ has $\lfloor \log_2 n \rfloor + 1$ bits).

  ```text
  000110101111      # trailing 1 bits = 4
  000110110000      incr. cost = 4 + 1
  ```

- $\Phi$ = # 1 bits:

| Operation | $\boldsymbol{c}$ | $\boldsymbol{\Delta\Phi}$ | $\boldsymbol{a}$ |
|---|---|---|---|
| `increment` | $1 + r$ | $1 - r$ | $2$ |

- **$\boldsymbol{\Phi(DS(0)) = 0}$**: start from all zeros.
  - from $2^k - 1$ (all 1s), $k \ge 2$: the 1st increment alone flips $k + 1 > 2$ bits → (*) fails
- $n$ increments, by telescoping:

  $$
  \sum_{t=1}^{n} c(t) = \sum_{t=1}^{n} a(t) - \Phi(DS(n)) + \Phi(DS(0)) = 2n - \#\text{1 bits} \le 2n
  $$

> With time as the cost, $c(t) \le c_f(1 + r)$, $c_f$ per flip: scale the potential to $\Phi = c_f \cdot \#\text{1 bits}$, still $\ge 0 = \Phi(DS(0))$, so that its drop pays for the $r$ flips:
>
> $$
> a = c + \Delta\Phi \le c_f(1 + r) + c_f(1 - r) = 2c_f = O(1)
> $$

> [!NOTE]
>
> **Q. A binary counter of unspecified length supports two operations: increment (which increases its value by one) and reset (which sets its value back to zero). Show that, starting from an initially zero counter, any sequence of $\boldsymbol{n}$ increment and reset operations takes time $\boldsymbol{O(n)}$; that is, the amortized time per operation is $\boldsymbol{O(1)}$.** *(DPV 5.24)*
>
> - keep `top`, the index of the highest 1 bit: an increment whose carry passes it raises it by 1, in $O(1)$
> - `reset` clears bits $0, \dots, \text{top}$: $c = \text{top} + 1$
> - $\Phi = \#\text{1 bits} + \text{top} + 1 \ge 0$, $0$ for the zero counter ($\text{top} = -1$)
> - why both: carries flip 1 bits back (# 1 bits), `reset` clears bits $0, \dots, \text{top}$ even when few are 1 ($100\dots0$)
>
> | Operation | $\boldsymbol{c}$ | $\boldsymbol{\Delta\Phi}$ | $\boldsymbol{a}$ |
> |---|---|---|---|
> | `increment` | $1 + r$ | $\le (1 - r) + 1$ | $\le 3$ |
> | `reset` | $\text{top} + 1$ | $-(\#\text{1 bits} + \text{top} + 1)$ | $\le 0$ |
>
> $$
> \begin{aligned}
> \sum_{t=1}^{n} c(t) &\le \sum_{t=1}^{n} a(t) && (\Phi \ge 0 = \Phi(\text{zero counter}))\\
> &\le 3n = O(n) && (a \le 3)
> \end{aligned}
> $$

### 4.3 2-3 Tree Splits

> [!NOTE]
>
> **Q. 2-3 trees: cost = # of splits per insertion (worse case is $\boldsymbol{O(\log n)}$). After $\boldsymbol{n}$ insertions, how many splits?** *(slide question)*
>
> **$\boldsymbol{\le n - 1}$** from an empty tree:
>
> - splits come from **full nodes** → $\Phi$ = # full nodes $\ge 0$, $0$ for the empty tree
> - a split breaks 1 full node into two 1-key nodes: $-1$
> - $\le 1$ node becomes full, the one that takes the last key (inserted or moved up) without splitting: $+1$
>
> | Operation | $\boldsymbol{c}$ | $\boldsymbol{\Delta\Phi}$ | $\boldsymbol{a}$ |
> |---|---|---|---|
> | insert with $s$ splits | $s$ | $\le 1 - s$ | $\le 1$ |
>
> $$
> \begin{aligned}
> \sum_{t=1}^{n} c(t) &\le \sum_{t=1}^{n} a(t) && (\Phi \ge 0 = \Phi(\text{empty tree}))\\
> &\le 0 + (n - 1) \cdot 1 = n - 1 && (\text{1st insert: a 1-key root, } a = 0)
> \end{aligned}
> $$

### 4.4 Queue from Two Stacks (potential), Days (aggregate)

> [!NOTE]
>
> **Q. Amortized Analysis.** *(DDA6050 A3)*
>
> **(a) Assuming we possess two stacks capable of performing push and pop operations at a constant $\boldsymbol{O(1)}$ cost per operation, construct a queue with enqueue and dequeue operations in such a way that the amortized time for each queue operation remains within $\boldsymbol{O(1)}$. Also prove that the implemented queue indeed has the $\boldsymbol{O(1)}$ amortized time per operation. (10 marks)**
>
> - `enqueue(x)`: push $x$ on $S_1$
> - `dequeue()`: pop $S_2$, first moving all of $S_1$ onto $S_2$ when $S_2 = \emptyset$
>   - the move reverses $S_1$ → $S_2$ pops the oldest first
>   - $S_2$ is refilled only when empty → its items are older than all of $S_1$: FIFO
> - $\Phi = 2\lvert S_1 \rvert \ge 0$, $0$ for the empty queue: each item in $S_1$ owes a pop + a push
>
> | Operation | $\boldsymbol{c}$ | $\boldsymbol{\Delta\Phi}$ | $\boldsymbol{a}$ |
> |---|---|---|---|
> | `enqueue(x)` | $1$ | $+2$ | $3$ |
> | `dequeue()`, $S_2 \ne \emptyset$ | $1$ | $0$ | $1$ |
> | `dequeue()`, $S_2 = \emptyset$ | $2\lvert S_1 \rvert + 1$ | $-2\lvert S_1 \rvert$ | $1$ |
>
> $q$ operations from the empty queue:
>
> $$
> \begin{aligned}
> \sum_{t=1}^{q} c(t) &\le \sum_{t=1}^{q} a(t) && (\Phi \ge 0 = \Phi(\text{empty queue}))\\
> &\le 3q && (a \le 3)
> \end{aligned}
> $$
>
> → **$\boldsymbol{O(1)}$ amortized**
>
> **(b) Suppose that we run a program over a sequence of $\boldsymbol{n}$ days. On the $\boldsymbol{i}$-th day, if $\boldsymbol{\log_2(i)}$ is an integer, then this program costs $\boldsymbol{i}$ units of computation resources to examine the outputs obtained so far. Otherwise, it only costs 1 unit of computation resource this day. Compute the amortized computation cost per day. (10 marks)**
>
> **3 units per day** (aggregate), $k = \lfloor \log_2 n \rfloor$, $2^k \le n$:
>
> $$
> \begin{aligned}
> T(n) &= \underbrace{(1 + 2 + \dots + 2^k)}_{\text{days } 2^0, \dots, 2^k} + \underbrace{(n - k - 1)}_{\text{other days}}\\
> &= 2^{k+1} + n - k - 2 && (\text{geometric sum})\\
> &< 3n && (2^{k+1} \le 2n)
> \end{aligned}
> $$
>
> - $\frac{T(n)}{n} < 3$ for all $n$, and no smaller price works: at $n = 2^k$,
>
> $$
> \frac{T(2^k)}{2^k} = \frac{3 \cdot 2^k - k - 2}{2^k} = 3 - \frac{k + 2}{2^k} \to 3
> $$
