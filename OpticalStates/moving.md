# 38S · The rotor can move forward, but it can miss a second input

[Prior work and plan](moving-protocol.md) · [Proof](moving-proof.md) · [Experiment and numerical checks](moving-check.md) · [The frozen rotor](fold.md)

Imagine a weak ripple circling a ring. It makes two revolutions before switching off. If a uniform wave on the ring cannot move while we apply the ripple, each point feels a full cycle twice. Every phase change cancels. The pointer returns to ready.

Now let the wave move. The same ripple can build up motion in the direction it travels. The effect is a version of **Bragg diffraction**. At the right speed, each small kick reinforces the last. For one input unit the simulated rotor ends with one positive unit of momentum in 99.23% of trials. This overcomes the zero mean of the frozen phase imprint.

Then send in two units. The second makes the push twice as strong. The state almost completes a round trip. The pointer reports an empty pulse 94.12% of the time.

![The second input turns back while the first continues toward a positive momentum. A weaker, longer drive improves the first transfer and increases the false-blank rate on the second.](moving.png)

## A useful failure

The idealization that keeps just two momentum states gives a rotation by a half turn for one input and a full turn for two. As the drive becomes weaker and longer, this picture becomes exact for each fixed input. It sorts odd from even. Empty and two belong to the same class.

| Input | Probability at momentum +1 | Probability at zero | Mean signed momentum | Mean kinetic energy |
|---|---:|---:|---:|---:|
| Empty | 0 | 1 | 0 | 0 |
| One | 0.99233 | 0.00010 | 0.99612 | 1.01127 |
| Two | 0.00255 | 0.94124 | −0.05196 | 0.06086 |

The table uses the two-revolution setting. Momentum is measured in units of $\hbar$, energy in units of $\hbar^2/(2I)$ for rotor inertia $I$. These are predictions, without laboratory data.

## Where the energy comes from

The optical input controls the strength of the ripple. It can retain all its photons. For input one the moving drive supplies 0.99612 energy units during its travel and the switch supplies another 0.01515. The total agrees with the kinetic energy in the table. The work stays finite as accuracy grows in this example. The duration grows without bound. The ideal switches also have no finite peak-power specification.

The [proof](moving-proof.md) shows why this single square pulse can approach perfect transfer but never attain it on an unrestricted rotor. It gives a second restriction for **any** fixed potential with finite total variation that couples linearly to the number. Recording every number $n$ as angular momentum $n\hbar$ would cost energy proportional to $n^2$. This drive can supply only a bound proportional to $n$. That still allows a single fixed record for all positive numbers.

The geometric rotation explains both the good one-input result and the disastrous second one. Conventional quantum mechanics predicts the same rotation and gives the corrections. We have assumed a number-dependent interaction, a drive, the rotor ladder and a final measurement. We have yet to explain the size of an elementary action or how a receiver pays for a permanent record.

[Full table](moving-data.csv) · [Controls](moving-controls.csv) · [Code](moving.py) · [Research log](README.md)
