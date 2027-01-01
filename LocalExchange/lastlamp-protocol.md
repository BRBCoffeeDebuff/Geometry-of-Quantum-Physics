# 78C · Can we use unequal thresholds without knowing which counter is least sensitive?

1 January 2027 UTC · [Source 035de651](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/035de6510a319c8df489c706a1590ec532a7a301) · [Plan](../RESEARCH_PLAN.md)

## Smallest extension

[78A](threeports.md) failed for three slightly different physical thresholds on an isotropic wave. Keep arbitrary brightness and shapes, but save the identity of each sole reporting lamp. Allow the three effective thresholds to vary with history before the uniform mixer is drawn, with one fixed but unknown physical receiver always at the highest threshold. Other thresholds may cross. Test whether the hardest receiver's sole reports and all coincidences obey a one-sided consequence of [78B](quietpair.md). Seek a componentwise bound with no numerical knowledge of the thresholds. Challenge the fixed-order condition by letting the hardest position change. Compare with random changes of the input control.

## Prior work

* [Detection-device-independent optical comparison, p. 2 around the joint probabilities](https://arxiv.org/pdf/1701.07640#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.118.163602), uses equal splitting and identical detectors, and considers asymmetric data in its supplement. [Threshold and fair sampling analysis](https://arxiv.org/pdf/0906.1539#page=1), [published](https://doi.org/10.1063/1.3109977), discusses how thresholding can bias observed correlations. This calculation pools no selected sample. The physical index is preserved even after routing. See [30O](../Absorption/shuffle-proof.md) on randomizing optical evidence of the setting and [78B](quietpair-protocol.md) on the response law.
* [Rubin, discussion at Fig. 2](https://arxiv.org/pdf/2107.02947#page=6), [Synthese](https://doi.org/10.1007/s11229-021-03276-4), describes the intersection-union test principle. [Zhang, Glancy and Knill, p. 7, Markov bound](https://arxiv.org/pdf/1108.2468#page=7), [PRA](https://doi.org/10.1103/PhysRevA.84.062118), give the conditional product test logic for experiments permitting memory. Both statistical tools are standard. Here the target is a path-action inequality in one apparatus. Reviewed measurement mismatch, threshold selection, randomized controls and statistics via open texts and indexed material. No priority claim.

## Comparison

For each physical receiver $j$ count three points if it reports alone, minus four on any multiple, zero otherwise. Test the existence of one fixed index with conditional expected score at most $18/23$ under ideal hardware. Allow a .001 conditional probability of arbitrary corruption per launch, with .001 overall calibration risk. For each candidate multiply factors $1+.01(score-18/23-.007)$ over 220,000 launches. Reject only if all three products are at least 1,000. Aim at .001 sampling risk and .95 power. Reference is one photon, .82 uniform end-to-end efficiency and the same fault budget. Also diagnose the effect of dissimilar efficiencies, but do not change the registered decision.

Compare by generating physical incoming matrices and fresh Haar optics, test small and large fixed differences, ties, threshold histories and random reorderings. Verify by comparing pointwise to common hardest cutoffs and by checking the predicted finite-sample power bound against multinomial simulations. Check identities within $10^{-9}$, seed 78003.

## Search log

~~~text
threshold photodetection identical thresholds efficiency mismatch optical detector unequal threshold random basis exchangeability weakest detector coincidence bounds single photon
site:arxiv.org mismatch detector efficiencies single photon random assignment lower bound efficiency sampling arbitrary incoming modes multi detector wave tests calibration equalization
site:arxiv.org threshold detectors single photon unequal detectors unfair sampling detection bias permutation symmetrizing Bell contextuality
site:arxiv.org click statistics unequal quantum efficiency unbalanced detector arrays detector independent coincidence nonclassical light click statistics
site:arxiv.org intersection union testing all components significance one sided least favourable unknown index hypothesis level alpha Berger
site:arxiv.org random dithering equalization physical threshold ratio photodetection bounded amplitude mismatch classical local hidden variables photon detection
site:arxiv.org experimental quantum nonclassicality test supermartingale linear inequality multiplicative test factors prediction based ratios conditional games p value Zhang Glancy Knill
intersection union test power level alpha Berger Hsu 1996 theorem component all tests simultaneous false rejection unknown nuisance
site:arxiv.org photon anti coincidence threshold detector random output symmetry unbalanced detectors rates multiple photon statistics mismatched efficiencies classicality limits
site:arxiv.org independent local wave detectors unequal threshold three ports geometry ideal intensity contextuality hardest detector upper bound singles multiple clicks
site:arxiv.org robustness postselection detection efficiencies classical field thresholds consistency test early detections unequal independent detection channels quantum optics
~~~
