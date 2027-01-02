# 92B · Can choosing the sign late remove the single-photon premise?

2 January 2027 UTC · [Source 9c288221](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9c288221ae6928be3d1d1dd2c37ade21623f7787) · [Plan](../RESEARCH_PLAN.md)

## Choose the sign after the early record

Change [92A's](twocounters.md) experiment. Use a single preparation and choose the target by a fresh fair sign after the eighth early reading is sealed. Only the last optical slot is phase shifted, by either zero or $\pi$. On a random monitor subset measure even versus odd occupation of the last slot then, recording whether the load has already jumped as well. Does a sharp bound on the performance of any fixed jump survive with no photon number, purity, blank silence or waveform assumption? Keep the full joint event rates. Count controller energy separately. No assumption of a shortest physical path.

* [Nair et al., PRA 86, 022306 (2012)](https://doi.org/10.1103/PhysRevA.86.022306), [Eq. (13), Theorem 1, Corollary 1](https://arxiv.org/pdf/1206.0673#page=4), reduce symmetric optical phase discrimination with arbitrary ancillas to residues of signal photon number. Modulo two gives parity. [Molotkov and Nazin, abstract and worked single-photon distinguishability](https://arxiv.org/abs/quant-ph/0103019) discuss finite access to an orthogonal pair. [Wallden et al., Eqs. (1)–(3)](commonjump-protocol.md) cover general costs. The parity rule, binary positive-eigenspace test and bounds by purification are existing physics.
* Compare [conditional interference](https://arxiv.org/abs/quant-ph/0206200), [delayed choice](https://arxiv.org/abs/quant-ph/0610241) and [91Z](blanklimit.md). Seek a comparison involving the measured history of an irreversible payment **and** parity on the still-unpaid branch at the decision to encode. The search found no verified identical comparison in accessible articles and abstracts. No priority claim.

## Registered design

Use [91X's](onememory.md) nine dates, target one for the zero phase and zero for the reversed phase. The label bit and selection of measurement or encoding must be independent of all earlier variables. Isolate them physically from every route to the meter except the last-slot operation. Let $X$ be the chance the meter has started by the eighth date, $A$ the average of its cumulative start probabilities through those eight dates, and $O$ the **joint** probability of no start and odd parity in the last slot. Optimize over a common jump of unknown size $d\in[0,1]$ or no payment. Test discarding $O$, mixing the source, changing the late photon number by two, a classical phase reader and leaking the random bit. Compare direct joint optics and the binary bound on arbitrary mixed states with inaccessible reference. Seed 92002, tolerance $10^{-8}$. Include vacuum, all paid, no paid and perfect end information.

For a single prospective comparison use 500000 independent terminal trials and 500000 independent late monitors, randomly interleaved. Fix five one-sided Hoeffding bounds at .001 each on score, A, both sides of X, and O. Allow .0015 adverse score bias including readout, .0005 each on A and X, and .002 on O. Record starts by a .00025 load threshold with absolute reading error at most .0002, following [91Z](blanklimit.md). Charge lost load logs the maximum, take missing early data at adverse endpoints, and lost branch data as zero for the lower O bound. Score every trial in its assigned arm. Reject only below a simultaneous lower bound for every common jump. Forecast the variable three-amount reader with ideal gates and missing logs. This is a comparison with a new experimental intervention, not a reinterpretation of a pre-labeled launch.

## Search log

~~~text
site:arxiv.org BPSK phase discrimination parity even odd optimal probe state binary phase shift interference discrimination unitaries photon number parity
site:arxiv.org binary phase shift keying even odd photon components trace distance distinguishability phase shift discrimination quantum state parity signal source
site:arxiv.org time bin phase choice after early detection quantum delayed choice discrimination arbitrary photon number parity optical train photon arrival probability autocorrelation cross coincidence
site:arxiv.org relativistic quantum cryptography early late bit discrimination probability quantum state discrimination time bins two halves wavepacket phase coding coherent security
site:arxiv.org visibility distinguishability atom wave particle duality conditional path detection vacuum early late unambiguous phase discrimination parity distinguishability optimal
site:arxiv.org parity phase shift keying even odd decomposition phase error binary time bins phase-matching quantum key distribution Ma Cao 2018 2024
site:arxiv.org phase discrimination optical pulses M-ary phase discrimination probe states Nair Yen parity discrimination binary 2024 minimum error phase discrimination number superposition
site:arxiv.org single photon two halves distinguishability Molotkov Nazin nonorthogonal halves quantum detection temporal wavepacket bit commitment localized signal
"Symmetric M-ary phase discrimination" Nair DOI 2012 optimum probe states minimum energy binary
site:arxiv.org delayed choice single photon sign flip time bins causality random phase late detection state distinguishability mode phase shift discrimination orthogonal early late
site:arxiv.org which path conditional predictability quantum eraser postselection Englert Bergou conditional visibility average optimal phase discrimination guessing path information
site:arxiv.org predictability visibility delayed choice game coherent quantum guessing path phase binary Coles Englert wave particle duality delayed choice
phase discrimination minimum cost arbitrary probes parity optimum quantum optical binary guessing phase pure states energy bound Nair after detection posterior fixed reward
time bin early vacuum late parity conditional discrimination photon number parity quantum communications minimum cost one click sequential binary phase Helstrom feed forward
site:arxiv.org binary unitary discrimination expectation value parity phase oracle distinguishability query ancilla optimal angle measurement U dagger V
~~~
