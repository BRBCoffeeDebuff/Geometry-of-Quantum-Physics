# 75X · One action across colors

[Index](README.md) · [Prior work and test design](localcopy-protocol.md) · [Program](localcopy.py) · [Data](localcopy-data.csv) · [Settings](localcopy-settings.csv) · [Trials](localcopy-trials.csv) · [Replay](README.md#replay)

Imagine two lamps, one with a frequency 50% higher than the other. Does each successful write from the higher lamp leave precisely 50% more energy? A mean can mislead us. In a worked example the first lamp leaves .5 or 1.5 and the second leaves 1 or 2 with equal chances. Both have exactly the expected mean. **Neither pays the same amount twice reliably.**

We can look for variation without reading individual energies. Prepare two extra copies of just the part of the detector that stores energy. Keep them at two known temperatures. See how well the written store matches one copy while checking whether the other is in its ready state. Repeat, switching their roles. The ready checks correct for the fact that there are many more ways to occupy some stores than others.

![The three numbers lie on a straight line on a logarithmic scale for common action. Simulated power depends on internal degeneracy and available measurements.](localcopy.png)

This removes the [blind spot from preparing an unseen partner](blanktherm.md). It carries a substantial price. In the simulation, even **50 million launches** split across three measurements missed a smaller difference. Doubling the number of states at every energy made even the first example hard for the exchange measurement. Counting matches in a known basis did better in that case. If direct calorimetry works, measure the energy of each write and divide by angular frequency.

## One comparison across colors

Label the preparations $i$ with independent sampling probabilities $r_i>0$ and angular frequencies $\omega_i>0$. Choose the same distribution in all three batches. Record each mark or failure before any comparison. Write $\rho_i$ for the unnormalized marked state of the entire local store, $p_i=\operatorname{Tr}\rho_i$ and $Q$ for its specified final bare energy above a known pure ready eigenstate. The register can be entangled with an arbitrary partner. Trace that partner out. A mark is a specified physical output, with its measurement disturbance included. Test the amount at the chosen read time. No claim follows for a color that never leaves a mark.

Prepare independent exact copies of the store Hamiltonian in Gibbs states $\gamma_{ik}$ at inverse temperatures $k s/\omega_i$ for $k=1,2$, where $s>0$ has inverse action units. Assume finite partition sums. Let $B_{ik}$ be the probability of finding the copy in the **particular** ready state. Then $\gamma_{ik}=B_{ik}e^{-ksQ/\omega_i}$. Freeze interactions with other systems during comparison. The temperature program is selected externally, after and independently of the physical write. Let $S$ exchange the two systems being compared. Measure its sign with projectors $(I\pm S)/2$. On independent inputs the signed mean is $\operatorname{Tr}[S(\rho\otimes\gamma)]=\operatorname{Tr}(\rho\gamma)$. This is the standard [overlap identity](localcopy-protocol.md). For identical copies the exchange commutes with their summed energy. That fact does not implement the comparison or erase its cost.

| Batch | Score per launch, always zero for a missed mark |
|---|---|
| 0 | One if both references are ready, zero otherwise |
| 1 | Exchange sign with copy 1 if copy 2 is ready, zero otherwise |
| 2 | Exchange sign with copy 2 if copy 1 is ready, zero otherwise |

Denote their unconditional means by $M_k$. Independence gives the **same weights** in all three batches,

$$
 M_k=\sum_i r_i p_i B_{i1}B_{i2}\ \mathbb E_i[e^{-ksJ}],\qquad
 J=Q/\omega_i,\quad k=0,1,2.
$$

Here the expectation is the spectral distribution on a marked store, omitting zero weights. A conventional calculation is one trace. In an energy basis the same means are the classical probabilities of matching a single microstate of the written store and the reference, with the other blank check. This positive estimator requires a shared basis even within degeneracies. It has a different noise law. Equality of energy labels alone overcounts matches in a degenerate subspace. The conventional treatment is shorter than an account involving a hidden route.

If $M_0>0$ then

$$
 V=M_2/M_0-(M_1/M_0)^2
 =\operatorname{Var}_{w}(e^{-sJ}),\qquad
 w_i=r_i p_i B_{i1}B_{i2}/M_0 .
$$

Consequently $V=0$ is equivalent to one action on the occupied sample, with value $J_*=-\log(M_1/M_0)/s$. This includes zero. A positive value of the action must be checked separately. The variance includes both the weighted within-color variances and the variance of the color means. With $V>0$ use $J_*$ only as a reference. On any occupied color the fraction outside $|J-J_*|<a$ is at most

$$
 \min\left\{1,\frac{V}{w_i(M_1/M_0)^2(1-e^{-sa})^2}\right\}.
$$

This follows by the distance of the exponential from its mean. For finite data one would need simultaneous upper and lower limits for these terms. A rare color can contribute almost nothing. Unlike reverse sampling, no partner-dependent weighting occurs within a color.

## Checks that could have broken the test

The program evolves complex amplitudes with a matrix exponential, traces out the partner, builds both exchange projectors in a rotated basis, and compares to sums over the original energies to $10^{-9}$. In the common case with $s=1$, the three scores are .17566, .06462 and .02377. Their ratio is $e^{-1}$ at both steps. Omitting the blank corrections gives a spurious variance .05766. The equal-mean mixture gives **.03053** corrected variance. Equal-energy coherences and superpositions between the levels leave the result intact. The third color at frequency .5 passes when it receives energy .5.

* For the rare-partner example the first color writes 1 or 1.5 equally and the second writes 1.5. The partner does not enter the calculation. The true transformed variance .00476 survives even if nobody can prepare that partner. Statistical detection is another question.
* For energies .5 and 2 at frequencies 1 and 1.5 the actions differ. Setting each inverse temperature by the **actual energy** instead of the prescribed frequency spuriously produces action 1 in both. Independently calibrate the temperatures, Hamiltonian, frequency and exchange basis. Reference preparations must be independent of the write and one another. For example, copying the actual diagonal state label into a purported comparison sample can force a match even with the right marginal distribution.
* An extra untested bit storing 0 or .5 with equal chance evades a perfect test of the first part. Inspect the physical boundary of the store. An interacting thermal marginal need not be the required Gibbs state. Missed colors give no information even with exact scores.
* A uniform extra degeneracy $d$ at every level divides all three means by $d^2$. Exchange signs can still fluctuate on trials when just one reference is ready. The absolute bias budget must shrink with the signals.

## Prospective precision

For three independent batches of $n=2^{24}$ launches allow .0001 absolute bias per unconditional mean, including any systematic variation in the blank checks, timing, response, missing records and reference preparation. Validate this independently. Use a lower endpoint for $M_0,M_2$ and an upper endpoint for $M_1$ with allowance $.0001+R\sqrt{\log(3000)/(2n)}$ from the observed mean, clipped below at zero. Use range $R=1$ for batch zero and $R=2$ for each signed batch. Reject the common amount if the lower product exceeds the squared upper endpoint. Hoeffding and a union bound give false rejection at most .001 for this primary comparison. Zero clipping the upper endpoint preserves coverage because the true mean is nonnegative. The collision calculation uses $R=1$ throughout and is exploratory, as are the alternative designs.

The [simulated trials](localcopy-trials.csv) use independent multinomial counts, 20,000 repetitions per design, seed 75024. Both large differences were rejected every time even with the specified adverse shifts. The common case with adverse shifts was never rejected. The rare-partner example gave zero rejections by exchange and just one by collision. For the equally split example with doubled degeneracy, the counts were zero and 20,000 respectively. These results depend on the registered conservative rule. They do not establish optimal sample sizes.

**Decision.** A forward test of exact constancy is possible with local replicas. The temperature schedule and energy reference already supply physical scales. Nothing selects a value from geometry, establishes that all settings produce a mark, or predicts a departure from quantum mechanics. The next constraint comes earlier in the chain. Could two overlapping pulse histories really write two different sharp energies on demand?
