# 83I · What one turn costs on vacuum

[Index](README.md) · [Prior work and test design](turnnoise-protocol.md) · [Program](turnnoise.py) · [Data](turnnoise-data.csv) · [Covariance](turnnoise-gram.csv) · [Pairs](turnnoise-pairs.csv) · [Swap](turnnoise-flip.csv) · [Counters](turnnoise-trials.csv) · [Replay](README.md#replay)

**A turn can force an average of at least one photon and still often give none.** A classical device can rotate two zero signals all day and produce zero. Now require a quantum device to reproduce how the same rotation acts on small signals. For one particularly simple turn, the device has to reverse the sense of rotation in exactly one oscillator. It cannot do that quietly. The familiar minimum-noise amplifier emits one photon on average with the input blocked. Half the launches are empty.

![Two controllers with the same turn number and integrated squared speed have different noise costs. The same minimum mean of one photon can have two different count distributions under a weak calibration.](turnnoise.png)

There is a stronger geometric result. Separate a drawing of the two channel amplitudes into clockwise and counterclockwise frequency components. Find the independent directions that the control mixes from one side to the other. If the amplitude fractions crossing are $s_1,s_2,\ldots$, the **least mean emission is their sum**. The familiar squared-slope cost measures the sum of their squares in suitable units. The two give 1.72 and 1.2592 for the same example. A partial crossing matters more than the squared estimate suggests.

This argument **uses** ordinary quantum oscillators, vacuum fluctuations and a calibrated action unit. It does not explain why nature has them. The control is active. Its pump supplies the emitted energy.

## Source, apparatus and scope

Use [83G](turngain.md) with two real filtered histories $q_1,q_2$ and classical action $\int(q_1^2+q_2^2)dt$. On the drawing $g=q_1+iq_2$ the multiplication $Xg=u(t)g$ with $|u|=1$ is orthogonal over the reals. The use of $i$ in the drawing joins **two channels**. The canonical quarter turn on **each** real channel is a Hilbert transform. This distinction is crucial.

Put one bosonic oscillator on each orthonormal positive-frequency wave packet per rail, with canonical axes $R=(Q_1,P_1,\ldots)$, commutators $[R_i,R_j]=i\Omega_{ij}$ and vacuum covariance $I/2$. Choose axes so the mean displacements in real coordinates are $\sqrt{2/\hbar}\,q$ and the vacuum-subtracted number of a coherent pulse is $\mathcal A/\hbar$. On the drawing $\Omega$ is $i(2P-I)$ up to sign, $P$ the projection on $\omega>0$. Either convention gives the same absolute costs. The two signs here are frequencies of $g$. Each physical real rail still has the usual reality relation.

Let $V$ be a deterministic channel's isometry into the output and an arbitrary environment. Let $\psi=V|0\rangle$ and let $\Pi_1$ project onto the images of the entire one-photon input subspace. Prescribe the first-order response
$$
 \Pi_1 R_i\psi=V\sum_j X_{ij}R_j|0\rangle .
 \tag{1}
$$
This fixes both transition amplitudes, measurable by the [four phases of 36I](../OpticalStates/emission-proof.md#a-finite-repair). Equivalently use linear response about vacuum with the local occupation bound in that note. It is much weaker than requiring a noiseless unitary. We may impose zero mean on vacuum as well. No success conditioning or preparation label. For the proof we allow operations on complete packets. Causal real-time synthesis, finite bandwidth and the ancilla preparation remain distinct engineering questions.

## Exact lower bound over all channels

Write $\Delta=\Omega-X\Omega X^T$. The least mean total number measured on vacuum is
$$
 \boxed{\displaystyle N_*=\tfrac14\operatorname{Tr}_{\mathbb R}|\Delta|
 =\|P-uPu^*\|_1=\|[P,u]\|_1=\sum_j s_j .}
 \tag{2}
$$
Here $s_j$ are the singular values from the two off-diagonal blocks $Pu(1-P)$ and $(1-P)uP$ together. The complex trace norm counts each once. This is a claim for orthogonal $X$. An attenuated transfer has different constraints.

**Lower bound.** The Gram matrix of $(I-\Pi_1)R_i\psi$ is $Y+i\Delta/2$ with $Y$ real symmetric. Indeed before the projection the real part is the uncentered second moment. The removed Gram matrix is $X(I+i\Omega)X^T/2$, by (1). Thus $Y$ is the output real second moment minus $I/2$. Its real quadratic form is nonnegative. The number is $\operatorname{Tr}_{\mathbb R}Y/2$ after pairing the canonical axes. In any real orthonormal plane where $\Delta$ has skew block of size $d$, positivity implies
$$
 Y_{11}Y_{22}\ge Y_{12}^2+d^2/4,\qquad Y_{11}+Y_{22}\ge |d|.
$$
Summing gives the first bound. If the mean is finite, $Y$ is positive trace class and $-2Y\le i\Delta\le2Y$ on complexified quadratures. Testing finite orthonormal systems, or factoring through $Y^{1/2}$, makes $\Delta$ trace class. An infinite trace norm therefore excludes finite mean. In the drawing $\Delta$ is $\pm 2i(P-uPu^*)$ and realification doubles the trace. Multiplying by the unitary $u$ on the right gives the commutator. Its two parts have orthogonal inputs and outputs.

**Attainment.** Set $Y=|\Delta|/2$. The residual Gram matrix is positive on each skew block. This is precisely the Gaussian channel condition in [the screen](turnnoise-protocol.md) with vacuum variance $1/2$. The channel sends means to $X$ times the input and covariances to $X V_{\rm in}X^T+Y$, achieving (2) even with exact means on all finite-energy coherent states. For clarity about infinitely many modes, $|\Delta|$ commutes with both $\Omega$ and $X\Omega X^T$, since both square to $-I$ and the square of their difference commutes with each. Split the output into nonzero finite-dimensional eigenspaces of $|\Delta|$ and its kernel. Pull the split back by $X^T$ for inputs. These are canonical mode subspaces on the respective sides. Use the finite Gaussian construction on each nonzero block and a passive identification on the kernel. For summable $s_j$, the vacuum outputs outside any growing finite list have total mean tending to zero. Their joint vacuum failure is at most that mean. Finite products on inputs exciting finitely many blocks therefore converge in trace norm with the remaining outputs filled by vacuum. Extend from these dense finite-mode inputs by trace-norm contraction, also with every finite reference system. This yields a normal channel. The gain on general one-particle directions follows by the block formula. For the rational examples only finitely many nontrivial modes occur.

For this attaining Gaussian device the vacuum output is a product of thermal modes with mean occupations $s_j$. Indeed $Y$ commutes with $\Omega$, so diagonalization in a passive mode basis gives quadrature variances $1/2+s_j$. In particular
$$
 \mathbb E z^N=\prod_j(1+s_j(1-z))^{-1}.
 \tag{3}
$$
So far only (2) is a universal minimum. A covariance lower bound does not fix the full output law.

## Why a boundary cost reappears

Let $u$ be a smooth loop on the compactified line, $b=u-u(\infty)$ and $w$ its winding with the orientation of [83G](turngain.md). Each crossing block in the frequency representation has kernel $\hat b(\omega-\nu)/(2\pi)$ between opposite half lines. For fixed frequency difference the available interval has length equal to its absolute value. Hence
$$
 \sum_j s_j^2=\frac1{(2\pi)^2}\int|\xi|\,|\hat b(\xi)|^2d\xi
 =\frac{\mathcal D(b)}{2\pi}\ \ge |w| .
$$
The signed difference of the squared norms of the two blocks is $w$ by the degree formula. As $s_j\le1$,
$$
 N_*\ge\mathcal D(b)/(2\pi)\ge|w| .
$$
The first inequality is strict for any partial crossing. For compactly supported changes in 83G the middle expression is half the leading classical gain coefficient. The extension does part of the calculation. The commutation relations supply the stricter price. Smoothness on the circle gives summable singular values since a harmonic of order $k$ contributes $|k|$ unit crossings before multiplication by its Fourier coefficient.

### Same winding and integrated squared angular speed

Put $z=(t-i)/(t+i)=e^{i\theta}$ with $\theta$ increasing. The map $f(z)\mapsto f(z(t))/[\sqrt\pi(t+i)]$ is unitary from the circle with normalized measure to the line. It takes powers $z^j$ for $j\ge0$ onto positive frequencies and the rest onto negative frequencies. This follows by locating the poles in each half-plane, using orthogonality and completeness. It intertwines multiplication. This is just a way to compute the singular values. The physical axes remain the wave packets above.

Adapt [32O's electronic drives](../Receivers/leviton-proof.md) to
$$
 u_A=B_a(z)=\frac{z-a}{1-\bar a z},\qquad
 u_B=z^2\overline{B_a(z)},\qquad a=ir,\quad 0\le r<1 .
$$
Both wind once. Their circular angular speeds are $p=(1-r^2)/|z-a|^2$ and $2-p$. Because $d\theta/dt=1-\cos\theta$ and $p$ depends only on $\sin\theta$, the $\cos\theta$ terms in both line integrals vanish. The Poisson series gives mean $p=1$ and mean $p^2=(1+r^2)/(1-r^2)$. Thus both integrated squared speeds in physical time are $2\pi(1+r^2)/(1-r^2)$. This comparison does not assert equal pump energy. At $r=0.3$ even the second angle never reverses since $\max p<2$.

For A the only nonzero crossing has singular value 1 by the geometric Fourier series. For B the negative block has entries proportional to $a^{i+j+2}(1-r^2)$ on $i,j\ge0$, up to phase convention. It has one singular value $r^2$. To see what the other block contributes, write $Q=uPu^*$. The squares of the two blocks have output operators $P(I-Q)P$ and $(I-P)Q(I-P)$. The off-diagonal part of $Q$ intertwines their eigenspaces at any eigenvalue $\lambda$ strictly between zero and one, with norm factor $\sqrt{\lambda(1-\lambda)}$ by $Q^2=Q$. Thus the other block also contains $r^2$ and by the signed difference exactly one additional unit singular value. At $r=0$ the two maps coincide. Consequently

| Waveform | Crossing amplitudes | Boundary cost divided by $2\pi$ | Minimum mean | Gaussian probability of zero |
|---|---|---:|---:|---:|
| A | $1$ | $1$ | $1$ | $1/2$ |
| B | $1,r^2,r^2$ | $1+2r^4$ | $1+2r^2$ | $1/[2(1+r^2)^2]$ |

For $r=0.6$ this gives 1 versus 1.72, and for the held-back $0.45$ it gives 1 versus 1.405. Both have the same value of the topological integer. A filled fermion sea has an entirely different interpretation of the same crossings. The directed **net** transfer in 32O is certain under its sea assumptions.

## What a single turn lets the detector say

For A one real canonical plane flips orientation and all other modes are passive after matching input and output bases. On that plane the prescribed field is conjugation. A known realization is $b=a^\dagger+\sqrt2\,e$ with an independent vacuum mode $e$ and a pump. The commutator is $-1+2=1$. Its vacuum count has $\Pr(N=n)=2^{-n-1}$. A separate simulation exponentiates the two-mode pair generator from vacuum at squeezing parameter $\operatorname{arsinh}1$ and traces the other arm. With four pair levels the computed mean is only 0.8882. With 32 it agrees within $10^{-8}$.

A device swapping $|0\rangle$ and $|1\rangle$ on the same mode and leaving the remaining levels unchanged also passes (1) and attains mean 1. It emits **exactly one** on vacuum. But it gives $\langle V2|b|V1\rangle=0$ instead of $\sqrt2$. More generally if vacuum gives exactly one on this conjugated mode and the first conjugate matrix element is one, Cauchy–Schwarz forces $V|1\rangle=bV|0\rangle$. The latter is empty on this mode, so the next conjugate matrix element vanishes. Exact conjugation of the mean on the full number ladder excludes deterministic one-photon emission. This leaves open how close the probability can get to one.

### Controls and an instrument

The [spectra](turnnoise-data.csv) use the Fourier transform of the actual two drawings and singular values of two truncated Hankel matrices. At $r=0.8$ an eight-row crossing misses the clean unit by 0.02815. A 128-row version and independent angle refinement recover the displayed formulas within $10^{-8}$, including the squared speed at 524,288 samples. The reverse turn reverses the signed index. At $r=.01$ the mixed increment in mean is .0002 against the squared increment .00000002. The [finite physicality test](turnnoise-gram.csv) rotates two frequency directions by a principal angle. In that block using $s^2$ in place of $s$ as added variance gives a residual Gram eigenvalue $s^2-s<0$. The [pair simulation](turnnoise-pairs.csv) and [swap](turnnoise-flip.csv) use Fock matrices independently. No random data are used.

A prospective comparison uses vacuum, one calibrated mode of the clean turn and a balanced splitter with two identical threshold counters after the active gate. Match the mode by independent coherent probing, reset both counters before each pulse, include all gates and use the same coincidence window for both. With independent detection efficiency $\eta=.8$ including transmission, independent dark probability $d=.001$ per counter and generating function $G$, neither clicks with probability $p_{00}=(1-d)^2G(1-\eta)$. Exactly one clicks with probability $2[(1-d)G(1-\eta/2)-p_{00}]$ and the remaining probability is coincidence.

| Output law | Neither | One counter | Both |
|---|---:|---:|---:|
| Gaussian clean | .554445 | .318253 | .127302 |
| Exactly one | .199600 | .799600 | .000800 |
| Classical blank with dark events | .998001 | .001998 | .000001 |

For one primary comparison use 256 independently reset trials. If the total absolute coincidence bias including stray light, input contamination, unequal efficiency, dead time, missed gates, afterpulsing and out-of-window energy is independently bounded by .003, reject the exact-one model at 15 or more coincidences. Its upper binomial tail is below $1.5\times10^{-13}$. The Gaussian device clears this cutoff with probability above .9998. Fewer than 15 would challenge that specific Gaussian implementation at the same calibration. The other waveforms are diagnostics. Unresolved or lost trials must be covered by the bias allowance, never silently removed. This is an illustrative discriminator between two devices. It cannot by itself test a lower bound on an unbounded mean. Neither device is a prediction outside quantum mechanics.

## Decision

The picture of crossing directions computes the emission cost without designing a controller. At the same time it explains why a topological integer misses the count law. Preparing a quantum vacuum and a unit-gain conjugator already presupposes more physics than the original classical phase model. Test next whether matching the entire field response on top of the minimum mean forces a recognizable count law without assuming Gaussian noise.
