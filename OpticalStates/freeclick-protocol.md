# 56I · Can we discard the loss law for every higher occupation?

31 December 2026 UTC · [Source b19bba1](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b19bba13cbf552923dd03061dcf6d860ba1b5748) · [Plan](../RESEARCH_PLAN.md)

## Question and choices frozen

Use the split-photon geometry of [56H](darkweight.md), but let both local click effects be the same unknown diagonal operator $0\le f(N)\le1$. Fix just $f(0)=0$ and $f(1)=\eta>0$. Pool data from randomized swapping of the physical readers if needed. Can the bright and dark marginals still certify one-photon channel fidelity? Seek an exact result at zero dark rate, then a uniform small-error implication or a defeating family of high occupations. No truncation of the outgoing mode in the proof. Test additional assumptions of monotonicity or diminishing increments separately if they help. Consider random attenuation only if necessary. No independence assumption on the two final bits beyond fixed local marginal effects.

## Literature and overlap

* [Lundeen et al., p. 2](https://arxiv.org/pdf/0807.2444#page=2) ([Nature Physics](https://doi.org/10.1038/nphys1133)) describe phase-insensitive detectors by diagonal effects. [Renema et al., p. 2](https://arxiv.org/pdf/1206.5145#page=2) ([PRA](https://doi.org/10.1103/PhysRevA.86.062113)) study nonlinear response for Fock states. The diagonal assumption and the motivation for questioning a linear loss curve are prior.
* [Bohmann et al., pp. 1–2](https://arxiv.org/pdf/1905.12645) ([PRR](https://doi.org/10.1103/PhysRevResearch.1.033178)) use no-click correlations to witness nonclassicality without detailed detector response. [Detection-efficiency mismatch, p. 6](https://arxiv.org/pdf/1609.03911#page=6) ([PRA](https://doi.org/10.1103/PhysRevA.95.042319)) exploits multiphoton sector constraints. [56H](darkweight-protocol.md) logs related source and channel tests. Here the source supplies a protected photon and the unknown is the channel in the other arm. Test a numerical lower bound on the Choi overlap from two marginals with unrestricted high-number detector response. Search covered detector tomography, independent verification, nonlinear thresholds and auxiliary attenuation. Public sources only. No priority claim.

## Comparisons

For unit transfer the conventional prediction is $B=\eta,D=0$ for every allowed response. The ordinary coherent state comparator has Poisson-averaged response and depends on the unknown curve. Allow a detector that clicks on just one photon and is blind to all higher occupations. Try a detector responding at a distant occupation, an impostor channel, an altered detector on one arm and full detection. Test analytic bounds with direct splitter probabilities, finite matrix optimization and increasing number ranges independently. Deterministic tolerance $10^{-8}$, one prospective calibrated decision and an explicit precision or sample budget. Treat an exact zero as an idealization needing a finite interpretation.

## Queries

~~~text
1 threshold detectors arbitrary unknown photon response single photon only calibration uncharacterized multiphoton detector bounds interference click ratio single photon entanglement Fock space
2 site:arxiv.org arbitrary unknown photon detector click response quantum single photon source characterization lower bounds calibration monotonicity Klyshko tomography number diagonal POVM
3 site:arxiv.org measurement detector certification POVM arbitrary photon number dependence click calibration vacuum single photon efficiency optical thresholds saturation squashing
4 site:arxiv.org detector device-independent untrusted arbitrary optical measurement verification quantum transmission channel single rail Choi witness unknown photon response single photon memory single calibration on/off
5 site:arxiv.org entanglement verification efficiency mismatch arbitrary multiphoton attacks threshold detectors nonlinearity squashing detector efficiency constraints
6 site:arxiv.org uncharacterized photon detector nonlinear high photon number superlinear threshold response saturation quantum detector tomography monotonicity Bell detection
7 site:arxiv.org single photon calibration detector tomography reconstruct number diagonal phase insensitive optical detector efficiencies nonlinear response 2026
8 site:arxiv.org Lundeen detector tomography optical phase insensitive detector positive operator valued measure diagonal 2009
9 site:arxiv.org quantum detector tomography nonlinear response detector click single photon superconducting multiphoton linear loss efficiency threshold 2012
10 site:arxiv.org single photon quantum interference phase scrambled unknown response on off detectors certifying optical signal arbitrary POVM higher photon untrusted detectors monotone response device independent single photon 2025
11 site:arxiv.org photon entanglement linear optical verification nonlinear click detector arbitrary unknown response diagonal POVM single photon path steering correlation threshold calibration beam splitter
12 site:arxiv.org bounding unmeasured high photon numbers detector tomography arbitrary binary click model limited calibrations threshold POVM model independent phase randomized Fock 2026
13 site:arxiv.org random attenuation uniformly distributed optical loss binomial uniform photon number detector model independent tomography Fock attenuator monitoring single photons
14 site:arxiv.org untrusted detector multiplexing variable attenuation detector decoy method unknown optical detector calibration photon number attenuation detector independent
15 site:arxiv.org one photon interference threshold arbitrary detector response optical random transmission exact photon number detect high occupancy assumption invariant attenuation
~~~
