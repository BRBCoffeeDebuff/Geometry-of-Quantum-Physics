# 78I · Can one fixed optical network supply all ten paths with enough probability to test parity?

1 January 2027 UTC · [Source 9729d797](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9729d797684abe465e1619c1b05a10556ae0e3c3) · [Plan](../RESEARCH_PLAN.md)

## Physical question

Keep [78G's seven settings, ten scored rays and addresses](samerow.md). Put an arbitrary fixed passive optical network upstream of ten separate taps. Only the downstream shutters or routing to the correct receiving devices change. A selected tap cannot be affected by other shutter states, including reflections or changes of phase and gate. The actual field through that tap may be arbitrary but is available to every setting in which it is used. Does this enforce row repeatability at an efficiency that could challenge the six-in-seven bound? Separate the passive optical limit from a hidden detector response. Try the exact projected photon law, both on the single preparation of 78G and as scaled effects on all inputs. Seek a tight construction. Contrast with an arbitrary classical relabeling of a fixed readout.

## Prior work and missing distinction

* [67V](twolamps-protocol.md) followed [Skrzypczyk and Cavalcanti](https://doi.org/10.1103/PhysRevA.92.022354), [Eqs. 6–9 and 18](https://arxiv.org/pdf/1502.04926#page=3), on compatibility of inefficient measurements with distinct projectors and setting guesses. The repeated rays and incomplete supports here matter. [Pellonpää, Theorem 1](https://arxiv.org/pdf/1308.3154#page=9), [J. Phys. A](https://doi.org/10.1088/1751-8113/47/5/052002), gives postprocessing for a rank-one parent. Loss makes the entire measurement more general. The support argument for its rank-one parts is elementary.
* [Ahnert and Payne, §III and Fig. 1](https://arxiv.org/pdf/quant-ph/0408011#page=2), [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.71.012330), implement optical positive operator measurements on polarization. Completion of a contraction by extra outputs is standard. Our question is the efficiency of insisting on ten specific simultaneous rows.
* [Hofmann, Fig. 1 and preceding paragraph](https://arxiv.org/pdf/2308.02086#page=2), [Optica Quantum](https://doi.org/10.1364/OPTICAQ.502468), puts five contexts in **sequence**, sharing paths that later interfere again. A bank of terminal taps cannot represent that architecture. Defer a separate test of sequential reuse. [78G's literature record](samerow-protocol.md) covers the parity proof and the distinction between matching a marginal and a physical signal. Searched joint measurements, Naimark implementations, loss and use of the same physical path. Open texts and indexes. No priority claim.

## Registered checks

Use the same normalized state proportional to $(0,1,-1,0)$, with a single input photon and no other incoming excitation. Count successes only for one mark at a selected supported output, never renormalize accepted transmissions. Check the same optical maps on unit-action classical waves. Allow unequal tap strengths and losses. Verify matrix inequalities by an exact rational certificate and independent orthogonal completion, test on held-out complex inputs and the basis vectors, and simulate label and blank probabilities. Arithmetic tolerance $10^{-8}$. Sampling limit six standard errors. Seed 78009. Include deliberate postselection, rerouting before the taps, nonpassive duplication and reinterpretation of a label using a setting. No additional experimental decision. If the passive ceiling already precludes [78G's rejection rule](samerow.md), quantify the shortfall and stop pursuing this architecture.

## Search log

~~~text
site:arxiv.org joint measurability N lossy incomplete rank one projective measurements efficiency distinct shared projectors parent measurement exact threshold
site:arxiv.org frame operator sum projectors optical multiport POVM single photon implementation weighted tight frame analysis Naimark dilation passive optics
site:arxiv.org joint measurement of rank one POVMs Pellonpaa post-processing smearing identical effects compatibility rank 1
site:arxiv.org incompatible measurements arbitrary loss joint measurability rank one projectors partial overlapping bases efficiency threshold steering Skrzypczyk Cavalcanti
site:arxiv.org contextuality experiment active choice single photon multiport simultaneous 18 rays path reuse detection loss implementation interferometer noncontextuality identical path passive optics
site:arxiv.org optical contextuality repeated measurement same ray operational equivalences physical implementation 18 rays single prism row Cabello fair sampling passive network
site:arxiv.org Kochen Specker compatibility loophole finite precision exact physical common observable optical implementation arbitrary precision hidden variable disturbances
site:arxiv.org noncontextuality simultaneous Naimark dilation fixed POVM measurement context optical switching losses passive beam splitters experimental test
site:arxiv.org 2026 projective simulability lossy arbitrary rank-one measurements postprocessing parent POVM incompatibility exact detection efficiencies rank-one
site:arxiv.org compatibility threshold loss repeated effect rank one nonprojective identical postprocessing optical measurement noncontextual restriction simultaneous measurability
~~~
