# 83U · Can a second reference counter replace the tap and test even a weak binary signal?

2 January 2027 UTC · [Source d6544ddf](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d6544ddf05afad3938abb067a10ce8375b67c5e3) · [Plan](../RESEARCH_PLAN.md)

## Predeclared comparison

Use the 14% signal case in [83T](halfsample.md). Keep the local channel, splitter at $\alpha=1/5$ and dark-port yes/no test on return launches, removing the bright tap. On direct launches split the reference into two counters. Keep a tag on the signal, a bit for one quiet reference arm and one for both quiet. Tune the arm split for the same square-root overlap that appeared in [83R](pairlabel.md). Test if a common signal report and returned beam could have produced the data. Ask whether the ideal test survives arbitrarily small but positive signal sensitivity. Do not assign a trusted sensitivity to the uncalibrated signal counter for soundness.

## Prior results

* [Horoshko et al., Eqs. (8)–(10)](https://arxiv.org/pdf/1906.09664#page=3), [published](https://doi.org/10.1103/PhysRevA.100.053831), give the heralded state for an inefficient on/off detector on a two-mode squeezed pair and its attenuation. [Bohmann et al., Eq. (4)](https://arxiv.org/pdf/1905.12645#page=2), [published](https://doi.org/10.1103/PhysRevResearch.1.033178), use no-click covariance to exclude classical light. Conditional anti-correlation and heralding are established tools. Detecting nonclassical conditional light alone would not certify our unknown source.
* [Berry and Lvovsky, Eqs. (7)–(10)](https://arxiv.org/pdf/1004.2245#page=3), [published](https://doi.org/10.1103/PhysRevLett.105.203601), use a common loss channel to limit photon-source improvement. [Frigerio et al., Definition 1](https://arxiv.org/pdf/2005.00046#page=2), preprint version, study conditional nonclassicality of Gaussian states. Here the alternative operation need only return a beam that interferes with the reference. Ask about its joint realization with the label, with no restriction to Gaussian states, no single-photon truncation and nonzero dark errors.
* [83S](twoceilings-protocol.md) covers the classical no-click curve, joint extensions and detector boundary. Here the two no-click effects are measured together on the direct reference, not on separate ensembles after the channel. Searches include later work and citations, with incomplete access. No priority claim.

## Fixed tests

Try to stay below 100,000 trials per arrangement, with conditional 1% total size. Compare with the 50 million per setting in 83T, noting the different readout. Preselect a geometric squeeze ratio $1/4$, reference sensitivity 90%, signal sensitivity 14% in the power model, minimum return sensitivity 90% on nonvacuum, and independent false rates of $10^{-5}$. Calculate sensitivity at 5%, at zero and at 90%, and vary the reference split, loss, bright contamination and device phase. Include $x=0.1,1/2,2/3$ as alternate examples. Require $10^{-8}$ agreement between converged sums, direct splitter evolution and analytic formulas. Include a separable heralded source and compatible joint states as controls. Count every attempt. Where a conditional statement is used, turn it into joint frequencies with measured denominators and explicit uncertainty.

## Search log

~~~text
"heralded" "photon-added thermal" nonclassicality two-mode squeezed conditional photon click no-click covariance on-off criterion detectors loss Mandel
"heralded single photons" "no-click" non-classicality covariance two-mode squeezed vacuum correlation threshold detector efficiency g2 thermal heralding conditional anti-bunching Grangier
"click" "heralded" nonclassicality "no-click" inequalities single-photon added thermal states probability covariance Jensen attenuation two-mode squeezed 2026
site:arxiv.org "conditional" "photon-added thermal states" "no-click" nonclassicality detection attenuation Kowtoniuk single photon threshold
"entanglement" "steering" conditional single mode nonclassicality heralded single photon two-mode squeezed beam splitter verification conditional statistics measurement incompatibility vacuum
"conditional nonclassicality" "entanglement" source heralding optical beams single mode steerability P nonclassicality conditional measurements clicks photon counting
"steering of nonclassicality" quantum optics conditional output states entanglement criterion coherence single photon heralding Gaussian states
"heralded" "beam splitter" nonclassicality under loss inequalities threshold detectors measurement incompatibility steering phase conjugator entanglement vacuum output benchmark optical
"loss" "heralded" single photon state not output of attenuation lower bound quantum efficiency photon sources two attenuation settings detector criterion click nonclassicality
"quantum efficiency" "single-photon" lower bound efficiency attenuation cannot loss process no-click two detectors single photon Berry Lvovsky irreducible distribution
"nonclassicality" "no-click" photon-added thermal states variable efficiency attenuation bound deconvolution quantum efficiency quantum non-Gaussianity beam splitter
"heralded" "incompatible" heterodyne photodetection phase conjugation squeezed channel two mode squeezed beam splitter benchmark conditioning
site:arxiv.org "Thermal-difference states of light" heralded photons no click negative P nonclassicality quantum efficiency generating function
site:arxiv.org "nonclassicality" "heralded" "photons" "click" antibunching conditional states click counting threshold anti-correlation Hanbury Brown Twiss ideal efficiency
site:arxiv.org "single-photon sources" "quantum efficiency" attenuator inverse loss no-go theorem photon loss under linear optics Berry Lvovsky quantum efficiency
site:arxiv.org "Steering" "nonclassicality" conditional quantum optical states weak strong nonclassical steering Frigerio Gaussian P photon projection
site:arxiv.org "conditional" nonclassicality entanglement counterexample "steering" nonclassical photon correlations purity vacuum detectors
site:arxiv.org "heralded" "nonclassicality" "no-click" anticorrelation photon added thermal photon heralding on off detectors single photon verification
site:arxiv.org "nonclassicality" HBT no-click probabilities "photon-added thermal" antibunching beam splitter inequality low efficiencies classical
"Grangier" "anticipating" heralded photon anticorrelation Hanbury Brown Twiss quantum optics inequality signal conditional detection 1986 ordering
"conditional" "quantum efficiency" "optical efficiency" vacuum probability nonclassicality loss irreducible single photon HBT bound
"incompatible" "phase conjugation" optical photon heralding "incompatibility witness" threshold conditional state click anticorrelation beam splitter quantum measurement verification
"Heralded" single-photon "quantum efficiency" photons HBT pair click probabilities lower bound preparation optical loss state efficiency three detectors single photon quantum non-Gaussian
"estimation" "photon efficiency" single photon detector attenuation on-off "quantum efficiency" state efficiency lower bound Berry Lvovsky single photons no-click criterion
"vacuum" "HBT" two settings measurement universal lower bound efficiency attenuation photon source state efficiency optical Gaussian channel
"joint measurability" "channel" beam splitter full measurement incompatibility entanglement conditional heralding loss optical click beam splitter no click test heralded efficiency
"two-mode squeezed" "conditional nonclassicality" witness entanglement steering untrusted photodetector beam splitter incompatible benchmark
site:arxiv.org "heralded" "no-click" HBT beam splitter anti-correlation single photon witness efficiency balanced unbalanced antibunching SPDC
"measurement incompatibility" threshold detector "quantum efficiency" loss heterodyne photon counting two-mode squeezed beam splitter on-off click
"quantum efficiency" "state efficiency" witness pure-loss output bound optical loss invertible photon number heralded state single-photon proof detectors
~~~
