# 40E · What two real wave shapes can explain

[Previous question](faint.md) · [Prior work](paircost-protocol.md) · [Proof](paircost-proof.md) · [Bounds and experiment](paircost-check.md)

**Draw one loop to see why a detector can favor light over empty space.** Use the two numbers the apparatus assigns to each instant of the pulse as horizontal and vertical coordinates. Both return to zero when the gate closes. A single real weight would just trace a line out and back. Two weights can go around an area.

![The two histories fill a loop. Reflecting it reverses the area. One weight alone collapses the filling to a line.](paircost-loop.png)

Imagine laying a grid inside the loop, with the two time histories prescribing where the grid's edge goes. Let the interior settle to minimize stretching. The two loops above take the same amount of stretching. But the detector also responds to **which way round** the edge runs. In the weak limit with narrowing momentum bands, subtract twice the signed area from that stretching to find the leading false-signal probability per unit of drive energy. In one direction the two numbers almost cancel. In the other they add.

The interior is a convenient way to compute a quantity entirely specified on the boundary. This is the sense in which holography helps here. There is no evidence in this calculation for a physical surface behind the pulse, a shorter flight time, or a law of quantum gravity. The area can be changed continuously.

## How much does the drawing explain?

Give a meter as many probes as desired, but let them all push the wave in one simultaneous linear interaction. Limit the energy they add to the wave. Set the maximum chance of a signal on an empty launch to one hundredth of that energy in units of $\hbar/\tau$. Ask for a signal that leaves the whole outgoing line empty on a single-photon launch.

In the weak limit **two real time weights suffice to do as well as any number of these probes**. For the cubic pulse the best joint probability per unit of allowed energy lies between 0.1564549872 and 0.1564549968. Any meter using only mutually commuting field readings has at most 0.01. The proof handles rare large pushes too. The two probes need a joint phase-sensitive readout.

The area helps suppress empty signals. It does not say how well the apparatus fits the photon. That needs a separate comparison of shapes. Flip the sign of both weights or change the overall phase and the success probability is unchanged. Reflect just one coordinate and the cancellation can be lost.

![The two optimal weights and expected events for opposite phase settings](paircost.png)

## A finite example

Use a limit of 0.1 on each control setting. Prepare two probes with continuous momenta in narrow bands and select one combination of their signs. In 10,000 photon launches expect about 163 signals, of which about 151 leave the outgoing line empty. In 10,000 blank launches expect about ten signals. Reverse the phase choice in the readout alone. Now about **310** photon signals occur, but only **three** leave vacuum, and about 162 blank signals occur. More signals can mean a worse detector.

These are calculations within ordinary quantum optics. The [test](paircost-check.md) can challenge a commuting model of the apparatus. The two real weights replace an optimization over equipment, which is a genuine simplification for this question. They do not supply a microscopic detector, an irreversible outcome, a reason for the probability rule, or a fixed amount of action. The [energy per success](faint.md) in this example is an average over attempts.
