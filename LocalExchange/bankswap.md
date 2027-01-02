# 67Z · A half-unit store can hide the whole history

[Index](README.md) · [Prior work and test design](bankswap-protocol.md) · [Program](bankswap.py) · [Data](bankswap-data.csv) · [Checks](bankswap-check.csv) · [Trials](bankswap-trials.csv) · [Risk](bankswap-risk.csv) · [Control plan](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d231ec940af93d72dcff67ef816ec8d9f8c21f80) · [Replay](README.md#replay)

**One receiver already holds half a unit. The source knows which one.** It guesses which of two optical analyzers will be used and aims a unit pulse at that receiver. A correct guess delivers the full pulse there. A wrong guess divides it equally. Either way the prepared receiver can pay a full unit. On a wrong guess, the other receiver now has half a unit.

The next payment looks completely fresh. Even after seeing which lamp was paid, an observer who knows the actual analyzer still has no idea whether the hidden guess was right. This works for every length of recorded history. The units are real energy in this model. The explanation has paid a price in shared preparation, memory, feedback and a threshold specified by hand.

![Two binary efficiency thresholds and the two-step test of the hidden store](bankswap.png)

## A switch makes a measurable difference

Keep the two analyzers 45 degrees apart in real amplitude coordinates. Label a gate 1 if its outputs are physically interchanged after the analyzer and 0 if the wires stay in place. Try to predict the second lamp when the first gate was swapped and the next was ordinary.

| First gate, physically swapped | Who pays? | Where is the spare half afterward? |
|---|---|---|
| Right basis guessed | Other lamp, receiving one | Original lamp |
| Wrong basis guessed | Original lamp, receiving half | Other lamp |

In both cases the next ordinary gate **must pay the opposite lamp**. If a computer just exchanges the recorded names for the first gate instead, the next payment is still independent. A photon in state $I/2$ gives half probability to each output for any unitary, including a swap. Two independent perfectly absorbed photons pay the same lamp with probability one half, even for the 10 sequence.

## Exactly which experiment?

Use one local laboratory. Each launch supplies one energy unit through a common two-mode unitary on all admitted modes. A setting selects one of $m\ge2$ binary orthonormal bases, each distinct even after forgetting phases and order, each chosen independently with positive probability after commitment. Each has its own fixed assignment of outputs to physical receivers A and B. In a second version either assignment can be selected randomly for each basis. Record settings, the paid receiver or blank on every gate, and total input and waste. The ideal independent photon law is $(\eta/2,\eta/2,1-\eta)$ at every setting. No coincidences. A payment costs one unit of irreversible local heat. One unit is discarded on a blank. The individual store contents and the separate discarded fractions are hidden.

Allow the wave source to use earlier settings and common randomness. Receivers may use the current setting, local stores and a shared program. They may dump unused light but cannot exchange energy, reuse a withdrawal or obtain extra power. There is no feedback carrying the current setting before launch. We require a single model with some **finite** initial resources for all finite records, without replenishment by an outside supply.

| Apparatus | Exact largest absorption imitable by this class |
|---|---:|
| Fixed connections | $2/m$ |
| Both physical assignments available at each basis | $1/m$ |

The number $m$ here counts distinct unordered bases. The eight angles in [67V](twolamps.md) are four bases with both assignments, hence the same $1/4$ as before.

## Proof of the upper limits

With fixed connections A can receive the entire launch along $m$ distinct incoming rays. Its required probability is $\eta/2$ for each. The necessity proof of [67Y](rayshare.md) applied just to these rays gives $m\eta/2\le1$. Explicitly, flag the settings with independent coins so each flagged setting has equal probability $c$. The target probability of $n$ flagged full payments to A is $(cm\eta/2)^n$. For any finite initial reserve $K$ the wave probability is at most $e^{uK}(cF(u))^n$ where $F(u)$ tends to one because the A rays are distinct. Take large fixed $u$ then long runs. With both assignments there are $2m$ rays at A and the same argument gives $m\eta\le1$. The independent single-ray construction in 67Y attains that latter limit. A common change of coordinates preserves all overlaps.

## The missing construction for fixed connections

For two distinct bases $s,t$ let $c_{st}$ denote the squared overlap of their A rays. It is also the squared overlap of their B rays since a two by two unitary has equal diagonal magnitudes. Write $b=1-c_{st}$, strictly between zero and one. Initialize one of two local stores with $b$ and the other with zero, choosing the location by a fair bit. Share its location with the source. Before the next setting, guess $s$ or $t$ fairly and send the corresponding input ray for the loaded lamp.

* On a match, that lamp can pay one and keep $b$. The other receives zero.
* On a mismatch, it receives $c_{st}$, pays $b+c_{st}=1$ and is empty. The other receives $b$ and stores it. No inter-lamp energy moves.

A threshold of one applied locally to the sum of arrivals and the store implements these payments. The other lamp never reaches threshold. The paying lamp is the previous location of the store. Conditional on the setting, the whole earlier public record and this payment, the guess is still fair. Therefore the next location is fair again. This proves the sequence law by induction, including nonreal optical bases. The source keeps track using the past settings and its own guesses. It does not have to learn which lamp paid by looking at the current measurement.

For $m\ge3$, arrange the bases in a cycle. Allocate an independent two-store system for each neighboring pair and initialize their bits independently. Choose one edge uniformly before each launch. Use its two-base preparation. If the setting lies outside the chosen edge dump the entire pulse without changing any store. Otherwise run that pair's rule. Additional independent thinning with probability of engagement $m\eta/2$ gives any lower efficiency. For $m=2$ use the single pair with engagement probability $\eta$.

For any setting the chance of being served before thinning is $2/m$. A successful payment restores the selected bit to an independent fair bit conditional on all public information and on the selected pair. The other bits are untouched. A blank leaves all bits intact and is independent of their values. Thus the product of fair bits is invariant conditionally, including on histories with blanks. Summing out the chosen edge gives the required independent law. Each lamp needs capacity at most $\sum_e b_e$, less than $m$ for the cycle. We have not optimized this cost.

The mixture of the two aim rays of any guessed basis, averaged over the fair bit, has coherence $I/2$ even given past public records. The device thus passes single-launch covariance checks. Stronger source independence, hidden-state measurements or conditioning on the actual stored bit change the model.

## What breaks the explanation?

**Small control experiment.** Test the particular half-unit threshold mechanism above with two independently fair swap flags per pair and two fresh fair basis choices. Record the actual physical withdrawals. Predeclare 128 consecutive nonoverlapping pairs. Count a success only for flags 10 and two single withdrawals at the same lamp. Keep the other pairs, including missed gates, in the denominator. Ideal probabilities per pair are zero for this mechanism and $1/8$ for independent photons.

The [rule fixed before simulation](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d231ec940af93d72dcff67ef816ec8d9f8c21f80) rejects this mechanism at **four successes**. Require independent calibration giving conditional false success at most .001 per pair, including misrouting, wrong preparation, spurious heat and failures of the threshold or memory. The photon lower probability is $(.998\cdot.95)^2/8-.001=.11136170125$ for .998 single probability per gate, .95 independent absorption and at most .001 further absolute loss per pair. Verify these guarantees at the operating cadence, including recovery and optical loss. Treat failed preparation or detection as allowed only within these bounds. Conditional binomial domination gives [false risk below .0000097 and miss below .000224](bankswap-risk.csv). The control assumes those error bounds. Slight energy errors at an exact threshold can be important. No tolerance follows from a nominal fractional precision alone.

**Numerical checks.** The [program](bankswap.py) constructs transitions by sending complex fields, computing both local arrivals, paying from the available sums and observing the resulting stores. [Enumeration](bankswap-data.csv) covers 7,776 setting and outcome words of length five for each two-basis example. It also checks the full hidden distribution and shorter words for three, four and five bases. The largest word error was below $3\,10^{-16}$. [All four swap sequences](bankswap-check.csv) give repeat probability one half except 10. A separate real-energy simulation, seed 67026, with [150,000 paths per case](bankswap-trials.csv), gives 18,917 successes with software labels and zero with the physical switch. Clearing the initial reserve produces 74,969 blanks on the first gate. Knowing the initial store predicts every first unswapped payment.

**Decision.** This refutes the extension of the $1/m$ bound to fixed wiring with finite reserves. The 128 pairs test one explicit mechanism. An alternative source or response may evade the two-gate rule. Use [67X](aiming.md) for a test against a larger class. Neither argument supplies a microscopic reserve, the one-unit threshold, or a universal value of action. The source in the successful construction depends on information about earlier settings. Does a source isolated from that information face a stronger constraint?
