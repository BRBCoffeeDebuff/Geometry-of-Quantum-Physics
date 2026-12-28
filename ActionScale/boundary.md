# 33G · A minimum in the time history of light

[Research index](README.md) · [Sources and fixed comparison](boundary-protocol.md) · [Mathematical proof](boundary-proof.md)

**There is a precise version of the time-space idea that works for waves.** Write the measured history along one edge of a sheet. Extend the curve across the sheet using the least possible total squared slope. That minimum equals the action of the light pulse. A second curve, the harmonic conjugate of the first surface, gives the common quarter-cycle turn. Together the two curves describe an area.

The edge records time at one place. The depth into the sheet sets a smoothing scale. The entire drawing is fixed by data on its edge, a simple example of how a boundary can encode an interior. It does not give light an extra physical time direction. Nothing in this argument makes a photon choose a detector.

![The same-sign and sign-reversed pulse pairs produce different minimum surfaces. Their actions remain different even when the pulses never overlap.](boundary.png)

## Try a pair of pulses

Use one traveling polarization in a nondispersive channel. Measure the signed electric field with a reference and scale it so its square is the instantaneous power. Let the field be +1 for one unit of time, then −1 for one unit, then zero. Its running integral draws the triangle at the base of the picture. Start a second pulse at time 3. This leaves one unit of silence.

Before comparing the two cases, imagine turning the second pulse upside down. What should change?

| Quantity | Same sign | Reversed second pulse |
|---|---:|---:|
| Energy of both pulses | 4 | 4 |
| Action of the whole train | 1.68481 | 1.84536 |
| Action predicted by adding isolated pulses | 1.76508 | 1.76508 |

The power trace is **identical at every instant**. A formula using those readings alone must give the same answer. Yet the shapes overlap when extended into the sheet. The minimum feels their relative sign. Even if the interval between the pulses contains no field, the two parts of the waveform contribute together to the action.

Ordinary wave theory gives a shorter calculation. Split the measured energy into colors and divide each contribution by its angular frequency. Changing the sign of the second pulse redistributes energy between colors. The energy sum stays the same, while the weighted sum changes. The [two derivations](boundary-proof.md) agree.

## Where the quarter-turn is hiding

A crest at one frequency on the boundary fades exponentially into the surface. A second surface with the same slopes turned by a right angle has a sine where the first has a cosine. Each frequency gets its own quarter-period shift, so one time delay cannot usually do it. A polarization rotation would instead change the direction of the electric field in physical space.

An extra check comes from stretching the triangles in time without changing their height. The action stays the same while energy falls in inverse proportion to the stretch. The sheet makes that scaling particularly easy to see. Doubling the height quadruples the action. No integer appears.

## What would an instrument see?

One can already test the two classical calculations by measuring the signed field, independently recording calibrated spectral energy, and comparing with the [numerical minimum](boundary-grid.csv). For a quantum comparison use coherent pulses, attenuated so each isolated pulse contains one quantum **on average**. With flat .8 collection and .005 mean background per launch, standard quantum optics gives 1.5322 and 1.6778 expected counts per pulse pair. Include zero and multiple counts. A threshold detector would change the prediction. The [synthetic measurement](boundary-test.csv) compares 65,536 trials of each sign. The predicted difference is .14553 counts per launch. No pair of laboratory pulses has been measured here.

A real receiver needs a measured frequency response, finite bandwidth, phase stability between pulses, independent counting calibration and verified recovery and loss. The ideal rectangles cover unlimited bandwidth. Smooth their corners in a realization and recompute the actual two spectral integrals. The ideal counting decision cannot be carried over to an arbitrary detector.

## What survived and what failed

The geometry unifies a quarter turn, an action and an honest minimization over auxiliary fields. The usual spectrum calculation is simpler for a single numerical prediction. Both require a choice of wave variables, a linear field model and a calibration of power. The optical count prediction additionally uses a quantum action and a measurement law. The minimum describes the recorded wave. It is silent about the path light should have taken, an individual payment or the winning port.

A sum of independent actions assigned to separated time intervals fails. Does that prevent an instrument from safely crediting *some* action as the wave arrives? That requires testing every allowed continuation of the past record.

[Replay](README.md#replay) · [Solver](boundary.py) · [Sign contrast](boundary-data.csv) · [Frequency and time integrals](boundary-check.csv) · [Quarter-cycle check](boundary-phase.csv) · [Scaling](boundary-scaling.csv) · [Low-frequency failure](boundary-infrared.csv) · [Plot code](boundary_plot.py)
