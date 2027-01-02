# 66D · How large a charge can a coherent three-setting receiver raise?

31 December 2026 UTC · [Source 124219f8](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/124219f8469b96a0bfc82a9f0542e08a0d920471) · [Plan](../RESEARCH_PLAN.md)

## Screen

Use the score and protected wiring of [66C](secondport.md). Fix the bath temperature, mark gap, blank dimension and number of physical states per mark. Optimize over the chosen energy-preserving unitary with a fresh Gibbs bath on each contact. Assess the threshold for exceeding the stochastic ceiling. Then allow an unobserved multiplicity at the same energy behind each visible mark. Include the cost of preparing the blank.

* [Scharlau and Müller, Lemma 8, Eq. (10)](https://arxiv.org/pdf/1605.06092#page=8), [Quantum](https://doi.org/10.22331/q-2018-02-22-54), bound the excitation probability of a two-level system for a finite bath and discuss tightness. The need for a bath vacancy, shell degeneracy and thermal swaps are prior work. [66C](secondport-protocol.md) gives the related cyclic-correlation and thermodynamic searches.
* [Dykema, Paulsen and Prakash, Lemma 3.7 and Proposition 3.8](https://arxiv.org/pdf/1709.05032#page=10), preprint version, derive the projection commutation condition for optimal tracial graph correlations. [Kruglyak, Rabanovich and Samoilenko](https://doi.org/10.4213/faa201), published classification of scalar sums of projections, is prior. We need only the elementary three-projection case and give its short proof. [Canonical Leggett–Garg inequality under energy constraint](https://doi.org/10.1103/PhysRevA.98.022138), [preprint §III](https://arxiv.org/pdf/1805.04665#page=3), concerns an energy constraint on a measurement process. Here energy is deposited in a charged terminal subspace by a conserving contact.
* Literature and cross-field searches include the subsequent finite-reservoir, temporal and synchronous-correlation literature. These screens are limited by indexing and access. The remaining comparison combines the **operator cap on activation** with the observed cyclic score. Avoid priority claims.

## Design

Use one charged level per label and an arbitrary blank with at least two levels at energy zero. Then test the harder version with arbitrary finite multiplicity and arbitrary finite bath spectrum identical on each launch. Check the ceiling over capped effects with independent numerical optimization. Test a 32-level ladder at ratio .95 and try to rescue the larger gap $\epsilon=k_BT\log 3$ by using three physical states per label. Use ten bath energies at that gap with multiplicities $3^k$ for the latter example, comparing a nondegenerate bath at the same gap. Directly simulate the involution in excitation sectors and check Gibbs weights and energy balance to $10^{-10}$. Include deliberately dephased controls and show what happens to the required bath size.

Use 300,000 independent launches, seed 66004, with the same one terminal score as 66C. At the larger gap test the nondegenerate-mark assumption. Set the threshold from the analytic limits before simulation. Require combined adverse bias .005. Quantify separately whether the model exceeds one third under those allowances. No optimization on trial data.

## Fixed decision after the derivation and before trials

At the larger gap and blank dimension at least two, the single physical state per mark null has ceiling $11/72$. Reject it for mean above .20. On the same 300,000 trine launches also test the independently motivated protected stochastic ceiling $1/3$ for mean above $1/3+.0075$. Use a union bound for both decisions and keep failed trials at zero. The separate condition about the size of the blank must be calibrated for the first test. The second admits arbitrary hidden size. The ladder scans, dephasing and numerical optimizations are controls. No claim about the precise gap is possible without calibrated multiplicity.

## Search log

~~~text
site:arxiv.org thermal operations degeneracy transition probability from maximally mixed subspace higher energy gap maximum excitation finite thermal bath bound general Hamiltonian qubit Gibbs stochastic
site:arxiv.org thermomajorization thermal operation fully degenerate levels transfer excited population upper bound finite baths beta swap absorption cooling third law finite bath
site:arxiv.org Leggett Garg inequalities unsharp biased positive operator-valued measurements trace bound optimal visibility finite temperature energy constraints
site:arxiv.org energy budget temporal correlations quantum maximal violation Leggett Garg temperature energy cost qubit thermal states unsharp observables
site:arxiv.org Hilbert Schmidt overlaps positive matrices fixed trace minimum pair sum qubit trine frame potential projections fusion frames tight frame
site:arxiv.org speed limits detection operator thermal qubit bath bound instrument resource theory finite temperature dark counts measurement thermodynamic cost reversible
"Canonical Leggett-Garg Inequality" energy constraint measurements quantum temporal correlations energy budget bound Hamiltonian
site:arxiv.org finite baths thermodynamics bound transition probabilities highest energy shell harmonic oscillator beta swap thermal operation quantum third law Scharlau Mueller finite bath
site:arxiv.org "finite baths" beta swaps energy gaps capacity degeneracy bath thermal operation finite dimensional qubit bath realizable Gibbs transitions
site:arxiv.org Horn's lemma marginal eigenvalues operator partial trace projections "quantum marginal" thermal operations Ky Fan shell degeneracies
site:arxiv.org "Leggett-Garg" "thermodynamic" energy temporal correlations measurement cost finite temperature heat bath sharp 2025 2026
site:arxiv.org cyclic three binary tests "trine" maximal overlap POVM fixed detection efficiency biased no click outcome Leggett Garg test quantum violation
site:arxiv.org sum three projections scalar Kruglyak Rabanovich Samoilenko 3/2 n=3 algebra projections Tight fusion frames classification
site:arxiv.org synchronous correlations three projections trace sum trine biased POVM nonlocal games optimum graph elliptope Dykema Paulsen Prakash 3 projections sum scalar
site:arxiv.org graph correlation function complete graph K3 synchronous quantum correlations sum projections minimum trace fixed dimension tracial 1/2 threshold
site:arxiv.org heat bath finite degeneracy thermal operations maximum excitation probability subspace dimension energy shell min ratio degeneracies Gibbs cooling finite reservoirs
"On sums of projections" Kruglyak Rabanovich Samoilenko sum n=3 3/2 theorem paper operator algebra
site:arxiv.org "graph correlation function" "K3" Dykema Paulsen complete f_q 3 small graph projection
"three projections" "synchronous" 3/2 projections correlation table 3 settings arxiv 2026 KRS tracial state projection sum identity
~~~
