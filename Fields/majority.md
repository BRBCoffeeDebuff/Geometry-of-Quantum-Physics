# 26W · What four perfect checks can miss

[Research record](README.md) · [Prior results and design](majority-protocol.md) · [Full proof](majority-proof.md) · [Previous angle test](axes.md)

Give a receiver one member of a pair. Inside the receiver, let any fixed quantum device turn that input into an odd number of spins. Rotate them together and read a majority vote. The other member supplies one of four distant tags. Suppose that aiming straight along each tag's direction always gives the right majority. Could this receiver have a hidden preference for which way you turn away from a mark?

For [the original partially entangled source](steering.md), **perfect checks force the majority vote to behave like one spin**. This holds at every finite odd size under the specified quantum model. No assumption of symmetric output states or of response depending only on angle is needed. For three spins the device can carry other information internally, but the collective majority measurement cannot read it.

There are two ways this conclusion fails.

![Two majority curves that agree at the four marks on an equator, a 60 degree comparison, and the error of a receiver that never examines its input](majority.png)

## Change the source

Move the four marks onto the equator by using a maximally entangled pair. One five-spin device now passes every matched test and gives different answers at the same angle. Start from the first mark and turn 60° along the equator. The chance of A is **78.35%**. Turn 60° toward the pole instead and it is **48.21%**. These are two settings on the same apparatus. A single spin would give 75% both ways.

The device stores a qubit in two superpositions of five-spin patterns. One superposition mainly has no down spins and the other mainly has five. In both, a smaller component with the other majority changes the interference when the analyzer turns. The [two exact vectors](majority-proof.md#changing-the-source) specify the device. Neither station can change the other station's local total by choosing a setting. The contrast appears in the joined logs.

## Allow a small error

Return to the original source. All four marks now lie above the equator. A dishonest receiver could ignore its input and deliver a block of spins pointing north on every launch. An individual vote agrees with any of the four marks with probability 74.28%. A majority of **85 spins** fails a matching test only about **0.81 times per million**. Yet two opposite analyzer directions, each 90° from one chosen mark, give nearly opposite majorities. That defect is easy to spot by turning away from the four calibration marks. Inspecting the individual votes would also reveal the polarization.

This explains why the word *perfect* matters. A bound on the number of internal spins or a better set of test directions is needed before interpreting a small calibration error. The cost of using more spins is visible in the [complete size table](majority-size.csv).

## Why the exact result works

Each perfect check forbids an entire family of wrong-majority patterns. Apply those four restrictions to **one** device. In some larger spin sectors a mathematical filter can obey all four. But on the original source every such filter favors the same input pole. No combination of them can accept the full input probability on both poles. Keeping every launch forces these sectors out. The remaining sectors respond like spin one half. Moving the marks to the equator removes that common bias.

This explanation uses a conventional two-qubit source, quantum probabilities, a fixed input channel, a selected family of collective rotations and a majority readout. It does not license a general rule about all instruments. The earlier [three-vote counterexample](verify.md) compared **different preparations** with one readout. Here four preparations are tied to one channel acting on the same source. The two results are consistent.

**Decision.** The geometry helps identify an experimentally important failure of approximate calibration. The exact result is a theorem about ordinary quantum devices. It cannot supply the independent physical origin of the probability rule, a fixed action scale or a shortest path in time. Next test whether a different finite arrangement of checks can control error without assuming the receiver size.

[Code](majority.py) · [Surviving spin sectors](majority-sectors.csv) · [Three-spin error certificate](majority-gap.csv) · [Counts](majority-counts.csv) · [Figure code](majority_plot.py)
