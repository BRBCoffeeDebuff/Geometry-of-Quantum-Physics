# 73W · All small turns agree, yet the amounts differ

[Index](README.md) · [Prior work and test design](equaltilts-protocol.md) · [Program](equaltilts.py) · [Data](equaltilts-data.csv) · [Gram matrix](equaltilts-entries.csv) · [Tilts](equaltilts-angles.csv) · [Phase](equaltilts-phase.csv) · [Refinement](equaltilts-refine.csv) · [Weights](equaltilts-weighted.csv) · [Trials](equaltilts-trials.csv) · [Replay](README.md#replay)

**Knowing how the state responds to every small turn at a balanced splitter tree does not tell us the amount in a single pulse.** Suppose the input is empty one quarter of the time and carries one unit otherwise. Compare it with a pulse of half a unit three quarters of the time and one and a half otherwise. In either case a nonempty pulse ends up at one meter.

Both sources have mean .75 and mean square .75. With suitable controls this matches the entire local geometry, including correlations between all the phase and angle directions. Every elementary pair of directions makes an exact quarter-turn in the tangent plane. Yet the second model has a fractional total on **every** launch.

![At a finite phase the preparations have different return probabilities. Tilting two successive forks also exposes the control that routes locally.](equaltilts.png)

The simplest way to tell these specific sources apart is to add the energies. For an experiment on phase, prepare the state coherently, turn the two halves by opposite angles and undo the preparation. With a quarter-turn on each half the chance of returning to the input is **6.25% versus 12.5%**. A finite turn asks something that even a large collection of small-turn comparisons at a single setting can miss.

The counterexample uses a programmable state with action labels. It does not assert fractional photons are possible in a standard optical mode. It tests a proposed derivation from *local* geometry, before imposing a full physical phase circle or oscillator spectrum.

## Explicit preparations

Use $d$ levels and $n=2^d$ leaves. Each internal vertex $v$ has an angle offset $u_v$ and a phase control $\theta_v$. Write $s_v(\ell)$ for $+1$ or $-1$ on its two sets of leaves and zero elsewhere. A leaf $\ell$ carries the whole amount $t$ in that basis record. Its action difference at $v$ is $D_v=t\,s_v(\ell)$ and its local total is $x_v=t|s_v(\ell)|$. The orthonormal labels $|t,\ell\rangle$ can be shared by all the models. A uniform superposition at $t=0$ represents one fixed vacuum with redundant labels. All these basis readings commute. Assume quadratic probabilities and a phase reference allowing coherent comparisons across different total sectors.

An ordinary splitter sends a unit to the left with probability
$p(u)=(1+\sin 2u)/2=\sin^2(\pi/4+u)$. Write $P(\ell;u)$ for the product of the corresponding left and right probabilities on its path. For total law $\rho$ and conditional routing probabilities $P_t$, use the normalized state

$$
 |\psi\rangle=\sum_{t,\ell}\sqrt{\rho(t)P_t(\ell;u)}
 \exp\!\left(it\Big[b+\sum_v s_v(\ell)\theta_v\Big]\right)|t,\ell\rangle .
$$

Here $b$ is a common phase control conjugate to total action. The chosen unit sets the strength of these generators. The measured action is assumed to generate the phase. We do not derive that identification. Use the following three laws near the balanced setting.

| Law | Total | Routing given total |
|---|---|---|
| Ordinary | $0,1$ with probabilities $1/4,3/4$ | Uniform if empty, otherwise $P$ |
| Joint control | $1/2,3/2$ with probabilities $3/4,1/4$ | $P_t=1/n+t(P-1/n)$ |
| Local control | Same fractional mixture | At every fork on the path use left fraction $(1+t\sin 2u_v)/2$ and multiply the route probabilities |

The joint prescription is normalized and strictly positive on some neighborhood of balance at each finite depth. It can require coordinated control of different forks. It gives the ordinary mean at **all leaves for every simultaneous nearby tilt**, since
$\mathbb E[tP_t]=\mathbb E[t]/n+\mathbb E[t^2]\,(P-1/n)=.75P$. The local control has the same mean property for any single tilted fork. It uses only its own setting and the incoming amount. Neither fractional prescription is required to be a physical splitter for arbitrary tilts. Explicitly the local rule needs $|t\sin 2u_v|\le1$.

## Why every local angle and area agrees

At $u=0$, the conditional leaf is uniform for each $t$. For all three laws
$\partial_{u_v}P_t=2t s_v/n$. Consequently at balance

$$
 \partial_{u_v}\psi=D_v\psi,\qquad
 \partial_{\theta_v}\psi=iD_v\psi,\qquad
 \partial_b\psi=it\psi .
$$

Projection perpendicular to $\psi$ leaves the first two tangents unchanged because each difference has zero mean. The last becomes $i(t-.75)\psi$. The signed path functions have zero mean and distinct ones are orthogonal under the uniform leaf law. Either their supports are disjoint or one is constant on the support of the other and the latter sums to zero. Thus the projected complex Gram matrix, also called the quantum geometric tensor, has independent blocks

$$
 Q_v=.75\,2^{-k(v)}
 \begin{pmatrix}1&i\\-i&1\end{pmatrix},\qquad
 Q_b=3/16,
$$

where the root has depth $k=0$ and $Q_{ij}=\langle\partial_i\psi|(1-|\psi\rangle\langle\psi|)|\partial_j\psi\rangle$. The real metric and the imaginary part determining the Berry curvature agree, including the sign for this phase convention. In particular $\det\operatorname{Re}Q_v=(\operatorname{Im}Q_{u_v\theta_v})^2$. The full matrix at that setting contains no test separating the three preparations. This goes beyond agreement of separate speeds. It does not assert agreement of derivatives of the metric as the setting changes.

Also $\mathbb E D_v^2=\mathbb E x_v$ at every fork. But given a positive local total $x$, the squared difference in the fractional sources is **always** $x^2$. The required conditional mean $x$ fails. Equality of geometric area and even the explicit quarter-turn relation fail to imply [the noise law](splitdepth.md). One reason is that a derivative of the mean of a signed reading averages over different incoming amounts.

## A weighted response that the geometry missed

Let $w_v$ be the weights in [the continuous score](forkscore.md), with $w_1(t)=-(1-t)_+$ at a last fork. At balance the explicit relation $\partial_{u_v}\psi=D_v\psi$ gives

$$
 \frac12\partial_{u_v}\mathbb E[w_v(x_v)D_v]
       -\mathbb E[w_v(x_v)x_v]
 =\mathbb E[w_v(x_v)(D_v^2-x_v)] .
$$

The meter and its weights stay fixed during differentiation. Summing the left sides gives the expected score. Zero for this one aggregate is therefore enough to enforce the support conclusion of 73V under these tangent assumptions. This is an additional response calibration. In the four-meter example the ordinary source gives zero. The other two give $.1015625+2(.046875)=.1953125$. Using the weighted slope requires more measurements than using the score directly. It locates the missing information.

If instead the horizontal angle tangent differs from $D_v\psi$ by $e_v$, the summed identity has absolute error at most
$\sqrt{\sum_v\|e_v\|^2}\sqrt{\sum_v\mathbb E[w_v^2 D_v^2]}$
by Cauchy–Schwarz. The strength and orientation of the generators must be calibrated separately. Equality of the area inequality alone does not set their ratio.

## Finite controls and limits

Apply opposite root phases $\pm\theta$ at balance. The input overlap is $\mathbb E\cos(t\theta)$. With a coherent inverse and a projection onto the entire initial input, the return rates are

$$
 C_{\rm ordinary}=(.25+.75\cos\theta)^2,\qquad
 C_{\rm fractional}=(.75\cos(\theta/2)+.25\cos(3\theta/2))^2 .
$$

They agree through second order in $\theta$. At $\pi/2$ they are $1/16$ and $1/8$. These are valid parameterized unitaries on the label space. The half-charge representation does **not** generally define a $2\pi$ periodic ray for each independent internal phase. At a proper subtree the unaffected amplitude would stay fixed and the active half-integer sectors would change sign. Requiring a common physical phase circle at each output is an extra global condition. In an ordinary optical experiment one must also verify phase coherence relative to a reference. An incoherent mixture followed by a test of population in the input subspace is a different experiment.

A second comparison uses the root and its left child with offsets $u,v$. For local routing the leftmost mean exceeds the ordinary law by

$$
 \frac{\mathbb E t^3-\mathbb E t}{4}\sin(2u)\sin(2v)
 =\frac{3}{64}\sin(2u)\sin(2v)
$$

for the fractional source, from multiplying the two fractions. The difference changes sign if one tilt changes sign. The jointly controlled preparation cancels it exactly. Which settings a downstream device can use is a physical assumption. Here local refers to controls on successive forks in one laboratory. This says nothing about Bell locality.

## Numerical and experimental check

The [program](equaltilts.py) builds the three normalized states and a broken phase gain. At depth five all 3,969 complex entries agree with the predicted matrix to $1.2\times10^{-16}$ for the three models. A 5% phase gain error makes the largest mismatch .076875. [Central differences](equaltilts-refine.csv) independently check the angle and phase derivatives at three spacings. The fractional joint law meets the held-out simultaneous means. At depth five the local one missed by .0000862 at the largest discrepancy. The zero-amount component is kept throughout.

For the binary return projection, calibrate angular offsets, reference visibility, inverse preparation error, loss and false triggers independently. Count all triggered failures as failures. Given absolute rate bias at most .004, reject the specified ordinary source for a return fraction above $1/16+.004+\sqrt{\log(1000)/(2n)}$. At 8,192 independent launches this is .08703, giving size at most .001 and power at least .999 against the specified alternative by Hoeffding. The simulations gave .06311 and .12488. The 512-launch run and angle scans are illustrative. Seed 73023. Without a calibrated inverse and coherent reference the return test loses its interpretation. A direct total accurate to less than .25 per launch separates the ideal sources immediately.

**Decision.** Exact counterexample for local geometry, with a finite interferometric distinction between specified programmable preparations. Conventional quantum mechanics on the label space gives every probability above. This result supplies no new fundamental quantum prediction. The next question is whether the mixed tilt comparison forces a whole amount under a physically local model of two successive divisions.
