# 80O · Can one extra bit replace modest average information?

1 January 2027 UTC · [Source 030a5ac5](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/030a5ac567e2a9a6d343ad3d2b62299f2985db9b) · [Plan](../RESEARCH_PLAN.md)

## Prior work and precise target

Limit [80N](memoryangle.md) to an extra message chosen from $M$ possibilities in each trial, with the existing arrow available at both ends. The input and old arrow are jointly known to the encoder. The decoder has only the arrow, a message and randomness independent of the preparation given the arrow. Require the same hard movement cap, and ask for the maximum probability of a negative final sign on return to the preparation. Include shared randomness in the analysis and do not require a herald.

* [Kostina and Verdú, IEEE Trans. Inf. Theory (2012)](https://doi.org/10.1109/TIT.2012.2186786), [Theorem 8, Eqs. (61)–(63) and Remark 5](https://arxiv.org/pdf/1102.3944#page=6), give a finite covering converse. Here the regions at each height are arcs. A single configuration might simultaneously attain every height bound. Regular spacing is standard circle geometry.
* [Renner, Tavakoli and Quintino, PRL (2023)](https://doi.org/10.1103/PhysRevLett.130.120801), [supplement Theorem 1](https://arxiv.org/pdf/2207.02244#page=7), give a two-bit qubit simulation. Later [Schlösser and Kleinmann, abstract](https://arxiv.org/abs/2603.01255) and [Escrig et al., abstract](https://arxiv.org/abs/2607.23645) examine finite preparations and one-bit approximations, respectively. These last two are 2026 manuscripts. Only the abstract was available for the latter during the check. Their targets differ. Our decoder starts with a correlated continuous arrow and obeys a spatial constraint on that sphere.
* Searched phase quantization, sphere covering, communication and finite representations. No exact calculation of this one-score comparison surfaced in the sample. The union bound and equally spaced construction are prior methods. No priority claim.

## Registered comparisons

Use the same projective benchmark of one third negative. Test the candidate sharp bound $E\min(1,M p_L(t))$ using the arcs in 80N. Compare no message, a bit, three and more choices, including a dense menu. Check both cap endpoints, target inversions, distorted and coincident directions, decoder randomization, and whether an achieving rule works for aligned and perpendicular inputs individually. Show explicitly why a finite alphabet and a bound on average information give different answers.

Use seed 80015. Integrate in both height and azimuth. Independently count sign changes with actual direction vectors, at least 200,000 trials and .006 tolerance. Check discrete optimal covering by exhaustive enumeration on small circles, then a held-out 41° and seven choices. A higher probability at the same cap and alphabet would refute the converse. Consider a calibrated one-bit cap of 45° with total probability bias at most .006, 30,000 independent launches and rejection at 9,390 or more negatives. This tests a narrow model constraint.

## Search log

~~~text
single qubit simulation hidden variable transmission 1 bit sign response angular cap preparation and measurement classical simulation finite messages Montina causal memory cost
site:arxiv.org classical simulation qubit "one bit" hidden Bloch vector prepare and measure classical cost finite messages shared randomness protocols 2025 Schlösser Kleinmann
site:arxiv.org universal scalar quantization fixed number output directions circle source circular distortion covering maximum probability interval union equal spacing angular error
site:arxiv.org phase quantization equal arcs beamforming one bit codebook circle outage minimum angle phase uniform distribution wireless outage angular sectors
site:arxiv.org rate-distortion finite blocklength excess distortion probability sphere covering union bound Kostina Verdu concentric sphere uniform circle
site:arxiv.org quantum classical simulation hidden variables "Kochen-Specker model" communication 2 bits shared randomness simulation classical qubit prepare and measure Renner
site:arxiv.org classical simulation universal ontological qubit hidden variables extra memory capacity bounded prior knowledge classical message number lower bound 2026
site:arxiv.org "communication" random access code optimal qubit simulation classical signal hemisphere probability direction cos angle spherical caps communication complexity memory
site:arxiv.org uniform circle quantization geodesic optimal quantizers regular polygon arc distortion equal spacing circle measures
site:arxiv.org best M points on circle probability union arcs spherical cap coverage probability coding theorem optimal one shot covering
site:arxiv.org nonuniform distribution quantized direction channel feedback codebook wireless spherical cap union probability Grassmann beamforming bound
site:arxiv.org qubit measurement simulation memory bound prepare and measure classical hidden variable partial information single bit geometric hidden state communication cost 2026
~~~
