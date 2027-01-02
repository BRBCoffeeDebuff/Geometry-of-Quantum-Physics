# What happens if we send the pulse back?

[One pulse](../ONE_PULSE.md) · [Previous guide](which-link-fed-the-pad.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

Put a pulse into one mode, then read the fraction that reaches a second one by a fixed time. Empty the apparatus. Swap the two ports, keeping the device and all its external controls unchanged. How much comes back?

If the forward measurement gives **at least 62%**, the reverse measurement must give **less than 4.67%** in the example below. If the forward measurement reaches its exact limit of 62.21265625%, the reverse result must be 0.78765625%. Both statements allow unknown intermediate modes.

![Forward and reverse histories at the limit and what survives a measurement error](earlytrace.png)

## Which observations would count?

The device must be lossless with fixed linear couplings. Calibrate the width of its angular frequency band and call half that width $\Omega$. Stop after $\pi/(2\Omega)$. A simple isolated pair with coupling $\Omega$ could transfer a pulse completely in this time. Our device has a much weaker direct connection, at most $0.35\Omega$. This is measured by the initial rate of change of the receiver **amplitude**, before the intermediate modes have had time to help. The source is the only mode initially excited.

| What we allow or measure | Limit at the same stop |
|---|---:|
| [One output, with source, output and couplings simultaneously real](realarrival.md) | 39.02% |
| [Any number of real outputs under one total strength cap](widearrival.md) | Between 41.0109% and 41.0127% for the maximum |
| [One output with arbitrary phases on the couplings](weakdirect.md) | 62.21% |
| [Average of the two directions for one pair of ports with arbitrary phases](switchends.md) | 39.02% |

The first, third and fourth limits are sharp and rounded here. If every one of four connections is allowed the full cap separately, their combined strength can be twice the cap. The second row would no longer apply.

## Why does a phase help?

There are two ways to reach the pad in a triangle. Go directly, or pass through the third mode. In the equation for a real coupling, each step contributes a quarter turn in wave phase. The two contributions start at right angles. A phase around the loop can bring them into step in one direction. Swap the ports, and they can instead partly cancel. A completely reversible device can have this directional bias.

That picture is only a short-time illustration. [The proof](earlytrace.md) bounds the whole wave at a finite time. At equality only three frequencies take part in the launch. They fix a curve for the measured transition between the two ports at every time. A little uncertainty about that first reading allows a little uncertainty for any fixed interval. At long times even a very small frequency error can put the pulse in the wrong place.

## What has this simplified?

One arrival fraction, a clock and a direct strength measurement can supply information about the reverse experiment without fitting a detailed model of the hidden modes. It is a way of understanding time and interference in the geometry of a wave. A phase-sensitive record would help check it. This result requires no new spacetime direction or future boundary.

Ordinary complex waves and single-excitation quantum theory give the same answers. A classical receiver gaining 62% of a pulse and an ideal single-photon counter firing on 62% of launches are very different records. None of the timing arguments explains the second from the first. Distinguishing those records is the next question. These are proofs, simulations and proposed tests. No physical measurement was made.
