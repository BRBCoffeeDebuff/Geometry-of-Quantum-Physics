# 80A · A smooth memory can match a whole range

[Index](README.md) · [Prior work and test design](latitude-protocol.md) · [Program](latitude.py) · [Data](latitude-data.csv) · [Transport checks](latitude-control.csv) · [Forward trials](latitude-trials.csv) · [Replay](README.md#replay)

**A smooth memory can hide perfectly across an entire experimental range.** Start with the [painted sphere](painted-sphere.md). Suppose one in four first pulses goes to A. Paint a strip covering a quarter of each horizontal circle. Every round window centered at the north pole will see a quarter. The problem is that a strip running into a pole makes a corner. A smooth reset cannot make that corner from a round patch.

Round off the ends of the strip **inside the two smallest caps that the apparatus cannot resolve**. Put the missing paint back by making each strip end slightly wider a little farther from the pole, still inside the same cap. Every permitted window now sees exactly the correct area. The picture shows one end, unrolled. The added bulge matters.

![A strip with a rounded tip and a compensating bulge. The earlier fraction reaches exactly one quarter by the smallest permitted window.](latitude.png)

## Result and consequence

On the uniform two-mode ray sphere take the first label A above the population threshold $1-q$. Fix $0<\epsilon<1/2$. There exists a **single smooth time-dependent Hamiltonian reset**, depending on $q,\epsilon$ but independent of the outcome and of the next setting $p$, for which every $p\in[\epsilon,1-\epsilon]$ gives

$$
  (\Pr(AA),\Pr(AB),\Pr(BA),\Pr(BB))=(qp,q(1-p),(1-q)p,(1-q)(1-p)).
$$

The second label uses the original population coordinate and threshold $1-p$. This is an existence result with no uniform bound on generator derivatives. For $q=.25$ choose $\epsilon=.0002$. The AA probabilities at the two [79Z](twowindows.md) settings are exactly .0016 and .0001. The standard independent quantum calculation gives precisely these products. No number of such pairs distinguishes this programmed memory from independent preparations using those label probabilities. Common stochastic readout errors applied to identical distributions leave them identical.

This resolves a quantifier issue. **For each allowed range there is a reset.** [79Y](polememory.md) says that for an unequal first split no single smooth reset can work for all increasingly fine ranges. A new, narrower range can expose a previously fixed device. The proof here does not use the realized future setting. Giving the designer the range is sufficient.

## Construct a regular patch with the required areas

Use $t=(1-s_z)/2$ and signed longitude $f$ in turns, $-1/2<f<1/2$. Normalized area is $dt\,df$ and the final A is $t\le p$. Work first with $0<q<1/2$. The old A can be rotated to the patch $s_x\ge1-2q$. At each $t$ its longitude interval is centered at zero and has width

$$
 w_0(t)=\frac1\pi\arccos\left(\min\left[1,\frac{1-2q}{2\sqrt{t(1-t)}}\right]\right).
$$

Its support is the interval with ends $1/2\pm\sqrt{q(1-q)}$. Its width has a square-root zero times a smooth positive factor at each end, and its integral is $q$ by rotation invariance.

Here is a fully specified replacement. Let $S(u)$ equal zero for $u\le0$, one for $u\ge1$ and $1/(1+\exp(1/u-1/(1-u)))$ between. This smooth step satisfies $S(u)+S(1-u)=1$. Write

$$
 u=\operatorname{clip}((16v-1)/3,0,1),\quad
 b(v)=\sqrt{u+(1-u)S(u)},\qquad
 B(v)=S(8(v-1/4))S(8(7/8-v)).
$$

The first function rounds the tip. The second is a bump of integral $1/2$ on $[0,1]$ by step symmetry. Define

$$
 \Delta=\int_0^{1/4}(1-b(v))\,dv,\qquad
 L(v)=b(v)+2\Delta B(v),\qquad
 w_1(t)=qL(\min(t,1-t)/\epsilon).
$$

Since $0<\Delta<1/4$, the new width is below $3q/2<3/4$. Its interval never reaches the longitude seam. It is constant $q$ from $\epsilon$ to $1-\epsilon$, and both end caps contain area $q\epsilon$ because $\int_0^1 L(v)\,dv=1$. The support ends are $\epsilon/16,1-\epsilon/16$. Near each tip the width is again a square root times a smooth positive factor. Squaring the boundary equation gives a regular smooth curve, even at the tip. At the midpoint the minimum in the formula causes no kink since the profile there is constant.

Consequently the new disc $|f|\le w_1(t)/2$ over its support has area $q$ and overlaps the cap $t\le p$ in exactly $qp$ throughout the promised interval. Below $\epsilon/16$ its overlap is zero. Without the bump the disc loses total area $2q\epsilon\Delta$, making even the area-preserving transport impossible.

## Realize the patch by a single smooth evolution

A picture of a new shape alone would leave open whether a wave could move in that way. Define the increasing map $T$ between the two support intervals by matching cumulative areas from their left ends $a_0,a_1$,

$$
 \int_{a_1}^{T(t)} w_1(v)\,dv=\int_{a_0}^t w_0(v)\,dv.
$$

Inside the interval $T'=w_0/(w_1\circ T)>0$. At either tip the corresponding tail integral at inward distance $x$ has the form $x^{3/2}A(x)$ with $A$ smooth and strictly positive, by substituting $v=xu$ in local distance coordinates. Taking both sides to the power $2/3$ gives smooth functions with strictly positive derivatives at the tip. The inverse function theorem extends $T$ smoothly with positive derivative through both ends. The transformation

$$
 (t,f)\longmapsto (T(t),\,f/T'(t))
$$

has unit Jacobian and carries exactly the old patch onto the new one. This is ordinary one-dimensional cumulative transport with its cotangent lift.

To extend the motion globally use $T_s=(1-s)\,\mathrm{id}+sT$ on a slightly larger interval. Its derivative stays positive. During this deformation each longitude width $w_0/T_s'$ lies between its two endpoint widths at the corresponding points. Thus the complete swept patch stays in a compact subset of the open chart, away from both poles and the seam. Let $V_s=(\partial_s T_s)\circ T_s^{-1}$. In the convention $\dot t=\partial_f H,\ \dot f=-\partial_t H$, the Hamiltonian $H_s(t,f)=fV_s(t)$ generates $(T_s,f/T_s')$. Multiply by a smooth space-time cutoff identically one on a neighborhood of the swept patch and supported inside the domain of the formula. Extend by zero on the rest of the sphere. The flow is now globally smooth, preserves area, and agrees on the full patch by uniqueness. No label-dependent branch is needed. The initial rotation is Hamiltonian too. Smooth reparametrization with flat ends joins the two stages. The sweep parameter is dimensionless. No speed, energy scale or physical implementation is inferred.

For $q>1/2$ transport the complementary smaller patch in the same way and exchange the earlier names. For $q=1/2$ a vertical hemisphere works for all later settings. Constant first labels are trivial.

## Reproducibility and scope

Run `python3 -B LocalExchange/latitude.py` in the [replay environment](README.md#replay), seed 80001. The simulation transports 250,000 uniform points in the rotated old patch for each case, with no second choice in the map. Independently integrate the target width by adaptive quadrature. The forward code uses cumulative trapezoids and monotone interpolation at 1,024 and 4,096 intervals per curved mesh. It evaluates the flow on the transported patch. The extension outside is proved above and is not simulated.

* Across both meshes the largest conditional CDF sampling discrepancy was .00123 or less. Reuse of points across settings makes these estimates dependent. No unfiltered experimental trial count is inferred.
* Grid and quadrature CDFs agreed within $1.61\cdot10^{-8}$. The largest sampled finite-difference Jacobian error fell from .00186 to .000179 or less on refinement. All inverse height discrepancies were below $1.3\cdot10^{-7}$. Numerical integration puts $\Delta$ at .109024 to six decimals.
* The first software version clipped the exponential even outside the smooth step and left a spurious mass of order $10^{-311}$ where the exact answer is zero. The saved implementation assigns endpoint values explicitly. The [table](latitude-data.csv) preserves the uncompensated control and windows below the guarantee.

**Decision.** Exact counterexample to a general two-launch test over a bounded range. The geometric construction costs an engineered profile, a cutoff, a known range, an assumed initial distribution and a threshold readout. Two independent quantum inputs are much simpler for predicting the same observations. This result supplies neither repeated renewal nor a fixed action or permanent record. It points to a physical question about how restrictive the allowed wave dynamics should be.
