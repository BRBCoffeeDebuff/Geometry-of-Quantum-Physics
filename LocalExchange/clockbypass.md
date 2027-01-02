# 75G · The undriven source supplies its own reference

[Index](README.md) · [Prior work and test design](clockbypass-protocol.md) · [Program](clockbypass.py) · [Data](clockbypass-data.csv) · [Identical states](clockbypass-mask.csv) · [Mesh](clockbypass-mesh.csv) · [Trials](clockbypass-trials.csv) · [Replay](README.md#replay)

A poor source can make a perfect clock look unreliable. To tell them apart, randomly send some pairs of launches through a bypass after preparation. Keep the detector unchanged. The source supplies its own comparison reading.

For example, reducing the contrast of each entangled pair to 75% raises the disagreement rate of [the last test](pairclock.md) from 25% to **35.94% even with perfect timing**. The intermittent delay raises it again to **40.44%**. The difference is measurable. Without a reference run there are cases where even complete knowledge of the outgoing quantum state cannot tell which part of the apparatus was responsible.

![A source-dependent baseline and the effect of subtracting it](clockbypass.png)

The circles and histograms are simulations. Different analyzer choices were used from 75F to handle the unknown input.

## What to measure

Use blocks of two launches. On each launch Alice and Bob get one two-level system each. In each lab independently toss a fair coin to choose one of two perpendicular measurement axes in the plane of the rotations. Hold that choice across the two launches of the block. Multiply the four recorded signs. Write $C$ for the mean of this product and $D=(1-C)/2$ for the probability that the two launches give different joint signs.

Interleave fresh bypass and driven blocks. Use the same source law for both. In a driven block choose a uniform Alice stop angle $x$ on $[0,\pi]$ independently of the source. For the two launches use the same Alice angle and Bob angles $b_1,b_2$ with a distribution symmetric under exchange. Each lab needs perpendicular axes and a stable plane within the block. Neither needs an absolute angular zero or the other lab's zero.

Let $C_0$ denote the bypass value. For **any** joint four-qubit input, including correlations between launches, independent of the chosen drives,

$$
 C=C_0\,L,\qquad L=\mathbb E\cos(b_1-b_2).
$$

For independently repeated timing at the same $x$ this is $L=\mathbb E_x|\mathbb E(e^{ib}\mid x)|^2$. It lies between zero and one. For nonzero $C_0$ the ratio recovers $L$. Exact repeatability has $L=1$. On a half-turn independent schedules with that value agree almost everywhere by [75F](pairclock.md). Unequal random timings shared between the two launches remain invisible when they always coincide within each block.

## Why the division works

Group the two launches by lab. Write $S=(Z\otimes Z+X\otimes X)/2$ and $K=(Z\otimes X-X\otimes Z)/2$. Randomizing the axis measures $S$ on average. Conjugating the two axes by $R(b_i)=\exp(-ib_iY/2)$ takes $S$ to

$$
 S\cos(b_1-b_2)+K\sin(b_1-b_2).
$$

This is the dot product and signed area of two planar vectors. A common rotation has no effect. Alice therefore contributes $S_A$ unchanged. On Bob's side exchange symmetry removes the sine term even if $\langle S_A K_B\rangle$ is large. The remaining trace with $S_A S_B$ is precisely the bypass value. No factorization of the state was used. The proof also works for classical product responses transforming as planar vectors, with their own baseline.

For independent identical launches $C_0$ is one quarter the sum of four squared correlations, a [known invariant](clockbypass-protocol.md). For a Bell state mixed with the uniform state with visibility $v$ it is $v^2/2$. With Bob following Alice 80% of the time and otherwise waiting, independently, $L=.8^2+.2^2+2(.8)(.2)\mathbb E\cos x=.68$. At $v=.75$ this gives $D-D_0=.045$.

For correlated inputs $C_0$ may be negative. Two singlets across launches, one in each lab, give $+1$. Replacing one by the real equal-arm Bell state gives $-1$. Their driven disagreement rates move in opposite directions. The one-sided example below is for the specified positive-contrast preparation only. At $C_0=0$ this method loses the timing information. Close to zero use a confidence set for the equation $C=L C_0$ and avoid interpreting an unstable quotient.

## How far does the explanation go?

* **Exact ambiguity.** Let Alice rest at the start while Bob randomly advances to either 0 or 1.5 radians. Bob then holds until Alice finishes and catches up afterward. At every interior Alice angle the stopped density matrix is identical to that for a source already mixed by those same Bob rotations with Bob stationary through the interior. The independent rotations commute with Alice's and can be averaged at the input. This identity holds on the whole two-launch state. No joint outgoing measurement can break it. A bypass before any motion does.
* **A bypass can be fooled.** If its choice also changes the source, lowering the driven visibility to $.75\sqrt{.68}$ with perfect timing reproduces exactly both measured rates of the nominal jitter case. An extra phase-randomizing channel in the driven branch can even implement the same map as real timing variation.
* **Geometry matters.** For the product input $|0000\rangle$, using Bob axes separated by $\pi/5$ instead of $\pi/2$ gave a spurious .06545 shift with identical timing. Asymmetric timing on the two launches leaves the signed-area term. A separate clock at each lab is not automatically a shared angular reference.

## Reproduction and prospective test

Run the program in the linked replay environment. It rotates full 16-dimensional states, evaluates all projective outcomes on all four setting pairs, and compares with the operator identity. It includes irregular complex mixed inputs, reversed baseline sign and exchange asymmetry. Refining the angular integral from four to eight Gauss nodes reduced full-state error against 24 nodes from $1.52\times10^{-5}$ or less to below $1.3\times10^{-12}$. Seed 75007. Product frequencies from 150,000 independent blocks per case agreed within .006. No quadrature node is an independent trial.

For the specified positive baseline take 32,768 independent blocks per branch. Include incomplete blocks as zero disagreement and retain times, choices and all missing flags. Randomize branch independently after preparation and use a matched propagation delay. Calibrate axis orthogonality, loss, angular matching, readout and isolation to total probability bias .005 per branch. Reject the stable model for a driven minus bypass rate above $.01+\sqrt{\log(1000)/32768}=.024519$ approximately. The one-sided sampling risk is at most .001. In 20,000 synthetic experiments, the adverse stable boundary rejected twice, independent waits always rejected and adverse waits rejected 19,932 times. A source following the switch also always rejected. These are timing and preparation controls with ordinary quantum predictions.

**Decision.** The relative timing statistic needs neither an ideal Bell state nor aligned zeros. Its attribution still requires trustworthy drive selection and the pulse model. The next geometric question is sharper. Can individually reasonable readings at different stops come from any common ensemble of forward half-turns?
