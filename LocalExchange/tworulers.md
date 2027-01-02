# 76B · When two different action scales fit

[Index](README.md) · [Prior work and test design](tworulers-protocol.md) · [Program](tworulers.py) · [Data](tworulers-data.csv) · [Band](tworulers-band.csv) · [Trials](tworulers-trials.csv) · [Replay](README.md#replay)

How much can we learn about the unit of action from a delay experiment? Think of a dial that turns at a rate proportional to the energy deposited. Try two different conversion factors. If the two dials both track the same wave throughout an interval, they must turn at the same rate, as long as the energy is sometimes nonzero.

That argument can fail spectacularly if we look only at regularly spaced times. In one simulation **two rates differing by a factor of nine** passed exactly the same checks. Interleaving times throughout the interval exposed the difference. In another simulation even a continuous scan helped very little because the deposits were tiny. Neither dial turned far enough to see them disagree.

![Comparison of two candidate rates and how a small fraction of informative marks limits the precision](tworulers.png)

This is a **calibration** result. It could tell us which values are consistent with a proposed conversion from energy to angular frequency in a given apparatus. The independent energy and time references already supply dimensional information. Geometry alone has not selected a numerical value or required that such a conversion work.

## What can be compared without assuming either candidate is right?

Write $b=1/a$ for inverse action, so that a deposit $q$ has trial angular frequency $bq$. Use [76A's two batches](phasedates.md) with a fixed receiver, single-input mark probability $p>0$, date law $\mu$ and normalized marked energy distribution $\nu$. The latter is the histogram on single launches averaged **before** dividing by the overall mark rate. It therefore accounts for changes of efficiency with date. No covariance or diagonal response is assumed.

Let $z_b=C_b/p$ be the fraction of intensity aligned after the phase correction $e^{ibtq}$. For $\Phi(x)=\int e^{ixt}d\mu(t)$ and any two trials,

$$
 \boxed{z_b+z_{b'}\le 1+\int|\Phi((b-b')q)|\,d\nu(q).}
$$

To see why, separate the marked output by its energy label, including every hidden multiplicity. At energy $q$ the residual wave as a function of date is a vector in $L^2(\mu)$ with values in that multiplicity space. Its squared norm contributes the energy weight. Alignment measures the squared length projected onto $t\mapsto e^{-ibtq}$ tensored with that space. The other projector uses $b'$. The two scalar unit functions have overlap magnitude $|\Phi((b-b')q)|$. The largest eigenvalue on their span of the sum of the two projectors is one plus this overlap, by diagonalizing their two-by-two Gram matrix. Integrate the [known projection inequality](tworulers-protocol.md) against the actual energy weights. For continuous energies the direct integral can be formed using the measured spectral representation and Fubini, with zero-weight fibers omitted.

This upper bound is sharp already at one energy. Illuminate two frequencies $bq,b'q$ equally and accept their phased sum into a single output at $q$. Align the phase of the two date functions so their inner product becomes positive. Their sum realizes the maximal eigenvector. For centered uniform delays, use a difference if the sinc is negative. The accept row has norm one after division by $\sqrt2$, so this is a valid lossy measurement. At $q=1$ with $b=1,b'=1.4$ and delay width $2\pi$, both alignments reach .87841. Incorrectly treating either trial as exact would give a much stronger restriction.

## What if one scale really is exact?

If $z_{b_*}=1$ the marked wave lies in the corresponding projection subspace on almost every occupied energy. In that case there is equality of a different kind,

$$
 z_b=\int |\Phi((b-b_*)q)|^2\,d\nu(q).
$$

For delays uniform on an interval of width $T$, the modulus is $|\operatorname{sinc}((b-b_*)qT/2)|$, using $\sin x/x$. Thus two different inverse actions cannot both give exact alignment if positive energies have positive probability. For nonnegative frequencies and energies [76A](phasedates.md) also gives the converse from perfect alignment to an exact spectral law on the illuminated subspace. A deterministic energy scale error would change the inferred value, and the experiment cannot distinguish these without a separate reference.

