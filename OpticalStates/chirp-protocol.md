# 39B · Can one pulse attain the coverage ceiling?

29 December 2026 UTC · [Source 4b630f7](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4b630f734f6c5c83defb82a292aa5581e894fe1e) · [Upper bound](band-proof.md)

## Question

For the same full lossless one-photon ladder and a uniform range of starting momenta, keep $F=\int |v|^2dt$ fixed. Can sweeping the phase rate linearly attain the 39A mean ceiling in a weak, long limit? Determine the behavior at the two edges separately. Test whether sweeping slightly past each end suffices to approach the same probability uniformly. Keep negative momentum steps. A transfer rule for the intensities alone cannot certify faithful transfer of a superposition.

## Literature before extension

* [Vitanov, PRA 1999](https://doi.org/10.1103/PhysRevA.59.988), [Eqs. (3), (4), (8), (10a)](https://arxiv.org/pdf/quant-ph/9811066#page=3), gives exact two-state Landau–Zener probabilities both at the crossing and after it. These are prior results. [Munsch et al., Nature Nanotechnology 2014](https://doi.org/10.1038/nnano.2014.175), [Eq. (2)](https://arxiv.org/pdf/1311.4295#page=2), apply swept resonance to spins. [Tan et al.](https://doi.org/10.1021/acs.jpclett.6c01634), [Eq. (15)](https://arxiv.org/pdf/2607.00583#page=4), compare chirped quantum and semiclassical drives. [Flegel et al., 2026 preprint](https://arxiv.org/abs/2612.39247) consider counterdiabatic calibration.
* [Malinovsky and Berman, PRA 2003](https://doi.org/10.1103/PhysRevA.68.023610), [discussion of Fig. 2](https://arxiv.org/pdf/quant-ph/0209108#page=3), treat successive momentum crossings. [Shalibo et al., PRL 2012](https://doi.org/10.1103/PhysRevLett.108.037701), [discussion of ladder climbing and Fig. 4](https://arxiv.org/pdf/1107.5526#page=2), study chirps in an anharmonic oscillator. Treat separated crossing estimates and the first transition in a nonlinear ladder as familiar.
* [Leghtas, Sarlette and Rouchon, J. Phys. B 2011](https://doi.org/10.1088/0953-4075/44/15/154017), [§3.1, Theorem 1](https://arxiv.org/pdf/1012.5429#page=6), address adiabatic ensemble control of a finite ladder. [Later scalar-control study](https://www.sciencedirect.com/science/article/abs/pii/S0005109825006314) also separates driving and adiabatic scales. Here finite integrated squared strength gives nontrivial transition probabilities even at infinite duration. The [39A screen](band-protocol.md) covers minimum-energy inversion and analytic scattering bounds.
* Count the linear sweep idea, edge formulas, two-state energy trade and ordinary spectral perturbation as known. Check the attainability of the exact common-envelope bound, with edge control and the full infinitely many reverse steps in this model. Web and literature-index access included preprints and selected text. Some successor records were available only as abstracts or snippets. This is no evidence of priority.

## Fixed comparison

1. Use $W=1/2$, $q$ uniform in $[-1/4,1/4]$, $F=W\log(2)/\pi$ and $T=F/g^2$. Sweep $\dot\phi/2$ from $-W/2$ to $W/2$ at constant rate, $v=g e^{-i\phi}$. Compare a fixed pitch, a sweep shifted up by $W/4$ and one widened by $\sqrt{g/8}$ on each side. No knowledge of individual offsets. Check endpoints against exact two-state reference limits and distinguish pointwise, uniform and mean convergence.
2. Primary comparison at $g=1/32$ is the band-matched linear sweep versus the fixed pitch with identical duration and strength. Require an unconditional hit fraction on the expected side of 0.30. Use total adverse bias 0.02 per setting, one-sided family risk 0.01 across the two settings. Use no count-based decision if there is insufficient separation. Keep all launches. Other strengths $1/8,1/16,1/64,1/128$, shifted and widened sweeps and endpoints are diagnostic holdouts. Include a zero interaction.
3. Use a time-dependent ladder solver independent of the Landau–Zener formula. Compare independent time integration, cutoff, time step and offset integration refinements separately to $10^{-9}$ on resolved probabilities. Do not treat finite-time oscillations as statistical noise. Retain failed grids and distinguish control fluence from work and time. Use the conventional quantum model at the identical measured preparation.

## Search ledger

~~~text
n9979  Landau Zener pulse linear chirp energy inversion bandwidth optimal minimum energy RF pulse adiabatic theorem average transition probability ensemble detuning
n9980  chirped pulsed Bragg diffraction accelerating optical lattice Landau Zener transitions momentum ladder atom optics Bloch bands multiple orders
n9981  selective inversion optimal linear frequency sweep fluence bound saturation Zakharov Manakov transition probability Landau Zener pulse
n9982  quantized field multiphoton Landau Zener transitions cavity quantum rotor chirp momentum ladder ladder climbing Bragg avoided crossing
n9983  Landau Zener formula rigorous adiabatic isolated pair avoided crossing two scales Hagedorn Joye theorem infinite dimensional spectrum
n9984  Bloch chirp adiabatic inversion exact pulse minimum energy lower bound swept radiofrequency bandwidth Landau Zener 2026
n9985  NMR inversion frequency sweep Shinnar Le Roux optimal energy chirp logarithmic inversion error power width lower bound linear sweep flat top
n9986  quantum Kerr oscillator Landau Zener isolated crossings chirp first photon nonlinear ladder climbing adiabatic theorem 2026
n9987  half Landau Zener transition probability start at avoided crossing t=0 to infinity half passage Vitanov sudden endpoints exp formula
n9988  finite time Landau Zener model exact transition finite endpoints half crossing Vitanov Garraway 1996 theorem
n9989  weak coupling linear chirp pulse ensemble uniform excitation lower bound optimal broadband inversion Bloch frequency dependent Landau Zener 2026 rigorous adiabatic square root scaling
n9990  Landau Zener resonances hierarchy adiabatic ladder climbing Kerr oscillator Barth Friedland Neishtadt consecutive chirp level transition probability
n9991  Landau Zener first crossing ladder climbing chirp probability Barth Friedland superconducting circuits energy sweep optimal pulse control power bandwidth population inversion
n9992  bandwidth minimum energy 2026 adiabatic Bloch pulses chirp logarithmic error measure uniform Landau Zener Magland exact upper bound weak field frequency sweep
n9993  optimal control continuous ensemble Bloch equations chirped adiabatic passage theorem detuning reduction 2025 inversion uniform bounded pulse
n9994  "Ensemble control of n-level quantum systems" chirp detuning rotating wave adiabatic Hamiltonian related theorem
~~~
