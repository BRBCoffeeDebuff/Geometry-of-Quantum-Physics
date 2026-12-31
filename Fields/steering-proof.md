# 26T · Unknown weights in two remote preparations

[Reader and diagram](steering.md) · [Protocol and credit](steering-protocol.md) · [Rotating-square theorem](square-proof.md)

## Source and conventional prediction

Choose dimensionless $t=t_*$ from 26S, $h=\sqrt t$, $r=\sqrt{1-t}$. Prepare a pair of two-state systems with amplitude

$$
|\Psi_h\rangle=\sqrt{(1+h)/2}\,|00\rangle+\sqrt{(1-h)/2}\,|11\rangle.
$$

The first system supplies the tag. Its two basis choices have bras $(\langle0|+s\langle1|)/\sqrt2$ and $(\langle0|+is\langle1|)/\sqrt2$ with $s=\pm1$. The sign of $i$ is for the **bra**. The normalized right vectors obtained by contraction have Bloch coordinates $(sr,0,h)$ and $(0,sr,h)$. Apply the fixed cyclic rotation $(x,y,z)\mapsto(z,x,y)$ on the right to obtain the square

$$
u_{1s}=(h,sr,0),\qquad u_{2s}=(h,0,sr).
$$

Allow an arbitrary additional right rotation $R$, with the right measurement fixed. A half turn $Q=\operatorname{diag}(1,-1,-1)$ in the square frame exchanges both pairs. The paired settings are $R$ and $RQ$. Rotating in the opposite order need not work.

**Usual quantum calculation.** Both contractions have squared norm $1/2$. With A the north-pole projector, the Born rule gives

$$
P(s,A\mid j,R)=\tfrac14[1+n\cdot Ru_{js}],\qquad
P(A\mid j,R)=\tfrac12[1+h\,n\cdot R e_x],
$$

where $n=e_z$. Both left tags have probability $1/2$. The receiver total is independent of $j$. For any quantum record event replace the projector by its effect. Independent erasure of the tag with probability $m$ multiplies the two identified joint cells by $1-m$ and assigns the remaining fraction to a miss coupled to the unaltered receiver marginal. A sampler of these same joint probabilities gives an operationally identical classical table. Without an implementation the sampler is no explanation of locality.

## A converse without assuming the tag probabilities

Use the coordinates above but **leave the joint probabilities unspecified**. There is one common trial space for the two outputs at each setting pair. Settings are independently chosen. There are no missed tags in this first argument. Assume

1. For each right event $E$ a fixed Borel function $f_E(u)$ describes the probability when $u$ is prepared directly. The terminal path label has perfect pole calibration.
2. **Conditional preparation.** The joint probability of $s,E$ at $j,R$ equals the probability of tag $s$ there times $f_E(Ru_{js})$. This includes every right event claimed. The equation is meaningful at zero tag mass. Contracting amplitudes alone does not prove it. In particular it assumes the same law for a directly prepared wave and for a tagged subset of an entangled experiment.
3. **Independence of distant settings.** The tag probabilities at fixed $j$ are independent of $R$. The right marginal law at fixed $R$ is independent of $j$. Include all launches and the complete local log in the latter claim. The tag requirement for the first step needs only $R$ versus $RQ$.

Let $w_j$ be the unknown + probability for tag basis $j$. For fixed $E$ write $f=f_E$. The right event rate at $R$ is $w_j f(Ru_{j+})+(1-w_j)f(Ru_{j-})$ for either $j$. At $RQ$ the roles of the two values exchange. Average the equalities for $j=1,2$ at these two settings. The unknowns cancel exactly, giving

$$
M_1(R)=M_2(R),\quad M_j(R)=\tfrac12[f(Ru_{j+})+f(Ru_{j-})].
$$

There is no requirement that the two settings be launched equally often. This step averages two identities between probabilities that are already defined.

