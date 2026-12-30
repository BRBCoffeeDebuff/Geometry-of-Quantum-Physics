# 53T · Can more pulses replace one independent clock?

30 December 2026 UTC · [Source e7b166b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e7b166b69556e11136dff89882ced73b64983a9a) · [Plan](../RESEARCH_PLAN.md)

## Test before calculation

Freeze the pure nine-tone preparation of [53S](twopulse.md). For $m$ pulses compare identical pure copies aligned to an outside reference with one unknown common time origin, averaged uniformly **once per train**. Give the reader a known independent reference with $d$ consecutive energies, no drive access and arbitrary joint effects commuting with total energy. Equal priors. Optimize the difference of acceptance probabilities. Does a finite clock suffice for certainty as the train grows? Compare a fresh random time on each pulse and a train of tones on only every second rung.

## Prior

* [Skotiniotis, Dür and Sekatski, Eqs. 21–25 and 38–40](https://arxiv.org/pdf/1705.07053#page=6), [published](https://doi.org/10.22331/q-2017-11-21-34), use the trace distance after twirling signal and reference. Eq. 23 gives the shifted square-root overlap for a two-term number superposition. This already supplies the two-level formula upon swapping signal and reference and tracking normalization. [The WAY theorem and asymmetry](https://doi.org/10.1088/1367-2630/15/1/013057) treats related discrimination constraints.
* [Gour and Spekkens, Theorem 7](https://arxiv.org/pdf/0711.0043#page=6), [published](https://doi.org/10.1088/1367-2630/10/3/033023), on gapless asymptotic reference interconversion. [Reference-frame review](https://doi.org/10.1103/RevModPhys.79.555) and [repeated drive sources](twopulse-protocol.md) already establish the symmetry and common-randomization issues. A coherence distance to the **nearest** diagonal state differs from the prescribed dephasing here.
* Public manuscript and abstract search, incomplete forward coverage. No claim for originality of the discrimination framework, pinching bounds or the rank-one secular equation. The task is the consequence for a bounded reader with many pulses, including the missing-frequency control and a finite example.

## Checks

Compare a direct total-energy average and eigenspectrum to a reduced scalar calculation. Use the nine-tone weights, one and two pulses in the independent check, then increase train length independently. Test a flat reference, the earlier sine choice, a one-level reference, a two-level signal with a missing intermediate frequency and a separately randomized reference. Require absolute agreement $10^{-9}$ or report failure. Retain the best universal bound even if finite optimization remains hard. Repeated tests must state explicitly which clocks are reset and whether the random phase is redrawn.

## Queries

~~~text
1 discrimination pure coherent state from phase randomized U1 twirl finite reference frame many copies bounded clock trace distance asymmetry resource theory
2 site:arxiv.org hypothesis testing symmetry invariant measurements group twirling indistinguishable clock resource frames discrimination finite reference states superselection U1
3 site:arxiv.org optimal reference states discriminate phase averaged laser mixture fixed phase photon number reference clock homodyne distinguish mixed coherent superselection Bartlett Rudolph Spekkens
4 site:arxiv.org trace distance pure state dephased diagonal eigenvalues majorization distribution probability concavity rank one difference maximum trace coherence
5 site:arxiv.org trace distance phase randomized photon source quantum reference leakage discrimination coherent pure versus phase randomized coherent state distinguishability
6 site:arxiv.org asymmetry many copies reference size discriminate coherent superposition from mixture macroscopic states reference frames photon number trace distance cosine
7 site:arxiv.org discriminate common phase copies vs independent copies superselection reference activation coherence distinguishability total charge measurement 2026
8 site:arxiv.org trace distance between pure bipartite state and dephased state disturbance negativity of quantumness positive eigenvalue Piani sum lambda concave probability distribution
9 site:arxiv.org quantum coherence 'dephased state' trace norm pure state Schur concavity unique positive eigenvalue bound
10 site:arxiv.org phase reference token finite U(1) Frameness state discrimination success distinguish coherent from incoherent state optical light phase averaged bounded size
11 site:arxiv.org asymptotic pure state asymmetry lattice probability gapless energy central limit U(1) asymmetry Marvian reference frames
12 site:arxiv.org optimal quantum phase reference visibility number particles discrimination interference coherent superpositions relative phase finite reference Fock state macroscopic mixture 2026
13 site:arxiv.org Piani entanglement of disturbance positive eigenvalue Schur concave square root probability diagonal superposition measurement disturbances trace norm sum
14 site:arxiv.org measurement induced trace distance disturbance pure state largest eigenvalue Schur concavity probability Piani Narasimhachar
15 site:arxiv.org distinguish quantum superposition from mixture finite phase reference optimal discrimination bounded energy coherent signal twirling single photon Helstrom Sekatski
16 site:arxiv.org 'disturbance' Piani 'Schur' pure states negativity entanglement ensemble single system disturbance trace distance entanglement of disturbance 2014 eigenvalue lemma probabilities
17 site:arxiv.org bounded reference phase discrimination symmetry resource theory discrimination advantage pure vs dephased Helstrom trace distance clock distinguishability many copies macroscopic superpositions coherent from mixture 2026
~~~
