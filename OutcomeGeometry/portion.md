# 35J · Do the marks carry equal energy?

[Design and sources](portion-protocol.md) · [Proof and error analysis](portion-proof.md) · [Energy readings](portion-outcomes.csv)

A pulse delivers two units of energy. Did it arrive as two equal amounts, one indivisible double amount, or half a unit together with one and a half?

Let the pulse enter a splitter with a 61.803% chance for each independently moving part to reach the large arm. Put an energy meter on each exit. Each meter reports the total it receives, including zero. We do not ask it to count.

Two facts about the repeated readings help.

1. **An empty arm tests the total.** The small share is exactly the square of the large one. If three parts arrive independently, the chance they all reach the large side is the large share cubed. The chance they all reach the small side is the square of that probability. These two empty-arm readings let us check whether the total energy correctly predicts the number of parts, even though that number is hidden.
2. **A fluctuating imbalance tests the individual amounts.** Big pieces make the readings swing more. At the same total and number of parts, the smallest possible swings occur when every piece is equal. Once the first test holds exactly, the second measures the excess from unequal amounts.

The unusual split is a way of obtaining two related probabilities in one experiment. It gives no evidence that this ratio is built into nature.

## Try the four inputs

Every row delivers exactly two units. The two dimensionless scores below are averages from the [explicit probability table](portion-data.csv). Individual readings fluctuate.

| Amounts before the splitter | Total check | Partition check |
|---|---:|---:|
| 1 and 1 | 0 | 0 |
| ½ and 1½ | 0 | .125 |
| A single 2 | .055728 | .500 |
| Four halves forced to travel in pairs | 0 | 0 |

Under **independent routing of amounts determined before the split**, exact zeros for both mean scores imply every arriving amount equals the unit being tested. Arbitrary correlations among the amounts and the number of arrivals are allowed. Empty runs are included. An empty source passes vacuously.

![Two scores separate three inputs with equal total. Permanently paired halves pass both checks. The partition score of unequal parts falls toward zero in bright pulses.](portion.png)

## The informative failure

If two halves never separate, the meters see one whole. With four halves bound into two pairs, even the **entire joint distribution** is identical to that of two whole units. Giving an electronic amplifier a fixed payout for any arrival can hide the original energy too. Loss of a whole unit before the splitter also passes. The result concerns only independently routed amounts recorded by the calibrated meters.

A bright beam can be especially misleading. With 128 parts, half of size .5 and half of size 1.5, the partition score falls below the proposed .002 systematic allowance. No part has the right size. Two tiny observed scores cannot guarantee that all amounts are nearly identical.

## What to measure

Use a common narrow frequency band, one occupied input, a vacuum auxiliary, and two calibrated energy-absorbing receivers. Verify the split with independent power measurements and vary the direction of the apparatus. Calibrate zero discrimination, loss, linearity and noise with blanks and energy injections. Compare to a candidate energy $e_0$ set separately. A meter reporting an integer only after dividing its signal by that same candidate can predetermine the answer. Keep both raw energies from every clocked launch, with explicit accounting for missing and unready responses.

The [design](portion-test.csv) uses 35,642 independent launches for the two specified controls with a .002 adverse bias allowance and at most .01 probability of a false rejection across the two checks. This is a feasibility calculation. No experimental data have been collected. With two well separated known spectral lines and sufficient resolution the raw histogram may be simpler. These scores target arbitrary unknown pulse mixtures and use only zero events, a function of the measured total and a squared difference.

## What did we explain?

We have a conditional way to **check** an amount without supplying a number distribution. Standard quantum optics with one narrow frequency predicts the same readings for ideal absorption at $e_0=\hbar\omega$. A classical source of equal energy grains passes too. The experiment does not explain why nature should choose that amount, why the ratio $e_0/\omega$ would be common to different sources, or why one particular outcome occurs. The remaining question is whether the assumption of independently routed energy packets can itself be replaced by a symmetry of observable energy readings.