By [26S](square-proof.md#assumptions-and-result), $f$ is affine everywhere. For path A the pole values fix its constant and longitudinal slope at $1/2$. The range $[0,1]$ bounds the length of the entire slope vector by $1/2$, leaving no transverse component. Thus $f_A(u)=(1+n\cdot u)/2$. For a whole log ending in that label, [26R](chords-proof.md#what-is-guaranteed) then gives the same mixture of the calibrated pole laws for every record event.

Return to the original right equality with this $f_A$. Since $r>0$, it requires

$$
n\cdot R[(2w_1-1)e_y-(2w_2-1)e_z]=0
$$

for every $R$. Right rotations can test every direction and the $w_j$ are independent of them. Hence both $w_j=1/2$. If only the paired invariance were given, this last inference about global weights would require more information. This calculation fixes joint probabilities **for the specified two bases and source orbit**. It does not prove the response to arbitrary many-body states, produce a record, or specify a spacetime ordering of outcomes.

## Which premises do real work?

The following are operational probability tables for this family of settings. They make no claim to be complete alternative dynamics. Take a nonlinear directly prepared A response $f(u)=p(u)^2$ with $p(u)=(1+n\cdot u)/2$, still perfect on both poles.

* **Drop conditional preparation.** Give the tag a fair independent sign and the right output probability $[(1+h\,n\cdot Re_x)/2]^2$ whatever the tag or its basis. Both marginals are independent of the distant choice. At the displayed orientation both are compatible with the same local totals for either tag basis. The tagged responses at the second basis disagree with direct preparation.
* **Drop independence on the right.** Keep fair signs and the specified conditional law. At the identity the right totals for the two bases are $1/4$ and $(1+r^2)/4$, or 0.25 and 0.44104. This would be a marginal signal. It is a failure of this model.
* **Drop independence on the left.** For either basis let $p_\pm=p(Ru_{j\pm})$. Set the right marginal to $[(p_++p_-)/2]^2$, the same for both bases. It lies between the two $p_\pm^2$ by monotonicity. Choose the unique convex weights for that value when the endpoints differ, otherwise take equal weights. The conditional responses are exact, but the + rate for basis two changes from 0.28146 to 0.71854 upon the half turn. This too is signalling. [All three tables](steering-failures.csv) retain the unconditional rates.
* **Change the source.** At $t=0$, every diagonal is antipodal, so the fifth-degree example in 26S passes with fair tags. The same example passes at $t=1/3$ by the tetrahedral cancellation. At $t=1$ the conditional points coincide. These are limitations of this particular family of operations. A maximally entangled pair has other uses if other tests or premises are allowed.

## Exact cost of lost tags for a binary event

Work at one $R$ and $RQ$, with two tag settings. Write $D=M_1(R)-M_2(R)$ and $d=|D|$. The tag now has three values $+,-,\varnothing$. Require a common missed probability $m$ for the four configurations. Keep both independence requirements for these settings. Allow arbitrary coupling of missed tags with the right record. Define the unconditional mismatch at each $j,S$ by

$$
B_{jS}=\sum_{s=\pm}\left|P(s,A\mid j,S)-P(s\mid j,S)f_A(Su_{js})\right|,\qquad S\in\{R,RQ\}.
$$

There is no division by rare tag probabilities. For binary records this equals the sum of tag-mass-weighted conditional total variation errors over identified tags. Then among **all** nonnegative joint tables satisfying the stated constraints,

$$
\min\max_{j,S} B_{jS}=\tfrac12\max\{0,(1-m)d-m\}.
$$

**Necessity.** Average the paired right totals for each basis. The identified contribution differs from $(1-m)M_j$ by at most the largest $B_{jS}$, because the tag masses are invariant under the turn. The missed contribution lies in $[0,m]$. The two averages must agree, hence $(1-m)d\le m+2\max B_{jS}$.

**Sufficiency.** Use tag masses $(1-m)/2,(1-m)/2,m$ for both settings and both turns. With exact identified responses the attainable right totals range over the interval $[(1-m)M_j,(1-m)M_j+m]$. If they overlap, use a common value and put the required remainder on misses. If they are disjoint, use the midpoint between their nearest ends. Move the identified A mass in each basis by half the gap, down for the upper interval and up for the lower. There is enough capacity since the common target lies between the two identified baseline totals. Allocate the shift among the two signs proportionally to available A or B mass. This attains the bound without cancellation of absolute errors. It also works for $m=0,1$ by omitting unused branches. The construction has the same tag masses for every rotation, so taking the supremum over rotations gives a simultaneous worst-case statement for this binary experiment.

The zero-error threshold $m=d/(1+d)$ is the [usual arbitrary-contamination overlap criterion](steering-protocol.md#prior-results-28-december-2026-utc). The paired-rotation reduction explains why it applies despite the unknown weights. With independent erasure the missed law cannot be chosen separately to fill the gap. This formula is not a universal efficiency threshold for steering or a claim about all events at once.

**Calibration extension.** If right marginal differences are at most $\nu$ and the absolute change of the + mass under the turn is at most $\xi$ for each basis, keeping $m$ common, then $(1-m)d\le m+2\max B_{jS}+\nu+\xi$. Each basis contributes at most $\xi/2$ from the imbalance times an endpoint difference of magnitude at most one. If misses change with the settings, use the observed masses in the joint constraints. Do not apply the common-rate formula to postselected data.

## Exact worst orientation for the fifth-degree control

Write $\xi,\alpha,\beta$ for the complex projections $x+iy$ of the three rotated coordinate axes. Then $\xi^2+\alpha^2+\beta^2=0$ and $|\xi|^2+|\alpha|^2+|\beta|^2=2$ by orthonormality. For $f_5$ of [26S](square-proof.md#classifying-exact-failures), expand the two fifth powers on each diagonal. The odd powers of the signed transverse term cancel, giving

$$
D=\tfrac54 h(1-t)(3t-1)\,\mathrm{Re}[\xi^3(\alpha^2-\beta^2)] .
$$

The absolute real factor is at most $|\xi|^3(2-|\xi|^2)\le1$ by monotonicity for $0\le|\xi|\le1$. Identity attains it with $(\xi,\alpha,\beta)=(1,i,0)$. Thus at $t_*$ the worst absolute discrepancy is 0.1356726810 and the exact missing fraction that can cover it is 0.1194645986. At $m=0.05$ a worst-setting mismatch of 0.0394445 is unavoidable under exact independence. At $m=0.15$ the lower bound is zero and can be attained everywhere. These statements concern the constructed nonlinear alternative.

## Reproduction and launch test

Run from the root in the [pinned environment](README.md#reproduction).

~~~sh
python3 -B Fields/steering.py
python3 -B Fields/steering_plot.py
~~~

* [Independent implementation](steering.py) applies complex Kronecker products to the four-dimensional state, extracts branch rays and checks joint cells, signs, both marginals and the exchanged preparations at identity and 128 Haar rotations per height, seed 262000. The [summary](steering-checks.csv) separates roundoff from mathematical guarantees. The linear program uses 24 nonnegative joint cells, eight absolute-error slacks and a worst-setting variable. It imposes normalization, tag misses, both marginal constraints and the conditional costs. It never uses the claimed optimal weights or threshold in the objective or constraints. The analytic threshold only locates additional stress settings. All [4,285 cases](steering-lp.csv) matched within $10^{-8}$. Held-out cases include $f_4$, one third and zero squared height. Angular samples do not prove the global bound.
* [Synthetic counts](steering-counts.csv) use four independent multinomial tables of $N=10000$ launches, seed 262001. Each row records the entire table's receiver A total, including misses. The single primary statistic is $P(+,A)-P(-,A)$ for basis two at identity. With calibrated tag erasure 0.05 independent of both outcomes, the conventional prediction is $0.95r/2=0.4152267$. An independent fair tag with these same marginals gives zero. The [reported test](steering-test.csv) uses the simultaneous cell half-width $b=\sqrt{\log(4800)/(2N)}+0.002$ by the two-sided Hoeffding bound for all 24 cells at family error 0.01. Reject the specified independent comparator only if the absolute primary gap exceeds $2b$. The observed value is 0.4239 with radius 0.04517. Requiring $4b<0.4152267$ gives 409 trials per setting as a conservative minimum for this single separation.
* For a laboratory comparison estimate input purity, mode balance, phases, tag bias, misassignment and efficiency independently. Propagate their ranges into the two predicted intervals. Independent tags with unequal sign frequencies can give nonzero contrast, so the zero comparator requires the stated fair calibration. Clock every launch and compare marginal cell sums and time distributions, including dark, double, late and missing records. The simulation has ideal binary right readout, no time variable and one independent left erasure channel. It makes no count prediction for a photon source with unknown multiplicity or inefficient right detectors. A failed marginal check calls for an apparatus audit before interpreting any conditional pattern. No part of this comparison distinguishes the stipulated coherent quantum source from quantum mechanics.

**Status.** A conditional probability derivation for one orbit, a counterexample to no-signalling alone, and a sharp feasibility calculation for one binary event. [Figure script](steering_plot.py). The remaining premise is the identity between a tagged subensemble and an independently prepared input for all future receiver settings. The calculations never explain why one record is realized.
