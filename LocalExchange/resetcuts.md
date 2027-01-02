# 90N · A capacity bound with no time grid

[Index](README.md) · [Prior work and test design](resetcuts-protocol.md) · [Program](resetcuts.py) · [Data](resetcuts-data.csv) · [Random cuts](resetcuts-sampling.csv) · [Separated flashes](resetcuts-pair.csv) · [Bounds](resetcuts-proof.csv) · [Curvature](resetcuts-curvature.csv) · [Tail](resetcuts-tail.csv) · [Replay](README.md#replay)

**An absorber may still be full when the light stops.** Send one layer-capacity of energy in a flash lasting 1% of its recovery time. The layer has released only 0.00367 of capacity at gate end. It still holds 0.62949. Counting both gives 0.63315. Sending the same energy uniformly over a whole recovery time instead gives 0.71617.

For a detector that measures **all captured energy** we can now dispense with the slots in [90M](heatcurve.md). Up to two-thirds of capacity the signals that stay silent form a convex region for arbitrary pulse shapes. For thresholds above $2(1-e^{-1/2})=0.78694\ldots$ there are counterexamples on sufficiently long gates. The gap between these two bounds remains open in this calculation.

![Counting the residual energy after a short flash and testing how an intervening wait affects convexity](resetcuts.png)

The energy scale here is set by material parameters. This argument does not select a quantum of action. The readout also differs from the [90L thermometer](hotlayer.md), which compares current heat with a threshold while losing heat to the bath.

## Count every unit that enters the layer

Let time be in recovery lifetimes $\tau_a$, power in $P_s$ and energy in $Q=P_s\tau_a$. For $z\in L^2([0,T];\mathbb C)$ let $p=|z|^2$ and $E=\int p$. Start empty. With incident light ending at $T$, the total absorbed fraction in units of capacity is
$$
 x'=p(1-x)-x,\quad x(0)=0,\qquad
 F=\int_0^T p(1-x)\,dt=x(T)+\int_0^T x(t)\,dt .
$$
The right side includes what the layer will release in the dark. A detector measuring transmitted and incident energies could instead use their difference. A continuous calorimeter must include all the outgoing heat and residual inventory. Waiting $b$ extra lifetimes leaves at most $e^{-b}$ capacity in the layer.

### A geometrical representation on the time line

Cut the interval by a homogeneous Poisson process at unit rate. For a partition cell $I$ let $e_I=\int_I |z|^2$. Then
$$
 \boxed{F(z)=\mathbb E\sum_I (1-e^{-e_I}).}
$$
To see this, integrate an auxiliary filling $y'=p(1-y)$ from zero in each cell, dropping it to zero at every cut. Its expected value obeys $x'=p(1-x)-x$ because the independent cuts remove the current value at rate one. Equivalently use [last renewal](resetcuts-protocol.md) and differentiate the resulting integral. The integral of $p(1-y)$ inside each cell is $1-e^{-e_I}$. Taking expectations proves the identity. These random cuts provide an integral representation of a deterministic response. No physical reset is posited.

Splitting a cell of energies $a,b$ increases the sum by $(1-e^{-a})(1-e^{-b})$. Thus
$$
 1-e^{-E}\le F\le E .
$$
Already $F\le1-e^{-1/2}$ forces $E\le1/2$, where every cell cost as a function of its field is convex. The bound below goes further by using only curvature tangent to a heat contour.

## Proof of a uniform two-thirds bound

Use the real inner product on complex fields. It suffices to prove convexity on every real plane through the origin, since any two test waveforms span at most a plane. On each finite-dimensional section $F$ is smooth, radially increasing away from zero, with closed connected sublevels and nonzero boundary gradient at positive levels. Differentiation under the expectation is justified by bounding cell energies and sums of squared perturbation norms by the total norms on bounded sets. Apply [Weber and Reissig, Theorem 3.1](heatcurve-protocol.md). We must show the tangent second derivative is nonnegative.

Fix a nonzero boundary waveform with $F\le2/3$, hence $E\le\log3$. Define
$$
 w(t)=\mathbb E e^{-e_{I(t)}},\quad
 M=\int w|z|^2,\quad D=\int w|v|^2,\quad
 A=\mathbb E\sum_I e^{-e_I}\langle z,v\rangle_I^2 .
$$
Here $I(t)$ is the cell containing $t$, $\langle z,v\rangle_I=\int_I\operatorname{Re}(\bar z v)$, and $v$ is any nonzero tangent perturbation. Tangency is $\int w\operatorname{Re}(\bar z v)=0$. Differentiation gives $F''[v,v]=2D-4A$. We bound $A/D$ in two overlapping ways.

### At lower incident energy, cancellation of signs

The kernel in $A$ is $K(s,t)=\mathbb E[\mathbf1_{I(s)=I(t)}e^{-e_{I(s)}}]$, between zero and $w(s)$. Put $j=\operatorname{Re}(\bar z v)$. Dropping the negative cross terms and using the equality of the positive and negative integrals of $w j$ gives
$$
 A\le\tfrac12\left(\int w |j|\right)\left(\int |j|\right)
 \le \frac D4\left(E+\sqrt{M\int |z|^2/w}\right).
$$
For the second step bound $|j|\le |z||v|$ and apply the product inequality for inner products with the same vector $\sqrt w |v|$. For two unit vectors $a,b$ the product is at most $\|a+b\|^2D/4$ by taking their sum. Normalize $\sqrt w |z|$ and $|z|/\sqrt w$ to apply this fact.

Since $e^{-E}\le w\le1$, $w+e^{-E}/w\le1+e^{-E}$. Integrating against $|z|^2$ and using the arithmetic-geometric mean inequality bounds the square root by $E\cosh(E/2)$. For $E\le0.92$, $A/D\le E(1+\cosh(E/2))/4<1/2$.

### At higher incident energy, the radial direction uses up curvature

Let $B=\mathbb E\sum e_I^2 e^{-e_I}$. The functions $z/\sqrt M$ and $v/\sqrt D$ are orthonormal in the real inner product weighted by $w$. Apply Bessel's inequality to $\mathbf1_I z/w$ for each cell, multiply by $e^{-e_I}$ and sum and average. The right side integrates $|z|^2$ since the expected weight of the cell at each time is $w$. We obtain
$$
 \frac A D+\frac B M\le E.
$$
For $0\le u\le \log3$, $u-1+e^{-u}\le1.08 u^2 e^{-u}$. Indeed the ratio after multiplication by $e^u$ is $\int_0^1 t e^{tu}dt$, increasing to $(1+3(\log3-1))/(\log3)^2<1.08$. Also $e^u\ge1+u+u^2/2$. Summing over the cells gives
$$
 E-F\le1.08 B,\qquad M+B/2\le F .
$$
For $0.92\le E\le\log3$ this implies
$$
 \frac A D\le E-\frac{E-2/3}{1.08(2/3)-(E-2/3)/2}<1/2 .
$$
The final expression decreases over this interval and is below $0.493$ at 0.92. The decimals are convenient sufficient cutoffs. Together the estimates give convexity, including at $F=2/3$. At level zero the set is just zero.

## The separated-flash obstruction

In the limit of two very short pulses with real amplitude coordinates $u,v$ normalized so their energies are $u^2,v^2$, the gap $g$ between them gives
$$
 F_g=f(u)+f(v)-e^{-g} f(u)f(v),\qquad f(u)=1-e^{-u^2}.
$$
This follows either by letting the stored fraction decay or by the probability of no intervening cut. For infinite separation $f''(r)=2e^{-r^2}(1-2r^2)$. At any equal pair with $r^2>1/2$, swapping small opposite amplitude displacements gives two endpoints of lower heat than their average. Set the center initially on the desired contour, then increase both amplitudes slightly to straddle it strictly. This works above $2f(1/\sqrt2)$ and below 2. Higher thresholds are handled by appending identical separated flashes to both endpoints to provide the required common offset. Strictness and continuity give finite gaps and positive, sufficiently short widths.

In the [finite example](resetcuts-pair.csv) at $r^2=0.60$, displacement 0.05, width $10^{-6}$ and gap 20, the endpoints give 0.901831 and the midpoint 0.902377. A threshold of 0.9021 would distinguish them if errors in each reading including threshold uncertainty were below $0.0002Q$. Calibrate input energy, shape, empty start, recovery, tail collection and linearity of the heat accounting independently. A wrong-side reading with verified margins refutes this deterministic specification. It is not a proposed single-photon test.

## Checks and scope

Run **python3 -B LocalExchange/resetcuts.py** in the [pinned environment](README.md#replay), seed 90014. Closed-rate steps agreed with independent implicit integration within $10^{-8}$. The [random partition check](resetcuts-sampling.csv) uses nested estimates at 1,000, 10,000 and 100,000 draws for each fixed pulse. All agreed within five standard errors plus $10^{-9}$. The complex case at 100,000 gave 0.96210 with standard error 0.000445 against 0.96248. Pulse width refinement, tangent finite differences and the time-of-readout controls are separate.

**Decision.** The [90G comparison](threequiet.md) holds with this complete-energy readout when each normalized threshold is at most two-thirds and the other assumptions hold. The argument applies to arbitrary pulse width. It leaves open the exact cutoff, the effect of discarded heat and the physical origin of the capacity itself.
