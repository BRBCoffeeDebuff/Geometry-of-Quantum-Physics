# 30Q · Who pays when the same lamp keeps winning?

[Research record](README.md) · [Literature and frozen comparison](balance-protocol.md) · [Proof and instrument](balance-proof.md)

Suppose a wave really does carry half a unit of energy to each lamp on **every** launch. One lamp must pay out a full unit. Can a small store in each lamp make the payments look like independent tosses of a fair coin?

If the lamps take turns, they can do it without help. Start with a half unit on one side and nothing on the other. Let the first lamp spend its stored half plus its new half. The other lamp now has a half ready for its turn. Randomly pick who starts. Each individual toss looks fair. The second result is completely predictable from the first.

**Independent destinations are more expensive.** Let each store hold up to one unit, with a total of one stored between the two. Allow energy to move between the lamps, even with perfect foresight. On average, at least **one sixth of a unit per launch** must move in the long run. A simple rule achieves it. Move energy only when one lamp runs short or the other would overflow.

![Twenty payments each can require eighteen units of traffic despite zero net exchange. The minimum for independent fair destinations falls with larger stores.](balance.png)

## A count on three fingers

Keep track of the first lamp's reserve. It can be empty, half full or full. When empty it can stay empty by borrowing half, or move to half full. When half full it can move in either direction. When full it can stay full by sending half, or move down. With fair independent destinations the three levels are occupied equally often over a long run.

Two of the three levels are at the ends. Half the time at an end, the next result pushes outward. Then half a unit has to move. Multiply $2/3$ by $1/2$ by $1/2$ to get $1/6$. The [proof](balance-proof.md) shows why a cleverer schedule, an arbitrary fractional starting fill or knowing all future destinations cannot beat this rate.

| Capacity per lamp | Minimum long-run movement per launch | Mean over 4,096 launches with best initial fill |
|---:|---:|---:|
| 0 | .50000 | .50000 |
| ½ | .25000 | .24994 |
| 1 | .16667 | .16656 |
| 2 | .10000 | .09980 |
| 2¾ | .07738 | .07712 |
| 4 | .05556 | .05519 |

[Exact means and simulation checks](balance-data.csv) · [Two example records](balance-paths.csv). At a fixed frequency divide all energies by the same angular frequency to get the corresponding actions.

## What a lab could see

Record both lamps on all 4,096 launches. Reconstruct the **least** extra traffic the first lamp would need to fund that series of marks from its half waves. A long string of wins costs more than successive reversals. Even if the final energy balance reads zero, the absolute flow can be large. Independent bounds on input energy, capacity, missed marks and all other energy supplies are essential. In the [worked design](balance-proof.md#the-observable-and-its-uncertainty), a reconstructed minimum above 260 units rules out a specified low-flow model under those calibration conditions.

The familiar quantum calculation starts with separate single photons, one per gate. A balanced splitter and complete absorption give independent fair destinations. An ordinary randomly routed particle with the same supplied energy works too. Neither calculation assigns a definite physical half payment to each branch on each trial.

**The failure matters.** An intensity average of one half per arm cannot establish two physical half payments on each launch. The [source rotor](../PhaseRouting/README.md) can supply energy elsewhere. An electronic lamp can have its own power supply. And a surface image of a wave can be only information about amplitudes. The theorem applies only if the image represents real local income and a mark actually costs a full unit. We still supplied that unit. No observed energy current or compulsory transfer through space has been inferred.
