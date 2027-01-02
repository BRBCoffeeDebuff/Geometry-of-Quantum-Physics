# 84D · Can a drive budget force a visible signal in a narrow receiver?

2 January 2027 UTC · [Source 70b503d8](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/70b503d8cfc6bc4e5d26f25fae65c97e0c325cc8) · [Plan](../RESEARCH_PLAN.md)

## Smallest claim and prior work

[84C](halffield.md) put a lower bound on the fraction collected from an ideal binary mask only with a detector premise. Try to replace it by a **measured input-output work comparison** for the real action coordinates of [83G](turngain.md). In a periodically driven gate the carrier can be varied while keeping the gate and incident action fixed. Compare the energy cost on a low test carrier with the power of the residual through a narrow receiver at a high carrier. Check the premise against a gate on the raw field. Include both quadratures and all converted frequencies. No assumed photon counting law.

* Dubois et al., [Eqs. (10)–(12)](https://arxiv.org/pdf/1212.3921#page=5), [PRB 88, 085301 (2013)](https://doi.org/10.1103/PhysRevB.88.085301), use the same absolute-value sum and its derivatives for photo-assisted shot noise. See also their Refs. 45–47. The underlying spectral inversion is prior work. We ask how a slope or one budget for the **classical wave energy change** in a driven isometry bounds the dark port across carriers.
* [Capmany and Fernández-Pousa §4.1](https://arxiv.org/pdf/0911.0657#page=17), [JOSAB](https://doi.org/10.1364/JOSAB.27.00A119), distinguish optical approximations and scattering without nonpositive oscillator frequencies. [Globosits, Hüpfl and Rotter, Eqs. (9)–(10)](https://arxiv.org/pdf/2403.19311#page=4), [PRA 110, 053515 (2024)](https://doi.org/10.1103/PhysRevA.110.053515), derive pseudounitarity including negative frequencies in a time-periodic wave equation. These are different physical constraints. Our real action isometry need not be a canonical quantum optical modulator. See also [83I](turnnoise.md) on noise.
* [83G](turngain.md) already gives the harmonic extension for this energy, the logarithmic sharp-edge divergence and long-input gain results. [83H](turnspeed.md) gives failure of a peak-speed comparison. A total energy ceiling implies a first-moment tail bound by ordinary Markov inequality. The target is a cost of moving action beyond the **receiver detuning**, possibly much smaller than the carrier frequency. Searches included follow-ups on localization, clocks, applied modulation and current noise. Access limited to selected articles and indexed excerpts. No priority claim.

## Comparison before calculation

Use frequency units of the clock, equal-action sinusoidal inputs at 8.25 and 8.75 for calibration, receiver carrier 40.25 and half-width 8. The driven column consists of real periodic functions of squared sum one, with one output of amplitude $0\le b\le1$. In the difference port of 84C the residual multiplier is $2b-1$. Examine a nearly binary premise $\langle(2b-1)^2\rangle\ge.90$. Try to bound the fraction in the receiver if normalized calibration work is at most .015 at 8.25 or if its drop from 8.25 to 8.75 is at most .01. Fix these as separate conditional designs before checking whether they are informative.

Use smooth toggles $2b-1=\tanh(\beta\cos m t)$ and a smooth complementary completion. Sweep sharpness and harmonic rate separately. Check an analytic single harmonic, a constant, a hard gate, a raw-field switch, a carrier-dependent switch and an omitted auxiliary output. Compare spectral calculation on the control with actual real sinusoids and a distinct analytic limit. Require $10^{-9}$ agreement for resolved smooth examples. Retain divergence or inadequate margins. Plan a bounded test with systematic error and 1% size for an independently calibrated set of settings.

## Search log

~~~text
site:arxiv.org optical temporal modulator frequency conversion positivity negative frequencies rotating wave approximation single photon envelope time gate exact band limited
site:arxiv.org negative frequencies quantum electro-optic modulation scattering Bogoliubov transformation time varying dielectric Floquet photon number nonconservation positive frequencies
site:arxiv.org photonic frequency converter phase modulator frequency bin unitarity positive frequencies optical carrier semibounded spectrum phase modulator quantum frequency modes
site:arxiv.org temporal mirror abrupt time modulation negative frequencies drive energy exchange photon action conservation Manley Rowe electromagnetic time interfaces
site:arxiv.org photon arrival temporal wave function strictly positive frequencies pulse abrupt truncation localization negative frequency norm Hardy signal
site:arxiv.org energy constraint photon spectral cutoff error bound leakage modes positive energy finite time modulation electron photon pulse transmission
analytic signal envelope frequency modulation Bedrosian theorem negative frequencies square-wave carrier amplitude sideband energy hard shutter
site:arxiv.org "negative frequencies" "positive" pulse localization photon fidelity maximum overlap strictly localized single photons
site:arxiv.org unitary "negative frequencies" electro optic amplitude modulator photon sidebands optical limit Capmany temporal modulation nonuniform envelope
site:arxiv.org "pseudounitary" Floquet photon frequency positive negative frequencies energy pumped time periodic scattering 2024 2025
site:arxiv.org quantum field electrodynamics "time-dependent beam splitter" temporal mask moving boundary energy flux Schwarzian switching radiation dynamical Casimir
site:arxiv.org time gated photons modulation mode multiplication Hilbert transform Bedrosian condition nonoverlapping spectra amplitude modulation frequency
site:arxiv.org finite energy strict localization photon wave packets positive frequencies truncated waveforms projection error negative frequency content
Floquet sideband energy sum absolute frequency modulation photon flux modulation work positive negative frequencies sideband upper bound modulation efficiency
site:arxiv.org photon assisted shot noise second derivative voltage reconstruct sideband probability harmonics absolute value Levitov Lesovik photo assisted noise
site:arxiv.org optical modulation sideband reconstruction "negative frequencies" photon emission quantum power spectrum frequency conv energy
"half derivative" binary function fractional Sobolev space characteristic function no jumps H 1/2 circle Brezis indicator functions constant theorem
site:arxiv.org modulation positive negative frequency "work" time dielectric energy identity temporal scattering spectra sideband energy cost drive
site:arxiv.org leviton "derivative" excess noise photo-assisted voltage spectroscopy probability Pn absolute value q Gabelli Rech
site:arxiv.org "photo-assisted" "second derivative" noise voltage drive harmonics probabilities Dubois minimal excitation states
site:arxiv.org "characteristic" "Brezis" integer valued H^{1/2} function constant lifting Sobolev functions
~~~
