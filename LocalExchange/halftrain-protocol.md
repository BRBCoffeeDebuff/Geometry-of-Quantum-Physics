# 69G · How many classical bits can a joint measurement of fair markers actually reveal?

31 December 2026 UTC · [Source 01fb0e8c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/01fb0e8c4a3fe0b4218299b69ddd2f198c636d30) · [Plan](../RESEARCH_PLAN.md)

## Smallest question

Use the common source of [69F](relativebits.md) with independent fair bits, two-level markers and equal probability of either energy. Optimize the ordinary mutual information I between the full string and one joint outcome (including all failure flags). Compare quantum mutual information and the number of candidate strings that can be excluded with certainty. Keep the preparation fixed, without encoding a message into a chosen subset of strings. Test the long-train limit per marker and challenge any exact finite-length extrapolation.

## Prior work and limit of the screen

* [Ballester and Wehner, Theorem 1 and Lemma 3](https://arxiv.org/pdf/quant-ph/0606244#page=4), [PRA](https://doi.org/10.1103/PhysRevA.75.022319), state the Maassen–Uffink entropy inequality and use Bell measurements in a related uncertainty problem. Two quarter-turned bases suffice for a familiar half bound. Here each outcome lives in a fixed total energy and all angles are averaged. [Decker, introductory discussion of Davies' theorem](https://arxiv.org/pdf/quant-ph/0509122#page=2), manuscript, treats symmetry reduction of accessible information. [Bartlett et al., p. 1](https://arxiv.org/pdf/quant-ph/0302111#page=1), [PRL](https://doi.org/10.1103/PhysRevLett.91.027901), can transmit asymptotically one bit per qubit using appropriately chosen inputs. A fixed random route ensemble is a different question.
* [Valyuzhenich, Theorem 1 and Theorem 2](https://arxiv.org/pdf/2303.10995#page=5), [Discrete Math.](https://doi.org/10.1016/j.disc.2023.113816), gives the sharp support size for functions with restricted hypercube spectrum and characterizes optimizers. Take equal lower and upper weights. This settles the corresponding algebraic bound on possible labels. The challenge is to implement a complete energy-invariant measurement and compare support with Shannon entropy.
* [69F survey](relativebits-protocol.md) covers relative phase, measurement without a shared frame and common dephasing. Searched related and subsequent work on phase ensembles, irreducible orbits, equal-weight vectors, pairing, entropy and optical receivers. Indexed literature only. No claim of priority.

## Precommitment

Try comparing X with its quarter-turn inside one total-energy sector, then constructing a measurement that extracts independent relative signs on disjoint pairs. Test completeness on every sector through six markers, compare fixed pairs, exact entropy and the label support bound. Look for a competing measurement especially on the one-excitation sector. Hold out four markers and n=512. Try changing the excitation probability and breaking the averaging assumption. Tolerance $10^{-9}$, seed 69007 and five standard errors.

One primary comparison on 1,800 independent groups of four markers. An instrument reports zero, one or two disjoint pairs with their relative signs. Score one only for reporting two pairs and getting both signs correct, zero otherwise. Compare the specific joint construction with a preset pair measurement reporting only unambiguous one-excitation pairs. No inference for a reader allowed arbitrary guesses or postselection. Use rounded midpoint and allow .01 absolute bias per model including missed cases. Require both directional binomial errors below .001 or discard the proposal.

## Search log

~~~text
site:arxiv.org accessible information "reference frame" "locking" phase reference frame U(1) random global phase invariant qubits n classical data locking relative information Maassen Uffink
site:arxiv.org accessible information locked reference frames absence phase reference random equatorial qubits global phase basis classical decoding without reference
site:arxiv.org "accessible information" locking "mutually unbiased bases" n/2 DiVincenzo small key entropy uncertainty repeated qubits ballester quantum locking
site:arxiv.org "accessible information" "Hamming weight" states phase flip sign ensemble random subset fixed photon number Fourier entropy hypercube
site:arxiv.org communication without shared phase reference "accessible information" collective measurements superselection finite qubits simultaneous phase encoding loss factor half
site:arxiv.org "accessible information" nonorthogonal phase letters superselection linear optics Hadamard basis relational information subspace phase ensemble encoding
site:arxiv.org "minimum entropy" qubit "fixed magnetization" X basis constant weight vector Fourier-Walsh uncertainty singlets Dicke states
site:arxiv.org "Shannon entropy" "Hamming sphere" Fourier transform hypercube uncertainty principle entropic bounds eigenfunctions minimum entropy homogeneous Boolean polynomial
site:arxiv.org "accessible information" uniform random phase ± 1 vectors hidden matching ensembles parity states single photon interference matching pairs
site:arxiv.org "entropic uncertainty" basis random phases fixed total energy magnetization spin squeezing uncertainty X Y measurements two bases accessible information superselection
site:arxiv.org "without a shared reference frame" classical capacity accessible information quantum communication multiplicity spin classical information chirality 2026
site:arxiv.org "quantum data locking" one parameter unknown rotation common phase SU(2) transmitter reference frame information locking random basis strings
site:arxiv.org "mutually unbiased" accessible information classical correlations "Bell" product states Holevo measurement uncertainty Ballester Wehner 2006 prior
site:arxiv.org symmetric informational power accessible information covariant irreducible group Davies theorem ensembles orbit design
site:arxiv.org "minimum entropy" "eigenfunctions" hypercube minimum support uncertainty entropy hypercube fixed weight eigenfunctions
site:arxiv.org "quantum reference frames" "accessible information" superselection symmetry induced phase averaging BPSK optical decoding entropic uncertainty
site:arxiv.org collective dephasing channel spin states Bell measurements pairing unknown reference parallel spins relative measurement independent recover symbols phase flip
site:arxiv.org matching partition constant weight random phases pair interference measurement Hamming sphere Bell state measurement covariant discrimination subsets
site:arxiv.org "superselection" "accessible information" relative information two measurements reference U(1) Fourier uncertainty charge sector
site:arxiv.org "hypercontractivity" "minimum entropy" Rademacher chaos entropy square Fourier Hamming sphere hypercube entropic uncertainty fixed degree polynomial
site:arxiv.org "relative phase" "accessible information" classical capacity missing phase reference energy measurement uncertainty relation coherent optical communication multiple modes 2025 2026
site:arxiv.org "quantum communication" "shared phase reference" "accessible information" "mutually unbiased" classical signals relative information reference frames 2026
"minimum support" "eigenfunctions" hypercube Hamming graph fixed weight Valyuzhenich theorem q=2 functions
"minimum support" "eigenfunctions" binary hypercube Hamming graph eigenspace 2^i Krotov Potapov optimal functions theorem
site:arxiv.org "minimum support" Hamming graph Qn eigenfunctions hypercube eigenvalues optimal Hamming graph trade 2026
site:arxiv.org homogeneous Boolean polynomials Fourier entropy lower support degree hypercube minimum weight Schwartz Zippel hypercube function
Hamming graph eigenfunctions minimum cardinality supports eigenspaces Hamming graphs Vorobev Valyuzhenich Potapov binary H(n,2) Theorem
"degree" nonzero "multilinear" polynomial hypercube an observation on the permanent Alon Furedi support degree 2^(n-d) Boolean Schwartz Zippel
"Symmetric measurements attaining the accessible information" Decker journal Davies theorem
"Optimal functions with spectral constraints in hypercubes" arxiv theorem 2 3 pdf 2^
"minimum supports of eigenfunctions of Hamming graphs" "2" hypercube eigenfunction binary theorem 2^{n-i}
~~~
