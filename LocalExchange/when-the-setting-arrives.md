# When does the next setting arrive?

[One pulse](../ONE_PULSE.md) · [Previous guide](who-can-pay-in-time.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

Suppose two pads hold a spare pulse of energy between them. A divided wave arrives on each trial. The pads have to pay its entire energy to one load. We found that this can give the usual probability at each setting and still fail on repeated trials. A link between the pads can repair the correlations.

**Exactly when do we choose the next split?** If the controller already knows the next setting, it can send energy only where it will be needed. If the setting is still unknown when the link closes, it has to be ready for every setting.

## The cost of keeping the answers independent

Use one pulse of energy as the unit and choose the split fraction uniformly. The entries are the least mean amount crossing between gates under the stated control model. The first column of prices starts with the ordinary uniform complementary reserve and pays for only one reset. The last column counts repeated payments over a long train.

| How much the controller knows | One reset | Sustained price |
|---|---:|---:|
| Nothing about the next choice | 16.67% | 16.67% |
| Which pad will get more light | 10.42% | About 14.00% |
| Which of four equal ranges | 6.77% | About 12.91% |
| The precise split | 2.78% | 11.46% |

The two intermediate sustained entries are simulations of a proven optimal controller. The other entries are rounded analytic results.

* [One reset](splitnotice.md) can leave the stores in an awkward condition. The last gate never has to pay for that.
* [Repeated payments](longcross.md) frequently empty one store entirely. Even a controller knowing the whole future cannot beat the long-run price attainable with just the next setting announced.
* [Partial advance notice](rangecontrol.md) has a simple solution. Keep track of where the current balance ranks among possible balances consistent with the previous answers. Move the amount just enough for every still possible threshold to give the same answer as the rank. Update the rank on the part that remains possible after the payment.

![Energy traffic after many trials falls as the controller receives more accurate information](rangecontrol.png)

## How this bears on time and geometry

At fixed settings the ordinary photon calculation multiplies the individual outcome probabilities. All the different controllers above give those same labels in distribution. Their **internal energy flow** differs. To test a proposed physical implementation we need measured energy, limits on the stores and a time when the last transfer can reach its destination. A clock on a click is insufficient.

The controller can operate in normal time order. A lower bill when it gets the setting earlier provides no evidence that light has used information from the future. A boundary description of the same history would have to reproduce these timing and payment constraints.

One mathematical shortcut deserves suspicion. The controller carries a real number with unlimited precision and can change abruptly at a threshold. A two-component wave already has a relative phase and an intensity split. Can those two physical coordinates perform this job with a smooth evolution? That question matters more for an end-to-end explanation than further optimizing the electronics.
