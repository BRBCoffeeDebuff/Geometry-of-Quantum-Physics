# 75M · Can three interrupted measurements separate a speed-limited pure signal from one coupled to a partner?

1 January 2027 UTC · [Source 56ed3497](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/56ed3497d6fac71778a383a67614c60d1f89792d) · [Plan](../RESEARCH_PLAN.md)

## Literature and remaining claim

Use [75L](mixedturn.md) as a warning against combining separately valid pure-state decompositions. Ask whether three ordinary signed means alone, taken at separate times on fresh launches, give a finite gap between two models with the same limit on ray speed. Compare arbitrary mixtures of two-mode pure paths with a four-mode pure path observed through a fixed partial trace. This is a test of physical restrictions on the path, not a general dimension certification.

* [Wiseman and Vaccaro, Eqs. (5)–(6)](https://arxiv.org/pdf/quant-ph/0112115#page=2), [Phys. Rev. Lett. 87, 240402](https://doi.org/10.1103/PhysRevLett.87.240402), already emphasize that a valid representation at one time may be dynamically inconsistent. They treat continuously monitored open systems and steady ensembles. [Environment dimension through temporal correlations, §7](https://arxiv.org/pdf/2305.19175#page=9), [Quantum 8, 1224](https://doi.org/10.22331/q-2024-01-10-1224), uses sequences of interventions. Here the experiment ends at the first measurement.
* [Tóth and Pitrik, Def. 3](https://arxiv.org/pdf/2209.09925#page=7), [Quantum 7, 1143](https://doi.org/10.22331/q-2023-10-16-1143), and [later work on fidelities](https://arxiv.org/abs/2506.14523), preprint v7, address joint decompositions and transport costs. [Tóth and Petz](https://doi.org/10.1103/PhysRevA.87.032324) study optimized ensemble variances. A time cap on each realization and each segment is an additional assumption. For the Bures and ray-speed results see the [previous screen](mixedturn-protocol.md).
* Searches covered quantum control, physically realizable ensembles, energy constraints and dimension tests through later work. Selected public texts and bibliographic records. No claim of priority for a three-reading specialization.

## Register the physical comparison

Use $a=.30$, $\gamma=\arcsin a$, $k=\cos\gamma$. In units of the calibrated maximum ray speed one, allow four successive travel times $\pi/4,\gamma/2,\gamma/2,\pi/4$. The visible signal starts at the north pole and finishes at the south pole. At the three separate stops record $X,(X+Y)/\sqrt2,Y$ respectively. For their means $u,v,w$ use $S=u-\sqrt2 k v+w$. Seek a sharp bound on mixtures of arbitrary pure qubit waves under the same per-launch speed limits. Build a separate two-qubit unitary evolution through visible Bloch vectors $aX,0,aY$. Verify normalized generators, partial trace and speed. Compare to a free pure path when restrictions are removed. Allow .001 extra ray radian per segment and .001 Bloch radian endpoint error on each path in the robust comparison.

Use direct matrix exponentials and independent constrained optimization. Test near degeneracies, cap violations, held-out angles and random starts. Analytic examples within $10^{-8}$ and numerical maxima within $10^{-5}$ or record exceptions. The only prospective score uses 16,384 independent launches at each of the three stops, .003 probability error per binary setting beyond the angular budget, one-sided sampling risk .001 and 20,000 repetitions with seed 75013. Include every launch even if no response, log timing and subtract missed successes. The other parameter scans are diagnostics.

## Search log

~~~text
pure state ensembles trajectory speed caps versus open quantum speed limit three times Bures length physically realizable ensembles Wiseman Vaccaro mixed paths
physical realizability quantum ensembles multi-time sequence pure decompositions compatible gates speed fidelity optimal transport qubit ensemble
quantum Wasserstein distances via optimal transport pure state decompositions Wasserstein 2 Bures angle coupling distance state convex roof mixed states Toth Pitrik
quantum Fisher information convex roof variance joint decomposition several Hamiltonians equality conditions qubit many times metrological tradeoff
multiple time constraints restricted quantum speed limit pure path ensemble energy uncertainty coupling Uhlmann parallel lift qubit dynamics hidden environment
"quantum speed limit" "convex roof" "variance" average energy uncertainty mixed states decompositions optimality 2026
"simultaneous" "decomposition" Bures quantum fidelity multiple pair mixed states preserving distances quantum Jensen-Shannon optimal decomposition
detection memory dimension temporal dimension witnesses speed constrained trajectories purity measurement ensembles hidden systems intermediate states temporal witness
"Witnessing environment dimension" time temporal correlations instruments conditions theorem repeated intervention arxiv
quantum control speed limit certify dimension semi device independent witness state space dimension bounded Hamiltonian norm trajectory several time states measured qubit
"speed limit" "dimension witness" qubit unknown ancilla energy dynamics temporal measurement unitary purity quantum
Toth convex roof qubit variance 2013 theorem optimal inequality arxiv
upper bound quantum motion mixed qubit Bures geodesic purification saturation numerical examples Uhlmann time dependent Hamiltonian
~~~
