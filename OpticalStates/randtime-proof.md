# 42B · Finite deadlines, continuous gates and hidden occupations

[Guide](randtime.md) · [Protocol](randtime-protocol.md) · [Checks](randtime-check.md)

Use the [42A model](pairblind-proof.md). Let $z=a-ib$, $a,b>0$. The amplitude to store both particles of a symmetric wave $\Psi\in L^2((0,\infty)^2)$ at time $t$ is, up to a common phase,

$$
 A(t,z)=\frac b\pi\int_0^\infty\!\!\int_0^\infty
 \frac{\Psi(x,y)e^{-it(x+y)}}{(x-z)(y-z)}\,dx\,dy .
$$

The measurement is on fresh copies independent of the controls. The input channel is fully addressed, ancillary modes are vacuum and storage is number preserving. We count at least two in **one** mode. A simple on/off detector alone does not implement this measurement.

## No finite time list suffices

For any prescribed times $t_1,\ldots,t_m$ choose a nonzero smooth function $\phi$ supported inside $[1,3]$ and put

$$
 h=\prod_{j=1}^m(-i\,d/dx-t_j)^2\phi .
$$

The Fourier transform of $h$ is that of $\phi$ multiplied by $\prod_j(t-t_j)^2$. In particular $h$ is nonzero and the first two moments of $h(x)e^{-it_jx}$ vanish for every $j$. Use the [42A pair](pairblind-proof.md) proportional to $(x-y)^2h(x)h(y)$. At each specified time the same division argument gives zero for **every** identical receiver setting. The one-photon mixture and the vacuum/pair source again have the same complete occupation laws. The one-body rank remains three. The construction differs with the prescribed list.

For the simulation $\phi=(1-(x-2)^2)^6$ on $[1,3]$ and zero outside. Six integrations by parts are legitimate because the first five derivatives and the value vanish at the ends. At times $-1,0,1$ one gets $h=-(\phi^{(6)}+2\phi^{(4)}+\phi'')$.

## Nor does any finite set of fixed filters suffice over all times

Take complex parameters $z_1,\ldots,z_m$ and a nonzero symmetric smooth compactly supported $\Phi$ in the positive quadrant. Set

$$
 \Psi\ \propto\ \prod_{j=1}^m(x-z_j)(y-z_j)
       (\partial_x-\partial_y)^{2m}\Phi(x,y) .
$$

The derivative acts only on $\Phi$. The result is symmetric and nonzero since a compactly supported polynomial on each difference line would be zero. At $z_j$ cancel the two denominators and integrate by parts in the difference direction. It leaves the phase unchanged and differentiates a polynomial of degree $2m-2$ a total of $2m$ times. The result is zero at every time. This construction has no prescribed rank bound.

## Two intervals suffice even with the labels lost

Fix any $b>0$. Choose $(t,a)$ with a common state-independent probability law whose support contains an open rectangle. Suppose the mean probability of two stored photons for a pair is zero. Nonnegativity and continuity imply $A=0$ throughout that rectangle. Continuity follows from norm continuity of the one-particle row.

For fixed pitch the integrand without the exponential is in $L^1$ by Cauchy–Schwarz. Total frequency $L=x+y$ is positive, so $A$ is bounded analytic in the lower half time plane and continuous up to its boundary. Vanishing on a real interval implies identical vanishing by reflection and the identity theorem. By Fourier uniqueness, for almost every $L>0$,

$$
 0=\int_0^L\frac{\Psi(x,L-x)}{(x-z)(L-x-z)}\,dx
   =\frac{2}{L-2z}\int_0^L\frac{\Psi(x,L-x)}{x-z}\,dx .
$$

The second equality follows from partial fractions and bosonic symmetry. Take first a countable dense subset of pitches, so that one common full-measure set of $L$ works for every selected pitch. By Fubini the corresponding slices are square integrable almost everywhere. Their Cauchy transforms are analytic off $[0,L]$. The chosen zeros have an interior limit point, so each such transform is identically zero. The [jump formula](polescan-proof.md) implies the slice vanishes. Hence $\Psi=0$.

The same conclusion for any sector above one follows by [contracting the remaining particles](pairblind-proof.md) against fixed vectors. A nonzero contribution would produce a nonzero pair with identically zero projection. Positivity permits neither cancellation between probabilities of different sectors nor cancellation between different settings after pooling. For a general input this test excludes sectors above one. Vacuum remains possible. Independently known mean one then forces exactly one. Alternatively a full two-parameter scan of means with a common timing distribution determines the averaged one-body operator by [41W](polescan-proof.md). Averaging unitary time translations preserves its trace.

## Essential limits

* If both frequency signs are admitted, a wave entirely later than a bounded timing range evades the receiver. The analytic continuation step fails. The positive-frequency assumption gives mathematical uniqueness without a causal influence from future settings.
* A bounded uncertainty interval in the **reported** timestamp after storage does not change the effect. The physical stop time or incident timing must vary independently of the source. A source informed of the setting could choose a different hidden pair each run.
* Delaying a positive-frequency pair makes the stored double probability arbitrarily small over bounded windows by [the past-norm bound](polescan-proof.md) on the one-body marginal. Even for an unbounded fixed probability law of settings the pooled probability tends to zero by dominated convergence. Exact positivity supplies no uniform finite-sample lower bound.
* This test certifies a property within the photon model. It assumes the number observable and cannot derive photon quantization from a family of classical filters.
