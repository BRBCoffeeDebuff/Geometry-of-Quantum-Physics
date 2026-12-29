# 37M · When a single waveform tests the same action step on many modes

[Plain account](harmonics.md) · [Prior work](harmonics-protocol.md) · [Calculation and apparatus](harmonics-check.md)

## Statement and cost

Take $d$ optical modes in the [calibrated representation](latent.md) with coherent labels $z\in\mathbb C^d$, squared norm equal to mean input occupation, and an arbitrary fixed joint positive operator measurement as in [36X](mixing.md). One may instead use ordinary quantum optics. Choose an action standard $c>0$ in joule seconds independently of this test. Let $Y$ be a finite nonnegative reported total in units of $c$. For resolved energy meters a candidate would be $Y=\sum_k E_k/(c\omega_k)$ for angular frequencies $\omega_k>0$. The mathematical argument needs no resolved meters and by itself identifies only the total. The vacuum always reports zero.

Put $U=2^{-Y}$. For $j=1,2$, require

$$
F_j(z)=\mathbb E_z U^j=F_j(z/\sqrt2)^2 \tag{1}
$$

throughout a complex neighborhood of zero in **all** $d$ modes, using a balanced split of the whole wave against blank, two independent copies of the meter and phase-matched output waveforms. This is a strong apparatus law. Observations on a finite set of pulses alone do not establish it.

At one fixed positive brightness $\mu$, use coherent probes $\sqrt\mu v$ with unit vectors $v$ drawn from a known distribution. Assume $R=\mathbb E|v\rangle\langle v|$ has full rank on the single-excitation space. Use every trial to compute

$$
W=\mathbb E\left[U^2-e^{-\mu/4}U\right]. \tag{2}
$$

**Then $W\ge0$, and equality holds exactly when the reported observable is the sharp total occupation $N_{\rm tot}$ on the entire represented space.** Thus all single-excitation directions have one and the same step. There is no imposed diagonal, phase symmetry, calibrated variance or choice of basis for this meter. The presumed action unit enters the score and is tested, not predicted. The additional test after split calibration uses one pooled mean at one brightness.

## From the split to single-excitation matrices

