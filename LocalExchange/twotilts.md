# 64K · Two angles and one running total

[Index](README.md) · [Prior work and test design](twotilts-protocol.md) · [Program](twotilts.py) · [Data](twotilts-data.csv) · [First hits](twotilts-check.csv) · [Optics](twotilts-steps.csv) · [Trials](twotilts-trials.csv) · [Replay](README.md#replay)

Set a polarization analyzer at either $+30^\circ$ or $-30^\circ$ by a fresh fair choice after each pulse is committed. Horizontal light sends three quarters of its energy left in either case. Turning the input toward one setting helps there and hurts at the other. **No wave can do better on average. The best one has no fluctuations in the fraction.**

A horizontal photon has exactly the same average. In the ideal experiment it puts all its energy in one meter. To look for the distinction, add one point for each energy unit paid on the left and subtract three for each unit on the right. Include fractions. A horizontal wave scores zero at every step. One photon scores either $+1$ or $-3$. Its running score can climb high even though its average stays zero.

![Two analyzer curves peak at different angles. Their average peaks where they agree. The probability of a large positive excursion grows for photons.](twotilts.png)

What if a source changes its polarization intelligently, sends bright bursts and uses two meters that can save energy? A bound still survives. With the specific limits below, the probability of a qualifying climb to 54 within 1,024 launches is **at most 4.45%** for this continuous-wave model. The ordinary single-photon prediction is **32.71%**.

## What enters the two meters

Use energy units set by one photon at the chosen angular frequency. The classical input may have arbitrary finite energy $T$ on every gate, in both polarization components $u,v$, with any unresolved modes acted on identically. The source may know the entire past. The fair sign $\sigma$ is drawn independently **after** this field is committed. This is a physical tilt of a linear analyzer. The corresponding Stokes angle is doubled. With ideal incoming energies $l,r$,
$$
 l=\left\|\tfrac{\sqrt3}2 u+\tfrac{\sigma}{2}v\right\|^2,\qquad
 r=\left\|-\tfrac{\sigma}2 u+\tfrac{\sqrt3}2v\right\|^2,\qquad
 l+r=T.
$$
Thus the ideal incoming step is
$$
 Z=l-3r=-2\|v\|^2+2\sqrt3\,\sigma\,\Re\langle u,v\rangle.
$$
A larger random part requires a larger negative average. This is the quantitative restriction beyond the [known two-projector mean bound](twotilts-protocol.md).

For any gate with committed energy at most $H$, put $\lambda=1/(3H)$. Then, conditionally on the past and the input,
$$
 \mathbb E e^{\lambda Z}
 =e^{-2\lambda\|v\|^2}\cosh(2\sqrt3\lambda\Re\langle u,v\rangle)
 \le \exp[(-2\lambda+6\lambda^2 H)\|v\|^2]=1.
$$
Here $\log\cosh x\le x^2/2$ follows from $\tanh x\le x$ for $x\ge0$. The rate has inverse energy units. It is the largest universal positive rate for this exponential step comparison. Choose parallel components at total $H$ with small $y=\|v\|^2$. The log factor is $(-2\lambda+6\lambda^2 H)y+O(y^2)$, positive for a larger rate and sufficiently small $y$.

## Use what the instrument actually records

Let $L,R$ be genuine energies paid out at the two meters, possibly drawn in part from earlier launches. Each may store up to one unit. Count every gate, including quiet periods. Limit the sum of absolute other flows and measurement errors across both meters in each 1,024-gate block to $e=1.024$ units. Include all unobserved loss, amplification, recovery, dark response, timing and optical errors. Meter a transfer out of one detector and into the other at both ends. A measured drain can be included in the corresponding output energy with calibrated error. No store reset is required.

A success requires a running sum of $L-3R$ reaching 54 at any prefix and **every** gate in that block valid with $L+R\le2$. Failed reads, including known saturation, and larger measured totals make the entire block a failure. No deletions.

* For a qualifying block, any single ideal incoming total is at most $H=2+2+e=5.024$. The stocks can increase by at most two, and all unaccounted energy is charged even if concentrated on one gate.
* Over every prefix the measured sum exceeds the ideal sum by at most $d=1+3+3e=7.072$. Only changes of the stores enter this part. The reserve cannot supply the same excess indefinitely.

In the proof, freeze the ideal running sum **before** the first gate with $T>H$. That decision precedes the fresh tilt. The exponential of the resulting sum starts at one and has nonincreasing conditional expectation. Stop it also at its first passage above or equal to $\exp[\lambda(54-d)]$. Its expected value at the block end is at most one by iterating the one-step inequality. Each qualifying success requires that passage. Hence
$$
 \Pr(\text{success}\mid\text{block past})\le
 \exp[-(54-d)/(3H)]=0.04444121\ldots .
$$
The argument never asks an experimenter to observe $T$. It accommodates arbitrarily bright pulses and memory, with the stated limits on storage and other flows.

## Comparison and reproducibility

Prepare one horizontal excitation at a common frequency per launch, passive analyzer, no other excitations and ideal energy readout. Standard projection gives $\Pr(+1)=\cos^2 30^\circ=3/4$ and $\Pr(-3)=1/4$. The conventional calculation is a walk. Run **python3 -B checks/tilt_bound.py** from this directory for [a separate integer count and rational bounds](checks/tilt_bound.py) on both hypotheses. Remove mass on first reaching 54 and propagate the surviving mass for 1,024 steps. Alternatively the free probability of being at 54 on step $j$ is $\Pr[\mathrm{Binomial}(j,1/4)=(j-54)/4]$. It is the convolution of first hits with the free return probabilities because upward steps are exactly one. Triangular inversion agrees to $10^{-9}$ with direct propagation.

**Primary rule.** With 64 successive blocks (65,536 launches), reject this particular field supply on at least 11 successes. The conditional bound dominates the success count from above by a binomial with 64 trials and probability .04444121, by successive coupling to uniform draws or recursion on the remaining trials. The [false-rejection bound is .000112 and ideal power .9983](twotilts-check.csv). These figures condition on correct calibration. Count uncertainty in the independent limits separately. No instrument was operated.

Run **python3 -B twotilts.py**. Direct complex projection and exponential factors agree within $10^{-10}$ on the [refined grid](twotilts-steps.csv). The proposed rate enlarged by 15% fails. In [12,000 simulated blocks per case](twotilts-trials.csv), seed 64011, independent photons give $.3279\pm.0043$ per block (one standard error). A second source draws zero, one or two horizontal excitations with probabilities .02, .95 and .03 and independent 99% capture, giving .3233. The field controls adapt the input angle or accumulate fractional energy before paying whole units. A known or leaked tilt lets a wave align with L and succeed in every block.

[Held-out diagnostics](twotilts-data.csv) show the price of relying on a special preparation. A five-degree input error takes ideal power to .937 and eight degrees to .314. Losing 2% of the left events alone gives .930 power. Suppressing right readings instead increases the score. Calibrate both gains, leakage, relative angle, total flow and recovery independently. A photon model with symmetric losses still predicts excursions. That does not grant unobserved losses above the allowance to the tested supply model.

## What got simpler

Two fixed meters and one setting bit suffice here. If a balanced splitter has an independently guaranteed empty second input, an even simpler test is the fixed equal-supply comparison of [30Q](../Absorption/balance.md). Here both input components are free, and one known analyzer orientation alone could be imitated by preparing its two eigenpolarizations at random. The experiment gives up [64J's](pairroute.md) freedom to use an unknown quantum polarization.

The test distinguishes a particular continuous payment from a stochastic whole payment. A classical particle with the same routing probabilities works as well for this comparison. The argument does not imply that an observed fluctuation proves a whole unit. The next question is whether this can be checked directly while allowing memory.
