# 76H · Did the delay happen before the switch?

[Index](README.md) · [Prior work and test design](latefork-protocol.md) · [Program](latefork.py) · [Data](latefork-data.csv) · [Enumeration](latefork-exact.csv) · [Quantum control](latefork-quantum.csv) · [Trials](latefork-trials.csv) · [Replay](README.md#replay)

When a meter shows the energy of the previous pulse, where was the delay? Try sending each entire pulse to one of two receivers by an independent coin toss. If each receiver saves a little for later, each still owes the right total to within its own storage capacity. If the *source* sends yesterday's energy with today's label, the coin will often separate the debt from the repayment.

For example send labels 1, 2, 1, 2 with energies 2, 1, 2, 1. Send the first and third to the left. The left should receive a third of the total. It receives 4 of 6 instead. The discrepancy of 2 exceeds a 1.05 allowance on each meter. No value of the action unit is needed to see this.

![Delay before the switch often fails while separate detector delays pass. Thirteen fresh schedules suffice for a specified large error.](latefork.png)

This distinguishes classes of explanations. It cannot identify the cause of an isolated bad reading.

**Closer prior work found on rechecking the index.** [64M](oneslope.md) already uses a random switch to bound an unknown action spread. It reads the meters throughout and allows past choices to affect future inputs. [64N](twobatches.md) already rejects a common factor by incompatible intervals on two meters, equivalent to the deterministic contrast below when both arms are populated and their rates are positive. [71V](balancedquiet.md) treats random splitting and unmeasured brightness. These were missing from the [initial screen](latefork-protocol.md). The part worth keeping here is the power guarantee from just two final gains, for a train prepared independently of the **whole** routing sequence, with a quantum proof and an exact counterexample on removing that independence.

## The comparison

Let $\omega_i>0$ be sharply calibrated angular frequencies. Use $F=\sum_i\omega_i$ and $f=F_L/F$ for the fraction in the left log. The two arms each receive all components of their selected pulses. Independent calorimetry gives net gains $R_L,R_R$. Require closed balances separately, with empty measured input registers at the start, complete capture, no external work or communication of energy between arms and an unobserved energy range $W_j$ per arm. Include simultaneous net readout allowances $e_j$ in $B_j=W_j+e_j$. For a calibrated frequency or switch error use the full range of possible logs or include a separate failure probability.

Reject when

$$
 |D|>B(f),\quad D=(1-f)R_L-fR_R,\qquad B(f)=(1-f)B_L+fB_R.
$$

Under $X_i=a\omega_i$ for the incident energies, the incoming contrast is zero, including when a log is empty. The true transfer in each arm differs from the incoming total by at most the inventory width. This proves the bound. A proportional classical pulse and one ordinary photon per mode with $a=\hbar$ give the same prediction. Fractional loss common to both sides can mimic a different $a$.

### Geometry and power

For a fixed incoming list set $S=\sum_i X_i$, $u_i=X_i-(S/F)\omega_i$, $r=\|u\|_2$. This subtracts the unique multiple of the frequency list that matches the total. It is a projection onto the plane of zero sum along the frequency vector, generally **oblique**. Its length is at least the least-squares distance to the line of allowed inputs. Both vanish on precisely that line, including zero. Scaling every input of one train together is invisible.

Write $s_i=+1$ for left, $-1$ for right. The ideal incoming difference is

$$
 D_*=\sum_{i\in L}X_i-fS=\frac12\sum_i s_i u_i,\qquad
 4\,\mathbb E_s D_*^2=\sum_i u_i^2.
$$

The cross terms vanish under independent fair signs. The identity is for incident energy. Squaring noisy meter readings without correction would be biased. With $B=\max B_j$, the condition $|D_*|>2B$ forces a rejection even with adverse storage and reading errors. Therefore, for **every fixed train with $r>4B$**, the [sign theorem, Thm. 1.1](https://arxiv.org/pdf/2306.07811#page=2) gives

$$
 \Pr_s(\text{forced rejection})\ge \Pr_s(|2D_*|\ge r)\ge 7/32 .
$$

Strict inequality on $r$ matters. Six equal absolute coefficients, three positive and three negative, attain the sign theorem's constant. With $u_i=\pm2$ and $B=1.05$, just 14 of 64 signs force rejection by this sufficient condition. More can fail for actual apparatus. An elementary weaker proof uses $\mathbb E(2D_*)^4=3r^4-2\sum u_i^4$ and Cauchy–Schwarz on the part above $4B$, giving $(1-16B^2/r^2)^2/3$ for $r>4B$.

### Coherent trains

Treat the labels as fixed preparations. On separate pulse factors let $H_i$ be the incident energy observables. Their joint spectral law supplies the list $X$ for the calculation. Do not premeasure it. The routing must be an energy-preserving permutation of whole input systems with empty modes and must leave the incident state independent of the signs. This permits entanglement among pulses. For a fixed schedule the weighted difference of the two complete arm energies is conserved. At input it equals the ideal incident contrast operator plus the weighted auxiliary difference. The latter has a spectral interval of width $W(f)=(1-f)W_L+fW_R$ after a choice of zeros. It commutes with the incident operator. At output the same conserved observable equals the true meter contrast plus an auxiliary difference in that same interval, commuting with the meter.

Thus if the incident contrast exceeds $2B(f)$, the complete contrast exceeds the lower endpoint of that auxiliary interval by more than $2B(f)$. Every such total forces the true meter contrast above $2B(f)-W(f)$ and hence the observed one above $B(f)$. Use the upper endpoint for negative departures. This compares spectral probabilities of disjoint ranges of a conserved quantity. It needs no simultaneous measurement of incoming and outgoing energies. Averaging over signs gives at least $(7/32)\Pr_X(r>4B)$ before calibration failure. Even coherence between different allocations of one total is allowed. It is essential that unmeasured output energy have the specified range.

## Attempt to break it

* Give each meter its own one-unit store as in [76G](launchlog.md). For tags 1 and 2 the meter pays the preceding energy on **its own arm**. Every schedule fits. A source informed of the route could emit that very energy instead. In the simulations every informed train had $r>4B$ and zero were rejected. A late decision per launch does not guarantee isolation against feedback on subsequent launches. Prepare the train independently and prevent such feedback.
* A common random scale .75 or 1.25 per train also passes every time. Contrast removes precisely this variable. A train with a constant action of zero would pass. Check the overall rate separately.
* With one arm losing 10%, all 20,000 proportional trains failed. With 2% of gates independently misrouted, 10,683 failed. Loss, leakage, unequal calibration and routing errors can dominate the desired effect.

## Independent checks and prospective use

Run **python3 latefork.py** in this directory. With 128 independent labels 1 or 2, $B=1+.05$, uniform simulated net readout error on each arm, and seed 76008, [20,000 trains](latefork-data.csv) gave 15,067 rejections of an upstream one-pulse delay and none of the separate downstream delays. Neighbor swaps failed 14,129 times and weak jitter of magnitude .1 failed 1,266 times. Simulation standard errors are at most .36 percentage points per rate. [Other lengths](latefork-trials.csv) are exploratory.

[Exact enumeration](latefork-exact.csv) checks the moment identity to $10^{-10}$ through 12 signs. The [register control](latefork-quantum.csv), seed 76108, sends a coherent six-pulse state with unresolved energies 1 and 5 at label 3, storing each input word in orthogonal zero-energy memory. Each arm records its sum, then mixes the two auxiliary levels by a random unitary at fixed total. The records satisfy the sector bound for all 64 routings. Mean rejection is .64677 against a forced fraction .29018. This example retains word information. The operator proof does not require it.

**Primary design.** Independently calibrate both net gains, inventories, switch isolation and clock sums. Use 13 fresh schedules of 128 launches, retain every arm, and reject the combined proportional-input and apparatus model on any contradiction. Require a joint calibration failure probability at most .001 across the 13, with separate held-out loss and misrouting controls. If each train has $r>4.2$ almost surely conditional on past history, independent fresh signs give detection probability at least $1-(25/32)^{13}-.001>95\%$. With probability only $p$ of such a large mismatch per train conditionally, replace $25/32$ by $1-7p/32$. No tail comparison across the exploratory lengths is claimed. These are conditional precision requirements for an analogue. Ordinary counters do not measure this energy balance.

**Assessment.** Two numbers and a routing log replace the entire path of cumulative readings for this rejection test. The extra physical price is a second isolated receiver and a stronger independence assumption. No lower bound on variation follows from a passing result. The deterministic energy balance uses no new propagation hypothesis. Can the field itself supply the random signs at an ordinary beam splitter?
