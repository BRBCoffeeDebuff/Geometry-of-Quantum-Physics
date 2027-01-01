# 82Y · Reading the same qubit more accurately

[Index](README.md) · [Prior work and test design](fullpulse-protocol.md) · [Program](fullpulse.py) · [Data](fullpulse-data.csv) · [Sector sums](fullpulse-sectors.csv) · [Solver checks](fullpulse-checks.csv) · [Trials](fullpulse-trials.csv) · [Replay](README.md#replay)

A receiver that saves just two coherent levels and some ordinary data gets very close to the best possible joint reading of a pulse. At a reference strength of 64 photons on average, [our first measurement](twokept.md) cost 102.61 extra wrong answers per million launches. Keeping exactly the same early operation and changing what we measure at the end reduces the extra cost to **2.78 per million**. The early operation really did lose information. Most of the penalty came from how we used what remained.

![Contribution of each total count to the error above a joint reading. The same qubit is read two ways. Both plots use logarithmic vertical scales and show the counts near the threshold.](fullpulse.png)

## The instrument and its limits

Choose one of three equally spaced phases uniformly. Send a signal of mean photon number 0.5 and a coherent reference of mean $R$, divided in the same proportions into early and late light. No other phase standard is available. Keep the [82W early receiver](twokept.md) with the smaller root. It records the total early photon number across both rails and a classical flag, and preserves at most one qubit between the two portions. On the last portion measure its total across the rails, then use the saved data to choose a joint reading of the qubit and the remaining light. Undo the flag's label rotation. Report one phase to rule out. Ruling out the actual phase or failing to report a result counts as an error. Keep every launch.

| Reference mean, equal portions | Joint optimum | Earlier reading | Optimized reading | Ignoring the flag's change of priors | Chance of passing with optimized reading |
|---|---:|---:|---:|---:|---:|
| 64 | 274.080 | 376.688 | 276.861 | 278.851 | 77.680% |
| 256 | 17.461 | 26.380 | 17.550 | 17.717 | 99.414% |

Error rates are per million. The [registered comparison](fullpulse-protocol.md) separates two goals. Both primary designs now come within 20 per million of the joint optimum. Only the stronger reference passes the 99% power requirement. The secondary early root gives 277.718 and 17.580 per million, slightly worse even though it was slightly better with the original meter.

**Two failures of generalization.** With 90% arriving early and $R=64$ the optimized smaller root adds 33.15 per million. With equal portions, the same reference and signal mean 0.25 it adds 405.57. Neither meets the precision goal. A qubit can be a good approximation under specific conditions. A [separate proof](lastphoton.md) still rules out *exact* equality in these cases, even for more general two-level receivers.

## A one-dimensional final choice

Use the [ordinary quantum model](referenceprice.md). Set $t=R+\mu$, $p=\mu/t$, $\omega=e^{2\pi i/3}$ and $z=1+p(\omega-1)$. For early share $f$, the counts $n,m$ are independent Poisson variables of means $ft,(1-f)t$. The signal and reference occupy a known single-particle direction for each candidate label. The overlap between successive candidates after $N=n+m$ photons is $g=z^N$. With $|g|\le1/2$ the [82W construction](twokept.md) has zero error. For $n=0,1$ keep the entire span, so the [joint formula](referenceprice.md) applies directly.

Otherwise suppose $n\ge2$ and $|g|>1/2$. In the early operation write $v=(y,1,1)/(y+2)$ for the normalized pair weights. Fix the root before the late count. After cyclic relabeling the three flag cases have the same cost. Absorb the updated prior probabilities into the columns of a matrix $V$. Its Gram matrix is

$$
G=V^\dagger V,\qquad G_{ii}=(1-v_i)/2,\qquad G_{ij}=v_k g
\quad\text{for cyclic }(i,j,k).
$$

Perfect exclusion is impossible here. If a positive measurement decomposes $G$ into Gram contributions each missing one label, each contribution has just one possible off-diagonal pair. Its magnitude is at most half its trace. But $\sum_{i<j}|G_{ij}|=|g|>1/2$.

The early columns have rank two. For $m=0$ work on that span. For $m\ge1$ any linear dependence $c$ among product columns puts both $c$ and $\mathrm{diag}(1,\omega,\omega^2)c$ in the early kernel by projecting the late block onto zero and one signal photon. Both projections have nonzero coefficients because $0<p<1$. The kernel is a line and none of the columns vanish, ruling out such a dependence. Work in dimension three.

Use [82X](weightspectrum.md) with $P=\mathrm{diag}(u,(1-u)/2,(1-u)/2)$ and $M=VPV^\dagger$. Conjugation and interchange of labels 1 and 2 make this one-variable search sufficient. Form the Hermitian square root $S$ of $M$ with positive sign on its largest eigenvalue and negative signs on all others. Its trace $d$ is positive here. With $s_i=V_i^\dagger S^{-1}V_i$ for column $V_i$, the derivative of the convex objective $d^2$ is

$$
d\left(s_0-\tfrac12(s_1+s_2)\right).
$$

Bisect 46 times, permitting convergence to a boundary. Compute the actual effects from the columns of $Z=S^{-1}V\sqrt{P}$, correcting tiny completeness errors by left multiplication by $(ZZ^\dagger)^{-1/2}$. This gives an achievable error from the squared diagonal of $Z^\dagger V$. Independently check the lower bound from $H=\max(0,\min_i s_i)S$. Subtract any measured violation of $H\preceq V_i V_i^\dagger$ and another $10^{-13}$ times the identity before taking its trace, retaining zero if stronger. The two sides bound the **best last reading with the early operation fixed**. Number invariance permits measurement by late sector because the early memory for each flag and count has definite charge. These bounds do not optimize over other early instruments.

At 25 photons followed by 25, $R=64$, the primary root gives $u=0.23479371$, error 0.00253393748 and a joint optimum 0.00251073075. The first meter had error 0.00337279328. Both roots land in the independent [82X Hermitian solver brackets](weightspectrum-data.csv).

## Numerical checks and experimental decision

Run `python3 LocalExchange/fullpulse.py` in the [replay environment](README.md#replay). Reconstruct the joint cost from a separate binomial recurrence for the three residues. Compare a single Poisson sum with the two-count sum. Outside the count rectangles use an arbitrary report, charging the entire omitted probability to the upper bound. Both tails together cost less than $10^{-10}$ in each test. Every above-threshold case is already solved by 82W. The [full table](fullpulse-data.csv) has bracket widths below $4\times10^{-13}$, far below the $10^{-8}$ check. These are floating-point diagnostics, without directed rounding. The [28 independent scalar searches](fullpulse-checks.csv) agree within $5\times10^{-16}$. The [count contributions](fullpulse-sectors.csv) include their probabilities. They are terms of a sum, not trials.

Keep the [single test](pulsecut.md) against measuring the halves separately with classical communication, allowing that comparator unlimited reference light. Reject it on at most one error among 2,992 independent launches. Under its floor of 0.002237319 with a favorable shift of 0.000020 the size is below 1%. For power use the opposite shift on our predicted error. Exact binomial tails precede [30,000 simulated repetitions](fullpulse-trials.csv) per design, seed 82025. The primary design gives 98.9966% power at $R=205$ and 99.0091% at 206. This provides an achievable setting. It does not prove a minimum. Only the previously designated test should be used for a claim. The other settings are design comparisons.

Independently measure the rail powers, pulse split, phase drift, missing reports, number resolution and memory fidelity. If the combined uncertainty exceeds 20 per million, recalculate the comparison. The 2.78 per million gap is already smaller than that allowance. This experiment could challenge separate measurements. It cannot resolve such a small memory cost at that precision. No experiment was performed.

**Assessment.** One number per pair of counts now determines the final reading, at the price of a calibrated device with number resolution and general coherent controls. The model still takes quantum probabilities and photon counts as inputs. The next question is whether increasing reference power makes the *relative* error penalty vanish, even though exact agreement is impossible.
