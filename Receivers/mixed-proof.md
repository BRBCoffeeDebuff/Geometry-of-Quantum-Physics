# 32H · A counterexample and an angular bound

[Short account](mixed.md) · [Question and sources](mixed-protocol.md) · [Fixed comparison](mixed-design.md) · [Implementation](mixed.py)

## Remove what a winner cannot see

Suppose all unresolved components undergo the same three-path unitary $U$. A unit-energy pulse with normalized coherency matrix $G=\sum_j w_j z_j z_j^\dagger$ gives energies $\operatorname{diag}(UGU^\dagger)$. Here the $z_j$ are unit rays and $w_j\ge0$ sum to one. This is addition of intensities of incoherent components. It differs from drawing a single $z_j$ per launch. Any positive trace-one matrix can be realized by its spectral decomposition with at most three modes.

Only the order of energies matters to the proposed decision. For a Hermitian score matrix $H$, set

$$
D=H-\operatorname{tr}(H)I/3,\qquad G=I/3+aD,\quad 0<a\le -1/(3\lambda_{\min}(D)).
$$

This is physical for any nonzero traceless $D$. At the upper limit at most two components suffice. Every positive scale gives identical winners. In particular adding an isotropic component to a *pure* wave preserves the obstruction in [32G](third-proof.md). Taking $a=0$ creates the all-way tie and destroys the ordering. Energy transfer cost and any fixed absolute errors do depend on $a$.

### Counterexample in all 65 old settings

Take
$$
H=\begin{pmatrix}1&\bar d&\bar e\\d&0&0\\e&0&0\end{pmatrix}.
$$
Set $e=0$. Use $d$ equal to $5+.1i,-5-.1i,1+.1i,-1-.1i$ with respective weights $.01,.01,.49,.49$. In the test at amplitude $.1$ the scores are $.01+.2\sqrt{.99}\operatorname{Re}d$, one minus that value and zero. Only the first choice favors the marked port. At each old probe the marked score is zero and the other two sum to one. Their difference is $-2\operatorname{Re}(e^{ik\pi/16}d)/\sqrt{10}$. It never vanishes. For instance the possible nonzero finite values of $|\cot(k\pi/16)|$ are at least $\tan(\pi/16)>.1$. Reversing $d$ exchanges the rivals. Thus **all three probabilities** agree in every setting, with strict winners. [Matrix audit](mixed-states.csv) · [Full table](mixed-data.csv).

## A comparison for any $d,e$ distribution

Now allow $d,e$ arbitrary jointly distributed complex numbers. The restriction of $H$ to the B,C plane is zero, which means all normalized combinations in that plane have equal background energy in $G$. All choices below are independent of the fields. Rotate the B,C axes through $\theta$. Call the two real correlations in the rotated frame $x,y$, twice the real parts of the corresponding entries. Up to an arbitrary angle origin, $(x,y)=(r\cos\theta,r\sin\theta)$, $r\ge0$. Their imaginary parts do not enter these real optics. Simultaneously changing transverse coordinates and the apparatus by a complex unitary leaves the energies invariant.

Send $u=\sqrt p A+\sqrt{1-p}B$ to the marked port and set $w=\sqrt{1-p} A-\sqrt p B$ in the rotated frame. For two-path settings $p=Q=.086$ use $w,C$ as rivals. For three-path settings $p=P=.04$ use $(w\pm C)/\sqrt2$.

The marked score is $m=p+\sqrt{p(1-p)}x$. The rivals are respectively $1-m,0$ or $(1-m\pm\sqrt{1-p}y)/2$. Allow errors $\epsilon=.001$ in these score units, hence $a\epsilon$ in actual normalized energies per port. In the two-path settings a sufficient condition for a strict win is $x>b$, and in the three-path settings a necessary condition for even a tie is $x-|y|/(3\sqrt P)\ge t$, where

$$
b=\frac{1-2Q+2\epsilon}{2\sqrt{Q(1-Q)}}=1.48022\ldots,\qquad
t=\frac{1-3P-4\epsilon}{3\sqrt{P(1-P)}}=1.49011\ldots>b.
$$

For $r<t$ no three-path win is possible. Otherwise put $\alpha=\arccos(t/r)$ and $\delta=\arctan(1/(3\sqrt P))$. Half of the sufficient two-path arc is at least $\alpha$. Half of the possible three-path arc is

$$
F(\alpha)=\arccos(\cos\delta\cos\alpha)-\delta.
$$

On $[0,\pi/2]$,
$$
F''(\alpha)=\frac{\cos\delta\sin^2\delta\cos\alpha}
{(1-\cos^2\delta\cos^2\alpha)^{3/2}}\ge0.
$$

