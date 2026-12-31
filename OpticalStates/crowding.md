# Why more switches can save trials

[Plan](../RESEARCH_PLAN.md) · [Literature and comparison](crowding-protocol.md) · [Proof](crowding-proof.md) · [Checks and data](crowding-check.md)

[Two carefully chosen delays](arcaddress.md) can give each possible receiver its own pair of phase readings. Now tell a skeptical colleague that one receiver is missing half its energy. How hard could it be to catch that mistake?

**Two patterns always leave a weak spot.** Imagine a dot for each receiver on a sheet of paper. If a dot lies inside the others, a split can copy it exactly. Even when all the dots are corners, there is only so much room around the edge. Some dot will be very close to a line connecting its neighbors. No choice of two bounded patterns avoids this crowding as the path count grows.

![The guaranteed failure probability falls rapidly with two patterns. Extra binary patterns make even the weakest assignment more visible.](crowding.png)

## A simpler laboratory instruction

Give each receiver a different sequence of on and off positions. In each run randomly choose either no delay or one position in the sequence. Delay every receiver marked on by the same quarter cycle. Make the sequences differ in many places so that sending energy elsewhere changes many responses. Retain an all-off sequence for energy that escapes.

At 17 paths the circular design can hide a half error with a failure probability below **one in five million**. With 31 on or off patterns, every device with a half error on any one path fails at least **86 times per million** in expectation. These are different types of numbers. The first is a specific deception. The second is a lower bound against all allowed deceptions.

## How much does it buy?

At fixed precision, doubling the number of paths eventually costs about **32 times** the ideal launch budget in the best two-pattern designs, in the sense of a fifth-power scaling law. With well separated binary sequences the corresponding scaling is linear. The extra settings require calibration and stable control. The [trial calculation](crowding-check.md) illustrates how even the second test can lose its guarantee to a small systematic error.

This result is for energy misdirected on at least one **individual path input**. A device that works on each such input could still fail on their coherent sum. The optical projection, reference, phase response and quantum probability rule are supplied. No new physical constant or correction to quantum mechanics follows.
