# 63N · When two bands first reveal a phase

[Index](README.md) · [Prior work and test design](twobands-protocol.md) · [Program](twobands.py) · [Data](twobands-data.csv) · [Refinement](twobands-steps.csv) · [Contrast](twobands-series.csv) · [Replay](README.md#replay)

When light is confined to a frequency band its wave stretches out in time. The reconstruction with [two compact pure pulses](centroid.md) or [three compact mixed ones](third.md) can fail. Even a **pure** positive-frequency pulse can hide a phase change from every receiver lacking a launch clock, for any prescribed number of copies per trial.

Here is the rule for a pair of equal flat bands. Take their center separation and divide by the width of one band. **The first useful number of copies is the first integer strictly greater than this ratio.** A simple comparison of arrival differences reaches that threshold. Being useful can mean very little. For a separation of 4.5 widths even the best invariant measurement on five copies has a single-trial success probability of only 50.00388%.

![For two widths between centers the ranges just touch with two copies. Three permit overlap. The best signal at first overlap can be very small](twobands.png)

The [known example of Jaming and Kolountzakis](twobands-protocol.md) already establishes the failure of low-order arrival correlations. The calculation below also gives the best contrast of an arbitrary invariant joint quantum receiver at the threshold. It uses conventional energy sectors throughout.

## Which total frequencies can interfere?

Use angular frequency in units of the band width $w$, time in units $1/w$, separation $r=D/w>1$. After subtracting a positive lower carrier, the normalized frequency amplitude is
$$
Y_s(\omega)=\big[1_{[0,1]}(\omega)+s\,1_{[r,r+1]}(\omega)\big]/\sqrt2,\qquad s=\pm1 .
$$
With a launch clock these two shapes are perpendicular. They are not translates up to phase. A translation preserving the constant relative factor on the entire lower band would have to vanish.

On $n$ labeled product copies a common delay multiplies the wave by a phase depending only on total frequency $E$. By the spectral theorem every bounded decision effect commuting with these shifts acts separately at almost every $E$. Concretely, use $E=\sum\omega_i$ as the last frequency coordinate with Jacobian one. Operators commuting with all its spectral interval projections are decomposable in $E$. The carrier contributes a common phase. This argument needs no infinite uniform prior for the launch time.

If $k$ copies are in the upper band the accessible interval is $[kr,kr+n]$ and the sign is $s^k$. When $n\le r$, almost every $E$ fixes $k$ uniquely. A common factor in a whole sector disappears from every allowed probability. At equality the overlaps are single points with zero probability. This proves blindness for **all invariant effects**, even with collective processing. It applies also to a general phase $s$ of modulus one. No number of repetitions of those separately invariant trials helps. A reader with coherent memory across trials sharing one time origin may have more copies per decision.

## How large is the first signal?

Take $n=\lfloor r\rfloor+1$. Only neighboring intervals overlap as $2r>n$. Write $b_k=2^{-n}\binom nk$, $f_n$ for the density of a sum of $n$ independent unit uniforms. The squared norm per unit $E$ on branch $k$ is $q_k(E)=b_k f_n(E-kr)$ by the product measure. Different branches at fixed total are orthogonal by disjoint frequency tuples. In the two occupied directions the candidate vectors are $(\sqrt{q_k},\pm\sqrt{q_{k+1}})$ up to a sign. Half the trace norm of the difference of outer products is $2\sqrt{q_kq_{k+1}}$. The positive eigenprojector in each such plane is measurable and invariant. This supplies a mathematical optimum over effects, without assuming an optical circuit that implements it.

For $h=n-r\le1$ write $E=(k+1)r+x$ on the overlap, $0<x<h$. At opposite edges the densities equal $x^{n-1}/(n-1)!$ and $(h-x)^{n-1}/(n-1)!$ by simplex volume. Integration gives the maximum difference of event probabilities
$$
V_n=2\sum_{k=0}^{n-1}\sqrt{b_k b_{k+1}}
\,\frac{h^n}{(n-1)!}\,
\mathrm B\!\left(\frac{n+1}2,\frac{n+1}2\right).
$$
Here $\mathrm B$ is Euler's beta function. Success for equally likely signs is $(1+V_n)/2$. For $r=2$ this gives $V_3=0.134669$ and success 56.73%. The [overlap scan](twobands-series.csv) illustrates the strong suppression near the threshold. For larger $n$ one can always ignore extras, but this first-overlap formula ceases to apply.

## Direct timestamps also see the first change

Unitary Fourier transformation gives the arrival density
$$
p_s(t)=\frac1{2\pi}\left(\frac{\sin(t/2)}{t/2}\right)^2(1+s\cos rt).
$$
Its characteristic function is $F_s(q)=a(q)+s[a(q-r)+a(q+r)]/2$ with $a(q)=(1-|q|)_+$. This follows also from the overlap length of two shifted bands. Record
$$
Z=\cos\left(\frac{r}{n}\sum_{j=2}^n(t_j-t_1)\right).
$$
Independence gives $\mathbb E Z=F_s((n-1)r/n)F_s(r/n)^{n-1}$. At first overlap and $n\ge3$, $(n-1)r/n>1$, so this reduces to $s(1-r/n)^n/2$. For $n=2$ at first overlap it equals $(1+s/2)^2(1-r/2)^2$. Both formulas distinguish the signs. The bounded score uses no mean arrival time, which the hard spectral edges make problematic. Its expectation difference is not itself an event probability difference. A randomized event accepted with probability $(1+Z)/2$ has half that difference.

## Checks and proposed falsification

Run **python3 -B twobands.py** here. [Direct eigenvalue integration](twobands-data.csv) independently uses the full sum-of-uniforms density. The analytic values agree within $10^{-8}$. A discretized frequency calculation convolves tone probabilities and signed cross products. At 2,048 cells per band its discrepancies are below $10^{-3}$, including a roundoff remnant about $3\times10^{-8}$ at a true zero. Independent integration of the two time amplitudes on $[-4096,4096]$ at spacing 0.125 agrees within $10^{-3}$. The [range and spacing refinements](twobands-steps.csv) record missing norm separately. At $r=2$ about 0.047% of triples fall outside that window. Their score is zero in the finite calculation. A shift of the timestamps by 23.1 cancels. An actual gate tied to the source can leak a launch reference and must be separately audited.

At $r=2$, predict zero on pairs and $\pm1/54$ on triples. Count all trains including losses, assigning zero to failures. Measure spectral shape, offsets, timing response, source independence, phase and detector errors separately. With absolute systematic uncertainty at most 0.002, the [four planned comparisons](twobands-protocol.md) at 300,000 independent trains per setting reject a discrepancy above 0.010 with family sampling risk at most $8e^{-9.6}$. This stringent bias budget is hypothetical. Physical preparation has imperfect edges and finite observation. No measured data are claimed. Ordinary classical normalized intensities independently multiplied give the same timing correlation. The invariant optimum uses a particular one-excitation product state and the quantum probability rule.

What defeated a universal copy count was a gap in accessible frequency sums. A subtler issue for a mixed source is whether just filling the observed spectrum fills the relevant gaps.
