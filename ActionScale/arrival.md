# 33F · Can a perfectly sharp change travel?

[Research record](README.md) · [Test fixed in advance](arrival-protocol.md) · [Proof and finite-time bound](arrival-proof.md)

Imagine a source next to the first spin of a row and a receiver at the last. A source changes the system, then leaves it alone. Suppose every possible source operation changes the **total energy of the interacting system** by an exact amount for that operation. Can the receiver later tell whether the source was used?

**No, under the same fixed generator and the complete local operation described below.** Each transition acquires only an overall phase as time passes. It can be applied before or after the free evolution with the same statistical effect. Imagine applying it at the very end. An operation confined to the first spin at that moment cannot change a simultaneous, unconditional reading of the last one. This is a consequence of ordinary quantum evolution.

The qualifications are important. A definite energy deposited in a detector is different from a definite change in the Hamiltonian of the whole apparatus. A single photon can occupy a range of frequencies. Energy conservation during propagation is perfectly compatible with a moving signal. The result does not rule out single photons or sharp detector records.

![All trials count. With a weak coupling it takes much longer for the first spin to affect the last one.](arrival.png)

## Where the reasoning breaks

Use three spins and a source that raises the first if low or lowers it if high. Include both outcomes. The links let an excitation hop. When they are on, changing the first spin can change the link energy too. The cost of the local operation is then spread over several possible energy differences. We used the **same** links when preparing and evolving the system.

| Link strength | First time the end occupations exchange | Rise in remote probability |
|---|---:|---:|
| .30 | 7.405 | .58383 |
| .10 | 22.214 | .59816 |
| .02 | 111.072 | .59993 |
| 0 | Never | 0 |

These [computed times](arrival-times.csv) use a common unit of energy and an action scale set to one. The near-sharp limit works at a fixed deadline. Allow the waiting time to grow without bound and the weak link still carries a large signal. At .02 the change at time 12 is only .000490. The [local thermal comparison](local.md) bounds it by .288 using exact model scores. With the stated finite calibration the ceiling can weaken to .956. A rigorous upper bound can have little experimental power.

There are two further ways to break the conclusion. Certify the cost with the links off, then turn them on. Or check only the successful branch while the other branch launches a signal. [Both controls](arrival-broken.csv) produce a remote difference. Ignoring trials where the selected branch failed would miss the second mechanism.

## What a receiver would report

Prepare the three spins independently on each trial in the **joint** thermal state with links .30 already on. Randomly choose a local source operation or leave the source idle. Record both source outcomes, timing and a high or low reading of the last spin at time 7.405, with misses logged. The predicted high rate changes from **.20808 to .79192**. The [simulated experiment](arrival-test.csv) used 4,096 trials per setting and found a difference .59180. The frozen test rejects zero influence above .20, assuming at most .02 absolute bias per rate. Calibrate the exchange, link stability, timing, readout and unintended drive at the receiver separately. This is a positive control for propagation when the exact-gap premise fails.

Observing only successful trials is a different experiment. Initial correlations alone can change the conditional last-spin statistics immediately. No remote observer can use that update without learning the source result. The unconditional comparison keeps every outcome and measures a real local difference after interaction. A spin chain with finite-time exchange says nothing about superluminal influence.

## Decision for the research program

The useful distinction is between a wave with enough spread to travel and a recipient that later gains a fixed amount of action. Requiring a perfectly sharp change of **total interacting energy at launch** would obstruct signaling in this model. The same argument does not fix the recipient's action. In fact the proof supplied a common action to define the time evolution. The next useful test must keep a separate account of the final detector and of anything that pays for switching or stores the remaining energy.

[Replay](README.md#replay) · [Solver](arrival.py) · [Time series](arrival-data.csv) · [Branch costs](arrival-check.csv) · [Calibration budget](arrival-budget.csv) · [Plot code](arrival_plot.py)
