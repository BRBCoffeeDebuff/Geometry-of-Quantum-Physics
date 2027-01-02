# What the source knows before the switch

[One pulse](../ONE_PULSE.md) · [Research plan](../RESEARCH_PLAN.md) · [Previous guide](what-swapping-changes.md) · [Studies and replay](README.md)

**A detector that saves a little energy can hide a split beam. Whether the source learns about earlier optical settings changes how long it can keep doing this.** We found a test using the pattern of heat deposits at two receivers. Its simplest proof comes from asking how many different ways the experimenter could have set the switches while the same light pulses still paid for all the observed heat.

This is a mathematical proposal with simulations. It has no experimental result.

## Try it with two lamps

Each pulse carries one reference unit of energy. The operator randomly chooses which of two optical mixers to use after a pulse is committed. Both mixers have the same two lamps A and B. The lamp that receives a whole unit can pay for a heat deposit. A lamp with a fifth of a unit saved can also do so when it receives only four fifths.

Set the angle between the two analyzer directions to about 26.57 degrees in the plane of the two wave amplitudes. The squared cosine is .80. A wave aimed perfectly at A for one mixer will therefore send 80% to A for the other.

Suppose A has the spare fifth. The source guesses the mixer and aims at A. Either the full pulse arrives and A keeps its fifth, or A spends its fifth and B keeps the other 20% of the pulse. If the source learns which mixer was used, it knows where to aim next. A fresh fair guess and a fair initial choice of lamp make **every recorded sequence** look like independent fair coin tosses. [Proof and physical cost](bankswap.md).

Now forbid all information about switch choices from reaching the source during the block. It can still plan all its pulses jointly. It can even share a plan with the receivers. But it has to live with that plan for every possible setting sequence.

## Why a long run is revealing

Take one launch from the plan. To pay A, at least about 80% has to arrive at A, even after allowing for the reserve. To pay B, at most about 20% can go to A. The two mixers can change A's share by at most about 45 percentage points. That's too little to bridge the gap. So when the two lamps can pay at all, **which lamp pays on that launch is fixed by the plan**.

If A keeps paying, every bit of light sent elsewhere reduces its reserve. Ten straight payments to A require a particularly favorable sequence of mixer choices. Of the 1,024 possible settings for those launches, a fixed program can work on at most **11**. This count includes arbitrary incident phases and unresolved modes seeing the same optics. [The exact single-run result](oneprogram.md).

![The optical capacity of a run and the failure of checking possible settings two at a time](oneprogram.png)

A geometric surprise made the count sharper. Take four lists of analyzer settings. In a [five-launch example](oneprogram.md#a-concrete-failure-of-pairwise-geometry) any two lists can be served if we get to design a new wave program for the pair. Trying to serve all four with one program costs more energy than the apparatus can store. This is where joint geometry helps more than comparing distances two at a time.

## What the observer would do

Keep a record of both lamps for 15 launches. Give a block zero credit if any gate is missing, ambiguous, multiply paid or fails its energy checks. Keep it in the total. Otherwise split the letters into consecutive runs at the same lamp and multiply their weights.

| Length in one lamp | 1 to 3 | 4 | 5 | 6 | 7 | 8 to 15 |
|---|---:|---:|---:|---:|---:|---:|
| Weight | 1 | 2 | 4 | 8 | 16 | $2^r/(r+1)$ for length $r$ |

For **AAAA BBB AA BBBBBB** multiply $2\times1\times1\times8=16$. Long runs give large weights because they require a particularly fortunate set of switch choices. Under the isolated wave hypothesis this cost keeps the expected weight at most one.

For an equally mixed photon, the conventional derivation is short. Its two-mode state $I/2$ is unchanged by either mixer, so each clean payment chooses its lamp fairly. With independent 95% probability per launch of a clean fair payment, the conservative mean weight is **3.391**. We counted all 32,768 complete records. The mean alone is a poor decision rule because a few rare records carry large weights.

[The proposed test](oneprogram.md#what-a-laboratory-would-count) uses 303 blocks, or 4,545 launches. Multiply $(15+W)/16$ for the observed weight $W$ of every block. At the specified end, a product of 1,000 or more challenges the isolated wave model. The conditional false rejection bound is .001. The chance of missing the predicted photon effect is below .048 under the stated model. These bounds depend on all of the calibration assumptions.

## Where the argument could fail

* **An information path.** Earlier settings could reach the source or affect later optical hardware. Switching off a nominal feedback cable is insufficient unless the possible pairs of fractions are independent of every setting in the block.
* **A hidden supply.** This test counts physical energy, including an upper bound of .20 on all usable energy already stored across the two lamps. A weak beam can trigger a powered detector. Its digital click does not certify an irreversible payment from the light.
* **A calibration error.** The theorem uses a per-launch ceiling 1.0001, a lower heat guarantee .9999, squared overlap .8000 within .0001 and fresh fair settings. The power calculation also needs independent guarantees covering source occupancy, losses, multiple photons, dark heat and recovery. A 95% detector efficiency alone is insufficient.

The closest conventional wave description uses two intensity fractions per launch, the stored balance and a rule for payment. It predicts the energy budget directly. The photon description needs a prepared state, a measurement and a model for losses and records. The feedback imitation also needs the shared initial location of the reserve, access to past settings, a wave aiming rule, and a local threshold. It is the more complicated explanation of a fair independent sequence.

## Which failed ideas were useful?

| Idea | What happened |
|---|---|
| Treat isolation as fresh randomness | [One fixed aim](freshpulse.md) fooled the proposed test without any feedback. |
| Assume all programs pay on every setting | [Half a unit](halfstore.md) gave a clean alternation proof. [Debiting failed records](shortwords.md) exposed a prohibitive loss tolerance. |
| Keep the analyzers 45 degrees apart | [A smaller angle](tiltedports.md) made a simple inequality possible. |
| Count disjoint fours only | [Scanning](runpacking.md) worked at 95% reliability with a much smaller reserve. [Entire runs](wholeword.md) cut the sample size and relaxed the calibration. |
| Give extra credit for three equal letters | A wave aimed between the analyzer axes pays three times for every one of the eight settings. The original score failed. |
| Satisfy each pair of settings separately | [A single common preparation](oneprogram.md) tightened the bound from 7,620 to 4,545 launches. Whether neighboring runs can both reach their maxima remains open. |

## Where this leaves the larger question

The [geometry of time histories](what-sliding-loses.md) helps describe interference. A [boundary representation](what-a-boundary-predicts.md) can constrain the timing of a response. Here the geometry is the angle between two directions in **amplitude space** and the set of histories compatible with a fixed energy budget. The order of information matters. A path of least distance does not specify who knew a setting when.

None of these studies derives an elementary unit of action. Scale every energy in the lamps, pulses and thresholds together and the calculation is unchanged. The photon comparison takes the energy of a photon at the chosen frequency as input. A holographic description would still have to explain how the boundary fixes that scale and realizes one irreversible outcome. There is no evidence here for an extra spacetime direction or a departure from quantum mechanics.
