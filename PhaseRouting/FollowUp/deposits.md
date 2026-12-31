# 13 · What two meters can establish

Imagine one tuning fork feeding two nearly identical resonators. If the resonators match exactly and the links are equal, they must share whatever arrives. Changing their pitches by a very small amount cannot turn an even split into a one-sided result in a fixed time. There is a catch. Both resonators can also be almost silent. The third meter, on the center, distinguishes these stories.

**Finding.** The proposed binary floor holds for the larger measured deposit. Keeping the actual frequency difference improves the slow-sweep floor by a factor approaching $4\pi/3$. At selected durations a separate error-controlled calculation proves that both ports receive at least 20% throughout that stronger interval. At 70/30 and $T=32$ a tighter computation puts the fraction satisfying **both** the 75% cap and the 20% minimum above 47.03%. The 20% cutoff is a reporting choice.

**What to measure.** Prepare equal links with a programmed uniform share, calibrate the incident wave action $N$ separately on each run and record both signed changes in rotor action divided by $N$. At the turn measure central wave action divided by $N$ independently. In a mode emulator use calibrated modal intensities as proxies and test the torque identity separately if actual reservoirs are present. For an oscillator at a known free frequency measure action as energy divided by angular frequency, with the interaction switched off. Count every launch, retaining misses, saturation flags and apparent conservation failures. Histogram the triples, report the larger and smaller deposits and keep the central reading. No knowledge of the hidden winner is required. A binary click cannot measure these fractions.

## Predictions and checks

The specified linear column equation is also the ordinary coupled-wave prediction. For prescribed $X$ a passive, number-conserving quantum network driven by the same matrix gives identical **mean** occupation fractions for one occupied input mode. A single-particle counting experiment samples one port or the center. It does not return a fractional triple. See [experimental design](experiments.md).

Numbers below are percentages. The angular floor uses the exact inverse below. Other columns use the 12,800-point midpoint grid at $p=.7$. The final column counts capped trials with $q_0>.05$ as a fraction of **all** trials.

T | proposed floor | angular floor | max ≤ .75 | both ≥ .20 | both tests | capped with center > .05
---:|---:|---:|---:|---:|---:|---:
1 |21|79.736|100|0|0|100
8 |2.625|10.986|100|100|100|16.086
16 |1.3125|5.497|43.781|28.539|26.023|35.016
32 |.65625|2.749|47.148|63.406|47.148|0
128 |.16406|.6872|8.516|10.617|8.516|0
512 |.04102|.1718|2.859|3.570|2.859|0
2048 |.01025|.04295|.9531|1.1797|.9531|0

The observable and hidden counts happened to agree across these grids. No off-target deposit above .75 was seen under the nominal controls. This coincidence is insufficient to prove equality. With a link angle .2 instead of $\pi/4$ at $T=32$ and the tie, port 1 receives .95381. By continuity just to the right, port 2 is the winner by score but port 1 still receives above .75. This also shows why symmetry matters. With all links off the cap holds everywhere and sharing fails everywhere. Even the nominal sweep at $T=1$ has each deposit below .02 on the fine grid. Sweep performance need not improve monotonically.

## Proof for binary inputs

Use the supplied frequency units, $0<p<1$, $0\le x=X\le1$, $T\ge1$. Write $P=p(1-p)$, $G=|x-p|/P$, $M=\max(q_1,q_2)$ and

$$
F(x)=d_1-d_2=\frac{x-p}{(x+p)(2-x-p)},\qquad \Delta=|F(x)|.
$$

Replace the two detunings by their common midpoint. Remove constant offsets by a diagonal unitary. Exchange symmetry now gives equal populations, each at most $1/2$, because there is unit total norm. The two generators differ in operator norm by $T\Delta/2$ in scaled time. Integrate the derivative of the product of one inverse propagator with the other. Unitarity gives a final vector distance at most $T\Delta/2$. For unit vectors $u,v$ a projector probability changes by at most $\sqrt{1-|u^\dagger v|^2}\le\|u-v\|$ (diagonalize the difference of their rank-one projectors). Apply this **separately to both ports**. Since $t/(1+t)$ has slope at most one on nonnegative scores,

$$M\le\tfrac12+T\Delta/2\le\tfrac12+TG/2.$$

Thus $[p-P/(2T),p+P/(2T)]$ is sufficient. Its left endpoint is at least $p/2$, its right at most $(1+p)/2$, and the length is $P/T$. Uniform $X$ gives the stated floor. No inference from $q_w$ alone was used. Full support alone yields positive mass but supplies no numerical floor.

### A stronger interval and an actual split

