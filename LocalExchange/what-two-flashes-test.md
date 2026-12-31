# Where did the phase of the first flash go?

[Research record](README.md#research-record) · [Replay](README.md#replay) · [Previous guide](what-the-open-path-tests.md) · [One pulse](../ONE_PULSE.md) · [Research plan](../RESEARCH_PLAN.md)

Send two short flashes into a receiver. Wait until both have arrived and read its output. Now repeat with a filter that removes three quarters of the light and delays the flashes. At the same deadline only the first flash has arrived. **Which reading is larger?**

It depends on what the receiver remembers.

Imagine a swing. A second push at just the right time can bring it to rest. Give it only a weaker version of the first push and it can still be moving when we look. Light has a similar freedom. Reverse the phase of the later flash by half a cycle. If the receiver combines the waves, it can cancel the first contribution. If it has already converted each wave to a separate amount of energy, those amounts can only add.

![Two flashes give a different result as we turn the phase in a receiver that adds waves. The power receiver gives a flat line.](coherent.png)

The [figure](coherent.md) uses a mild filter transmitting 98%. With the stronger 25% filter in the opening question, one [worked example](two-windows.md) gives **1.55% open and 4.31% filtered**. Both percentages refer to the entire original input. We kept the part still on its way in the accounting. The numbers are predictions. The observation time is set before looking at either outcome.

An ordinary optics calculation gives the answer in a line. For two contributions $a,b$, adding waves gives $|a+b|^2$. Adding the energies gives $|a|^2+|b|^2$. The difference $2\operatorname{Re}(\bar a b)$ can have either sign. Testing the flashes separately misses the difference completely.

## The cost of promising that the weaker path never wins

Suppose a receiver is meant to protect this comparison on **every** waveform. Require that a copy with power fraction $w$ delayed by anything from zero to $D$ always gives a reading at most as large as the original. Some arguments about [correlations between distant counters](what-the-open-path-tests.md) need an assumption of this kind. It is stronger than ordinary locality.

An old signal must leave enough of a trace to compete with the later arrival. If the instrument adds powers with a fixed response over time, [the shortest possible mean lag](memory.md) is

$$
D\frac{\sqrt w}{1-w}.
$$

At $w=0.98$ and $D=1$ ns the answer is 49.50 ns to two decimal places. At least [13.26% of the response area](remaining.md) must still lie beyond 100 ns. A clock that clears the receiver between gates changes this problem. If the two arrivals straddle the reset, the trace we counted on may be gone.

For a wave receiver the geometry tells us something further. Imagine drawing one arrow for each flash. Its length squared is the response. When we combine flashes their arrows add. If a combination cancels completely, a delay might remove just one arrow and give a surviving signal. To protect against this, each successively older flash must have a component sticking out of the space reached by all the younger ones. No combination of the younger flashes can erase that component.

With a continuous range of possible arrival times this takes [infinitely many independent directions](coherent.md). Assume also a fixed total sensitivity, measured by summing responses to a complete set of mutually orthogonal unit signals. As mean lag approaches the ideal minimum, **even the best possible pulse gets a vanishing share** of that sensitivity. The [limit proof](purity.md) and the [shorter projection argument](budget.md) make the hidden cost of ever finer time resolution explicit. This conclusion depends on the continuous model and the fixed budget. It gives no general limit on the speed of a detector.

## Can a few readings settle it?

The volume spanned by four arrows is the product of their successive perpendicular heights. A lower bound on each height gives a lower bound on volume. A random choice of signs for the four flashes measures the average squared length. If all four arrows line up, they can give a large response together but enclose no volume. This is why the [volume test](volume.md) can constrain many possible inputs using two calibration rates.

With equal time steps, delaying the train moves each surviving flash exactly into another slot. This gives [a tighter test](dark-train.md) of both unusually bright and unusually dark combinations. It still has a blind spot.

| Probe sent to the receiver | Combines waves with the fourth sign reversed | Adds powers |
|---|---:|---:|
| One recent reference flash | 50% | 50% |
| Four older flashes, signs chosen randomly, averaged | 12.5% | 12.5% |
| Four older flashes, all signs positive | 12.5% | 12.5% |
| Same four, reverse only the fourth sign | **50%** | **12.5%** |

Each row uses the same total incoming energy. The first three rows are the original grouped comparison. The fourth exploits knowing exactly which receiver we want to uncover. It suggests a useful follow-up on fresh preparations. It would be misleading to count it as a successful prediction of the original test.

## What this says about the larger question

The distance used here lies in the space of wave histories. It is the distance left after trying every cancellation by earlier available signals. The minimization is a calculation we perform to find a difficult test pulse. We have no evidence that light searches through future times to choose a physical route.

The [boundary picture](../OpticalStates/route.md) raises a concrete question for holography. What would a surface have to preserve to predict the result of the last row? The first three numbers alone cannot do it. A record of the relative phases and how the receiver combines them would suffice in this model. That extra information still needs a physical explanation.

For a specified receiver conventional optics is the shortest calculation. Geometry is useful when we ask what a whole class of unknown receivers must do. Both accounts here assume the squared-amplitude response. Neither explains one permanent mark, its action or why the input has the assumed quantum state. [Next](../RESEARCH_PLAN.md) we ask where phase information can remain when the probability of a mark is genuinely independent of the input waveform.
