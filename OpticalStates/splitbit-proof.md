# Sharp bounds from an unconditional click difference

[Reader](splitbit.md) · [Checks](splitbit-check.md) · [Literature and protocol](splitbit-protocol.md)

## Geometry of the experiment

Use the same dilation vectors $\psi=\sum_j |j\rangle e_j,\ \phi=\sum_j |j\rangle f_j$ for the vacuum and one-photon inputs as in [56F](onesignmode-proof.md). A split photon reaches the final mixer in state

$$
(\psi|1\rangle_R+\phi|0\rangle_R)/\sqrt2 .
$$

The protected reference $R$ is trusted, including its relative phase. Its reduced state is the identity divided by two on levels zero and one. Let $B,D$ be probabilities that the bright and dark threshold detectors click, **including coincidences in each**. They have equal efficiency $0<\eta\le1$, independent Bernoulli loss per photon and no dark counts for now. Write $d=1-\eta/2$.

In total number $k\ge1$ use the two input columns $|k,0\rangle$ and $|k-1,1\rangle$. The bright and dark annihilators are $(a+b)/\sqrt2,(a-b)/\sqrt2$ for signal $a$ and reference $b$. The two input columns give amplitudes for $j$ dark photons proportional to

$$
c_j=\sqrt{2^{-k}{k\choose j}},\qquad c_j(k-2j)/\sqrt k
$$

by expanding creation operators. Thus any score odd under exchange of the two detectors has zero diagonal on both columns. Its off-diagonal element for the click difference is

$$
\sum_{j=0}^k c_j^2\frac{k-2j}{\sqrt k}
\left[(1-\eta)^j-(1-\eta)^{k-j}\right]
=\eta\sqrt k\,d^{k-1}
$$

by differentiating the binomial generating function. Total number is conserved at the mixer and cross terms between distinct totals drop out. Therefore

$$
g=(B-D)/\eta
=\sum_{j\ge0}\sqrt{j+1}\,d^j\Re\langle e_j,f_{j+1}\rangle.
$$

## Two readouts of the same wave

If instead the score is the sign of the ideal number difference, its off-diagonal element is $E|k-2J|/\sqrt k$ with $J$ fair binomial of size $k$. This is exactly $r_{k-1}$ in [56F](onesignmode-proof.md). For example the expected absolute displacement of a fair random walk increases by the probability of being at zero before each step. Summing this recurrence gives $(2l+1){2l\choose l}/4^l$ at step $2l+1$ and $2l{2l\choose l}/4^l$ at step $2l$. Thus the ideal continuous phase sign score **after normalization** can also be measured with a single split photon. Here the absolute score of the ideal channel is one.

A different input is the product of two equal vacuum and one-photon superpositions with the same randomized phase, one sent down each arm. Three equally spaced phases suffice to dephase total input numbers 0,1,2. The resulting density operator contains the entangled split-photon sector with weight $1/2$ and isolated $|0,0\rangle,|1,1\rangle$ sectors with weights $1/4$ each. Each isolated sector gives zero mean difference after any fixed signal channel since the reference has definite occupation. The resulting score is half the split-photon score. These are distinct, calibrated preparations.

## Threshold law

The ratios between successive click weights are $d\sqrt{(j+2)/(j+1)}$, largest at $j=0$. For $\eta>2-\sqrt2$ every weight after the first is at most $r=\sqrt2\,d<1$. The same Cauchy argument as [56F](onesignmode-proof.md) gives, for $r\le g\le1$,

$$
\Pr(1\mid 1)\ge(g^2-r^2)/(1-r^2),\qquad
F_{\rm Bell}=\|e_0+f_1\|^2/4\ge (g-r)/(1-r).
$$

Here the Bell target uses one shared photon, with the reference basis exchanged relative to the usual Bell pair. Both inequalities are separately sharp. Use the earlier constructions with the other occupation pair changed from $2,3$ to $1,2$, keeping its environment label orthogonal to the first. At $\eta=1$, $r=1/\sqrt2$.

If $\eta\le2-\sqrt2$, use $\psi=|1,E\rangle,\ \phi=|2\rangle(tE+\sqrt{1-t^2}F)$ with $E,F$ orthonormal and $t=1/(\sqrt2\,d)$. This is an isometry with $F_{\rm Bell}=0$ and $g=1$. It requires additional energy. There is no positive universal fidelity guarantee at the ideal click difference in this efficiency range. At zero efficiency all genuine responses vanish.

An independent equal spurious click probability $\delta$ at each detector multiplies the difference by $1-\delta$. Efficiency asymmetry and shared dead time generally change the formula. A bypass accessible to the device permits it to discard everything and emit the correct joint state irrespective of the input. No signal-channel inference is then justified.
