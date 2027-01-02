# 86A · Do complete energy and phase histories identify which connection fed a detector?

2 January 2027 UTC · [Source 599c2294](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/599c2294ec69c349deea0045a33a972fb1352ec4) · [Plan](../RESEARCH_PLAN.md)

## Question and screen

Use three resonant modes for an incident wave, a charged local store and a receiving pad. Calibrate their common frequency and the action scale independently. First distinguish net depletion from traffic on the link into the pad. Test whether time-resolved complex amplitudes of all three modes and the instantaneous spectrum of the coupling determine the latter for a fixed preparation. Try a direct transfer and a transfer through a continuously replenished store. Compare an intervention that changes the phase on the store.

* [31A](../Retention/pad.md) already hides a battery by not resolving all outputs. [27U](../WaveHistory/hologram.md) has unequal source debits behind the same hologram. [74V](ringcurrent.md) and [84T](powered.md) cover stationary circulation and a powered receiver. Here the full unperturbed wave and every bare energy are accessible, on fresh copies at each time. Unknown couplings and repeated runs on just one input are central restrictions.
* [Chen & Muga, Protocol 1, Eqs. (17)–(22) and Fig. 2](https://arxiv.org/pdf/1207.3095#page=3), [PRA 86, 033405](https://doi.org/10.1103/PhysRevA.86.033405), already give the exact three-level path and sine/cosine controls including nonzero initial middle amplitude. Treat that mechanism as prior work. [Three-waveguide application](https://doi.org/10.1038/s41598-023-28427-0). The remaining comparison is to another coupling giving the same path and spectrum but different traffic into the final mode.
* [Tokatly, Eq. (1) and lattice setup](https://arxiv.org/pdf/1011.2715#page=3), [PRB](https://doi.org/10.1103/PhysRevB.83.035127), and [Kessler & Marquardt, Eq. (2)](https://arxiv.org/pdf/1309.3890#page=1), [PRA](https://doi.org/10.1103/PhysRevA.89.061601), distinguish link currents from site densities. Current reconstruction assumes additional data. Search included inverse control, waveguide transfer, catalytic transport, lattice currents and Hamiltonian identification. Selected texts and follow-ups only. No priority claim.

## Frozen comparison

Use a common frequency, negligible losses, real rotations in a fixed basis and initial amplitudes proportional to $(1,1,0)$ in source, store, pad order. Check the whole complex trajectory, action balance, instantaneous eigenvalues and integrated link currents, allowing a common clock reparameterization. Compare an exact propagator, adaptive ODE and a refined product of frozen generators. Aim for $10^{-7}$ agreement in complex amplitudes at the fine mesh. Intervene by a store sign reversal halfway through the angular sweep. Hold out a quarter turn in phase at a different time and remove the initial store amplitude. Compare an intermediate interpolation of the couplings. Retain zero transfer and rescaling checks. The readout consists of modal powers and phases, or single-excitation probabilities on repeated preparations. Separate action conservation, work on the controls, and any inference about an individual event.

## Search log

~~~text
quantum control arbitrary state trajectory inverse engineering degenerate Hamiltonians same state evolution different probability current loop energy flow 3 level STIRAP
"counterdiabatic" STIRAP three level direct coupling identical trajectory Lambda inverse engineering sinusoidal pulse three state analytic constant intermediate population
site:arxiv.org same wavefunction different Hamiltonian bond currents inverse quantum transport current density three site loops Peierls
site:arxiv.org probability currents ambiguity quantum graphs loop transport continuous Hamiltonian wavefunction solenoidal divergence
site:arxiv.org "same trajectory" "Hamiltonians" geometric quantum speed limit freedom null space quantum state evolution
site:arxiv.org transitionless driving three levels controlled identical population direct vs intermediate dark state holonomy energy currents
site:arxiv.org quantum thermal machines "energy current" local energy continuity definition gauge ambiguity loops time dependent Hamiltonian
site:arxiv.org coherent energy transfer through intermediate state without population speed limit flux dark state transfer probability current
"battery" "catalytic" excitation energy flow via catalyst no net energy change quantum transport harmonic oscillator coherent current
"classical" optics coupled waveguides constant amplitude middle channel complete population transfer energy transport sinusoidal analytic invariant three waveguides
"fast population transfer" "invariant" three level "Chen" Muga pulse intermediate state epsilon exact
"three-level" "invariant" "constant" intermediate state amplitude sin cos optimal control three level Chen Muga inverse engineering exact simple time-dependent pulses
"three-level" "minimum energy" "Boscain" optimal control three level sinusoidal couplings
"quantum brachistochrone" multiple Hamiltonians same trajectory optimal gauge freedom minimal Hilbert Schmidt norm
"bond currents" "density" time-dependent current density functional theory lattice Tokatly representability magnetic flux
"quantum" transport "probability currents" non-uniqueness divergence free cycles Bell current Hamiltonian Durr
"coherent" "catalytic" network excitation transfer catalyst unchanged during evolution coherent state energy transfer battery oscillator
"same state" "different Hamiltonians" reconstruction quantum dynamics Krylov subspace Hamiltonian identification pure states arxiv
"flow" "energy" "quantum transport" continuity equation local excitation currents quantum networks definition excitation current site
"Measuring" "bond currents" optical lattice current tomography double wells current reconstruction Peierls gauge 2025
"Engineering of fast population transfer in three-level systems" Muga arxiv Chen 2012 sin cos invariant epsilon
site:arxiv.org "Time-dependent bond-current functional theory" Hamiltonians density link current lattice Peierls
site:arxiv.org "Time-dependent current density functional theory" lattice Tokatly bond currents hopping
site:arxiv.org "current statistics" bosonic lattice quantum microscope current operators Kessler Marquardt optical lattices measurement
site:arxiv.org "three-level" "intermediate state" "constant" occupation sinusoidal invariant pulses initial superposition counterdiabatic direct
"three waveguides" "invariant" Chen Muga shortcuts to adiabaticity initial superposition central waveguide
"reconstruction" time-dependent Hamiltonian "state trajectory" Hamiltonian learning single input subspace general families of Hamiltonians same dynamics
site:arxiv.org "Engineering of fast population transfer" Chen Muga "Protocol"
site:arxiv.org "invariant-based" "single-mode driving" three level Muga initial ground resonant populations pulses 2012 "epsilon"
"Chen" "Muga" "033405" 2012 "1207" "three-level" invariant pdf sine
"Engineering of fast population transfer in three-level systems" "arXiv:" Chen
site:arxiv.org "same dynamics" "Hamiltonians" geometric Hamiltonian reconstruction stationary initial states quantum controls
site:arxiv.org "current" ambiguity quantum mechanics graph Hamiltonian probability transport Bell jump currents lattice initial state identical
~~~
