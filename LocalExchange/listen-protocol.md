# 62R · Can a single dark port compare the spectra of the other two?

31 December 2026 UTC · [Source 96c5298e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/96c5298e4574116c7af4bd3868be075d292f2aa5) · [Plan](../RESEARCH_PLAN.md)

## Minimal claim and screen

In [62Q](unlit.md) use the equatorial trine. Keep one perpendicular preparation and one port readout. Seek an exact equality for an exponential average of that port's population in terms of the difference of the **other two** contact responses. Does zero imply equality of their measures even if the monitored arm itself differs? Bound the effect of capping the delay, quantify smoothing and loss of sensitivity, and compare with the fixed-time test.

* [Damanik, Gorodetski and Yessen, Parseval formula 29](https://arxiv.org/pdf/1403.7823#page=25) and [earlier time-averaged resolvent identity, pp. 4–5 and 10](https://arxiv.org/pdf/math-ph/0206025#page=5) turn exponentially weighted propagation into integrated squared resolvent elements. The matrix elimination and interference precedents are in the [62Q screen](unlit-protocol.md). The remaining point is the exact trine cancellation, operational weight, a finite stopping window and its limits. Searches spanned transport, transmission zeros, coupled reservoirs and interferometers. Open preprint references, selective access and citation tracing. No priority claim.

## Design fixed before calculation

Primary test in hopping units uses the first port with orthogonal input. Draw a delay with density $2y e^{-2yt}$, $y=1/16$. Score zero for a delay beyond 80 without discarding the trial. Count the entire first arm once otherwise. Compare $(0.5,0.5,0.5)$ and $(0.5,1.5,0.5)$, and unbalance **only** the first arm. Keep the other two equal under a hidden-mode change. Secondary scans of other broadenings and offsets are numerical diagnostics. Compare the result with [62P](junction.md) at fixed time 20. A large first-arm offset tests sensitivity.

Use independent energy quadrature on infinite lines and time integration from finite stars, separate wall, quadrature and delay errors. Test arbitrary small complex receiving matrices. Require the gap to the uncapped infinite prediction to be no larger than the omitted mass plus $10^{-8}$ after finite refinement and ideal identities within $10^{-9}$. Allocate 30,000 independent trials per primary configuration including the first-only change, use 0.004 absolute systematic bias per rate and 0.015 sampling tolerance. A one-sided lower bound above zero challenges the matched pair, subject to the specified trine calibration.

## Search log

~~~text
site:arxiv.org quantum dynamics time averaged transition probabilities Laplace transform Green functions Plancherel identity exponential time average Damanik Tcheremchantsev
site:arxiv.org quantum dynamical localization "Green" "time-averaged" Parseval resolvent matrix elements Laplace exponential quantum walk
site:arxiv.org Friedrichs emitter dark channel transmission Green function reservoirs difference interference spectral density multichannel Fano zeros trine
site:arxiv.org spectral densities detection difference environments two baths destructive interference quantum detector spectrometer matching dark port Green function transmission
site:arxiv.org tight binding Mach Zehnder arms Green function difference resolvents dark port transmission symmetry single photon transport parallel dots
site:arxiv.org "Parseval" "time-averaged" "Damanik" Green functions lower bounds quantum wavepacket spreading one dimensional discrete Schrödinger
site:arxiv.org exponential time average resolvent "Parseval" dynamical transport exponents outside probabilities Schrödinger Damanik spreading Green function 2026
site:arxiv.org "resolvent" "Parseval formula" discrete Schrödinger quantum dynamics lower bounds time averaged probabilities Tcheremchantsev
~~~
