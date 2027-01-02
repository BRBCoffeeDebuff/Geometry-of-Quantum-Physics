# 66G · A pulse, an equal wait and a quarter left

[Index](README.md) · [Prior work and test design](holdpulse-protocol.md) · [Program](holdpulse.py) · [Data](holdpulse-data.csv) · [Steps](holdpulse-steps.csv) · [Scan](holdpulse-scan.csv) · [Trials](holdpulse-trials.csv) · [Replay](README.md#replay)

Send a pulse for one second, then leave the receiver alone for one more second. With one fixed resonance the most that can still be inside is **one quarter of the input**. Seconds here set a ratio. A pair of nanoseconds works the same way if the coupling is rescaled.

Why only a quarter? A weak link lets the energy stay, but makes the chamber hard to fill. A strong link makes filling easy, but releases the energy quickly. If the chamber keeps a fraction $x$ over a second, even the best one-second pulse fills it by at most $1-x$. The product peaks when both fractions are one half.

![The rising pulse leaves a quarter inside at the dashed line. Reversing phase at equal incident action empties it by the end of the drive.](holdpulse.png)

In this example all the light eventually returns to the line. A distant reader can collect what comes out late without opening the chamber to look. The late fraction falls to **zero** if we reverse the wave halfway through its incident action. A power meter on the input sees exactly the same curve. The receiver adds wave amplitudes over time before we square them.

## Geometry and conventional dynamics

Use the [standard one-port model](holdpulse-protocol.md) in a frame rotating at the carrier. The normalized field $f$ has units of inverse square root time, $a$ is the stored amplitude, $\kappa$ is the amplitude decay rate, and $\Delta$ the angular detuning. The chamber is empty at time zero. Set $f=0$ outside $[0,L]$ and $\int |f|^2=1$.
$$
 \dot a=-(\kappa+i\Delta)a+\sqrt{2\kappa}\,f,\qquad
 y=f-\sqrt{2\kappa}\,a,\qquad
 \frac{d}{dt}|a|^2=|f|^2-|y|^2 .
$$
This last equality follows by expanding both squares. The late output fraction after a wait $D$ equals $|a(L+D)|^2$ for $\kappa>0$ by integration to infinity. Nothing is discarded. For zero coupling the chamber stays empty.

Integrate the equation once. The map from input to the stored amplitude is an inner product with the conjugate of $\sqrt{2\kappa}\exp[-(\kappa+i\Delta)(L-t)]$ on the write window. Call this conjugated template, divided by its norm, $v$. With $x=e^{-2\kappa L}$ and $r=D/L$,
$$
 p_D=(1-x)x^r|\langle v,f\rangle|^2 .
$$
The last factor is the squared cosine of an angle between **histories**, maximized by the familiar rising pulse with the matching phase. There is no shortening of a spacetime path. For $r>0$, differentiation gives $x=r/(1+r)$ and
$$
 \max_{\kappa,f}p_D=\frac{r^r}{(1+r)^{1+r}} .
$$
At zero wait the supremum is one. At fixed positive coupling and arbitrarily long wait the fraction vanishes. A gate closing the coupling only during the wait defeats the fixed-rate bound. One must count the control.

At $\Delta=0,L=D=1,\kappa=(\log 2)/2$, $v(t)=\sqrt{2\kappa}\exp(\kappa t)$ on the window. Its integrated intensity reaches one half at $\log(1.5)/\log2$ of the duration. Changing the sign there makes the two terms of the overlap cancel. This is a direct falsification of dependence on the intensity history alone for a coherent receiver. A rectangular drive gives .24753, showing how close a much simpler waveform comes to the optimum.

## What is being measured?

The same equations propagate a classical envelope or one excitation in a passive linear quantum channel. Classical powers scale continuously. In the single-excitation model the outgoing norm in an interval is its ideal detection probability by the usual measurement rule. Before the read window, during it and after it are exclusive under that assumption. Splitting the input into two independent copies of this apparatus with gains $\sqrt p,\sqrt{1-p}$ splits the mean outputs in those proportions by linearity. Classical action can go to both. Assigning one photon and counting it gives individual exclusive records by assumption.

The conserved quantity is envelope action. Multiplying by incident action and carrier frequency gives energies to narrowband accuracy. For finite-band physical energy use frequency weighting. The scattering modulus is one at every real detuning, so total outgoing spectral energy equals incident energy. A sharp start, step or end is a mathematical envelope idealization. [26D](../Fields/photon.md) explains the physical positive-frequency issue.

A useful tolerance follows without assuming a pulse shape outside the window. Let $\delta$ be the fraction of incident norm squared outside it and $p_*$ the in-window ceiling. For the map $T$ to late output, passivity gives $\|T\|\le1$. For any unit read mode $u$, the in-window part of $T^\dagger u$ has norm $a\le\sqrt{p_*}$ and the outside part at most $\sqrt{1-a^2}$. Cauchy–Schwarz on the two parts gives the upper bound
$$
 \|Tf\|^2\le
 \left(\sqrt{(1-\delta)p_*}+\sqrt{\delta(1-p_*)}\right)^2
 \quad(\delta\le1-p_*),
$$
and one otherwise, by maximizing over $a$. For the phase comparison a measured normalized waveform error $\|f-g\|\le e$ changes any output event probability by at most $e$ for unit vectors, from the two-dimensional projection distance $\sqrt{1-|\langle f,g\rangle|^2}$. Include shape error and any return already in flight in calibration.

## Replay and a test

Run **python3 -B holdpulse.py**, seed 66007. The ODE integrates stored amplitude and both fluxes. An independent unitary rotation couples each successive time bin to the stored amplitude with cosine $e^{-\kappa\Delta t}$. The [refinement](holdpulse-steps.csv) keeps four meshes. At 2,048 bins per duration the largest late discrepancy was below $1.8\,10^{-8}$. Checks of conservation and analytic values use $10^{-9}$. The [scan](holdpulse-scan.csv) separates delay from leakage. Detuning by four radians per duration leaves .05550 after the wait. Closing the gate gives .50.

On each independent trigger read the line from time 2 to 18 in pulse units. Include early, failed, late and malformed records as zero. For the matched pulse the theoretical probabilities are .75 before readout, .2499962 in it and .0000038 after. With 4,000 launches per waveform, the [simulated counts](holdpulse-trials.csv) were 1,016 and zero in the window. Independently calibrate preparation, waveform, time origin, linewidth, detuning, extra modes, latency, efficiency, dark events, multiphoton or multiple records and recovery. Require total adverse difference bias below .02. Reject intensity-only equality above .12 absolute difference. Hoeffding gives false rejection at most $2e^{-40}$ and a missed target below $e^{-48.39}$, plus calibration risks. A classical power experiment measures the same mean fractions and needs its own meter error model.

This test adds no free parameters to ordinary input-output theory. It tests phase sensitivity and temporary storage. It cannot identify a permanent paid mark. Does the quarter limit survive several coupled resonances?
