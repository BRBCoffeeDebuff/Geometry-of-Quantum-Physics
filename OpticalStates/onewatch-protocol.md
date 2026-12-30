# 45U · Can one trusted on/off rate replace the brightness budget?

30 December 2026 UTC · [Source 825db80](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/825db80ef0105569ef70c9cf9ff38ad649549023) · [Plan](../RESEARCH_PLAN.md)

## Prior work

Use a fourth randomly selected route, after preparation, sending the pulse to one trusted on/off monitor instead of the two counters. Retain [45T](pulsebudget-proof.md) on the other three routes. Test whether one monitor probability $M$ can replace any peak or mean calibration for arbitrary labelled mixtures of coherent pulses. A label may reach both counters before the setting but may not alter the monitor calibration. Compare with a simultaneous tap and with using only the trusted detector.

* [Experimental reconstruction of photon statistics, PRL, Eq. (1)](https://doi.org/10.1103/PhysRevLett.95.063602) already uses off probabilities at varied efficiencies. [New J. Phys. 23, 123046, Eqs. (26)–(27)](https://doi.org/10.1088/1367-2630/ac40cc) rules out a general nonclassicality certificate from one on/off probability at a single setting. [Tight inequalities for nonclassicality of measurement statistics, PRA, Eq. (2)](https://doi.org/10.1103/PhysRevA.109.053710) uses a coherent-state supremum to bound linear combinations of observed probabilities. This is the general method of comparison. Here we allow arbitrary prior detector correlations and arbitrary responses to the known local probes in three other routes.
* [Quantum non-Gaussianity criteria based on vacuum probabilities, NJP, preprint p. 3](https://arxiv.org/pdf/2107.09380#page=3) ([DOI](https://doi.org/10.1088/1367-2630/ac0b03)) describes the relation of splitter measurements to vacuum probabilities of original and attenuated states and the older nonclassicality tests. Use that comparison as a simplicity benchmark. See the [mixture screen](pulsebudget-protocol.md) and [two-counter screen](separate-protocol.md). Search extended to detector-independent criteria, calibration and subsequent optical work, some sources available as abstracts or preprint only. No priority claim.

## Pre-computation choices

1. Try a calibrated effective efficiency near .1, including a safe lower bound .09. Characterize an entire response envelope valid at *every* pulse strength. Seek a linear inequality involving $r,C,M$ by a clipped-intensity bound and a direct joint optimization. Keep a record of failures at high power, with correlated detector memory and when the monitor is bypassed. Allow a finite phase alphabet. Target a short proof or a finite certificate.
2. Use the [same references](separate-record.csv) on main routes. On the monitor route count all launches including silence. Compare one photon, 1% pairs, dark probability .0002, .002 systematic error per mean, a coherent input at 3.8, and at least one extreme randomized schedule. Check an independent number sum, a finite mixture optimization or direct operator bounds and a bright-tail control. Target $10^{-8}$ for converged identities. Compare phase and monitor settings before fixing **one** prospective decision, both one-sided risks below .01. Include a control with two attenuations using a single trusted detector. Distinguish less calibration from less total apparatus.

## Queries

~~~text
1 site:arxiv.org optical source intensity monitor on off measurement attenuation passive photon statistics detector no click probability calibration unknown source average photon number
2 site:arxiv.org photon number statistics on off measurements variable efficiency vacuum probability coherent states single click attenuation Rossi Paris Zambra detector reconstruction
3 site:arxiv.org nonclassicality single photon source witness click probability vacuum probability attenuator monitor trusted coherent light mixtures HBT detector independent
4 site:arxiv.org nonclassicality arbitrary multimode coherent fields threshold detector efficiency unbalanced beam splitter no click classical bound vacuum after losses Jensen
5 site:arxiv.org energy monitor power tap on off detector device independent energy test coherent source local untrusted detectors intensity fluctuating passive calibration optical
6 site:arxiv.org classical photon statistics no click after attenuation criterion nonclassical non Gaussian depth vacuum probability Lachman Filip Jaromir Fiurasek 2026
7 site:arxiv.org test nonclassicality classical bound one variable attenuation on-off detector probability no click coherent states measurement minimal
8 site:arxiv.org semi device independent photon source measurement energy trusted monitor coherent classical source randomized routing local correlated measurement dark clicks
9 site:arxiv.org quantum measurement device independent nonclassicality probe click vacuum probability original attenuated state efficient loss classical mixtures 2025 2026
10 site:arxiv.org no click probability nonclassicality test single on off detector light shielding arbitrary correlated detectors two attenuation levels classicality Klyshko Jensen inequality
11 site:arxiv.org source monitoring trusted photodetector measurement tap photon number bound photonic experiment intensity fluctuating quantum sensing threshold only photon statistics
12 site:arxiv.org nonclassicality classical inequality vacuum after attenuation nonclassical states witness click statistics calibrated transmittance coherent vacuum Fiurasek 2025 2026
13 site:arxiv.org one trusted detector and untrusted detectors nonclassical light classical source Poisson intensity bound semi device independent single photon spatial splitting nonclassicality witness
14 site:arxiv.org upper bounds photon number from click statistics detector efficiency energy constraint quantum optics unknown source on-off detection reconstruction moment bounds
~~~
