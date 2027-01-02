# 73B · What does a one-way transfer reveal about the size and shape of a receiver?

1 January 2027 UTC · [Source 0ae90f0c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0ae90f0cc09b916108faa25547d13ed972b5b700) · [Plan](../RESEARCH_PLAN.md)

## Small claim

Keep the thermal receiver and two-level probe of [73A](unknownreceiver.md) but use only the excited input and U. Accept exactly the de-excitations for which the pair energy changes by at most h in thermal units, with $0\le h<s=\beta\Delta$. Allow arbitrary unitaries and energies. Can the measured failure constrain the receiver dimension, length of an approximate energy ladder and geometric thermal weights? Does a small forward failure control the real reversed count law?

## Prior results and limit of the search

* [Scharlau and Müller, Lemma 8 and Theorem 9](https://arxiv.org/pdf/1605.06092#page=8), [Quantum](https://doi.org/10.22331/q-2018-02-22-54), give an exact energy-preserving qubit cooling bound using the highest bath weight and free energy. [Vom Ende, Theorem 10 and the following dimension discussion](https://arxiv.org/pdf/2207.11189#page=17), [JMP](https://doi.org/10.1063/5.0117534), shows large dimensions can be required even for a qubit. [Finite complexity, Theorem 1](https://arxiv.org/pdf/2505.10054#page=3), [PRA](https://doi.org/10.1103/r3jn-1z54), instead restricts successive small ancillas. [Closed repeated use, Theorem 3.1](https://arxiv.org/abs/2609.18267), preprint, concerns channel simulation. Compare the project's [finite shell count](shells.md). Finite capacity and the obstruction at the top are established.
* [Doubly substochastic matrices, Theorem 3.4](https://arxiv.org/pdf/1801.01232), arXiv version, refines the standard convex decomposition into partial permutations. [Glover, maximum matching in a convex bipartite graph](https://doi.org/10.1002/nav.3800140304), published, [algorithm](https://leeds-faculty.colorado.edu/glover/fred%20pubs/7%20-%20Max%20Match%20Conv%20BiPart%20Graph.pdf#page=2), covers the greedy interval structure. Use these as standard tools. Ask for the sharp failure for a specified tolerance and number of receiver states, without imposing an energy-conserving unitary on the failures or fixing the energy range.
* [73A's screen](unknownreceiver-protocol.md) covers thermal swaps. Compare [Murashita et al. on absolute irreversibility](https://doi.org/10.1103/PhysRevE.90.042110), [preprint](https://arxiv.org/abs/1401.4494), and [72Z's rare transitions](onealarm.md). Check the difference between small forward mass and large reverse mass without assuming actual singular measures at finite size. Excerpts and abstracts only for some sources. No priority claim.

## Registered tests

For $s=\log4$, inspect lengths 2 through 20 with ideal tolerances 0, .025 and .2. Seek the optimal placement of energies, compare an exact ladder, one with spacing at the tolerance edge, degeneracies and irregular spectra. Compare a greedy assignment, generic weighted assignment, independent linear programming and exhaustive assignments at small dimension. Compare any sharp bound with arbitrary unitaries and require satisfaction to $10^{-9}$. Use 80 random spectra per tolerance at dimensions 2 through 12 (cycle dimensions), seed 73002, plus adversarial cases. Check any geometric weight bound separately from a claim on the actual operations.

For a laboratory example use cutoff .02 with .005 additive bounded error except for probability .00002. Require 100,000 quiet trials to exclude paths of length at most six at .999 confidence or record the shortfall. Here length counts states. Compute the largest excluded length. Compare two 12-level devices, full upward transfer stopping at the top versus a driven wrap to the bottom. Measure only the forward binary flag in the main test, then challenge any reverse prediction at the first extraction using new ground probes. Compare the noiseless probabilities for **all** forward outcomes too. Retain unfinished runs, including nontermination. Use midpoint on the first reverse success with .001 aggregate classification bias, target Chebyshev risks under .001 at 5,000 and 100,000 launches. Independent sample check at five standard errors plus .0001. Report the simplest stochastic competitor.

## Search log

~~~text
finite bath dimension lower bound thermal operation cooling qubit optimal spectrum fixed dimension Birkhoff matrix path ladder gap third law Scharlau Müller
site:arxiv.org bath dimension bound optimal spectrum "thermal operations" beta swap truncated ladder finite bath cooling maximal transition dimension
site:arxiv.org qubit reset finite bath dimension approximate energy preserving lower bound work fluctuations cooling pure state Landauer ground success ladder bath
finite system bath cooling resource theory one shot dimension necessary spectrum unknown bath inverse thermal operations third law maximal cooling qubit spectrum permutation
site:arxiv.org "approximate thermal operations" energy conservation violations allows work invested bath levels qubit cooling
site:arxiv.org "finite baths" "Birkhoff" thermodynamics harmonic ladder qubit maximal purity permutations work fluctuation switch
site:arxiv.org "bath dimension" thermal operations channels qubit finite heat bath absolute zero minimum possible error 2025 2026
site:arxiv.org "thermal operations" "heat bath" dimension exponential energy cutoff bath upper lower bound 2026 quantum channels cost
site:arxiv.org "bath dimension and initial entropy" repeatedly resetting quantum system catalytic channels work capacity bath dimension inverse transfer trajectory
site:arxiv.org thermal operations perfect cooling finite dimensional heat bath non-equilibrium arbitrary bath spectrum tối "Harmonic" bound "qubit" density of states 2026
"thermal operations" "bath dimension" optimal resource approximate qubit thermal operation finite complexity infinite bath degeneracy unbounded Scharlau theorem improved 2025 2026
site:arxiv.org "minimal" temperature qubit quantum cooling machines spectrum optimization finite dimension bath gap partner thermal operations third law refrigerator max energy
site:arxiv.org approximate energy preserving quantum channels approximate thermal operation work fluctuations energy window coarse graining epsilon quantum thermodynamics energy conserving units
"bipartite matching" "thermal operations" energy shells cooling qubit bath work thermalization Hamming noninteracting
"thermal operations" sub-stochastic Birkhoff matching finite ladder heat bath Hamiltonian spectra all Hamiltonians
"thermal operations" catalyst battery "cyclic shift" work fluctuation corrected ladder reversible heat bath edge wrap population cooling inconsistency reverse
"subdoubly stochastic" countably infinite matrix Birkhoff theorem weak convergence bipartite matching convex hull partial permutation
site:arxiv.org large deviations forward backward fluctuation theorems rare trajectories absolute irreversibility Crooks Jarzynski work violation Bennett
doubly substochastic matrix partial permutation Birkhoff Mirsky Theorem convex hull extreme points subpermutation matrices doi
"Substochastic" partial permutation matrices decomposition number Theorem Mirsky Brualdi subpermutation Birkhoff extension
site:arxiv.org "doubly substochastic" subpermutation Birkhoff Mirsky decomposition theorem
site:arxiv.org "thermal operations" "ladder" "maximal" third law truncated bath energy gap qubit dimension Scharlau max cooling probability finite bath 2026 universal
site:arxiv.org "thermal operations" "finite bath" operational equilibrium thermal processes detailed balance beta-swap "closure" infinite temperature qubit approximate reservoirs
"thermal operations" "Birkhoff" "permutation" degeneracy reservoir matching Gibbs transfer energy basis doubly stochastic extreme
site:arxiv.org finite heat baths optimal energy levels machine optimal qubit cooling thermal reservoir heat dissipation optimal machine dimension bounds 2025
site:arxiv.org "battery" "cyclic shifts" catalyst work extracting energy ladder boundary correlations thermal state entropy probability
site:arxiv.org "energy" "absolute irreversibility" divergent free energy reverse probability singular rare trajectory fluctuation theorem 2014
bipartite matching convex graphs greedy earliest largest weight source intervals ordered unit intervals maximum weighted matching Glover Theorem greedy
site:arxiv.org "convex bipartite" maximum matching greedy left endpoints Glover intervals weighted
quantum thermodynamics "cooling" counting dimensions finite reservoir optimal ground state transition "qubit" non uniform spacing third law product bath thermal operations 2026 arxiv
site:arxiv.org finite heat bath "thermal operations" smallest bath dimension closure of thermal operations quantum channel generalized baths time translations work storage
site:arxiv.org "beta swaps" "qubits" maximal cooling finite bath dimension lower bound qubit optimal spectrum energy-conserving 2026
site:arxiv.org weighted bipartite matching "quantum thermodynamics" cooling ergotropy constrained work finite spectrum optimal permutations
~~~
