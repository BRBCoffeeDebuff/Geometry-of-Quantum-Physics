# 76P · How much energy range is needed to remove an arbitrary hidden sign?

1 January 2027 UTC · [Source f1bb995b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f1bb995b5a1d89b25a404e8a736529a404a6724a) · [Plan](../RESEARCH_PLAN.md)

## Narrow question and prior work

[76O](swapsupply.md) calls for an independent replacement. Limit instead the total energy range of all independent resources allowed to intervene on the old supply. The old supply has levels $0,\Delta,\ldots,D\Delta$. It can initially be correlated with the three-level memory in any way. No operation on the memory. Seek the smallest possible worst spurious four-angle signal when the memory has zero outer coherence and the final binary reader can access the returned supply. Include arbitrary initial states of the fresh resource, a conserving intervention and an inaccessible output environment. Determine when complete replacement becomes possible. Count any need to isolate and reinitialize that environment.

* [Reeb and Wolf, Example 1](https://arxiv.org/pdf/1306.4352#page=5), [NJP](https://doi.org/10.1088/1367-2630/16/10/103011), already allow full and partial swaps. [Scharlau and Müller, Thm. 9](https://arxiv.org/pdf/1605.06092#page=9), [Quantum](https://doi.org/10.22331/q-2018-02-22-54), bound cooling with finite thermal baths. Here no temperature is assumed. The budget is spectral width rather than heat, bath dimension, purity, time or reset work.
* [Trace norm contraction](https://arxiv.org/abs/2507.16737), [IEEE Trans. Inf. Theory](https://doi.org/10.1109/TIT.2026.3743741), studies optimization for a given channel. [Smart meter and battery, Theorem 1](https://arxiv.org/pdf/1510.07170#page=4), author manuscript, optimizes information leakage in a sequence. [Hypothesis testing and privacy](https://arxiv.org/abs/1807.01916), author manuscript, uses distortion budgets. Our question concerns one use and the choice of a channel under exact energy conservation. [76G](launchlog.md) uses a path of inventories. [76N](endcoherence.md) concerns a specific receiver.
* Public papers and indexed excerpts only. Searched reset cost, energy-preserving dilations, correlation removal, finite reservoirs, contraction coefficients, stochastic shifts and neighboring measurement problems. No priority claim.

## Controls before simulation

Find a converse against coherent auxiliary inputs, including fractional widths and degeneracies. Give a conserving realization, check all finite widths for small ladders by an independent linear program at $10^{-9}$ tolerance, and search for a smaller or a larger spurious signal. Include sharp, mixed and correlated flags, missing battery isolation and a wrong-width control. Compare a classical stochastic balance with quantum coherence in the memory. No thermodynamic claim about repeated use.

Primary example uses $D=2$ with one additional energy gap of range. Keep the signed four-phase score of [76O](swapsupply.md). Test the sharp calibrated bound at 800 independent attempts per angle, .01 absolute systematic bias, one-sided risk .001 and joint calibration failure .001. Predict power against an ideal local memory at the known reflection. Seed 76016, 20,000 simulated campaigns. Extra widths are diagnostics.

## Search log

~~~text
quantum thermodynamics minimal battery energy range erasure arbitrary states energy conserving replacement channel finite environment reset higher levels sharp battery thermal operations
site:arxiv.org work cost replacement channel erasure quantum battery bounded energy spectrum finite environment energy conservation quantum reset
site:arxiv.org erasure correlation decoupling finite bath unital energy preserving unitary thermalization equilibrium largest energy bath exact swap
site:arxiv.org quantum erasure resource cost energy conservation minimax diamond norm constant channel quantum battery
site:arxiv.org finite environment maximal mixing thermalization minimal bath dimension optimal trace distance energy levels
site:arxiv.org diamond norm constant channel distance private information forgetful channel channel capacity trace distance classical
site:arxiv.org energy conserving channels physical resource minimum environment implementation time covariant quantum channels Stinespring energy shifts ground ancilla
site:arxiv.org exact thermal erasure work cost reset Landauer finite thermal reservoir correlations quantum possible arbitrary output
site:arxiv.org finite bath thermal operations limitations unattainability cooling energy range Scharlau Mueller quantum channels
site:arxiv.org Landauer Reeb Wolf finite size reservoir swap heat dissipation equality joint state
site:arxiv.org energy conserving unitary dilation coherent implementation channel battery nonequilibrium ancilla pure minimal energy
site:arxiv.org thermalization bounded energy finite bath collision model qudit swaps reset arbitrary dimension
site:arxiv.org trace norm contraction coefficient Dobrushin classical channel guessing probability arbitrary quantum side information
site:arxiv.org fixed point erasure quantum channel minimizing worst trace distance replacer constant channel radius information disturbance continuity Stinespring dilation
bounded noise amplitude minimal statistical distance distribution and shifted distribution interval overlap pigeonhole optimal total variation uniform sparse arithmetic progression
shift distributions total variation distance optimal noise bounded support minimum maximum constrained transport stochastic dominance differential privacy additive noise
site:arxiv.org quantum catalyst energy shift finite ladder optimal overlap translation majorization battery uniform distribution work fluctuation reference
finite battery concealing input load TV contraction coefficient privacy energy meter finite capacity quantum privacy leakage shifted distribution
site:arxiv.org smart meter privacy battery rate information leakage exact characterization mutual information simplified single letter
site:arxiv.org smart meter privacy hypothesis testing battery capacity total variation binary hypothesis
site:arxiv.org canonical noise distributions stochastic dominance Awan Ramasethu shifted total variation
site:arxiv.org trace norm contraction coefficient definition quantum channels trace distance probability coefficient maximum pairs
~~~
