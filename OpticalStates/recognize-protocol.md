# 39U · Recognizing one photon of the matched pulse

29 December 2026 UTC · [Source 1b93e0a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1b93e0acca68f6d44fc489b0e75bdcb8c40f4749) · [Reading an amplitude](matched.md)

## Prior results

* [Lvovsky and Shapiro, published study, Eqs. (8)–(10)](https://arxiv.org/pdf/quant-ph/0109057#page=3) give the quadrature distribution for a mixture of vacuum and one photon. [Earlier homodyne tomography](https://arxiv.org/pdf/quant-ph/0101051#page=3) and [a later experimental conditioning example, p. 6](https://www.science.org/doi/pdf/10.1126/sciadv.aba4508?download=true#page=6) compare the vacuum and one-photon quadratures. The likelihood test on a single ideal reading already occurs in [26E](../Fields/local.md). [38M](ceiling.md) uses a related tail inequality. These parts are established.
* [Audenaert et al., Lemma 1, quantum Neyman–Pearson](https://arxiv.org/pdf/0708.4282#page=7) supplies the positive part of a weighted difference. Its application here must respect the cost of accepting vacuum. A model diagonal in thermal occupation, such as [a photon-added thermal state, Eq. (17)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7516414/), need not apply to a displacement in one fixed direction. [Gaussian measurement optimization, manuscript](https://arxiv.org/abs/1805.08495) treats estimation with Gaussian states. The alternative here is non-Gaussian.
* The [26E literature review](../Fields/local-protocol.md) covers exact silence and general interval effects. Its power law concerns a different prepared photon. A single coupling discards much of the accessible field. Search included pointer translations, constrained optical hypothesis testing, homodyne and general measurements, thermal states, asymptotics and citations around the earlier experiments. Query 2 returned nothing. Public coverage incomplete. No priority claim.

## Fixed comparison

Retain the single Gaussian pointer, gate, unit cubic weight and mean blank radiation 10.5 of [39T](matched-check.md). Compare vacuum to exactly one photon in the normalized positive-frequency mode of the cubic coherent displacement. The source energy changes with that choice. The one-photon state need not be spatially or temporally compact. Keep all launches. There is no access to the outgoing field or a source flag. Test in turn a final position measurement and any final measurement of this same pointer, against an ideal sharp readout of the one field quadrature and a global mode counter.

Use a vacuum false-alarm cap $d=10^{-4}$. Include $10^{-2}$ and $10^{-6}$ as held-out checks. Seek a finite bound on the gain from a general measurement and the leading behavior at small $d$. Failure condition for position optimality is a feasible higher-power measurement at the same cap. Check a thermal basis calculation with a direct integration in the pointer position, vary the truncation and retain a diagonal-only control. Aim for a finite probability bracket narrower than $10^{-7}$ at the primary cap, with a tail argument independent of numerical convergence. Test loss, an orthogonal mode and zero coupling. Specify an instrument signature. Keep a yes/no record separate from a transfer of energy or action to the detector.

## Search log

~~~text
1 homodyne discrimination single photon Fock state vacuum optimal threshold false alarm Neyman Pearson optical measurements probability quadrature one photon vacuum
1 site:arxiv.org vacuum one photon homodyne Gaussian discrimination Fock states homodyne detector single rail discrimination vacuum single photon Gaussian optimal
2 site:arxiv.org discrimination single photon vacuum 'homodyne' vacuum Fock state Gaussian optimal discrimination threshold non-Gaussian photon number probability
2 site:arxiv.org quantum non demolition quadrature measurement Gaussian pointer binary discrimination single photon vacuum squeezed thermal quantum Neyman Pearson
3 site:arxiv.org quantum hypothesis testing displaced thermal state Fock basis quadrature Gaussian noise Helstrom operator binary Neyman Pearson continuous variable receiver POVM
3 site:arxiv.org Helstrom noisy pointer single photon vacuum discrimination quadrature QND ancilla pure Gaussian sensor Fock signal position mixture
4 site:arxiv.org optimum gaussian measurement discrimination fock states vacuum one photon single mode quadrature threshold theorem Takeoka
4 site:arxiv.org distinguish vacuum single photon homodyne discrimination optimal measurements false detection 2026
5 "quantum Neyman-Pearson" test binary hypothesis positive part lemma type I error density trace infinite Hilbert space asymmetric quantum hypothesis testing optical
5 site:arxiv.org quantum binary hypothesis testing Neyman Pearson variational expression positive part trace T asymmetric lemma
6 "photon added" discrimination squeezed thermal state from thermal states one photon vacuum POVM homodyne quantum hypothesis 2026
6 "photon-added thermal" Neyman Pearson threshold photodetection thermal states generalized likelihood relative density operator non-gaussian
7 site:arxiv.org quantum hypothesis testing quadrature dephasing channel Fock state discrimination one photon vacuum gaussian POVM measurements QND thermal density binary error false alarm
7 site:arxiv.org distinguishability vacuum single photon effect POVM Gaussian quadrature Go no-go photodetection homodyne Fock
8 site:arxiv.org "homodyne" "single-photon" error "vacuum" quadrature detection high quadrature optimizing detection Fock tomography vacuum projected one photon
8 site:arxiv.org one photon quadrature statistics homodyne vacuum mixture efficiency formula quadrature distribution Lvovsky
9 "quantum hypothesis testing" "small" false alarm probability likelihood ratio unbounded operator single shot one oscillator thermal state optical discrimination measurement Neyman Pearson Fock Robertson
9 optimum Neyman Pearson receiver coherent binary detection displacement thermally mixed Gaussian states measurement receiver operating characteristic Fock basis 2026
10 photon added thermal state vacuum discrimination ROC quantum test small false alarm logarithmic tails quadrature optimal noncommuting squeezed thermal states operator inequality single copy
10 site:arxiv.org squeezed thermal noncommuting quantum Neyman-Pearson test optical receiver operating characteristics single photon threshold quantum optimum
11 site:arxiv.org homodyne one photon distribution polynomial thermal Gaussian mode vacuum single photon conditional Gaussian wave function measurement quadrature measurement ancillary probe QND optimum binary log asymptotic
11 site:arxiv.org distribution photon quadrature Hermite Gaussian weak measurement displaced wavepacket probe kernel quantum mixture thermal coherent state position off diagonal density matrix pointer measurement likelihood
~~~
