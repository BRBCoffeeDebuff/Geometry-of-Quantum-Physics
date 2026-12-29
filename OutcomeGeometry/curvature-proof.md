# 35L · Two local upper bounds, one equality case

[Physical explanation](curvature.md) · [Related work and protocol](curvature-protocol.md)

## The observable theorem

Take [35K's dyadic arrays](refine-proof.md) in units $e_0=a\omega$, with $a>0$ an action calibration and $\omega>0$ a single angular frequency. The readings are finite and nonnegative, their joint law invariant under every permutation at a given level, and summing adjacent pairs gives the coarser law. Let $m$ be the total, $D$ the left minus right half totals, $p_M$ the probability that one specified cell in an equal $M$-way split receives positive energy. Assume a finite calibrated action $\mu$ in units of $a$ and

$$
 \mathbb E m=\mu,\qquad
 \limsup_{M=2^j\to\infty} M p_M\le\mu,\qquad
 \mathbb E D^2\le\mu . \tag{1}
$$

Only the lower bound $\mathbb E m\ge\mu$ is needed for the forward implication. Then every array has exactly the law of a random nonnegative integer number of independently and uniformly placed units. The total distribution has mean $\mu$ but is otherwise free. The converse holds at that mean. In particular both averages of [35K](refine-proof.md) vanish.

### Why the two bounds can come from one ruler

Write the wave coordinate at a fixed frequency as a complex vector $z$ with $\|z\|^2=\mu$. This normalization follows from the [sheet action](../ActionScale/boundary-proof.md) divided by $a$. The following are sufficient physical hypotheses for (1), open to separate challenge.

* Compare the split signal with an otherwise matched preparation in which the tapped component is blank. The squared change in label is $\mu/M$. Rotating a fixed input into that tap instead gives $2\mu(1-\sqrt{1-1/M})$, with the same leading coefficient. Assume the squared probability distance of the preparations is at most this cost to leading order. For pure rays use $d^2=1-|\langle\psi,\phi\rangle|^2$. A positive effect $0\le F\le I$ certain to give no response in the blank ray $\phi$ obeys $F\phi=0$ and $F\le I-|\phi\rangle\langle\phi|$. Thus $p_M\le d^2$. No assumption about a Poisson blank law is needed. Nonzero false signals independent of $M$ spoil this inference.
* Use a balanced split and apply shifts $\pm t$ with $\theta=\omega t$. The squared change of the two wave coordinates is $2\mu(1-\cos\theta)=\mu\theta^2+o(\theta^2)$. Assume the same local bound on squared ray distance along this path. For a pure preparation under $e^{-i\theta L}$ it bounds $\operatorname{Var} L$ by $\mu$. Indeed the squared distance is $\mathbb E[1-\cos(\theta(L-L'))]$ for two independent spectral draws. Fatou after division by $\theta^2$ bounds the half second moment of $L-L'$, implying finite variance by conditioning on a finite draw. Dominated convergence then gives equality of the curvature coefficient and the variance. There is no analogous implication from a stationary mixed-state distance alone.
* **Clock–readout assumption.** It suffices here that $\mathbb E D^2\le\operatorname{Var} L$. A natural stronger calibration is equality in law between $D$ and the relative generator $L$ in the input. By symmetry $\mathbb E D=0$. This is the sign convention for opposite shifts by $\pm\theta$ rather than by $\pm\theta/2$. An independently calibrated spectral measurement with no other work store realizes the stronger condition. A general energy-sensitive instrument need not. Predicting the finite controlled-phase probability from calorimetry also requires the corresponding characteristic function and phase reference. A local variance comparison alone does not predict it.

Thus time geometry is relevant under a bound on distinguishability for **two** families of changes and a readout identification. Neither the minimum principle for the sheet nor sharing a quarter-turn $J$ establishes these premises. Coherent preparation gives $d^2=1-e^{-\|\Delta z\|^2}$, which satisfies the local bounds. More general preparations can obey the scalar inequalities without the coherent overlap.

## Proof and errors

Couple dyadic levels by summing upwards as in 35K. At level $M$, let $K_M$ be the number of positive cells and $Q_M$ their squared sum in the sense $Q_M=\sum_i X_i^2$. Then $K_M$ increases, and $\mathbb E K_M=M p_M$. Write $U=\lim M p_M$, $V=\mathbb E D^2$, $C=\mathbb E m$. If $U<\infty$ then $K_M$ almost surely stabilizes at a finite integer $K$ with mean $U$. After stabilization, positivity and additivity imply that the multiset of positive values is unchanged. Call it $(w_1,\ldots,w_K)$. This eliminates any continuous remainder. It introduces no physical trajectory between incompatible settings.

For an exchangeable row, the half imbalance attaches equally many positive and negative signs uniformly to its entries. Two different positions have mean sign product $-1/(M-1)$. Conditional on its unordered readings,

$$
 \mathbb E[D^2\mid\text{unordered row}]=
 \frac{M Q_M-m^2}{M-1}.
$$

This nonnegative expression converges to $\sum_i w_i^2$ on coupled histories. By Fatou, $W=\mathbb E\sum_i w_i^2\le V$, without requiring $\mathbb E m^2<\infty$. Hence

$$
 0\le\mathbb E\sum_i(w_i-1)^2=U+W-2C\le U+V-2C . \tag{2}
$$

Under (1) the final quantity is at most zero. Thus every stable positive entry equals one almost surely. For each fixed total $n$, at large $M$ the probability that the readings are $n$ ones and otherwise zeros tends to one. Given that event the occupied positions are uniform without replacement. At any fixed coarser level their grouped law converges to independent assignments since the probability of a collision of $n$ independent fine locations is at most $\binom n2/M$. The coarser law is fixed by consistency, proving the result.

More generally the positions of any stable positive list can be taken independent and uniform. At level $M$ take a uniformly random permutation of the observed entries and average any bounded test function of their sums in a fixed coarser grouping. The list at $M$ eventually stabilizes. Replacing distinct positions by independent positions changes this conditional average by a quantity tending to zero for each stabilized list by the same collision estimate. Bounded convergence yields the representation in law, with no conditional independence imposed on the sizes. In consequence $W=V$ by independent centering of the signs. Cauchy–Schwarz gives $UV\ge C^2$, the blue curve in the plot. The converse follows from $M[1-(1-1/M)^n]\uparrow n$ and the conditional second moment $n$ for $n$ independent signs.

**Stability.** If the three quantities in (1) are known within adverse additive errors $\epsilon_C,\epsilon_U,\epsilon_V$, the probability of even one stable amount differing from one by at least $\delta>0$ is at most $(2\epsilon_C+\epsilon_U+\epsilon_V)/\delta^2$. This uses the actual limiting $U$ and second moment $V$. A coarse tap measures a lower bound on $U$. A finite delay can miss arbitrarily fast oscillations. A finite number of such readings alone cannot supply the required upper bounds. At finite $M$ with finite second moment of the total, the exact occupied-cell discrepancy is

$$
 \mathbb E\sum_{X_i>0}(X_i-1)^2
 = M p_M+(1-1/M)V+\mathbb E m^2/M-2C.
$$

Merged units inside one cell contribute a real finite-resolution term even when the theorem is exact. The [array enumeration](curvature-cells.csv) verifies the formula.

## What breaks

1. Keep $C=2$. Three independently placed amounts of $2/3$ have $U=3$, $V=4/3$. One double has $U=1$, $V=4$. A smooth deterministic spread of total 2 has $V=0$ and $U=\infty$. Dropping the mean calibration allows two half amounts, $C=1,U=2,V=.5$, under a ceiling of 2. Whole-amount losses before the split preserve the theorem at the new calibrated mean.
2. A pair with clock coefficients 1,1 but measured amounts .5 and 1.5 has $U=2$ and $\operatorname{Var} L=2$, yet $V=2.5$. A local work supply or unmonitored converter can cause this. For an independent check compare the characteristic function from full energy-difference records to both quadratures of a coherently controlled delay. Checking one delay cannot establish equality of the laws.
3. Without consistency, at every fine $M\ge4$ place one amount of 2 in a uniform cell. At $M=2$ always give 1 to each half. This has $U=1$, $V=0$, $C=2$. Without interchangeability, a fixed amount in each half can always be put in designated cells away from the tested tap. A hierarchy of uniformly randomly labeled halves with deterministic *anticorrelation* between them can also have the correct individual marginal rates and an incorrect joint law.
4. A single delayed arm probes $(m+D)/2$. Where the variance exists, symmetry makes its variance $(\operatorname{Var}m+V)/4$. Its measured minus probability also includes the uncentered phase. The [one-arm column](curvature-data.csv) and the [preceding literature](curvature-protocol.md) illustrate why the opposite shifts are important.

## Laboratory comparison and computation

In separate randomly interleaved runs use the same mean two input, vacuum auxiliaries and calibrated signal-only energy. For the tap, (1) and monotonicity give $p_8\le2/8$. For the interferometer assume the stronger unshifted spectral identification above. Prepare an equal superposition of two control states. One applies the opposite time translations, with a common delay in both settings as needed, and the other acts as reference. Recombine the control in the plus/minus basis. Its minus probability obeys

$$
 P_-=\tfrac12\mathbb E(1-\cos(\theta D))\le \theta^2 V/4 .
$$

For an independently allocated list, the exact tap probability is $1-(1-x)^K$ conditionally and the conditional characteristic function is $\prod_i\cos(\theta w_i)$. The ordinary quantum calculation at number $n$ gives the $n$th power of the single-mode overlap $\cos\theta$. A classical deterministic balanced wave has no imbalance and no automatic rule relating a controlled interference experiment to a sampled energy law. This comparison requires a genuine coherent control, not merely a classical switch between two settings.

[Design](curvature-test.csv) uses fixed $x=1/8$ and $\theta=\pi/4$. Reject above .2900390625 nonempty tap rate or .40421257 minus rate, using the table precision. With .003 absolute total adverse bias each, for a gap $d$ use $\lceil\log(200)/(2(d/2-.003)^2)\rceil$ independent launches per comparison. Hoeffding gives directional error .005 each against its specific control and family size at most .01. Independently calibrate the input energy and frequency, tap fraction, zero threshold, dark and missing events, differential phases, loss, control visibility, reset, work source and arm balance. Preserve unresolved trials in the error budget. The tests reject the joint assumptions only. No experiment was performed.

The [solver](curvature.py) enumerates individual locations, phase branches and meter sums, including held-out amounts, and compares with factorized formulas to $10^{-9}$. [Number amplitudes](curvature-number.csv) propagate the two-mode creation recurrence independently. [Step refinement](curvature-curve.csv) separates the two limits via the tap ratio and $4P_-/\theta^2$. The simulations are deterministic, with no sampling uncertainties. Coarse choices, repeated grid points and multiple alternative preparations give no additional experimental evidence.
