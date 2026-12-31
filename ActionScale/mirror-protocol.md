# 33C · Before identifying a mechanical transition from a spectral ratio

28 December 2026 UTC · [Source f4cd15d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f4cd15dce7292af7811357aebb380a00a3dfba01) · [Previous order test](order.md)

**Claim at risk.** A single angular line, with emission divided by absorption equal to $\exp(-\beta d)$ at every positive inverse temperature, has the same mechanical gap $d$ on each active transition. Compare the entire two rate curves, not just their ratio. Keep common Gibbs populations, the same observable and reciprocal strengths at each temperature. Permit degeneracies of the angular label. The physical energy and the clock generator are separately specified as in 33B. Standard quantum dynamics with the mechanical Hamiltonian generating the isolated clock already imposes a single Bohr gap. Test the inverse inference when that identification is withheld.

## Screen

* [Kennard–Stepanov measurement, Phys. Rev. Lett. 113, 063002 (2014)](https://doi.org/10.1103/PhysRevLett.113.063002), [Eqs. (2)–(4)](https://arxiv.org/pdf/1401.0731), relates thermally averaged optical spectra. Energy matching $\hbar\omega_0+E'=\hbar\omega+E$ is used **before** Eq. (3). Here the question is whether observed aggregate rates imply a per-event match. [Lu and Shi, preprint, opening and kernel example](https://arxiv.org/pdf/2604.27926), discuss thermal-looking emission without probe thermalization. Their scattering problem does not impose both forward and reverse curves of the same finite Gibbs system.
* [Theorem II.1, item 3](https://arxiv.org/pdf/1810.00906) gives the modular eigenoperator condition for generators satisfying GNS detailed balance, a stronger algebraic hypothesis than one observed ratio. The condition is already known. Check what single additional measurement would enforce it on a selected line.
* The exponential average and mean test has the structure of [Jarzynski, Phys. Rev. Lett. 78, 2690 (1997), Eq. (2a)](https://arxiv.org/pdf/cond-mat/9610209) and [Kawai et al., Phys. Rev. Lett. 98, 080602 (2007), Eq. (2)](https://arxiv.org/pdf/cond-mat/0701397). Those results concern a work protocol. Use the elementary change of measure for reciprocal transitions here. Compare [29G](../LoopPhase/thermal-proof.md), which needed a trusted empty label.
* [Maldacena, JHEP 04 (2003) 021](https://doi.org/10.1088/1126-6708/2003/04/021), [Eqs. (2.3)–(2.4)](https://arxiv.org/pdf/hep-th/0106112), and [Cottrell et al., Eqs. (2.1)–(2.5)](https://arxiv.org/pdf/1811.11528), already give the two-copy thermal state and its paired operator identity. Evaluate interference between application of one transition on the left and its transpose on the right using only a **scalar** balancing coefficient. Compare its zero with a mechanical mean transfer measurement. No gravitational dual assumed.
* Indexed literature and selected preprint extracts. Followed the spectral and thermal-double lines into later work. The underlying identities are known. No claim that any counterexample, null test or combination here is original.

## Frozen comparison and failure criteria

Use a four-state device, two low labels at energies 0 and .5, two high labels at 1 and 1.5, in the same mechanical unit. Set the nonzero angular gap to 1 in frequency units and proposed mechanical step $d=1$. Test the two possible reciprocal bijections and coherent rotations. Evaluate inverse temperatures .2, 1, $\log 4$, 4 and held-out 2.7. Include a split upper level displaced by .07, a nondiagonal complex mapping and a relative phase error. If two different energy-transfer laws have identical forward and reverse rates analytically at every temperature, abandon the ratio as a proof. If a wrong-gap transition survives an exact balanced interference null or an exact mean check under the specified hypotheses, abandon that remedy.

Compare direct matrices on two copies with independent enumeration of transitions, agreement to $10^{-11}$. Preserve failure ports. No fits. One primary experiment at $\beta=\log 4$ uses coherent control of the two contractions with normalized incoming path amplitudes proportional to $(e^{-\beta d/2},-1)$ and a balanced output. Measure unconditioned dark successes among 65,536 trials. Reject the fixed-gap model above .004 per trial if total absolute bias is bounded by .001. Use exact binomial tails. Seed 3303001. Include mismatched phases and lost coherence as false positives. Discuss how gates could supply the missing energy, and the independent calibrations needed for the cheaper energy measurement. All alternatives are identifiability controls.

## Search ledger

~~~text
n7066  absorption emission ratio transition energy unresolved overlapping transitions Kennard Stepanov relation detailed balance different gaps hidden KMS inference thermometry spectrum
n7067  single correlation function KMS detailed balance does not imply thermal state gap frequency thermometer modular eigenoperator energy difference converse Markov rates
n7068  coarse grained detailed balance hidden entropy production multiple transition channels lumpability spectroscopy thermodynamic uncertainty unresolved gaps detailed fluctuation relation
n7069  Wigner Yanase skew information equality Cauchy Schwarz thermofield double two sided correlator energy eigenoperator modular detailed balance saturation absorption emission affinity
n7070  thermal spectral function positive negative frequency ratio non thermal steady states effective temperature indistinguishable multilevel quantum detectors detailed balance frequency
n7071  quantum detailed balance modular eigenoperators energy Bohr frequency Lindblad weak symmetry converse KMS GNS eigenvalue theorem
n7072  thermofield double imaginary midpoint correlator Cauchy Schwarz saturation transition frequency geometric mean dynamic structure factor spectral intensity thermal Bose detailed balance
n7073  site:arxiv.org Kennard Stepanov equation spectroscopic validity emission absorption degeneracy ratio partition function detailed balance optical absorption
n7074  site:arxiv.org thermofield double two sided correlator relation thermal trace beta/2 Wightman function operators matrix elements
n7075  site:arxiv.org modular operator eigenoperator Bohr frequencies Carlen Maas detailed balance theorem GNS relation energy
n7076  site:arxiv.org entropy production hidden transitions coarse graining loss KL divergence equality log sum detailed balance coarse partial entropy channel
n7077  site:arxiv.org detailed balance KMS condition all operators single observable detailed balance temperature Unruh DeWitt detector KMS converse
n7078  site:arxiv.org Jarzynski equality distribution work mean difference vanishes Jensen tilted measure exponential detailed balance work fluctuations
n7079  "Kennard-Stepanov relation connecting absorption and emission spectra" DOI PRL Schmitt atomic gas
n7080  "Gradient flow structure and exponential decay" 1810.00906 DOI Rényi divergence
n7081  "Eternal black holes in Anti-de-Sitter" two correlation functions thermofield double DOI
n7082  "Jarzynski" fluctuation relation Kullback relative entropy work dissipation Kawai Parrondo Equation relative entropy physical review Jaynes
n7083  "Detailed balance" single observable KMS relation transition ratio thermal density unresolved spectral gaps pseudo-thermal spectra equilibrium 2026 emission absorption no detailed balance
n7084  site:arxiv.org thermofield double parent Hamiltonian Cottrell operator relation annihilating state mirror operator energy commutator left right symmetry
n7085  site:arxiv.org thermofield double mirror operators e beta omega factor detailed balance frequency modular relation annihilation state two-sided quantum black hole reconstruction
n7086  site:arxiv.org relative entropy dissipation Kawai Parrondo den Broeck equality work KL divergence irreversible process
n7087  Gradient flow structure exponential decay sandwiched primitive lindblad Cao Lu Lu DOI GNS detailed balance
~~~
