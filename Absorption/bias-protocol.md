# 30T · Can local random costs repair the minimum?

28 December 2026 UTC · [Source f25e356](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f25e35628d866807f1894a8d95b3b19ffb395468) · [Two-line distance](routes-proof.md)

## Screen

Add a hidden real cost for choosing A instead of B in each gate. Draw the pair of costs once before setting choices, with the same joint distribution in all experiments. Allow arbitrary dependence and ties. Can the [30S](routes.md) minimum then reproduce independently prepared two-pulse statistics? First calibrate using widely separated gates. Prefer a finite observable inequality to reconstructing an unknown distribution.

* [Kadri, preprint](https://arxiv.org/abs/2612.10051), §§II–IV, treats an entire record as a candidate outcome and discusses measurements that cannot distinguish selection rules. Keep this as prior. This study uses one additive difference per gate and the transport costs of 30S. It does not supply a separate noise draw or a quantum weight for each complete history.
* [High Dimensional Inference with Random Maximum A-Posteriori Perturbations](https://arxiv.org/abs/1602.03571), Theorem 1 and Corollary 1, give sampling with independent Gumbel variables **per configuration**. [Lázaro-Gredilla et al., manuscript](https://arxiv.org/abs/2111.02458), p. 2 after the perturbation definition, distinguish local perturbations and interactions. [Khrennikov, Journal of Modern Optics](https://doi.org/10.1080/09500340.2012.656718), [§§3–4](https://arxiv.org/abs/1105.4269), discusses threshold calibration on continuous signals. These do not supply the required payment or an additive temporal cost law.
* [Quantum causal models, faithfulness and retrocausality](https://doi.org/10.1093/bjps/axw037), [§1](https://arxiv.org/abs/1506.08925), discusses whether observed independences require adjustment of hidden parameters. The question here is an explicit comparison across settings for a single fixed law, with [signal causality](routes-protocol.md) separately required. Searches included references and follow-up studies of threshold choices, random utilities, local perturbations and future boundary models. Some materials limited to abstracts or manuscripts. No priority claim.

## Fixed tests

* Keep both detector lines, closed blocks, fixed unit, exact minimum and dimensionless distance of 30S. Hidden costs add to the word cost in these same units. Use long distance 1.5 and short .25. With arbitrary local bias distribution compare the **short** probability of equal raw A bits at p = q = .50 against the sum of the **long** probability of two A bits at p = q = .15 and of two B destinations (zero A bits) at p = q = .85. Target a nonpositive difference in the model. Allow .002 absolute error on each p and q and .005 on each normalized distance, including the calibration settings. Check atoms and dependence, and explicitly break the fixed law assumption. If there is no separation, record that.
* For analytic calibration to exact independent records at all long-gap splits, compute the short-gap law independently by geometry and adaptive integration. Short sweep p=.55, q from 0 to 1 in .01 steps plus the 30S held-out settings. Check the unconditional first probability, equal halves, zero temporal cost, gap one, symmetry and large gap. Test arbitrary offsets by the four objectives, including discrete ties, and compare ideal short paired records and a seeded sample. Probability and integral target $10^{-8}$, Monte Carlo simultaneous 99% coverage. Retain all failed repairs.
* One planned test on 8,192 independent two-gate blocks. Choose one of the three settings uniformly. Score +1 on the specified short event, −1 on the corresponding long event in either long setting, zero otherwise. Use 614 or more points to challenge the fixed bias model with .02 adverse systematic mean error on each side. Require size below .005 and power above .95. Use the [30Q source and response](balance-proof.md) on both gates with separate source, splitter, time, dark, recovery and setting-isolation checks. Keep both flags and timestamps. No conditioning on single detections. Independent particles supply the same conventional comparison. All other runs are diagnostic.

## Search ledger


~~~text
m5636  perturb and MAP structured probability distribution low dimensional perturbations unary potentials Gumbel tricks independent random utility binary pair interaction random field Ising models correlations ferromagnetic FKG
m5637  association increasing functions independent random variables Harris inequality strict association common influence covariance lower bound continuous full support random offsets
m5638  two site ground state probability correlation random field Ising model zero temperature pair correlation random fields exact two sites antiferromagnet uniform random fields
m5639  local choices iid random utility perturbation minimum assignment two agents discrete interaction response copula identification threshold models full joint distribution binary outcomes correlated biases refusion
m5640  retrocausal model hidden interactions cancellation dependence no signalling fine tuning quantum causal faithfulness control interventions independent random costs two times Bell future settings Wharton
m5641  random threshold detector Born rule hidden random utility minimum histories two photons outcomes temporal independence detector calibration uniform field perturbation measurement statistics
m5642  random utility binary interaction Fréchet marginal distributions independent disturbances optimal deterministic policy local hidden variables Gumbel random perturbations statistical physics control settings correlations 2026
m5643  structured optimization low dimensional Gumbel perturb-and-MAP Hazan Jaakkola two-variable independent perturbations double stochastic random MAP assignments cannot recover Gibbs distribution binary
m5644  binary choice additive random utility two periods threshold identifying distribution joint response offsets uniform probabilities independence copula Sklar theorem continuous margins Nelsen
m5645  hidden variables entangled time input outcome no signalling Bell random local thresholds earlier unknown future measurement choice temporal influence 2026 constrained histories Marginal calibration
~~~
