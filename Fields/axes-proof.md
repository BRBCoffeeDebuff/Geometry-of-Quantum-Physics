# 26V · A four-function converse for tagged records

[Explanation](axes.md) · [Screen and protocol](axes-protocol.md) · [Numerical checks](axes.py)

## Statement

Use the four **assigned** unit directions $a,b=(h,\pm r,0)$ and $c,d=(h,0,\pm r)$, $t=h^2$, $r=\sqrt{1-t}$. The two left settings yield tags $a,b$ or $c,d$ respectively. A right analyzer selects any unit $v$. No right preparation outside these tagged trials is required. Settings are independently chosen. Every launch has a tag and a right record with final label A or B. The hypotheses are as follows.

1. Tag masses $w_i\ge0$ do not depend on $v$, with $w_a+w_b=w_c+w_d=1$. The **whole** right marginal is independent of which tag pair is selected.
2. For every right event $E$ under consideration, the joint probability with tag $i$ is a Borel function $g_i(v\cdot i)$ on $[-1,1]$. Write $i$ for the direction as well as its label. Functions need not coincide, be continuous or monotone. This is axial invariance for each tag individually, stronger than covariance under turning both instruments together. For the path-only result take $E=A$. For a full-log claim include every measurable subevent of both final labels.
3. At $v=i$ the path A event has joint mass $w_i$ with tag $i$, and at $v=-i$ it has zero mass. This says nothing yet about intermediate directions. No conditional probability is divided by an unverified positive weight.

**Conditional theorem.** For $0<t<1$ except $1/7,1/3$, the weights are all $1/2$ and for every tag

$$
P(A\mid i,v)=\frac{1+v\cdot i}{2}.
$$

Under the full-log hypotheses there are two common probability measures $F_A,F_B$ supported on the respective final labels. Every tagged record law is $pF_A+(1-p)F_B$ for $p=(1+v\cdot i)/2$. There is no assertion that the two endpoint laws agree with an independently prepared input. A raw control setting copied into the right log can itself violate axial invariance. Define the physical readout in advance and report settings separately. No trials may be discarded to make the hypothesis hold.

