# 90S · Can meters with finite range close the bright-pulse loophole?

2 January 2027 UTC · [Source bde4bf49](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/bde4bf495666d718f038fa1b97b80198050a8c46) · [Plan](../RESEARCH_PLAN.md)

## Smallest question

Can [90R](earlyfringe.md) retain its three observations without a separate upper limit on the strength or mean of the source? Identify which detector ranges suffice to evaluate its capped comparison. Challenge it with clipped readings, bright bursts and adaptive pulse preparation.

## Screen

* [Sperling et al., journal article and manuscript](https://www.nist.gov/publications/detector-independent-verification-quantum-light), [Eqs. (2), (6), (7)](https://arxiv.org/pdf/1701.07640#page=2) derive a multinomial covariance test for multiplexed detectors. The forward literature includes [Krishnaswamy et al., preprint, Eqs. (5)–(10)](https://arxiv.org/pdf/2603.06237#page=2) with moment and photocount matrices. These concern statistical detection laws. Here the input can change on every gate and a clipped calorimetric reading must bound actual energy. A receiver that simply stops reporting bright events is different.
* [Gill, Statistical Science, discussion on p. 5 of the manuscript](https://arxiv.org/pdf/1207.5103#page=5) points back to the martingale version of Hoeffding's inequality for sequential randomized settings. We use this standard method only. [67P](brightest.md) already caps the largest meter and requires a total budget. The remaining question concerns independently saturating instruments on the two parts of a final energy balance and on the interference setting. This targeted screen found no exact protocol and cannot establish priority.

## Fixed comparison

Use a shutter, a whole-pulse setting and the normalized analyzer of 90R with independent uniform choices after source commitment. Classical early uptake cannot exceed either its early supply or final uptake. No moment assumption on incoming energy. Assume faithful hard clipping and complete collection. Test both a store with no intrinsic upper bound and a unit store. Use energy unit one, cap the early credit at one. Compare the one-photon example of 90R including an empty fraction, phase noise and missing observations. Reserve $a=.21,.72$ to test generality. Seek worst cases just at saturation and far above. Independent check by optimizing with interval endpoints of latent readings. Tolerance $10^{-9}$, seed 90019.

One proposed rejection at 150000 launches, one-sided risk .005 and .008 maximum positive systematic error in the difference of arm means. Use a fixed horizon and a conditional range bound. No claim about the distribution of errors in real calorimeters. A proof must work for every launch and every intensity. Numerical passes alone are insufficient.

## Search log

~~~text
nonclassicality test light saturating detector clipping photon number resolution bounded intensities nonclassical inequality saturation Sperling multiplexed
optical energy pulse calorimeter wave particle duality saturating readout clipping classical pulse interference inequality
site:arxiv.org detector saturation model independent nonclassicality bounded observable click counting Sperling unbalanced detector response
site:arxiv.org continuous variable QKD saturation attack large pulses energy test clipping saturation detectors
site:arxiv.org finite statistics adaptive memory Bell trials Bentkus Hoeffding Gill supermartingale randomized inputs noniid
~~~
