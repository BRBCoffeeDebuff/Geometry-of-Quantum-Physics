# 91R · The future ending and the early record

[Index](README.md) · [Prior work and test design](futurepart-protocol.md) · [Program](futurepart.py) · [Data](futurepart-data.csv) · [Rotations](futurepart-held.csv) · [Controls](futurepart-controls.csv) · [Power](futurepart-power.csv) · [Replay](README.md#replay)

**The reader can calculate the distance from what has already arrived.** The [matching rule](unusedwave.md) seems to let a detector consult the future ending of a pulse. In fact the same distance can be read from the early pieces alone. It measures how often an early identification must be mistaken, even if the reader is free to answer on very few trials.

![Continuous confidence when an early phase changes and identical early records for changes limited to later slots](futurepart.png)

Consider the following four mutually orthogonal waveforms, each divided by two. Do not send the first one. Use the others with equal probabilities and $u=e^{i\theta}$.

| Wave | Slot 1 | Slot 2 | Slot 3 | Slot 4 |
|---|---:|---:|---:|---:|
| Unused | 1 | 1 | 1 | 1 |
| A | 1 | $u$ | −1 | $-u$ |
| B | 1 | −1 | 1 | −1 |
| C | 1 | $-u$ | −1 | $u$ |

After two slots the best possible confidence in a report of A is
$$
 h_A=1-\frac12\sin^2(\theta/2).
$$
At zero, an ordinary sum port can name A without error with probability .5 given A. Every sufficiently small nonzero change forbids any **exactly** error-free A report then. Yet at .01 radians the best confidence still exceeds 99.9987%. The sharp change is a consequence of insisting on zero mistakes. The physical outputs of a fixed apparatus are continuous.

At $\theta=\pi/3$, a sum-port click is correct 75% of the time with the three equal priors. Optimizing the detection mode raises that to 87.5%. Neither choice requires a phase signal from the last two slots.

## Two calculations of the same distance

Take any orthonormal set of $m$ equally likely single-excitation signals in $n$ time modes, with no hidden label. At the deadline let $A$ be their matrix on arrived slots and $V$ their matrix on the remaining slots. Complete the columns to a unitary and let $Z$ be the missing rows of the unused columns. Let $P$ project onto the row space of $A$ in label coordinates, and let $e_i$ denote a label basis vector. Define $h_i$ as the largest posterior probability of label $i$ for a detection confined to the arrived one-excitation sector, with zero assigned if that sector is absent. Then
$$
 \boxed{\quad 1-h_i=\|(I-P)e_i\|^2
 =\min_b\|Ve_i-Zb\|^2 .\quad}
$$
The middle term has no information from after the deadline. The right term uses the missing ending of the signal and the best possible cancellation by unused waveforms.

**Arrived modes.** A detection along a mode $y$ produces amplitudes $A^\dagger y$ up to conjugation. The fraction in coordinate $i$ is at most $\|Pe_i\|^2$, attained by choosing $A^\dagger y$ parallel to $Pe_i$ when nonzero. More general effects add such probabilities. This is the [standard maximum-confidence construction](futurepart-protocol.md) with $P=A^\dagger(AA^\dagger)^+A$, where the plus denotes the Moore–Penrose inverse. It optimizes one named outcome, without promising any minimum click rate or simultaneous attainment for all labels. With common envelopes the vacuum can only guess with confidence $1/m$. With unequal intensities the vacuum may itself carry information, so its posterior must be checked separately.

**Missing modes.** Project onto the orthogonal complement of the range of $Z$ with $M=I-ZZ^+$. If $x\in\ker A$, the full signal combination is $(0,Vx)$. It is orthogonal to all unused waves, so $Vx$ lies in the range of $M$. Conversely every $(0,y)$ with $My=y$ is orthogonal to all unused waves, hence a combination of signal columns with coefficients in $\ker A$. Thus $V$ sends $\ker A$ isometrically onto the range of $M$. It sends the perpendicular space orthogonally to that range by the same full inner-product identity. Consequently $V^\dagger M V=I-P$. Least squares gives the result for **any number of spare modes**.

For one unused constant pattern and equal brightness put $d=n-k$ and write $\xi_j$ for the unit phasors of the desired column after removing the unused phases. The minimum is simply the variance of the final arrows multiplied by the missing fraction,
$$
 1-h_i=\frac dn\left(1-\left|d^{-1}\sum_{j>k}\xi_j\right|^2\right).
$$
The sum of all arrows vanishes by orthogonality. The same expression therefore uses only the sum of the **first** $k$ arrows and the known $d$. Substituting the final two arrows of A gives the displayed sine law. The ordinary two-mode calculation inverts the matrix $AA^\dagger=I-\mathbf1\mathbf1^\dagger/4$ and gives exactly the same number.

## Changing the future

A common unitary on the missing slots rotates both $V$ and $Z$, preserving the minimum. More generally a future-only trace-preserving operation $\Lambda$ leaves any early probability unchanged. Its adjoint sends the identity to the identity, so for the early record effect $E$,
$$
 \operatorname{tr}[(E\otimes I)(I\otimes\Lambda)(\rho)]
 =\operatorname{tr}[(E\otimes I)\rho].
$$
This covers all early record bins including times and missed events. Changing a later phase **only for C** leaves that same early record fixed but can break orthogonality of the completed signals. The [broken control](futurepart-controls.csv) changes C's squared late distance from .375 to .125 while a full overlap becomes .5. Using the late formula outside its domain would give a false inference. Sorting past outcomes by a later measurement can change conditional distributions.

## Proposed delayed control and audit

For the [registered control](futurepart-protocol.md) run a separate fixed-C block at $\theta=\pi/3$ with a sealed sum and difference record after slot two. Randomize the last-slot flip after that seal, using a balanced schedule protected from the source and the early electronics. The raw probabilities at ideal efficiency are .125 sum, .375 difference and .5 silent, for either setting. They are conditional on preparation C, so the equal-prior confidence formula is not the endpoint here. At efficiency $\eta$ both singles scale by $\eta$, with silence taking the remainder. Ideal one-photon input gives no doubles. Classical intensity gives the same early routed fractions.

Retain every trigger, timestamp, silence, double, corrupted and missed gate. Score only unambiguous sum singles. Bound differential bias in the raw sum rate by .002 using independent dark runs, phase references, source statistics, recovery, timing isolation and gate checks. Use 100000 trials per setting and flag an absolute difference above .01356254 with total risk at most .005. A discrepancy first challenges sealing, independence and calibration. A change reaching back to **slot two** would remove the .125 probability. In [25000 simulated experiments per condition](futurepart-power.csv) with clean gates, this leak was found in every run at .15 efficiency but just .00112 of runs at .10 efficiency.

Run **python3 -B LocalExchange/futurepart.py**, seed 91018, in the [pinned environment](README.md#replay). The [phase scan](futurepart-data.csv) uses the optical modes directly. [144 held-out cases](futurepart-held.csv) compare a generalized eigenvalue calculation, row projection and residual least squares with up to three spare modes, before and after random rotations of the missing slots. Tolerance $10^{-8}$. These checks are simulations.

**Decision.** Minimum distance has an exact operational meaning in the space of wave histories. The late description restates a causal quantity. It supplies no reason for light to consult a future boundary, and still assumes the rule relating squared amplitudes to measured rates.
