# 40B · The cost of a controlled displacement

[Reader](drive.md) · [Literature](drive-protocol.md) · [Numerics and cost](drive-check.md)

## 1. What the linear dynamics permits

Use [38K](meter-proof.md) with suspended free evolution of two probes and commuting conserved momenta. Choose the two real weights giving canonical quadratures of the balanced oscillator $A$ of [40A](budgetline-proof.md). With appropriate units for the momenta, the simultaneous coupling acts in each joint momentum fiber by
$$
D_A(\alpha)=\exp(\alpha A^\dagger-\bar\alpha A).
$$
The two real components of $\alpha$ label the fiber. A known probe-only phase can be included in the readout. There is no feedback, no intervening change of the control variables and no direct measurement of the outgoing field to declare success.

Purify all input equipment and dilate the final yes measurement to a projection. Taking one normalized output row of this dilation gives
$$
M=\int D_A(\alpha)\,d\mu(\alpha),\qquad \|\mu\|_{\rm TV}\le1 .
$$
Indeed $\mu$ is a cross matrix element of the joint momentum spectral measure between vectors of norms at most one. For each finite measurable partition, Cauchy–Schwarz on the two sequences of projected norms bounds the sum of the absolute values by one. The statement also holds for a coherent compression of many yes rows in a chosen unit direction. Conversely any probability density $P$ on the plane and phase $e^{i\varphi}$ give $d\mu=e^{i\varphi}P\,d^2\alpha$ by using probe wave functions $\sqrt P$ and $e^{-i\varphi}\sqrt P$ before the push and in the projection. This is the continuous counterpart of the [known sum-of-unitaries construction](drive-protocol.md). A singular circle law is a limiting case for ordinary canonical probes.

## 2. Exact operator on the entire oscillator

Write $T=|0\rangle\langle1|$. Suppose the yes operation is exactly $\eta T(\cdot)T^\dagger$. Each yes row vanishes on all levels other than one by positivity, and maps one into the ground ray. Compress the proportional rows to obtain $M=\sqrt\eta T$ up to phase. This also follows just by requiring no signal on every other level and a pure ground output on level one.

The [Weyl inversion formula](https://arxiv.org/pdf/1911.06555#page=19) gives
$$
T=-\int_{\mathbb C}\alpha e^{-|\alpha|^2/2}D_A(\alpha)\frac{d^2\alpha}{\pi},
$$
using $\mathrm{tr}[T D_A(-\alpha)]=\langle1|D_A(-\alpha)|0\rangle$. There is no alternative lower-variation measure. Taking diagonal matrix elements between coherent states of arbitrary label $\beta$ gives the ordinary plane Fourier transform of $e^{-|\alpha|^2/2}d\mu$ in symplectic coordinates. Uniqueness for finite measures and the strictly positive weight recover $\mu$. Thus
$$
1\ge\sqrt\eta\,2\int_0^\infty R^2 e^{-R^2/2}\,dR
=\sqrt{2\pi\eta},\qquad
\boxed{\eta_{\max}=1/(2\pi)} .
$$
Use uniform angle $\theta$, $\alpha=R e^{i\theta}$ and the radial density $\sqrt{2/\pi}\,R^2 e^{-R^2/2}$ with relative phase $e^{i\theta}$. This realizes equality. The two square-root wave functions have finite momentum moments and finite position variance, since near zero their plane amplitudes behave like $\sqrt R$, with squared gradient of order $1/R$ integrable against $R\,dR$. Coherent projection is an extra operation on the apparatus.

For the Gaussian configuration of [39W](twoaxis-proof.md), the initial displacement radius has density $R e^{-R^2/(2k^2)}/k^2$ and the selected bra supplies $Re^{i\theta}/(\sqrt2 k)$ up to a fixed phase. At $k=1$ the required radial law appears with total mass $\sqrt\pi/2$, so $\eta=1/8$. The special zero of the two-to-one transition in the earlier calculation is part of cancellation on every level above one.

## 3. When only the transition matters

For level one and an arbitrary yes measurement, the probability of yes and ground is bounded by the probability of ground **ignoring** the apparatus. The unsorted state is the mixture of the displacement fibers. Since
$$
|\langle0|D_A(\alpha)|1\rangle|^2=R^2 e^{-R^2}\le1/e ,
$$
the earlier exact ceiling can be exceeded on this input only up to $1/e$. This is the familiar [Fock overlap bound](drive-protocol.md). A uniform ring of radius one with relative phase $e^{i\theta}$ saturates the inequality in the sharp-radius limit and is silent on an oscillator ground input. Indeed integration over the angle requires output level minus input level equal to $-1$. On level two the squared amplitude is $1/(2e)$ for this ring. Reversing the phase to $e^{-i\theta}$ makes the measurement raise instead.

## 4. Global vacuum on an incident photon

Let $q$ be the balanced oscillator's thermal number ratio on the blank. Use normalized raising and lowering directions $v,w$ in the physical one-particle space, as in [39Z](retune-proof.md). In physical vacuum annihilators the oscillator has
$$
A=(a_v+\sqrt q\,a_w^\dagger)/\sqrt{1-q},\qquad
D_A(\alpha)=D\left((\alpha v-\sqrt q\,\bar\alpha w)/\sqrt{1-q}\right).
$$
Let $u,b$ be the squared overlaps of the photon with $v,w$ and $g=(1+q)/(1-q)$. The displacement label has squared norm $gR^2$. The vacuum transition amplitude for a one-photon state is minus the label's inner product with the input times the vacuum Gaussian. The triangle inequality and the unsorted mixture give the fixed-pair upper bound
$$
J\le\frac{(\sqrt u+\sqrt{q b})^2}{1-q}\max_R R^2e^{-gR^2}
=\frac{(\sqrt u+\sqrt{q b})^2}{e(1+q)} .
$$
Here $J$ counts yes and global vacuum on photon launches. This bound need not be attainable at the required blank rate. For a uniform angle and relative phase $e^{i\theta}$, the other term averages out and the exact joint probability is
$$
J=\frac{u}{1-q}\left|\int R e^{-gR^2/2}\,d\nu(R)\right|^2,
$$
where $\nu$ is the radial part of the cross measure. The radius $1/\sqrt g$ gives $u/[e(1+q)]$ in the ring limit. This is sharp within these one-harmonic designs. For the opposite harmonic replace $u$ by $qb$. For the scaled exact instruction, $J=\eta(1-q)^3u$ follows immediately from the thermal partner expansion. A sharp ring is unnecessary to get close to the upper bound. The [checks](drive-check.md) use normalizable waves with finite width.

The primary pulse gives $0.07647997$ in the ring limit versus the unrestricted-readout upper bound $0.07672605$ rounded upward. This does not assert that the optimal fixed-pair measurement is a ring. With $q=0,u=1$ both expressions return the complete-mode result. Removing the coupling altogether gives zero transition. A literal inverse restoring the field before reading the probes also gives no transition.
