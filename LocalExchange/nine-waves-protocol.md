# 61R · Can nine probe waves rule out a single absorbing state without any delay comparison?

31 December 2026 UTC · [Source 8147f680](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/8147f68042537cfd05d697fdca09bec879cdc27f) · [Plan](../RESEARCH_PLAN.md)

## Minimal target

In [61Q](mixed-ready.md) keep an independent mixed preparation, a closed isometry and one specified accepted sector for the **complete physical output**. Remove optical order, the reference and all lag requirements. On a four-dimensional single-excitation space, prepare a fixed list of normalized density matrices. Obtain one binary acceptance probability per preparation, with no retained auxiliary measurement or joint coherent access across trials. At the particular table where every answer is $1/8$, find the least list length that can exclude one accepted direction. The alternative need not be flat off the measured list, and the ready state and its dimension are unrestricted. Distinguish probe count from launch count. Compare with full four-mode effect tomography and the failed grouped test.

## Literature checkpoint

* [Huang and Palomar, IEEE TSP 58, 664–678 (2010)](https://doi.org/10.1109/TSP.2009.2031732), [Ma et al., IEEE TSP (2017), Fact 1, Eq. 6](https://arxiv.org/pdf/1602.01569#page=9), [DOI](https://doi.org/10.1109/TSP.2017.2649488), give the complex semidefinite rank reduction bound. Take the one-variable case with linear equalities and trace objective as prior. [Carmeli et al., Proc. R. Soc. A 473 (2017), p. 16 of manuscript on rank membership](https://arxiv.org/pdf/1611.04388#page=16), [DOI](https://doi.org/10.1098/rspa.2016.0866), and [Heinosaari et al., CMP 318 (2013), Theorem 1](https://arxiv.org/pdf/1109.5478#page=6), [DOI](https://doi.org/10.1007/s00220-013-1671-8), concern tasks on normalized states. Here it is enough to separate one rate vector from all feasible one-direction devices. A low-rank effect alone does not specify the dimension behind a mark.
* [Stacey, Found. Phys. 47 (2017), Eqs. 1–3](https://arxiv.org/pdf/1605.01426#page=1), [DOI](https://doi.org/10.1007/s10701-017-0087-2), gives the Hesse symmetric informationally complete family from a three-coordinate vector. [Tabia and Appleby, PRA 88, 012131 (2013), discussion after Eq. 18](https://arxiv.org/pdf/1304.8075#page=3), [DOI](https://doi.org/10.1103/PhysRevA.88.012131), discuss its geometry. Treat the vectors, frame inverse and purity relation as known. [Zambrano et al., Quantum 10, 2162 (2026), Theorems 2 and 3](https://arxiv.org/pdf/2507.04500#page=5), [DOI](https://doi.org/10.22331/q-2026-07-15-2162), address measurement tomography with different goals and cost measures.
* The target is the particular physical count from [61Q's converse](mixed-ready.md#model-and-bound), including whether a known rank restriction forces a common minimum number of rates, and the error margin of this design. Searches in measurement membership, tomography, randomized probes and optimization included selected earlier and later work. No priority claim.

## Comparison before calculation

Use the nine Hesse vectors on the first three of the four modes. Test whether each exact rate differing from $1/8$ by less than $1/72$ is sufficient to exclude one direction. Check the boundary with a three-mode flat response. Challenge the lower bound with arbitrary lists of eight pure or mixed preparations. Reconstruct a positive one-direction device fitting the smaller table and propagate its accepted amplitudes. Include missing settings, the [hidden sign](dark-train.md), redundant real settings, a changed phase convention, and one held-out fourth mode. Cross-check the frame inverse with independent linear inversion, eigenvalues and simulated preparation, algebraic error below $10^{-8}$.

For a proposed new experiment collect 200,000 independently scheduled trials per input, all failures retained. Assume simultaneous certified bias at most 0.002 per binary rate. Use 0.006 as the sampling allowance per rate. Reject one physical state if all nine confidence intervals lie strictly inside the target box, conditional on the proof. Use one decision, with 20,000 simulated experiments per control and explicit adverse biases. Give the narrowest interpretation. Standard quantum theory predicts each probability and supplies the model class. A scalar power reading does not itself certify a mark.

## Search log

~~~text
site:arxiv.org detector purity POVM element purity experimental randomized measurement using identical random pure state probes 2-design average squared probability quantum detector tomography collision
site:arxiv.org detector tomography randomized measurements purity of POVM purity measurement device retrodictive purity quantum detector temporal mode single photon rank characterization
site:arxiv.org unitary design randomized probes characterize measurement POVM purity without tomography average survival probability same state input shadow detector
site:arxiv.org purity estimation randomized measurements 2-design same basis collision probability single pure input classical shadows 2025 2026
site:arxiv.org effective rank of quantum measurement effect rank witness Renyi 1/2 lower bound Tr sqrt purity interpolation number modes detection POVM
site:arxiv.org randomized detector tomography Hilbert Schmidt norm unknown POVM Haar statistics effects quantum measurements two repeated iid probes purity 2026
site:arxiv.org mutually unbiased bases 2 designs tight frame pure state probability collision Larsen Wootters Fields 2 qubits Pauli complete MUB
site:arxiv.org incomplete mutually unbiased bases undetectable measurement tomography blind mixed state d+1 settings minimal number rank one random states Haar complex projective 2 design
site:arxiv.org complex semidefinite programming Huang Zhang rank reduction r squared m separable SDP Pataki optimal solution rank minimum trace linear measurements hermitian
site:arxiv.org minimal number of measurement outcomes quantum state rank witness rank constraint verifying mixed state dimension convex Pataki informationally incomplete Carmeli Heinosaari task quantum tomography lower rank trace
site:arxiv.org quantum measurement verify effective rank density matrix against maximally mixed state purity lower bound measurement settings witness rank on subspace SIC projective probes
site:arxiv.org Hesse SIC nine vectors qutrit trine Hesse SIC representation probability sum squares density operator purity Stacey eq 2016
site:arxiv.org minimal number of probe states for quantum detector tomography verification rank POVM elements dimension lower bound projective measurements compressed tomography 2025 2026
site:arxiv.org number of settings required to verify quantum state has rank more than k Carmeli quantum state membership problems rank known lower bound mixed d
site:arxiv.org rank reduction theorem complex hermitian linear constraints quantum SDP r^2 Barvinok rank reduction lemma extreme point Pataki theorem quantum information
site:arxiv.org minimal quantum tomography qutrit SIC probabilities reconstruction formula trace norm rank two inequalities quantum measurement tomography PVM purity
site:arxiv.org Blake Stacey Hesse SIC nine vectors qutrit 0 -1 omega density matrix probabilities SIC sum squares 2016
Huang Palomar 2010 rank constrained separable semidefinite programming complex rank-constraint Theorem 3.2 DOI
~~~
