# 61A · Why another shutter can fail

[Index](README.md) · [Prior work and test design](shutters-protocol.md) · [Program](shutters.py) · [Data](shutters-data.csv) · [Tests](shutters-tests.csv) · [Cuts](shutters-cuts.csv) · [Replay](README.md#replay)

The [three-interval receiver](profiles.md) fails if we block its middle interval. Now divide the pulse into nine pieces. Give pieces 1, 4 and 7 to the first reading, 2, 5 and 8 to the second, and 3, 6 and 9 to the third. Blocking the middle third removes one piece of **each** reading. The detector once again sees exactly the same reduction as a uniform filter transmitting two thirds of the light.

![The middle shutter erases one color in the original division and equal amounts in the interleaved division](shutters.png)

The same idea works for **any fixed finite list of intensity shutters**. The price is that the source and receiver may need finer timing. The choice on a particular trial can remain secret. This result is about the limits of the specified measurements. It does not describe a physical mechanism by which a source would discover the apparatus.

## The comparison

Use a single normalized temporal mode per laboratory, common to the two polarization components. In one lab let $w(s)\,ds$ be the normalized pulse energy on $[0,1]$. A passive polarization-independent shutter of intensity transmission $m(s)\in[0,1]$ followed by a broadband bucket with no time tag has effective transmission

$$
T(m)=\int_0^1 m(s)w(s)\,ds .
$$

In standard optics, the creation operator of that one mode transforms into the sum of transmitted and lost modes with squared weights $T,1-T$. For an $n$-photon input the binomial expansion gives no click with probability $(1-aT)^n$ before dark events. Each analyzer label probes only one such mode. The joint quantum benchmark therefore uses precisely [60P](paired.md) with the two effective transmissions. Frequency-selective downstream filtering, interference between times and additional timing records are outside this argument.

## A known theorem applied to the optical record

Include the open shutter. Let $d$ be the dimension of the linear span of the finite list of transmission functions, modulo equality on the pulse. Choose a basis from the nonnegative list and normalize its nonzero transmitted measures to probability measures. They have no atoms. By [Alon's continuous splitting theorem, Theorem 1.2](shutters-protocol.md), at most $2d$ cuts divide the interval into pieces that can be assigned to three groups $G_1,G_2,G_3$ such that

$$
3\int_{G_j}m(s)w(s)\,ds=T(m)
$$

for each group and each member of the basis. Linearity gives the same identity for every physically valid shutter in the span. The partition is fixed before identifying the mask on any trial.

In [60Z](profiles.md) the source has three successive pure polarization vectors and equal slot energy $E$ in one lab. Instead emit the $j$th polarization throughout $G_j$ at local energy density $3Ew(s)$. Each group still has total energy $E$ before the shutter. Feed its selected energy into one of three integrals. Fire by the same clipped minimum rule. Each integral has been multiplied by $T(m)$ regardless of the projected polarization. **The entire old calculation applies for every mask at once**, including all four cells, arbitrary local combinations of the two mask lists, both signs and all corresponding or crossed analyzer choices. Each side can have its own partition. No local marginal depends on the distant mask.

This is a separate construction for each advertised finite span. A common exact partition for every measurable shutter is impossible for this method. A mask transmitting only $G_1$ would give two groups nothing. The idealized field has finite mean pulse energy as before. Its jumps need unlimited bandwidth for exact implementation. A finite set of jumps can be smoothed on sets of arbitrarily small pulse weight, giving arbitrarily small errors at finite precision since the response is Lipschitz and mean energy finite. This does not hold with an arbitrary fixed bandwidth cap.

## A continuum of masks to finite precision

In cumulative pulse-energy coordinates, cycle through three colors $M$ times, giving each color one third of each cycle. A shutter open until an arbitrary time then closed has effective transmission discrepancy at most $2/(3M)$ for each group, by counting complete cycles and the last partial one. The first subinterval attains equality. Integration by parts gives discrepancy at most $2V/(3M)$ for any mask of total variation at most $V$ in these coordinates.

If every group transmission differs from $T$ by at most $\delta$, the minimum of the transmitted readings is between $(T-\delta)_+$ and $T+\delta$ times the original minimum. Thus the change of local firing probability is bounded on average by $a\mu\delta$ using the mean scale from 60Z. Coupling both binary decisions to the same random draws as in the balanced model bounds the joint total variation by

$$
a\mu\delta_A+b\mu\delta_B.
$$

For example, 100 cycles per side suffice for error below 0.001 for all closing times in the weak model with $a=0.8,b=0.75,\mu=0.08$. A fixed receiver with 100 cycles could still fail a finer test. This is a resolution cost, not an exact continuum equivalence.

## Checks and a failure outside the span

[Code](shutters.py) integrates step masks and the first two Fourier harmonics on a flat pulse. Three cycles balance both, as well as a held-out linear combination, because a nonconstant Fourier mode of order one or two sums to zero over the three shifts. Independently inverting the polarization construction by bisection on 18,000 random draws gives every conditional cell to better than $10^{-9}$ relative to uniform transmission. Seed 610131. The [tests](shutters-tests.csv) retain a failed negative control. Reversing the middle cycle still balances the cosine. A sine test detects the reversal. A third harmonic and a shutter open only for the first ninth also break the original three-cycle construction. [Cuts](shutters-cuts.csv) and [scanning errors](shutters-data.csv) cover 1 to 64 cycles.

For the specific three-cycle alternative, open A only for its first ninth. Without leakage the classical response is just the dark probability 0.0001. The ordinary bucket model gives $1-0.9999/(1+0.08(0.8)/9)\simeq0.00716$. On 500,000 independent fresh pumps use 0.00363 as the dividing rate. Either directional Hoeffding error is below 0.00011 given absolute bias at most 0.0005. Bound leakage on a nominally closed group by the energy estimate in [60Z](profiles.md), calibrate the timing, envelope and dark rate independently, and keep all missed gates in the unfavorable direction. This test addresses a fixed implementation only. Adding that shutter to the library and designing a new partition is a different model.

**Assessment.** One scalar integral is simpler than a coordinated polarization pattern, three integrals, extra random scales and the imported pair distribution. The construction shows why an enlarged boundary record can still leave the receiver law undetermined. A principled bound on temporal changes would constrain the imitation.
