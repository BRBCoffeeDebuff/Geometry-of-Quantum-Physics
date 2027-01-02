# 88S · Can remote consistency determine the threshold law and its independence from a local record?

2 January 2027 UTC · [Source 2f947719](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2f9477191c0ae9d98ae93bb1f4cb61a207b5809a) · [Plan](../RESEARCH_PLAN.md)

## Claim and comparison

Use the [88R comparison](tworecords.md) to ask about a different physical premise. Alice chooses a basis on her member of a maximally entangled pair of dimension $d$. Bob asks whether his member is in a designated group of $k$ labels and retains any accessible side record. Grant the standard normalized conditional rays for computational and Fourier settings. Allow unknown probabilities of Alice's outcomes. Assume deterministic membership on basis rays and a threshold on the squared projection for uniform-modulus rays. Test whether no signalling on the joint record fixes its law. Challenge transfer to an ordinary single qubit and the meaning of an auxiliary record. A classical device informed of the chosen conditional ray may signal. Treat that as failure of the extension.

## Literature checkpoint

* [Zurek, Phys. Rev. A 71, 052105 (2005)](https://doi.org/10.1103/PhysRevA.71.052105), [discussion of rational fine graining and Eq. (30)](https://arxiv.org/pdf/quant-ph/0405161#page=21), and [Barnum, 2003 preprint, pp. 3–4, starting at Eq. (3)](https://arxiv.org/pdf/quant-ph/0312150#page=3) use symmetry of equal coefficients and discuss additional assumptions for probability. The fine-graining route itself is known.
* [Simon, Bužek and Gisin, Eqs. (1)–(3)](tworecords-protocol.md) explain the steering obstruction. [Causal Rigidity of Born-Type Probability Rules, 2026 preprint, Theorem 1](https://arxiv.org/pdf/2602.09056#page=9) assumes normal steering, no signalling and countable affinity. Here the remote weights are not supplied. We restrict the comparison to two bases and a proposed threshold response.
* [Colbeck and Renner, Nature Communications 2, 411 (2011)](https://doi.org/10.1038/ncomms1416), [Theorem 1](https://arxiv.org/pdf/1005.5173#page=4), address additional predictive information under freedom and quantum assumptions. [Leegwater](https://doi.org/10.1016/j.shpsb.2016.01.003) analyzes parameter independence. [Passaro et al.](https://doi.org/10.1088/1367-2630/17/11/113010) use steering to certify randomness. These broader claims are not ours. We ask for a direct finite constraint on a specific latent comparison and an observable tag.
* Compare [26T](../Fields/steering-proof.md) on eliminating remote probabilities, [63T](erasetag.md) on conditional preparation transfer, [74N](gaincurve.md) on finite-sweep records and [84V](latebit.md) on a late bit. Public preprints, selected articles and follow-up searches, incomplete access. No priority claim.

## Checks

Compare the usual quantum prediction without conditioning on remote outcomes, the threshold prediction and explicit broken cases. Use all masks or balanced families, allow biased remote labels and test non-product side information. Seek an independence proof or a simple counterexample. Check $d=2,3,10$ and unseen gains, irrational cuts, hidden correlations with a uniform marginal and a mask leak. Distinguish finite-grid bias, independent simulation fluctuations and optical errors. Target $10^{-11}$ in linear identities, $10^{-8}$ in constrained optimization, and a six-standard-error check in Monte Carlo. For the remote proposal count all events, missed tags and timing.

## Search log

~~~text
site:arxiv.org entangled remote steering no signaling correlated local hidden variable memories reused outcomes two copies nonlinear Gisin correlations between particles same hidden parameter Born random number
site:arxiv.org no extension of quantum theory predictive power simplified theorem steering no signaling hidden variable accessible randomness Colbeck Renner Fankhauser Leegwater
site:arxiv.org "no-signalling" "shared randomness" correlated hidden threshold steering independent copies auxiliary system randomness quantum measurement outcomes information
site:arxiv.org hidden variables no-signalling steering classical side information quantum randomness certification same pure state prepared remote entangled reference freedom no-signalling
site:arxiv.org steering remote preparation same mixed state "Gisin" nonlinear probability dynamics hidden-variable access 2026 collapse ensemble signaling
site:arxiv.org "shared randomness" no signalling repeated clocks singlet hidden random threshold correlated across runs two measurements
site:arxiv.org Born rule no signalling steering uniqueness probabilities independence random seed reused pilot wave non equilibrium subquantum information Valentini
site:arxiv.org "predictive advantage" local hidden variables quantum no signalling ancilla conditioned hidden variables Bell steering Einstein perfect correlations 2026
site:arxiv.org Born rule maximally entangled states equal probabilities Fourier basis steering rank k projection no signalling rational envariance ancilla derive
site:arxiv.org derivation Born rule "no-signalling" uniform Schmidt decomposition rational dimensions rank projections perfect correlations Groisman Nenashev Steinberg
site:arxiv.org Born rule no signaling conditional auxiliary records noncontextuality preparation envariance maximally entangled mixed reduced state Fourier phase counters
site:arxiv.org deriving Born probability unequal Schmidt coefficients fine graining symmetry ancilla no signaling finite copies Deutsch Zurek Sebens Carroll 2026
site:arxiv.org random hidden thresholds Born law same random variable no signaling under remote preparations hidden detector parameter information HJW Colbeck Renner 2026
site:arxiv.org arxiv 2026 "Born rule" "no-signalling" decoherence entangled envariance symmetry dimension
site:arxiv.org "No-signalling-based version" Zurek probabilities Schlosshauer no signaling rational Ghirardi
site:arxiv.org no-signaling Born rule Masanes Galley Muller Nenashev Lesovik arbitrary preparation measurement steering Schmidt coefficients counting outcomes basis Fourier
site:arxiv.org steering "Born rule" operational "no signaling" no equal probabilities permutations basis groups maximally entangled unbiased basis rank k derive rational
site:arxiv.org "Born rule" maximally entangled state "no signalling" derive via mutually unbiased bases all permutations 2025 symmetry Ghirardi
site:arxiv.org uniform probabilities steering perfect correlations computational basis Fourier measurement device independent randomness generation mutually unbiased bases 2026 guessing Bob side information equal outcomes
~~~

## Finite resolution check

Measure the mean distance of the conditional threshold laws to uniform by the integral of absolute CDF error. [Vallender's one-dimensional identity](https://doi.org/10.1137/1118101), Theory of Probability and Its Applications 18 (1974), identifies this with the transportation distance for absolute cost. The CDF interpretation suffices here. Use the measured grid only. Compare a within-bin concentration with a smooth control, and test an intentionally misleading claim of exact independence between grid points.

~~~text
histogram cdf same bin masses worst case Wasserstein distance half bin width sharp arbitrary density uniform target 1D Vallender conditional distributions
site:arxiv.org optimal transport histogram discretization Wasserstein 1 linear interpolation CDF uniform distribution conditional Kolmogorov distance EMD
"Vallender" Wasserstein distance distribution functions 1974 formula 1D integral CDF DOI
~~~
