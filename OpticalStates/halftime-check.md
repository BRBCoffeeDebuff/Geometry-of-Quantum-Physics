# 41I · Testing a delay span

[Reader](halftime.md) · [Proof](halftime-proof.md) · [Declaration](halftime-protocol.md)

## Instrument

On the periodic ladder of [41I](halftime-proof.md), generate the two opposite shifts and verify the occupations and coherence of the adjacent particle and vacancy independently. Pass all streams through the calibrated stationary network. Swap the first density harmonic of a specified output stream into a blank resonator at $\Omega$, as in [41D](resolved-check.md). Measure energy in $\hbar\Omega$ units. The primary score is one only for exactly one in that stream. Monitor other streams, total counts and net charges separately. Include all triggers, invalid and missed outcomes as nonsuccesses. A single quantum here has a uniform time intensity around the ring. A time-resolved click at one instant does not measure a resolved harmonic.

A passive classical interferometer on two input frequencies has the same channel amplitudes. Its square-law outputs are intensities. The joint count law follows from the specified fermionic filled input and number swap. A classical field with a Poisson counter has at most $1/e$ singles. A conventional quantum calculation on the same inputs gives every number in this note. This test distinguishes network capabilities.

## One predeclared comparison

The selected rate at delay span at most $P/4$ is bounded by $(1+1/\sqrt2)^2/4=.72855339\ldots$. At $P/2$ the explicit design gives one. With independent absolute bias at most .02 per rate, the midpoint is .8642767. [Decision table](halftime-test.csv) gives **172 independent trials and a cut of 149 singles**. At or above the cut reject the short-span limit for the calibrated setup. Below it reject the stated ideal long-span design. Hoeffding bounds the size and miss by .00999 each, conditional on the calibrations. A short-span violation first challenges the inferred bandwidth, source, loss, detector or support conditions. No test here establishes new fundamental physics.

* Calibrate $\Omega$ spectroscopically. Measure path times and relative phase independently with a coherent reference, characterizing the full network including residual resonances. A confidence upper bound on the short span must be at most $P/4$ to use that exact comparison. A long weak tail cannot simply be ignored. A uniform amplitude operator error $\epsilon$ at both energies relative to a certified model shifts the selected probability by at most $4\epsilon$ by the product formula.
* Calibrate source grade, dark events, readout efficiency, leakage and counting saturation using blank, one and double standards. Vary the trigger interval to check recovery. At perfect conversion .9 efficiency gives only .9 singles and violates the requested budget. The [error table](halftime-errors.csv) includes that failure.
* In the two-path design at the target span, a relative phase error $\phi$ gives $p_1=\cos^4(\phi/2)$. At .2 radians the rate is .980166, leaving almost no bias allowance for anything else. With phase held exact, an error $\delta$ in $d/P$ gives $p_1=\cos^4(\pi\delta/2)$. At $\delta=-.01$ the decrease is about .000493. A uniformly wandering phase averages to $3/8$. A common extra delay changes nothing. Exchanging the shifts at the ideal setting keeps the bank certain and sends the wave to the other stream.

## Independent numerical test

[Code](halftime.py) assembles a matrix of occupied one-particle states at the last filled and first empty levels, expands the occupied wedge by determinants and applies each current and every pair of currents with the signed moves of [41E](several.py). Other levels are frozen for these lowerings. No bound is used to drive the propagation. A second calculation uses the two channel vectors and checks both inequalities.

* [201 delays](halftime-data.csv) include continuing the same device past the optimum. Its performance declines even though a network *allowed* that much span could still use half a period.
* [432 cascades](halftime-cascade.csv) use two through four channels and one, two or four stages. Independent complex Gaussian QR frames with diagonal phases corrected, NumPy default random generator seed 4109. Random path times are rescaled so the sum of stage spans is $D$. All inequalities survive. The two count calculations differ by at most $1.3\,10^{-15}$.
* [Frequency grid](halftime-clock.csv) distinguishes the finite-difference chord speed from the accumulated projective length. At half a period, refining from 128 to 256 intervals divides the speed error by about four. The total angular length agrees within $5\,10^{-12}$. [Offset phase grids](halftime-phase.csv) resolve the mean of the phase control even when the exact peak is missed. Tolerance $10^{-9}$. No time-grid point is treated as an independent trial.

Reproduce with Python 3.12.14, NumPy 2.3.5 and Matplotlib 3.10.8.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/halftime.py
python3 -B OpticalStates/halftime_plot.py
~~~
