# Can the first part of a pulse give away the setting?

[One pulse](../ONE_PULSE.md) · [Plan](../RESEARCH_PLAN.md) · [Studies and replay](README.md) · [Previous question about 70/30](what-seventy-means.md)

**A tiny delay can give a detector enough information to imitate a photon.** This is a mathematical result for an ideal reader. It would have to recognize a vanishingly short piece of wave with unlimited precision. We found a way to keep the early piece from giving away the setting, and a way to measure how much light that costs.

## Try three switches

Imagine a pulse split into two paths. Part of the second path can be diverted into lamp C. The rest meets the first path again and goes to lamps A and B. Start with a quarter of the wave power in the first path.

If you watch just A and B, it is easy to imitate a single photon. Before each launch draw a random number between zero and one. Suppose the two powers are .6 and .3 of the input. A signals for numbers below .6 and B for numbers above .7. The gap gives .1 for neither. The same rule works for all phases and tap settings. This is possible because the two powers never add up to more than one.

**Now watch C.** Use [these three settings](watchedtap.md) in random order. The entries are fractions of the incident action.

| Tested pair | A | B | C |
|---|---:|---:|---:|
| AB | ½ | ½ | 0 |
| AC | ½ | 0 | ½ |
| BC | 0 | ½ | ½ |

We chose the phases so that each repeated half pulse has the same shape **and angle** at its lamp. Give the lamps any common instructions before the setting is drawn. Let each use only its own incoming wave and those prior instructions, including whatever randomness it needs.

Can the lamps always make exactly one of the tested pair light? If A and B disagree and B and C disagree, then A and C agree. At best **two of three** pairs disagree. A single photon with perfect counters gives **three of three** by the ordinary rule of adding the probabilities of the two possible detections. Count every launch, including blanks, two marks and the third lamp's signal.

The triangle argument is known. The [optical implementation](watchedtap-protocol.md) shows what must physically match. The three rows use different preparations. This is a test of specified local inputs, with no general conclusion about Bell locality. The ideal counts in this table alone are also attainable by sending a particle randomly to one of the two designated lamps at the source.

## Why a small delay matters

Delay the second path slightly. At first A and B each see only the first path. A reader that knows the original pulse can remember the angle and strength of this piece. Once the two waves overlap, subtract the known first wave. How much of the second wave is missing? That tells the reader how much went to C.

C can take a strip of the right width from the middle of the random number line. A and B then work in from opposite ends without touching that strip. While they are waiting to learn its width, there is enough room at each end for their earliest signals. [The construction](earlypiece.md) even matches the time distribution at **every** lamp. It assumes a known pulse clock, constant path coefficients, unrestricted processing and a precise phase reference. Its sensitivity must diverge as the delay goes to zero. It assigns a signal without supplying the energy to write it.

![Waveform overlap and the sensitivity required to use a shrinking gap](earlypiece.png)

## Make a decision before the clue arrives

Send several short pieces of one wave. Arrange the path delay to be one piece apart. Keep the first phase the same across the three settings, then [switch in a gap](beforetail.md) before the first overlap. Each tested lamp can see exactly the same wave in both its tests through the last prompt piece. Freeze the answers then. The extra piece still on its way in the longer path can betray the setting only **after** that decision. Record it separately. A late arrival still counts as a trial.

![Repeated fields agree before a deadline and separate afterwards](beforetail.png)

Can we lose less light at the deadline? Each prompt piece has to be strong enough to cover up the difference in what arrived by the longer path. Spending just enough gives [a constant ratio between successive powers](decaytrain.md). That requires retuning the initial split and the tap. With three pieces the best ideal design puts about 62%, 27% and 11% of the power into them.

| Three pieces | Ideal one photon | With specified losses and source impurities | Simulated, 30,000 launches each |
|---|---:|---:|---:|
| Equal pieces, original settings | 83.33% | 68.66% | 68.36% |
| Fading pieces, changed split and tap | 87.92% | 72.40% | 73.12% |

The noisy example assumes a 3% chance of vacuum, 96% chance of one photon, 1% chance of two, 85% efficiency and a .01% chance of a false mark per early lamp. Only the second row was designated for the .70 threshold test. These numbers are calculations and simulations. No physical detector was tested.

## What could overturn the comparison?

* [Loss](tapefficiency.md) can make the entire ideal experiment at zero delay reproducible by local instructions. For the quarter split, with equal efficiencies and no dark counts, the exact cutoff is two thirds.
* [A timing hint](timedpair.md) that lets a lamp guess its partner with 55% success can raise the ceiling to 72.67% with independent uniform timing shifts, or 70% with Gaussian shifts. An exposed copy of the random shift can raise it to 100%.
* [A static phase plate](beforetail.md) gives the same counts as switching in the equal train. It leaves an early clue. Matching powers or timestamps alone cannot close this gap. Even a very faint signal in another mode may defeat the comparison.

First calibrate all the fields, switches and actual latch times independently. Test whether the receiver can learn the setting from any extra input before the deadline. The six [registered tests](README.md#research-record) use seeds 66023–66026 and 67001–67002. Adding their stated false rejection bounds gives less than $10^{-14}$ if all respective assumptions, independence and calibration budgets hold. This conditional bound excludes exploratory comparisons, all other notes and the probability that the premises fail. In particular, it assigns no probability to an unrecognized setting clue.

## A physical limit on the ideal slot picture

[The filter check](erasepath.md) changes what we can conclude. With an ideal rectangular pulse, a clocked filter can hide a delay anywhere up to a quarter of a pulse width and still keep 87.5% of the light in each filtered arm. A physical one-photon amplitude has frequencies bounded below. Requiring a fixed linear filter to give exactly the same complex wave over even a small open range of delays then erases all of that light. Matching seven calibration points did not guarantee a match at an eighth.

The same frequency restriction rules out distinct complex pulses with perfectly identical beginnings and different endings. This concerns the entire complex amplitude. It does not tell us how much of that amplitude a real causal lamp can access. The ideal example identifies which information matters. An actual experiment would have to bound what the receiver could infer.

## Where this leaves the geometry

The wave calculation uses two path amplitudes, a tap fraction, two phases and a known temporal profile. Ordinary optics propagates those amplitudes. With an excitation number and a counter law it gives all eight patterns. The added shared coordinate in the classical account reproduces a remarkable range of records, then fails when the same local inputs recur. The three-bit argument is simpler than a microscopic simulation for recognizing that failure.

Time here orders what a reader can know. The [distance between histories](what-sliding-loses.md) quantifies how hard an ideal reader must work. The [boundary description](what-a-boundary-predicts.md) gives other useful timing constraints. Neither calculation selects a physical shortest path for light, derives the photon or explains why one material record has a particular energy. The cost of a mark still matters even in a low-efficiency apparatus where a local rule can account for all the count rates.
