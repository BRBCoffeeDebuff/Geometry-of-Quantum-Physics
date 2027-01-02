# 59E · What if the meter cannot know the input?

[Proof](anyinput-proof.md) · [Checks](anyinput-check.md) · [Literature and protocol](anyinput-protocol.md)

Choose the hardware before learning which paths will be bright. Judge it by the most expensive input someone could send. For three paths and half interference, an occasional full reveal can cost **1/3**. The meter that always rules out one path costs at most **1/4**. That worst input lights just two paths equally. Lighting all three equally costs only **1/6**.

So even a meter designed to cope with every preparation can favor a partial answer. The price here is the total squared movement of all the pointers. The meter’s optical response is fixed. The person scoring the movement still needs the preparation to interpret the reports.

![Short lists and the lower bound for worst-case price at three and eight paths](anyinput.png)

Suppose instead we divide each price by the cost of learning the full answer for that particular input. **Both meters now tie for the best worst case.** Every best meter under this criterion reports a set of possible paths and treats those paths equally. The set could be all paths, two of them, or a single one.

The distinction matters for a physical explanation. A fixed height on each recording channel gives the absolute price. Changing the yardstick with the preparation is an extra decision. Neither rule forces every measurement to select a whole path. The gap in the eight-path plot asks whether we have missed a cheaper meter or a stronger bound.
