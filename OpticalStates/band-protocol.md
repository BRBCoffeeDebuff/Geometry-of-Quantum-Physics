# 39A · Does pulse shaping remove the range limit?

29 December 2026 UTC · [Source 9f95017](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9f95017ce4386aa244072949cdc81649da3f005f) · [Fixed pulse](unwrapped-proof.md)

## Smallest claim

For the one-photon ladder of 38Z replace the constant exchange by the same prescribed, bounded, piecewise smooth complex envelope $v(t)$ on every launch. No use of the initial offset, no ancillary measurements. Is there a rigorous bound on uniform-band mean transfer in terms of the bandwidth $W$ and $F=\int |v(t)|^2dt$ alone? Allow all negative momentum steps. Compare to deliberately using the offset. Keep envelope fluence, frequency-control work and optical energy distinct.

## Screen before derivation

* **Closest two-state result.** [Epstein, J. Magn. Reson. 167 (2004) 185–210](https://doi.org/10.1016/j.jmr.2003.12.014) applies the Zakharov–Manakov formula to RF pulse design. [Magland, thesis posted 2009, §1.7, Theorem 1.7.1 and Corollary 1.7.2](https://arxiv.org/pdf/0903.4363#page=13) gives the exact continuous energy formula. In its conventions the continuum term is $(4/\pi)\int\log(1+|r|^2)d\xi$ with additional nonnegative bound-state terms. In inversion language the logarithm measures minus log survival. Theorem 1.7.3 treats hard pulses. The thesis points back to Faddeev and Takhtajan (1987), and [Ong et al., IEEE TMI 2023](https://doi.org/10.1109/TMI.2022.3231782), [refs. 14–18](https://arxiv.org/pdf/2103.07629#page=9), address discrete design with phase constraints. Count the two-state trade as established.
* **Closest general machinery.** [Gerdjikov, 2002 archive text](https://arxiv.org/pdf/nlin/0206014#page=15), Eqs. (2.45), (2.50)–(2.51) and Appendix B give dispersion and trace identities for generalized finite matrix scattering. A diagonal interaction picture makes each finite ladder a system of that type. [Sinitsyn, Lin and Chernyak, PRA 2017](https://doi.org/10.1103/PhysRevA.95.012140), [Eq. (7)](https://arxiv.org/pdf/1609.06285#page=2), constrain survival at an extremal slope under an infinite linear time sweep. Here the parameter indexes preparations at fixed control. [38Z literature](unwrapped-protocol.md) includes Bragg momentum acceptance.
* Treat half-plane analytic continuation, scalar log integral estimates and finite matrix trace methods as prior work. Check the explicit bound and constants on the **infinite** quantized exchange ladder with a one-way success event and arbitrary prescribed finite pulse. Look for a short proof avoiding inverse reconstruction or classification of complex zeros. These searches include neighboring fields and successors. Access to earlier books and some journals was limited to references, abstracts or preprint versions. No priority claim.

## Comparison fixed in advance

1. Use 38Z units, one photon, $q$ uniform in $[-1/4,1/4]$, $g=1/32$, $T=\pi/(2g)$. Hit means zero photons and momentum in $[3/4,5/4]$. Baseline constant $v=g$. Compare the same magnitude with a half-time sign flip, with a phase rotation and with a scan across the band. Hold out the reversed scan and twice the duration. The single primary limit is the uniform-band average for **any** common pulse at the baseline fluence. The standard comparator is the same unitary quantum ladder. The two-state comparator may err on the full records.
2. Broken control uses a phase rotation specific to each known $q$ to cancel the detuning. Count all launches, including loss and ambiguity. Predeclare a coarse test at hit fraction 0.60, allowance 0.02 per probability accounting also for band and control uncertainties, family risk 0.01 for common and offset-informed arms together. If a bound or a gap does not support that rule, report failure. No statistical tests for the diagnostic variants.
3. Integrate without using the proposed bound. Compare held-out profiles and numerical cutoff, integration and time refinements separately to $10^{-9}$ on resolved probabilities. Include a zero drive and an independent evolution. Check a complex-frequency or integral identity used in the proof if available. Report where an approximation fails. Determine which phase or time information the shaping consumes.

## Search ledger

~~~text
n9962  nonlinear Fourier transform Zakharov Shabat trace identity fluence inversion NMR pulse energy bandwidth detuning bound
n9963  Bloch ensemble inversion minimum energy bandwidth pulse selective excitation exact bound log two level trace formula
n9964  multilevel Landau Zener Brundobler Elser extremal slope no go hierarchy constraints time dependent coupling scattering analytic continuation
n9965  NMR pulse selective excitation energy bound log inversion trace formula Epstein Magland continuous Zakharov Shabat
n9966  multicomponent scattering trace identities N wave linear system arbitrary diagonal spectral parameter Hermitian multilevel nonlinear Fourier transmission bound
n9967  bandwidth integrated log survival probability arbitrary multilevel pulse detuning ensemble quantum control power bound Bode Fano spin inversion
n9968  Bloch pulse energy bandwidth logarithmic error adiabatic pass quantum control spin ensemble 2026 lower bound theorem
n9969  Bragg pulses atom optics efficiency vs bandwidth integrated diffraction probability bound analytic arbitrary pulse multi-momentum channels
n9970  inverse scattering trace formula N-wave system diagonal matrix Zakharov Shabat principal minors conservation law quadratic Gerdjikov integral
n9971  nonlinear Fourier Plancherel SU(n) scattering trace formulas Blower Kovač matrix nonlinear Carleson log triangular upper left SU(d)
n9972  NMR multilevel pulse trace formula inversion profile energy Magland Epstein Bloch 2026 trace
n9973  Bode Fano bound quantum two level control broadband inversion log magnetic resonance high fidelity energy Epstein RF time bandwidth
n9974  2026 multilevel quantum inversion design inverse scattering Magland Epstein SU(n) Bloch pulse SLfRank trace nonlinear Fourier 2025 minimum energy
n9975  Bragg spectroscopy momentum spread pulse shape integrated diffraction probability bounds transfer time bandwidth velocity selectivity recoil infinite ladder quantum light
n9976  Gerdjikov 2002 Algebraic and Analytic Aspects Soliton Type Equations publication trace identities principal minors scattering multicomponent
n9977  SLfRank Magnetic Resonance Medicine DOI pulse reduced energy rank factorization Ong
n9978  Epstein Magland Shinnar pulse energy higher dimensional SU(N) scattering coefficient integrated bound multi level 2026 nonlinear Fourier transform matrix
~~~
