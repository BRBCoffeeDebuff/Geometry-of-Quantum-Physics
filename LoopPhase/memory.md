# 29J · What should a detector remember when we run it backward?

[Research record](README.md) · [Protocol and sources](memory-protocol.md) · [Derivation](memory-proof.md) · [Numerical tests](memory.py)

Take a pair of devices that can each store zero, one or two units of energy. When both have one unit, a lamp can flash. In one machine that is all that happens. In the other, every flash accompanies a transfer of one unit, equally often to the left or to the right. Both displays claim no energy changed hands. Their average readings agree. Their flash rates agree. Now reverse the controls with both lamps switched off. **Those flash rates still agree, at every pair of temperatures.** The missing runs are the ones that would have begun with a lamp already on.

![The two machines give identical flag rates with a blank start. With random reverse preparation one returns to blank more often.](memory.png)

## What would the instrument see?

Use a reversible two-state register as the lamp, isolated during the gate. Prepare each store separately with a calibrated thermal distribution. In units where the energy step is one, take inverse temperatures .2 and 2.2. With full contact the forward lamp lights on 3.245% of launches in either model. Now start a separate reverse series with a fair random bit, independent of the stores. Reverse the **entire** gate, including the register interaction. Count how often the bit ends at zero, including every launch in the denominator. The rates are **50.000%** for the still machine and **54.482%** for the transfer machine. The more heavily occupied of the two unequal energy configurations has more opportunities to return. With equal temperatures this contrast vanishes even when the transfers are real. At the held-out (.7,1.4) the rates are 50% and 50.686%.

**Simpler check here.** If separate final energy histograms are available, look for the missing middle level in either store. Its population falls by 3.245 percentage points in the transfer model. No reversal is needed for that comparison. The broader [exchange question](exchange.md) concerns instruments that can read ensemble means and pointer frequencies but cannot resolve each energy change. The counterexample only hides from that restricted record.

For the single prespecified reverse test, allow total systematic error at most .001 in each rate. With **2,160 independent launches**, reject the still device for **1,137 or more** returns. [Binomial tails](memory-cost.csv) give size at most .00968 and power at least .9502. In [10,000 simulated batches](memory-trials.csv) per nominal device the rejection rates were .71% and 95.95%, with Monte Carlo standard errors about .084 and .20 percentage points. The other rows are diagnostics. No laboratory run has been performed.

Calibrate the two energy distributions, independence of the bit, control angle, phase reversal, memory basis and both readout errors separately. Bound drift by interleaving controls. A fraction h of launches with unknown readout widens the possible return fraction by h. Count unknowns against rejection and include their worst-case effect on power in the allowance. A lost run and a known nonblank outcome have different meanings. A null result tests this specified moving device at the stated sensitivity. It says little about slower exchange, extra reservoirs or an unknown coupling.

## What survived?

* [The proof](memory-proof.md) salvages the payment test with a freely randomized reverse memory and a known finite weight. It also explains why a fresh blank happens to work for a reversible register that adds and subtracts source tags.
* The memory has a physical cost. A local erase from the forward flag distribution in this example removes .1432 nats of entropy in the ideal limit. A fresh reverse bit has a different budget. Counting lost trials, preparation and disposal changes the feasibility of the protocol.
* The geometry is the overlap of two spaces of states. Preparing only a blank can miss a whole direction. Both a quantum transition calculation and a classical stochastic model with the same transition probabilities predict the results. The test supplies neither the probability of a single event from geometry nor a universal energy step. The two units, statistical rule and ability to read the bit were supplied.

[Full example](memory-data.csv) · [Missing preparations](memory-support.csv) · [Five-state counter](memory-counter.csv) · [Random gates](memory-random.csv) · [Figure source](memory_plot.py)
