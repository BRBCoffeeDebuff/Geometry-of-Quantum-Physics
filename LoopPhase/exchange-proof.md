# 29I · Reconstructing a vector from reversal tests

[Reader's guide](exchange.md) · [Prior results](exchange-protocol.md) · [Implementation](exchange.py)

For a given proposed transfer, the test compares average energy changes and the relative frequencies of forward and reversed reports. It can fail even for a perfectly stable apparatus if a relevant thermal degree of freedom has been left out.

## 1. What is being reversed?

Use energy units fixed by an independent balance. Write $\beta=(\beta_S,\beta_A,\beta_B)$ for three inverse temperatures, each in reciprocal energy units. Start and end decoupled with the same local Hamiltonians. Prepare a product Gibbs ensemble at the start of **each** direction. Let $x,y$ specify full endpoint microstates, with energy vectors $E_x,E_y$ and change $Q=E_y-E_x$ positive for a gain. Include any label z with matching time-reversed label $\bar z$. Prescribe reported changes $r(z)$ before testing, with $r(\bar z)=-r(z)$.

Assume the conditional transition law for $(y,z)$ given x in the forward protocol equals that for $(\bar x,\bar z)$ given $\bar y$ in the reverse protocol, including any measurement operations. Time reversal preserves the endpoint energies. The microscopic laws, report map and reachable support must be shared between temperature settings. A signed function of endpoint tags automatically has this pairing if the underlying transition is reversible. A measurement made during the transfer needs separate justification.

For the forward path law F and reversed path law R written in forward coordinates,

$$
\frac{dF}{dR}(x,y,z)=\exp[\beta\cdot Q]=e^\Sigma .
$$

Indeed, the conditional transition factors cancel and the ratio of initial Gibbs weights is $e^{-\beta\cdot E_x+\beta\cdot E_y}$. This is the fixed-Hamiltonian energy-only case of [Andrieux et al., Eq. (28)](exchange-protocol.md). A quantum realization uses initial and final projective energies with degeneracies resolved in time-reversed bases, and reverse unitary $\Theta U^\dagger\Theta^{-1}$. For spinless real endpoint bases this is $U^{\mathsf T}$. The formulas also apply to a reversible volume-preserving classical model with densities and the same ratio. They do not replace a missing reservoir by a work assumption.

## 2. Only aggregate readings enter

Let $a=\beta\cdot r(z)$ in the forward direction, $a_R$ the same function of the labels in the physical reverse experiment. Assume finite means and bounded reports. Define the observable

$$
G_\beta=\beta\cdot(\langle E_{\rm final}\rangle_F-\langle E_{\rm initial}\rangle_F)
-\langle a\rangle_F+\langle e^{-a_R}-1\rangle_{\rm reverse}.
$$

The four means can be obtained on independent batches with the same dynamics and readout interaction. If an instrument is invasive, keep it in place and ignore its output on the unused runs. With $s=\Sigma-a$,

$$
G_\beta=\mathbb E_F f(s),\qquad f(s)=e^{-s}-1+s .
$$

This follows by changing the measure in the exponential term and using $a_R=-a$ on a paired path. The sign is fixed by the convention of positive receiver gain. The expression is the gap in a [variational relative entropy inequality](exchange-protocol.md). Since f has its strict minimum zero at the origin, **$G_\beta=0$ exactly when $\beta\cdot(Q-r)=0$ almost surely**. A negative empirical gap beyond its error bar signals an invalid assumption or a failed calibration. Small gaps alone need not certify high precision.

**Several settings.** All three forward path measures are mutually absolutely continuous if the initial Gibbs weights are positive on the same states and the transition and labeling rules are fixed. Thus finitely many almost-sure statements hold simultaneously outside one null set. If the rows span three dimensions, exact zeros imply $Q=r$. No energy lattice was assumed. If $\sum Q_i=\sum r_i$ is known identically, only two independent rows on that plane are needed. Zero coupling satisfies the equations with all labels zero. It says nothing about an unseen launch.

For any deficient row span and unrestricted changes, take a nonzero residual vector in its null space. Two product endpoints with difference equal to that vector always exist with nonnegative energies after a componentwise offset. Swap just those states and declare no transfer. The opposite move has opposite residual, and all other states stay fixed. This yields exact zero scores but incorrect reports. It proves necessity of rank for this test under the unconstrained model. Extra observations or restrictions such as a discrete spectrum can change that conclusion.

In the calculations the proposed total is zero. The base row $(1,1,1)$ weights only net work. Rows A and B are obtained by adding two to their corresponding entry. A four-component problem with a hidden bath does not satisfy the original three-component likelihood ratio. In the [hidden example](exchange-hidden.csv) the source and the omitted mode have levels 0,1 and inverse temperature one. Swap them, bypass A and B, and report zero. The visible means vanish. The probability of a source change is $2e/(1+e)^2$.

## 3. Finite errors

At a fixed setting, $\Pr_F(|s|\ge t)\le G_\beta/f(t)$ for $t>0$, since $f(-t)\ge f(t)$. To bound a single port i at the common preparation use $\beta_i=\beta_0+d e_i$ for $d>0$, and let $K_i$ upper-bound $dF_0/dF_i$. The same conditional transitions make this just an initial-state ratio. For initial energy width $W_i$ it is at most $e^{d W_i}$. Use finite widths or a separate tail bound. The difference of scalar errors is $s_i-s_0=d(Q_i-r_i)$. For any real v,

$$
\min_x [f(x)+f(x+v)]=2\log\cosh(v/2),
$$

by setting $e^{-x}=2/(1+e^{-v})$. Consequently

$$
\Pr_{F_0}(|Q_i-r_i|\ge u)\le
\frac{G_0+K_iG_i}{2\log\cosh(du/2)} .
$$

Use simultaneous upper confidence limits for the G values, and cap at one. This controls frequencies per **all launches**. With exact conservation, use instead $K_iG_i/f(du)$ since $s_0$ vanishes. At the complete quarter swap the generic bound for a half-unit error is .5647 with $K_i=e^2$. Conservation and the exact density ratio give .2292. The true probability at half a unit is zero. Even the tighter .7913 bound at a quarter unit is far above the true .1236 at equal temperatures.

**Failed refinement.** The [random test](exchange-random.csv) uses 120 eight-dimensional Haar unitaries and both ports, perturbing the true report by a signed random antisymmetric array. Its threshold is .6 of each largest component error, so it stress-tests very small errors too. Every raw upper bound exceeded one. After that failure we used the exact $k=\min dF_i/dF_0$ and 101 positive weights w from .01 to 100. For each, bound $G_0+wG_i$ from below using the minimum of $f(x)+wk f(x+v)$, namely

$$
(1+wk)\log[(1+wk e^{-v})/(1+wk)]+wk v.
$$

Take the smaller endpoint at $v=\pm du$, since this function increases away from zero on either side. The resulting ratios still exceeded one on every case. These are deterministic inequalities, so the refinement introduces no extra statistical discoveries. Use of such an optimization on real data would require simultaneous limits.

## 4. A concrete reversible exchange

The product space has dimension $3\cdot4\cdot4=48$. Source states $0,A,B$ have energies $0,1,1$. Each receiver has energies $0,.25,.75,1$. Source endpoints $i\to0$ report a gain of one at i, $0\to i$ the opposite, and other moves zero. The receivers' actual energies are never used to construct the label.

Couple $|A,0,0\rangle$ to $|0,1-u,u\rangle$ and $|B,0,0\rangle$ to $|0,u,1-u\rangle$, with $u=0$ or $.25$. In each disjoint two-state block take a Hermitian matrix with zero diagonal and upper element $\theta e^{i\delta}$, using phases .6 and 1.6 radians. The dimensionless integrated generator gives unitary $\exp(-ih)$ and reverse $\exp(-i\bar h)$. The [solver](exchange.py) exponentiates both matrices and enumerates all endpoint pairs. The analytic check uses $\sin^2\theta$ times the initial Gibbs weight of each allowed direction. At equal receiver temperatures both target states have identical total weighted energy independent of u. The two forward rates agree and the two return rates agree. The exchanged fractions sum to one at each receiver after adding the two equally weighted labels, giving identical **mean** changes. At unequal temperatures the reverse B rate is proportional to $\exp[-\beta_Au-\beta_B(1-u)]$. This accounts for the factor $e^{-.5}$ when A is cooled from 1 to 3.

* **Hidden control work.** At the two unequal rows only, the residual $(-1,.25,.25)$ is invisible. In an eight-state product model swap $(2,0,0)$ with $(0,1.25,.25)$, reporting $(-1,1,0)$ and its reverse. The actual sum changes by $-.5$ on the forward move. The base score is .016896 and both other scores are zero.
* **Changed device.** Use quarter transfers only when receiver temperatures agree and whole transfers otherwise. All three scores vanish. The preparations no longer test the same conditional transition law.
* **Wrong reversal.** In the split example at setting A, changing 2.47078% of the zero reports in just the reversed apparatus to positive A can bring the observed gap to zero. It violates the pairing rule. See [controls](exchange-controls.csv).

## 5. Cost of testing a specified alternative

The primary test assumes the stated local energy ranges, no hidden bath and complete swaps at $(1,3,1)$. Use four fresh independent samples in the order of the four terms defining G. The ranges have widths $(5,5,4,e^2-e^{-2})$, respectively. At the split gap $g=.0183582048939$, with aggregate systematic allowance $b=.001$, take for each width $w_j$

$$
N_j=\left\lceil w_j\left(\sum w_i\right)
\frac{(\sqrt{\log100}+\sqrt{\log20})^2}{2(g-2b)^2}\right\rceil .
$$

Hoeffding's bound on independent scaled terms gives a one-sided .01 test at threshold $b+\sqrt{\frac12\log(100)\sum w_i^2/N_i}$, power at least .95 under the planned diversion. [Numbers](exchange-cost.csv) give a threshold of .01005497, with 2,984,332 preparations for each energy term, 2,387,465 forward labels and 4,329,501 reversed labels. The [synthetic trial](exchange-trials.csv) gives .001239 and .016265 for the whole and diverted models. The numerical standard errors are about .00092, separate from the bias allowance. This test at one setting challenges correct payments. It does not establish exact rank-three equality.

Keep the energy measurement protocol identical including the initial dephasing. A bound on mean drift requires a calibrated energy range or independent control of the tails. Independent thermometry, label calibration and empty launches must test the gate, losses, switching work, detector confusion, dead time, coupling angle, coincidences and initialization. Include missed events in the denominator, with a declared coding and worst-case error interval for any unknown contribution. The exponential reverse term amplifies mistakes. If its entire .001 budget were spent on arbitrary shifted labels, at most $.001/(e^2-e^{-2})$ of launches could be affected. An unverified budget voids the numerical claim. The [shorter reverse B count](exchange-label.csv) is a separate planned-design comparison against two fully specified devices. Do not run both as independent chances at a .01 discovery.
