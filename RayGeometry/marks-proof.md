# 34V · A sharp bound for two levels of a record

[Experiment and example](marks.md) · [Screen and protocol](marks-protocol.md) · [Code](marks.py)

## 1. Which probability is being bounded?

Use the calibrated one-of-each input, identical endpoints, and $M$ equal single-occupancy elements from [34U](array-proof.md). Index the $m={M\choose 2}$ unordered occupied sets by $i$. Use $s=\pm$ for the two assignments within a set. The probability of emptying the source is $p$. Permutation symmetry gives equal squared amplitudes $p/(2m)$ on the $2m$ fully occupied configurations. Incomplete transfers never contribute to the final projection, since the first source is subsequently disconnected. The rule for the unmarked complete target is $P_0=p^2$.

Insert the isometry $|i,s\rangle\mapsto|i,s\rangle|v_{is}\rangle$ with unit marker vectors. Include all unread systems, randomness and any purification in the marker. The initial marker must be independent of the input. The operation preserves each configuration and does not transfer population in from the failed branches. Relative phases can be included in the vectors. The recipient uses the fixed inverse with no access to the marker. Its final target amplitude as a vector in the marker system is

$$
\sum_{is}\frac{p}{2m}v_{is}.
$$

Each coefficient is a forward amplitude times its own conjugate. Thus

$$
P_{\rm target}=P_0 F,\qquad F=\left\|\frac1{2m}\sum_{is}v_{is}\right\|^2 . \tag{1}
$$

The uniform ensemble for marker calibration is physically prepared separately. No unobserved assignment is counted on the main trials. The $p^2$ factor retains every loss of the first or second transfer in this ideal dynamics. Additional uncontrolled losses need their own bound.

## 2. Sharp upper limit from two guessing rates

Suppose the marker lets a reader guess $i$ with probability at least $P$ and $(i,s)$ with probability at least $Q$. Measurements may be separate and need not commute. Any inaccessible part can be granted to the reader for an upper bound. Define

$$
G(g,q)=\frac{\big(\sqrt q+\sqrt{g-q}+\sqrt{(2m-2)(1-g)}\big)^2}{2m},\quad 0\le q\le g\le1.
$$

**Claim.** The largest possible $F$ is the maximum of $G$ subject to $g\ge P,q\ge Q$. For $m=1$ take $g=1$. In all cases first increase $P,Q$ to at least $1/m,1/(2m)$ respectively by allowing random guessing. The maximizing pair is

| Condition, applied in order | $g$ | $q$ |
|---|---:|---:|
| $Q\le P/2$ | $P$ | $P/2$ |
| $P\le Q+(1-Q)/(2m-1)$ | $Q+(1-Q)/(2m-1)$ | $Q$ |
| Otherwise | $P$ | $Q$ |

