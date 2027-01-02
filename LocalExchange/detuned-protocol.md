# 62B · What bare-energy mismatch is unavoidable when all waves must be seen?

31 December 2026 UTC · [Source 380ba5c6](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/380ba5c686ac4c81e2ff73e8b5fb8445ad67251c) · [Plan](../RESEARCH_PLAN.md)

## Question and screen

Keep the finite contact, degenerate input modes and known complete accepted sector of [62A](shells.md). Drop exact commutation of the propagator with the free energy. For a uniform test ensemble of the incident modes, measure the initial and final total bare energies with the acceptance flag. Count the joint probability of acceptance and a nonzero change and the joint second moment of that change. Require a calibrated minimum success probability over all inputs. Find the smallest cost in terms of allowed input and output energies. Ask for attainment by a constant interacting Hamiltonian during the test without altering either free energy.

* [Fan, PNAS (1949), pp. 652–655](https://doi.org/10.1073/pnas.35.11.652), trace extremum, and [later generalization, summary p. 24](https://arxiv.org/pdf/2303.13092#page=24) already give the minimum of a trace on a fixed-dimensional subspace. The diagonal case is an elementary filling argument. Treat it as prior. [61W](two-minima.md) has the stacked successful matrix and its square equality case.
* [Mohammady and Romito, Quantum (2019), Eqs. 10–11](https://arxiv.org/pdf/1809.09010#page=4), [DOI](https://doi.org/10.22331/q-2019-08-19-175), discuss conditional energy accounting. We start diagonal in the measured bare energy and record joint probabilities directly, without weak values. [Guarnieri et al., Phys. Lett. A (2020), §§II–III](https://arxiv.org/pdf/2001.01723#page=3), [DOI](https://doi.org/10.1016/j.physleta.2020.126576), identify possible work in switching a contact. An accepted-only bare energy second moment is distinct from net work.
* The [62A screen](shells-protocol.md) covers strict conservation. Searches of finite-time collisions, measurement constraints, spectral approximation and postselection do not exhaust those fields. The point to check here is the joint observable for a specified support and success floor, its attainable regime and the effect of finite resolution. No priority claim. The unrelated source test [60S](mismatch.md) is unchanged.

## Prediction and falsification before computing

Use the $N=4$ split doublet and one accepted state per matched energy. For success at least $1/8$ on every input test the candidate joint mismatch floor $1/16$. With exactly that flat efficiency test for equal representation of each pair of starting and finishing coordinates among successes despite unequal ready probabilities. Compare a contact tuned by exponentiating a static star Hamiltonian with a direct isometry design. Set the common duration to one in units $\hbar/\Delta$. Keep zero coupling, diagonal-only matching, incorrect weights, finite mismatch resolution, changing detuning and extra output directions as controls. Check rectangular and square cases with random unitaries and several other sizes. Test an independent propagator and at least two numerical tolerances. Use $10^{-9}$ for ideal equalities.

In a prospective test allow independent certification of $p\ge0.10$ and splitting greater than the resolution threshold. Keep every launch including failures. Use 10,000 independent launches of uniformly sampled basis modes and an absolute bias cap of 0.005 on the joint mismatch rate. Exclude the specified split model if the upper end with an added sampling allowance 0.02 falls below the floor. Specify what happens when the energy levels are unresolved. The comparison uses ordinary two-time energy measurements or calibrated wave populations, with different assumptions about the production of individual counts.

## Search log

~~~text
site:arxiv.org deviation exact energy conservation approximate thermal operations energy deviation unitary single shot energy mismatch error work thermal operation
site:arxiv.org energy conserving unitary approximate conservation law commutator measurement WAY fluctuation trade off quantum operation accuracy
site:arxiv.org measuring bare energy changes detuned energy preserving interaction work commutator heat exchange fluctuation theorem finite time resonant detuning
site:arxiv.org residual matrix approximation weighted Frobenius rank lower bound Eckart Young low rank off diagonal matrix entries minimum norm singular value prescribed
site:arxiv.org quantum thermodynamics minimal fluctuations conditional energy change success probability unital coherence input output TPM energy mismatch deterministic postselection measurements 2026
site:arxiv.org quantum gate implementation energy cost conservation law energy change matrix elements error bounds ancilla thermal operations fixed gap kinetic speed
"Ky Fan" "trace" minimization principle sum smallest eigenvalues exact theorem arxiv trace
site:arxiv.org partial trace projection operator Frobenius norm matrix completion diagonal assignment Ky Fan singular values minimum norm weighted energy
site:arxiv.org finite-time interaction energy preserving energy conservation switching cost two point measurement detuning heat exchange thermalization qubits energy mismatch collision model
site:arxiv.org autonomous inverse problem star coupled systems inverse transition probabilities local diffeomorphism endpoint map controllability quantum finite duration static Hamiltonian
site:arxiv.org thermal operations energy shell probabilistic conditional work extraction forward process input-output transition constraint quantum work distributions operation ancilla degeneracies
site:arxiv.org energy conservation laws postselection measurement success probability moment bounds postselected channel probabilities work energy fluctuation
"On generalizing trace minimization principles" Li trace Ky Fan arxiv
"Conditional work statistics of quantum measurements" "DOI"
site:arxiv.org "On Eigenvalues of Matrices" variational principles sum of smallest eigenvalues Ky Fan 1949 convex
site:arxiv.org "switching work" collisions energy conserving thermal operations cost 2025 2026
"Non-equilibrium steady-states of memoryless quantum collision models" doi
"Ky Fan" "On a theorem of Weyl" 1949 DOI sum trace
~~~