**Comparator.** The [standard two-qubit computation](steering-proof.md#source-and-conventional-prediction) gives exactly this joint path law by a basis change and squaring amplitudes, with the right rotation chosen so $R^T e_z=v$. For records ending in a sharp path on a trusted qubit, positivity of effects gives the mixture by [26R](chords-proof.md#what-the-exact-result-buys). A centralized classical sampler of the same joint tables also fits. The argument below assumes neither representation. It does assume ordinary probabilities on a common record space for each setting pair.

## A finite weight check

At $t=t_*$ of [26S](square-proof.md#global-optimization-with-a-rational-certificate) put $k=2t-1=a\cdot b=c\cdot d$. For $E=A$ write the discrepancy

$$
D(v)=g_a(v\cdot a)+g_b(v\cdot b)-g_c(v\cdot c)-g_d(v\cdot d).
$$

Under the hypotheses $D=0$. Choose $v'=(v_x,-v_y,v_z)$. These are two permitted directions for the analyzer. No reflection of physical space is required. The second pair of projections are unchanged and the first two exchange. Thus with $H=g_a-g_b$,

$$
D(v)-D(v')=H(v\cdot a)-H(v\cdot b).
$$

Use $(v\cdot a,v\cdot b)=(1,k),(k,-k),(-k,-1)$. The first and last use $a,-b$. The middle axis is $(0,k/r,\sqrt{1-(k/r)^2})$, available whenever $|k|\le r$, in particular at $t_*$. Add the three differences. They telescope to $H(1)-H(-1)=w_a-w_b$. Interchange $y,z$ to check $c,d$. The [settings table](axes-settings.csv) includes both signs for every comparison.

For a noisy test assume the joint A rates lie within $\epsilon$ of four axial functions at these settings. Suppose the actual right marginal differences are at most $\nu$, and each function's two endpoint values are within $\eta$ of its required ideal values with fixed tag masses. Then $|D|\le\nu+4\epsilon$ and

$$
|w_a-1/2|\le 3(\nu+4\epsilon)+2\eta .
$$

The same bound holds for the other three weights. Account for uncertainty in tag constancy when constructing the endpoint budget. These are population bounds and they use only the indicated settings. They do not bound the full curves. At heights where this chain is unavailable the next proof still applies.

## Why four unknown functions reduce to one

Take any one event $E$, initially a subevent of final A or final B. Expand $g_i(x)$ in the orthonormal functions $\sqrt{2l+1}P_l(x)$ with measure $dx/2$ and denote the four real coefficients at degree $l$ by the column $b_l$. Use area probability measure on the sphere. Let $\sigma=(1,1,-1,-1)$ and $S=\operatorname{diag}(\sigma)$. The spherical addition theorem gives

$$
\int D(v)^2\,dv=\sum_{l\ge0} b_l^T S G_l S b_l,\qquad
G_l=\begin{pmatrix}
1&u&q&q\\u&1&q&q\\q&q&1&u\\q&q&u&1
\end{pmatrix},
\quad u=P_l(2t-1),\quad q=P_l(t).
$$

Indeed, two normalized zonal columns integrate to $P_l(i\cdot j)$ at equal degrees and zero otherwise. The matrices are positive semidefinite. Diagonalization gives three possibilities for $SG_lS$.

| Coefficient direction | Multiplier |
|---|---|
| All four equal | $\lambda_l=1+u-2q$ |
| Opposite across the two bases, proportional to $\sigma$ | $\alpha_l=1+u+2q$ |
| Contrasts within either pair | $\mu_l=1-u$ |

At degree zero the constants $C_i$ satisfy $C_a+C_b=C_c+C_d$. At degree one only the all-equal slope survives for interior heights. For $l\ge1$, $\mu_l>0$ since $|P_l(x)|<1$ in the interior. For instance the Laplace integral averages $(x+i\sqrt{1-x^2}\cos\phi)^l$ whose modulus is strictly less than one almost everywhere. The [signed-square calculation](square-proof.md#classifying-exact-failures) shows that $\lambda_l$ for $l\ge2$ can vanish only for $l=4,t=1/7$ or $l=5,t=1/3$.

**The extra mode.** $\alpha_l$ is the all-positive square sum before including the signs. Its vanishing means every degree-$l$ harmonic sums to zero at the four vertices, by the Gram identity. In polar coordinates about the square normal, the azimuthal sum survives for orders $m=0,4,8,\ldots$. Thus we require $p_m=P_l^m(h)=0$ for all these orders. In particular

$$
\alpha_2=(3t-1)^2,\qquad \alpha_3=t(5t-3)^2 .
$$

For clarity here is the exclusion of all higher degrees. Set $L=l(l+1)$, $y=h/\sqrt{1-h^2}$. The order recurrence in [26S](square-proof.md#classifying-exact-failures) is $p_{m+1}=-2my p_m-[L-m(m-1)]p_{m-1}$. Adjacent zeros are impossible in the interior. With $p_0=0$ it gives $p_4=8y(L-6y^2-3)p_1$. With $p_4=0$ it gives $p_8=24y(L-70y^2-35)p_5$. Both required relations are incompatible for $l\ge8$. For $l=4,5$ the fourth orders have no positive interior zero. For $l=6,7$ their only positive interior zeros have $t=1/11,3/13$, respectively, by taking four derivatives. Neither gives $L=6t/(1-t)+3$. Hence the list is complete.

**From almost everywhere to each actual angle.** At any interior height only finitely many polynomial terms survive. Subtract them from each function. They solve the equation everywhere by continuity, leaving four null-almost-everywhere functions satisfying the same identity everywhere. To determine one remaining value at $s\in(-1,1)$, choose $v$ uniformly on the circle with $v\cdot i=s$. Each other projection is a constant plus a nonzero multiple of a uniformly sampled cosine, since no two directions are parallel or antipodal. Its distribution is absolutely continuous. Almost surely the other three residuals vanish, forcing the selected value to vanish. Finally use $v=\pm i$ for the poles. Every other projection then belongs to the interior. This argument needs the original equality at **every** axis.

**Endpoints finish the proof.** At good heights the only possible forms are

$$
g_i(x)=C_i+B x+\sigma_i H P_3(x)
$$

where $H$ can be nonzero only at $t=3/5$. For $E\subset A$ the value at $-1$ vanishes, so $C_i=B+\sigma_i H$. The degree-zero constraint implies $H=0$. For $E\subset B$ use $+1$ and obtain $C_i=-B-\sigma_i H$, again with $H=0$. Thus the A parts are common multiples of $1+x$ and the B parts common multiples of $1-x$. For $E=A$, $w_i=g_i(1)=2B$ is the same for all and the pair sums force $w_i=1/2$. This proves the path claim. For general events divide by this mass and use the endpoint conditional measures for their two disjoint parts. This gives the asserted mixture. In particular the extra **unconstrained** cubic at $3/5$ does not spoil the verified result.

## When the result fails

* **Heights.** At $t=1/7$ allow a common conditional A curve $(1+x)/2+0.01[P_4(x)-1]$ and at $t=1/3$ use $(1+x)/2+0.01[P_5(x)-x]$. Use fair tags. Both functions have the required endpoints. They stay increasing by the degree bounds $|P_4'|\le10$, $|P_5'|\le15$ (or direct differentiation). The differences vanish in the signed sum by the indicated null modes. The even correction at $1/7$ is excluded if turning the analyzer to its antipode must exchange A and B at **all** intermediate angles. Under that extra reversal condition the path-only result holds there. The odd fifth-degree failure survives reversal. At $t=0$ any common curve with $f(x)+f(-x)=1$ and correct endpoints works. At $t=1$ any common curve with those endpoints works and the weights are arbitrary.
* **Axial invariance.** At $t_*$ set every tag mass to $1/2$. Start with the ordinary conditional A probabilities, add $v_z^3/4$ for tag $a$, subtract it for $b$ and leave $c,d$ alone. For $i=a,b$ the absolute change is at most $v_z^2/4\le[1-(v\cdot i)^2]/4=p_i(1-p_i)$. The modified probabilities are valid. The changes cancel from the complete binary marginal. All four endpoint checks and reversal still hold. At $v=\pm e_z$ the cosine to $a$ is zero both times, but the conditional A probabilities are $3/4$ and $1/4$. The two joint probabilities for $a,A$ differ by $1/4$. This is an operational table. No quantum realization of that entire table is inferred.
* **Verification.** Fair independent random bits at both ends satisfy both independence checks and all angular symmetries. They fail the endpoint condition. **Marginal independence.** Retaining the conditional equations of the $p^2$ examples in [26T](steering-proof.md#which-premises-do-real-work) gives the two different signalling failures when one independence condition is removed. In the example with changing tag masses, the conditional responses remain axial while the joint weights vary. Our joint formulation folds tag constancy into the model when the event is the entire right sample space.
* **Finite coverage.** Exact equality only for almost every axis does not fix even the weights by itself. For instance give the tags arbitrary constant masses, use a constant right conditional law $1/2$ on the open interval for each, and set the required endpoints separately. All but finitely many right marginal comparisons pass. A separate calibration at a few axes cannot justify continuity.

## Noise, calculations and launch comparison

At the selected height $t_*$ the smallest **nonzero** multiplier in the full coefficient problem is $\alpha_2=(3t_*-1)^2=0.0855416356\ldots$. The [exact coefficient certificate](axes-certificate.csv) records outward bounds in units of $10^{-12}$ from rational Bernstein enclosures over the [root interval](square-optimum.csv). For degrees 0–15 all other positive modes exceed 0.15. For $l\ge16$ the [Legendre bound](square-proof.md#global-optimization-with-a-rational-certificate) gives $|u|+2|q|<2.6/\sqrt l$, so every multiplier exceeds 0.35. This justifies, for any one axial event,

$$
\sum_i\|g_i-g_i^{\parallel}\|_{L^2(dx/2)}^2
\le \|D\|_{L^2(S^2)}^2/0.08554 ,
$$

where the projection retains the signed-balanced constant terms and the common linear slope. The displayed bound describes closeness to that subspace **before** endpoint constraints. It supplies no pointwise tolerance on exceptional sets. The [26S optimum](square-proof.md#global-optimization-with-a-rational-certificate) was for one common response. It need not optimize the four-function problem.

From the [pinned environment](README.md#reproduction) at the root run

~~~sh
python3 -B Fields/axes.py
python3 -B Fields/axes_plot.py
~~~

* [Implementation](axes.py) · [Angular integrations](axes-gram.csv) · [Joint amplitudes and altered control](axes-comparison.csv) · [Figure script](axes_plot.py). The integration builds four signed polynomial columns at the actual analyzer axes. It compares their full Gram matrix and all four eigenvalues to the formulas. Order 8 fails for higher degrees, reaching absolute error one. With 24 Gauss heights and 49 azimuths the averaged polynomial degree is at most 46 and the largest error is below $2\times10^{-14}$. Order 40 stays within $5\times10^{-14}$. All expected ranks passed through degree 12 and at 17 and 23. The independent complex tensor rotation checks the standard joint cells at the matched, reversed and coordinate directions.
* In the [synthetic trial table](axes-counts.csv) the left + rates differ by at most 0.0167 between right settings. The right A rates differ by at most 0.0103 between left settings. The simultaneous marginal difference radius is 0.08836. No resolved marginal violation. For the predeclared first basis, $P(+,A)$ is 0.3791 north and 0.1208 south. The [difference](axes-test.csv) is $0.2583\pm0.04418$ compared with zero for an axial law and 0.25 for the deliberately altered table.
* Seed 262200, $N=10000$ independent launches per setting. A union bound at 99% for 16 cells gives $b=\sqrt{\log(3200)/(2N)}+0.002$ including a stipulated per-cell bias. First investigate any marginal discrepancy exceeding $4b$. Reject the joint equal-angle prediction for the primary comparison above $2b$ in absolute value. At the stipulated effect, $4b<0.25$ suffices on the coverage event, or 1,103 launches per setting. Do not count the quadrature grid as experimental trials. A primary discrepancy can reflect angular misalignment, wrong tag identification, clock drift or dependence on another source axis. Check the actual analyzer rotations independently using reference states or a second instrument. An arbitrary Borel response has no model-independent conversion from angular error into probability error. Verify the probability budget separately. Do not drop untagged events to manufacture the ideal binary setting. See [26T on misses](steering-proof.md#exact-cost-of-lost-tags-for-a-binary-event).
* A continuously sampled azimuthal check or a resolved failure can challenge the premises. A finite null cannot establish axial symmetry for all settings. A classical sampler that draws the joint table centrally reproduces this comparison. None of these numbers came from laboratory measurements.

**Status.** Conditional prediction internal to the tagged family. The argument discards equivalence with direct preparations. It uses axial symmetry, geometry of the four assignments, calibrated perfect correlations and observed probabilistic events. Establishing those independently is the remaining physical problem.
