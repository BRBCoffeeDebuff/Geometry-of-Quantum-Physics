# Could two counters share a clock?

[One pulse](../ONE_PULSE.md) · [Previous guide](how-much-was-in-one-pulse.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

A device divides light 70/30. One detector fires on 70% of trials and the other on 30%. They never fire together. Does that prove the incoming energy traveled in one indivisible packet?

Here is a counterexample for those records. Both detectors have access to the same random hand position, measured in turns from zero to one. The left detector accepts the first 70% of the dial. The right accepts the last 30%. At every split each detector needs only the local fraction and its clock. The records look perfect, even if a wave actually went both ways. The example reproduces the records by assumption. It supplies no reason why either counter should deliver a fixed amount.

## A hand that shows only the quarter

Suppose the detectors can agree on the quarter but place the hand independently within that quarter. For a 70/30 split the cut is in the third quarter. If that quarter is selected, the left detector accepts 80% of its positions and the right 20% of its own. The chance of both is $0.25\times0.80\times0.20=0.04$. There is also a 4% chance of neither.

![When loss permits two counters to avoid reporting together](fewthresholds.png)

Could a cleverer use of four shared instructions do better? If one detector's firing probability always increases or stays fixed as its power rises, [the best average over all power splits](fewthresholds.md) is exactly 1 in 24 at perfect efficiency. At 95% it falls to 2.2456%. At 75% they can avoid doubles altogether. Loss gives the two acceptance regions room to miss one another.

## Three ways to test the explanation

| What we can control | What to try | Where it can fail |
|---|---|---|
| A sequence of fixed powers | [Nine splits](ninecuts.md) bound the worst coincidence from the measured rates alone. | Coarse sampling can miss every peak. |
| A calibrated efficiency for experimental design | [Four carefully chosen splits](fourcuts.md) suffice to challenge four instructions. | A hidden response can reverse direction even when the average keeps rising. |
| A third port for excess light | [Four full splits and three partial ones](nextsplit.md) allow those reversals. | A changed delay or waveform can reveal which other detector setting is in use. |

In all three, keep the triggers when neither detector responds. These are proofs and synthetic counts. None comes from a new laboratory experiment.

## What the geometry buys

The strip picture makes a resource assumption visible and gives a short experiment. Standard one-photon optics predicts the whole ideal table immediately once we assume one excitation in the input and an empty spare port. The shared clock picture adds a preparation and two detector laws. It has yet to explain the input or the amount. A shared quarter-turn operation on wave components does not synchronize detector clocks.

The count of instructions is also a weak place to stop. A clock that reports a continuous but slightly uncertain angle has no obvious integer label count. The next comparison should use its actual measured error law.