Compare instead with the **fixed** tie $x=p$, whose detunings are both .5. The two frequency changes have opposite signs, with zero at the center. Subtract their midpoint times the identity, an unobservable common phase. The residual norm is again $\Delta/2$. In the interaction picture the ray moves at speed equal to the standard deviation of this perturbation (subtract the parallel component of the derivative), at most $T\Delta/2$. Its endpoint angle, in the convention $\arccos|\langle u,v\rangle|$, is at most this path length. Equivalently use [Takahashi (6–8)](https://arxiv.org/pdf/2112.12631#page=3). Distance to each coordinate ray is 1-Lipschitz in this angle. With $c_*=q_0(p,T)$ and $\theta_*=\arccos\sqrt{(1-c_*)/2}$,

$$|\arccos\sqrt{q_i(x,T)}-\theta_*|\le T\Delta/2,\qquad i=1,2.$$

Since $\theta_*\ge\pi/4$, $T\Delta\le\pi/6$ implies $M\le.75$. If also $c_*\le.10$ then $\theta_*+\pi/12\le\arccos\sqrt{.20}$, so **both** deposits are at least .20 on the same interval. An independently calibrated upper bound on the tie remainder suffices. For a general lower cutoff $b$ and upper cutoff $a$ use the nonnegative radius $\min(\theta_*-\arccos\sqrt a,\arccos\sqrt b-\theta_*)$ when both differences are nonnegative. For the cap alone the dark amplitude $(u_1-u_2)/\sqrt2$ also grows at angular speed at most $T\Delta/2$ because its sole coupling is to the bright sum. This gives $|q_1-q_2|\le\sin(T\Delta)$ up to $T\Delta=\pi/2$.

$F'=p/(x+p)^2+(1-p)/(2-x-p)^2>0$. Define $H$ as its inverse clipped to 0 below $F(0)=-1/(2-p)$ and 1 above $F(1)=1/(1+p)$. The sufficient probability is

$$L(p,T)=H(\pi/(6T))-H(-\pi/(6T)).$$

This handles small gains and clipping. It contains the original interval. Since $F'(p)=1/(4P)$, $L\sim4\pi P/(3T)$ at fixed $p$. It is a lower bound, not an asymptotic prediction for the actual fraction. If the integrated residual generator error after scalar removal is at most $\eta$, add $\eta$ to the angular budget. Readout errors affect the reported thresholds separately. Unknown loss breaks the unitary argument.

### Computer-assisted proof for the specified pulse

[certificate.py](certificate.py) uses integers and fractions. The only rounded output column in [certified.csv](certified.csv) containing a population is for display. The proof uses the rational values internally. At the tie, $c_*<.01$ at $T=8,32,128,512,2048$, **independent of p**. For $p=.70$ let $B=\{\min(q_1,q_2)\ge.20\}$ and $A=\{M\le.75\}$. The interval cover certifies

* $T=8$: $A\cap B$ holds everywhere, including both endpoints.
* $T=32$: $3853/8192\le\Pr(A\cap B)\le\Pr(A)\le15483/32768$. In decimals the outer limits are .4703369140625 and .472503662109375. The bound allows unresolved intervals. It needs no monotonicity of the populations.

**How to audit the certificate.** Go to center, bright sum and dark difference coordinates, subtract $I/2$, and divide time into $4T$ pieces of length $1/4$. On each unit local interval the scaled diagonals are $(a-.5)/4,(d_1+d_2-1)/8,(d_1+d_2-1)/8$, with links $(1-\cos(2\pi s))/20$ and $(d_1-d_2)/8$. Build degree $l=18$ polynomials by the differential equation, passing their exact endpoint sums to the next piece. All coefficients are integers divided by $S=10^{22}$. Bounds below are in units $1/S$.

1. Machin's identity and alternating series bracket $\pi$. For the cosine and sine pair, the rate differs from the stored rate by less than 2 units. The sum of absolute polynomial coefficients in real units is checked below 5. The rotation equation residual through degree $l-1$ costs at most $2\sum_{j=1}^l j=l(l+1)$ units from flooring, plus 10 for rate uncertainty. The last derivative mismatch is bounded by rate times the absolute final coefficients rounded up. Orthogonal propagation adds these error bounds over pieces, including partial intervals.
2. For the wave, the first $l$ residual coefficients cost at most $6\sum j$ units for six real components. Higher degrees come only from multiplying the generator and wave polynomials. The variable tail sums their absolute products of degree at least $l$ before rounding up. The generator approximation has operator error below $l+8$ plus the accumulated trigonometric error in the same units, by row sums. The polynomial wave norm is checked below 6 by coefficient sums. Duhamel against the **true** unitary evolution bounds the vector error by the sum of these integrated residual bounds. No stability of a floating integrator is assumed.
3. For a cell around $x$, a norm error $e<10^{-8}$ costs at most $(2+e)e$ in probability. Add $T/2$ times the largest change of signed $F$ to either endpoint, by the same scalar-removal argument since the detunings move oppositely. Count a cell inside only if both cutoffs hold throughout. Exclude it only if one deposit exceeds .75 throughout. Bisect ambiguous cells to depth 15, charging the unresolved length only to the upper bound.

The proof is conditional on the code and integer arithmetic, without formal proof-assistant verification. These are continuum enclosures for the model, not confidence intervals.

### Numerical audit

[star.cpp](star.cpp) composes no split steps. It calculates coefficients of the original three coupled equations in a shifted frame by Taylor convolution. [model.py](model.py) also integrates unshifted complex amplitudes and torques by DOP853. The independent [joint table](joint.csv.gz) stores every triple. See [summaries](summary.csv), [checks](checks.csv), [controls](controls.csv). At 2048 the estimates at 3,200, 6,400 and 12,800 points are .9375%, .953125%, .953125%. Agreement at the last two resolutions does not certify quadrature accuracy. The [next note](edge.md) studies the observed width.

### More than two ports

The closest pair proof does not exclude a large deposit elsewhere. A different sufficient event works. Put $X=(1-r)p+rY$ for **any** simplex point $Y$, with $r=\min(1,p_{\min}/(2T))$. Then $|d_i-.5|=|X_i-p_i|/[2(X_i+p_i)]\le1/(4T)$ for every port. At the all-equal reference each deposit is at most $1/m$. Comparison now bounds all of them by $1/m+1/4$. Uniform simplex volume gives at least $r^{m-1}$ for the observable cap. This deliberately weak result is separate from the hidden-winner formula. The latter's translated simplex proof in Note 12 is valid because subtracting $a p_j$ for all $j\ne i$ maps the event to the winner cell with residual total $1-a(1-p_i)$, ignoring measure-zero ties. Neither proof is uniform as a gain vanishes. At a zero gain the definition of the active system must change.
