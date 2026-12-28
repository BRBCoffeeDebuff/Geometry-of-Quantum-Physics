# 33L · Before keeping an early record

28 December 2026 UTC · [Source 1ee1280](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1ee12800c25e7c65b0da5dec28867367abacf8ad)

**Claim.** Take the amplitude of one known coherent waveform. Can the Fisher information of a record already available by an early deadline and the Fisher information of the complete classical record at a second deadline both reach the corresponding single-deadline optima in 33K? Test regular finite-score statistics on one common preparation. Use operational causality for arbitrary coherent inputs at each time. Allow all quantum memory and private inputs independent of the signal.

## Precedents

* [Lu and Wang, PRL 126, 120503 (2021)](https://doi.org/10.1103/PhysRevLett.126.120503), [Eqs. (5)–(6)](https://arxiv.org/pdf/2008.08888) give a tradeoff in normalized Fisher losses for two parameters of one model, controlled by normalized imaginary tangent overlap. [Later uncertainty comparisons](https://arxiv.org/pdf/2506.15352) cite it as reference 24. Reuse the known tradeoff if a pair of deadline tangents can be justified. Look for the extra restriction from limited access to the later field.
* [Local Quantum Metrology Prop. 5.2](https://arxiv.org/pdf/2611.17948) gives a sharp local field measurement for one coherent displacement. [Coherent quadrature encodings §III](https://arxiv.org/pdf/1907.04264) treat simultaneous estimation after choosing the encoding. [Headley and Cabot, Dec 23 preprint p. 1 and Fig. 1](https://arxiv.org/pdf/2612.39636) describe sequential readout preserving a global final optimum under pure sensor and ancilla assumptions. A best early measurement is an extra requirement. Here the same scalar amplitude is encoded on a fixed traveling field, and the pasts need not be independent oscillator factors.
* Compare [33K](overlap-proof.md) and [26N](../Fields/choice-proof.md). The latter requires compatibility of an early record with a later binary test on two paths. This time the score itself and the accessible field change. Indexed literature, citations and selected preprints, with no claim of priority or complete coverage.

## Frozen checks

At deadlines 0 and 1 take the real action coordinate of a coherent input to be $\theta(\alpha g_-+\beta g_+)$ with $\alpha^2+\beta^2=1$, positive amplitudes. Use $g_\pm(t)=g(\pm t)$, $g(x)=\sqrt{30}x(1-x)$ on $(0,1)$ and zero elsewhere. Primary balanced. Hold out $\alpha=.25,.8$. Include a separate channel for the second lobe as a commuting control, a classical jointly Gaussian comparison, and a broken assumption where a fresh copy is used at the second time. Distinguish information gathered by the later time from additional information conditional on the early record. Check the imaginary tangent overlap by two calculations and verify the late optimum conditional on a perfect early readout if possible. A single lawful record meeting both separate optima with nonzero tangent commutator refutes the obstruction.

Use direct integral and independent discretization with separate resolution and tail checks to $10^{-5}$ for primary constants. Test finite precision using the normalized score loss and by at least one feasible pair of quadratures. For a proposed Gaussian readout use independent sets of full records at $\theta=\pm .5$, known unit marginal variances, independent .002 absolute systematic allowance on each normalized response, .005 statistical allowance and .01 joint error. State a rejection threshold for the measured pair and the narrow assumptions. No division by successes, no assumption that a finite laboratory pulse implements an infinitely sharp observable.

## Search ledger

~~~text
n7232  joint attainability "quantum fidelity" several pairs optimal measurement homodyne incompatibility Fuchs Caves displaced thermal states single POVM simultaneous measurement fidelity
n7233  multiparameter coherent states displacement simultaneous quantum Fisher information incompatibility quadratures Matsumoto joint estimation commutation homodyne bound
n7234  quantum Fisher information temporal measurement homodyne time continuous incompatibility progressive fidelity attaining displacement same signal different time optimal non demolition past measurement time waveforms
n7235  causal "coherent states" "fidelity" half line projection quadrature real local quantum measurement monotonicity time Gaussian displacement optical field algebra relativistic QFI
n7236  incompatibility estimation same one parameter quantum Fisher information at two times continuous sequential optimal measurements retained record information diffusion disturbance nondemolition coherent state
n7237  quantum Fisher information tradeoff regret incompatibility two pure state parameters angle imaginary inner product Lu Wang Branciard tight tradeoff joint measurements precision
n7238  sequential measurements local Fisher information tradeoff early late detectors quantum metrology temporal quantum information broadcasting time resolution partial access waveform detection
n7239  simultaneous optimal measurement Fisher information stored outcomes compatible estimators pure states Branciard inequality joint qubit attainable entire region tradeoff precision coherent states displacement
n7240  causal sequential homodyne temporal mode coherent pulses Fisher information different deadlines backaction efficient measurement quantum limits local protocol history
n7241  sharp bound simultaneous estimation incompatibility pure states tradeoff Fisher information regret complex inner product normalized weak commutativity 2025 2026 information loss
n7242  coherent state displacement joint estimation homodyne Fisher measurement tradeoff incompatibility simultaneous measurements noncanonical conjugate quadratures optimal linear observables ancillary modes pure Gaussian estimates Holevo waveforms
n7243  two time quantum measurements Arthurs Kelly covariance noises sequential joint quadratures sharp observable commutant Fisher optimality Gaussian ancillary quadratures saturating error
n7244  site:arxiv.org quantum Fisher information sequential early records saturating local quantum parameter information compatibility two measurements noncommuting observables tradeoff prior 2026
n7245  "regret" "Fisher" "Lu" "Wang" tradeoff information incompatibility saturation pure states joint measurement measurement error constraints achievable 2025 2026
n7246  "two times" "Fisher information" "coherent states" sequential measurements quantum nondemolition continuous measurement feedback temporal correlations estimating one parameter simultaneously
~~~
