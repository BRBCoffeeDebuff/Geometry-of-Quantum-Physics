# 50F · Can a few trines replace the half-turn chain?

30 December 2026 UTC · [Source 56e7868](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/56e78686ac7d46f4e240a8ce45845c5db633983f) · [Plan](../RESEARCH_PLAN.md)

## Comparison to freeze

Keep the [50E resource model](separatecut-proof.md). Test the weight $c$ of classical-only branches on the mixed input. A decoder seeing all settings achieves $c=1/16$ for the whole family. Can a fixed finite list of settings require strictly less classical weight for separated readers? Use a regular trine of local axes with permutations as reference triples. Try replacing one site by the next axis and cycling through all three such replacements. Use two trines offset by 30 degrees to cover unlucky alignment with the hidden record. Include finite probabilities of forbidden signs. No conditioning away inconvenient trials.

## Prior work

[Broadcast steering, Eq. 49](https://arxiv.org/pdf/2111.06358#page=16) ([published](https://doi.org/10.21468/SciPostPhysCore.6.2.028)) gives precisely the form of conditional nonsignalling relevant to the classical component under input transposition. [Tan et al., Fig. 1 and Eq. 2](https://arxiv.org/pdf/1612.01618#page=2) ([published](https://doi.org/10.1103/PhysRevLett.118.130403)) estimate a local fraction using a finite bipartite chain. [Vidick, Theorem 4.2 and its context](https://arxiv.org/pdf/2103.02468#page=17) ([published](https://doi.org/10.1063/5.0056512)) treat approximate synchrony of quantum strategies. Here one side is a trusted input and the three readers can have any conditional nonsignalling table, with no tensor model imposed on that part. The sought bound combines the angular exclusion of a hidden state with tests on repeated axes. See also [50E's search](separatecut-protocol.md). Indexed search and related references are incomplete. No priority claim.

## Failure tests

Check the trine effect and mixed probabilities by direct Kraus matrices within $10^{-10}$. Check the needed event inequalities by linear programs over arbitrary conditional boxes, including imperfect agreement. Remove marginal constraints and omit the second origin as controls. Report failure if an allowed table defeats the proposed inequality or the upper bound cannot beat $1/16$ at the ideal rates. Separate a mathematical witness from an affordable test. Estimate noise tolerance before optimizing a trial design. No experimental data.

## Queries

~~~text
1 quantitative chained steering inequality robust nonzero local fraction nearly perfect correlations finite grid hidden nonsignalling subensemble conditional states broadcast steering
2 site:arxiv.org robust near-synchronous correlations nonsignaling agreement triangle inequality self-testing synchronous games Vidick approximate projective measurements consistency
3 site:arxiv.org Bell chained inequalities lower local fraction error finite settings experimental statistical test exact upper local content fraction measurements EPR2 quantum experiments
4 site:arxiv.org broadcast steering inequality local hidden state non signalling assemblage weight witnesses entanglement loss finite robustness hidden state subensemble 2026
5 site:arxiv.org robust triangle inequality chained Bell correlation distances nonsignalling local fraction random setting Bennett communication imperfect basis local content 2025 2026
6 site:arxiv.org broadcast steering inequality tripartite steering weight nonsignaling broadcast steering certification steering robustness 2025 2026
7 site:arxiv.org broadcast steering chained Bell inequalities local content fraction steering weight three observers measure prepare classical simulation qubit channel
8 site:arxiv.org multipartite broadcast steering weight demonstrations upper bound nonsignaling LHS model conditional response entanglement single qubit steering 2026
~~~