The curve lies below the chord from $F(0)=0$ to $F(\pi/2)=\arctan(3\sqrt P)$. Thus the fraction of a continuous turn for which a three-path win is possible is at most $c=2\arctan(.6)/\pi$ times the fraction forcing a two-path win. The ratio approaches $c$ as $r\to\infty$. The bound integrates over arbitrary pulse distributions. Ties cause no ambiguity. On $n$ equally spaced angles a single arc's fraction differs by at most $1/n$ including endpoints. Hence, for routing probabilities,

$$
p_3\le c p_2+(1+c)/n.
$$

A photon in A has probabilities $P,Q$ from the marked output amplitudes. At $n=4096$ the discrepancy allowance is .000329 or less and the ideal photon excess $P-cQ$ exceeds .0104. This is an implication about a class of waves with specified coherence and response. The unresolved components need not be symmetric in A. A time-dependent common phase cancels.

### Why the restriction matters

For a general traceless nonzero score matrix, agreement with every quantum zero requires the restriction to the transverse plane to be negative semidefinite almost surely. At any point of support with a positive transverse expectation, use that direction as the designated output and split the remaining two scores equally by choosing an unbiased basis of their compression. The positive score wins strictly on a neighborhood of positive probability. This avoids a union of uncountably many exceptional sets. Conversely a strictly negative transverse block rules out every forbidden win because all scores sum to zero.

Take $H=\operatorname{diag}(1,-.01,-.99)$. This meets even the strict condition. The marked score at $P=.04$ and the unrotated B is $.0304$. The other two scores are $-.0152$ each. By continuity there is an arc of strict wins. At $Q=.086$ the marked score is at most $.086$ while the rival containing A has at least $.914-.99(.086)>.82$. Thus there is no binary win. The [post-design dark-safe control](mixed-controls.csv) measures .0786 versus zero on this grid. This was added to strengthen the failure after testing a block with one positive transverse direction. It is exploratory. Neither example reproduces all the rates.

## Detection and numerical checks

Use [the fixed design](mixed-design.md) and [three-bit detector and calibration model](third-proof.md#statistical-comparison) with independent restored gates. Mark only a sole click at the first detector as success. If every forced binary win registers with probability at least .95, then for measured rates $f_i$ before sampling noise the null requires
$$
f_3-c f_2/.95\le .001.
$$
Of this budget .00032814 covers the grid. The remainder must cover false test hits, any residual dependence of choice on field, missed exceptional cases and imperfect randomization after propagation. A missed forced win on the two-path side outside the guarantee counts with factor $c/.95$. A selective shutter closing that whole arm reverses the simulated decision. Do not replace the conditional calibration requirement by mean efficiency.

In an engineered optical test independently measure the coherency matrix with phase-sensitive reference pairs and measure full unitary settings, using calibrated reference pulses across the admitted modes. Verify the scalar transverse block and a lower contrast bound or explicitly cover exceptional pulses. If $a$ approaches zero, a fixed small absolute calibration error need not meet $.001a$. A mean measurement of $G$ does not certify a pulse-by-pulse restriction. Simultaneous actual-path audits or a justified source model are necessary. For the photon benchmark independently bound dark events, preparation errors, higher occupation, collection, recovery time, switch leakage and timing. No spatially separated inputs, software assignment of physical modes or selected subset of gates is needed.

For $N=524288$ independent trials in each group the upper tail of the empirical score above its mean by $u$ is bounded by $\exp[-2Nu^2/(1+(c/.95)^2)]$ by Hoeffding, as is the opposite tail. The registered cutoff .0045 gives [size](mixed-size.csv) below .000012 conditional on calibration, and miss below .000239 at a mean of .0075 or higher. Allocate calibration failure separately within the .01 total. The simulated photon mean is .008501. The [sole-hit tests](mixed-test.csv) and [all patterns](mixed-records.csv) include vacuum and separate 1% pair and vacuum perturbations. Detector laws are enumerated as in 32G, sampled by group multinomial after averaging uniformly over orientations. This is equivalent to independent angles drawn with replacement. Simulated pattern counts are checked at 99% simultaneous binomial prediction coverage by Bonferroni. One primary test, no inference from choosing among controls.

[Direct energy propagation](mixed-arcs.csv) agrees with coherent component sums and the held-out coordinate change within $10^{-9}$. Separate angular grids of 256 and 4,096 points check arc fractions to $2/n$. An [isotropic addition](mixed-noise.csv) preserves the pure ordering for the tested shares. Deterministic angles are quadrature points. There is no measured evidence here for or against any photon law.
