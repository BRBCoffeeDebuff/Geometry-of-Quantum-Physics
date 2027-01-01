# 72U · Can one thermal visibility force the area law if energy controls both pulse speeds?

1 January 2027 UTC · [Source 03e0cce0](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/03e0cce03aaa1abab0b6411557484bea26d7d2e3) · [Plan](../RESEARCH_PLAN.md)

## Claim to challenge

Try to replace the perfect small-square returns of [72R](smallloops.md) with a rate for a **single faithful fringe contrast**. Take a reference energy with a finite Gibbs partition sum, energy-limited pulses on bounded intervals and a calibrated upper bound on both squared generators by energy plus a constant. The latter fails in [72T](thermalcut.md). Does a visibility loss smaller than fourth order along even one sequence imply scalar phases for all rectangles? Is fourth order itself enough? Test removal of either the domain condition or faithfulness. Look for a route avoiding analytic vectors.

## Originality screen

* [Sjöqvist et al., Eq. (8)](https://arxiv.org/pdf/quant-ph/0005072#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.85.2845), identify the visibility with the modulus of a mixed-state trace. [72R's sources](smallloops-protocol.md) cover the area phase, commutator counterexamples and displacement control. [72S](movetile-protocol.md) and [72T](thermalcut-protocol.md) distinguish energy control of a state from an error uniform over accessible inputs.
* [Arai, Definition 3.4, Theorem 3.5 and Eq. (3.13)](https://eprints.lib.hokudai.ac.jp/dspace/bitstream/2115/32287/1/arai.pdf#page=8), [published paper](https://doi.org/10.1142/S0129055X07003206), integrates a weak commutator under domain and boundedness hypotheses. [Friesecke and Schmidt, Theorem 1](https://arxiv.org/pdf/1003.3372#page=2), [Proc. Royal Society A](https://doi.org/10.1098/rspa.2009.0351), derive the Ehrenfest identity under invariance of the full domain intersection. [Arai and Hiroshima, §2](https://arxiv.org/pdf/1607.04702#page=9), [AHP](https://doi.org/10.1007/s00023-017-0586-x), discuss weak and ordinary Weyl relations. Integrating the form and exponentiating are established steps. The question is whether the **single scalar optical rate implies the weak commutator throughout an invariant domain**.
* [Bagarello, Eq. (1.1)](https://arxiv.org/pdf/1806.10063#page=2), [Phys. Lett. A](https://doi.org/10.1016/j.physleta.2018.06.044), recalls Buchdahl's truncated oscillator commutator. [Becker et al., Theorem 3](https://arxiv.org/abs/2006.06659), [PRL](https://doi.org/10.1103/PhysRevLett.126.190504), discuss energy-constrained dynamics and speed. Also screened analytic integrability, squared commutators in echo experiments, thermal process witnesses, generator bounds and later work on operator domains. Some access was limited to abstracts and search extracts. I found no priority basis for the full implication. Treat it as a conditional synthesis.

## Before calculation

In oscillator units use $X=(b+b^\dagger)/\sqrt2$, $Y=-i(b-b^\dagger)/\sqrt2$ and Gibbs weights proportional to $\exp(-n)$ for number states. Compare the full oscillator (exact area phase, unit fringe contrast at every size) with its compressions to 4, 8, 16, 32, 64 levels. Compare a fixed reference and optimal phase. Test a nonfaithful ground input and a commuting drive. Compute all four independent matrix pulses. Check small squares from .25 down to .001, comparing a fourth-order prediction from the generator matrices and an independent high precision exponential on dimensions 4 and 8. Seek relative error below .01 on the asymptotic coefficient there at the smallest step. Preserve numerical cancellation when visibility rounds to one and report the reliable ranges. Verify the exact finite matrix commutator, positive squared-speed bounds, signed phase and reversal to $10^{-10}$ absolute error where appropriate.

Hold out square sides 1, 2 and 3. Primary is side 3 on the eight-level versus full oscillator, with the fixed bypass $e^{-9i}$. Read the dark port on 2,000 independent launches. At least .10 dark fraction rejects the full model. Require conditional errors under both models below .001 allowing .01 absolute bias, or record failure of the design. Use 200 as a pilot, seed 72021 and five standard errors plus two counts. Calibrate the thermal occupations, leakage to unmodeled levels, inverse kicks, relative phases, missed events and losses independently. A classical modal interferometer gives the same output intensity for the same matrices. Finite counts cannot establish an exact rate as a pulse shrinks.

## Search log

~~~text
weak form canonical commutation relations on invariant dense subspace imply Weyl relations commutator unitary groups invariant domain Arai
site:arxiv.org infinitesimal Weyl commutation relations weak canonical commutation relation invariant domain unitary group
Reed Simon Theorem VIII.13 Weyl commutation relations commutator form core generators exponential invariant common domain
Frohlich commutator theorem exponentiation unbounded operators invariant Banach space Heisenberg group integrability Lie algebra representation Weyl
site:arxiv.org weak Weyl relation T H invariance densely defined strong time operator Arai weak commutator derivative
site:arxiv.org exponentiation Lie algebra representation analytic vectors integrability geometric quantum mechanics Nelson Heisenberg commutation relation
weak commutativity self adjoint pair invariant domain quadratic form weak commutator bounded operator Weyl relations proof
canonical commutation relations self adjoint operators invariant domain by unitary groups criterion Weyl relation infinitesimal CCR
site:arxiv.org integration of representations Lie algebras skew symmetric energy bounds H^{1/2} commutator Toledano Laredo Neeb
site:arxiv.org state dependent Trotter product formula group commutator limit strong energy constrained O(t^2) form domain
Arai Heisenberg operators invariant domains equations motion weak commutator Theorem 3.1 derivative pdf
"weak commutator" "Weyl relations"  invariant analytic operators integrating unitary groups
site:arxiv.org Ehrenfest theorem invariant domains derivative expectation unbounded Friesecke Schmidt commutator
site:arxiv.org weaker Weyl representations weak time operator self adjoint Weyl Arai Hiroshima invariance domain relation Weyl implies
site:arxiv.org thermal state quantitative Weyl commutation vacuum form commutator square small t state topology quantum speed limit kinetic energy moments
site:arxiv.org quantum bochner operator product expectation characteristic function mixed derivatives weak canonical commutation relations central unbounded
site:arxiv.org energy constrained unitary group speed graph norm generator E norm Becker Galke Winter commutator estimate
site:arxiv.org energy limited operators lie commutator Trotter rate quadratic form norms spectral projections state-dependent
site:arxiv.org unitary commutator group product weak commutation limit small loop area control self-adjoint domains 2026
Arai weak commutation relation Heisenberg operator integral solution self adjoint theorem assumptions weak CCR unitary domain
site:arxiv.org truncating harmonic oscillator commutator defect thermal phase loop error Wigner displacements Weyl cutoff Gibbs state closed loop
site:arxiv.org finite dimensional truncation canonical commutator harmonic oscillator top state error boundary oscillator Fock cutoff commutation relations
site:arxiv.org "Weyl" commutation "infinitesimal" dense invariant domain commutator Arai Cannonical Heisenberg time weak relations
site:arxiv.org Loschmidt echo group commutator out of time order correlator short time expansion thermal commutator variance visibility
site:arxiv.org controlled unitary variance thermal expectations interferometric visibility small parameter uncertainty normalized trace commutation Weyl operators
site:arxiv.org weak commutator to unitary group Heisenberg relation weak Weyl commutation 2026 time operators
site:arxiv.org energy-constrained commutator Trotter convergence rates unbounded operators "energy-limited" form commutator infinitesimal semigroups
site:arxiv.org community quantum gate certification thermal input faithful probe process fidelity unbounded dimension weighted
site:arxiv.org semigroup commutator weak Weyl operator relations integral interacting field operators commutator Duhamel form derivative
Arai "Heisenberg operators" invariant domains Theorem 3.5 journal DOI
site:arxiv.org Buchdahl truncated harmonic oscillator commutator relation "truncated" oscillator algebra projection top state pseudo-bosons
site:arxiv.org generalized truncated oscillator algebra finite dimension commutation relation N projector Pegg Barnett Bagarello
site:arxiv.org "thermal" interferometric visibility phase tr rho U mixed states Sjöqvist 2000
site:arxiv.org 2025 2026 self-testing canonical commutation relations quantum Gaussian certification phase loop Weyl relation boson thermal probe
site:arxiv.org Weyl relations commutator estimates under energy constraints Euler product differentiability expectation value sharp Ehrenfest
~~~
