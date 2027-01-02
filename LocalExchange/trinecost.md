# 82M · One meter for three phase directions

[Index](README.md) · [Prior work and test design](trinecost-protocol.md) · [Program](trinecost.py) · [Data](trinecost-data.csv) · [Grid](trinecost-grid.csv) · [Random](trinecost-random.csv) · [Trials](trinecost-trials.csv) · [Replay](README.md#replay)

Imagine two wave components. Give one three quarters of the intensity and the other one quarter. Set the relative phase to zero, one third of a turn or two thirds. Use the same meter every time.

**A meter tuned to any one pair can distinguish that pair better than a single fixed meter can distinguish all three pairs.** The best overlap for each separately chosen pair is 0.66144. The smallest possible average overlap using one meter is 0.75. The best possible worst pair also scores 0.75. Smaller overlap means easier discrimination. One triangle per output proves the limit.

Here is the best common meter. Divert some of the stronger component to a fourth output so the two remaining intensities balance. At the other three outputs, arrange cancellation for one of the three phases apiece. The fourth output occurs half the time and gives no information about the phase. **Keep it.** Deleting it makes the overlap look as small as 0.5, better even than the single-pair limit. It has changed the sample.

![Optimized overlap for three relative phases, independent angular grid checks and the distortion as the initial intensity ratio changes](trinecost.png)

## What is optimized

Use two complex modes and $\omega=e^{2\pi i/3}$. The three unit waves are
$$
 \psi_k=(\sqrt{1-p},\sqrt p\,\omega^k)^T,\qquad
 k=0,1,2,\quad 0\le p\le1/2 .
$$
This $p$ is an intensity share. The states can be single excitations in two modes, or unit classical input waves with normalized port intensities as the output probabilities. They are not the coherent states of two unrestricted oscillators.

Use a fixed positive quadratic meter with effects $E_j\ge0,\ \sum_j E_j=I$, and probabilities $P_k(j)=\psi_k^\dagger E_j\psi_k$. All records including failures count. Let $F_{ik}=\sum_j\sqrt{P_i(j)P_k(j)}$. For each individual pair the minimum is
$$
 r=|\langle\psi_i,\psi_k\rangle|=\sqrt{1-3p(1-p)} .
$$
Cauchy–Schwarz in each effect and the triangle inequality give the lower bound. Project onto one of the two inputs and its orthogonal complement to attain it.

**Theorem.** With one common meter,
$$
 \min_E\frac{F_{01}+F_{12}+F_{20}}3
 =\min_E\max_{i<k} F_{ik}=1-p .
$$
The first objective is the [measured average pairwise fidelity](trinecost-protocol.md). The extra overlap $1-p-r$ is positive precisely in the open interval. Its maximum occurs by differentiation at $p=(1-1/\sqrt6)/2$ and equals $1/2-1/\sqrt6\approx0.09175$.

## One triangle for each detector output

Refine each effect into rank-one rows $(u,v)$ with output intensity $|u\psi_{k,1}+v\psi_{k,2}|^2$. Refining can only lower overlap by Cauchy–Schwarz, so a lower bound for refined measurements suffices. For continuous outcomes, take the matrix density relative to the trace measure and use the two rows of its positive square root. Sums then mean integrals.

For one such row write $\alpha=u\sqrt{1-p}$, $\beta=v\sqrt p$, $z_k=\alpha+\beta\omega^k$. The three vectors **$\omega^k z_k$ add to zero**. Draw them end to end to form a triangle with side lengths $a,b,c=|z_0|,|z_1|,|z_2|$ in order. Its area and squared side sum are
$$
 D=\frac{|\operatorname{Im}(\bar z_0\,\omega z_1)|}{2}
   =\frac{\sqrt3}{4}\big||\alpha|^2-|\beta|^2\big|,\qquad
 a^2+b^2+c^2=3(|\alpha|^2+|\beta|^2).
$$
The cross terms in the area are complex conjugates. The classical [Finsler–Hadwiger inequality](trinecost-protocol.md) gives
$$
 2(ab+bc+ca)-(a^2+b^2+c^2)\ge4\sqrt3 D .
$$
To see it directly write $a=y+z,b=z+x,c=x+y$ with $x,y,z\ge0$. The left side is $4(xy+yz+zx)$, and by Heron's formula $D^2=(x+y+z)xyz$. Squaring reduces the claim to $(xy+yz+zx)^2\ge3(x+y+z)xyz$, the sum of three squared differences between $xy,yz,zx$ divided by two after subtraction.

Consequently this output contributes
$$
 \frac{ab+bc+ca}{3}\ \ge\ \max(|\alpha|^2,|\beta|^2)
 \ \ge\ (1-p)|u|^2
$$
to the average overlap. Completeness gives $\sum |u|^2=1$. That proves the bound for both objectives.

## Attainment and equality

Let $s=\sqrt{p/(1-p)}$. Use the four output rows
$$
 (\sqrt{1-s^2},0),\qquad
 \frac1{\sqrt3}(s,-\omega^{-j}),\quad j=0,1,2 .
$$
The columns have unit norm and zero inner product. On input $k$ the first row has probability $1-2p$, the row $j=k$ has zero, and each other row has $p$. A pair has the first output and exactly one of the other outputs in common. Its overlap is $1-2p+p=1-p$.

For $0<p<1/2$, equality in the triangle argument requires $xy=yz=zx$. A nonzero triangle is equilateral or has one vanishing side and two equal sides. In the equilateral case $|z_k|$ constant forces $\bar\alpha\beta=0$ by the three Fourier components. The inequality $|\alpha|\ge|\beta|$ leaves just the first-row direction. A vanished side forces $\beta=-\alpha\omega^{-j}$. The column orthogonality then forces equal total squared weights in all three cancellation directions, and normalization fixes the other weight. Thus a rank-one optimum is fixed up to phases and splitting proportional rows. Coarsening nonproportional probability profiles would strictly increase at least one pair overlap. At $p=0$ every meter works. At $p=1/2$ the first output disappears and the three cancellation rows suffice.

**Equivalent mathematical problem.** The normalized Gram matrix $G_{ik}=\langle\psi_i,\psi_k\rangle/3$ decomposes as a sum of outer products of conjugate output amplitude vectors divided by $\sqrt3$. Conversely any such factorization is realized by an isometry from the span of the inputs since identical Gram matrices define an inner-product preserving map on that span. For each vector the sum of absolute off-diagonal entries is twice its contribution to our objective. Thus the [coherence concurrence](trinecost-protocol.md) of this specific rank-two family is $2(1-p)$, including the rank-one endpoint by continuity. The factorization uses the standard definition of that convex roof.

## Independent checks and a laboratory comparison

Run `python3 LocalExchange/trinecost.py` with the [recorded environment](README.md#replay). The program checks the four rows and separate bases, then solves two linear programs for nonnegative weights on sampled complex directions. Constraints set the sum of the effects to identity. The average cost is linear in the weights and the worst cost has three linear upper constraints on the costs. The offset grid does not include the three designed directions. Through 64,802 directions the finest worst cost is 0.750912 at $p=0.25$ and 0.705247 at the point of greatest mismatch, within 0.0012 of both targets. Completeness error stays below $10^{-8}$. Only the proof supplies the lower bound. Random isometries with two to eight outputs and a deliberately postselected comparison check different failure modes. Seed 82013 fixes all sampling.

For one predeclared test with $p=1/4$, randomly interleave the three phases and record every trial. Calibrate the source overlap to within 0.002 by independent mode and phase measurements and the absolute cell biases to within 0.002 by injecting known signals. Provide a fourth port for the diverted component. Extra loss must be reported separately and its effect on the intended cells bounded. A single-excitation analyzer with calibrated detectors predicts the probabilities above. The same lossless classical optics predicts those normalized powers. For the trial model a classical device must additionally sample a port with these weights.

For each of the nine nominally positive cells let
$$
 L=\max(0,\widehat P-0.002-\epsilon),\qquad
 \epsilon=\sqrt{\log(900)/(2N)} .
$$
Use zero for the three remaining lower bounds. One-sided Hoeffding with a union bound covers all nine with probability at least 0.99. Compute three overlaps from the lower bounds. Reject preservation of all pairs if any exceeds $\sqrt7/4+0.002$. For $N=8{,}819$ independent shots per input the opposite one-sided deviations also hold together with probability at least 0.99. On this latter event each lower overlap for the designed meter is at least $0.75-4(0.002+\epsilon)>\sqrt7/4+0.002$. This supplies 99% power under the stated calibration errors. The [trials](trinecost-trials.csv) include 20,000 repeats and a meter aimed at just one pair. In that control the other pairs need not be preserved.

The explanation uses two complex coordinates, a fixed share and three calibrated phases. The triangle makes the effect of keeping the failed attempt visible. This is an optimization **within** ordinary quadratic measurement theory. It does not explain why physical records follow the quadratic law. A coherent oscillator has more than two dimensions, so the obstruction for these two-mode waves needs a separate test there.