This is a bound from **lower limits**. It need not describe the entire set of exact optimal scores of a given marker. With only one requirement the result reduces to the single-label uncertainty curve of [Renes, Eq. 16](https://arxiv.org/pdf/1707.01114#page=4).

### Upper bound even for incompatible measurements

Put $c_i=(v_{i+}+v_{i-})/2$, $d_i=(v_{i+}-v_{i-})/2$, $a=m^{-1}\sum_i\|d_i\|^2$ and $C=1-a=m^{-1}\sum_i\|c_i\|^2$. Define $b$ as the largest $m^{-1}\sum_i\|E_i^{1/2}c_i\|^2$ over measurements $E_i$ summing to identity. These are subnormalized vectors, so $0\le b\le C$. Only the finite span is needed.

1. For **any** measurement guessing the set, summing over both signs cancels the cross terms between $c_i,d_i$. Thus $P\le b+a$.
2. For any possibly different measurement $D_{is}$ guessing the full label, group its effects by $i$. In the direct sum of output spaces the triangle inequality on $D_{is}^{1/2}c_i+sD_{is}^{1/2}d_i$ yields $Q\le(\sqrt b+\sqrt a)^2/2$. Indeed the squared sums of the two parts are at most $mb$ and $ma$. Failure outputs can be reassigned at random.
3. Using a maximizing measurement $E_i$ for $b$, write $m^2 F=\sum_j\|E_j^{1/2}\sum_i c_i\|^2$. Separate $i=j$ from the other terms. The diagonal vector has norm $\sqrt{mb}$. By Cauchy–Schwarz the remaining vector has norm at most $\sqrt{m(m-1)(C-b)}$. Hence $\sqrt{m F}\le\sqrt b+\sqrt{(m-1)(C-b)}$.

Choose $g=b+a,\ q=(\sqrt b+\sqrt a)^2/2$. These meet both requirements, and $\sqrt q+\sqrt{g-q}=\sqrt2\max(\sqrt b,\sqrt a)$. Therefore $F\le G(g,q)$. No assumption that separately optimal measurements can be performed together entered the argument.

### Maximization and equality

For fixed $g$ the first two roots sum to the most at $q=g/2$. For fixed $q$ the last two sum to the most at $g=q+(1-q)/(2m-1)$. Without constraints all entries are uniform. The sum of the three roots is concave. When the first table row applies its one-constraint optimum is feasible, and the second row works the same way. Otherwise at the corner $(P,Q)$ both partial derivatives are nonpositive, so the corner maximizes the sum. Use continuity at endpoints. For $m=1$ there is only the binary decision.

For the maximizing $(g,q)$ use the $2m$ orthogonal report labels as a basis. Give the marker for each true assignment nonnegative amplitudes $\sqrt q$ on the correct answer, $\sqrt{g-q}$ on its reversal and $\sqrt{(1-g)/(2m-2)}$ on each other answer, omitting absent alternatives. Each row has norm one. Reporting in this basis gives the two required lower limits. Every column has the same sum. Equation (1) gives $G$ exactly. This is a legitimate controlled isometry because the undisturbed configuration states are orthogonal.

For $m=28$ and $(P,Q)=(.8,.6)$, the [combined ceiling](marks-curve.csv) is .36291744 on $F$, versus .36989007 from the set alone and .53332787 from the assignment alone. Multiplying by .981743236 gives .35629175 on all launches. Experimental lower confidence limits on $P,Q$ may be substituted together with an upper calibration limit on $P_0$ if the joint risk is budgeted.

## 3. How the bound can fail to answer the physical question

* Orthogonal reports for $m$ equal groups give $F=1/m$. Orthogonal reports for all $2m$ assignments give $1/(2m)$. Total energy can leave the same marker on every full configuration, giving 1. These equalities assume no further unobserved distinction or phase within a group. An inaccessible, more detailed copy also counts.
* For a readable erasure flag, let a record be complete or blank with equal probabilities, with branches distinguished in an auxiliary system. Distinct labels have inner product $1/2$ for a coherent realization with a shared blank component. Duplicating the same report in an orthogonal basis leaves the same overlap. Two independent records give $1/4$. If all distinct overlaps are $z$, (1) gives $F=z+(1-z)/(2m)$. Two such correlated and independent devices have equal individual **reported** accuracy when read in the flag basis. This does not assert that an observer given a purification of a single record has only that accuracy.
* Set $v_{i+}=v,\ v_{i-}=-v$. The conditional density matrices coincide but $F=0$. Conversely [concentrating 90%](marks-bias.csv) of the successful weight on one of 56 assignments permits $F=.81018$ even for a perfect full record. Here use a weighted mean in (1). If the weights are within total variation $\epsilon$ of uniform, the norm of the average changes by at most $2\epsilon$. If a nonideal marking changes the full joint vector on the tested input by norm $\delta$ from an ideal marked one, the target amplitude norm can increase by at most $\delta$ under the same continuation. Small single-configuration errors alone need not give the same superposition error.
* An operation that coherently uses the record in recovery or overwrites the memory can change the task. No unrestricted statement about every possible decoder follows from (1).

## 4. Numerical checks

The [simulation](marks.py) constructs the legal location graph independently of the earlier seven-state equations. The derivative uses the same common-depth control. Every successfully stored component is coupled to its own output vector, with no renormalization. At sizes two, four and eight the code evolves the resulting matrix of conditional amplitudes through the reverse Hamiltonian. At sixteen it propagates the target by the adjoint and contracts. The [rate predictions](marks-data.csv) use the 34U unmarked data. [Step limits](marks-grid.csv) refine the DOP853 integration separately. Tolerances are $3\times10^{-11},3\times10^{-13}$ relative and absolute, with agreement required to $10^{-8}$.

The [construction](marks-curve.csv) checks all three regimes and the binary edge. A separate [measurement search](marks-lp.csv), seed 340221, optimizes set and assignment decisions independently on 60 random qubit ensembles. For each, linear programming chooses effect weights from 326 Bloch directions subject to positivity and normalization. These are feasible scores in a limited family. They do not certify a global optimum. The sharpness argument is analytic. [Planning](marks-test.csv) uses $\lceil\log(100)/(2m_0^2)\rceil$ attempts per design, $m_0$ half the rate gap minus .002. This is a directional Hoeffding calculation. The stated trials are proposed, with no synthetic or physical counts treated as evidence.

[Versions and replay](README.md#replay) · [Plot script](marks_plot.py) · [Proposed instrument](marks.md)
