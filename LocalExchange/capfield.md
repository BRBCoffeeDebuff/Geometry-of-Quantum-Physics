# 68L · A local limit determines every loop

[Index](README.md) · [Prior work and test design](capfield-protocol.md) · [Program](capfield.py) · [Data](capfield-data.csv) · [Field](capfield-local.csv) · [Controls](capfield-controls.csv) · [Trials](capfield-trials.csv) · [Replay](README.md#replay)

**Suppose a small patch of the shape sphere can advance a clock, but never faster than an ordinary optical phase.** It looks as if there is a continuum of choices. A remarkable restriction follows when this holds for every internal direction on a complete sphere. After choosing the right components, each clock is either steady or turns at the full ordinary rate. The assignment holds around **every** loop.

This is conditional. The local speed limit already contains a reference turn. What we have removed is a global instruction to minimize anything. We can also bound errors when the local rule fails slightly.

![Local rates exceeding the proposed interval in a smooth example, and the resulting mean fringe error compared with a sharp ceiling](capfield.png)

## Measure two returns in the same trial

Choose a uniform random area fraction $t$. Compare the loop that encloses this fraction with the loop that encloses $t+u$ modulo one. Both start and end at the same pole by retracing a meridian. Align the two arms, including any phase picked up on the connecting paths. Use the same controlled internal system in both arms. Record one signed interference quadrature, retaining the chosen areas. Average **complex amplitudes** over trials before taking any modulus.

For an equal mixture on $r$ channels, both quantum interferometry and an average over classical orthonormal inputs give
$$
 A(u)=\int_0^1 \frac1r\mathrm{tr}[U(t)^\dagger U(t+u)]\,dt .
$$
The integral uses periodic extension. With fraction $\nu$ of the channels making one turn and the others stationary this is $1-\nu+\nu e^{2\pi i u}$. The cleanest setting is $u=1/2$. For an exact split with $\nu=1/2$ the two contributions cancel. An ideal pair of identically returning arms gives one. A common reference that drifts **differently** on the two paths affects this comparison.

## From local geometry to a global split

Work on a smooth Hermitian rank-$r$ bundle with a smooth unitary connection on the oriented sphere. Normalize its area to one. On the sphere minus the south pole use coordinates $t=(1-\cos\vartheta)/2$ and longitude $s$ in turns, giving area $dt\,ds$. Transport a frame from the north pole along each meridian. In this gauge the radial coefficient vanishes. Write the angular transport and curvature as
$$
 \partial_s V=2\pi i B(t,s)V,\qquad V(t,0)=I,\qquad C=\partial_t B,\qquad U(t)=V(t,1).
$$
Here $B,C$ are Hermitian and the sign of $C$ makes the ordinary optical line positive. One full turn per unit area means eigenvalue one of $C$. Both collapsed loops have identity holonomy by smoothness, although the frame need not extend across the south pole. A bounded $C$ makes the resulting $U$ Lipschitz, by the following formula.

With $\tau=\mathrm{tr}/r$ define $\nu=\int\tau C$ and $\epsilon=\int\tau(C^2-C)$ over the sphere. Differentiating $V^\dagger\partial_t V$ in $s$ cancels the terms with $B$, giving the [holonomy variation formula](capfield-protocol.md)
$$
 H(t)=\frac{U^\dagger U'}{2\pi i}=\int_0^1 V^\dagger C V\,ds .
$$
In particular $\int\tau H=\nu$ and $r\nu$ is the determinant winding. Jensen for the squared matrix norm gives $\int\tau H^2\le\int\tau C^2$. The [68K](midfringe.md) budget obeys $K\le\nu(1-\nu)+\epsilon$ by subtracting $\int(\tau H)^2$.

Expand $U(t)=\sum_n U_n e^{2\pi int}$ and put $p_n=\tau(U_n^\dagger U_n)$. Parseval gives $\sum p_n=1$, $\sum np_n=\nu$, $\sum n^2p_n=\int\tau H^2$. This is the [earlier Fourier argument](../OpticalStates/phaseedge-proof.md) in matrix space. Subtracting the mean gives the following identity.
$$
 \epsilon=\sum_{n\in\mathbb Z}n(n-1)p_n+
 \iint\tau\left[(V^\dagger C V-H)^2\right]dt\,ds\ \ge0 .
$$
Thus $0\le C\le I$ everywhere forces equality because then $C^2-C\le0$. Only modes zero and one can survive. Closure gives $U(t)=I-P+e^{2\pi it}P$. Unitarity forces $(I-P)^\dagger P=0$, hence $P=P^\dagger P$ is an orthogonal projection. Its rank is $r\nu$, and $H=P$.

The second term now forces $V^\dagger C V=P$ everywhere off the poles, by continuity. The same derivative identity up to longitude $s$ gives $V^\dagger\partial_t V=2\pi i sP$. At the north pole $V(0,s)=I$. Consequently $V(t,s)=e^{2\pi i stP}$ and $B=tP$. The south description uses $(t-1)P$ patched by a single-valued rotation on the range of $P$. Equivalently the formula already determines all transports avoiding the south pole, and smoothness gives the remaining paths by limits. This is a genuine global splitting into identical unit lines and flat lines. In particular even loops not in the initial sweep commute when based at the same point. The proof recovers this interior result from equality in the surface-to-loop bound. Boundary data by themselves do not give equality.

**Remove one premise.** A direct sum of lines with curvatures zero and two is positive and can have mean .5. Its half-shift fringe is one. A mixture of lines with curvatures $-1,1$ can have the same mean and fringe $-1$ while respecting only the upper bound. Both are smooth on the two charts. Duplicating channels changes their weights without changing the unit turns. These examples exclude deriving the result from positivity, an upper cutoff alone, or a mean angle.

## Approximate response and a sharp comparison

Autocorrelation gives $A(u)=\sum p_n z^n$ with $z=e^{2\pi i u}$. For every integer $n$,
$$
 |z^n-1-n(z-1)|\le \tfrac12 n(n-1)|z-1|^2 .
$$
For $n\ge1$ sum $(z-1)(z^j-1)$ for $j=0,\ldots,n-1$ and use $|z^j-1|\le j|z-1|$. For $n=-k$ sum $(z-1)(1-z^{-j})$ for $j=1,\ldots,k$. Zero is immediate. Hence
$$
 \boxed{|A(u)-1-\nu(z-1)|\le (1-\cos(2\pi u))\epsilon .}
$$
The coefficient is sharp. Add a line of charge two or minus one alongside ordinary and flat lines. All the error then comes from one external harmonic. For example fractions .535, .44 and .025 at $0,1,2$ give $\nu=.49,\epsilon=.05$ and $A(1/2)=.12$. Interchanging the two groups and reversing the extra turn as in [the controls](capfield-controls.csv) attains the negative endpoint. This is a bound on a coherent average, not the response of one arbitrarily chosen pair.

**Design.** Require independently certified $\nu\in[.49,.51]$, $\epsilon\le.05$, equal weights, uniform starting areas and a stable relative phase. The bound gives $|A(1/2)|\le.12$. On 100 independent trials with signed responses in $[-1,1]$ and failures scored zero, reject this family if the average exceeds .56. With total unconditional systematic bias at most .015, both false rejection and miss against a unit aligned pair are bounded by $\exp[-50(.425)^2]<.000120$. Use separately calibrated phase and control electronics and a field model with validated bounds on the full area integral. Finitely many unregularized spot measurements cannot certify it. [68K](midfringe.md) allows a free common phase and uses just one loop against a bypass. This test uses fewer validation readings but two coherent controls and a stronger calibration. Select one test in advance.

## Independent checks and failed controls

Use $B=tP+b\,g(t)X$ with $P=\mathrm{diag}(1,0)$, $X$ the off-diagonal exchange matrix and $g=\exp(4-1/[t(1-t)])$ extended by zero at the poles. Flatness of the bump at both ends permits smooth patching. Choose $b^2\int(g')^2=.05$. Thus $\nu=.5$. The field mixes directions and exceeds both endpoint bounds. [Direct angular integration](capfield-local.csv) of transport and its derivative agrees with matrix exponentiation and conjugated-curvature quadrature to $10^{-9}$, including a basis change. [Meshes](capfield-data.csv) from 16 to 512 points give spectral excess .015062 at fine resolution, with the remainder spent on variation around each circle. At the held-out separation $3/16$, the error .00732 is below .03087.

At half separation the relative two-by-two unitary has determinant $-1$ in this example, since $\det U(t)=e^{2\pi it}$. Its trace is purely imaginary. The first sampling check tried to compare a numerically zero real part to its own roundoff-sized standard error. The corrected script checks zero directly, samples the imaginary part and tests the signed binary outcomes separately. Averaging a pair with its reverse cancels the imaginary part.

For a biased selection use the diagonal turn $t+\sqrt{.1}(\sqrt{.2501}-\sqrt{(t-.5)^2+.0001})$ alongside a flat line. Its endpoint corrections vanish and the derivative perturbation has magnitude below $\sqrt{.1}$, so $\epsilon<.05$. Fixing the start at zero gives .2189, outside the bound for uniform starts. Weighting the flat line at .999 instead of .5 can give .998. A quarter-turn reference error makes a unit pair read zero. The [trials](capfield-trials.csv) include these controls, 10,000 simulated experiments each, seed 68012. No hardware data are used.

**Decision.** A local inequality can replace global minimization, and the surface cost limits one accessible boundary statistic. Both reference turns and the apparatus that measures them are inputs. Nothing yet converts a winding into a fixed withdrawal of energy.
