# 36D · Can a finite-energy reference cover an entire temporal boundary?

29 December 2026 UTC · [Source 851575c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/851575c26a01592629a278b9a2df010b151a2923)

Move from [a few modes](probe-proof.md) to an ideal periodic boundary, one propagation direction, one oscillator for each positive Fourier harmonic, no zero mode. Adopt the ordinary bosonic spectrum in units $a\,2\pi/\mathcal T$ for period $\mathcal T$. How large can the response difference on a mean-energy-limited signal be if a single fixed probe sees trace distance at most $\epsilon$? Seek the best asymptotic modulus and constant, with a matching impossibility for all probes. Compare a thermal pair with deliberately chosen weights. Distinguish the supply of the field spectrum from [the minimum on a sheet](../ActionScale/boundary-proof.md).

## Originality screen

* [The anisotropic chiral boson, JHEP (2019)](https://repo.scoap3.org/records/51138), [Eqs. 4.22–4.23](https://arxiv.org/pdf/1909.02699#page=13), for exponent one. Counting oscillator states at energy $n$ gives the ordinary partition number. [NIST DLMF Eq. 27.14.8](https://dlmf.nist.gov/27.14.E8) is the Hardy–Ramanujan asymptotic. Treat both as known. The [earlier ring comparison](../Receivers/orbital-protocol.md) used partitions for a different radiation question.
* [36B](device-protocol.md) and [36C](probe-protocol.md) screen weighted channel-state distances, faithful probes, energy-constrained norms and least-supported direction tests. In particular [arXiv:1802.05719, Lemma 3](https://arxiv.org/pdf/1802.05719#page=7) uses truncation and [arXiv:2003.08153, Lemma A11](https://arxiv.org/pdf/2003.08153#page=16) a stronger spectral condition. Do not claim an ordinary harmonic spectrum meets that condition. PRX Quantum 6, 040306 (2025), [indexed introduction](https://www.osti.gov/servlets/purl/2568617#page=2), discusses extrapolation from low-energy coherent probes. Direct full text inaccessible here. A family of wave training inputs differs from one calibrated joint state.
* Screened finite-duration bosonic communication, state counting and black-hole information, Choi and diamond distances, later learning and continuity bounds, and the proposed logarithmic calibration question. Some sources accessible as abstracts and excerpts. No priority claim. The comparison is not a gravitational entropy calculation.

## Fixed comparison

1. Use $D_E$ as in 36C but with harmonic energy, fixed $E>0$, and a fixed finite budget $B>0$ on the signal side of the reference. Test whether any power survives. Try a sign reversal on a least-supported occupation, splitting into low, intermediate and high energies for the converse. Track constants, including the factor from a coherence between vacuum and a high harmonic. Compare thermal weights proportional to $e^{-bn}$ per state and equal sharing of a power-law mass within each energy shell. Check a missing mode, erasing phase, a fixed cutoff and an unremoved zero mode. Investigate other spectra only if the same proof covers them directly.
2. Compare partition counts by independent recurrence and occupation enumeration, check convergence to the asymptote, and use actual two-dimensional trace distances, trial frequency scans and computed nonasymptotic bounds. Use natural logarithms, $E=1$, reference shell weights $(1+n)^{-3}/\zeta(3)$, thermal $b=1$ and held-out .73. Confirm finite identities to $10^{-9}$. Separate numerical precision, the finite energy cutoff, finite distance resolution and physical sampling.
3. Primary illustration. At energy 12 choose the pattern with one unit at harmonic 12, test identity versus a phase reversal on that pattern alone, with a dedicated signal of mean one supported on vacuum and that pattern. Compare the plus frequency in the real balanced basis to midpoint with .002 adverse bias and .01 directional risk. Keep every trigger and compare with the trace distance on the fixed reference, without assuming trace distance is a single accessible detector. Other variants exploratory.

## Search ledger

~~~text
n8593  energy constrained diamond norm channel tomography Choi distance logarithm continuity modulus infinite harmonic modes bosonic field Hardy Ramanujan quantum channel discrimination energy
n8594  effective dimension photon pulse periodic boundary integer partition modes finite time entropy Bekenstein Schiffer Pendry quantum communication bosonic channels one dimensional
n8595  chiral boson integer partitions degeneracy energy periodic boundary coherent Fock Hamiltonian quantum channel state counting Hardy Ramanujan
n8596  quantum process tomography bosonic field infinitely many modes energy constraints trace norm Choi continuity channel truncation optical spectra optimal probe states
n8597  "energy-constrained diamond" "Choi" logarithmic bound tomography energy input Gibbs states infinite modes Hamiltonian continuity modulus scale
n8598  "energy-constrained diamond" faithful state distance competing channels thermal state Choi continuity bound logarithmic discrimination power spectrum degeneracy
n8599  integer partitions Bekenstein Schiffer quantum information single boson channel periodic one way modes radiation one-dimensional capacity Pendry finite duration number of states
n8600  energy constrained state compression holography entropy bound quantum information transmission single bosonic field periodic box chiral boson integer partitions density
n8601  "Out-of-Distribution Generalization for Learning Quantum Channels" bounds coherent states log energy arxiv
n8602  Hölder continuity quantum channel coherent state tomography energy Fock cutoff log learning unknown channels out of distribution arbitrary states probes
n8603  Hardy Ramanujan partition asymptotic p(n) DLMF 27.14 exact formula
n8604  "The anisotropic chiral boson" 1909.02699 DOI 2019
n8605  "out-of-distribution generalization" coherent arxiv 040306 quantum channel energy bound theorem generalization coherent Fock states
n8606  logarithmic modulus inverse entanglement-assisted channel tomography infinite dimensional Gibbs energy constrained diamond channels reference ratio logarithm Hardy Ramanujan 2026 quantum channels degeneracy
~~~
