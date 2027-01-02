# Does light move each time we learn where it is?

[Research plan](../RESEARCH_PLAN.md) · [One pulse](../ONE_PULSE.md) · [Previous guide](what-the-third-port-fixes.md) · [Reproduce this chapter](#replay)

**The same sequence of answers can come from radically different movements of a wave.** Keeping a pair of waves available for a phase test puts a price on that freedom. It also exposes the extra assumption in trying to turn a changing probability into a physical record on our time surface.

## Try three readings

Store light in two paths. Each gentle probe of the second path says yes with chance 20% if it is empty and 80% if it is full. The classical comparison uses a straight line between those calibrations. After the first report a switch makes a surprise choice. Take two more readings, or join the paths and compare opposite phase settings on separate launches. No controller gets time to change the input after learning the switch setting.

Suppose every string of reports has exactly the probability given by a fair initial choice of empty or full. The column headed movement adds the absolute changes of load in one arm, in units of the total.

|Account|Chance two neighboring labels agree|Mean movement before the third probe|Phase contrast after the first|
|---|---:|---:|---:|
|Fixed but unknown empty or full arm, no coherent partner|68%|0|0|
|Start at half and make one possible jump|68%|0.420|up to 40%|
|Start at half and physically follow the estimate with aligned phases|68%|0.492|80%|
|Ideal quantum probe of one excitation|68%|no such current postulated|80%|

The first row changes the initial physical preparation. The last row uses positive square-root likelihoods on two amplitudes. Multiplying them gives the same joint probabilities as a weighted sum over the two possible occupations. Their product at the mixer gives the contrast. The comparison needs the same fixed detector calibration and a source with a prescribed total. A steady half with no changes gives only 50% agreement.

![Least movement compatible with a phase test on other trials](latefringe.png)

[Two readings](twolate.md) already put a price on moving action and passing information to the second meter. [A longer sequence](manylate.md) reveals why one jump can be enough. [The phase test](latefringe.md) proves the entire blue curve. In an engineered analogue, an independent transfer meter and the rapid switch are essential. The label law and the fringe cannot rule out an unrestricted controller.

## What becomes of the past?

A later observation can improve our estimate of what a detector saw earlier. Treating that improvement as an actual change to a sealed reading would allow the statistics of the file to depend on a later switch. [The spread detects the problem even when the mean misses it](earlierrecord.md).

There is a conditional route to whole readings. Demand that the same early meter rule apply at each updated probability, and require the later choice to leave the original distribution intact. [A calibrated bounded reading must then be zero or one](wholepast.md). The demand about the updated rule is substantial. Even a perfect argument of this kind leaves the conversion from one normalized unit to an amount of action unexplained.

## How the time geometry helps

Keep the duration fixed. Make the probes individually weaker while preserving total attenuation. Checking phase once **at a random time** and measuring adjacent report correlations on other launches forces the cumulative movement to grow at least like the square root of the number of changes. [Checking only at the end fails](weakcurrent.md). A controller can reconstruct the final wave just in time.

[The surface construction](../ActionScale/boundary.md) minimizes the integrated squared slope of a sheet with a time history drawn along its edge. It gives the action of a real traveling wave. Suppose another wave must write the changing estimate as the mean height in each time bin. With the full ideal report law and ideal random-time phase check, [the minimum mean action of that recording](recordedge.md) grows logarithmically with time resolution. Constraining only isolated points loses this conclusion. So does treating the numbers as calculations with no additional wave.

## Can we test it with a few measurements?

There is a trap. The two averages that bound movement are insufficient to price the recording wave. A controller can set the new amount from the last sign alone and use the clock to fade the fringe. It matches all neighboring tables and the average interference at every time. Its recording action stays bounded.

[One adjustable mixer exposes the copy](edgecheck.md). Set it from the reports so far to make one output dark for the predicted wave. At a random interruption in the 64-bin calculation, the copy sends 23.98% of the input there on average. The ideal instrument sends zero. This dark fraction together with one statistic of the uninterrupted histories bounds recording action even when the actual probabilities of the strings are unknown. With the stated calibration budget the example works at 64 bins and loses sensitivity at 1,024.

## Where this leaves the end-to-end explanation

|What we supplied|What it explains|What remains open|
|---|---|---|
|One measured field per traveling mode, an action norm and a boundary condition|The quarter-turn and a least-cost surface for time histories|Why a particular physical reader should use that surface|
|Two normalized amplitudes, an occupation probe and a phase reference|Record probabilities, conditional weights and interference in the ideal comparator|Origin of the single-excitation sector, its size and a lasting individual result|
|One actual share, calibrated fresh responses and a controller|A family of imitations with sharp tests of movement|A microscopic implementation and its energy sources|
|An additional signed recording field, fixed height and specified time bins|The resource cost of writing that history|Any reason nature must write it this way|

The conventional two-amplitude calculation is simpler for predicting the records. The geometry earns its place by showing what a physical recording would require. These are conditional proofs and reproducible calculations. We have no measured discrepancy with quantum mechanics, no derivation of a universal action step and no evidence of extra spacetime directions.

## Replay

From the repository root with the [recorded Python environment](README.md#replay) run

~~~sh
python3 -B OpticalStates/verify_monitored.py
~~~

The verifier regenerates eleven tables and eight figures in a temporary folder and checks them byte for byte. Each reader page links its literature screen, proof, data and controls.
