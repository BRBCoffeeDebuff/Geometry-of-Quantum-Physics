# 44J · The clock and the empty port disagree

[Plan](../RESEARCH_PLAN.md) · [Screen](armclock-protocol.md) · [Proof](armclock-proof.md) · [Replay and test](armclock-check.md)

The [three-path argument](thirdpath.md) recovered a common amount from a rule about a clock. Can a clock coupled reversibly to a wave explain the rule?

Split the wave 70/30. A bounded pointer on the 70% arm turns through an angle proportional to the amount passing through. Every pulse starts with the same action, so every pointer reading agrees. Then delay the 70% arm by half a cycle and undo the splitter. The returning waves subtract. The amplitude is $.30-.70=-.40$ of the original. The returning action fraction is $.40^2=.16$.

| Measurement | Ideal prediction |
|---|---:|
| Squared length of the mean unit pointer | 100% |
| Classical wave fraction returning | 16% |
| Frequency of the entire classical pulse returning | 0% |
| Probability both units return for an ideal two-quantum input | 2.56% |

![An exactly reversible pointer and the three different meanings of return](armclock.png)

We included the reaction of the pointer on the wave. We can start the pointer on its equator, where this reaction vanishes, and reverse the complete operation afterwards. The disagreement remains. A measurement of the pointer direction is a different experiment from asking whether the other port is empty.

This is a counterexample to obtaining the proposed clock rule from reversible coupling alone. Conventional quantum mechanics gets a squared average by projecting the recombined state onto the state originally prepared. The next question is whether another physical operation can account for that projection.
