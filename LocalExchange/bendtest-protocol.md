# 84H · Can varying the spacing stabilize the comparison and reduce the required band?

2 January 2027 UTC · [Source 19830bfe](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/19830bfeee29f08767e158c524eff13bc4a73d41) · [Plan](../RESEARCH_PLAN.md)

## Prior and scope

Keep the continuous reciprocal transfer model of [84G](threecalibrations.md). Replace the fixed ratios by equally **spaced** triples with one end fixed at either edge of the band. Read the magnitude ratio and compare the phases of the two adjacent reversal ratios. Ask for a uniform bound modulo a real scale and a clock shift. Check the remaining constant phase using the [84F](returnlines.md) product.

* Snedden, Walsh and Jamison, [Optics Express 23 (2015) 8507–18](https://doi.org/10.1364/OE.23.008507), [manuscript](https://arxiv.org/pdf/1501.04864#page=4), Fig. 1, discussion immediately before Eq. (5) on p. 4 and Eq. (6). They give **exactly** the span condition $\omega_U-\omega_L\ge 2\omega_L$ for overlap when using the nonlinear fields alone. They also discuss changing the reference. Their instrument reconstructs the carrier phase of a pulse through nonlinear mixing. Here the unknown is a gate coordinate, the observable a collection of signed transfers through uncalibrated reciprocal lines. Credit the bandwidth principle to prior work.
* Boros, Páles and Volkmann, [Aequationes Math. (2000)](https://doi.org/10.1007/s000100050155), [review of Eq. (1) and main stability result](https://portal.mardi4nfdi.de/wiki/On_stability_for_the_Jensen_equation_on_intervals). The real full midpoint equation has sharp stability constant one with respect to some Jensen solution. Here the data are circular, the allowed intervals touch an endpoint, and we compare to the particular chord. We give the elementary bound directly.
* [Shearing interferometry](https://pubmed.ncbi.nlm.nih.gov/20548356/) and [previous screen](threecalibrations-protocol.md) address related relative phase ambiguities. Searched subsequent work by topic, titles and identifiers. Access included selected papers, abstracts and review statements. No priority claim.

## Design before simulation

Use $[1,3]$, an exact retarded half-order comparator, raw, advanced, a rapidly varying scale from the previous failure, and small and large phase curvature. Check the continuum proof separately from meshes with 64, 256 and 4,096 intervals. Test disjoint folded and ordinary translations on grids from 1 to 2.9 and the limiting coincidence at 3 by comparing the **full** signed transfer tables after rephasing the unknown gate. Constrain real gate values between zero and one. Verify cancellations to $10^{-9}$. Design errors are 0.01 for log reversal magnitude and 0.02 radians for each combined phase. Reject if a preselected residual exceeds its total calibrated bound. Use a redesigned held-out conversion away from a 2 or 3 ratio. Check loss of reciprocal phase separately from loss of band overlap. Compare ordinary real wave evolution under the same converter. No detector clicks inferred.

## Search log

~~~text
spectral shearing interferometry multiple shears relative phases pulse retrieval absolute carrier envelope phase ambiguity finite band octave difference frequency
site:arxiv.org frequency comb f-2f carrier envelope offset f3f two thirds octave multiple phase retrieval difference generation carrier envelope harmonic overlap
site:arxiv.org pulse reconstruction real field overlap sum frequency difference frequency carrier envelope phase bandwidth absolute phase dispersive
"carrier-envelope" "third" overlap sum frequency and difference frequency bandwidth three times frequency real pulse reconstruction phase spectrum
"Jensen" stability Jensen functional equation on a bounded interval best constant Boros Pales Volkmann
site:arxiv.org second difference phase retrieval linear ambiguity pulse spectral phase shear self referencing SPIDER dispersion
"Revealing carrier-envelope phase" FROG SFG DFG bandwidth interferometry phase retrieval 2024 2025 cites
"Stability of the Jensen equation on intervals" Boros Theorem interval epsilon
spectral shearing reciprocal reflection modulator transfer spectral phase closure absolute phase signed harmonics gain phase differentiation wave modulation gate
"Revealing Carrier-Envelope Phase" frequency mixing DOI published interference frequency resolved optical gating
site:arxiv.org Boros Pales Volkmann stability Jensen equation interval Theorem 1 sharp constant Borowiecki
site:arxiv.org "ReD-FROG" 2025 THz carrier-envelope phase SFG DFG absolute phase CEP techniques reference Snedden
site:arxiv.org nonlinear photonics complete phase retrieval carrier envelope 2026 frequency resolved optical gating "Snedden"
"On stability for the Jensen equation on intervals" "Boros" DOI Results Math 2000
site:arxiv.org "Sharp stability constants" "weighted mean" Jensen Borowiecki
"10.1364/OE.23.008507" "phase" DFG 2024 electric pulse nonlinear frequency spectrogram carrier envelope CEP later work cites Snedden
~~~
