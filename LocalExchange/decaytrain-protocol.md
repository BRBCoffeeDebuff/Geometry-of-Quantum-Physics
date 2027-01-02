# 67B · How small can the late tail be while the three earlier histories still match?

31 December 2026 UTC · [Source dae5502a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/dae5502abbdbc3218d27b894c42ec0d55d5ca101) · [Plan](../RESEARCH_PLAN.md)

## Screen

Keep the passive interferometer and three prefix comparisons of [67A](beforetail-protocol.md). Same normalized incident train at every setting, fixed first splitter $a$, fixed balanced final mixer. No tap in AB, and a common total tapped fraction $z$ in AC and BC. Permit arbitrary nonnegative input slot amplitudes and independent phases on the surviving arms at each slot. Adjacent input slots separated by one arm delay. Require identical selected complex histories through the last prompt slot. Optimize the ideal single-photon **mean disagreement**, without discarding late trials. Optimize both $a$ and $z$ within this family, with neither allowed to change within a train.

* [Berry and Wiseman, preprint Eqs. (9)–(10)](https://arxiv.org/pdf/quant-ph/0009117#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.85.5098), give a sine profile for phase estimation with adjacent-mode overlap. [Efficient coupling to an optical resonator, abstract and §2](https://arxiv.org/pdf/1309.6167#page=2), [NJP](https://doi.org/10.1088/1367-2630/15/12/123008), uses a temporal exponential chosen by time reversal. Neither objective requires three complex prefix equalities. The phase-shaping and active time-bin literature is recorded in [67A's screen](beforetail-protocol.md). Public later searches give no priority guarantee. The targeted contribution is a bound for this fixed architecture.

## Comparison set before optimizing

Use $n=2,3,4,8,16$ prompt slots, hold out $n=5,32$. Compare the uniform 67A profile and the normalized adjacent-overlap sine profile against the optimal admissible shape. Include the case $z=0$ and a vanishing transmitted arm. Seek a rigorous interval for the optimum narrower than .00002 by independent algebraic bounds, and check slot feasibility with a linear optimization over the powers. Propagate independent complex amplitudes and require pre-deadline matching and ideal score errors below $10^{-8}$. Retain any advantage too small to warrant a change.

Primary prediction uses the optimized **ideal-score** parameters at $n=3$, fixed before the noisy check. Include the 66W weights, .85 efficiency and .0001 dark probability per lamp in the entire primary gate. Allow .01 bias on mean disagreement with uniformly chosen rows, 30,000 trials, seed 67002. Test the local ceiling above .70. Report power separately for the uniform and optimized profiles. Retain all trials and a separate late-monitor field as in 67A.

## Search log

~~~text
site:arxiv.org optimize time bin amplitudes unbalanced interferometer edge effects finite pulse train visibility sine optimal single photon temporal amplitude overlap shift adjacent postselection
site:arxiv.org geometric pulses pulse shaping perfect destructive interference finite number time bins temporal mode matching quantum signal transmission beam splitter geometric waveform cavity delays
site:arxiv.org "geometric progression" time bins light interferometer uniform amplitudes maximum interference visibility shift temporal modes quantum metrology sine optimum
site:arxiv.org quantum temporal pulse shape exponentially decaying waveform Mach Zehnder time bin interference control phase maximum visibility photon state detection time delay
site:arxiv.org one photon interference arm delay unequal intensities path overlap time bins gain postselection 2026
site:arxiv.org optical pulse train time bin Bell loophole postselection high dimensional prepare exponentially shaped single photons shaping gated loss phase control
site:arxiv.org optimal state interferometric phase sine state finite basis Berry Wiseman photon phase shift overlap cosine maximum adjacency
site:arxiv.org geometric sequence time bin loop amplitude exponentially decaying pulse generation time multiplexed single photons loop interferometer
site:arxiv.org coherent perfect absorption exponentially rising pulse time reversed cavity mode matching interference cancellation quantum emitters
~~~
