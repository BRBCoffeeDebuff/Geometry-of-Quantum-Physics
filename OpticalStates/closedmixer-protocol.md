# 53K · Does a closed mixer loop leave the record unchanged?

30 December 2026 UTC · [Source e6b9f01](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e6b9f0142acda558766d59ee6e7b2a65fc275ca1) · [Plan](../RESEARCH_PLAN.md)

## Matched comparison

Fix one duration, one clocked preparation and the intended matrix at both ends. Compare an idle setting and a path rotation that returns to identity. Separate a stored input evolving under a propagator, a pulse traversing a time-dependent instantaneous mixer and a reader with an auxiliary memory. Take the first column as input. Demand equality of the **entire returned optical state** in the strongest attempted counterexample. Test whether one standard optical reference suffices to predict all later readings. Preserve the distinction between zero leakage at the end, a match with the input temporal mode, and a match of the entire apparatus.

For an ideal stored excitation a common terminal unitary gives the same state. For a travelling wave, multiply its time-dependent flux amplitude by the contemporaneous matrix. Standard quantum optics on one excitation gives the corresponding squared norms for complete detectors. Classical wave optics gives normalized intensities. A device retaining a record can differ in either theory. These are nested tests of the compression used in [53I](isolatedport-proof.md), with no new interaction attributed to time.

## Sources

* [Electro-optic modulation, §5.6 Eq. 5.19](https://arxiv.org/pdf/1103.4747#page=21), review manuscript, and [Du-Burck et al., Eq. 17](https://arxiv.org/pdf/2201.07470#page=3), [published](https://doi.org/10.1109/LPT.2022.3142944), use time-dependent pulse amplitudes and Jones vectors. [Oi, Eqs. 2–3](https://arxiv.org/pdf/quant-ph/0303178#page=2), [published](https://doi.org/10.1103/PhysRevLett.91.067902), distinguishes unitary and channel interference.
* [Halliwell, Eqs. 4.1–4.6](https://arxiv.org/pdf/1604.01659#page=16), [published](https://doi.org/10.1103/PhysRevA.94.052131), stores temporal parity with two controlled flips. [Pollock et al., Theorem](https://arxiv.org/pdf/1801.09811#page=3), [published](https://doi.org/10.1103/PhysRevLett.120.040405), use dependence on earlier history after a causal break. See [process tomography](https://doi.org/10.1103/PRXQuantum.3.020344), [memory blocks, p. 13](https://arxiv.org/pdf/2106.11722#page=13). These are established counterexample mechanisms. Compare [53G](whichbypass.md) on what a coherent bypass actually controls. We only need to identify which equivalence they break in this proposal. The search is selective.

## Preselected checks

Use a flat normalized pulse on one cycle. Compare idle, a full real rotation, its time reversal and a phase-only ramp. Check direct time-bin propagation, frequency decomposition and a continuous integral, tolerance $10^{-9}$ after refinement. Test the controlled flips by matrix composition for an arbitrary input, including one entangled with a reference. Seed 5311. Hold out a nonuniform loop. Keep a broken memory reset.

For one prospective record comparison suppose separate mode tests certify that each returned reduced optical state has overlap probability at least .9999 with one specified pure pulse. Include any vacuum in this allowance. Keep all unresolved launches. With absolute probability bias .005 per reading and 1,000 independent launches per setting test an increase in the memory flag. Allocate .025 to calibration and .025 conditional size, target power .95 for true idle and loop flag rates 0 and .25. A difference can reject only a reader depending exclusively on the certified optical state under the stated controls.

## Queries

~~~text
1 time dependent interferometer mixer closed loop equal final unitary photon pulse time resolved path single photon polarization coherent control phase modulation time transverse mode distinguishability unitary end point
2 site:arxiv.org time dependent beam splitter modulation single photon frequency conversion scattering matrix temporal modes instantaneous scattering input output modulator polarization photon interference continuous temporal mode
3 site:arxiv.org trace out time photon polarization time dependent polarization degree depolarization geometric phase overlap pure reduced density coherency nonseparable photons time resolved
4 site:arxiv.org pulse shaper time-dependent polarization coherency matrix time averaged Stokes vector vector beams distinguish integrated pulse unitary mixing
5 site:arxiv.org closed loops detector memory quantum operation process tensor distinguish histories same channel time final quantum control optical open systems operational markov condition
6 site:arxiv.org time dependent polarization photon phase modulator time-integrated polarization density matrix trace over pulse temporal mode loop same output Jones matrix optical geometric phase history
7 site:arxiv.org time-dependent polarization Jones matrix modulator reduced density matrix time dependent biphoton degree polarization coherence temporal polarization nonseparability pulse
8 site:arxiv.org single photon temporal polarization modes electrooptic modulator polarization time entanglement pulse spatial temporal nonseparable Stokes parameters depolarization
9 site:arxiv.org polarization temporally varying Stokes parameters polarization ultrafast pulses time averaged degree polarization coherence matrix beam modulation
10 site:arxiv.org Dynamical decoupling gates sequences robust dynamically corrected gates same target different history control matrix filter functions noise spectrum stored system same final propagator
11 site:arxiv.org photonic wavepacket single photon transformation time-varying modulator input output Floquet scattering matrix time dependent transformer field phase amplitude electro optical modulator equations
12 site:arxiv.org closed unitary loop perfect revival non Markovian hidden interaction backflow environmental records system tomography initial same final outputs spin echo process tensor
13 site:arxiv.org quantum theory phase modulation electro-optic modulator time domain single photon phase factor scattering photon wave packet model EOM Capmany Fernandez Pousa
14 site:arxiv.org process tensors memory causal break operational non Markovian two sequences same state outputs quantum stochastic processes controlled gates experiment tomography 2026
15 site:arxiv.org nondemolition temporal parity measurements ancilla sequential CNOT two times quantum histories spin echo process tensors memory flip records optical initial state identical reduced maps
16 site:arxiv.org which path record memory two CNOT sequential parity measurement photon quantum non demolition Pauli operations nondisturbing measurement two time correlations ancilla
17 site:arxiv.org quantum fidelity classical Bhattacharyya angle contractivity measurement interferometer distinguishability visibility Englert output Helstrom bound ancilla 2025
~~~
