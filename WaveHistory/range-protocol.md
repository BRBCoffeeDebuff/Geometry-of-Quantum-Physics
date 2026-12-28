# 27E · How far does a clock need to compare the pulse?

28 December 2026 UTC · [Source 25e2753](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/25e2753bd92e61e3aa2bfeeae280bafef32e07b1) · [Slotted case](lag-proof.md)

## Small claims and prior overlap

For continuous two-polarization pulses ask which preparations have the same mean time after every allowed lossless guide. Compare ideal rotations and pure differential delays with arbitrary differentiable stationary unitary filters. Limit the sum of relative delays. Does exact equivalence at short delays imply equivalence at long ones? How large can a hidden difference remain at finite precision?

* [27D literature](lag-protocol.md#prior-work) and [27C literature](arrival-protocol.md#prior-work-and-limits) cover Gordon and Kogelnik Eqs. 5.26–5.30, Joshi et al. Eqs. 20–21 and the known polarization and temporal coherence measurements. [Dutta et al., JOSA A 32, 1631 (2015)](https://doi.org/10.1364/JOSAA.32.001631) study integrated two-time coherence of trains. [Westbrook et al., Opt. Lett. 29, 2593 (2004)](https://doi.org/10.1364/OL.29.002593) add biased delay in spectral polarimetry. Abstracts checked. [Ho and Kahn, JLT (2011)](https://doi.org/10.1109/JLT.2011.2165316), [Eqs. 1 and 10](https://arxiv.org/pdf/1104.4527#page=3) add unitary section delays as rotated matrices. We need a criterion for **every** guide, using unconditioned first moments only, rather than an average over devices.
* [Hegerfeldt, published chapter](https://doi.org/10.1007/BFb0106784), [Eqs. 7–8 and following reflection argument](https://arxiv.org/pdf/quant-ph/9806036#page=3) give the established analytic uniqueness method for spectra bounded below. The causal interpretation of position localization there is separate. [Gulla, Ryen and Skaar, PRA 108 (2023)](https://doi.org/10.1103/PhysRevA.108.063708), [introduction](https://arxiv.org/pdf/2109.06472#page=1), emphasize restrictions from positive energy for single photons. [Batenkov, Demanet and Mhaskar](https://doi.org/10.1088/1361-6420/aaedde), [Theorems 2.1–2.2](https://arxiv.org/pdf/1806.09749) treat soft extrapolation with growth and observation assumptions. No claim of priority for analyticity or instability of continuation.
* [Heebner, thesis, group delay discussion](https://www.hajim.rochester.edu/optics/sites/boyd/archive/theses/Heebner.pdf#page=40) and [Claerbout, group delay of all-pass filters](https://sep.stanford.edu/sep/prof/pvi/spec/paper_html/node22.html) give phase-only filter context. The latter is discrete. Verify the continuous single-pole example directly, including the pole location and sign of delay.
* Looked backward and forward across fiber mode dispersion, pulse shaping, coherence, interferometer visibility, time bins, localization and all-pass filters. Some equation images and recent PDFs were inaccessible. No equivalent upper bound located for the contrast of the chosen pair uniformly over all serial plates at a specified total delay. This is a limited search.

## Freeze before calculation

1. Use lossless stationary optics, no postselection, finite input temporal second moments and energy normalization. Compare a pure envelope on the real detuning line with one whose actual frequency is positive. Include finite mixtures. Determine necessity and sufficiency for ideal scans, then try a finite exact list. Show what a scalar dispersive device adds. Ask whether any result chooses a particular arrival or only describes a mean.
2. Try a pair of Gaussian components of unit RMS duration, equal amplitudes, first horizontal at zero and second vertical at separation $L$ with relative sign plus or minus. Use the same initial mean. Bound the mean contrast for any finite network of constant rotations and nonnegative relative delays totaling at most $D=4$. Try exponential time weights. Compare separations 4, 6, 8, 10 and 12. Use a long positive control, delaying horizontal by $L$ and the sum by one. Retain the whole response. Extend the example to smooth finite spectral support above zero and separate any truncation cost.
3. Independently compute means by direct shifted arrays and a frequency-domain calculation. Include noncommuting and fractional delays, random seed 270500, and a held-out chirped envelope from 27C. Refine frequency resolution and domain separately. Target $10^{-8}$ agreement on means and $10^{-9}$ for identities where analytic. Probe a scalar resonance on an unpolarized mixture and check whether a purely polarization-based rule misses it. Keep failures.
4. One simple experimental precision comparison at $L=12$ in units of the RMS width. Use 50,000 independent synthetic arrivals per sign in the long control and separately a fixed short device with delays 3.5 then 0.5. Use seed 270501. Center each pair's time about the corresponding path midpoint. Use bounded scores clipped at ±12, simultaneous 99% coverage for four means with an assumed independent 0.01 bias per mean including saturation. Test for a contrast with disjoint intervals, estimate sufficient size for the long control and compare the short limit with the bias floor. No trial drops. No claim about all experimental instruments from a bound for measurements of the mean.

## Searches

Exact web and scholarly queries on 28 December 2026 UTC in addition to [the first screen](lag-protocol.md#search-log).

~~~text
m2502  time integrated polarization coherence correlation finite delay bounds interferometer measurement equivalence peak times group delay mean Stokes vector
m2503  coherence time delayed wave packets distinguishability finite duration operations path difference interference visibility Gaussian tails optimal delay time bin early late
m2504  temporal modes separated time bins coherent superposition relative phase measurement limited time delay interferometer resource bound quantum access coherence gap
m2505  spectral phase reconstruction temporal modes separated pulses interference delay Pauli phase recovery ambiguity finite bandwidth analytic continuation instability time-frequency
m2506  visibility time delays early late pulses Gaussian exponential visibility distinguishability max delay multiple arms optimal time bin interferometers coherence
m2507  compact spectral support Fourier reconstruction short time window unstable analytic continuation prolate superresolution stability extrapolation
m2508  semibounded spectrum quantum evolution vanishing correlations any open time interval Hegerfeldt analytic reflection boundary theorem energy positivity pulse localization
m2509  coherence analytic signal positive frequencies analytic continuation time delay boundary one sided Fourier transform power spectrum coherence interval positive
m2510  arbitrary passive causal "delay operator" "exponential weights" polarization mode dispersion differential group delay optical impulse response finite length lossless spread estimate
m2511  quantum speed limit delay time packet interferometer coherent versus incoherent finite temporal resolution Stokes moments delay spread
m2512  "all-pass" lossless single resonance temporal coupled mode theory delay Lorentzian phase 2gamma Wigner Smith transfer function ring resonator exact
m2513  "all pass" delay spectrum Lorentzian group delay pole optical single resonator time domain filter time delay measurement Wigner Smith
m2514  mean time delay tomography arbitrary temporal modes "Lorentzian" spectral intensity single photon spectral measurement optical resonator
m2515  positive frequency pulse localization long time tails Paley Wiener analytic signal quantum optical time-resolved states finite bandwidth frequency cutoff
m2516  bounded differential delay polarization visibility coherence spectral Stokes optical networks unbounded paths polarization time bin delays
m2517  "group delay" reflection single-sided lossless cavity "Lorentzian" exact linewidth all-pass filter temporal coupled mode optics one port analytic group delay
m2518  "all-pass" "group delay" transfer function cavity single mode resonator Wigner delay expression Lorentzian reflected amplitude one sided spectral derivative
m2519  "lossless" "all-pass" "resonance" first order pole single ring resonator time reversal inverse response phase single port time coupled mode theory reflection
m2520  pulse mean arrival time phase-only frequency selective photon arrival time tomography reconstruction spectral density dispersive Fourier transform phase modulation optical delays
m2521  "temporal coherence" birefringence Stokes "time-integrated" pulse delay analyzer Fourier spectrometer interferometry polarization time average delay mean reconstruction
m2522  Gaussian temporal overlap interferometer "delay spread" bound exponential weighted tails Lieb Robinson velocity time bin interferometers shift gates limited
m2523  "visible" coherence gap early late photon delayed operations "time bins" temporal distinguishability interference visibility phase resolution resource delay
~~~
