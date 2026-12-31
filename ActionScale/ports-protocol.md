# 33W · Independently delayed outputs

29 December 2026 UTC · [Source 7874a1e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7874a1eb78d662b145280eb8607a4228b85e5bd4)

**Claim to test.** Start with two real waveforms, strongly commuting nonnegative delay generators and the pure-state preparation assumptions of [33U](height-proof.md). Assume one saturated **total** mean. Try to derive the joint spectral law by smoothing both ports and then smoothing one more. Specify where independent speed bounds and endpoints are needed. Try extension to several ports only with a separate argument. Test whether knowing both individual laws and the total law would have sufficed. Keep individual energies, joint count reporting, conditioning and actual detector dynamics separate.

## Prior checkpoints

* Conventional coherent light split against vacuum yields product outputs. See [Springer et al., PRA 79, 062303](https://doi.org/10.1103/PhysRevA.79.062303), [§§I–III](https://arxiv.org/pdf/0906.1885). Factorization of states requires more than independence of two energy readings. The [33V predecessors](spectrum-protocol.md) cover ordinary independent radiation statistics.
* Hajdu and Tijdeman, [Algebraic aspects of discrete tomography](https://doi.org/10.1515/crll.2001.037), [Thm. 1 and Remark 2](https://math.unideb.hu/sites/default/files/inline-files/disctom8.pdf#page=4), characterize arrays with prescribed zero line sums using products of binomials. This is prior work for perturbing row, column and diagonal sums. Look for the minimum six-entry change. No priority claim for this mechanism.
* [Project photodetection review](../PhaseRouting/FollowUp/literature.md) includes Grangier et al. Eq. 7 and Fig. 2 and [Sekatski et al. Eqs. 1–2 and Appendix B](https://arxiv.org/pdf/2112.11370#page=2). Use its [gated record assumptions](../PhaseRouting/FollowUp/experiments.md) and independently compare threshold and number-resolving readouts. Searches included prior anticorrelation work, sums with fixed marginals, multivariate probability, tomography, and follow-up optical benchmarks. Partial article and index coverage. No claim of a new photonic effect.

## Fixed controls

Use two unit-frequency modes with boundary means 1.4 and .6 in the reference case. Try changing six joint probabilities by $\pm.02$ on the $0,1,2$ block while keeping both marginals and the total unchanged. Embed the competing law as a pure energy orbit. Check time and smoothing speeds from the origin and after filtering. At total one, compare the two allocations to 70/30. Avoid inferring a freely supplied single-photon source or using conditioned trials to assess losses.

Primary score is the signed six-entry pattern on number-resolving output pairs, zero elsewhere. Compare ideal and independently thinned counts with efficiency .8 per port and independent Poisson dark background with zero-event probability .99999 per gate. Use a .005 systematic budget per predicted mean, one-sided .01 errors per specified model. Recalculate all four on/off records with the same gates. Check truncation below $10^{-10}$, compare direct sums with generating functions and a deliberately inadequate readout. No claim that a wave energy is automatically a count.

## Search ledger

~~~text
n7403  joint probability distribution dependent Poisson marginals sum Poisson counterexample independent Poisson joint distribution identical sum projection dependent splitting
n7404  coherent states output beam splitter photocount statistics independent Poisson conditional probability photon number two-mode Fock coherent input loss dark clicks anticorrelation experiments
n7405  quantum probability spectral measure commuting Hamiltonians multiparameter time shifts positive orthant Cramer Wold theorem Laplace transform independent increments quantum optics
n7406  special distributions dependent Poisson variables uncorrelated sum Poisson not independent switching components discrete tomography rows columns diagonals
n7407  coherent states Poisson multi photon statistics independent energy output modes best test first-order correlation factorization coherent Glauber beam splitter quantum detector
n7408  dependent Poisson random variables sum Poisson not independent counterexample matrix Poisson marginals sum independent Poisson math stackexchange
n7409  Hajdu TijDeman switching components discrete tomography null sums row column diagonal polynomial theorem
n7410  site:arxiv.org beam splitter coherent states outputs product states photon probabilities single photon anti coincidence efficiency dark counts threshold detectors POVM Barnett
n7411  site:arxiv.org coherent states output beam splitter factorization independence coherent states product boson modes Kim Springer photon distributions
n7412  site:arxiv.org Cramer Wold theorem Laplace transform positive cone multivariate distributions uniqueness probability 2020
n7413  site:arxiv.org independent Poisson distribution sum not independent identically distributed poisson processes finite dimensional law perturbation
n7414  Hajdu Tijdeman algebraic aspects discrete tomography theorem 1 switching component journal doi
n7415  Conditions factorizable output beam splitter Springer 0906.1885 published DOI coherent states beam splitter Eq
n7416  joint Laplace transform identical independent Poisson two marginals sum dependent identically distributed Poisson copula pair dependent variables sum multivariate counts
~~~
