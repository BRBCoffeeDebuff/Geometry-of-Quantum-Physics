# 83G · What a turn costs the wave

[Index](README.md) · [Prior work and test design](turngain-protocol.md) · [Program](turngain.py) · [Data](turngain-data.csv) · [Quadrature](turngain-checks.csv) · [Fourier](turngain-spectrum.csv) · [Edges](turngain-edges.csv) · [Instrument](turngain-trials.csv) · [Replay](README.md#replay)

**Turning two channels smoothly into one another can keep all the action and still require power.** Think of a long, nearly steady input. A short change in direction introduces new frequencies. The input energy can be very small compared with the energy needed for that change. A smooth gate cures the infinite cost of a jump on a single pulse. It leaves a large amplification factor when we allow very long inputs.

Here is a quantitative version in the same time geometry that measures the action of a wave. Draw the change made by the gate along a horizontal line. Extend the drawing into an upper half-plane, paying for squared slopes in both directions. The cheapest extension tells us **the leading worst energy gain** as we make the input history longer. A full turn sets a lower bound on that coefficient. An excursion that comes back the way it went can cost even more.

![The gain for tapered plateaus approaches three predicted logarithmic coefficients. For the same histories normalized to unit action the net added energy tends to zero.](turngain.png)

For example take the blue turn, a gate of duration two and a tapered input of duration eight in the filtered coordinates below. Energy increases from 1.205 to 7.168 in the chosen units. The factor is 5.95. At unit input action the net increase would be 1.78 in inverse time units times that action. Making the input extremely long increases the ratio while sending this particular fixed-action cost to zero. No free energy is available. A physical controller has to exchange energy with the wave.

The turn here is a **time history of a control** on two real channels. The full turn of [83F](windowturn.md) was one revolution of a pointer **per proposed unit measured**. They are different operations. None of the calculations below provides the coupling from one to the other.

## What is being controlled

Use the real power-normalized traveling fields $v$ of [33G](../ActionScale/boundary-proof.md) and the retarded coordinates of [33H](../ActionScale/credit-proof.md),
$$
 q(t)=\int_{-\infty}^t\frac{v(s)}{\sqrt{\pi(t-s)}}\,ds,
 \qquad \widehat q=(i\omega)^{-1/2}\widehat v .
$$
For suitable pulses the inverse takes another retarded half integral and differentiates. The Fourier convention uses $e^{-i\omega t}$. The field has units of square root of power, $q$ has units of square root of energy. With both Fourier signs present,
$$
 \mathcal A=\int |q|^2dt,\qquad E=\int |v|^2dt=\mathcal D(q),
 \qquad
 \mathcal D(q)=\int|\omega|\,|\widehat q|^2\frac{d\omega}{2\pi}
 =\frac1{2\pi}\iint\frac{|q(t)-q(s)|^2}{(t-s)^2}\,dt\,ds .
 \tag{1}
$$
The last equality follows by Plancherel and $\int_{\mathbb R}(1-\cos u)u^{-2}du=\pi$. By the square completion of 33G this is the minimum integrated squared slope over extensions with boundary value $q$. There the boundary was the primitive of $v$ and the same functional measured action. The extra coordinate has units of time. Propagation in ordinary space is already an input to this model.

Use the complete action space $L^2(\mathbb R,\mathbb R^m)$ in $q$, and require finite $\mathcal D$ for finite energy. Smooth compact $q$ are dense and correspond to ordinary finite-energy fields, generally with long tails after the gate. Our duration constraint is on $q$. Strict support of both $q$ and $v$ would change the problem.

### Two strong restrictions on a mark

Suppose a real linear gate $U$ is an onto action isometry and both $U$ and $U^{-1}$ respect every deadline. That means changing an input only after $t$ cannot change the output up to $t$. No delay credit, discarded channels, fresh noise or output memory outside the declared channels is allowed.

1. **The gate must be $Uq(t)=O(t)q(t)$ with $O$ orthogonal almost everywhere.** For every $t$ the future subspace is invariant in both directions, hence mapped onto itself. Its orthogonal complement is invariant too. Thus $U$ commutes with restriction to every interval, then to Borel sets by monotone limits. Apply $U$ to each constant basis vector on $[-n,n]$. The resulting columns agree on overlaps by restriction. On each measurable subset the pairwise inner products integrated there must be those of the basis. This proves pointwise orthogonality almost everywhere and the formula follows by simple functions and density. Conversely every such multiplier satisfies the action and deadline assumptions.
2. **If the gate must also preserve the canonical phase operation it is constant.** In these coordinates the quadrature $J$ is a Hilbert transform up to sign. An isometry preserving the associated symplectic form commutes with $J$. Between disjoint, positively separated time intervals the kernel of the commutator is, up to sign, $(O(t)-O(s))/[\pi(t-s)]$. Testing against arbitrary localized inputs and outputs makes it zero almost everywhere there. Countably many such pairs cover the off-diagonal. Hence $O$ is constant. An ordinary real two-channel rotation can commute with a fixed matrix on the channel labels while failing this test. See [33I](../ActionScale/blind-proof.md).

Even dropping the second restriction, **a finite uniform bound $E(Uq)\le C E(q)$ also forces a constant gate.** To see this, choose a bounded interval on which $O(t)c$ varies for some unit vector $c$. Translate and dilate to $[-1,1]$. For $L>1$ let $\ell=\log L$ and take $q_L=c r_L$ with
$$
 r_L(t)=
 \begin{cases}
 1& |t|\le1,\\
 \log(L/|t|)/\ell & 1<|t|<L,\\
 0& |t|\ge L .
 \end{cases}
$$
Use the same profile in radius on the upper half-plane. The semicircular annulus costs $\pi/\ell$, so $\mathcal D(q_L)\le\pi/\ell$. The output contribution from $[-1,1]^2$ in (1) stays strictly positive or infinite. This proves the claim for arbitrary measurable gates, including ones never switched off. For a sign change on the plateau, keeping only opposite sides at distances $a$ to 1 gives the lower bound $(4/\pi)\log((1+a)^2/(4a))$. It diverges as $a$ decreases to zero.

A multiplier on the raw field $v$ preserves energy, but a sign switch sends $t e^{-t^2}$ to $|t|e^{-t^2}$ of integral 1 and infinite action. A smooth rotation with nonzero derivative somewhere also spoils zero integral for some derivative of a smooth bump by integration by parts. Acting on the primitive instead preserves neither requirement in general. The plateau argument then gives unbounded **action** gain even for primitives vanishing at both ends. The choice of boundary variable matters.

## Exact coefficient of the worst gain

Let $O$ be Lipschitz and equal to $O_0$ outside $[-1,1]$, $B=O-O_0$. Write $G_L$ for the supremum of $\mathcal D(Oq)/\mathcal D(q)$ on nonzero finite-energy $q$ supported on $[-L,L]$. In ordinary units $L$ is a ratio of half widths. Then
$$
 \boxed{\displaystyle
 \lim_{L\to\infty}\frac{G_L}{\log L}=
 \frac1\pi\max_{|c|=1}\mathcal D(Bc).}
 \tag{2}
$$
The maximum is the largest eigenvalue of the matrix of extension inner products of the columns, before division by $\pi$.

**Lower estimate.** For $q_L$ above, $Oq_L=O_0q_L+Bc$. Apply the reverse triangle inequality to the square root of $\mathcal D$ and use $\mathcal D(q_L)\le\pi/\ell$. For nonzero $B$ use a maximizing $c$. This already attains the leading coefficient if the upper bound holds.

**Upper estimate.** Set $a=\tfrac12\int_{-1}^1 q(t)dt$ and $E=\mathcal D(q)$. We need two bounds with constants independent of $L\ge 2$,
$$
 |a|\le (\sqrt{\ell/\pi}+C)\sqrt E,\qquad
 \sqrt{\mathcal D(B(q-a))}\le C_B\sqrt E .
$$
For the first, retain the interaction of the support with the exterior in (1). At $|t|<L$, the integral of the kernel over the exterior is $2L/(L^2-t^2)\ge 2/L$, so $\|q\|_2^2\le\pi LE/2$. The averaging multiplier is $\sin\omega/\omega$. Use ordinary Cauchy–Schwarz on $|\omega|<1/L$ with this last norm bound. On $1/L\le|\omega|\le1$ use energy-weighted Cauchy–Schwarz with the multiplier bounded by 1, giving precisely $\sqrt{\ell/\pi}\sqrt E$ as upper bound there. Above 1 the squared multiplier divided by $|\omega|$ is integrable.

For the second, Jensen applied to the average defining $a$ bounds $\int_{-2}^2|q-a|^2$ by a constant times $E$ since the pair distances there are bounded. Within this square split the product difference into $B(t)(q(t)-q(s))$ and $(B(t)-B(s))(q(s)-a)$. Use boundedness for the first and Lipschitz continuity for the second. Across the exterior of this square the product is supported on one side in $[-1,1]$, at least one unit from the other side. Its contribution is controlled by the same local norm. Finally
$$
 Oq=O_0q+B(q-a)+Ba .
$$
The first two terms cost at most a constant times $\sqrt E$ in the square-root norm. The last costs at most $|a|\max_{|c|=1}\sqrt{\mathcal D(Bc)}$. This gives the matching upper coefficient. In particular the estimate concerns all admissible inputs even though the plot shows just the plateau family.

### What winding pays for

Identify two independent real coordinates with a complex number. For $O=u=e^{i\theta}$, take the exterior value to be 1 by a constant rotation. Write $b=u-1$. Then
$$
 2\pi w=\int \bar u(-i)u'\,dt
 =\int\omega|\hat b|^2\frac{d\omega}{2\pi},\qquad
 \mathcal D(b)\ge 2\pi |w|.
$$
The omitted derivative of the constant cross term integrates to zero. This is the established degree bound in the [screen](turngain-protocol.md). Thus the coefficient in (2) is at least $2|w|$. For a nonconstant compact change the inequality is strict. Equality would require one Fourier half to vanish and the transform of a compact change is entire. The infimum is sharp. The profile $((t-i)/(t+i))^{|w|}$, or its conjugate, has one-sided change spectrum by a contour integral and realizes equality without the time cutoff. Taper its phase to the appropriate multiple of $2\pi$ over each of $R<|t|<2R$, remaining unchanged inside. The change to the profile has $L^2$ norm $O(R^{-1/2})$ and derivative norm $O(R^{-3/2})$ by the rational tail. Their product bounds its $\mathcal D$ by Cauchy–Schwarz. Dilating back to the gate preserves $\mathcal D$. No preferred amount of action follows. Winding zero even permits either a constant or a costly nonconstant control.

## Finite action, absolute work and controls

At fixed input action the plateau with height 1 has to be rescaled. Before rescaling $\mathcal A=4(L-1-\ell)/\ell^2$. On the family, output energy tends to $\mathcal D(Bc)$ and input energy to zero. Dividing both by the diverging action gives the right panel. For general inputs and smooth compact changes with $K=\int |\xi|\,\|\widehat B(\xi)\|\,d\xi/(2\pi)<\infty$, the **absolute** difference obeys
$$
 |\Delta E|=\left|\langle Oq,[|D|,O]q\rangle\right|\le K\,\mathcal A .
$$
Here $|D|$ is the multiplier $|\omega|$. Take the difference of output and input Fourier weights, use $||\omega|-|\omega-\xi||\le|\xi|$ and then the convolution bound on $L^2$. Extend from smooth inputs by density in the form norm. $K$ has units of angular frequency. It need not be optimal. Net wave energy omits dissipation, peak power and restoration of any control apparatus.

### Check without constructing the harmonic extension

For the plateau set $t=\pm e^x$. Integrating the squared difference of the resulting piecewise linear function across all $x$ at shift $u\ge0$ gives $F(u)=u^2/\ell-u^3/(3\ell^2)$ up to $\ell$ and $u-\ell/3$ thereafter. The same-sign and opposite-sign pairs in (1) yield
$$
 \mathcal D(r_L)=\frac2\pi\int_0^\infty F(u)e^{-u}
 \left[(1-e^{-u})^{-2}+(1+e^{-u})^{-2}\right]du .
$$
The tail above 80 is below $2\times10^{-31}$ since $F\le u$. Compute $\mathcal D(b)$ by direct integration inside the gate and analytic integration of the zero exterior. In the mixed inner product only an inside point $t$ and an outside point can contribute. Integrating by parts outside gives
$$
 \mathcal D(ur_L)-\mathcal D(r_L)=\mathcal D(b)+
 \frac{4}{\pi\ell}\int_{-1}^1\Re b(t)
 \frac{\operatorname{atanh}(t)-\operatorname{atanh}(t/L)}{t}\,dt .
$$
The turns use angle $2\pi w(10x^3-15x^4+6x^5)$ with $x=(t+1)/2$ on the gate. The excursion angle is $\pi(1-t^2)^3$. Reverse winding gives the same gain on this real input. The single-turn coefficient is 2.16434 and the excursion coefficient 2.32303. The 32- and 256-node single-turn values of $\mathcal D(b)$ agree within $2\times10^{-12}$. The first exploratory absolute tolerance 0.004 for the approach of gain divided by log width failed at $\ell=512$ for every nonconstant gate. The double turn still misses by 0.00790. The table retains that test. The subsequent relative check uses 0.004 times the larger of 1 and the predicted limit. Neither is a proof of convergence. Widths such as $e^{512}$ only test asymptotics.

The independent FFT of the actual masked field in $q$ checks (1) with action error below $10^{-9}$. At $L=4$ fourfold padding still misses the blue gain by 0.088 even after refining the grid. With 32-fold padding and 1,024 points per gate half-width it misses by 0.00135. Padding controls periodic copies. Real-space integration supplies the table values. The signed edge and raw bipolar controls are analytic. All calculations are deterministic with no random seeds.

### One possible bench check

Use two calibrated line amplitudes, synthesize the inverse half filter for the $L=4$ input and apply the same filter pair around the programmed rotation. Measure both incident and outgoing energies in full tails and account for controller power. Calibrate amplitude, relative delay, bandwidth, noise and omitted tails independently on test pulses. In units with plateau height one, suppose these bound the bias on the energy difference by $0.02(1.205+7.168)$ and centered pair errors are independent sub-Gaussian with proxy standard deviation at most 0.60227. For the single selected setting and 64 pairs reject the ideal difference 5.96308 if the measured average differs by more than 0.396, a two-sided size bound of 0.02. If the assumptions fail, that rule is unavailable. This prospective tolerance example has no laboratory data. Other profiles are numerical controls. A fixed carrier band with a positive frequency floor already prevents the soft-input limit at fixed action.

The conventional calculation is Parseval after a linear filter and an active two-channel mixing stage. It uses exactly the same fields, time unit and gate calibration. The extension picture explains why a wide annulus makes a cheap incident state and why the cost of drawing the gate controls the leading gain. It does not supply a new propagation law, a photon or a measurement. A narrower question remains. Can the maximum work per unit action be read directly from the fastest turn of the gate?
