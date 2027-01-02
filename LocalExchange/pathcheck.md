# 77W · One photon, eight paths and a choice

[Index](README.md) · [Prior work and test design](pathcheck-protocol.md) · [Program](pathcheck.py) · [Data](pathcheck-data.csv) · [Checks](pathcheck-checks.csv) · [Controls](pathcheck-controls.csv) · [Sampling](pathcheck-samples.csv) · [Trials](pathcheck-trials.csv) · [Replay](README.md#replay)

**A clock can be replaced by separate paths if each receiver has its own limited supply.** Prepare light spread over eight paths. Only after preparation, flip a fair coin. Either connect the paths to eight isolated receivers or recombine them. In the first case look for one full paid mark. In the second check how much reaches one designated bright output and all the other outputs together.

Why should these two readings compete? A wave that cancels everywhere except the sum output must be spread across the inputs of a balanced mixer. If the sum itself is modest, no single input carries much. A receiver that can start with just half a unit still needs the other half from its own path. One photon in a coherent superposition can give its full energy to one direct receiver or emerge in the sum output when the paths are recombined.

![Available payment as path count increases and the two success distributions under the specified hypotheses](pathcheck.png)

With the stated tolerances, **164 successes in 260 scheduled launches** would challenge the local payment model. This design removes timing resolution from [77U](eightparts.md), but it changes the experiment. It needs eight isolated stores, a one-photon preparation for the reference, and good measurements of small residual energies. The figure shows conditional predictions. No experiment has been run.

## One measurement per launch

Use a fixed carrier and action reference $J_*$ as in [77S](paymentwindow.md). The calibrated energy per paid mark is at least $\omega J_*$. For the one-photon comparison set $J_*=\hbar$. The two choices use the same incoming field up to a known switch and path transfer. Keep every trial.

| Branch | Score one | What is trusted on a good success |
|---|---|---|
| Direct | Exactly one recorded paid mark anywhere | That receiver spent at least one unit within the gate, had at most .50 in reserve and could use only its own incoming path. |
| Mixer | Valid action readings of at most 1.18 at the designated output and at most .04 in the other outputs together | Actual actions at most 1.30 and .08 respectively. |

All other outcomes score zero, including missing readouts. A valid reading at zero passes in the mixer branch. Flag saturation as invalid. Use a complete isolated gate, allowing arbitrarily shaped pulses, timing of the payments within the gate, initial stores correlated with the source, memory and unrestricted dumping. The paid-mark guarantee is a substantial physical assumption. A voltage click alone cannot establish it.

## The path geometry

Let $f$ be the vector of waves reaching the mixer, decomposed by mutually orthogonal path projectors $P_j$. Include every temporal, polarization, frequency and spatial mode that could carry the resource. At each path the action available to the direct receiver is at most $r\|P_j f\|^2$, with $r=1.04$. This is a relative bound on **both possible routings** of the same source. There is no prior bound on $\|f\|^2$.

Let $U$ be a lossless mixer on that space after the accounted losses, with $Q$ the projector onto all modes of the designated output. Set $B=\|QUf\|^2$, $D=\|(1-Q)Uf\|^2$. Require
$$
 \alpha=\max_j \|QUP_j\|_{\rm op}^2\le .14.
$$
This means no field launched into just one path can put more than 14% of its action into the designated output. Unmodeled loss inside the mixer cannot silently disappear from $D$. It must be counted, bounded or handled by a [different operator estimate](slotguard.md).

For any unit vector $v$ in path $j$, put $a=\|QUv\|^2\le\alpha$. Orthogonal decomposition and Cauchy–Schwarz give
$$
 |\langle v,f\rangle|=|\langle Uv,Uf\rangle|
 \le\sqrt{aB}+\sqrt{(1-a)D}.
$$
On a good check pass replace $B,D$ by their upper limits $B_*=1.30,D_*=.08$. The expression increases up to $a=B_*/(B_*+D_*)$. Taking the supremum over all $v$ proves
$$
 r\|P_j f\|^2 \le r\left(\sqrt{x B_*}+\sqrt{(1-x)D_*}\right)^2,\qquad
 x=\min\{\alpha,B_*/(B_*+D_*)\}.
$$
At the registered limits this is **.49358391**, less than the .50 required. The comparison survives unresolved modes if the norm bound holds. It uses no constraint on the duration or relative delay of the waves. Delay or phase mismatch can still reduce the reference's probability of passing the check.

The upper bound is sharp in the registered range for the given budgets. Take a maximizing path vector $v$, align the two components of $Uf$ with those of $Uv$, give them norms $\sqrt{B_*}$ and $\sqrt{D_*}$, and use the inverse mixer. Approximate maximizers suffice in infinite dimensions. Equality in the delivery step uses the upper ratio. This is [established projection geometry](pathcheck-protocol.md). In the scalar balanced case the normalized boundary agrees with the multipath one-guess ellipse.

**Path count.** For a balanced $m$-port mixer acting identically on the internal modes, $\alpha=1/m$. Six paths allow .54465 and seven allow .49918. Seven just pass the payment inequality, but miss the specified .14 overlap cap. Eight give .46364 and some room for imbalance. The exact overlap limit for strict shortage is below .14327649. For equal finite mode counts in each input and the bright output, the trace of $U^\dagger Q U$ divided by total dimension is $1/m$. Hence the largest single-path norm squared cannot be less than $1/m$. The same trace argument need not apply with unequal ranks.

## A counterexample hiding in a calibration table

Give each path 64 internal coordinates. Let $v$ be the equal sum of these coordinates, normalized, and $P=vv^\dagger$. On the internal direction $v$ route each input straight through. On its orthogonal complement apply the normalized eight-path Hadamard mixer $H$,
$$
 U=I_8\otimes P+H\otimes(I_{64}-P).
$$
This matrix is unitary. Test each path and each coordinate separately. Even in the first path the brightest fraction is only $1/64+(63/64)/8=.138671875$. **All 512 basis tests pass.** Yet the coherent combination $v$ in that path gives a fraction of one. A unit wave there can both fund a direct mark and pass the interference test with equal transmissions. The issue is the unwatched off-diagonal response within a path.

[Another control](pathcheck-controls.csv) supplies one unit equally divided. It passes an ideal sum check. If two half-unit reserves can be pooled at one lamp, a mark can be paid irrespective of its own weak illumination. Even a smaller shared contribution can erase the narrow registered margin. A powered detector can generate the entire reference record using an independent lottery. A failure would narrow the payment story without ruling out such electronics.

## Conventional prediction and uncertainty

Use one photon in the normalized equal superposition of the eight paths and the same internal mode, with .60 transmission to either chosen apparatus. On the direct path an additional independent .79 detection probability gives .474 for exactly one mark, .05925 per path, .526 for silence, zero for coincidences before faults. In the check branch the one-photon state transforms by $U$ on the amplitudes. Require residual probability at most .01 conditional on transmission. With exact readout, vacuum or a single bright photon passes, so failure probability is at most .006. The simulation uses alternating phases producing that leakage.

Allow .03 harmful events per branch conditional on the past, including the residual leakage in the quantum comparison. Protect against dark triggers, duplicate marks, unresolved multiphoton contamination, missed readouts, recovery between trials, reference drift, switch dependence, phase errors, failed energy calibration and unauthorized supplies. Establish one joint calibration budget of .001. Independently test the coincidence gate, storage capacity and isolation, use reference injections for energy thresholds and detection efficiency, and characterize coherent combinations of incoming modes. If the admitted space is unrestricted, an optical model with uniform guarantees is necessary. The basis counterexample demonstrates why.

On any prepared wave a good direct success excludes a good check success. A fresh fair coin independent of the incident state and past gives probability at most $.5+.03=.53$. For the reference the conservative lower probability is $(1+.474)/2-.03=.707$. Neither uses a fit to the observed data. The [exact tails](pathcheck-trials.csv) give at most .000653 sampling risk plus calibration risk and conditional power .99669 approximately at the registered threshold. The [conditional argument](blankchoice.md) permits memory if the bounds hold at each launch. The cumulative planned risk for 77S–W is at most .010 if all five decisions are used. This is a local switch test. It makes no Bell-locality inference.

## Reproduction and assessment

Run **python3 LocalExchange/pathcheck.py** in the [replay environment](README.md#replay), seed 77023. A direct Fourier inverse and scalar optimization check the balanced boundary for 2 through 16 paths. In [240 complex multimode mixers](pathcheck-checks.csv) the largest singular direction saturates the bound to within $10^{-9}$, with independent random fields also checked. The [512-input control](pathcheck-controls.csv) passes the individual probes. [524,288 synthetic choices](pathcheck-samples.csv) yield .73457 against .734 with leakage alone, standard error about .00061. Independent binomial samples check the tails.

The spatial version trades the timing model for local isolation and a worst-case mixer bound. [67G](bothlight.md) already used mean bright and dark readings. Here a binary upper check on the whole pulse avoids a mean-energy estimate and any energy assigned to saturating readings. The score is simple. Establishing its premises could be harder than predicting it with ordinary wave propagation and quantum detection. Next test whether the physical construction of a mixer can bound the largest single-path fraction without measuring every coherent input.
