# 91I · When darkness shortens the wait

[Index](README.md) · [Prior work and test design](fastphase-protocol.md) · [Program](fastphase.py) · [Data](fastphase-data.csv) · [Meshes](fastphase-mesh.csv) · [Random controls](fastphase-random.csv) · [Power](fastphase-power.csv) · [Replay](README.md#replay)

**With constant brightness, turning as fast as possible in one direction gives the earliest reliable answers. Allow a dark gap and the fastest complete answer can arrive sooner.** Suppose one cycle of relative phase takes at least one second and the light can deliver the whole pulse in half a second at peak brightness. Put half the light in the first quarter second. Start a second identical flash at half a second. The corresponding arrows in the two flashes are opposite, so their sums cancel exactly at .75 seconds.

The decisive detail is what happens while the light is off. The two controls must keep a relative clock even during the gap. If someone can independently choose the phase of the second flash, the waiting requirement disappears.

![The earliest possible finish as the peak varies and the early decisions lost to a dark gap](fastphase.png)

## A shortest time, with the physical restrictions stated

Use two normalized one-photon temporal modes with the same density $p(t)$ in inverse seconds. Their relative phase $\phi(t)$ is absolutely continuous, with $|\dot\phi|\le\Omega$ in radians per second on the whole launch interval. Let $C=2\pi/\Omega$ be the shortest cycle time. Take $0\le p\le1/A$ and $\int_0^T p=1$. Thus $A>0$ is the least time the source must be lit. The two signals have no other distinguishing information. Under conventional quantum theory a certain error-free final label is possible precisely when the modes are orthogonal,
$$
 z=\int_0^T p(t)e^{i\phi(t)}\,dt=0.
$$
An ideal coherent mode measurement is allowed. Processing and reporting time after receipt are excluded. Exact compact support is an idealization of temporal envelopes, not a claim of strictly time-limited positive-frequency free fields. Smooth edge and leakage errors must be calibrated in a physical implementation.

**Shortest possible completion**
$$
 \boxed{T_{\min}=\max\{A,(C+A)/2\}.}
$$
For constant illumination across the full duration the minimum is $C$ if the peak allows it. In general constant illumination requires at least $\max(A,C)$. For $\Omega=0$ no finite time suffices.

### Proof by looking along the middle arrow

For $A\le T\le C$ turn the coordinate system so the phase at $T/2$ is zero. Every phase angle is bounded in magnitude by $\Omega|t-T/2|\le\pi$. Therefore
$$
 |z|\ \ge\ \int_0^T p(t)\cos(\Omega|t-T/2|)\,dt .
$$
For constant $p=1/T$ the right side is $\sin(\Omega T/2)/(\Omega T/2)$. A linear phase attains it. Applying the same argument to every prefix of duration at most $C$ shows how the circle minimizes displacement at a fixed distance walked. This is a special case of [Schur comparison](fastphase-protocol.md). With constant brightness on a train of length $C$, [91H's earliest decision curve](earliestcolor.md) is therefore optimized simultaneously at every inspection in the ideal mode model.

For a free envelope the cosine is smallest at the two edges. Put density $1/A$ in the two edge intervals of length $A/2$ each. Any alternative moves some mass to a larger cosine. Equivalently subtract the cosine at the inner edges and integrate the signed density difference, which now has nonnegative product everywhere. Evaluating gives
$$
 |z|\ \ge\
 \frac{\sin(\Omega A/4)}{\Omega A/4}
 \cos\!\left(\frac{\Omega T}{2}-\frac{\Omega A}{4}\right)
 \quad\text{for}\quad A\le T\le(C+A)/2,\ A\le C .
$$
The bound is positive before the stated deadline and attained by a linear phase with the two edge flashes. The imaginary parts cancel by reflection. At the deadline the two illuminated intervals differ by exactly $C/2$. When $A\ge C$, take a flat pulse of length $A$ turning once at rate $2\pi/A$. Delivery alone then fixes the shortest time.

For $0<A<C$, equality at the shortest time forces the edge illumination almost everywhere by strict cosine ordering. Equality in projection requires the maximum allowed angular distance at all illuminated times by continuity. Saturation from the midpoint to each endpoint forces maximal constant slope on each half, including the gap. Going out to the same side on both halves would leave a nonzero imaginary component. Thus the sweep is fixed up to orientation and an overall phase. This conclusion refers to the specified relative clock. An independent reset while dark changes the premises.

## Which notion of earliest survives?

Fix $C=1,A=.5$. By time .5 the fastest complete design has used just half its light. Its unambiguous fraction from the first flash is $.5-\sqrt2/\pi\simeq .04984$. Sending everything in the first half instead gives $1-2/\pi\simeq .36338$ at that time, then stalls for good. Maximizing early decisions and minimizing the time until certainty select different preparations. There is no single fastest curve over every admissible history in this example. The graph also compares a full steady turn, which succeeds completely at time one.

An unbounded relative phase jump in a dark gap permits two opposite flashes arbitrarily close together. A reversal at the midpoint instead makes the two sides contribute in the same direction. At the held-out $A=.73$ the earliest finish is .865 cycles. A reversal with the same two windows leaves overlap .79482. The [direct integrals](fastphase-data.csv) keep these failures. No real-space path of a light ray is shortened.

## One physical comparison

Independently prepare one photon of each type. Overlap them on a balanced beam splitter in matching spatial and polarization modes and read both exits over the entire gate. Standard two-photon interference gives coincidence probability $(1-|z|^2)/2$ by taking the squared norm of the antisymmetric amplitude. This measures the overlap needed for the proof without building the optimal timed receiver. For two ordinary equal-energy coherent waves with independent uniform relative phase the mean product of the two output energies in single-input energy units is $1-|z|^2/2$. That analog product is a different observable. A deterministic complex field that is fully accessible admits a direct phase comparison.

At duration .625 cycles and minimum on-time .5, $|z|\ge .344536$ and the ideal coincidence probability is at most .440647. Count at most one coincidence per launch, retaining silent and unresolved launches as zero. Require 9444 or more coincidences in 20000 independent trials to reject the joint assumptions. The cutoff adds .02 adverse bias and $\sqrt{\log(200)/40000}$ to the ideal bound at one-sided risk .005. Verify input numbers, matched timing, polarization, controls during darkness, source peak, background, bandwidth, extra modes, dead time, gate separation and splitter balance independently. An excess can arise from ordinary distinguishability in a hidden degree of freedom. A dark-time reset supplies a deliberate violation.

For two threshold detectors with efficiency $\eta$ and independent dark probability $d=.0001$ per recovered gate, write $q$ for ideal coincidence. The probability of one specified quiet output is
$$
 s=(1-d)\big[q(1-\eta)+(1-q)(1+(1-\eta)^2)/2\big].
$$
Both quiet has probability $b=(1-d)^2(1-\eta)^2$. Exactly one clicks with probability $2(s-b)$ and both with $1-2s+b$. The [forecast](fastphase-power.csv) gives detection probability .98889 for a reset at .98 efficiency and less than $2\times10^{-9}$ at .95. That large loss of power makes the independent efficiency measurement important. These are two-photon design values conditional on the stated source, with no measured data.

Run **python3 -B LocalExchange/fastphase.py**, seed 91009 in the [pinned environment](README.md#replay). Direct numerical integration checks the limiting pulse shapes. Independent envelope linear programs and a sorted allocation agree within $10^{-8}$ on finite cells. At the primary setting midpoint bias falls from .000554 at 20 cells to $1.35\times10^{-7}$ at 1280. The [random slope checks](fastphase-random.csv) optimize projected overlap for 900 paths separately from binomial forecasts. The analytic comparison handles the continuum.

**Decision.** A simple minimum selects a circle or a pair of flashes depending on how the lamp is constrained. The argument uses the geometry of possible records and a physically calibrated phase clock. It does not fix the energy paid on identification. More than two possible phase patterns require simultaneous cancellations.
