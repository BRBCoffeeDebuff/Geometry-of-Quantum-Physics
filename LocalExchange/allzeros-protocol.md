# 85A · Can a single rotation let every eligible mode go dark on its own schedule?

2 January 2027 UTC · [Source 386d7852](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/386d78528fdb0d10a01a7e793fecaeef826b7bbc) · [Plan](../RESEARCH_PLAN.md)

## Scope and priority

For a given uniform starting wave and gains, arm $i$ has a scheduled dark time $s_i=\arcsin\sqrt{X_i/p_i}$ if $X_i<p_i$. Seek a unitary rotation with no pairwise score comparisons that satisfies **all** these constraints if left running until $\pi/2$. Keep total norm one in the original ports and ray speed at most one, allowing access to the full classical initial amplitudes and the gains. Test separately whether the losing powers at the first contact are compatible with the same fixed sharp measurement.

* [Sassoli de Bianchi, Rules 1–2](https://arxiv.org/pdf/2612.07917#page=4) and [the other simplex selectors](../PhaseRouting/README.md) give the race. [74Q](turnclock.md) has the same schedule with a separate empty companion and a comparison in each arm. [74R](stopdelay.md) and [74S](unequalclock.md) examine first arrivals before a stop signal. [84Z](fastface.md) allows a path chosen after identifying the winner. This new test asks for simultaneous latent deadlines in the **same normalized wave**.
* Coherent cancellation by controlled phases is ordinary interference, see e.g. [the coherent absorption review](https://doi.org/10.1038/natrevmats.2017.64), [scattering framework](https://arxiv.org/pdf/1706.03694#page=2). A unitary null in one port conserves the whole wave and is different from absorption. [Pellonpää, Thm. 1](https://arxiv.org/pdf/1308.3154) and [84V](latebit.md) already constrain extra measurements with a sharp label. Searched coherent nulls, inactive channels, measurement refinement, race and simultaneous detection models. Partial literature coverage only. No originality claim for beam cancellation or the label/time formula.

## Predesign

Check exact and near ties, two, three, four and eight channels, and phase errors. Compare direct matrix propagation to the scheduled zeros and to a search for the first zero. Use $10^{-8}$ absolute state tolerance in reference runs. Test whether **any** wave giving all these potential contacts could also display its powers at the first contact for every gain. Prespecify the three-port pair $(.24,.75,.01)$ and $(.24,.01,.75)$. Count a joint event when port 1 is first, $\sin^2 T>.55$ and the measured power at port 2 exceeds .5 at contact. Allow .04 absolute power error. Retain all launches, count within independent simulations with fixed seeds, and compare to a control that plans only the winner. State any need for synchronized stops or phase calibration.

## Search log

~~~text
site:arxiv.org quantum amplitude comparison simultaneous zeros coherent cancellation first detection race phase matched hidden state Born rule simplex no sorting unitary geodesic
orthogonal completion prescribed entries initial velocity mode rotation normalized coherent wave fronts matched phase ancilla rotation zero signal geodesic detector
race measurement quantum Born fuse clock losing channels visible measurement supplementary information rank one postprocessing of measurement preparation conditional timing stopping
quantum hidden variable race independent hypothetical arrival times losing clocks stopping inhibition contextual measurement winner extra observable Kadri
site:arxiv.org joint measurement projective rank one quantum operations least disturbing channels classical records postprocessing refinement
"Born" "measurement" race first arrival detectors dynamics threshold continuity geometry common rotation hidden variables
site:arxiv.org coherence optical mode nulling coherent perfect absorption destructive interference cancellation beam splitter initial phases wave control
~~~
