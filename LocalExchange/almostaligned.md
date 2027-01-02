# 79H · An almost aligned source

[Index](README.md) · [Prior work and test design](almostaligned-protocol.md) · [Program](almostaligned.py) · [Data](almostaligned-data.csv) · [Moments](almostaligned-moments.csv) · [Refinement](almostaligned-refine.csv) · [Directions](almostaligned-fixed.csv) · [Trials](almostaligned-trials.csv) · [Design](almostaligned-design.csv) · [Replay](README.md#replay)

**A very straight beam can still tilt from shot to shot.** Its forward component falls like the square of a small angle. Its sideways component changes in proportion to the angle itself. If a receiver exploits the sideways tilt, a small polarization error can buy a surprisingly large saving in the amount it moves.

At mean forward polarization .9999 the minimum fraction moved in the [two-pad model](movetheanswer.md) lies between **.33075254 and .33080256**. For a perfectly aligned beam it is exactly one third. The difference in transfer is about 25 times the polarization defect. We must get the answer frequencies right at *every* analyzer angle, including those close to certainty.

![A distribution of tilts works for every horizontal axis. The saving per square root of alignment defect approaches a precise limit.](almostaligned.png)

One tempting recipe puts all the tilts on a single ring. Retaining the optimal leading decision rule with this simpler source misses some frequencies by nearly five percentage points. Changing the rule rescues the frequencies but costs a little more motion. Both controls are in the [angular trials](almostaligned-fixed.csv).

The calculation below uses no score for the quality of a hidden fit. It gives the receiver access to the incident polarization, the analyzer setting and a preparation reference. Whether the hardware actually has that information is a separate question.

## Conditional result

The analyzer $n=(\sqrt{1-z^2}\,e,z)$ has independent uniform $z\in[-1,1]$ and planar unit vector $e$. The incident Stokes vector $r=(v,1-d)$ is chosen first and independently, with $|r|\le1$, $Ed=\eta$, $A=1-\eta$. A binary record $f$ can use any additional randomness. Require $E[f\mid n]=p(z)=(1+z)/2$. Initially the plus pad contains $q=(1+n\cdot r)/2$. All of one unit must finish in the chosen pad. Direct motion is $|f-q|$ and gross motion cannot be less. Use uniform probability averages throughout. By independence,
$$
 W=E|f-q|=\tfrac12-E[(n\cdot r)f]
 =\tfrac13-E[\sqrt{1-z^2}\,(e\cdot v)f]+E[d z f].
$$
This uses $Ez f=1/6$. Let $W_*(\eta)$ be the infimum. Define
$$
 H(z)=\tfrac14(z\sqrt{1-z^2}+\arcsin z),\quad M=H(1)=\pi/8,\quad
 V=\int_0^1 H(z)^2dz=\frac{\pi^2}{64}-\frac4{45}.
$$
For $\eta\downarrow0$ the first two corrections are sharp,
$$
 \boxed{W_*(\eta)=\tfrac13-\sqrt{V\eta}+B\eta+o(\eta)},\qquad
 B=\frac{17\pi^2/768-128/945}{8V}=.1588590662\ldots .
$$
The leading coefficient is .255584976. For $0\le\eta\le V/M^2$ explicit bounds are
$$
 \tfrac13-\sqrt{V\eta(1-\eta/2)}-\tfrac\eta4
 \ \le W_*(\eta)\le\
 \tfrac13-\sqrt{V\eta(1-M^2\eta/(4V))}+\tfrac\eta4.
$$
Take the larger of the lower bound and [32F's first-moment bound](../Receivers/hemisphere-proof.md). The new finite lower bound improves it sufficiently near zero, while the older one is stronger at .01. The series alone is not a finite-error bound.

## Why this particular curve appears

Choose any $c>0$. Set $s=\sqrt{1-z^2}$ and $x=e\cdot v$. Regardless of the answer,
$$
 s x f\le s(x+cH(z))_+-c s H(z)f .
$$
Since $dH=s\,dz/2$, integrating the first term over height gives
$$
 \int_{-M}^M(x+cu)_+du
 =\frac{(x+cM)^2-(|x|-cM)_+^2}{2c}.
$$
The azimuthal mean has $Ex=0$ and $Ex^2=E|v|^2/2$. Integration by parts gives $E[sH(z)f]=(M^2-V)/2$. Consequently
$$
 E[s x f]\le E|v|^2/(4c)+cV/2
 \le(2\eta-\eta^2)/(4c)+cV/2 .
$$
The last step uses $|v|^2\le2d-d^2$. Minimize in $c$ and use $|E[d z f]|\le\eta/4$ by averaging positive and negative heights for each input. This proves the finite lower bound. The case $\eta=0$ follows directly. The inequality uses the full response only through one **weighted** integral. This weight is fixed by the geometry of the sphere.

## Can one source work in all directions?

Equality in the first part asks for a planar random vector $X$ whose projection on *every* unit axis has the law of $H(Z)$, $Z$ uniform on $[-1,1]$. Then $|X|\le M$, $E|X|^2=2V$ and the rule
$$
 f=1\{e\cdot X>-H(z)\}
$$
has exactly the target rate. At the poles use the certain answers. Prescribing a one-dimensional projection separately for each analyzer would violate preparation independence. Here is an explicit simultaneous construction.

The required density is $g(H(z))=1/\sqrt{1-z^2}$. Put $L=M^2$ and $h(t)=g(\sqrt t)\sqrt{L-t}$ for $0\le t<L$. This profile decreases to zero. To verify the sign, with $0<z<1$ and $a=1-z^2$ the needed inequality is $H^2+H a^{3/2}/(2z)\ge M^2$. The left side tends to $M^2$ at 1 and has derivative $a^2/(4z)-H\sqrt a/(2z^2)\le0$ since $H\ge z\sqrt a/2$. The endpoint limit of $h$ follows by $M-H(z)$ of order $(1-z)^{3/2}$.

Choose a radius $R$ by its squared-radius survival function
$$
 S(u)=\int_u^L\frac{g(\sqrt t)}{\sqrt{t-u}}\,dt
 =\int_0^1\frac{h(u+(L-u)y)}{\sqrt{y(1-y)}}dy.
$$
It decreases from one to zero, so defines a distribution. Let $X$ have this radius and independent uniform azimuth. Given $R$, the projection density is $1/(\pi\sqrt{R^2-x^2})$ inside the circle. Applying the first integral to the mixed density returns $\Pr(R^2>u)$ by the beta integral. This transform is injective. Applying it again in the squared variable gives $\pi\int_u^L g(\sqrt t)dt$ by interchanging integrals. Thus the constructed projection is exactly the requested one. All directional projections determine the vector law by characteristic functions.

For simulation, draw $Z$ uniformly on $[0,1]$, put $t=H(Z)^2$, draw an independent uniform $U$ and solve $h(t')=U h(t)$. Then $R^2=L(t'-t)/(L-t)$. Conditioning on $t$ and changing variable to $y=t/L$ gives the second expression for $S$. The code uses $Z=\cos\theta$ near the rim to avoid cancellation.

## Attaining the saving

Take $v=cX$ and $d=1-\sqrt{1-c^2R^2}$. With the preceding rule the transverse gain is exactly $cV$ by equality in the threshold calculation. Choose $c$ to give $Ed=\eta$. For $\eta\le V/M^2$ continuity and monotonicity give such a choice with
$$
 \sqrt{\frac{\eta}{V}\left(1-\frac{M^2\eta}{4V}\right)}
 \le c \le \sqrt{\eta/V}.
$$
Indeed $c^2V\le Ed\le2c^2V/(1+\sqrt{1-c^2M^2})$. These two endpoint substitutions prove the bracket and hence the finite upper bound. Further, $c=\sqrt{\eta/V}+O(\eta^{3/2})$ and $d/\eta\to R^2/(2V)$ uniformly. The coefficient of $\eta$ in this realization is $E[R^2 z f]/(2V)$.

To evaluate it, hold $x=e\cdot X$ fixed. The height integral of $z f$ is $(1-H^{-1}(x)^2)/4$. For nonnegative $x$ the conditional mean of $R^2-x^2$ times $g(x)$ is $\int_x^M t g(t)dt$ by integrating the circle density at fixed radius. By symmetry and $x=H(z)$,
$$
 8VB=\int_0^1(1-z^2)\left[H^2+H'(z)\int_z^1 H(t)dt\right]dz .
$$
Substitute $\int_z^1 H=M-zH-(1-z^2)^{3/2}/6$ and integrate by parts. The remaining moments are $V$ and $\int_0^1 z^2H^2 dz=\pi^2/192-68/4725$, obtained by $z=\sin\theta$. This gives the stated value.

## Why a different rule cannot improve the second term

Consider any sequence approaching the infimum within $o(\eta)$. Rescale $X=v/\ell$ with $\ell=\sqrt{\eta/V}$. Then $E|X|^2\le2V$ and $J=E[s(e\cdot X)f]\le E|X|^2/4+V/2\le V$. The construction and the vertical bound force $J\to V$.

The joint laws of $(X,n,f)$ are tight. Along any weakly convergent subsequence the marginal independence of $X,n$ and the prescribed $(n,f)$ law persist. The transverse gain passes to the limit by the second moment bound and continuity of $s e=n_\perp$. In the limit $E|X|^2\le2V$ by lower semicontinuity, so the same inequalities force equality. Equality in the discarded square implies $|X|\le M$ by independent directions. Equality in the positive part fixes the sign rule almost surely, since the boundary has zero height probability. The full target then determines the projection distribution for almost every axis at almost every height. Monotonicity and continuity of the target fix the distribution everywhere, and continuity of characteristic functions extends from almost every direction to all directions. Hence the limit is the unique law just constructed.

The second moments also converge, so $|X|^2$ is uniformly integrable along that subsequence. The variable $d/\eta-|X|^2/(2V)$ is nonnegative even for partially polarized pulses and its mean tends to zero. It follows that $E[d z f]/\eta\to B$. The remaining term $\ell(V-J)$ in the excess over $1/3-\sqrt{V\eta}$ is nonnegative. This proves the matching lower expansion for every sequence. It gives no exact optimizer at positive defect.

## A test needing no estimate of the entire response

Before substituting the target, the same positive-part proof works for **any** label law. With $A\ge1-\eta_0\ge0$, the observable score satisfies
$$
 E[\,|f-q|+(z-csH(z)) f\,]\ \ge\
 1/2-\eta_0/4-\eta_0(2-\eta_0)/(4c)-cM^2/2 .
$$
One could also use a separately metered transfer capped at one if it is claimed to cover the direct transfer. The direct score checks consistency of the pre-transfer wave, analyzer sampling and action accounting. It does not verify that action physically moved. A resource claim needs independent current or flux meters.

For one deliberately stringent [design](almostaligned-design.csv), take $\eta_0=.0001$, $c=.03912495233251$. The bound is .49568033. Use an independent classical preparation-axis polarimetry sample of two million readings. Proceed with this rejection rule only when mean observed defect is at most .00005 with absolute bias bounded by .00001. At true defect above .0001 the chance of passing is at most $\exp(-8)$ by the multiplicative Chernoff bound for $d/2\in[0,1]$.

For 30 million independent score readings in $[-1,2]$ allow absolute bias .00025. Reject the joint receiver claim below .49443032. Hoeffding and the first test give combined false rejection below .00161. Keep all launches, including failed preparations. Charge losses, gain error, meter disturbance and rejected records against those allowances or declare the design inconclusive. Enforce independent random analyzer directions tested against known inputs. The size is for the single stated test and illustrates how expensive a small difference is. At the target law the label term is .16492778. The exact one-moment improvement at this alignment is only about .000038 in the transfer bound, well below this design's resolution.

Ordinary classical optics gives the pre-transfer shares. Quantum mechanics gives a single ideal photon count with probability $p$ without a simultaneous noiseless meter of the incident shares. Neither account implies this internal redistribution. An apparent violation here would first challenge the wave or meter assumptions.

## Reproduction and failures

Run `python3 -B LocalExchange/almostaligned.py` in the [pinned environment](README.md#replay). The [radial integrals](almostaligned-refine.csv) use 36, 96 and 240 nodes per sampling coordinate with separate azimuthal refinement. The final $B$ differs from the analytic result by less than $6\,10^{-12}$. [Seven even moments](almostaligned-moments.csv) check the radius against projection integrals. The [main table](almostaligned-data.csv) separates the proven brackets, constructed cost and asymptotics. [Direct trials](almostaligned-trials.csv) use seed 79008 and 320,000 draws. Paired comparisons remove the common aligned transfer fluctuation. The numerical integral estimate of the second coefficient uses $2d=c^2 R^2+d^2$ to avoid subtracting nearly equal quantities.

For a single ring use $\cos\phi>-\sin(\pi z/2)$ to recover the rates. Integrating the selected horizontal component gives $\sqrt{\eta(2-\eta)}\,J_1(\pi/2)/\pi$ with $J_1$ the Bessel function, and vertical penalty $\eta/6$. This follows by integrating $\sqrt{1-z^2}\cos(\pi z/2)$ over height. It loses at leading order. Keeping the original threshold on a ring of scaled radius $M$ instead gives $1/2+\arcsin(H(z)/M)/\pi$. The first debug check expected a miss greater than .05. It failed at .048746875 on the chosen grid. The code now tests the actual arcsine law and retains the registered .006 rate tolerance. These are mathematical comparisons and simulations.
