# 43K · Which records separate the two descriptions?

[Protocol](foldcopies-protocol.md) · [Proof](foldcopies-proof.md) · [Solver](foldcopies.py) · [Plot](foldcopies_plot.py) · [Replay](README.md#replay)

## Restricted observations

The code samples a complex unit phase $B$ at 512 angles. With $f=\Re B$ apply a spin rotation about $y$ followed by the inverse about $x$, each with profile $sf/\sqrt d$. Compute the entire crossing spectrum, particle and hole energy and reference probability by Fourier transforming the product. Compare to $d$ copies of the ordinary cosine. The squared angular speed of the product supplies the independent energy formula $s^2\langle(\phi'\Im B)^2\rangle/(2d)$. All scans are deterministic with no fitted parameters.

* [Profiles and holdouts](foldcopies-data.csv) include the pure power, a product with zeros $0,.45$, one with $0,.25+.4i$ and one with $0,0,-.32i$. At the two declared strengths the analytic examples match the copied crossing probabilities and reference within $10^{-8}$. The resolved energy errors are below $10^{-14}$. Strength $\sqrt8$ implements the unit blank-normalized radius of [43J](pulsecurve-check.md). At degree two the blank probability .21746089 agrees for both descriptions.
* The smooth increasing phase $\phi(t)=2t+.6\sin t$ fails. The two-quadrature cost is 2.00003916. At strength one the folded blank is .784560 versus .784904. Small errors in a test of minimum cost can thus hide real differences. This single example supplies no uniform continuity theorem.
* [Grid and level convergence](foldcopies-resolution.csv) vary independently. [Scan](foldcopies-scan.csv) includes zero drive. Quadrature points do not count as trials.

## One record outside the restricted family

For this separate diagnostic keep the same ring spacing $\hbar\omega_0$ and apply **only** the first rotation, of peak angle $1/\sqrt2$. In A apply it to two copies with one cycle each. In B use one ring with two cycles. Resolve the total energy above the reference, keeping all runs. The single current along a fixed axis at harmonic $n$ has the ordinary oscillator displacement law. Its vacuum variance at peak angle $\alpha$ is $n\alpha^2/8$ by [43C](twodrives-proof.md), so the excited occupation is Poisson with that mean, each step costing $n\hbar\omega_0$. Both alternatives share the same Poisson mean $1/8$ for total oscillator occupation. Thus A has odd energy probability $(1-e^{-1/4})/2=.110600$ while B has zero. The mean energies differ by a factor of two. For general odd winding both parities agree, so this particular binary diagnostic then fails.

[Independent check](foldcopies-energy.csv) uses a half-period translation of the **whole** prepared state. Its expectation is the energy parity. For these centered single-frequency coherent states it is real and positive, hence obtainable by taking the positive square root of the return probability computed by the fermion determinant. This sign choice would not be justified for a general input.

Classify A for odd fraction above .055300 and B otherwise. With absolute probability bias at most .011060 per model and independent trials, 1,177 preparations suffice for each error below .01 by Hoeffding. Use the [unrounded thresholds](foldcopies-sampling.csv). Verify spacing and energy resolution with separately populated levels, and bound thermal holes, dark events, overlapping pulses and losses. Include unclassified events in the worst-case bias. There is one primary parity test. Blank-frequency data alone have zero contrast. An ordinary classical receiver can resolve the drive frequency, but needs a separate conversion rule to assign integer energy parity. Both parity predictions follow from conventional quantum dynamics.
