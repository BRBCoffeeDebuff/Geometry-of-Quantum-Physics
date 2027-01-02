# 66H · Counting storage modes from one late histogram

[Index](README.md) · [Prior work and test design](tailcount-protocol.md) · [Program](tailcount.py) · [Data](tailcount-data.csv) · [Basis checks](tailcount-check.csv) · [Trials](tailcount-trials.csv) · [Replay](README.md#replay)

The [one-quarter limit](holdpulse.md) breaks with just **two** resonances. Send a flat pulse for one unit of time. Switch off the source and leave the device untouched. Of the incident action, 82.51% remains inside when the pulse ends and **40.55%** remains one time unit later. Eventually it all comes out.

A single measured histogram can tell us that one internal amplitude is insufficient. Give every detection after the pulse one point. Give it a second point if it also passed the later deadline. Keep missing detections at zero. With the boundaries fixed as below, a mean above one rules out a device with only one internal mode. A device with two modes can score 1.23.

![Surviving fractions after one rectangular pulse, and convergence of the count when additional input shapes are tested.](tailcount.png)

Why count the same light twice? Imagine playing a second copy of the experiment one pulse length earlier. At a common observation time the two inputs have disjoint histories. The receiver has to accommodate either of them. A single storage direction has only one unit of squared overlap to distribute over perpendicular unit inputs.

## One inequality from two familiar facts

Use a stationary linear passive input-output map on complex envelopes. Assume its map $H$ from past inputs to future outputs across time zero factors through $n$ internal complex amplitudes. There is no independent delayed path or preloaded energy. Passivity makes $H$ a contraction, and the internal dimension bounds its rank. This is the usual [Hankel operator of a linear system](tailcount-protocol.md). Include every path crossing the time cut in $n$.

Let $f_j$ be orthonormal shapes on $[-L,0]$. Let $p_j(k)$ be the unconditioned output fraction later than $kL$ for $k=0,1,\ldots$. Detecting only some ports or ending the observation at a finite time can only reduce these fractions. By stationarity the entire late fraction is $\|H[f_j(\cdot+kL)]\|^2$, with the translation applied to the input before $H$. Different $k$ give disjoint input supports. For any tested subset, Bessel's inequality on the right singular vectors gives
$$
 \sum_{j,k}p_j(k)\ \le\ \sum_\ell s_\ell(H)^2\ \le\ n .
$$
In particular a single waveform satisfies $p(k)\le n/(k+1)$ by nesting. The bound does not require reciprocity. It uses **unconditional** output masses. Incomplete collection can hide a mode. Conditioning on surviving clicks can invent one.

For a complete basis, all nonnegative shifts, full observation and a stable lossless realization in energy coordinates the sum equals $n$. Indeed with generator $A$ and input matrix $B$, take $A+A^\dagger=-BB^\dagger$ and exact input-output energy balance. Integration gives
$$
 \int_0^\infty e^{At}BB^\dagger e^{A^\dagger t}\,dt=I .
$$
Each direction can be loaded by its own unit past waveform and releases its whole energy into future observations. The loading map times its adjoint is the identity and readout is an isometry. Thus every nonzero singular value of $H$ is one. With all shapes but only $0\le k\le K$, the sum is $n-\|e^{A(K+1)L}\|_F^2$ by the same integration. This is ordinary mode counting recast as a timing experiment. A few measured probabilities give no upper bound on undetected degrees of freedom.

## Explicit counterexample and limits

Connect two copies of 66G in series with negligible transit delay and unit pulse length. During a unit rectangular drive the first output feeds the second. At zero detuning
$$
 A=-\kappa\begin{pmatrix}1&0\\2&1\end{pmatrix},
 \quad B=\sqrt{2\kappa}(1,1)^\top,\qquad y=f-B^\dagger a.
$$
The energy identity follows by cancelling the internal flux. For rate $\kappa=1.6$ the stored amplitudes at the end of the pulse are
$$
 a(1)=\sqrt{2/\kappa}\,(1-e^{-\kappa},(1+2\kappa)e^{-\kappa}-1)^\top .
$$
One unit later multiply by $e^{-\kappa}\left(\begin{smallmatrix}1&0\\-2\kappa&1\end{smallmatrix}\right)$. The two squared lengths give .825105 and .405544. Energy flows from the first mode into the second even as the first begins to empty. Both eigenvalues of $A$ are the same. Counting distinct resonance frequencies misses that second direction.

There is actually no ceiling below one at any fixed finite wait if the number of resonances is free. Choose a desired delay $D$ longer than the pulse plus the wait. Cascade $n$ such factors with $\kappa=2n/D$. Up to a constant sign the frequency response is
$$
 \left(\frac{1-i\omega D/(2n)}{1+i\omega D/(2n)}\right)^n
 \longrightarrow e^{-i\omega D}.
$$
Its modulus is one, so dominated convergence in the Fourier norm of a fixed finite-action input proves convergence to the delayed waveform. This limit spends increasing dimension and bandwidth. Every finite chain empties. Taking the wait to infinity first gives zero.

## Replay and test

Run **python3 -B tailcount.py**, seed 66008. Each cavity directly receives the preceding output in a DOP853 evolution that also counts emitted action. A matrix exponential gives the independent comparator. For 24 cases the largest disagreement is below $4\,10^{-13}$. [Orthogonal harmonic tests](tailcount-check.csv) independently vary the number of input shapes and number of cutoffs. With 257 shapes and 16 cutoffs the sums for one, two and four cavities are .99916, 1.99644 and 3.99385.

Use one independent excitation on each of 10,000 trials. Monitor one outgoing line at the calibrated boundary. With launch at zero, score events in $[1,2)$ one and $[2,18]$ two. Score everything else zero. Retain all invalid, missed and multiple events. The bound on the mean uses both indicators from the same trial. For the two-mode prediction the [simulated counts](tailcount-trials.csv) for zero, one and two were 1,799, 4,215 and 3,986. The observed mean was 1.2187. With range two and combined mean bias .02, reject $n\le1$ above 1.07. Hoeffding gives false rejection below $e^{-12.5}$ and missed rejection below $e^{-98}$ plus calibration risks. Classical pulses give the same two energy integrals with continuous readout and separate meter uncertainties.

Check support, clock alignment, pulse purity, dark events, dead time, readout response, multiphoton contamination, reset and transit time independently. The [66G waveform error](holdpulse.md) contributes at most twice the norm error to this score. With 80% collection the two-mode mean drops to .98452. An extra uncounted two-unit flight outside the receiver scores two by itself. That free flight crosses the time cut and violates the premise. The bound applies to the specified effective realization, without identifying its material construction.

This explains how a nearly full receiver can still be just a delay line. What stationary process can leave an actual change of matter after the radiation has escaped?
