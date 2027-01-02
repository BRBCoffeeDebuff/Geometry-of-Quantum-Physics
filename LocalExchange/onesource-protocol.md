# 84Q · Can the same uncertain source calibrate the repeated-setting score without supplying pure reference photons?

2 January 2027 UTC · [Source 8e82b6d4](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/8e82b6d416fa2498d0a90d3b785507bd6bf2a4df) · [Plan](../RESEARCH_PLAN.md)

## Closest result and size of claim

Keep the four-port blinded permutations of [84P](rewired.md) with arbitrary fixed two-window response and the finite list in [84O](repeatgate.md). Feed the reference arm from the same number mixture as the experiment, with both logical paths fixed to the same known port. Try a direct discrepancy bound with an independently bounded multiphoton probability. Then try three calibrated attenuations and polynomial extrapolation to remove knowledge of the weights under a finite number cutoff.

* [Measuring the photon distribution by ON/OFF photodetectors](https://doi.org/10.1134/S1054660X06020320), [Eqs. (1)–(2)](https://arxiv.org/pdf/quant-ph/0601175#page=2), relates no-click probabilities to powers of survival under variable efficiency and reconstructs photon populations. This is ordinary binomial thinning and polynomial inversion. We extract a contrast coefficient without estimating every population or assuming a known reader.
* [84O](repeatgate-protocol.md) for the threshold model and [84P](rewired-protocol.md) for symmetry and calibration. Searches also covered finite-order extrapolation, coherent probes and reconstruction of photon statistics with loss. Selected manuscripts and abstracts only. No priority inference.

## Design before computation

Reserve the unattenuated comparison as primary with 4096 pairs in each of three arms and a .02 external allowance. Test a second design at transmissions 1/4, 1/2, 1 and calculate noise amplification for a fixed confidence convention. Model single-mode, number-diagonal source pairs independent of the program with each number at most two. Include 84O probabilities, a two-photon-rich pair, a correlated pair source, a coherent mixture truncated only as a numerical example, and a three-photon counterexample. Check the inferred coefficient to $10^{-9}$ against independent one-photon calibration for in-domain designs. Check the signs and covariance correction by direct optical averaging. Keep a failed extrapolation if the resulting sample requirement makes it less attractive.

## Search log

~~~text
site:arxiv.org variable attenuator detector tomography no click Vandermonde Fock coefficients finite photon number inversion probabilities
site:arxiv.org on off detector reconstruction photon statistics variable quantum efficiency inversion ill conditioned Brida Rossi
site:arxiv.org zero noise extrapolation Richardson finite polynomial loss channel optical photon attenuation mitigation
site:arxiv.org attenuated classical coherent pulses simulation single photon linear optical experiments detector response varying intensity extracting coefficients
site:arxiv.org experimental quantum simulation single photon Fock statistics using classical coherent states varying intensities extrapolate optical detection
~~~
