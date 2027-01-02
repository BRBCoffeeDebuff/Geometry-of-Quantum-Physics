# 65T · Can one resonant pulse test the joint preparation directly?

31 December 2026 UTC · [Source 9cc79fca](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9cc79fcaa301600eef137f72daf09253eb4fc825) · [Plan](../RESEARCH_PLAN.md)

## Prior work and remaining comparison

[65S](supplytable.md) used a two-bit writer, disposal of one bit and a calibrated correction to read one sum of phase relations. Replace this circuit with a direct resonant exchange between the same supply and its reference. Use a fixed duration, one binary meter, random reversal of the coupling sign and a coarse joint energy measurement on independent preparations. Can these detect the positive-partial-transpose example of 65S against arbitrary separable mixtures on a ladder? Can the pulse replace the original measurement for arbitrary inputs?

* [Quesada and Sanpera, §§2–4](https://arxiv.org/pdf/1305.2604#page=3), [J. Phys. B](https://doi.org/10.1088/0953-4075/46/22/224002), give the number-conserving coupling and the four-level obstruction. The Rabi rotation and existence of bound entanglement are taken as known.
* [Gessner et al., Eq. (4) and Figs. 3–5](https://arxiv.org/pdf/1311.4489#page=2), [Nature Physics](https://doi.org/10.1038/nphys2829), read electronic populations after a sideband interaction and local dephasing. Their comparison detects quantum correlations. Such correlations can also occur in separable mixtures.
* [This 2026 single-observable test, pp. 2–5](https://arxiv.org/pdf/2602.18516#page=2), [Entropy 28, 835](https://doi.org/10.3390/e28080835), bounds one qubit trajectory for factorized inputs with isotropic two-spin exchange. Following its Ref. 20, [Zhu et al., protocol steps i–iii and Fig. 1](https://doi.org/10.3390/photonics9110883), use a known joint evolution and tomography on the system qubit. Here the null allows arbitrary classical mixtures of products. We use additional data about the initial joint energies.
* [Heat as a witness of quantum properties, Eqs. (6)–(7) and §V](https://arxiv.org/pdf/2408.06418#page=3), [PRL](https://doi.org/10.1103/PhysRevLett.134.050401), uses optimal heat exchange with an ancilla and free energy. Our observable is a signed excitation probability at one time with a known unitary. These searches include later work on the sideband and initial-correlation methods. Limited indexing and access preclude a priority claim.

## Design before derivation

Keep physical oscillator levels $2+j$, with columns at reference energy 0 and 1. Test the four-level profile at skew .60, its dephased preparation, the saturating separable competitor in 65S and a source with weight outside those rows. Compare the same histogram with and without access to phase. Use the standard resonant Jaynes–Cummings coupling, phase chosen for the real quadrature. Set the pulse to split the pair at total excitation 4 equally and reverse the rotation randomly. The quantum prediction is the trace with the evolved reference population observable. A mode network with the same couplings predicts the same intensity fractions. The separability comparison uses the physical division into oscillator and reference.

Start with the rational certificate in 65S. Seek a linear penalty on *all* levels outside the four rows, including lower ones. Try to avoid a separate rare-overflow test. Prove the penalty for any source allowed by the null. Test whether the recovery and the exchange signal can coincide for distinct states with the same populations. Do not fit the pulse to outcomes.

Compare matrix exponentiation on full excitation sectors against the analytic result to $10^{-10}$. Use random mixtures, a phase error, sign switching failure and a duration scan as controls. Check the infinite tail analytically. Seed 65020. Plan 2 million independent triggers each for populations and signed readings with a combined bias limit .003. Aim for false rejection below .001 and missed detection below .01 at the specified target. Set the numeric threshold from the analytic ranges before generating trials. Report failure if this budget is insufficient.

## Threshold fixed after the analytic calculation and before simulated trials

At total excitation $n$ take $w_n=\sin(\pi\sqrt n/4)$. Draw sign $s=\pm1$ independently for each pulse. Score $s$ times the final reference inversion, excited minus ground, using the convention of positive rotation from $|n,0\rangle$ to $|n-1,1\rangle$. For the table use weights $(.392,2.44,.058,.392)$ in the first column on physical levels 2 to 5 and the reverse in the second, weight 8 elsewhere. Reject separability when the sample mean pulse score minus mean table weight exceeds .015. No other setting enters the primary decision. These rounded weights come from the sharp coefficients of 65S with extra allowance for the two boundary edges. Keeping the original restricted weights and ignoring the outside states is unsafe. The dispersion and gap calculations are given in the note.

## Search log

~~~text
Jaynes Cummings detect bound entanglement initial atom field correlations qubit population inversion witness trapped ion positive partial transpose dynamics
site:arxiv.org Jaynes-Cummings initial system environment correlations entanglement witness only qubit measurement evolution populations energy conserving
site:arxiv.org quantifying atom field entanglement from inversion resonant Jaynes Cummings coherence photon number measure oscillator partial transpose
site:arxiv.org "Jaynes-Cummings" entanglement witness "Quesada" qubit dynamics coherences oscillator spin energy exchange
site:arxiv.org bound entanglement thermal operations energy flow qubit oscillator excitation exchange heat entanglement witness Jaynes Cummings
site:arxiv.org Jaynes Cummings reconstruct joint density matrix qubit photon state sine difference inversion field state tomography coherence trapped ion
site:arxiv.org witnessing initial entanglement via system dynamics reduced state single system interaction time separability correlations open dynamics only probe measurements
site:arxiv.org witness qubit environment entanglement evolution of "Jaynes-Cummings" initial entanglement dynamics local measurements single qubit entanglement detection
site:arxiv.org "entanglement" spin motion local measurements Rabi oscillations trapped ion initial system environment correlations Gessner detecting by dephasing
site:arxiv.org witnessing entanglement via heat flow energy exchange entanglement witness qubits dynamics current restricted observables separable bound
"Bound entanglement in the Jaynes-Cummings" "witness" detecting phase qubit oscillator spectroscopy positive partial transpose population exchange 2026
site:arxiv.org direct detection initial entanglement "Jaynes-Cummings" coherence entanglement witness separable mixed states local dynamical observable inversion single qubit Loschmidt
Zhu Qu Xiao Xue Photonics 9 883 entanglement detection local single qubit 2022 experiment energy interaction
"Detecting Initial System-Environment Correlations from a Single Observable" separable qudit entanglement Jaynes-Cummings 2026
"Local Detection of Quantum Correlations with a Single Trapped Ion" entanglement separated separable initial spin motion witness qubit oscillator arxiv 2025
"Jaynes-Cummings" "separability" positive partial transpose witness detection via single atom inversion populations mixed states Rabi frequency entanglement dynamic 2026
~~~
