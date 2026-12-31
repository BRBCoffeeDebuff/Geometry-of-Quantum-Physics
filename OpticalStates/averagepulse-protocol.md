# 57B · Can independent copies defeat arbitrary pulse noise?

31 December 2026 UTC · [Source 4c2e527](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4c2e527d861bd097c0fb685b25c071157fda1275) · [Plan](../RESEARCH_PLAN.md)

## Question

Adopt the passive protocol below for $n$ phase-aligned independent copies of a pulse and a fresh independent Gaussian blank. Its output is $Y=\sum_i X_i/n+\sqrt{1-1/n}\,G$ with blank $G\sim N(0,I_m)$. Require this rule for every coordinate accessible to the reader. On pulse trials each $X_i$ can have **any** distribution with calibrated mean and trace of covariance. The reader may assign a count using an arbitrary conditional law on $Y$. Does the ordinary coherent count rate of [57A](copyblank.md) survive? Seek a finite threshold based only on calibrated moments and a separate limit with weaker assumptions. State where the proposal assumes the underlying coordinates really follow passive optical transformations.

## Overlap and limits

* [Andersen et al., Eqs. 4, 6 and 7](https://arxiv.org/pdf/quant-ph/0508178#page=3) ([PRA Rapid Communication](https://doi.org/10.1103/PhysRevA.72.060301)) already give this circuit, its unity mean gain and $1/n$ reduction of excess Gaussian noise. A two-copy version was demonstrated. [Zhao and Chiribella, purification discussion](https://arxiv.org/pdf/1701.04602#page=4) ([PRA](https://doi.org/10.1103/PhysRevA.95.042303)) and [phase-insensitive distillation](https://arxiv.org/abs/2409.05974) consider related optimization questions. The circuit and improvement of noise power are prior work.
* [Gaussian equivalence, Theorem 1](https://arxiv.org/pdf/1111.5057#page=17) ([PRA](https://doi.org/10.1103/PhysRevA.86.012103)) and the [detector negativity experiment](https://arxiv.org/pdf/2101.03509#page=2) ([PRL](https://doi.org/10.1103/PhysRevLett.126.043601)) clarify the distinction between Gaussian state processing and a positive response for a non-Gaussian detector. [56R](extralight-protocol.md) and [57A](copyblank-protocol.md) review Gaussian testing and optical comparison. The new application asks for a finite count-probability exclusion allowing even singular or pulse-dependent input laws and only first and second moment calibration. Standard convolution, normal likelihood ordering and variance scaling will be taken as known. No priority claim from selected public results.

## Comparison and adverse tests

Use the 0.04 blank mean and unit coherent pulse at 80% efficiency with at-least-two as the primary event. Keep every gate. For two real coordinates require mean norm two and trace two in blank units in the ideal case. Test calibrated uncertainty before recommending an apparatus. Compare a direct integral and a distinct sampling method, target $10^{-7}$ absolute error on resolved probabilities and six standard errors for simulated frequencies. Include the variance-preserving two-point counterexample, a rare large input, shared fluctuations, a mismatched blank and an unobserved input route. Vary copy number and check errors separately. Give both a direct coherent prediction and an imperfect-source bound under standard quantum rules.

## Queries

~~~text
1 continuous variable purification coherent states combining N noisy copies passive optical N splitter attenuate restore original amplitude collective excess noise suppressed
2 site:arxiv.org purification coherent states linear optics independent copies N copies attenuation noisy coherent state Gaussian Andersen
3 site:arxiv.org averaging many copies mixed quantum states purification unknown arbitrary nonGaussian noise concentration recover coherent signal optical attenuation
4 site:arxiv.org passive linear optical network purification coherent states noise suppression temporal averaging coherent states residual excess 1/N non-gaussian
5 site:arxiv.org optical distillation non gaussian noise purification coherence harmonics arithmetic mean purification N input states noisy coherent
6 site:arxiv.org classical simulation of photon counting Gaussian hidden variables classical fields coherent state purification averaging no-go photon detection
7 site:arxiv.org coherent states purification linear optics generic displacement noise unknown amplitude N copies independent identical distribution arbitrary classical fluctuations Filip Sabuncu Andersen deterministic attenuation
8 site:arxiv.org passive linear optical purification non Gaussian states coherent superreplication distillable coherence quantum central limit gaussification thermal attenuation N copies
9 site:arxiv.org Gaussian relative entropy contraction average of iid variables entropy power inequality scaling symmetric normalized sum convergence monotonicity Barron Shlyakhtenko
10 Gaussian smoothing convolution arbitrary location mixture centered distribution onto gaussian noise total variation bound variance dimension independent W2 Gaussian smoothing kernel
11 site:arxiv.org distilling coherent states N copies finite covariance phase-insensitive mean energy distance vacuum trace distance photon counting
12 site:arxiv.org verify coherent states fidelity witness first moments quadrature energy error displacement vacuum projection quantum continuous variables bound heterodyne
13 site:arxiv.org Gaussian differential privacy testing ROC two normals unequal variance exact noncentral chi square likelihood ratio receiver operating characteristic
14 site:arxiv.org central limit Gaussian mollification second order test function distribution adding small noise bounded Hessian Taylor covariance total variation distance smoothing shift
15 site:arxiv.org activation positive Wigner coherent states passive linear optics measurement negativity photon detection Gaussian hidden model preparation weak pulse test
16 site:arxiv.org direct experimental certification quantum non gaussian character Wigner function negativity single photon detectors coherent state thermal noise Fiurasek
17 site:arxiv.org quantum enhanced detection witness detector Wigner negativity coherent probes testing gaussian detector discrimination limits linear optical experiment
18 site:arxiv.org noncontextual coherent states homodyne measurements preparation equivalent perfect predictability operational equivalence quantum gaussian subtheory classical Liouville model
~~~
