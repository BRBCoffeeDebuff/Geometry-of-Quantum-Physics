# 71S · Two ways to push the same field

[Index](README.md) · [Prior work and test design](twokicks-protocol.md) · [Program](twokicks.py) · [Data](twokicks-data.csv) · [Risks](twokicks-risk.csv) · [Trials](twokicks-trials.csv) · [Replay](README.md#replay)

**A gentle push and a change of stiffness can expose a fluctuation that two moving waves share.** Suppose the same hidden factor affects both fields throughout a run. A linear push weights the responding runs once by that factor. A particular quadratic push weights them twice. The second measurement gives more influence to large values.

For equal chances of factors .5 and 1.5, our two energy conversions are **1.25 and 1.40** in common reference units. Nothing in this comparison requires the energy of empty space. There are also two important ways to fool it. A completely silent part of the preparation is invisible in both averages. And a control that adjusts its strength to the hidden factor can erase the gap.

![Different excess energy ratios in a thermal oscillator example and the failure for a zero sector](twokicks.png)

## Why a moving boundary enters

Draw a plane to the left of a localized pulse. Consider the spacetime wedge $W_b=\{x^1>b+|t|\}$, using $c=1$. Place a second parallel edge at $b+d$, $d>0$, so the pulse operation U is entirely inside **both** wedges. Let $S_b$ be the relative entropy of the excited state versus vacuum when observations are restricted to $W_b$. Relative entropy quantifies distinguishability using an entire set of possible measurements. A single entropy value is not the reading of a field probe.

By the [known modular identities](twokicks-protocol.md),
$$
G(U):=\frac{S_b-S_{b+d}}{2\pi d}=\langle U\Omega,K U\Omega\rangle,
$$
where K is the nonnegative generator of time translation with vacuum value zero. Restoring units multiplies the spatial slope by c for an angular-frequency generator. Thus an energy divided by G has units of action.

Here is the precise use of those identities. Use the ordinary free Maxwell wedge algebra in each positive sector, with a direct integral including the central labels, and a trivial vacuum sector at zero if present. The vacuum is cyclic and separating in that algebra. Tomita conjugation on the dense algebra vectors acts fiber by fiber, so its closed modular operators do also. Equivalently apply the relative entropy formula conditionally and integrate with the unchanged weights. No information term for changing the classical label distribution occurs. This assumes a sharp sector model, beyond [polynomial moments](onecenter.md).

For a unitary in a wedge, the relative entropy with the excited state first is $-\langle U\Omega,\log\Delta_b\, U\Omega\rangle$ by the local unitary formula and invariance under conjugation. Bisognano–Wichmann identifies $-\log\Delta_b$ with $2\pi$ times the boost generator about b. The two boost vector fields differ by $d\partial_t$ with this orientation. Translation covariance gives the corresponding generator difference on smooth vectors. This proves the displayed slope for the packets below. It need not hold after the moving edge crosses their support.

## Two operations with the same field and spatial profile

Keep [71P's calibrated free-field charge](vacuumzero.md), $H=A V K$, $A=\lambda a>0$, after removing the vacuum energy within each sector. Let $m_j=\mathbb E[V^j]$, $m_1=1$, with the finite moments of 70W. The nonnegative label V is conserved by the operations. The same result applies to excesses above an unchanged finite reference. Choose one real, smooth compactly smeared Maxwell field X inside the smaller wedge, normalized at $v=1$ to unit vacuum variance. In sector v it is
$$
 X_v=\sqrt v\,q,\qquad q=a(h)+a^\dagger(h),\qquad \|h\|=1 .
$$
Here $a(h)$ denotes the annihilation operator of the normalized packet h. Its mean one-particle angular frequency is $k_h>0$. Use the two unitaries
$$
U_L=e^{isX},\qquad U_Q=e^{itX^2/2},\qquad st\ne0 .
$$
The square is of **one smeared operator**. Both functions are bounded local unitaries by spectral calculus. Implementing them with a causal laboratory device is a separate control problem. In particular an arbitrarily programmed square of a spacetime integral is not an instantaneous point interaction.

The commutator $[a(h),q]=1$ gives
$$
U_L^* a(h) U_L=a(h)+is\sqrt v,\qquad
U_Q^* a(h) U_Q=a(h)+itv q .
$$
The series terminate at first order. These identities also follow by differentiating the phase in the quadrature representation on Schwartz vectors. All orthogonal modes stay empty. The excited mean occupation is $s^2v$ or $t^2v^2$ since $a(h)\Omega=0$ and $\|q\Omega\|=1$. Expectation of a second-quantized one-body generator in a one-packet state is its one-particle expectation times the mean occupation. Smooth compact smearing gives finite one-particle generator norms. On n copies the generator norm on $h^{\otimes n}$ is at most n times that one-particle norm. The coherent and sheared Gaussian occupations have second moments polynomially bounded in v, so the generator calculations extend to the mixture by the moment assumptions.

| Operation | G from the wedge slope | Excess energy E | Ratio E/G |
|---|---|---|---|
| Linear | $s^2 k_h m_1$ | $A s^2 k_h m_2$ | $A m_2/m_1$ |
| Quadratic | $t^2 k_h m_2$ | $A t^2 k_h m_3$ | $A m_3/m_2$ |

## What equality establishes

Use the probability with density $v/m_1$ relative to the initial law and call it $\nu$. The exact fractional excess is
$$
\frac{(E/G)_Q}{(E/G)_L}-1=\frac{m_1m_3}{m_2^2}-1
=\frac{\mathrm{Var}_\nu(V)}{(\mathbb E_\nu V)^2}\ge0 .
$$
Thus one common conversion for these two drives forces **one positive value** of V. With strictly positive labels this gives $V=1$. If zero is permitted the law can instead have mass $1-1/b$ at zero and $1/b$ at $b\ge1$. At $b=2$ both ratios are $2A$. Neither a good match nor a small gap controls an invisible low-gain population without more assumptions. The identity is the usual moment inequality. Geometry supplies an independent definition of G in the assumed field theory.

Changing the quadratic strength to $t/\sqrt v$ on positive sectors makes its generator response proportional to v, and the two conversions coincide even for .5 and 1.5. A controller with an unknown gain cannot establish the hypothesis. A common variable electronic gain in a classical randomized device can produce the same weighted averages. No new quantum prediction follows from this analogue.

## Reproduction and the measurement cost

The [finite check](twokicks-data.csv) uses an oscillator at inverse dimensionless temperature 2. Each sector starts with the same Gibbs occupation probabilities $p_i$. Under a gate U its relative entropy to that state is $\sum_{ij}p_i|U_{ji}|^2\log(p_i/p_j)$. This equals twice the excess occupation. We check it against the final density matrix. Here $\langle q^2\rangle=C=\coth(1)$, so the quadratic strength is $.45/\sqrt C$ to match a .45 displacement in the reference oscillator. The zero sector has no drive. At cutoff 10 its partner at v=2 gives a normalized energy error .133 in the mixture. At 160 the largest error across the registered examples is below $2\times10^{-14}$. This tests the oscillator algebra. It cannot verify a continuum modular theorem.

A prospective **mean-only** comparison requires independent calibrations of physical energy and the time generator. In the simulation a joint transition from i to j gives normalized $g=(j-i)/.45^2$ and $e=vg$ in reference units. The energy calibration is supplied to the simulator. If a real device already reads both increments jointly and accurately, their ratio on each nonzero transition is more informative. Directly setting $e=vg$ using an assumed hidden v would be circular in an experiment. No operational reconstruction of full wedge relative entropy is assumed available.

For the [registered comparison](twokicks-protocol.md), let r be a true ratio of means for a drive. With 200,000 independent launches per block the probability of a bad block is bounded by
$$
p\le\frac{64}{200000(.90-.005-.8)^2}
 +\frac{16}{200000(.035\cdot.8-.005)^2}<.187 .
$$
Indeed Chebyshev bounds a denominator below .8 and a mean residual $e-rg$ of magnitude above $.035\cdot.8$. A good block has ratio error at most .035. Take the median of 31 independent block ratios for each drive, counting undefined ratios as bad. A union bound using the [binomial tail](twokicks-risk.csv) for at least 16 bad blocks gives risk below .000074. Reject equal ratios above a quadratic-minus-linear difference of .075. With both median errors controlled this also detects the .15 alternative. Include independent apparatus bounds on control drift, missed launches, variances and biases. The design needs **6.2 million launches per drive** under these conservative assumptions. The smaller simulation does not meet this guarantee. [Simulated difference](twokicks-trials.csv) .15239, seed 71019.

**Decision.** This is a conditional test of one conversion without a raw vacuum reading. The conventional number-operator calculation is shorter than the wedge derivation. The latter explains why moving a boundary can supply the generator in principle. It does not derive a gravitational area law, an operational energy meter or an individual detection event. The next thing to challenge is whether a physical source holds the coefficients of these two generators fixed.
