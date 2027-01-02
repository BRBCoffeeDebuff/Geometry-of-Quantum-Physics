# 61N · Can a randomized pulse bound every response in a chosen set of modes without a trace calibration?

31 December 2026 UTC · [Source 771002db](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/771002db501e4beffa3c63f10718d7fc362e4c62) · [Plan](../RESEARCH_PLAN.md)

## Design question

[61M](budget.md) uses the total trace of the receiver. First test whether access to a finite subspace alone can identify that normalization. If this fails, narrow the target explicitly to the strongest response on a span of $N$ disjoint translated pulses. Use one reference and randomized relative signs. Test a determinant bound from the distances in the projection proof. Compare the largest possible response allowed by the ordered prefix tests with the result of the full delay premise. Distinguish any sufficiency for the former from sufficiency for the latter.

## Prior work

* [Brida et al., PRL 108, 253601 (2012), Eq. 1 and Fig. 1](https://arxiv.org/pdf/1205.0798#page=2), [DOI](https://doi.org/10.1103/PhysRevLett.108.253601), use photon pairs with a characterized distribution to reconstruct a detector. An auxiliary confined to the tested span cannot see modes never sent to the device.
* [Iitaka and Ebisuzaki, PRE 69, 057701 (2004), Eqs. 11–14](https://arxiv.org/pdf/cond-mat/0401202#page=1), [DOI](https://doi.org/10.1103/PhysRevE.69.057701), give the random-vector identity behind the trace measurement. [Donohue et al., PRL 111, 153602 (2013), Eqs. 1–4](https://arxiv.org/pdf/1306.1250#page=2), [DOI](https://doi.org/10.1103/PhysRevLett.111.153602), implement optical measurements in a time-bin basis. [61L](two-windows-protocol.md) records earlier work on off-diagonal responses.
* [Jiang, Hager and Li, Linear Algebra Appl. 396, 373–384 (2005), Theorem 2](https://people.clas.ufl.edu/hager/files/gmd.pdf#page=6), [DOI](https://doi.org/10.1016/j.laa.2004.09.018), construct triangular factors whose diagonal equals the geometric mean of singular values. This already supplies equal-pivot sharpness for unconstrained bases. The product of squared distances is the standard Gram determinant. The largest-eigenvalue bound from trace and determinant uses ordinary arithmetic–geometric mean. The open step is a physical interpretation of those distances in terms of delayed pulses, including a finite statistical comparison.
* Searches through optical calibration, later methods and the equivalent matrix problems are indexed-source limited. We claim no priority. The sign method and a paired probe are alternative ways to access the tested subspace.

## Predeclared checks

Set $w=1/4$, with a recent reference bin and four disjoint copies of it at larger ages. Use unit excitation probes. The coherent alternative projects onto a normalized vector with amplitude ratio $1:\sqrt w:\sqrt w:\sqrt w:\sqrt w$ in these five modes. The power alternative has the same diagonal and no coherence. Check sign averaging both analytically and by enumeration. Preserve a hidden-phase control. Independently test the determinant restriction on random ordered matrices, on equal-pivot examples and at $N=2,3,8$. Tolerance $10^{-9}$ for direct identities. Keep a simple comparison with a single phase-adjusted adversarial input.

For one proposed experiment use 40,000 independently scheduled unit probes for each of the reference, random-sign and equal-amplitude coherent inputs. Allow 0.002 absolute systematic error per rate and 0.01 sampling uncertainty per rate. Reject the joint model when no table within those intervals meets the upper bound. Compare to 61M on costs and coverage. Do not use the resulting simulation as data to set a second test.

## Search log

~~~text
ancilla assisted optical quantum detector tomography two mode squeezed vacuum calibration POVM conditional state transpose trace Klyshko PDC efficiencies 2026
randomized probing detector tomography quantum measurements measurement effects fidelity verification single state tailored tests classical shadows trace POVM measurements
positive operator trace estimator Hutchinson random phase vectors Monte Carlo quantum physics trace tight pairs random phase decoupling
optical pulse phase cycling coherence matrix random phase mask temporal bins measurement detector time resolved modes randomized calibration
site:arxiv.org estimation of measurement response POVM via random probes effect measurement trace optimal direct fidelity estimation obscured temporal modes 2025 2026
site:arxiv.org ancillary probe detector tomography single photon reference heralding higher modes POVM optical detector efficiency retrodiction measuring trace without calibration
Helmert contrasts orthonormal difference sequential means matrix formula rows zero sum basis Helmert matrix J orthogonal statistics
site:arxiv.org coherence witness maximally coherent state fidelity minus dephased power diagonal phase randomization optical interference temporal modes
site:arxiv.org ancilla-assisted calibration measuring apparatus DAriano Maccone twin beams photon number statistics ancilla assisted detector tomography
site:arxiv.org random phase trace estimator Rademacher quadratic forms Hutchinson variance concentration quantum states random phase vectors trace identity
site:arxiv.org time bin interference detection photon phase randomization average trace superposition photonic modes efficiency time delayed measurement optical detector coherent pulse train
maximal eigenvalue positive matrix given trace determinant bound exact arithmetic geometric mean Merikoski Wolkowicz Styan inequality
geometric mean decomposition triangular matrix constant diagonal Jiang Hager Li equal diagonal R QR theorem singular values GM decomposition Theorem PDF
determinant inequality Hadamard Gram Schmidt distances new vector projected residual volume maximal trace determinant eigenvalue bounds
optical measurement temporal detection Gram determinant bound maximum response temporal modes chirp random phases local order determinant
~~~
