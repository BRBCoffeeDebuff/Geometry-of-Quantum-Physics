# 80U · Four tilts and a direct repeat

[Index](README.md) · [Prior work and test design](fivetilts-protocol.md) · [Program](fivetilts.py) · [Data](fivetilts-data.csv) · [Convex search](fivetilts-grid.csv) · [Trials](fivetilts-trials.csv) · [Risk](fivetilts-risk.csv) · [Replay](README.md#replay)

**Count disagreements after small turns of the last analyzer. Occasionally leave it exactly where it was.** Five possible final settings suffice to test a bound on how strongly the device responds to a change of its incoming arrow. The device can move the arrow as far as it wants. It can even get some repeats wrong.

In the main example an ideal qubit gives **1.392%** disagreement. The model with mean slope at most one gives at least **2.094%** even with the specified small errors in the last axes, before other detection biases. This is a conditional distinction. We have no evidence that a physical detector implements such an arrow or obeys the slope bound.

![With perfect repeats the required disagreement is linear at small angles while projection gives a quadratic law. A wrong-sign component can lower the tilted rate but is revealed by repeats.](fivetilts.png)

## A five-setting protocol

Use the [80T perpendicular pure input](midline.md) and a first projective measurement on $n$. Let $Y$ be the first sign. After the update, independently choose between a repeat with probability $1/3$ and one of four tilts with probability $1/6$ each. The tilted axes are

$$
 n\cos\theta+u\sin\theta,\qquad u\in\{e,-e,k,-k\},
$$

where $(e,k,n)$ is orthonormal and $\theta=.29$ radian. The tilt is on the Bloch sphere, about 16.62°. Measure the last sign. Keep every launch. Let $D$ be the ideal disagreement probability averaged over the four tilts and $R$ the disagreement on repeats. With relative weight $\rho$ on repeats the total probability is $(D+\rho R)/(1+\rho)$. The main design has $\rho=1/2$. The ordinary quantum calculation gives $D=\sin^2(\theta/2)$ and $R=0$.

As in [80T](midline.md), let $m(x)=E[n\cdot x'\mid x]$ and let $\bar x$ be the reflection of $x$ across the equator. Use just the upper bound

$$
 m(x)-m(\bar x)\le2K t,\qquad t=n\cdot x>0.
$$

A $K$-Lipschitz mean in chord distance suffices. This condition compares opposite inputs, without requiring a derivative or even continuity elsewhere. The first and last readouts are signs. No smoothness of each random realization is assumed. The last choice must remain independent of the post-state.

## Why a direct repeat matters

Write $w=Y n\cdot x'$. For the moment take exact axes. The four transverse components include one at most $-\sqrt{1-w^2}/\sqrt2$ after multiplying the arrow by $Y$. Hence at least one tilted reading disagrees when $0\le w<g$, where

$$
 g=\frac{\sin\theta}{\sqrt{1+\cos^2\theta}},\qquad 0<\theta<\pi/2 .
$$

For $w<0$ a repeat disagrees. At least two tilts then disagree, and all four do when $w<-\sin\theta$. Write $D_x,R_x$ for fractions evaluated on that particular outgoing arrow. An elementary lower envelope is

$$
 D_x+\rho R_x\ \ge\ \frac{(g-w)_+}{4g},
 \qquad \rho\ge\max\{1/2,(1/g-3)/4\}.
$$

For $-\sin\theta\le w<0$ the right side is at most $(1+\sqrt2)/4$ and the left at least one. For more negative values check $w=-1$. For nonnegative $w$ use the one forced tilt. The argument uses strict sign reversals, so zero ties may be resolved either way.

Given the absolute incoming height $T=t$, the reflected pair is equally likely and $E[w\mid T=t]\le Kt$. Apply convexity and integrate with $f(t)=4\sqrt{1-t^2}/\pi$ from [80T](midline.md). The measured constraint is

$$
 \boxed{D+\rho R\ge\frac{J(g,K)}{4g},\qquad
 J(g,K)=\int_0^1(g-Kt)_+ f(t)\,dt.}
$$

With $a=\min(1,g/K)$, $K>0$, this integral equals $gF(a)-4K[1-(1-a^2)^{3/2}]/(3\pi)$, with $F$ the height CDF. For $K=0$ it equals $g$. At small tilt and fixed positive $K$, the lower bound on the unnormalized score is asymptotic to $\theta/(2\sqrt2\pi K)$, whereas the projected score is asymptotic to $\theta^2/4$. No finite slope can match every small angle including repeatability.

### Is the ideal bound tight?

For $K>0$ use a tiny positive $\delta$ and two kinds of outgoing direction. Measure heights and azimuths after multiplying by the first sign. At height $\min(Kt,\delta)$ point the transverse part along one of the four bearings. Exactly one tilt disagrees for small enough $\delta$. At height $g+\delta$ use a transverse diagonal. No tilt disagrees. In both cases repeat perfectly. Choose the high direction with probability $\max(0,\min(1,(Kt-\delta)/g))$. Thus the conditional mean height is $\min(Kt,g+\delta)$, satisfying the bound. As $\delta$ decreases to zero the score tends to the displayed lower limit. This proves sharpness as an infimum. Randomizing among the four rotations makes all four individual tilted rates equal.

Now allow a mixture of height $g+\delta$ on a diagonal and height $-1$ with probability $(g+\delta-Kt)_+/(1+g+\delta)$. It has the same mean response. The negative pole disagrees at every setting. Without repeats the tilted rate approaches $J(g,K)/(1+g)$. At $K=2$ and $\theta=.18$ this is .004596, below the quantum target .008078. By mixing with a higher tilted rate the device could pass that one tilted average. It pays extra repeat errors. For $\rho=(1/g-3)/4$ here the repeat charge precisely restores the bound. We do not infer perfect repeatability from a small tilted count.

## Robust version and an instrument decision

Allow each actual last axis to be within chord distance $\eta=.002$ of its intended value, with calibrated first axis. For $\theta=.29$ replace $g$ by the conservative $g_0=.2$. At $w=g_0$ the forced tilt has negative margin $\sqrt{1-g_0^2}\sin\theta/\sqrt2-g_0\cos\theta>.002$. From $-.002$ up to $g_0$ at least one tilt disagrees. Below $-.002$ the repeat disagrees. For $-.4\le w<-.002$ at least one tilt also disagrees. Below $-.4$ all tilts disagree since $.4\cos\theta-\sqrt{1-.4^2}\sin\theta>.002$. These ranges give

$$
 D_x+\tfrac12 R_x\ge \frac{(g_0-w)_+}{4(g_0+\eta)}.
$$

In the middle negative interval the right side is at most $.6/.808<.75$. The same reflection argument gives the model rate at least .0209402 at $K=1$. The quantum upper prediction using angular error $2\arcsin(\eta/2)$ in the tilt and repeat probabilities is .0141104, rounded up. The nominal geometry gives .0139187. The auxiliary bare rates in the first data row use the conservative $g_0$ as a numerical comparison only. Bounds with finite orientation error refer to the weighted score.

For 24,000 independent launches count unresolved pairs as disagreements. Reject the mirror bound $K\le1$ under the stated assumptions at **420 or fewer** disagreements. With an additional total probability bias of .0005 in either direction, the binomial false rejection bound is .000542 and the miss bound .000130. Establish the preparation, sign fidelity, sequence, late choice, alignment and loss budget independently. The slope hypothesis concerns a conditional mean of an unobserved direction. Testing an engineered model would require controlling that direction or deriving its sensitivity from independently characterized dynamics. The other slopes and settings are numerical controls, outside the primary test.

## Independent checks

Run `python3 -B LocalExchange/fivetilts.py` with the [replay environment](README.md#replay), seed 80021. A discrete lower convex hull of directly evaluated tilt and repeat counts optimizes over mixtures at fixed mean. With 5,120 heights and 256 bearings its ideal rate was .022016 against .021828 analytically. Azimuth refinement mattered even at fixed height resolution. In 620,000 direct draws per construction the extreme positive rule gave .021882 and a cosine redraw .014039 for nominal axes. At the held-out .18 tilt, slope two and a flipped-pole component produced .004509 tilted disagreements and .004569 on repeats. These numerical experiments are not laboratory trials.

**Assessment.** This removes perfect-repeat and travel-limit assumptions from a finite comparison. It retains the sign and input laws, and a sensitivity assumption in the device. A smooth finite-time map with bounded derivatives has some finite slope, but the bound can grow with available time. Next test what a variable stopping time costs if smooth dynamics are required.
