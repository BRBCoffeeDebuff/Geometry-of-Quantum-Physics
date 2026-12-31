# 34I · Can one clock separate the colors of a pulse?

[Research record](README.md) · [Comparison fixed first](tones-protocol.md) · [Derivation and certificate](tones-proof.md)

Suppose a slow mode advances one turn while a fast one advances two. A clock watching their combined phase sees the same rate for **two slow units** and **one fast unit**. A measurement of total energy alone cannot tell these arrangements apart.

Now change the ratio to $\sqrt2$. No two distinct combinations of whole units have exactly the same rate. This simple arithmetic determines what we can infer from [the rotating probe](dark.md).

**A positive result.** Give each drive a definite frequency under one common free clock. Assume the drives enter linearly, the source settles into a unique lowest state connected to the vacuum and the vacuum links have known strengths. Set every drive to a nonzero value. If each lowering probe produces no excitations over its whole spectrum, and no two integer combinations have the same energy, the complete family of prepared states has the ordinary multimode coherent overlaps on that ground branch. Product probabilities follow for the resolved combination labels. No separate particle registers or independent internal clocks were used.

The clock separates the different ways of arriving at a given component. The settling equation adds their amplitudes. The downward probes then fix their lengths. We can recover the state geometry while still being unable to reconstruct every link in the device.

![Two routes have total energy two, and another pair has energy three. A coupling hidden at the initial setting changes the chance of zero when just the fast phase changes.](tones.png)

## A test the resonant pair fails

The numbers in the left panel are total energy. In each colored pair an extra link can act on a combination absent from the state at our calibration setting. The link respects the common clock. Change the phase of the fast drive alone and the same combination may now be present.

| Setting, both magnitudes 0.5 | Ordinary pair, chance of zero | Pair with a hidden link |
|---|---:|---:|
| Aligned | 60.6531% | 60.6531% |
| Quarter turn of fast drive | 60.6531% | 60.0162% |
| Reverse fast drive | 60.6531% | 59.3880% |

At alignment both lowering probes are exactly dark in the mathematical model. The vacuum links are identical. The reversal difference survives an [integer check including the uncomputed tail](tones-proof.md#5-a-certified-infinite-dimensional-difference). At equal frequencies an even simpler failure is possible. An aligned force can leave the orthogonal combination completely unused.

## What to measure

Use two calibrated quadrature controls with a locked 1 to 2 frequency relation. Keep their magnitudes fixed, prepare the lowest state anew with the second drive reversed, switch both off rapidly and test the free vacuum. This relative phase change cannot be produced by waiting. Waiting changes the slow phase too. Calibrate frequency, relative phase, amplitude leakage, temperature, switch time, exposure to relaxation and readout errors. Bound the actual Hamiltonian mismatch independently of the measured vacuum contrast. A generic nonlinear source need not realize either implementation.

The [preselected reversal](tones-test.csv) gives a separation of 0.01265019. With independent preparations, total absolute probability bias no larger than 0.0031625 and 230,220 trials, use threshold 0.60020557. Reject the ordinary prediction below it and the specific perturbed prediction above it, each with one-sided error below .01. Carry unresolved trials as an interval of compatible fractions. The aligned and quarter-turn settings are diagnostics. No actual data were collected.

## How far does the picture travel?

Exact irrationality cannot be established by a finite frequency measurement. Even a ratio of $\sqrt2$ gives near coincidences at high levels. The useful laboratory question concerns distinguishable combinations inside a calibrated energy and time window. Also, a single bias still requires separate access to all lowering probes. A single clock does not create that access.

For a prescribed ordinary quantum source it is shorter to multiply the coherent overlaps. Two classical complex springs give the same minimum energy and phase advance with continuous released energies. The inverse result explains where mode products can come from under explicit quantum assumptions. It neither chooses the quantum of action nor supplies probabilities without the quantum measurement law. The matching rates are a property of state space. They make no prediction of a shortcut through spacetime.
