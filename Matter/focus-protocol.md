# 25A follow-up · Can the camera alone test the kinetic law?

28 December 2026 UTC · Input 5a750b422b256f143dedf0dbd39f0c675a96260d. The [first protocol](free-protocol.md) included a known quadratic phase as a control. It exposed both alternatives. The following is exploratory and uses the same constructed examples. Keep the primary rejection rule unchanged.

**Search before extending.** Spectral phase compensation and the Fourier limit are standard. Sorokin, Tempea and Brabec, [JOSA B 17, 146 (2000), abstract and second theorem as described there](https://doi.org/10.1364/JOSAB.17.000146), use temporal rms chirp to assess pulse compression. Sośnicki and Karpiński, [Opt. Express 26, 31307 (2018), Fig. 1](https://arxiv.org/pdf/1803.04392), use a dispersive chirp and time lens in a different conjugate variable. [Al-Hashimi and Wiese, Eq. 2.7](https://arxiv.org/pdf/0907.5178) already gives the width after free flight for an arbitrary initial correlation. These suffice for a phase-compensation test. What can such a width guarantee for the *uncompensated* state and what if the camera clips the wings? No claim of priority. Partial access to journal texts and citation histories. Web search except m54 scholarly, including forward searches by exact title, authors and physical equivalents.

**Frozen check.** Keep the unit central Gaussian, set $t=1$, imprint $+k^2/2$ using an independent phase plate. Compare ordinary, both periodic alternatives and cubic and quartic controls. Standard centered variance 0.25. Test that the mean squared location around the expected target minus 0.25 agrees with the weighted squared velocity discrepancy to $10^{-8}$ by FFT and spectral integration. Reverse the plate sign as a control. Store power and second moments for full images and for windows of radii 2, 4 and 8. Check how much the convex alternative can hide from a cropped measurement. A 0.1% bound on missing power alone must not be presumed to bound the missed second moment. No new significance tests.

~~~text
m51  "chirp scan" pulse duration second moment group delay dispersion phase retrieval nonquadratic chirp minimum RMS pulse broadened
m51  "rms" pulse duration "quadratic" "group delay" weighted average spectral phase minimum compressed chirp variance spectral phase reconstruction
m52  "group delay" residual variance "quadratic phase" laser pulse rms pulse duration dispersion chirp derivative spectral phase rms minimization analytical pulse length
m52  site:arxiv.org rms temporal pulse length compressor optimal spectral phase quadratic residual group delay dispersion Fourier pulse chirp scan
m53  site:arxiv.org chirped Gaussian wave packet spatial broadening spreading arbitrary dispersion law velocity measurements tomography phase matter waves evolution
m53  site:arxiv.org free space chirp quadratic phase dispersion pulse variance covariance second moment temporal width optimum group delay compression spectral phase two chirps
m54  site:arxiv.org measuring dispersion group velocity from chirp pulse width scan rms bandwidth residual spectral phase rms optimal pulse compression Gaussian Poincare overlap
m55  site:arxiv.org bound spectral phase "group delay" variance Strehl pulse fidelity dispersion gaussian Poincaré inequality quadratic correction temporal width pulse quality
m55  "pulse compression" "rms duration" group delay quadratic chirp scan variance optimal dispersion prism rms minimization phase retrieval
m56  site:arxiv.org Hermite gaussian phase gradient chirp residual variance gaussian Poincare quantum wave fidelity dispersion certification angle difference characteristic function variance quantum speed limit Mandelstam Tamm
m57  "Measurement of the root-mean-square width and the root-mean-square chirp" dispersion optics paper chirp pulse rms pdf DOI
m57  "group delay" "rms duration" pulse laser variance group delay variance transform limited time bandwidth product phase intensity Fourier domain derivative pulse length minimum
m58  site:arxiv.org "group delay" "rms duration" minimum Fourier limited rms phase pulse formula quadratic chirp temporal variance Fourier duration time bandwidth product
m58  site:arxiv.org pulse width root mean square chirp variance group delay Fourier limited phase second moment time pulse compression pulse duration ultrafast variance spectral phase
m59  "Sorokin" "Tempea" "chirp" rms duration theorem variance group delay "pulse" measurement 2000 spectral phase 2002
m59  site:arxiv.org "Sorokin" "Tempea" "pulse duration" root mean square chirp 2000 group delay rms width formula spectral phase
m59  "group delay" "rms chirp" temporal pulse compression quadratic phase Sorokin time bandwidth root mean square equation
~~~
