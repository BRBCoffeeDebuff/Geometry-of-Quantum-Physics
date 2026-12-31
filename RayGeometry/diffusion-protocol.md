# 34X · Can a random motion of intensities give a definite record?

29 December 2026 UTC · [Source 1507fa0](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1507fa0df24145c22eba0fd28ecda77de0ea43cb)

**Smallest claim.** On each finite simplex of detector intensities take a continuous-path, time-homogeneous Markov diffusion with continuous coefficients, empty coordinates staying empty. Require that grouping any equivalent channels gives the same law as evolving the grouped shares for the same time, without changing the physical selection clock. Is there a nontrivial candidate? Does it lead to a single vertex in finite time with the desired frequencies? Can a wave carrying those instantaneous shares still be read through ordinary recombination if the selection is interrupted? First try keeping phases fixed. Then allow arbitrary hidden phases, including correlations with the path. Distinguish hidden dynamics from recorded measurements.

## Prior work

* [Nagaoka, Theorems 7.2–7.3, Eqs. 7.25 and 7.31](https://arxiv.org/pdf/2310.13237#page=17) already characterizes the Fisher co-metric by consistency under surjections. [Neutral Wright–Fisher generator, Eq. 1](https://arxiv.org/pdf/1208.5087#page=3) gives the corresponding diffusion. [Pearle, Eq. 6 and pp. 8–9](https://arxiv.org/pdf/quant-ph/0611211#page=9) describes gambler's ruin, its continuum version and the choice of diffusion. Treat those steps as prior.
* [Bin Li, Eqs. 12–14 and Lemma 18](https://doi.org/10.20944/preprints202508.2056.v1), unreviewed preprint of 28 August 2025, explicitly proposes neutral Wright–Fisher absorption of apparatus shares to obtain the Born weights in a boundary model. Use the stated covariance in Eq. 12. Examine its logic separately from any particular microscopic interpretation. Do not attribute the extra interrupted-wave readout or grouping premise to that author. A search by DOI and model terms found the posted version. No claim of a complete citation census.
* [Simon, Bužek and Gisin, Eqs. 1–3](https://arxiv.org/pdf/quant-ph/0102125#page=3) explain why equivalent density matrices must remain equivalent for standard remote preparations. [Bassi, Dürr and Hinrichs, Theorems 1–2](https://arxiv.org/pdf/1303.4284#page=2) constrain Markov wavefunction diffusions and linear master equations. [Finite-time reduction](https://arxiv.org/abs/quant-ph/0503231), [26P and 26Q](../Fields/adaptive.md) and [26R](../Fields/chords.md) cover nearby time-dependent and record models. Prior results do not authorize assuming that every hidden share is an observable port population.
* Searched stochastic reduction, finite collapse, population dynamics, Fisher geometry, invariant covariances, preparation equivalence and subsequent collapse models. Selected papers and preprints. No priority claim.

## Fixed tests

Use a binary equal-frequency wave with real positive amplitudes. Prepare either (A) equal mixtures of the shares $x$ and $1-x$ in the first port, or (B) the balanced plus wave with probability $2\sqrt{x(1-x)}$, otherwise an even mixture of definite ports. They have the same density operator. Keep all attempts. Interrupt at a fixed preassigned time and test the plus output of a balanced recombination. Every linear quantum channel and every fixed linear classical wave evolution predicts identical averages between the two ensembles with an appropriate intensity or probability readout. Check a conventional dephasing example.

Use $x=.05$ and dimensionless time .25 in units where the two-channel variance rate is $x(1-x)$ at the start. Hold out .01, .2 and the balanced input, several interruption times, equality, zero and no diffusion. Check permutation symmetry without full grouping and an alternative monitor if the proposed law fails. Compare two independent computations of the transient coherence with convergence within $10^{-5}$ for the primary contrast. Check absorption times and normalization. Use a single predeclared contrast with .003 absolute bias in the difference and .01 one-sided risk per law. Identify what a disagreement would actually reject.

## Search ledger

~~~text
n7878  Wright Fisher diffusion spontaneous collapse quantum measurement Born rule Pearle gambler ruin simplex probabilities no signaling finite time collapse
n7879  Fisher Rao metric Brownian simplex state reduction measurement diffusion quantum probability amplitudes natural metric Born probability Wright-Fisher diffusion no signalling
n7880  quantum state reduction stochastic probabilities simplex covariance Pearle Omnes Wright Fisher diffusion decoherence signalling master equation gambler ruin
n7881  characterization Wright Fisher diffusion lumpability consistency under projection coarse graining neutral drift Fleming Viot measure valued stochastic partitions uniqueness
n7882  quantum collapse no-signaling nonlinear stochastic differential equation diffusion constraints density matrix Born martingale finite time reduction interrupted interference
n7883  "Wright-Fisher" "collapse" Born rule quantum state reduction simplex stochastic wave function continuous collapse model Pearle
n7884  quantum state collapse "Wright-Fisher" process stochastic state reduction measurement quantum probability simplex diffusion model state vector reduction absorption time
n7885  site:arxiv.org pearle gambler ruin collapse finite time stochastic quantum state diffusion no faster signalling p(1-p) stochastic models hitting Born rule
n7886  site:arxiv.org quantum state reduction martingales finite time collapse noise signalling populations diffusion coefficients stochastic Born Pearle Omnes density matrices
n7887  site:arxiv.org aggregation property Wright Fisher diffusion characterization distribution simplex preserving lumping alleles exchangeable flows bridge Fleming Viot merging types consistency
n7888  site:arxiv.org Fisher information metric characterization Wright Fisher diffusion Cencov invariance splitting Markov kernel simplex co-metric geometric dynamics population
n7889  site:arxiv.org no signalling continuous stochastic quantum trajectories collapse finite time Gisin stochastic Schrödinger equations nonlinear constraints simplex diffusion hits
n7890  site:arxiv.org quantum probabilities diffusion simplex probability reduction absorbing boundary stochastic Schrödinger covariance reduction Omnes selection probability time collapse
n7891  "Wright–Fisher" "Born" quantum model measurement apparatus quantum state diffusion collapse hidden p_i simplex 2026 detector time
n7892  "finite time" collapse "Pearle" no-signalling gambler’s ruin Wright-Fisher linear evolution density matrix populations interference stochastic reduction diffusion
n7893  site:arxiv.org no signaling stochastic collapse Gisin Percival Bassi Ferialdi linear density matrices decoherence rates martingale quantum constraint
n7894  "Wright-Fisher" group consistency characterization covariance alleles merge generator Fleming Viot characterization neutral resampling independent types aggregation consistency theorem
n7895  site:arxiv.org "Wright-Fisher" "Born rule" probability simplex absorbing martingale dynamics gambler's ruin quantum no signalling
n7896  site:arxiv.org stochastic collapse martingale probability generator dephasing measurement speed probabilities density matrix Born rule no signalling constant coherence rate
n7897  "preprints202508.2056" quantum published Wright-Fisher revised measurement diffusion 2026
n7898  "Pearle" "Wright-Fisher" collapse Born rule stochastic nonlinear diffusion signaling identification quantum measurement
n7899  "covariance" "aggregation" simplex probability Fisher metric grouping Markov maps Cencov characterization bilinear forms invariant cometric simultaneous partition uniqueness statistics
n7900  site:arxiv.org cometric Fisher metric invariant covariance sufficient statistics characterization Cencov inverse Fisher metric pushforward Markov maps simplex Ay Jost
n7901  site:arxiv.org gambler's ruin finite time Born rule nonlinearity signaling first passage time Gisin reduction Brownian simplex qubit dephasing dynamics
n7902  site:arxiv.org general stochastic Schroedinger dynamics no signaling linearity covariance Gisin Lindblad diffusive unravelings ensembles Bassi collapse constraint
n7903  "Fisher co-metric" invariance covariance characterization probability simplex statistic invariance Čencov Nagaoka coarse graining
n7904  "Fisher co-metric" Markov characterization Nagaoka Theorem arxiv natural covariance statistics p pushforward invariance
n7905  "Stochastic dynamical reduction theories and superluminal communication" probability solution Markovian equation Ghirardi Pearle condition variance 1990
~~~
