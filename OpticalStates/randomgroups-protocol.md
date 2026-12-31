# 47A · Can a binary optical control expose misplaced energy without a bypass?

30 December 2026 UTC · [Source 526aba1](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/526aba1e64f1f0565ab463d39515bcc8df30465e) · [Plan](../RESEARCH_PLAN.md)

## Prior comparison

[46Z](phasewitness.md) finds a real resolution loss for two fixed circular patterns. Keep its conserved moving storage, calibrated uniform mean and local quarter turn. Replace the switch by a random partition and ordinary optical tests on opposite sides. Ask how well one pooled failure rate constrains total and misplaced energy independently of the number of receivers.

* [Lin, Moser and Chen, Lemma 26, Eq. (41)](https://arxiv.org/pdf/1711.03310#page=14) states the binary Plotkin bound and describes balanced columns. Use the classical pair count as established. [Single-pixel comparison](https://arxiv.org/abs/2210.01915) contrasts positive patterns with point scans under photon noise. I could access the abstract or snippets for the second comparison. Here the test changes the internal phase of a stored system. It does not assume a linear intensity signal.
* [Hofmann, Eq. (15)](https://arxiv.org/pdf/quant-ph/0409083#page=3), [PRL](https://doi.org/10.1103/PhysRevLett.94.160504), bounds process fidelity through complementary input bases. [A related speed-limit witness](https://arxiv.org/abs/2506.14526), [journal](https://doi.org/10.1103/bnrq-sp5w), uses distinguishability under a resource assumption. [46T, Eq. (1)](movingmean-proof.md) bounds moving energy on a pair and [46U, §5](anchorpaths-proof.md) already uses complementary binary groups to certify exact agreement. Reuse these results.
* The narrow issue here is **finite pooled probability error** when the label count grows. Can we obtain a dimension-independent bound with no coherent control arm or entangled reference? Compare ideal statistics with a mask-aware device, singleton scans, and [46Z's neighbor split](phasewitness-proof.md). This screen includes preprint versions and backward references. No priority inference.

## Registered comparisons

1. Sample a balanced partition and an opposite pair. Choose uniformly between baseline, shifting the first group, or shifting its complement. On the chosen pair sample the two ordinary input bases and test the corresponding target. Each launch yields pass or fail including loss. Unknown operations must be common, blind to this choice except for the trusted phase generator. Allow arbitrary motion in each conserved total. Bound mean absolute total and wrong-location error. Compare stationary and general constants, odd and even sizes, randomized binary and singleton groups, direct addressing with a clock and failure when the setting leaks.
2. Independently compute pair outcomes and direct matrix propagation. Check partition counting and analytic predictions to $10^{-9}$ on small sizes including held-out 7. For 49 use exact counting or justified sampling with a separate error. Test a failed alternative, complementary shifts and noncommuting order.
3. Preselect the [46Z](phasewitness-proof.md) stationary neighbor example, 49 paths with .20 misplaced. Compare balanced random groups, singleton versus remainder and a coherent clock applied to the intended body alone. Estimate the required trials for independent runs, .0002 absolute probability bias each model, family error .01 per direction divided by three. Also check sensitivity to the whole class of 20% misplacement. Distinguish a device-specific test from a uniform lower bound. No physical data.

## Queries

~~~text
1 random subsets test aggregate energies binary masks probability separate two elements optimal balanced cut Plotkin bound error correcting codes group testing nonnegative signals
2 site:arxiv.org binary masks single pixel camera Hadamard measurements complementary patterns intensity energy imaging subset quantum sensing
3 site:arxiv.org balanced partitions average pairwise Hamming distance binary codes Plotkin bound equidistant codes simplex random partition
4 site:arxiv.org random hash quantum speed limit Hamiltonian verification local energy constraint device prepare measure dimension witness interferometry coherent Ramsey measurements
5 site:arxiv.org random binary amplitude masks local energy interferometric quantum imaging random control integrated intensity moving target verification
6 site:arxiv.org Hofmann complementary bases fidelity quantum gates process entanglement fidelity 2005 error bound
7 site:arxiv.org weak flip codes Plotkin bound column minimum distance later work equidistant balanced codes 2025 2026
8 site:arxiv.org single pixel imaging Hadamard complementary measurements pair balanced design compressed sensing spatial phase energy
~~~
