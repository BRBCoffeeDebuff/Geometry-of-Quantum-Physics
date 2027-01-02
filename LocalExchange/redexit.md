# 66I · What leaves when the atom keeps a mark?

[Index](README.md) · [Prior work and test design](redexit-protocol.md) · [Program](redexit.py) · [Data](redexit-data.csv) · [Mesh](redexit-steps.csv) · [Scan](redexit-scan.csv) · [Trials](redexit-trials.csv) · [Replay](README.md#replay)

A resonance eventually empties. Can we leave anything behind? Yes. Let an atom change to a longer-lived state while it emits a photon of **lower frequency**. The atom retains the difference. This is the established [Raman mechanism](redexit-protocol.md). Its two exits give us a useful test of what selected the mark and what paid for it.

Take two distinguishable versions of one pulse, separated by a precise delay. Each alone raises the mark about 78.54% of the time. Put them into an equal coherent sum and the prediction rises to **89.85%**. Change the sign between them and it falls to **67.23%**. These are probabilities per trigger. The energy of a raised mark stays the same. Halve the assumed gap while keeping the coupling unchanged and all three probabilities survive. The shifted photon carries away the difference.

![Every preparation supplies the same mean energy. The mark and the two kinds of outgoing light divide it differently.](redexit.png)

The new part of the reasoning is a comparison of these readings, using familiar scattering and a circle of phases. The construction assumes a single incident photon, a metastable level, an action scale and an ordinary quantum measurement. It does not derive these ingredients.

## Why a second exit matters

Suppose the complete, time-independent system is closed and the incoming scattering state has zero projection onto its bound eigenstates. The spectral projection onto those states commutes with evolution. The projection remains zero. Thus it cannot end entirely in one of those bound states by waiting. This statement uses asymptotic preparation and the **whole** Hamiltonian. A local excitation is a different observable. A pulse placed next to the device with an initial bound component, or a changed coupling, would require separate accounting.

An excited material level **plus a traveling photon** belongs to an outgoing continuum. It need not be a bound state of the complete system. Use an initially ready level, a resonance and a stable marked level of energy $A g$ above ready. The input has energy $A\omega$ with $A=\hbar$ in ordinary quantum theory. Let the two open channels at fixed total energy be
$$
 |\mathrm{ready};\omega\rangle,\qquad |\mathrm{mark};\omega-g\rangle .
$$
Require $\omega>g$ throughout the input band. Write $x=\omega-\Omega$ and $v=(\sqrt{\gamma_0},\sqrt{\gamma_1})^\top$. In the flat-coupling approximation the resonance amplitude $a$ solves $[(\gamma_0+\gamma_1)/2-ix]a=v^\top u$ for incoming amplitudes $u$. Subtract $va$ from $u$ to get the outputs. On the direction $v$ this is a phase of unit modulus, on its orthogonal complement it is identity. For input in the first channel the mark probability is
$$
 h(\omega)=\frac{\gamma_0\gamma_1}{[(\gamma_0+\gamma_1)/2]^2+x^2}.
$$
This is [Biswas and van Enk, Eqs. (1)–(2)](https://arxiv.org/pdf/2108.00498#page=2). The energy balance $A\omega=Ag+A(\omega-g)$ holds separately at every frequency on success. The incoming photon number equals the outgoing photon number. Energy stored in matter need not mean removal of a whole unit of radiation action. A real transition can change radiative rates when its frequency shifts. Holding them fixed is a controlled model comparison.

## Circle of launch phases

Take a unit spectral amplitude in norm with uniform weight on $[\Omega-B,\Omega+B]$. Translation by $\pi/B$ winds the phase around the circle exactly once. Remove the constant carrier phase. The delayed amplitude differs by $e^{i\theta}$, $\theta=\pi x/B$. It is orthogonal to the first. The pulses generally overlap in time. The normalized sum and difference have relative spectral weights $1\pm\cos\theta$.

Define $p=\int h\,d\theta/(2\pi)$ and $c=\int h e^{i\theta}\,d\theta/(2\pi)$. Mark probabilities are $p\pm\Re c$. The **marked** outputs of the two individual launches have overlap $c$ before normalization, and the unmarked outputs have overlap $-c$. Together they are still orthogonal. A measurement on the material alone does not reveal the whole wave. Ordinary spectral filtering of these two different power spectra is sufficient to explain the contrast.

For any stationary acceptance $0\le h\le1$,
$$
 |c|\le\frac{\sin(\pi p)}{\pi}.
$$
Orient the cosine to take the real part along $c$. At fixed mass $p$, move acceptance to the arc where this cosine is largest. Subtract the value at the arc edge from the integrand. The mass difference integrates to zero and the gain is pointwise nonnegative. Integrating the cosine on the full arc proves the claim. This bound is sharp among spectral probabilities, with no assertion about realizing a sharp passband by one causal resonance. It explains why near-certain writing leaves little phase contrast in this yes-or-no readout.

## Numbers and checks

Use $\Omega=20,B=1,\gamma_0=\gamma_1=1,g=8$ in angular rate units. Then $p=\pi/4$, $c=\int_0^1\cos(\pi x)/(1+x^2)\,dx=.113055$. For either launch alone the mean energy 20 in units of $A$ times the rate unit divides into 6.2832 in matter, 9.4248 in shifted light and 4.2920 in unchanged light. Dropping the shifted exit loses nearly half the incident mean energy. Changing the gap to four halves the first number and raises the second to 12.5664. Setting $\gamma_1=0$ blocks writing. Including a slow decay of the record would restrict the available read time.

Run **python3 -B redexit.py**, seed 66009. Direct shell scattering with Gaussian quadrature checks unitarity, the two overlaps and energy balance against scalar integration to $10^{-9}$. Separate [midpoint refinement](redexit-steps.csv) at 8,192 bins reaches $2.5\,10^{-9}$ accuracy. The [bandwidth scan](redexit-scan.csv) tests the circle bound. The [simulated counts](redexit-trials.csv) were 8,948 and 6,688 in 10,000 trials per coherent setting. The mixture control gave 7,864.

Independently calibrate the pulse spectrum, phase, incident photon statistics, gap, exit bands, radiative rates, extraneous channels, read fidelity, timing and reset. Use a read time after scattering and before decay, bounding temporal tails independently. Score a valid mark as one and all other triggers zero. Allow .02 total adverse difference bias. Reject the incoherent equal-means model above .11 absolute difference. Hoeffding gives false rejection at most $2e^{-81}$ and missed rejection below $e^{-92}$ at the target, plus calibration risks. Standard quantum mechanics predicts the contrast. A model measuring only normalized classical converted powers predicts the same relative spectral integrals. Individual outcomes require a readout law.

Could a stationary mark keep essentially all the energy while the input still carries a sharp clock?
