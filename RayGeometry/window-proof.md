# 34D · Finite calibration accuracy and a robust one-unit comparison

[Explanation](window.md) · [Protocol](window-protocol.md) · [Exact basis theorem](basis-proof.md)

## 1. Exact rigidity breaks

Use the [34C hypotheses](basis-proof.md#1-hypotheses-and-claim) on the unit ball in $\mathbb C^m$, except $1-\epsilon\le E(e_j)\le1$ for every basis input. The clock frequency is one, $\epsilon$ is in the corresponding energy units and $0<\epsilon<1$. For $z\ne0$ prepare an ordinary coherent state of label
$$
F(z)=\left(1-\frac{\tau}{\|z\|}\right)_+z,\qquad
\tau=1-\sqrt{1-\epsilon},\quad F(0)=0.
$$
This is the standard radial soft threshold. It is the identity minus Euclidean projection onto the radius-$\tau$ ball. A convex projection is firmly nonexpanding, and so is its complement by expanding the squared distance. It commutes with the common phase. The energy at radius $r$ is $(r-\tau)_+^2$, so the largest absolute shortfall on the whole ball is $\epsilon$. Every preparation within the threshold is vacuum. **The state derivative at silence is zero**, no matter how small the permitted positive error. A guaranteed one-unit tangent fails even with a unique ground and uniform absolute calibration. [Dead-zone check](window-dead.csv).

## 2. A useful finite amplitude can remain

Let $0<b<1$ be a common amplitude for the weak basis probes, put $q=b^2$, and assume $q>\epsilon$. At $be_j$ the mean $N$ and variance $\sigma^2$ obey
$$
q-\epsilon\le N\le q,\qquad \sigma^2\le q .
$$
The first follows because the shortfall cannot increase under smoothing by [33U Eq. 4](../ActionScale/height-proof.md#3-proof-including-regularity), and the second is the local clock speed bound. The vacuum probability is at least $1-q$ by nonexpansion. Hence choose the vacuum-positive ket. After a $2\pi$ clock period this ket is fixed, since the ray is fixed and the vacuum amplitude is unchanged. The spectral theorem now places its energy support on nonnegative integers. The argument uses no arbitrary rounding.

Write $p_1$ for mass at energy one. The elementary inequality $\mathbf1_{n=1}\ge n-n(n-1)$ for these integers gives the [known moment bound](window-protocol.md)
$$
p_1\ge N-(\sigma^2+N^2-N)\ge q-2\epsilon-q^2 .
$$
For $V(z)=\Pi P_z\Omega$ as in [34C](basis-proof.md#2-a-contraction-extracted-from-projectors), $\|V\|^2$ is $p_1$ times the vacuum **ray** probability. This last probability has the same lower bound even for a degenerate ground.

### An almost orthogonal set at the anchors

Define the complex linear operator $B$ by $Be_j=V(be_j)/b$ and put
$$
\delta=1-(1-q)(1-q-2\epsilon/q)_+,\qquad d=m\delta .
$$
The squared column norms lie in $[1-\delta,1]$. Clock covariance gives $V(be^{it}e_j)=be^{it}Be_j$. Apply nonexpansion of $V$ to any two different anchors at all relative phases. Maximizing the distance over that phase gives $|\langle Be_i,Be_j\rangle|\le\delta$. Thus $\|B^\dagger B-I\|\le d$ by the maximum row sum. If $d<1$, the polar isometry $T=B(B^\dagger B)^{-1/2}$ satisfies
$$
\|B-T\|\le 1-\sqrt{1-d}.
$$
This is **one common isometry** for every direction in this comparison. It can depend on $b$. No preferred frame on an external detector has been identified.

### Every superposition at the same radius

Choose $r=b/\sqrt m$. For unit $h$ assign weights $r|h_j|/b$ to the anchors $z_j=b\,h_j e_j/|h_j|$ for nonzero components. Put any leftover weight at zero. The weights sum to one by construction, since $\|h\|_1\le\sqrt m$. Their centroid is $rh$. Their dispersion $W$ is bounded by $b^2-r^2=(m-1)r^2$. At every anchor including zero, $V(z_j)=Bz_j$. The output dispersion about $rBh$ is at least $(1-d)W$. Using the contraction and subtracting dispersions therefore gives
$$
\|V(rh)-rBh\|^2\le dW\le r^2 d(m-1).
$$
Let $a=\sqrt{d(m-1)}+1-\sqrt{1-d}$. When $a<1$, the vector $V(rh)$ lies within $ra$ of $rTh$. The [same line projection argument as 34C](basis-proof.md#4-bounds-for-a-coherent-energy-flag) gives
$$
p_1(rh)\ge p_* =r^2(1-a)^2,\qquad
F_1(rh)\ge F_*=1-a^2 .
$$
If $d\ge1$ or $a\ge1$ we report only zero lower bounds. Failure to certify does not mean failure to prepare. As $b\to0$ at fixed positive $\epsilon$ the estimates cease to help. Choosing $b=\epsilon^{1/4}$ balances the terms in the anchor loss. It is a specified choice, not an optimum.

## 3. Flagging, false reports and calibration costs

Assume an actual nondestructive projector resolving energy one versus its complement. Each true one is flagged with probability $\eta=.95$, independent of its direction. Every other result is flagged with probability $f=10^{-6}$ and stays orthogonal to the target. This is a model of a reporting error after the projection. Loss of the prepared state or phase decoherence needs extra calibration. Among reports the conditional fidelity is at least
$$
F_*\frac{\eta p_*}{\eta p_*+f(1-p_*)}.
$$
The number of independent launches sufficient for a .99 chance of at least one true reported unit is $\lceil\log(.01)/\log(1-\eta p_*)\rceil$ when $p_*>0$. A user of the instrument cannot identify which report was false. The [scan](window-scan.csv) changes the pulse amplitude with the stated error. A better source can always reuse a looser valid calibration and its larger pulse amplitude.

For $m=2,\epsilon=10^{-6}$ the [table](window-data.csv) gives $r=.02236068$, ideal fidelity at least .99127, reported fidelity at least .98874, and 11,794 launches for the stated chance of at least one true report. With 16 modes and the same calibration the bound is vacuous. The [complex test](window-check.csv) uses a one-direction attenuation $B_0=I-(1-\sqrt{1-m\epsilon})vv^\dagger$ with $v_j=e^{.71ij}/\sqrt m$ for index $j$. Then $B_0^\dagger B_0=I-m\epsilon vv^\dagger$, so every anchor at radius one has mean $1-\epsilon$ while the attenuated basis vectors have nonzero mutual products. An independent polar decomposition and 512 directions per setting including real vectors and the attenuated direction test the bounds, seed 3404001. Number sums through 31 verify bright means within $10^{-12}$. These numerical tests are consistency checks, not extremality evidence.

The [direct decision](window-test.csv) assumes the clock readout has variance at most one, as guaranteed for the exact observable at unit strength. Additional readout noise requires replacing this bound. With independent trials of variance at most one and bias at most $10^{-5}$, Cantelli bounds the one-sided wrong decision probability by $1/(1+n(4\,10^{-5})^2)$. At the chosen $n$ this is .01. A certification campaign over $m$ axes would need simultaneous calibration bounds, separate from this single primary comparison.
