# 88W · Can geometry force one analog deposit while leaving its size entirely free?

2 January 2027 UTC · [Source 03d7a7ce](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/03d7a7ceb31a2d01294af5e147dee9bb90611698) · [Plan](../RESEARCH_PLAN.md)

## Comparison

Retain the two remote frames of [88T](threerays.md), the interpretation of tagged rays and no signalling. Allow three simultaneous nonnegative analog deposits in Bob's chosen orthonormal output frame and blanks. For each fixed output port consider only joint probabilities of a strictly positive deposit and a given remote tag. Assume dependence on that ray's squared projection alone, independent of how the other outputs are completed, and a zero probability at zero projection. Do not assume certainty at full projection, a common amount, tag frequencies, additivity of click responses or a single occupied output. Test if imposing a fixed **untagged probability of any deposit** suffices for exclusive transfer. Investigate stronger conclusions when every nonzero amount interval has the symmetry. Compare with a balanced pair and standard one-excitation absorption, and with continuous classical sharing.

## Screen

* [Cavendish, preprint, Theorem 1 and assumptions EQC, IP, SMQC](https://arxiv.org/pdf/2610.22823#page=4) gives a far more general POVM representation with textbook spin and composition inputs. [Torres Alegre, preprint, Theorem 1](https://arxiv.org/pdf/2602.09056#page=9) uses normal steering and countable affinity. [Simon, Bužek and Gisin, Eqs. (3)–(4)](https://arxiv.org/pdf/quant-ph/0102125#page=3), [PRL](https://doi.org/10.1103/PhysRevLett.87.170405), use equality across mixtures. Under ordinary POVM assumptions an effect dark on a plane has support along its normal. Neither this observation nor the general principle of affine mixture probabilities is new. We ask how little of the response must be trusted to rule out sharing with only two distant choices.
* [Grangier, Roger and Aspect, Eq. (7)](https://www.cpt.univ-mrs.fr/~verga/pdfs/Grangier-1986.pdf#page=3), [EPL](https://doi.org/10.1209/0295-5075/1/4/004), test classical photocount coincidences. [Guerreiro et al., Fig. 2](https://arxiv.org/pdf/1204.1712#page=2), [Phys. Lett. A](https://doi.org/10.1016/j.physleta.2012.05.019), test spacelike antibunching. [Varró, abstract](https://arxiv.org/pdf/0707.1305#page=1), [Fortschr. Phys.](https://doi.org/10.1002/prop.200710396), takes strict anticorrelation for an elementary event. [Fuwa et al.](https://doi.org/10.1038/ncomms7665) test single-particle steering by homodyne measurement. Keep count anticorrelation, analog splitting and energy conservation distinct.
* Compare [74N](gaincurve.md), on the full joint law in one specific binary model, and [88V](unusedpair.md) on the symmetry cost. Searches followed detector anticorrelation through space-like tests, remote ensemble arguments through recent measurement theorems, and single-photon steering. Publicly retrievable material only. No priority claim.

## Tests before computing

Check the zero case, unit efficiency, unequal efficiencies, arbitrary amount distributions, missing total-rate assumption and dependence on other output coordinates. Insist on complete local no-signalling for any counterexample to exclusivity, including the blank and joint deposits. Derive an observable diagnostic for the missing premise. Compare direct matrix propagation with a separate model of absorption, and optimize an adversarial joint distribution by linear programming with and without a total-rate constraint. Require analytic agreements within $10^{-9}$ on aligned, flat and held-out complex settings. Distinguish a positive mathematical amount from a finite threshold or a registered count. Record if any variant works only by adding information about the size.

## Search log

~~~text
"Born rule" no signalling derive "all or nothing" discrete detector outcomes continuous energy splitting no signalling indivisibility
single photon indivisibility "no signaling" beam splitter theorem continuous energy transfer single click nonlocal detector partition
site:arxiv.org deriving quantization of energy beam splitter one photon discrete outcomes from no signalling no splitting steering energy distribution
site:arxiv.org quantization field energy conservation single photon anticorrelation classical wave splitting click local energy no-signaling measurement
site:arxiv.org no signaling steering probability measures frame functions generalized Gleason theorem continuous outcomes effects Born probabilities detector
site:arxiv.org no signalling "Born rule" steering derive probabilities identical ensembles entanglement Alice Bob dimension three
site:arxiv.org no signaling entangled distant preparation two bases joint detection statistics photon energy splitting collapse quantization indivisible
Grangier Aspect single photons no splitting energy measurement conservation at detection Guerreiro nonlocality arxiv followup
site:arxiv.org no-signaling local quantum measurements classical records affine Born rule universal properties of quantum measurements Kent Simon Bužek Gisin
site:arxiv.org statistical complete positivity no signaling theorem measurement detector spectral observable energy Santos unentangled assumptions derive discrete results affineness
no signalling simultaneous clicks single photons at detectors spacelike Guerreiro single photon DOI anticorrelation energy conservation principle one photon one count
Grangier Roger Aspect 1986 photon anticorrelation equation 1 classical alpha DOI
site:arxiv.org quantum mechanics no-signalling no-signaling singles conditional ensembles derive Born rule no probabilities Han Hsu Nenashev Fiorentino
site:arxiv.org "Born rule" "no-signaling" measurement statistics probability nonlocality Han single system Nenashev
site:arxiv.org "Causal Rigidity" Born rule Nenashev no signalling finite dimensional affine probabilities steering
site:arxiv.org derivation probabilities "no-signaling" spin measurements Nenashev state ensembles deriving quantum postulates steering mixture
site:arxiv.org detectors conditional ensembles no signaling derivation quantum probability arbitrary outcomes Born 2026 generalized measurement
non signalling EPR "energy conservation" individual processes principle indivisibility continuous matter splitting single outcomes remote ensembles
site:arxiv.org single photon steering splitting beamsplitter energy measurements click collapse nonlocal homodyne measurement single photon experiment Fuwa
site:arxiv.org single photon "no signalling" energy detection entire wavepacket click anti-coincidence models attenuated light classical wave experiment
~~~
