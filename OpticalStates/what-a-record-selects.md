# Can the cheapest wave record explain a single outcome?

[Research plan](../RESEARCH_PLAN.md) · [One pulse](../ONE_PULSE.md) · [Previous guide](what-the-record-predicts.md) · [Replay](#replay)

**No, for a calibrated wave recording the estimated path shares.** The surface gives a definite answer about cost. With three paths, it can be cheaper to eliminate one path than to announce a winner. A different scale even changes which of two binary measurements costs less. No lab results are claimed.

## Try three paths

Start with equal amplitudes. Watch the three pointers on a path meter. Each shows the probability for one path. Their initial readings are $(1/3,1/3,1/3)$. Price a change by squaring how far each pointer moves and adding the three squares.

| What the meter does | Possible reading | Mean price | Remaining interference |
|---|---|---:|---:|
| Tells us the path half the time, otherwise gives no hint | $(1,0,0)$ or unchanged, with equivalent labels allowed | $1/3$ | $1/2$ |
| Always tells us one path to cross off | $(0,1/2,1/2)$ or a permutation | $1/6$ | $1/2$ |

For the first meter, a full reveal costs $(2/3)^2+2(1/3)^2=2/3$. Half the time nothing changes. For the second, the price is $(1/3)^2+2(1/6)^2=1/6$ every time. Each pair retains half its interference because each path can yield two equally likely exclusion labels and only one is shared by the pair. Both meters give the same average output matrix for **every** input. An experiment must read the reports or use them to control another operation. The output light alone cannot distinguish these two instruments.

![Whole revelation and the cheaper intermediate lists](shortlist.png)

The [three-path test](shortlist-check.md) would look for a conclusive single label on half of launches versus none. The fixed devices are ordinary quantum instruments. Their reports can also be computed by classical conditioning on a label. An actual device must supply those reports and their likelihoods.

## Where geometry enters

The [time surface](../ActionScale/boundary.md) assigns a cost to the history of a traveling wave. The boundary value is the integral of the signed field over time. The smoothest interior gives its wave action. This is a mathematical extension of boundary data. The calculation does not require a physical fifth direction, accelerated light travel or a holographic universe.

Suppose a separate wave is required to write each pointer position exactly, with a fixed height per unit share in every time bin. For the schedules here the [least mean action](jumpcost-proof.md) grows as the expected sum of squared changes times the squared height scale and $\log(n)/\pi$, up to a bounded term. There are $n$ updates in a fixed duration. This is the reason to study that particular price. [Fixed positive writing error](softrecording.md) can remove the growth. The price is neither energy delivered to the detector nor a count of photons.

The conventional calculation for a report multiplies each path probability by its calibrated report likelihood and normalizes. Square roots of those likelihoods tell us how amplitudes interfere. These calculations already assume how probabilities enter. The extra surface explains a possible recording cost. It adds recording coordinates, height calibration, a bandwidth or time resolution and a physical preference for lower action. None is needed to predict the reports from a known instrument.

## Which assumptions matter?

| Question and result | What it still needs |
|---|---|
| [59A · Two paths](jumpcost.md) A gradual probe loses to a sudden choice on the share scale and wins on the angle scale. Two histories can attain the same least leading cost. | Aligned phases and an explicit choice of what to write |
| [59B · The ruler](fairscale.md) Demanding the same mean price for staged and direct answers forces linear interpolation of the endpoint marks. | A new invariance principle and distinct calibrated marks |
| [59C · Unequal inputs](biasedjump.md) For a tuned 70/30 meter silence moves the estimate toward balance. | Knowing how the light was split |
| [59D · More paths](shortlist.md) Lists with neighboring lengths achieve the exact minimum at every deadline for equal inputs. | Permission to keep track of the individual paths |
| [59E · Unknown inputs](anyinput.md) The largest price for a symmetric list meter is attained with equal illumination of some subset. | A decision about absolute or fractional price |
| [59F · All finite path counts](overlapcost.md) A single fixed meter using short lists attains the least worst absolute price. | Positive diagonal probes and calibrated pair coherence |

The [full theorem](overlapcost-proof.md) uses a random ordering to count all possible groups of lit paths at once. That order is a mathematical tool. The argument places no such device inside a detector. The exact list operators at special interference levels are [prior work](shortlist-protocol.md). The research record makes no claim of priority for the optimization result.

## Where the explanation breaks

A [different premise](../RayGeometry/jumps.md) requires the entire probability law to survive every splitting and regrouping of paths. With additional phase and ensemble assumptions it forces a whole answer or an unchanged signal. The cheapest lists use information about the subdivision and violate that premise. Simply optimizing the recording wave cannot substitute for it.

**Next test** · Establish which quantities must be monitored when a splitter is undone. Look for a bound on how much a meter could save while passing the measurable recombination tests. Keep the reports and the unused output. A comparison of the unconditional light alone must fail for the two meters above. A universal unit of action, the actual source of random reports and lasting detector marks remain unresolved.

## Replay

From the repository root use the [pinned environment](README.md#replay).

~~~sh
python3 -B OpticalStates/verify_selector.py
~~~

The isolated replay reproduced 11 tables and six figures byte for byte with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. The deterministic programs need no seed. The individual notes link the source commits, literature screens, proofs, numerical tolerances and proposed experimental decision rules. [Continue in the research plan](../RESEARCH_PLAN.md).
