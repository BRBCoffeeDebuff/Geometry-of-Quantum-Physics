# 26R · Does a fair mixture fix a whole detector history?

28 December 2026 UTC · Source [70129a2](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/70129a281476d918768544ae50aded86c38a9fdb) · [Earlier scalar probability test](../TemporalPaths/weights.md) · [Why a record law matters](watch.md)

**Question to screen.** Prepare one pure two-path state. Keep the complete monitor history and a final path label. Assume that a private fair coin choosing one of two inputs gives the same output distribution for pairs with the same midpoint on the Bloch sphere. The final label rarely disagrees on definite inputs. Without assuming phase-insensitive response, linearity of the probabilities, or a conditional state rule, can we bound the distance from the ordinary mixture of the two definite-path history laws? Which assumption has already brought probability into the problem?

## Prior work

* **Exact match for the simpler idea.** [Robert R. MacGregor, *On Euclid, a fair coin, and the five solids*, 21 December 2026, Postulates 2.3–2.4, Lemma 2.5 and Theorem 2.6, pp. 3–4](https://hexagonmath.org/pdf/2612.05400v1#page=3) gives exactly the axial, sharp binary calculation using fair choices of endpoints, horizontal chords and repeated bisection. Drop that as a candidate advance. This is a public AI proof note. Its title page identifies machine authorship of the text and mathematics and reports Lean formalizations. I checked the argument in the text. I have not verified those files or found a refereed version. The numeric identifier belongs to **Hexagon**, with an unrelated article at that number on arXiv. The extension to phase-blind history probabilities with arbitrary endpoint values is elementary as well.
* [Caves, Fuchs, Manne and Renes, Foundations of Physics, Theorem 1 and the trine calculation on p. 7](https://arxiv.org/pdf/quant-ph/0306179) and [Wright and Weigert, J. Phys. A, Theorem 3, Eq. 21](https://arxiv.org/pdf/1808.08091) treat probability assignments to measurement effects under normalization and shared-effect assumptions. The latter include mixtures of projective measurements. Our comparisons are between preparations with the detector fixed. [Spekkens, PRA 71, 052108 (2005), §II](https://arxiv.org/pdf/quant-ph/0406166) distinguishes operational equivalence from a constraint on hidden representations. The proposed assumption is directly about observed laws. It never infers identical underlying physical states from matching calibration averages.
* [Pellonpää, Theorem 1](https://arxiv.org/pdf/1308.3154) gives postprocessing of rank-one measurements and [Kiukas, McNulty and Pellonpää, Prop. 1, Eq. 1](https://arxiv.org/pdf/2011.07239) bound compatible measurement coherence by Hellinger affinity. See [the full comparison in 26N](choice-protocol.md#precedents-and-limits). With quantum effects given, the exact path-label consequence and square-root sensitivity to leakage are prior. Here we test whether elementary fair choices **on sphere points** suffice to control all history events, with finite errors, before taking an effect representation as input.
* [Bauer, Benoist and Bernard, Eq. 23](https://arxiv.org/pdf/1206.6045) supply the established posterior process under repeated nondemolition interactions. Our target is the law to which the Bayesian calculation applies. Agreement with that mixture cannot derive the apparatus response on its two definite inputs or explain the existence of definite events.

Screened antecedents, later work and adjacent approaches under no-signalling, functional equations, steering, frame functions, approximate compatibility and operational equivalence. Some secondary results accessible only in excerpts or abstracts. I did not identify this precise finite stability test in the sources checked. No priority inference.

## Predeclared comparison

1. Use pure sphere coordinates with poles A and B. Require midpoint equality in total variation to accuracy $\delta$ for **joint** histories and final labels. Keep every trial. Let $\eta$ bound average wrong-label probability on the two poles. Start with the known phase-blind recursion. Drop axial symmetry, keep positivity and vary both the polar and one transverse axis. Seek a bound independent of the number of record symbols and of the decision time. Compare to a direct assumption of affine density-matrix statistics. Track exactly where the fair coin, ensemble hypothesis and definite record enter.
2. Remove the final label, the equality for complete records and access to all preparations separately. Check ordinary tilted measurements with pole error and a deliberately nonlinear clipped assignment with perfect pole readout. Try to attain square-root error in $\eta$ and $\delta$ at the equator. Hide a signal in agreement of two individually fair bits. A single marginal that differs between the models defeats that control. Treat a tilted measurement as ordinary quantum mechanics. Keep a clipped toy law separate.
3. Generate the actual chord pairs needed to check one input, independent of any claimed recursion. Construct quantum measurement amplitudes independently and compare probabilities. Check unit lengths, midpoints, normalization and exact identities to $10^{-10}$. Scan $\eta,\delta$ separately from $10^{-6}$ through $10^{-2}$ with the primary value $0.0025$. Use $p=1/2$ on the positive transverse axis as primary. Hold out $p=0.17,0.7,0.99$ at nontrivial phases. Refine recursion depth and compare with 4,096 independent random chord pairs, seed 261800. A random grid is not a proof of uniform tolerance.
4. Compare the two-bit agreement rate at the primary input with the mean for definite paths under perfect calibration. Simulate the clipped control on 100,000 independent launches for each of the three preparations. Use one simultaneous 99% Hoeffding band for the three means with assumed per-rate bias 0.002, seed 261801. Report a sufficient sample size for a 0.05 excess. This tests the ideal conjunction. Also report what a real nonzero leakage or calibration error can mimic. Do not infer a physical departure, or use remote steering as an unproved way of making a fair ensemble.

## Queries

28 December 2026 UTC. Web except scholarly m1951–53, m1969–71, m1988–90 and m2001–03. Empty results included.

~~~text
m1937  site:arxiv.org trine qubit Gleason frame functions spherical harmonic derivation Born rule Caves Fuchs Renes POVM restricted
m1938  site:arxiv.org qubit trine rotation fixed measurement derivation Born rule frame function restricted qubit anti antipodal equal mixtures Gleason harmonic
m1939  site:arxiv.org no-signaling Born rule binary qubit ensemble decomposition affinity preparation noncontextuality spherical design trine probability nonlinear quantum state measurements outcomes
m1940  site:arxiv.org entanglement no signaling derivation Born rule qubit Gleason preparation ensemble reliance no use Born probabilities remote preparation circularity HJW
m1941  site:arxiv.org qubit "Born rule" "steering" remote preparations ensemble average probability no-signalling noncontextuality entanglement Gleason Gisin Zurek
m1942  site:arxiv.org "Born rule" "ensemble" basis independence mixed state ambiguity noncontextual preparations qubit mixture convexity derivation thought experiments
m1943  site:arxiv.org geometric proof Born rule no signalling qubit three states equal trine preparations randomized states fixed POVM measurement qubit statistics Caves
m1944  site:arxiv.org "Born rule" continuous monitoring probability distribution record measurement path stochastic transformations no-signalling quantum trajectories martingale
m1945  site:arxiv.org state preparation equivalence projective 2 designs ensemble noncontextuality probability assignment symmetric mixtures approximate Gleason theorem qubits
m1946  site:arxiv.org robust "Gleason" theorem stability qubit frame functions approximate probability Born rule robustness trine POVMs approximate frame functions finite measurements
m1947  site:arxiv.org "frame functions" approximate Gleason stability L2 norm spherical harmonics continuous generalized states trine
m1948  site:arxiv.org Gleason theorem fixed-angle orbit qubit spherical harmonic irreducible trine qubit antipodes exact restricted POVM
m1949  site:arxiv.org "Born rule" "operational equivalence" quantum probabilities convex state preparation arbitrary measurements correct probabilities finite precision
m1950  site:arxiv.org "Born rule" histories probabilities quantum trajectories norm weighting measurement records continuous monitoring consistency subsequent use Markov probabilities
m1951  quantum foundations state probability rule preparation independence equal trine qubit Gleason harmonic fixed singular value robust L2
m1952  Gleason trine fixed POVM stability qubit frame functions perturbation approximate probabilities
m1953  quantum no signalling Born rule monitoring trajectory records Gisin preparation noncontextuality continual measurement path ensemble
m1954  "Born rule" "midpoint" "Bloch sphere" derivation equal weights ensemble qubit no signalling affine probabilities
m1955  "Born rule" "chord" "Bloch sphere" equal mixture midpoint ensembles proof probabilities qubit affine
m1956  "Born rule" "equal mixtures" qubit noncontextuality two pure states no-signaling simple derivation binary mixtures geometry
m1957  site:arxiv.org "Born rule" "equal probabilities" "Bloch sphere" mixture no signalling proof midpoint qubit functional equation affinity mixed states dyadic
m1958  site:arxiv.org linearity quantum operations equal weight ensembles equal mixtures two pure states midpoint chord affine solution Gleason pure states qubit
m1959  site:arxiv.org Bloch sphere "midpoint" "preparation" ensemble equivalence convex-linear mixtures pure states noncontextual qubits "Born"
m1960  site:arxiv.org "equal-weight" "Born rule" qubit no-signaling bipartite ensembles derivation density operator convexity
m1961  site:arxiv.org no-signaling quantum probabilities "functional equation" binary Born probability doubling sphere normalization f(2x) Gleason
m1962  "qubit" "Born rule" "chords" midpoint chord mixture two ensembles probabilities plane operational noncontextuality
m1963  "Born rule" "halving" quantum probability functional equation dyadic expansion equal probability doubling noncontextuality qubit
m1964  site:arxiv.org derivation probability Born rule "dyadic" binary quantum probabilities "additivity" functional equation doubling amplitudes
m1965  site:arxiv.org derivation Born rule no-signalling relative phases beam splitters remote ancilla equal probability outcomes no signalling steering mixtures
m1966  site:arxiv.org probability Born rule qubit rotations fixed polar amplitude equal outcome coin postprocessing maximal mixed state Nenashev
m1967  site:arxiv.org Gleason derivation Born rule "preparation noncontextuality" equal probabilistic mixtures density matrix operational equivalence no-signalling two qubit
m1968  "preparation" "chords" qubit operational equivalence "noncontextuality" two decompositions center sphere midpoint
m1969  "Born rule" ensemble independence "midpoint" quantum measures equal weights decomposition proof functional equation
m1970  quantum qubit no-signaling Born rule balanced mixture of two states linear probability Bloch vector frame function approximate robust operational preparation
m1971  derive Born probability qubit binary fraction dyadic repeated doubling equal weights ensemble decomposition remote preparation steering rotational invariance
m1972  "On Euclid, a fair coin, and the five solids" MacGregor fair chords axially symmetric qubit
m1973  "fair chords" "Born rule" approximate midpoint stability qubit probabilities error robustness operational equivalence midpoint
m1974  "On Euclid, a fair coin" probability trine approximate Gleason stability midpoint qubit preparations convexity
m1975  "Hyers" "Jensen" stability "unit sphere" midpoint sphere pairs affine functions Hilbert space spherical restricted Jensen functional equations on spheres
m1976  "restricted" Jensen "unit sphere" stability orthogonal chord bounded function Banach approximate affine extension
m1977  site:arxiv.org Gleason stability approximate functions sphere equating midpoints affine functions restricted parallelograms unit vectors Ulam error
m1978  "chord" "affine" functions sphere midpoint sum equal affine on sphere finite dimensions ball extension unit sphere continuous
m1979  "probability" "Born rule" fair coin equal ensemble Bloch sphere robust affine sum probabilities qubit Baez Bokor Boyle
m1980  site:arxiv.org "frame functions" approximate Gleason qubit robust bound noisy approximate probabilistic binary randomization deviation probability rule measure POVM qubit
m1981  site:arxiv.org operational equivalences robust noncontextuality approximate quantum measurement qubit preparations convex geometry ideal calibration distances Spekkens
m1982  site:arxiv.org approximate nondemolition qubit instrument classical postprocessing sharp observable joint measurability error Hellinger continuity previous records distinguishability unsharp measurement
m1983  site:arxiv.org "quantum non-demolition" trajectories detect measurement disturbance probability law full trajectories occupancy qubit instrument repeatability verification distinguish coherence calibration
m1984  site:arxiv.org sequential measurement repeatability probability history "Born rule" instrument disturbance hidden nonlinear response operational preparations no signalling mixed ensemble equivalence
m1985  site:arxiv.org "quantum instrument" "nondemolition" result classical postprocessing compatible rank one measurements approximate projective POVM noise square root information leakage
m1986  site:arxiv.org unsharp compatible measurements sharp observable approximate disturbance bounds qubit Hellinger joint measurability off diagonal populations instrument
m1987  site:arxiv.org qubit POVM preparation equivalence stability Born equal mixtures unknown detector tomography uncalibrated hidden histories no signaling absolute continuity
m1988  qubit operational probability rules fair chord mixed state midpoint equality sphere stability approximate affine Hyers Ulam midpoint
m1989  approximate Gleason robust state assignment qubit spherical frame probability equal mixtures preparation noncontextual joint measurable
m1990  quantum non-demolition approximate Born rule record probabilities bounded disturbance classical statistics repeatability correlated histories
m1991  "qubit" "two decompositions" equal weight Bloch ball Gleason probability measurement law preparation contextuality binary coin chord
m1992  site:arxiv.org Gleason qubit "sphere" mixtures chords linearity preparation noncontextuality Baez Bokor Boyle derivation fair coin theorem
m1993  site:arxiv.org Gleason "two equal" Bloch sphere proof midpoint function affinity on surface noncontextuality operational derivation convexity
m1994  "unit sphere" "midpoint" "functions" constant sums pairs of points affine function restricted Jensen equality sphere chords
m1995  site:arxiv.org stability orthogonally additive functions on spheres Hyers Ulam functional equations quadratic restricted sphere bounded
m1996  site:arxiv.org approximate consistency Born rule noncontextuality robust principles finite precision approximate linearity qubit probability rule preparations
m1997  site:arxiv.org "Born rule" finite precision noncontextuality stability noisy preparations operational equivalences convexity qubit no signaling quantitative probabilities
m1998  site:arxiv.org approximate steering born rule channel probability law total variation errors equality ensemble independence linearity deviations no signalling bounds
m1999  site:arxiv.org joint measurability approximate "POVM" compatible with a sharp observable post-processing off-diagonal square root norm spectral label robust
m2000  site:arxiv.org unsharp measurement disturbance qubit compatible observable offdiagonal fidelity Hellinger conditional distributions state discrimination angular relationship upper bound
m2001  approximate preparation equivalence probability measure qubit equal superposition no signalling diameter bound Gleason robust stability self testing
m2002  chords sphere affine Jensen equation pairs equal midpoints exact approximate bounded functions dyadic extension Bloch
m2003  approximate operational equivalence mixed states probability measurements quantum non demolishing dephasing joint histories total variation
~~~
