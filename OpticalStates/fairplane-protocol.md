# 58I · Can one unbiased port turn a plane into whole readings?

31 December 2026 UTC · [Source d975cfc](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d975cfcbc6611f29f0f332d7887cdb088d1a0eb3) · [Plan](../RESEARCH_PLAN.md)

## Minimal claim

Replace the fixed linear action measurement excluded in [58E–H](betweenticks.md). A preparation is a complex plane of dimension $r$ in $m$ modes. The current continuous readings are diagonal entries of its orthogonal projector. Change one row amplitude by a real positive factor and reorthonormalize. Require only that the updated port's conditional mean reading is unchanged given the full past and chosen port. Do these operations force the determinant law for the terminal records? When are records actually terminal? What does calibration error cost? Keep the power definition, normalization and noise as **physical assumptions**. No discrete record is drawn to drive the plane.

## Screen

- [Lyons, Publ. Math. IHÉS 98 (2003), Eqs. 6.1–6.2](https://arxiv.org/pdf/math/0204325#page=18) gives conditioning a determinantal law on inclusion or absence of one coordinate. [Chen & Eldan, arXiv:2203.04163, §2.1.1](https://arxiv.org/pdf/2203.04163#page=10) localize an existing measure by coordinate revelation. These establish the probability framework. Seek what a single mean constraint forces under finite row gains.
- [Bauer & Bernard, PRA 84 (2011), Eq. 3 and subsequent convergence argument](https://arxiv.org/pdf/1106.4953#page=2) treat discrete Bayesian updates for quantum nondemolition monitoring, starting with quantum probe probabilities. [Piccitto, Rossini & Russomanno, EPJ B 97 (2024), Eqs. 14–17](https://arxiv.org/pdf/2402.06597#page=3) propagate a Slater matrix with diagonal random gains and QR under continuous monitoring. [Li, Zhong & Yu, JPCM 37 (2025), p. 3](https://arxiv.org/pdf/2503.21427#page=3) review weak measurements with supplied Kraus operators. Treat the trajectories and known collapse probabilities as prior. Compare the direction of inference and state exactly when the proposed noise is a standard probe.
- Checked public web, accessible arXiv papers, recent related work and [58A](wholeframe-protocol.md). No comprehensive citation index. No priority asserted.

## Tests

Use the tetrahedron and a held-out asymmetric complex plane, plus a higher rank. Choose reciprocal amplitude gains 2 and 1/2. Compute the sign probabilities from the local unbiasedness condition. Direct row scaling and QR drive the dynamics. Independently compare the one-step drift of every maximal minor, exact enumeration for short sequences and finite-run concentration or sampling with explicit uncertainty. Try state-independent noise, skipping ports, concurrent gain changes and no gain. Reject a purported universal law by any admissible drift or nonterminal example. Tolerance $10^{-9}$ in small matrix identities. Account separately for approaching vertices, rounding, physical work, elapsed clock and the absolute unit.

## Queries

~~~text
1 site:arxiv.org local occupation measurements free fermions Slater determinant QR update site weak measurement local density quantum trajectory projective filter monitored fermions
2 site:arxiv.org fermion Gaussian weak measurements Born rule diagonal nonunitary evolution local occupations Kraus projection QR continuous measurement random circuit
3 site:arxiv.org projective determinantal point processes external field single site martingale sampling weighted matroid stochastic localization entropic independence
4 site:arxiv.org martingale stochastic localization determinantal process rank one external field measures discrete cube sampling one coordinate distribution covariance Eldan
5 site:arxiv.org Born rule martingale conservation weak measurements probabilities collapse measurement weak binary outcomes diagonal POVM posterior quantum trajectories
6 site:arxiv.org unbiased local reweighting row scaling projection leverage score sampling volume sampling determinantal point process martingale resparsification conditional gain
7 site:arxiv.org martingale quantum filter Born rule continuous nondemolition measurement convergence Bauer Bernard repeated quantum non demolition Bayesian updates collapse martingales weak measurement
8 site:arxiv.org monitoring occupation free fermion QR local measurement stochastic localization determinantal projection processes martingale probability Slater updating one site state
9 site:arxiv.org quantum measurement mean preservation forces Born probabilities martingale unbiased collapse local uncertainty Lüders instrument 2026
~~~
