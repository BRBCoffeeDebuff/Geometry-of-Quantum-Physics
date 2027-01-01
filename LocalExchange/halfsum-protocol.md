# 77O · Can an ordinary wave imitate the entire pair fringe, and can one more connection break the imitation?

1 January 2027 UTC · [Source 11b61b53](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/11b61b53bac0c429fe99398324854d4c8b207b7d) · [Plan](../RESEARCH_PLAN.md)

## Comparison

[77N](twolevels.md) matched eight rates with a fixed threshold and failed at 45 degrees. Test a continuous phase distribution or brightness distribution at one fixed loss. Keep the field ensemble independent of every switch. Require equality for all phases and the four admission rates. Then ask whether selecting half of each exit intensity for one extra setting could exclude **all** classical scalar nondecreasing responses without calibrating their shape. Test the ordered comparison of both single exits against the total and the half total. Look for the shortest equivalent apparatus.

## Prior results and search limits

* [Leifer, Example 4.6](https://arxiv.org/pdf/1409.1570#page=19), [Quanta](https://doi.org/10.12743/quanta.v3i1.22), presents the Kochen–Specker qubit construction using a cosine-weighted direction and a hemisphere response. A moving window on a circle is an older idea. [La Cour and Williamson, p. 2 and discussion of post-selection](https://arxiv.org/pdf/2004.08749#page=2), [Quantum](https://doi.org/10.22331/q-2020-10-26-350), model an amplitude threshold with stochastic fields. Keep **all** gates in this comparison. See [77N search](twolevels-protocol.md) on classical interference visibility and [77M](pairturn-protocol.md) on multi-photon phase cycling.
* [Bohmann et al., Eq. (4)](https://arxiv.org/pdf/1905.12645#page=2), [PRR](https://doi.org/10.1103/PhysRevResearch.1.033178) use monotone conditional responses to a single shared intensity. [Kovtoniuk et al., Eqs. (22)–(23)](https://arxiv.org/pdf/2601.13869#page=4), [PRA 2026](https://doi.org/10.1103/pknl-24xd) vary efficiency with a specified conversion law. Here two components may be arbitrarily correlated and a single device sees four different combinations. Check conversion dependence and imperfect matching.
* [60X](filters.md) and [60Y](angles-filter.md) used monotone scalar ordering on a two-counter three-axis experiment. See also [Larsson, Eqs. (40)–(42)](https://arxiv.org/pdf/1407.0363#page=25), [J. Phys. A](https://doi.org/10.1088/1751-8113/47/42/424003), on no enhancement. This is the same elementary ordering principle. The proposed change concerns one counter, the two outputs and one extra comparison of intensity. Search limited to accessible indexed records, no priority assertion.

## Before computing

Try a randomly signed unbalanced field with a fixed scalar threshold. Check absolute conditional intensities, moving window and phase averages separately. Compare an independent quantum propagation for a shared pair, single output readings and no-click probabilities. Use a uniform angle grid first, then refine the input distribution and independently estimate random sampling error. Seek uniform discrepancy below .0005 on a fine numerical grid and agreement of a distinct number calculation to $10^{-8}$. Seed 77015.

For a new fixed test choose one of the two exits, total, or partially transmitted total with equal probabilities on a locked gate. Success is a click on either individual setting or silence on either total setting. Test at most .5 under common monotone response and the indicated ordering of optical intensities. Use 30,000 scheduled attempts, .001 upper sampling risk and .001 calibration risk, .004 maximum conditional success bias. Target .95 power for one excitation per exit, both singles at effective transmission .92, full at .94 and dim total at .48 per path. Dark probability at most .01, at most .01 arbitrary replacement. Use recovery, fixed gate, independent calibration and all attempts as in 77K. Compare the matched .8 case even if it fails. Require coefficient margins for hard thresholds. Try a pulse-shape leak, nonmonotonicity or loss mismatch as a broken comparison. Account for the other decisions in the guide.

## Search log

~~~text
classical wave threshold detector exact reproduction biphoton NOON state interference double fringe random intensity arbitrary phase wave detector counterexample
coherent pulse threshold detector phase scanning bright light classical faking quantum interference correlations single arm Mach Zehnder NOON state super-resolution optical
detection threshold model classical hidden variables quantum optics efficiency random field intensity phase duality full visibility fringes phase doubling arbitrary response wave stochastic threshold measurement
quantum optics two-photon classical random phase super resolution interference threshold classical correlation double cosine phase shift random amplitudes all angles
site:arxiv.org "threshold" "detectors" classical model single photon interference Mach Zehnder conclusive detection stochastic electrodynamics intensity
NOON multiphoton interference classical randomized hidden variable amplitude threshold projection models postselection clicks power photodetector classical wave threshold precision
classical optical intensity threshold detector cosine squared Malus law hidden polarization angle probability density cos2theta interval Kochen Specker qubit models
"threshold" "Malus" classical detection cosine hidden variable random angle half-circle qubit hidden variables Kochen Specker extension quantum optics
"threshold detectors" classical light beam splitter attenuation inequalities threshold model anti coincidence randomized phase efficiency two photon response detector monotone
quantum optics nonclassicality inequality any monotone intensity response on-off detectors detector independent beam splitter half reference total intensity visibility photon bunching |1,1>
site:arxiv.org detecting nonclassical light nonlinear unknown monotone detector responses classical wave multiplexing nonlinearity inequality power splitter absence joint clicks
"phase" "threshold" classical model reproducing double frequency NOON state fringe exact cos2 random phase classical superresolution photodetectors hidden variable light
site:arxiv.org Leifer Kochen Specker qubit ontological model probability distribution Heaviside function Born cosine
classical cosine model hidden direction reproducing Malus law for linear polarization half circle Kochen Specker model PDF qubit Kochen specker original
"threshold" light interference threshold detectors classical light nonclassicality experiment bounds linear optics monotonic attenuator no click classical intensity Bohr quantum optics without detector calibration
single on off detector variable efficiencies "nonclassicality" monotone power dependence Jensen detection efficiencies interference compare single photon power detector dependence 2026
quantum optics classical field threshold classical models full phase fringe wave detector postselection La Cour phase detectors single photon
~~~
