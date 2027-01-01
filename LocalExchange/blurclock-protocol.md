# 72B · What can finite time certify with no frequency gap at all?

1 January 2027 UTC · [Source 83bf644a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/83bf644aa2cd3db6b6751ffe6a2e341d76b7adf5) · [Plan](../RESEARCH_PLAN.md)

## Narrow comparison

Drop the discrete input spectrum in [72A](rawdelay.md). Compare the two frequency distributions obtained on the actual preparation from the physical time generator and from the unrounded meter reading divided by $J_0$. Seek a total variation bound **after the same known smoothing**, for any spectrum and even a coherent input. Seek a corresponding additive interval bound before smoothing. The physical data remain one random delay and one return flag per launch.

* [Imai and Hayashi, §§III–V](https://arxiv.org/pdf/0810.5602#page=4), [NJP 11 (2009)](https://doi.org/10.1088/1367-2630/11/4/043034), use Fourier transforms of compact windows, the Dirichlet variance optimum and a different optimum for concentration. We use these as existing mathematics. [Novo, Bermejo-Vega and García-Patrón, Definition 1, (4)](https://arxiv.org/pdf/1912.06608#page=6), [Quantum 5 (2021)](https://doi.org/10.22331/q-2021-06-02-465), use an enlarged interval and multiplicative confidence. Additive error cannot generally imply their multiplicative guarantee for a rare interval.
* [Fuchs and van de Graaf, Theorem 1, (46)](https://arxiv.org/pdf/quant-ph/9712042#page=17), [IEEE TIT (1999)](https://doi.org/10.1109/18.761271), relate quantum trace distance and overlap. [71Z](delaycheck-protocol.md) identifies the prior phase recovery protocol and the perfect-correlation theorem. Analogous calculations apply to the stability of phase estimation for different dynamics.
* Searches included follow-ups on window choice, Hamiltonian simulation, spectral measures and meter calibration. The proposed link is between the **observed** averaged finite-angle failure probability and smoothed output laws without implementing a coherent time register, taking an operator-norm error as given, or assuming level separation. This screen does not establish novelty.

## Before tests

Use positive waits up to $T=8$ in chosen time units with density $2\sin^2(\pi t/T)/T$. The meter and control must remain the same channel across the scan. Compare both spectra after convolution with the squared modulus of the unitary Fourier transform of the normalized sine amplitude. Compare a small translation, the close-pair failure of 72A, an ideal meter, a phase-sensitive rotated basis, a continuous uniform frequency band, an unsmoothed counterexample and a held-out complex four-level probe.

Primary rule. With absolute flag probability bias at most .0002, aim to certify total variation below .10 on the actual smoothed distributions for zero failures in 3,600 independent attempts with risk below .001. All missing records cost a failure. Independently validate time law, generator, energy range, conditional phase, loss, setting leakage, detector stability and population. No other formal rejections.

Compare propagated flag probabilities and characteristic-function formulas to $10^{-10}$ on finite levels. Check the Fourier kernel by direct quadrature, including removable singularities. Check normalized density and a smoothing bound on a refined frequency grid, tracking omitted tails separately. Use 4,000 and 64,000 sampled launches, seed 72002. Require five theoretical standard errors plus one count. Illustrate rather than claim a laboratory sensitivity.

## Search log

~~~text
quantum measurement error distribution spectral measure norm difference unitary evolutions smoothed spectral measures phase estimation Plancherel Wasserstein operator
purification smoothed distribution spectral measures quantum phase estimation trace distance characteristic function coherent inputs approximate Hamiltonian simulation error
stability of spectral measures under perturbation unitary evolution Wasserstein distance finite time Fourier smoothing quantum measurement
quantum measurement POVM approximate intertwining spectral measure continuity characteristic function Levy Prokhorov distance Gaussian pointer
von Neumann measurement position pointer convolution Fourier energy wavepacket clock shift finite time controlled evolution pointer error estimate
"phase estimation" continuous pointer sine window optimum variance finite time quantum estimation Fourier error quantum clock
approximate simulation of Hamiltonian energy measurements from time evolution phase estimation errors total variation energy sampling coarse graining quantum 2019 energy resolution certification
measurement of energy with finite time resolution accuracy confidence eta phase estimation energy sampling approximate measurement POVM Hamiltonian measurement Novo Bermejo Vega Eisert
"Fourier" "phase estimation" error tail concentration continuous measurement distributions optimal wave function Hayashi confidence interval probability
quantum measurement accuracy characteristic functions POVM measurement noise unitary group approximate perfect correlation Ozawa smearing distance distributions
operator sample discrepancy Hamiltonians evolution randomized time Fourier transform spectral measures Hellinger distance quantum algorithms spectral density error bounds
quantum simulation phase estimation average Hamiltonian simulation errors randomized time channel bound unbounded spectrum Bures error
finite energy measurement Fourier transform clock wavepacket smoothed spectral measure convolution von Neumann apparatus time operator spectral probabilities continuous phase estimation
status of optimal window in quantum phase estimation DPSS sine window 2026 measurement error continuous time estimation covariant measurement
continuous quantum phase estimation error probability spectral measure measurement errors finite time exact time-bounded Hamiltonian simulation verification
site:arxiv.org "Quantum advantage from energy measurements" resolution
site:arxiv.org "Windowed Quantum Phase Estimation" signal processing DPSS confidence optimal
site:arxiv.org qubit operator simulation energy estimation vector-specific error bound phase estimation approximation state overlap trace distance
site:arxiv.org energy measurement phase estimation "sine state" optimal phase measurement Heisenberg limit confidence 2026
site:arxiv.org "POVM" approximate spectral measures Fourier bound convolution distributions characteristic functions metric operational error quantum
site:arxiv.org Fuchs van de Graaf inequalities trace distance pure state exact fidelity theorem
D Fuchs van de graaf cryptographic distinguishability measures 1999 theorem 2 doi
"phase estimation" "time" energy measurements Hamiltonian sampling Novo followup resolution 2026 rapid measurements power-law tails
Fourier approach to phase estimation windowing errors trace norm distance phase estimation output distributions sine Hayashi 2025
"irreversibility" "measurement errors" "phase" Emori Tajima pulse phase error finite time finite resolution controlled clock bound
~~~