For eight dates $2\pi j/8$ and energies 1 and 2 the phase changes by whole turns between $b=1$ and $b'=9$. Their alignments can both be one. Uniform continuous dates of width $2\pi$ make the alignment at 1 vanish when 9 is exact. A finite sample of independently drawn continuous times still estimates the continuous expectation. Repeating observations at eight fixed points estimates a different expectation.

## A confidence set from one preselected phase correction

Assume an exact scale exists, and freeze the reference $b$, date window and a threshold $q_0>0$ before collecting data. Record the unconditional fraction $F$ of single launches marked at energy at least $q_0$, and the total mark rate $p$. On interference trials use the four phases and signed score from [76A](phasedates.md). Let its mean be $C_b$. For $F>0$ set $L=(p-C_b)/F$. If $L<1-1/\pi^2$ and $L\ge0$, solve $1-\operatorname{sinc}^2 x=L$ on $[0,\pi]$. Then

$$
 |b-b_*|\le 2x/(Tq_0).
$$

Indeed the squared sinc decreases on that interval and beyond it is at most $1/\pi^2$. All energies at or above threshold would contribute too much loss if the separation were any greater. If the threshold fraction vanishes or the loss is too large, this procedure returns an unbounded set. At $T=2\pi,q_0=1$ this gives the right panel of the figure. The inverse-action interval maps to an action interval by reversing the endpoints and taking reciprocals of positive bounds. A nonpositive lower bound leaves the action unbounded above.

Take $N=2^{20}$ independent launches per batch. In the second batch one may turn the signed score $S$ into a binary draw of probability $1/2+S/8$, including a fair coin on every failure. Transform the binary mean back by multiplying by eight and subtracting four. This costs precision but has the specified expectation and a binomial sampling law. For $e=\sqrt{\log(3000)/(2N)}$, raise the observed $p$ by $e+.002$, lower $F$ by $e+.002$ and lower $C_b$ by $8e+.002$. The resulting upper ratio gives a simultaneous confidence set at risk .001 under the assumptions. A nonpositive lower denominator yields no bound. A negative upper numerator rejects compatibility with the score model. Hoeffding plus a union bound controls the three statistics. The deterministic .002 budget for each includes calibrated timing, phase, reference energy, classification at the threshold, losses and background. The threshold must be resolved even for energy exactly on the boundary, a demanding assumption in this example.

This covers all candidate inverse actions from a **single** predetermined reference. Taking the narrowest result after scanning many references would need simultaneous control. A wide interval or a value inside it gives no evidence by itself that any exact law holds.

## Independent checks and failures

The program propagates each superposition through a complex contraction, performs the phase sum and compares with direct projection and a separate Fourier integral. It refines quadrature from 8 to 128 nodes, and the continuous energy band from 8 to 2,048 points against adaptive integration. Errors pass $10^{-8}$ at the finest resolution. An initial Fourier cross-check used the opposite sign. It failed by .07187 on an asymmetric grid with complex hidden amplitudes, while the symmetric time interval masked the mistake. Correcting the phase to $bq-\omega$ restored agreement. Both signs of the sinc attain the projection limit in the appropriate coherent controls.

In 20,000 simulations per case (seed 76002), with energies 1 and 2 equally weighted, $p=.8$, $T=2\pi$, $q_0=1$ and reference $b=1$, the median inverse-action radius was **.09125** at the true reference, and .21148 when the actual value was 1.12. Neither was falsely excluded, including adverse shifts. At 9 the continuous experiment returned no finite radius around 1. The control that applied the same formula to eight fixed dates wrongly excluded 9 in all 20,000 repetitions. Tiny energies and a blind instrument were uninformative. A zero-energy component reduced the usable fraction. Only the frozen continuous procedure carries the stated risk.

**Decision.** A reliable conversion could be inferred conditional on a physical energy reference, coherent preparation and an exact conversion law. To explain it we must identify a physical reason why the time generator and a measured local energy should agree. The existence of a good fit would not supply that reason.
