# 45F · When three detectors say more than two

Imagine sending the same light toward three identical detectors. Combine the first two records into one yes if either reported. Compare that frequency with what one detector reports when given their combined share of light.

We are going to assume these frequencies agree for **any** group of the receivers. This is a testable claim about the apparatus. It does not say in advance that only one detector can fire.

Now suppose the single-detector rate follows the squared wave law whenever the light is sufficiently weak. The [dark-output argument](darksum.md) gave that conditional result. Split a little more light three ways. Each single port and each pair still lie in the weak range. A pair must report twice as often as one. If the two ever reported together, their combined chance would fall short of twice the single rate.

So no pair fires together. The full rate is the sum of the three individual rates. We have extended the weak law. **Repeat just four times to reach the full input.** We can use the same three receivers and adjust the light. Missing events are allowed throughout.

![A competing response passes two-output tests but violates a four-output inequality. Ordinary one-photon and mixed-source count records differ.](fourports.png)

### Why a single splitter is insufficient

A two-output experiment can pass for every splitting ratio, even when the answer about stronger light is wrong. In the orange example both halves report together 28.60% of the time at full strength. Divide each half again. A report in both halves now requires one of the four possible cross-pairs of quarters. Summing all four chances gives at most 9.48%. Those readings cannot belong to the same four-detector record.

A coherent pulse read by threshold counters also gives coincidences, for a different reason. Even its weak-light click probability is only **approximately** proportional to power. In the ordinary single-photon model the proportionality is exact before dark counts. Neither example contradicts quantum optics.

### What has changed

We can conditionally recover the squared probability of a strong optical port and exclude simultaneous reports among its subdivisions. We did not put a single excitation into the derivation. We did put in strong assumptions about which different arrangements of light and detectors give the same statistics. Splitting a selected output also leaves unanswered how the records of *different* outputs of the original interferometer fit together.

[Proof and limitations](fourports-proof.md) · [Joint probabilities and proposed test](fourports-check.md) · [Prior work](fourports-protocol.md) · [Plan](../RESEARCH_PLAN.md)
