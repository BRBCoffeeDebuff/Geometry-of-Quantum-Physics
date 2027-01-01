# 73Q · How many photons can pass both tests?

[Index](README.md) · [Prior work and test design](onebright-protocol.md) · [Program](onebright.py) · [Data](onebright-data.csv) · [Controls](onebright-controls.csv) · [Exact pivots](onebright-exact.csv) · [Power](onebright-power.csv) · [Trials](onebright-trials.csv) · [Replay](README.md#replay)

**A bright pulse can make the same output go dark as a single photon. A pulse confined to one path can make just one detector flash, no matter how bright it is. Can a many-photon input do both perfectly?** In the optical model below the answer is no.

Give each incoming pulse one randomly chosen test. Either separate the paths and see whether at least two detectors light up, or compare one path against the bypass and see whether the output meant to be dark lights up. Darkness forces all occupied paths to carry the same wave in fixed proportions. If at least two photons occupy that wave, there is a positive chance they will reach different detectors. **Perfect scores leave just vacuum and a single photon shared across the paths.** The experiment cannot tell an empty launch from an undetected photon on an individual trial.

![Two photons are the hardest multiphoton case to exclude. The primary simulation crosses the coherent-state ceiling with sufficient data.](onebright.png)

For an example, imagine the path proportions are 50%, 35% and 15%, with 80% efficient counters. The first path bypasses the 70/30 splitter. In 500,000 simulated launches the direct measurement was chosen 166,525 times. It gave 72,512 empty records, 93,700 sole registrations and 313 coincidences. Neither comparison gave a dark click. After allowing for the finite data and specified instrument error, we can certify **at least 64.49% weight on the matched one-photon subspace**. The simulated source had 70%. A mixture of coherent waves with ordinary Poisson photodetection cannot exceed 36.79%. This is a familiar quantum distinction. The result assumes the detector law that gives physical meaning to “one photon.”

## What is fixed and what is certified

Use the [73P counters](manyclicks.md) with passive optics. All admitted light occupies the bypass 0 and m signal paths. Each path has a copy of the same arbitrary internal mode space. Calibrated lossless mode matches to the bypass define common coordinates. The path measurements are insensitive to the internal mode, including efficiency. The source, its entanglement with other systems and its photon number distribution are unrestricted. At the moment of measurement the setting must be independent of this preparation. Use one gate, counting no more than one click per detector. Different photons suffer independent loss. Start with no background. All rates are per trial of the indicated setting.

* Directly observe A, the probability of any click, and C, the probability that two or more different path detectors fire. Count a triple only once. The individual efficiencies are $\eta_a$.
* In setting i count any click with probability $D_i$ in the difference port defined by the unit vector $f_i=(|i\rangle-k_i|0\rangle)/\sqrt{1+k_i^2}$, at efficiency $d_i>0$. Take $k_i>0$. The common perpendicular direction is
$$
 |b\rangle=\frac{|0\rangle+\sum_i k_i|i\rangle}{\sqrt{1+\sum_i k_i^2}} .
$$
Assume at least two direct paths have positive efficiency. Let $P_b$ be the probability weight of **one** photon in path state b, with any internal mode. Let $P_0$ be the vacuum weight and $P_{\rm bad}=1-P_0-P_b$. These refer to the analyzed input. They need not describe the source before upstream losses.

## The sharp error bound

Define $F_i=d_i|f_i\rangle\langle f_i|$, $X=\sum_i F_i$ and
$$
 Y=\sum_{a\ne c}\eta_a\eta_c |a,c\rangle\langle a,c|
       +\sum_i\left[I-(I-F_i)\otimes(I-F_i)\right].
$$
Here Y is a matrix on two ordered copies of the path space only. Let h be the smaller of the first positive eigenvalue of X and the least eigenvalue of Y. Then $h>0$ and
$$
 \boxed{\quad hP_{\rm bad}\le L=C+\sum_i D_i,\qquad
 P_b\ge \max\left(0,\frac{A-L/h}{\eta_{\max}}\right).\quad}
$$
The constant in the first inequality is optimal for this total error. The second is sufficient and can be conservative. In particular $L=0$ characterizes support in the vacuum plus the matched one-photon subspace. Coherence between those sectors is invisible in these measurements.

**One slot.** X is the one-photon error. Its kernel is exactly b because every difference must vanish. A component orthogonal to b costs at least the stated positive eigenvalue.

**Two slots.** The first term of Y measures a direct coincidence on two photons. The second measures at least one click in the relevant difference port. Each term is positive. For each i its difference effect dominates $F_i\otimes I$ and $I\otimes F_i$. Thus zero difference cost for every i requires the path vector $b\otimes b$. This vector has strictly positive direct coincidence rate because at least two occupied paths can be registered. Hence Y is positive definite. Tensoring with the identity on arbitrary internal modes cannot lower its minimum.

An ordered pair could in principle give too pessimistic an answer for bosons. Here every off-diagonal entry of Y is nonpositive in the chosen coordinates, since $I-F_i$ has nonnegative entries. Replacing the components of a lowest eigenvector by their absolute values cannot increase its quadratic form. Adding its swap gives a nonzero symmetric vector in the lowest eigenspace. Two photons in a common internal mode can therefore attain this minimum. If the smaller cost occurs in X instead, use its least costly orthogonal mode. Mixing either with vacuum proves sharpness for the error inequality.

**More slots.** For each passive setting consider the ordered-particle description with loss and path measurement applied to every photon. This is the same output occupation law as the bosonic measurement on symmetric inputs. A click in the difference port or a coincidence among the first two slots remains such an event when more slots are included. Summing positive effects for the extra outcomes proves the operator inequality with the two-slot effect tensored with identity. There is no independence assumption on the input photons. This is the [known optical monotonicity argument](onebright-protocol.md) applied separately to each setting. All costs together are at least the expectation of Y on the same reduced pair. This explains why the calculation stops at two photons, even if the source has no upper photon limit or known mean.

The measurements are block diagonal in photon number, so the inequalities sum over sectors. The any-click effect on the one-photon sector is at most $\eta_{\max}I$, on the higher sectors at most I and on vacuum zero. Hence $A\le\eta_{\max}P_b+P_{\rm bad}$, proving the second bound without assuming that path coherences vanish.

## Numerical and exact checks

For $k_i^2=.70,.30$ with all efficiencies .80, the two candidate costs are .553394 and .28511637249. Two photons **both in b** cost .3872. Substituting that larger number as the minimum would give a false bound for a correlated two-photon state. The minimizing symmetric coefficient matrix has largest squared singular value .910568, strictly less than one. The [held-out three-signal case](onebright-controls.csv) has minimum .258688 with unequal efficiencies.

For the primary constants the [exact certificate](onebright-exact.csv) brackets h strictly between .285116 and .285117. Conjugate the matrices by the change of coordinates $S=\mathrm{diag}(1,k_1,k_2)$ per slot, using $S^{-1}F_iS$. Entries become rational. In these coordinates the metric is $S^2$ per slot. Raise the one-slot zero eigenvalue to one by adding the projector on b. Multiply by the metric on the left and subtract the trial value times the metric. Positive elimination pivots establish positive definiteness at the lower trial for both matrices. The last two-slot pivot is negative at the upper trial. The program records exact numerators and denominators. All comparisons below use the lower trial value $h_0=.285116$.

The [program](onebright.py) separately rotates creation and annihilation matrices on the fixed-number occupation bases and evaluates no-click and sole-click probabilities. It compares the two-photon matrices after symmetrization and checks the sector minima through six photons and random complex inputs. [Data](onebright-data.csv) · [All controls](onebright-controls.csv). These finite checks do not replace the proof for larger numbers.

**Remove a measurement.** Omit the direct coincidence cost and every number of photons in b passes. Omit a difference comparison and an arbitrarily bright pulse confined to that untested path passes. With one disabled direct detector the primary gap decreases to .143105. With only one live direct detector it vanishes. An extra unmonitored input or a mode invisible in every setting invalidates certification of the total input. Two different internal waveforms carried by b remain indistinguishable. Neither an exact arrival time nor a spectral shape follows.

## Trial design and interpretation

For the binary design randomly choose one of three settings with equal probability after each preparation. Score
$$
 Z=3\,{\bf1}_{\rm direct,\ any}-
 \frac{3}{h_0}\left({\bf1}_{\rm direct,\ coincidence}
                   +{\bf1}_{\rm comparison,\ dark}\right).
$$
Its conditional mean before the choice is $A-L/h_0$. Its range has length $3+3/h_0$. Let $z$ be the sample mean over n trials and $t=(3+3/h_0)\sqrt{\log(1000)/(2n)}$. The one-sided bounded-increment Hoeffding inequality gives a lower bound $(z-t-.006)/.8$ on the average matched one-photon weight at error probability .001, clipped below at zero. This permits conditional drift with private choices and the stipulated .006 uniform systematic budget on the mean score. It is a fixed-size test.

Independently check bypass and difference amplitudes with known individual path inputs and recombinations, bound efficiencies across admitted modes, monitor empty gates, and verify reset between gates. Validate a fixed coincidence window and all late or missing records. For example .001 on A and .0004 each on C and the two D rates fit the .006 allowance. The same h must hold for the reference model used in that comparison. Propagate uncertain efficiencies or imperfect mode fits conservatively through the matrices and $\eta_{\max}$, or include their full effect in the allowance. These are hypothetical budgets. Unsupported calibration makes the proposed evidential level unavailable.

A multimode coherent pulse with total mean $\mu$ has one-photon probability $\mu e^{-\mu}\le1/e$. Conditioning on a classical intensity, then averaging, gives the same ceiling for any positive mixture, even allowing classical fluctuations. Reject that specified source and counter model if the lower limit exceeds $1/e$. The equivalent classical wave calculation uses independent Poisson counts after passive mixing. A detector allowed arbitrary setting-dependent thresholds is outside this comparison. Standard quantum optics predicts both simulated tables directly.

* The primary source puts weights .295, .700 and .005 on vacuum, one and two photons in b. It has $A=.5648,\ C=.001936$ and both D rates zero. The infinite-data lower estimate before systematic allowances is .697512. With the error budget and a second deviation allowance for power, [50,000 launches suffice](onebright-power.csv) for at least .999 power in this model. The registered 500,000 test is the sole formal comparison.
* A coherent pulse of mean one in b has $A=.550671,\ C=.127200$, with the same two dark outputs. Its 500,000-launch lower bound is .08384. The [simulated samples](onebright-trials.csv) include two smaller diagnostic sizes. No experimental data were taken.

**Decision.** Two kinds of absence together have explanatory value. Darkness fixes a direction in path space. Absence of coincidences limits occupation of that direction. The geometric calculation reduces an unlimited optical input to two finite matrices. It still presumes bosonic optical sectors, passive transformations and a detector probability law. It cannot establish that a detector receives precisely one unit of action. A count and a calibrated energy measurement are different observations.
