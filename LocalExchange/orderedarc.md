# 75H · A rising population can still require a reversal

[Index](README.md) · [Prior work and test design](orderedarc-protocol.md) · [Program](orderedarc.py) · [Data](orderedarc-data.csv) · [Grid optimization](orderedarc-mesh.csv) · [Holdouts](orderedarc-holdout.csv) · [Trials](orderedarc-trials.csv) · [Replay](README.md#replay)

Suppose one arm of a wave carries 40% of the intensity at an early stop and 50% later. The average is moving in the right direction. Could every individual wave be moving forward along the same shortest arc?

Mix the arms on a balanced analyzer as a second check. If the first reading has the full contrast possible at 40%, the later positive output must have probability at least **90.82%** to two decimals. An equal mixture of waves wholly in one arm or wholly in the other gives just 50%. No distribution of forward speeds and pauses can explain all four readings together.

![Two points that each belong to the semicircle fail to belong to the region of ordered pairs](orderedarc.png)

This uses one laboratory. A calibrated initial direction is needed again. The [bypass comparison](clockbypass.md) can test contrast without that direction but cannot locate the two points on an oriented arc by itself.

## Preparation and simplest comparison

Start with the real two-component signal $(1,0)$. Let a rotation about the fixed $Y$ axis take it to $(\cos(\theta/2),\sin(\theta/2))$ for $0\le\theta\le\pi$. Every forward schedule gives a shortest ray arc of length $\pi/2$ from arm zero to arm one. Prescribe two intermediate times and one common distribution of schedules independent of which stop and analyzer are selected. There is no speed cap. At each stop read on fresh launches

* the arm-one probability $t=\sin^2(\theta/2)$,
* the positive $X$ probability after a balanced mixer, $1/2+f(t)$ with $f(t)=\sqrt{t(1-t)}$.

For a classical normalized wave these are also the intensity in arm one and the intensity in the sum port, by squaring $(\sqrt{1-t}+\sqrt t)/\sqrt2$. Fixed input intensity or per-launch normalization is essential. The binary experiment uses the usual quantum probabilities for those same projections. There is no derivation of the binary record here.

Write $T,U$ for the launched wave's two hypothetical arm populations. Ordered angles are equivalent to $0\le T\le U\le1$. Any such pair can be extended to a continuously driven forward half-turn by interpolation of angles. Let $a,b,c,d$ denote the averages of $T,U,f(T),f(U)$ respectively. One stop alone allows exactly $0\le c\le f(a)$ because the graph is concave and its chord is zero.

For the opening example $c=f(.4)$ forces $T=.4$ almost surely by strict concavity. Thus $U\in[.4,1]$. The chord on that interval gives $d\ge f(.4)(1-b)/.6=.408248\ldots$ for $b=.5$. In general the first reading need not be pure.

## Exact test for two arbitrary stops

Require $0\le a\le b\le1$ and the two one-stop tests. Define

$$
 L(a,b,c)=\max\left(0,\frac{(1-b)c-\sqrt{(b-a)(1-b)}\sqrt{a(1-a)-c^2}}{1-a}\right)
$$

with value zero at $a=1$. The complete remaining requirements are

$$
 d\ge L(a,b,c),\qquad c\ge L(1-b,1-a,d).
$$

Equivalently the upper endpoint for $d$ is

$$
 H(a,b,c)=
 \begin{cases}
 f(b) & a=0\ \text{or}\ c\ge a\sqrt{(1-b)/b},\\
 c+\sqrt{(b-a)(1-b-c^2/a)} &\text{otherwise}.
 \end{cases}
$$

Take the $a=0$ branch first. Equal means force $T=U$ almost surely and $c=d$.

**Proof of the lower endpoint.** For each realized pair hold $T$ fixed and replace $U$ by a draw from $T,1$ with conditional mean $U$. This preserves $a,b,c$ and can only reduce $d$ by concavity. Call the new fourth mean $z$. Let $w$ be the mass assigned to the option 1, and $D=b-a$. On that group total first population is $w-D$ and total missing population is $D$. On the other group those totals are $b-w,1-b$. Apply Cauchy–Schwarz to $\sqrt T$ and $\sqrt{1-T}$ separately on the two groups,

$$
 (c-z)^2\le D(w-D),\qquad z^2\le (b-w)(1-b).
$$

For $D>0,\ b<1$ this is $(c-z)^2/D+z^2/(1-b)\le a$. The smaller root clipped at zero is $L$. Thus $d\ge z\ge L$. For $b=1$ the second point is fixed at one. For $D=0$ use equality of the two points.

If $L>0$ take $z=L$ and $w=b-z^2/(1-b)$. The ellipse equality gives $D\le w\le b$. Put mass $w$ at $(1-D/w,1)$ and the rest at $((b-w)/(1-w),(b-w)/(1-w))$. This achieves both equalities. If $L=0$ then $c\le\sqrt{aD}$ except for the already covered equal or boundary cases. Give $U$ a binary distribution with mean $b$. On $U=0$ take $T=0$. On $U=1$ mix a constant $a/b$ with a binary draw of that mean to realize any such $c$. This also covers $b=1$.

**Upper endpoint.** Reflect and interchange the stops via $(1-U,1-T)$ to obtain the second inequality. Its left constraint on $d$ becomes active below $c=a\sqrt{(1-b)/b}$. Solving the reflected lower-root equality there yields the second branch of $H$ and the reflected extremizer attains it. Above that threshold put $U=b$ on all launches and mix $T=a$ with the law on $0,b$ of mean $a$. This spans the stated range of $c$. Mixing the upper and lower constructions at fixed $a,b,c$ fills the interval for $d$.

## A short falsification test

The two group inequalities already imply $c-d\le\sqrt{a(b-a)}\le a/4+(b-a)$. Thus $S=c-d-b+.75a\le0$. Equality occurs at $a=.4,b=.5,c=.2,d=0$. The failing example gives $S=.289898$ approximately. It is physically possible by letting all waves reach .4 and then sending half back to zero and half to one. Randomizing the relative sign at the second stop with both intensities .5 gives the same result and breaks the common rotation-plane orientation. A rejection identifies neither cause separately.

Use 4,096 independent launches in each of four settings, assigned independently of the motion. Retain every time and miss. Count a missing success as zero and include any ensuing offset in the .01 budget per binary probability. Calibrate input preparation, basis signs, mixer, stop delay and loss independently. With coefficients $w=(.75,-1,1,-1)$ the half offsets cancel. The single registered rejection uses

$$
 \hat S>.01\|w\|_1+\sqrt{\|w\|_2^2\log(1000)/(2\cdot4096)}=.09231
$$

approximately. In 20,000 synthetic experiments at each law the adverse forward boundary rejected three times. The reversing and sign controls always rejected. The one-sided bound is .001. For classical intensities bounded in $[0,1]$ the same concentration rule applies when the normalization error fits the calibration budget.

The linked script uses seed 75008. It checks the explicit couplings by matrix exponentials and solves independent linear programs for **unknown** marginal laws on ordered grids, with cumulative mass of the first always at least that of the second. Quantile pairing then gives the ordered coupling. The grid includes the given means. Across the listed cases the worst endpoint difference dropped from .00339 or less at 16 divisions to under $6.4\times10^{-7}$ at 1,024. The analytic constructions agree to $10^{-8}$. Forty held-out mixtures pass. The programs do not infer trial counts from the grids.

**Decision.** Two measured coordinates at two times give a full test of a random shortest arc under the specified initial condition. Neither a timing prior nor entanglement was needed. The next risk is that different pairs of stops may require incompatible distributions at their shared time.
