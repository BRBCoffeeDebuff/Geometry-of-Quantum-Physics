# What a meter can change

[One pulse](../ONE_PULSE.md) · [Previous guide](what-half-a-step-can-hide.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

**A splitter can tell us how a wave changes with angle. It takes an extra measurement to tell us whether the apparent size of a payment belongs to the light or to the meter.**

Send five units through a balanced splitter. Count all five, then repeat using a meter that samples two and scales up. Seeing both sampled units on the left earns a reading of five. That can happen even if the other three went right. The second meter is right on average. Its step is two and a half. Both meters pass our geometric test of the balance between angular sensitivity and fluctuations.

![What two good averages can conceal](recount.png)

### Three things we can now separate

1. **Reading a number.** Given the usual optical input and a privately randomized phase, [81V](recount.md) classifies the meters that pass the test exactly, assuming the mean is right at every angle. They act like counting a sample and scaling it up. The phase scan also shows how a single direction can miss a coherent response.
2. **Paying that number.** If the left pad only received two units and pays five, three units have to come from somewhere. [81W](paythesample.md) gives the exact storage price for a device that works across the whole angular sweep, including near a dark port. A local list of marked positions achieves the bound. Independent measurements of stored energy can test it.
3. **Paying on time.** Even one setting can expose the cost of a changed distribution. [81X](oneanglebank.md) proves a sharp long-run bound for fixed initial charge and independent payments. Yet simply delaying every pulse by one launch preserves the entire distribution indefinitely with finite storage. To test timing we need something that tags each launch.

### Where this leaves geometry

The [time-domain wave calculation](../ONE_PULSE.md) and the phase geometry describe continuous action. Here we deliberately start with the standard quantum optical input to ask how much a meter can hide. Even in this favorable case, angular efficiency alone fails to pick an action scale. The optical unit entered with that input. We have no derivation of a universal unit from a shortest path, an auxiliary boundary or a time direction.

The simplest conventional calculation is a binomial splitter followed by ordinary sampling. Geometry is useful here because it identified a false positive in our proposed diagnostic. The next test will vary the splitter fraction privately from one launch to the next and ask how much that reveals about the same launch.
