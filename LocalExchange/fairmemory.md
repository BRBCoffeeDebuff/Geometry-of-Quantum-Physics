# 74Z · What a fair stream costs in memory

[Index](README.md) · [Prior work and test design](fairmemory-protocol.md) · [Program](fairmemory.py) · [Data](fairmemory-data.csv) · [Growing count](fairmemory-count.csv) · [Startup](fairmemory-start.csv) · [Controls](fairmemory-controls.csv) · [Trials](fairmemory-trials.csv) · [Replay](README.md#replay)

**A device can keep making useful guesses without giving its secret away in the sequence of answers.** Give it one hidden yes or no on each turn of [the fresh marker](newturn.md). Every guess must look like a fair coin, even after reading all earlier guesses. In steady operation a four-state device can guess a balanced hidden input with **87.5% accuracy**. Sixteen states suffice for 96.875%. No smaller number of states can do as well in the class below.

The premise that matters is a **fixed** but unknown chance of a switch. A device that has settled into the right distribution at one setting can reveal a sudden setting change. This is a problem for its interpretation as a universal local detector.

![Error against hidden input probability and preparation time for a finite register.](fairmemory.png)

These percentages score agreement with the current bit, which is already present inside the emulator when it answers. They are not forecasts of the next event. A standard quantum device emitting independent random bits is indistinguishable to anyone who sees only these reports.

## A growing counter can answer immediately

Write $Y_t$ for the input, independent Bernoulli with parameter $p$ at fixed remote angle. Let $j$ be the number of ones through turn $t$, including the current one. Give the current bit a random rank among its ties, with ones first. Report one if the resulting fractional position is in the first half. Equivalently pick a uniform point in $[0,j]$ for a one or $[j,t]$ for a zero, then compare it with $t/2$.

This is a [known sequential randomized rank](fairmemory-protocol.md). Conditional on $j$, the current bit is one with probability $j/t$. The two intervals thus give one uniform point in $[0,t]$. Earlier answers remain independent fair bits given the preceding count, by induction from the empty history. This proves the claim jointly for all times and attains the fixed-count lower bound $E|j/t-1/2|$ on error from [74Y](newturn.md#best-use-of-several-windows) with rate $1/2$. It requires a growing count and the turn index. A repeated sequence of identical inputs gives fair answers but no advantage.

## Exact cost for finite memory

Now allow $S$ internal states in steady operation. A fixed randomized transition emits a guess and updates the state from its previous value and the current independent bit. No external clock, access to old outputs or side information about $p$. The internal chain is irreducible for $0<p<1$ and runs in its stationary distribution. Require even just a **fair one-turn marginal** for every $p$ in some open interval. Write $r=p/(1-p)$ and $Z_S=\sum_{j=0}^{S-1}r^j$. The sharp steady error floor is
$$
 e_S(p)=\frac{1+r^S}{2(1+r)Z_S}.
$$
At $p=1/2$ this is $1/(2S)$. As $S$ grows the floor approaches $|p-1/2|$. At a constant input the limiting error is $1/2$. Requiring fairness only at a known $p=1/2$ would allow perfect copying with one state.

**Proof.** Transition probabilities are affine in $p$. Each directed spanning tree of the Markov chain contributes $S-1$ such factors to a stationary weight. Clear the common denominator $(1+r)^{S-1}$. The [tree formula](fairmemory-protocol.md) therefore writes the state weights as polynomials in $r$ with nonnegative coefficients, divided by their sum $C(r)=\sum_{j=0}^{S-1} c_jr^j$. The one-state case uses the empty tree.

In the state and current input together, take common denominator $(1+r)C$. At degree $j$ the zero input has coefficient $c_j$ and the one input has coefficient $c_{j-1}$, using zero outside the range. Fairness on an interval is a polynomial identity, hence at each degree the guess must divide the combined coefficient equally. At least $|c_j-c_{j-1}|/2$ of that coefficient must be wrong. Thus
$$
 e\ \ge\ \frac{\sum_{j=0}^S |c_j-c_{j-1}|r^j}{2(1+r)\sum_{j=0}^{S-1}c_j r^j}.
$$
Write each $c_j$ as the integral of $\mathbf1_{c_j>x}$ over nonnegative levels $x$. Absolute differences are integrals of the corresponding indicator differences in absolute value. Split each superlevel set into consecutive runs. A run of length $k$ from $a$ contributes $r^a(1+r^k)$ to the numerator and $2(1+r)r^a Z_k$ to the denominator. Their ratio decreases with $k$ since $(1+r^k)Z_{k+1}-(1+r^{k+1})Z_k=2r^k>0$. The overall ratio is a weighted average, at least the value for the longest possible run $S$.

### A reader attaining the bound for a whole stream

Use positions $j=0,\ldots,S-1$ with weights $r^j/Z_S$. At each turn add the input bit to form $v=j+Y$.

* For $0<v<S$ report $Y$, and choose the new position fairly between $v-1$ and $v$.
* For $v=0$ or $v=S$ stay at the endpoint and report a fresh fair bit.

The two possible ways of arriving at each interior $v$ have identical weight $r^v/[(1+r)Z_S]$. Conditional on $v$ the output is fair and independent of the new position. The new position has exactly the old distribution because we just resampled the old position conditional on $v$. Therefore every output string is a sequence of independent fair bits. Only the two boundary cases can be wrong, with probability half their combined mass. The rule itself never reads $p$. One private fair bit per turn is sufficient.

## A blank register is a different experiment

Always starting in position zero gives an initial yes probability .75 at balanced input for $S>1$. A steady-state certificate cannot hide that. Here is one explicit way to prepare the reader **while still reporting on schedule**. Allow a temporary size $m$, initially 1 with position zero. Before reaching $S$, use the same output rule as above with boundary $m$. At a boundary always grow to $(m+1,v)$. At interior $v$ use a fresh fair choice between $(m+1,v)$ and $(m-1,v-1)$. At $m=S$ use the steady update forever.

Conditional on the previous size history the position weights are $r^j/Z_m$. To see the induction, growth leaves one equal coefficient at every new power $0,\ldots,m$ and shrinkage leaves one at powers $1,\ldots,m-1$ before relabeling. The answer stays fair independently of the next pair of state variables. Consequently no public bit, even during preparation, reveals readiness. The size increases by one with probability $Z_{m+1}/[(1+r)Z_m]$ and decreases otherwise. Its upward drift is $2e_m\ge1/m$. The inequality follows by bounding the interior terms of the convex sequence $r^j$ by the chord from 0 to $m$, or summing the trapezoid bound on $[0,m]$.

The conditional increase of $m^2$ is at least three until the first arrival $T$ at $S$. Stop first at $T\wedge n$, sum and let $n$ tend to infinity. This gives $E T\le(S^2-1)/3$, equality at $p=.5$, and almost sure arrival. Some runs take much longer. This construction uses **$S(S+1)/2$ distinct states including preparation**, with no claim of optimal startup memory. For $S=8$ that means 36 states, 21 turns on average at balance and a maximum of 165 in 120,000 simulated runs. Revealing the time of readiness, the private coin, or the internal register changes the public record.

**Failure under a change.** A four-state reader equilibrated at .5 answers yes with probability .20 immediately after the bias changes to .1. Even the physically available changes from .5 to a different in-plane probability $p$ give $.125+.75p$ on the first turn. Repeating a single hidden bit through a register designed for fresh samples can also spoil the sequence law. A separate [broken control](fairmemory-controls.csv) reuses one mask for all turns. Every bit alone is fair but pairs reveal the bias. None of these setting-dependent streams is a valid no-signaling implementation.

## Reproduction and scope

Run `python3 -B LocalExchange/fairmemory.py` in a disposable copy, seed 74026. Direct matrices check every eight-bit word from equilibrium and from the growing blank design. Linear programs independently minimize the relaxed coefficient bound. Discrepancies are below $10^{-9}$. The register simulation uses 120,000 independent paths per main case with .007 absolute rate tolerance. A separate [count calculation](fairmemory-count.csv) checks sequential ranks against binomial sums. The [startup table](fairmemory-start.csv) uses an absorbing-chain solve and separate simulation, with all scheduled answers retained. The simulated maximum is not a time guarantee.

The single prospective test assumes an **emulator audit**. Independently verify the balanced independent input, addressable state count, independent noise, stationarity and fairness specification across a range of inputs. Score one output per independently prepared register, keeping all attempts and counting missing answers wrong. Require remaining error bias below .002. With 16,384 launches reject the four-state steady bound only below error $1/8-.002-\sqrt{\log(1000)/(2\cdot16384)}=.10848\ldots$. One-sided error is at most .001 for the registered contrast. At adverse bias none of 20,000 four-state synthetic experiments rejected and all eight-state experiments did. This does not test an unknown internal state count in an ordinary photon detector.

**Decision.** The guessing advantage need not disappear when the whole output stream is checked at one fixed setting. The cost has moved to memory, preparation, private randomness and a stable input law. The next test replaces a fixed analyzer by controlled remote rotations in an actual two-system Hamiltonian. A purported local meter must survive that intervention too.
