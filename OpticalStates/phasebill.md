# 43P · Three paths can reveal a missing sign

[Proof and costs](phasebill-proof.md) · [Experiment](phasebill-check.md) · [Prior work](phasebill-protocol.md)

Take the two mirror devices from [43O](phasepair.md). You can turn both knobs smoothly in a loop and get zero geometric phase in either device. You can try every pair of pulses and get the same return probabilities. Now send a **coherent** control through three paths.

1. Pick three directions around the knob circle, equally spaced.
2. Use a different direction in each path. Set the pulse strength to $\pi$.
3. Recombine the paths in a three-port Fourier analyzer. Leave the driven system unread.

The reason this works is clock arithmetic. In one device the only possible signed changes are $+2$ and $-1$. They are the same on a clock with three marks. The mirror gives $-2$ and $+1$, which coincide on a different mark. In the ideal experiment each device therefore lights its own port with certainty. Mixing the three directions randomly destroys the effect.

![Three paths reach the best discrimination while four equal paths do worse. Two identical distance maps can have different minimum costs.](phasebill.png)

**There is a useful connection to the geometry of time histories.** For a meter with a continuous angle, draw the controlled state vector around a disk. The least total squared slope inside measures the mean absolute number of steps of the meter, in suitable units. This time angle labels a drive setting. In [the light calculation](../ActionScale/boundary.md) it was the history of a wave.

If we may choose a different phase reference, what is the cheapest reading? For a fixed rotation generator, put zero at the **median** of the step distribution. No wavy phase correction can beat it. But a physical instrument need not use the cheapest reference. An additional turn of phase can even exchange which mirror triggers a particular port.

We have a conventional interference test and a precise interpretation of a mathematical minimum. A three-port wave interferometer can show the same fractions as intensities. The hardware supplies the ports. A quantum rotor supplies discrete angular momentum as a separate premise. Neither construction explains why light should give up one universal amount of action.
