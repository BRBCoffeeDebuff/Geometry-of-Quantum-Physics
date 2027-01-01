# 77F · Three averages and a common increment

[Index](README.md) · [Prior work and test design](threescores-protocol.md) · [Program](threescores.py) · [Data](threescores-data.csv) · [Checks](threescores-checks.csv) · [Samples](threescores-samples.csv) · [Control](threescores-controls.csv) · [Weak inputs](threescores-weak.csv) · [Trials](threescores-trials.csv) · [Replay](README.md#replay)

**The meter may give any nonnegative reading. We need no list of photon states and no way of recognizing a perfectly empty pulse.** Give two independent copies of it the same wave turned to two phases a quarter cycle apart. Add the readings. For each sum $Y$ write down $x=2^{-Y/J_*}$, with $J_*$ a reference amount. Average $x,x^2,x^3$ over launches. These bounded numbers can distinguish meters that pay in one size from many that pay in several.

There is a price. We must already know that mixing any two wave inputs preserves the **distribution of the sum** of the two independent reports. We can then use the three averages to decide whether one positive increment suffices at **every** phase and brightness. This is a theorem about the distribution of the reports. It leaves open what the detector physically stores.

![The first two averages coincide for one and two jump sizes. A second meter with smoothly changing readings agrees with all three but fails the full splitting rule.](threescores.png)

The right panel shows the catch. At unit strength a meter can report either 0.07780 or 1.73653 in reference units, with probabilities about 47% and 53%. It reproduces all three averages of a meter reporting whole numbers. It can keep doing this at every brightness, including after a mixer. A check of just these three quantities cannot also certify the required distribution law.

## From a mixer to a quadratic response

Use two real quadratures $z\in\mathbb R^2$, written as a complex number when convenient. Assume a weakly continuous law of finite $Y_z\ge0$, $Y_0=0$ almost surely. Require for all $z,w$ that
$$
 Y_z+Y'_w\ \overset{d}=\ Y_{(z+w)/\sqrt2}+Y'_{(z-w)/\sqrt2},
$$
with independent readings on each side. These are different experiments, with no assumption of matching individual outcomes between them. The same calibrated mixer acts on the labels. Independence can be implemented with freshly prepared pulses in separate runs if the output labels completely specify the local preparations. Hidden shared randomness needs separate tests.

For $s>0$ write $F_s(z)=-\log\mathbb E e^{-sY_z}$. It is continuous, finite and nonnegative. The blank case gives $F_s(z)=2F_s(z/\sqrt2)$. Independence and the mixer give
$$
 F_s(z+w)+F_s(z-w)=2F_s(z)+2F_s(w).
$$
So $F_s$ is a positive semidefinite real quadratic form. Indeed it is even and polarization $[F_s(z+w)-F_s(z-w)]/4$ is symmetric and satisfies the midpoint equation in each argument by the displayed identity. Continuity and zero at the origin give bilinearity. Its diagonal is $F_s$. No isotropy or complex Hilbert state is assumed.

In each direction the laws of $Y_{\sqrt t z}$ therefore form a continuous convolution semigroup in $t\ge0$ by uniqueness of Laplace transforms. The [standard subordinator formula, Eq. (4.6)](https://arxiv.org/pdf/math/0602091#page=6) gives
$$
 F_s(z)=b_z s+\int_{(0,\infty)}(1-e^{-sy})\,\Lambda_z(dy),\qquad
 b_z\ge0,\quad\int(1\wedge y)\Lambda_z(dy)<\infty
$$
in fixed units. There is no killing term because the reading is finite. This probability representation permits a continuous drift and infinitely many small jumps. It assumes no finite mean. No literal process of arriving particles is inferred.

## A single pair covers all directions

Fix $s=\log 2/J_*$ in reciprocal meter units, and set
$$
 a_z=F_s(z),\quad b'_z=F_{2s}(z)-F_s(z),\quad c_z=F_{3s}(z)-F_{2s}(z).
$$
These are the zeroth, first and second moments of a positive measure $M_z$ on $[0,1]$. Put mass $sb_z$ at one, and map $(1-e^{-sy})\Lambda_z(dy)$ to $x=e^{-sy}$. In particular for every real $r$,
$$
 W_z(r)=c_z-2r b'_z+r^2 a_z=\int(x-r)^2\,dM_z(x)\ge0 .
$$
This variance calculation is the elementary single-atom case of moment rigidity. The extra observation is that $W_z(r)$ is a **positive quadratic form in the physical quadratures**.

For orthonormal launches $e_1,e_2$, use $Y=Y_{e_1}+Y'_{e_2}$ and form $a,b',c$ from the three pooled averages by taking negative logs and successive differences, starting with zero. Each is the sum of the corresponding two single-input quantities. Assume $a>0$ and compute $r=b'/a$. Then

* If $ac=(b')^2$ and $0<r<1$, the trace of the positive form $W(r)$ vanishes. Consequently every $M_z$ is supported on $r$, all drifts vanish and all jumps have the common size $J=-\log(r)/s$. Thus
$$
 \boxed{Y_z\ \overset{d}=J\,\operatorname{Poisson}\!\left(a_z/(1-r)\right)\quad\text{for all }z.}
$$
The converse follows by substitution. Two independent spanning directions also suffice since their nonnegative contributions must vanish separately.
* At $r=1$ with equality the same argument gives pure deterministic drift. At $a=0$ all reports vanish. No nonzero finite reading family in this class gives $r=0$. If phase rotation leaves the response unchanged, $a_z$ is proportional to $|z|^2$. The transfer law alone permits anisotropy.
* For an approximate comparison, for any unit vector $z$ and any $\epsilon>0$, the mass of $M_z$ with $|x-r|\ge\epsilon$ is at most $(c-2rb'+r^2a)/\epsilon^2$ by the trace bound. This weights small payments by $1-e^{-sy}$. It does not bound their unweighted number or the mean energy of rare very large payments. Use upper and lower confidence bounds on the actual score means before taking logarithms. A negative estimated variance may reflect noise or a failed premise.

## Trying to break the argument

**Two scores.** At unit pooled strength, one jump of reference size per Poisson mean one gives averages $e^{-1/2},e^{-3/4},e^{-7/8}$. Alternatively take independent Poisson numbers of jumps with $x=.1,.9$ at respective rates $.25/(1-x)$. Their weighted measure has equal masses .25, mean after normalization .5 and variance .16. The first two averages agree exactly, while the third drops from .416862 to .384812. Both models preserve the full mixer law when all rates scale with $|z|^2/2$. A gamma law with this shape parameter and unit scale also passes splitting with continuous positive readings and fails the one-size test. A device paying one unit on the real quadrature and two on the imaginary passes a real-only test.

**Only three comparisons at the splitter.** Let $t=|z|^2/2$ and $m_j=\exp[t(2^{-j}-1)]$. For $t>0$ use the two-node [Gaussian quadrature](https://dlmf.nist.gov/3.5#v) for the distribution of $2^{-\operatorname{Poisson}(t)}$. In the basis $1,(x-m_1)/\sqrt v$ with $v=m_2-m_1^2$, multiplication by $x$ compresses to
$$
 \begin{pmatrix}m_1&\sqrt v\\\sqrt v&(m_3-2m_1m_2+m_1^3)/v\end{pmatrix}.
$$
Use its eigenvalues as scores, with probabilities given by squared first coordinates of the eigenvectors. Both lie strictly between zero and one since the underlying infinite support gives positive expectations of both $x$ and $1-x$ against every nonzero squared linear polynomial. The first entries of powers one through three reproduce $m_1,m_2,m_3$ directly. Return $-\log_2 x$ in reference units. The law is continuous down to blank since $m_1\to1$. This reproduces all three scores of every input and summed pair. The [fourth score](threescores-controls.csv) for a unit pulse minus that of two independent half pulses differs by $-.002681$.

**Shared scale.** Draw a common fair choice of step .5 or 1.5 on both arms. Conditional on it use independent Poisson counts with the usual rates. Summed histograms are still invariant but the product of the marginal transforms fails. The proof would be applying the logarithm to the wrong quantity.

## One feasible distinction, with calibration still required

For the [registered comparison](threescores-protocol.md) the target step and pooled rate are fixed independently. Use 30,000 fresh pairs. Record both amounts, then for the third score mark a one if a fresh uniform random number is below it and zero otherwise. A missing report gives zero. Independent repeated launches and a joint .001 calibration risk must cover source power, phase, background, gain, dead time, losses and the .002 absolute mean bias budget. Reject the specified unit-rate model below a fraction .40413219, using the [unrounded cut](threescores-trials.csv). Hoeffding's one-sided sampling risk is .001. Under the two-size alternative the miss bound is below $1.53\times10^{-8}$ before calibration failure. This one decision cannot test the full distribution premise or exclude all other alternatives.

For an energy meter $J_*$ here is in joules. At a single frequency $\omega$, dividing by $\omega$ gives action units. The theorem never fixes that conversion across frequencies or proves that the meter measures the field's energy. An ideal quantum coherent pulse with an ideal energy measurement gives the fixed Poisson law immediately. Classical waves plus a Poisson response in the reader can give identical reports. Deterministic classical calorimetry gives drift. Distinguishing these mechanisms requires more than aggregate readings.

Run **python3 LocalExchange/threescores.py** in the [replay environment](README.md#replay), seed 77006. [Exact scores](threescores-data.csv), [independently simulated mixer arms](threescores-samples.csv), [Poisson sums and Laguerre quadrature](threescores-checks.csv), [small-input limits](threescores-weak.csv), and 50,000 simulated campaigns are separate checks. There are no laboratory results. Next seek a finite comparison that can replace the full histogram premise without a trusted zero bin.