Let $M_j=\int 2^{-jy}E(dy)$, and $A,B$ be their respective compressions to the single-excitation subspace. These are positive contractions. Just as in [37K](split-proof.md#short-proof), $M_j$ fixes vacuum. With $A_1=A,A_2=B$, the coherent score at amplitude $t v$ starts as $1+|t|^2\langle v,(A_j-I)v\rangle+O(|t|^3)$. Repeated use of (1) makes the response exactly $\exp\langle z,(A_j-I)z\rangle$ on the neighborhood. Multiplying by $e^{\|z\|^2}$ and comparing coefficients in all entries of $z,\bar z$ gives

$$
M_1=\Gamma(A),\qquad M_2=\Gamma(B),\qquad
\Gamma(S)=\bigoplus_{n\ge0}S^{\otimes_s n}.
$$

The last expression is the ordinary second quantization of a contraction, acting on each symmetric tensor power, with scalar one on vacuum. Indeed its unnormalized coherent expectation is the exponential series of $\langle z,Sz\rangle$. Equality of bounded operators follows on the full occupation basis. Consequently the formula holds even at the larger probe brightness. This conclusion need not hold if (1) is known only on a single orbit.

## Why errors cannot cancel in the pooled mean

In the single-excitation space define

$$
D=B-A+I/4=\int(2^{-y}-1/2)^2\,P_1E(dy)P_1\ge0
$$

with $P_1$ the projection onto that space. For a given direction let $x=\langle v,Av\rangle$ and $d_v=\langle v,Dv\rangle$. Equation (2) has expectation at that direction

$$
W(v)=e^{\mu(x-5/4)}\big[e^{\mu d_v}-1\big]\ge \mu e^{-5\mu/4}d_v. \tag{3}
$$

Individual trials can give either sign. Averaging gives $W\ge\mu e^{-5\mu/4}\operatorname{Tr}(RD)$. If $W=0$, full rank forces $D=0$. Every single-excitation state therefore gives the score $1/2$ with certainty. It follows that $A=I/2$ and $B=I/4$. The second quantization formulas now fix both moments on every sector to $2^{-n}$ and $4^{-n}$. Each sector has zero score variance, so reports exactly $n$. Positivity of each event and its complement fixes the projectors, including on superpositions. Conversely this observable gives equality by the ordinary Poisson formula. For the unwarped fundamental the same comparison follows from [37L](again-proof.md) if a step has already been calibrated there.

## Finite precision on the stated domain

Write $\rho=\lambda_{\min}(R)>0$. Under the exact split identities,

$$
\|D\|\le r=\frac{e^{5\mu/4}W}{\mu\rho}.
$$

This is a worst-direction mean squared error of the one-excitation score. The factor from this bound is smallest at $\mu=4/5$ with other terms fixed. It is not a complete optimization of statistical power.

For an arbitrary state in the $n$-excitation sector, the first two score moments coincide with those of a product of $n$ single-excitation scores measured on the symmetric tensor state. This follows from the two tensor formulas, without assuming independent marks in the device. Expand $\prod_i U_i-2^{-n}$ by replacing factors one at a time. Each term has an $L^2$ norm at most $2^{-k}\sqrt r$ if $k$ factors have already been replaced by $1/2$, since the others are bounded by one. The triangle inequality bounds the squared error by $4(1-2^{-n})^2r$. A deviation of at least $\delta>0$ in the reported total from $n$ costs at least $4^{-n}(1-2^{-\delta})^2$ in squared score. Divide to bound its probability, clipping at one. The guarantee deteriorates exponentially at large occupation. It is a sector statement. The exact theorem also covers coherent superpositions.

If separately certified errors bound the operator norm of $M_j-\Gamma(A_j)$ by $\epsilon_j$, use $W+\epsilon_2+e^{-\mu/4}\epsilon_1$ in $r$ and add $\epsilon_2+2^{1-n}\epsilon_1$ to the squared-error bound. It suffices for these bounds to apply on the relevant tested inputs and sectors. A small residual on a finite splitter grid does not imply such a norm bound.

## How the time boundary supplies a family of test pulses

For the [minimum sheet](clock-proof.md), retime the primitive of a fundamental by $M_b(\zeta)=(\zeta-b)/(1-b\zeta)$ on the unit circle, $0<b<1$. Omitting the constant, its analytic coefficients are $(1-b^2)b^{k-1}$ for $k\ge1$. Action shares in that normalization are

$$
p_k=k(1-b^2)^2 b^{2(k-1)},\qquad \sum_{k\ge1}p_k=1.
$$

Take the first $d$ modes, physically filter out the others and renormalize their action shares to $q$. A time origin $\theta$ prepares $v_k(\theta)=\sqrt{q_k}e^{ik\theta}$. Continuous uniform $\theta$, or just $d$ equally spaced origins for harmonics $1,\ldots,d$, gives $R=\operatorname{diag}(q)$. This uses one mode per harmonic. Coincident frequencies leave orthogonal directions untested. The normalized coordinate rule itself relies on a calibration of coherent amplitude against the boundary action norm.

**The disk shape is sufficient and unnecessary.** Any nonzero set of weights works with this orbit. Equal shares maximize the smallest eigenvalue $1/d$ by the trace constraint. A distorted clock supplies a geometric interpretation but loses sensitivity in weakly occupied colors. This test involves preparing different pulses. The energy can change under retiming. Neither a conservative apparatus implementing that change nor an extra spacetime direction follows.

## Can one drop the second split law?

Assume only the first law so $M_1=\Gamma(A)$. Operator positivity gives $M_2\ge M_1^2=\Gamma(A^2)$, by a measurement dilation or by integrating the square in the usual operator noise inequality. The same lower bound (3) now holds with $D$ replaced by $(A-I/2)^2$. Exact equality with full-rank $R$ forces $A=I/2$ and removes measurement noise on the support of the **full probe mixture**. Independent phase randomization of all nonzero harmonic amplitudes makes that mixture diagonal with strictly positive weights on all occupation patterns, so one split law then suffices.

A common time origin fails this stronger support test. For example the states with one excitation each at harmonics 1 and 3 and two at harmonic 2 have the same angular frequency. In their two-dimensional span every shifted pulse points along the same vector, proportional to $(\sqrt{2q_1q_3},q_2)$. On the perpendicular vector alone replace the usual score $1/4$ by $1/8$ or $1/2$ with probabilities $2/3$ and $1/3$. The mean stays $1/4$. The second moment increases by $1/32$ there. All common shifts still pass (2) and the first split law. The second law cannot hold on the whole neighborhood. This example shows why the finite-rank condition sufficient with both laws is weaker than the support needed for the one-law shortcut.

## Limits on the physical conclusion

Crossing two labels after forming the correct total leaves (2) unchanged. If the energy ports act independently with blank responses zero and $Y=\sum E_k/(c\omega_k)$, testing their single-mode restrictions fixes each local energy to $c\omega_k n_k$ and their product fixes the joint law. Without locality total correctness does not entail those assignments. Without an independently calibrated conversion to joules this is a statement about reports. The test says nothing about storage, work, collapse or a universal constant for other families of frequencies or physical systems.
