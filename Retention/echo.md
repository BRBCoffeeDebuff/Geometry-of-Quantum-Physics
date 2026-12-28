# 31P · A clock can miss the difference between two devices

[Research record](README.md) · [Mathematical note and tests](echo-proof.md) · [Prior work and comparison](echo-protocol.md)

Suppose you want to find the quickest way through an optical box. Try every color with every polarization. Then send a single short flash and record exactly when the light comes out. Could you now predict the timing of any pulse?

**No, even when you know the earliest arrival.** In our two examples, 20% of launches are missed. A short flash gives 20% at 5 nanoseconds, 40% at 6 and 20% at 7. The two boxes agree exactly. They also agree on how much of each color and polarization gets through.

![The single-flash record is identical. With two coherent flashes the largest bar moves from 6 ns to 7 ns.](echo.png)

## A test you can picture

Send two equal flashes one nanosecond apart, with their wave crests aligned. Inside the box two splitters mix the paths. Each splitter is followed by a one-nanosecond delay on the lower path. The detector collects both exits and reports time. Inside the second box we reverse the wave sign on each delayed section. The lengths stay fixed.

At 6 ns a delayed piece of the first flash meets a prompt piece of the second. The two can add or cancel. At 7 ns the roles reverse. The first box now gives **50% of all launches at 6 ns**, the second **10%**. Reverse the sign of the second flash and the ranking flips. Randomize its phase and both give 30%.

One photon spread over two possible times and a pair of classical pulses give the same normalized bars with their respective standard measurement rules. A classical meter can read several bins in one run. The ideal one-photon apparatus gives one arrival or a miss. The plot does not explain the origin of that distinction.

## What the geometry tells us

We can draw the delayed contributions as arrows pointing into the two available output paths. The short-flash readings give their squared lengths. They miss how much the arrows overlap. Two measurements with pairs of coherent colors, compared against the source clock, recover the missing information in this example.

There is a general consequence. If two fixed devices have the same short-flash histogram and differ on any pulse, neither can deliver at least as much energy as the other by every deadline for every pulse. **A universally fastest device is then impossible within that comparison.** This is a result about integrated arrivals in a causal linear model. The earliest permitted response is still meaningful.

Even the complete time response need not reveal whether a wait took place along a longer path or inside an ideal memory. The simplest next question is whether a genuine least-delay rule survives with fewer constraints, and what would force an actual device to choose it.
