# 34Q · What two photons can tell a clock

[Research record](README.md) · [Prior work and fixed comparison](joint-protocol.md) · [Proof](joint-proof.md)

Compare the same light pulse with an independently prepared copy. We have to accept the original every time. Can we catch a shift more often than by looking for light at the dark exit of a balanced splitter?

**Yes, even with both total energy and photon number fixed in every allowed transition.** For the specified unit shift, the best possible comparison under those two restrictions accepts 58.97% of shifted pulses. The balanced splitter accepts 59.45%. The difference is about 48 pulses in 10,000. These are theoretical rates, including every trial with no photons.

## An extra question inside one brightness reading

A single photon of known energy has a known color. Two photons sharing four energy units might carry two each, or one and three. Energy and number agree. A time shift can give those two possibilities different amplitudes even when both photons came out on the bright side of the splitter.

The original has a known pattern across all the ways to share the four units. The extra question is whether the whole pattern still matches. At a shift of one, after removing a common phase, the shifted amplitude relative to the original is $\cos^2(1)=.292$ for two and two. It is $\cos(.5)\cos(1.5)=.062$ for one and three. A coherent comparison can detect part of this change. Counting each color separately loses the relative phases needed for the test.

![Two examples of the shifted bright amplitude across energy divisions. With the chosen pulse, trials containing two and three photons contribute most of the improvement.](joint.png)

## How much is this worth?

| Which distinctions must the comparison preserve? | False match on a unit shift |
|---|---:|
| [All individual color totals](shape.md) with an exact copy | 59.4521% |
| Same, except allow a pattern comparison for exactly two photons | 59.2898% |
| Total photon number and total energy only | 58.9696% |
| [Total number alone](reference.md) with the same copy | 49.6585% |
| [Unrestricted projection](budget.md) | 35.3455% |

An alternative is to spend the same energy on a [shaped reference](shape.md) instead of an exact copy. Passive mixing then achieves 58.41% for this particular shift. **The engineering choice of reference matters more here than the freedom to redistribute colors.** The comparison with the shaped reference changes the input. With only two distinct frequencies present, fixing number and total energy already fixes every color count. In that case there is no gain at all for a fixed copy.

Keep just one bit elsewhere saying whether one photon took more than three quarters of a pair's energy. Even if nobody reads that bit, alternatives with different answers can no longer interfere in the receiver. The best pair-only test now gives 59.4107%. The benefit of coherence is easy to lose.

## What would a detector have to do?

Keep the ordinary dark-exit test. On the remaining light, test the pattern of frequency divisions coherently within each total energy and count. A nonlinear, spectrally selective interaction would be needed to exploit this freedom. A spectrometer counting separate colors followed by software averaging will not work. The [proof](joint-proof.md) specifies an allowed quantum measurement and one explicit pair mode. It supplies no finite-duration optical layout attaining the optimum. An outside clock, an unaccounted pump or a measurement that occasionally rejects the original would change the test.

The [fixed planning comparison](joint-test.csv) separates two predicted rates at .5921080, using 629,518 independent shifted trials per design, combined .0005 probability bias and .01 one-sided error under each ideal law. Reject the ordinary law below the midpoint and the optimal joint law above it, applying each test to its own device. This comparison presumes perfect original acceptance. The [more conservative check](joint-proof.md#5-experimental-caution) needs millions of trials to bound even a tiny violation of that assumption. Count attempted launches and keep all unresolved events as an interval. Require independent phase, timing, spectrum, loss, reset, dark-count and memory checks. There has been no experiment here.

The simple wave calculation predicts dark output energy .872 and action .52. Converting action into a no-count probability and recognizing coherent alternatives in a pair uses ordinary quantum optics. Geometry helps locate the alternatives a clock can still compare. The origin of individual records remains open.

[All shifts](joint-data.csv) · [Contributions by number](joint-sector.csv) · [Exact bounds](joint-certificate.csv) · [Methods](joint-proof.md)
