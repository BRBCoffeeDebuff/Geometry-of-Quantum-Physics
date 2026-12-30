# 44V · The fastest frequency sorter draws a regular polygon

Take a device that sends a different frequency to each of three outputs. At each of those frequencies the designated port gets everything. What determines the fractions in between?

Suppose the device uses fixed passive mixers and delays in whole multiples of a calibrated time step. Represent frequency by how far the wave turns during one step. It now has a position on a circle. Measure the group delay at each perfectly sorted frequency and add the readings.

**When the total is as small as possible, the three settings form an equilateral triangle. At any other frequency the output fractions are proportional to the inverse squares of the three chord lengths.** This result extends to any number of outputs. If the settings are prescribed unevenly, the shortest device for those settings still follows the chord rule. The total time increases.

![Three ports on a phase circle, the chord lengths from 60 degrees and the corresponding powers for regular and irregular settings](fastring.png)

### Try the geometry yourself

On a unit circle mark 0°, 120° and 240°. Now put a star at 60°. Its distances to the three marks are 1, 1 and 2. Invert their squares. The weights are 1, 1 and 1/4. Divide each by the sum and the fractions are **4/9, 4/9 and 1/9**. The farthest port gets a share even though two other ports are much closer. This is a rule for wave power. It supplies no hidden winner on a single launch.

Move the second and third marks to 80° and 236°. The same star gives 10.48%, 86.90% and 2.62%. We checked these values by solving a feedback circuit with stored wave amplitudes. Those circuit equations never use the inverse-distance rule to distribute the power.

### How time enters

For $N$ outputs the smallest possible sum of the $N$ group delays is $N(N-1)/2$ steps. The average is $(N-1)/2$. At this minimum the device behaves externally like $N$ equally strong paths taking 0 through $N-1$ steps. Their phases line up at different outputs. The standard calculation adds those waves by the discrete Fourier transform. Squaring the sum gives the same chord rule. The new question in the [derivation](fastring-proof.md) is what forces that arrangement when the circuit is initially unknown and may even have feedback.

### What this explains

The distance is in **phase space**. The time is a measured rate of change of output phase with frequency. Both matter, and uneven settings make the connection particularly simple to calculate. Familiar [inverse-distance interpolation and Fourier clocks](fastring-protocol.md) predate this study. The proposed minimum-delay argument is open to scrutiny.

A one-excitation quantum experiment assigns precisely those probabilities if it uses the usual squared-amplitude readout. We have derived powers from timing constraints. A universal probability law, a physical reason to minimize this particular sum, and a universal action step still need explanations. Nothing requires a photon to experience an extra time axis.

[Proof for arbitrary settings and prices](fastring-proof.md) · [Independent designs, a numerical failure and a test](fastring-check.md) · [Plan](../RESEARCH_PLAN.md)
