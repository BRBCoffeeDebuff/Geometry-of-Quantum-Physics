# 34N · How much phase reference buys a pulse comparison?

29 December 2026 UTC · [Source 17e23a1](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/17e23a1ac755fbc14a2f031e516a53357338550e)

**Smallest question.** Accept a specified unit-mean coherent pulse $x$ with certainty. Minimize the chance of accepting its translation $y$ under a joint measurement commuting with total excitation number. Supply an independent reference with calibrated relative phase and mean excitation at most $R$. No external absolute phase. The temporal mode basis is available, so this is **not** an energy-conserving receiver across unequal physical frequencies. Compare the ideal [34J](budget.md) ray projection, the usual reference splitter, the best measurement with a coherent reference, and general number superpositions. Seek a rigorous scaling bound under a mean budget alone. Keep the exact no-false-rejection condition separate from detector imperfections.

## Closest work

* [Andersson, Curty and Jex, Eq. 3](https://arxiv.org/pdf/quant-ph/0601130#page=2) compare two unknown coherent states on a balanced splitter. [Sedlák et al.](https://arxiv.org/abs/0706.1892) use coherent reference copies and splitters in identification. The elementary difference-port test is prior. Here the original mode is specified, the alternative is specified, and only rejection of the true reference input is prohibited.
* [Bartlett, Rudolph and Spekkens around Eq. 2.15](https://arxiv.org/pdf/quant-ph/0610030#page=6) describe averaging over the missing reference. [Optimal single-shot discrimination of optical modes](https://arxiv.org/abs/2012.11104) distinguishes access to phase from number-diagonal discrimination. [Our earlier finite energy bands](../Absorption/bands-proof.md) use a related decomposition by total energy with different signals and loss. Treat sector projection as prior.
* [Berry and Wiseman, Eqs. 9–10](https://arxiv.org/pdf/quant-ph/0009117#page=2) give sine coefficients for optimal phase estimation with fixed resources. [Hall et al.](https://arxiv.org/abs/1111.0788) study mean-number bounds for phase uncertainty. A phase estimate and a one-sided test with certainty at a known input have different losses. Try these coefficients without assuming exact optimality. Searches covered reference frames, one-sided testing, unambiguous comparison, self-referenced communication, conservation laws and later work. Selected texts and preprints. No priority claim.

## Fixed checks

Primary inputs are the pulse of 34J and its advance by one. Norms are one and $c=\langle x,y\rangle=.48-.64i$. Hold out an identical pulse, orthogonal modes and a phase reversal. Use mean reference numbers 0, 1, 2, 4, 8, 16 and larger values for scaling. Compare a coherent reference to a pure state with sine amplitudes up to number $2R$. Also dephase the reference. Calculate total-number blocks and check a direct two-mode basis construction and a separate formula to $10^{-8}$ at convergence. Bound omitted tails and refine cutoff independently. Try a broad distribution with only a mean constrained. Keep reference size separate from the number of signal copies and from the duration of temporal mode processing.

For the known comparison at $R=4$ test the simple difference-port readout against an optimized mode network with the same coherent reference. Preselect the false acceptance fraction on the shifted source and calibrate acceptance on the original separately. Allow .005 absolute bias per design and .01 one-sided decision errors. If a coherent reference can never attain the ideal curve, quantify the cost to come within .005. Explain which resource supplies the apparent improvement and how relaxing perfect acceptance can imitate it.

## Search ledger

~~~text
n7702  coherent states comparison quantum state comparison coherent reference copies finite one sided unambiguous identification unknown phase overlap balanced beamsplitter Andersson Curty Jex Sedlak
n7703  optimal phase reference coherent states discrimination no external reference global phase twirling bounded energy optimal phase state unambiguous single outcome
n7704  resource theory phase reference discrimination coherent state U1 single copy quantum hypothesis tests directional one-sided acceptance Helstrom Kennedy displacement ancillary phase reference finite
n7705  reference frame number conservation unambiguous discrimination coherent states binary relative phase finite coherent reference optimal photon number resource state linear optics
n7706  phase reference state optimal discrimination two coherent states unambiguous optimization thermodynamic clock U(1) average photon number energy constraint sine reference
n7707  finite energy coherent comparison vacuum nulling matched coherent states known phase no external reference interferometry optimum asymmetric unambiguous detection
n7708  quantum optics optimal error free filtering two pure states one sided error coherent reference pulse energy finite interferometer hypothesis test displacement
n7709  site:arxiv.org coherent state comparison copies beam splitter optimal probability universal unambiguous Sedlak Jex Andersson one dark port
n7710  site:arxiv.org discriminating coherent states using finite phase reference without phase reference U1 van Enk mixed states optimal photon number scheme reference state
n7711  site:arxiv.org discrimination phase shifts coherent reference restriction total photon number phase reference BPSK optimal finite local oscillator Jarzyna 2025
n7712  site:arxiv.org bounded quantum phase reference discrimination operations optimal number distribution sine state energy lower bound Wigner Araki Yanase phase measurement mode
n7713  site:arxiv.org resource theory phase discrimination number conservation quantum reference frame particle number superselection coherent states asymptotic error one-sided hypothesis averaging
n7714  site:arxiv.org coherent state comparison many reference copies phase comparison resource optimal probability no error bound quantum fingerprinting coherent states vacuum divided intensity
n7715  site:arxiv.org one sided discrimination coherent states without phase reference optimal comparison known relative phase known amplitudes photon mode discrimination
n7716  site:arxiv.org optimal sine state phase reference frame superselection 1/N squared achievable distinguishability discrimination finite phase reference photon energy Berry Wiseman Bartlett adjacent coherence
n7717  site:arxiv.org phase reference constrained discrimination variance sine state Heisenberg limit photon number bound mean resource phase reference frame Lahti Miyadera Loveridge
n7718  site:arxiv.org discrimination optimal success probability phase reference states bosonic particle number simultaneous reference frame programmable measurements Fourier sine state 2025 2026
n7719  site:arxiv.org "phase reference" coherent states discrimination auxiliary state optimal coherent phase reference discrimination finite energy 2025
n7720  site:arxiv.org optimal measurement under number conservation reference apparatus precision quantum Fisher information sine qubit superselection laws Wigner Araki Yanase reference size lower mean energy
n7721  site:arxiv.org coherent phase state sine wave optimal phase estimation Heisenberg bound mean photon number Holevo Berry Hall conditions number distribution
~~~
