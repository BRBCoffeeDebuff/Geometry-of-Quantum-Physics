# 36S · Can a noisy reference select the pulse predicted for a stretch?

29 December 2026 UTC · [Source a8a2d88](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a8a2d88678e86dab4efdfa1ce26fd98978f591a3) · [One-mode route](missing-proof.md) · [Temporal drive](emission.md)

Take the calibrated operation alternative in the assignment. A driven change of clock has a single-mode stretch of known orientation and positive amplitude gain $g>1$ with orthogonal gain $1/g$. Does the actual empty-input pulse maximize a directly measurable score determined by that geometry? Randomize one reference coordinate with a Gaussian and use only quiet versus click. Determine the maximizing state and a quantitative deficit. Ask separately about a pulse with unknown coherent offset using two copies. Derive the bound from the wave comparison kernel if possible. Do not assume that the empty-input pulse is Gaussian, that the device noiselessly acts on unknown states or that nature maximizes the score. This adds a new testable premise. It does not settle unlimited composition in 36Q.

## Prior work

* Gaussian mixtures and mode decomposition are standard. [Weedbrook et al., Gaussian Quantum Information, RMP 84 (2012), Eqs. 44–49](https://arxiv.org/pdf/1110.3234#page=9) give thermal decomposition under symplectic transformations. [One-coordinate modulation, Fig. 1](https://arxiv.org/pdf/1504.07093#page=2) illustrates the ensemble. [Gaussian verification, Sec. on fidelity witnesses, pp. 4–5](https://arxiv.org/pdf/1904.10682#page=5) and [36R](missing-protocol.md) give measurement context. The spectral gap argument for a fidelity witness and Mehler's Gaussian kernel are prior mathematics.
* [Gaussian noise maximal output purity, Eq. 11 and integer proof](https://arxiv.org/pdf/quant-ph/0403075#page=2), [weighted ambiguity functions, Gaussian weights discussion following Eq. 31](https://arxiv.org/pdf/cs/0601017#page=4) and [two-replica parity](parity-protocol.md) cover variants using all displacements and signed scores. Learn which observable can be reduced to a single probability. [Quantitative generalized Wehrl bound, Theorem 3 and Remarks 4](https://arxiv.org/pdf/2307.14089#page=3) already implies the qualitative and quadratic-distance stability for the integrated squared Husimi function. [Later elementary approach, Theorem 2.2](https://arxiv.org/pdf/2512.04245#page=4) discusses related compact coherent spaces. Credit these stability results. Seek an explicit elementary estimate in terms of the measured quiet deficit for identical independent inputs.
* Searched Gaussian optimizers, time-frequency localization, Husimi maxima and stability, displacement ensembles, certification of squeezed light, on/off detection, property testing, coherent mixing and later work. Some references accessible only by indexed abstracts. No originality inference from the search. The question is how a specific binary calibration supplies the pulse for the optical reconstruction in 36R.

## Frozen comparison

1. Use the real component of the calibrated amplitude plane. In units where a coherent displacement $x$ from vacuum gives quiet probability $e^{-x^2}$, average the quiet bit over $x$ normal with variance $(g^4-1)/4$. Check the optimum for arbitrary one-mode scans satisfying the earlier rules, the classical coherent-mixture ceiling, the wrong axis, matched variance with two discrete offsets, and premeasurement loss. Compare the integral kernel on measured wave labels with occupation-space propagation and a moment calculation. Test $g=2$, hold out the earlier gain $g=\sqrt{1+.0576}+.24$. Target $10^{-8}$ absolute on converged values.
2. Primary single blinded comparison at $g=2$, between an ideal centered stretched vacuum with the predicted angle and an arbitrary fixed mixture of ordinary coherent waves independent of the reference. Use midpoint between the target and best coherent mixture, .002 absolute systematic budget, .01 directional risk. Include all launches. Rejection concerns this source and calibration. Also bound precision for a target overlap of .99. All other variants exploratory.
3. Try canceling an unknown coherent offset by mixing independent copies. Test whether near equality robustly forces closeness up to displacement with no occupation cutoff. Challenge independence, impulse sampling in place of Gaussian weighting and finite-power transfer. Compare against a source that merely reproduces the mean transformation of known waves. Record separately what remains assumed about timing, pump energy and minimization.

## Search ledger

~~~text
n8866  maximum output purity bosonic gaussian additive classical noise channel coherent states only equality Mari Giovannetti Holevo 2 norm multiplicativity beam splitter difference
n8867  coherent state fidelity maximum robustness against random displacements gaussian weighted ambiguity function Lieb inequality maximizing gaussian fiducial coherent distribution localization operator
n8868  site:arxiv.org stability extremizers Lieb ambiguity function theorem generalized Husimi Gaussian optimizer ambiguity function weighted Lp concentration beam splitter equality
n8869  purity fidelity average overlap bosonic displacement noise coherent optimal input random displacement Gaussian weight shot-noise measure orthogonal Grassmann pure coherent passive states beam splitter
n8870  bosonic gaussian channels maximum output p-purity proof two copies relative mode passive optical photon numbers entanglement unit vectors stability
n8871  quantum optics coherent state distance to coherent states vacuum probability relative port purity nonclassicality quantitative stability beam splitter identical copies entropy
n8872  universal continuous variable certification squeezed output fidelity through ensemble of coherent states average benchmark characteristic function Gaussian channel verification squeezed reference states
n8873  optics robust verification pure gaussian channel nonclassicality probabilistic Gaussian wave ensemble overlap SWAP expected output lower bound quantitative
n8874  site:arxiv.org maximum output purity additive bosonic Gaussian classical noise channel coherence p norms beam splitter Giovannetti Lloyd
n8875  site:arxiv.org weighted norms ambiguity function Jung Lieb Gaussian best constants Gaussian channel orthonormality
n8876  site:arxiv.org quantitative stability Wehrl entropy generalized Husimi function Fock space sharp deficit coherent state distance Nicola Frank Carlen
n8877  site:arxiv.org coherent states maximizers Glauber coherent states quantitative stability Faber Krahn short time Fourier transform Lieb inequalities Husimi generalized Wehrl Renyi purity
n8878  site:arxiv.org coherent states stability two copies vacuum projection test tensor product beam splitter bosonic property test closeness to coherent state
n8879  site:arxiv.org test coherent states swap two identical copies coherent testing beam splitter vacuum coherent state tomography trace distance certification quantitative
n8880  site:arxiv.org continuous variable quantum test coherent state property testing optical states non-gaussianity coherent pure Gaussian threshold balanced mixer displacement stabilizer tests
n8881  site:arxiv.org coherent states stability Wehrl entropy reverse Lieb uncertainty 2026 Husimi function stability p-norm Frank Nicola Tilli
n8882  site:arxiv.org output purity bosonic optimal gaussian shift squared overlap displacement average quantum state detector Gaussian test maximal probability vacuum theorem
n8883  site:arxiv.org squeezed state certification using only vacuum projection displacement Gaussian noise random single quadrature test coherent states two copies beam splitter average fidelity quantum verification
n8884  site:arxiv.org squeezing verification binary homodyne random displacements displaced on off threshold vacuum probability thermal overlap maximum squeezed state heterodyne coherent processing quantum optimal
n8885  site:arxiv.org gaussian ensemble displaced coherent states homodyne random displacement nulling bosonic fidelity witness squeezed states Fock passivity vacuum beam splitter identical copies property testing
n8886  site:arxiv.org Wehrl type inequality stability sharp constants near coherent state sup norm Husimi L2 distance quantitative Fock overlap Wehrl Frank 2026 projection
n8887  site:arxiv.org squeezed thermal state mixture coherent states displacements univariate Gaussian maximal eigenvalue optimal squeezed vacuum benchmark coherent states amplitude squeezed channel
n8888  site:arxiv.org displaced on-off squeezing test nonclassicality witness points Husimi Q function linear combination coherent state max Gaussian squeezed operator optimal squeezed quadrature values sampled integrated Husimi
n8889  site:arxiv.org quantum optics single quadrature Gaussian modulated coherent ensemble average state squeezed thermal decomposition spectrum quadrature modulation one-dimensional coherent states squeezed quadrature Hermite eigenfunctions
n8890  site:arxiv.org Husimi Q function marginal squeezed vacuum measurement one quadrature classical states nonclassicality demarginalization coherence witness intensity probability squeezing no homodyne
n8891  site:arxiv.org Gaussian quantum state fidelity certification vacuum projector squeezed state classical mixture thermal state effect eigenvalue Gaussian measurements verification fidelity witness overlap normal mode spectrum
n8892  site:arxiv.org Gaussian quantum information Williamson normal modes thermal state spectrum symplectic eigenvalues fidelity states squeezed light Weedbrook
~~~
