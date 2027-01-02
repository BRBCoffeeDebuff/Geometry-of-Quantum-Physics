# 87S · Can any m−1 leaf intensities locally resolve all m−1 share coordinates?

2 January 2027 UTC · [Source 9319c9f1](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9319c9f1986108c1f0ea266d2b5f9cfaa0e9b9db) · [Plan](../RESEARCH_PLAN.md)

## Exact target and prior

[87Q](nonzero.md) and [87R](plateaufree.md) give scalar densities. This does not imply joint densities. For a central launch, fixed positive finite duration, fixed positive gains and the prescribed smooth star, take any $m-1$ labeled branch intensities. Test local invertibility in the physical simplex almost everywhere, with a joint density for those readings under a share density. No phase, winner, alternative Hamiltonian, time history or second illumination. Global uniqueness and conditioning are separate.

* [Leghtas, Turinici, Rabitz and Rouchon, Theorem 1 and Corollary 1](https://arxiv.org/pdf/1102.2717#page=3), [IEEE TAC](https://doi.org/10.1109/TAC.2012.2190209), obtain local observability of a dipole matrix using multiple tailored fields, controllability and nondegenerate transitions. Here only the diagonal share parameters vary and the one pulse is fixed, even at arbitrarily short positive durations.
* [Wiebe and Babcock, pp. 1–3](https://arxiv.org/pdf/1105.6268), [NJP](https://doi.org/10.1088/1367-2630/14/1/013024), use endpoint cancellation for slow sweeps. The proposed proof needs a uniform large-detuning expansion in several branches at **fixed** duration. Equal or nearby large detunings must be allowed. Compare [the prior analytic control screen](nonzero-protocol.md).
* The [Poincaré–Miranda box theorem](https://arxiv.org/pdf/1809.06431#page=12) is standard, e.g. Lemma 3 in this [IEEE application](https://doi.org/10.1109/JSTSP.2019.2903745) citing Kulpa. We will prove the face-sign step directly from Brouwer to avoid sign convention issues. [Sard's theorem](https://encyclopediaofmath.org/wiki/Sard_theorem) and [Mityagin, Proposition 0](https://arxiv.org/pdf/1512.07276) handle critical values and nontrivial analytic zero sets. These facts are prior. The open step is a full-rank witness for the constrained pulse. Searches include inverse problems, later landscape and ensemble work. Selected public texts, no exhaustive citation index.

## Registered tests

Primary $p=(.6,.3,.1)$, $X=(.2,.35,.45)$, $T=8$. Omit the last branch. Compare direct variational evolution with two steps of centered differences (refined absolute target $10^{-5}$). Independently predict a nearby held-out change $(.001,-.001,0)$ by local inversion from a calibrated reference. Include other omissions, a tie, short and slow pulses, 2, 4 and 8 branches, and a disconnected control. Try a different starting guess or a far input before asserting uniqueness. Preserve ill-conditioning. Fixed analog calibration tolerance $10^{-5}$ per normalized intensity per preparation. Compare conventional wave evolution and a hypothesis of identical outputs. A change greater than twice the error budget resolves a pair but does not certify an inverse everywhere.

For the proof check a real but nonphysical box of large detunings on the constrained slice with simultaneous variation and a compensating branch. Test leading amplitude and face separation at increasing frequencies by direct integration. Numerical results there give no physical data. Retain failures of early boxes.

## Search log

~~~text
site:arxiv.org "Jacobian" joint probability distribution analytic map pushforward absolute continuity full rank Sard theorem critical points
site:arxiv.org quantum control landscape endpoint map observable derivative full rank generic Jacobian independent detunings population transfer inversion finite duration
site:arxiv.org graph inverse quantum control many site Hamiltonian identification diagonal potential single initial state population measurement topology star detuning recovery
site:arxiv.org multistate Landau-Zener inverse problem determination of detunings from transition probabilities parallel crossing finite time
site:arxiv.org real analytic pushforward measure density Jacobian nonzero submersion coarea polynomial generic absolute continuity
site:arxiv.org Poincare Miranda theorem rectangle boundary conditions existence multidimensional intermediate value proof Brouwer
site:arxiv.org endpoint expansion adiabatic phase cancellation boundary cancellation off-resonant excitation amplitude integration by parts Wiebe Babcock high detuning
site:arxiv.org high detuning pulse Fourier response weak excitation asymptotic transition amplitude large frequency detuning two level Rabi inverse power derivative smooth pulse
site:arxiv.org "large detuning" coherent Raman two level pulse residual population Fourier envelope ending derivatives inverse detuning power
site:arxiv.org finite transition probabilities analytic map star Hamiltonian perfect state transfer inverse problem field derivatives asymptotic
quantum multiport occupation probability transfer inverse star graph unknown on-site energies identifiability analytic Jacobian 2026
"distribution" "quantum control landscape" full rank endpoint map quantum populations control parameter local surjectivity projected measurements
site:arxiv.org "Poincaré-Miranda" "Theorem" proof intermediate value theorem multidimensional cuboid zeros
site:arxiv.org Poincare Miranda theorem proof n-dimensional box Bolzano theorem sign opposite faces simple proof
site:arxiv.org "Wiebe" "Babcock" improved error-scaling adiabatic boundary cancellation
site:arxiv.org distribution absolutely continuous real analytic gradient nonsingular Jacobian pushforward measure full rank density change of variables
site:arxiv.org Jacobian "quantum control landscapes" locally surjective partial control transition probabilities end point 2025
site:arxiv.org absolute continuity pushforward measures analytic mapping L1 rank almost everywhere inverse function theorem
site:arxiv.org ensemble controllability "population" detuning inverse time-dependent control different detunings analytic continuation multiple scattering channels observed population
Poincare Miranda theorem Bolzano theorem many dimensions Kulpa 1997 pdf proof theorem sign cube
Sard theorem equal dimension critical values measure zero map C1 notes theorem Sard baby Sard
Poincare Miranda Theorem 1940 n dimensional IVT face signs intermediate value theorem rectangles proof 2024 pdf
~~~
