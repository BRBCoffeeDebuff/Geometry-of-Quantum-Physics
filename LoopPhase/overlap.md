# 29L · What neighboring flashes can hide

[Record](README.md) · [Prior results and design](overlap-protocol.md) · [Proof](overlap-proof.md) · [Simulations](overlap.py)

A recording surface can distinguish 32 possible arrival times in a repeating cycle. To see if it remembers phase as well as time, send a wave spanning two adjacent bins. After retrieval, recombine them with the correct relative delay. Less than one percent of the signal appears in the port that should be dark. Repeat at every position around the clock. Can we trust the surface to recover a wave spanning half a turn?

**It can put the entire signal in the wrong port.**

![Directions for 32 arrivals show less than a percent neighboring error and complete reversal halfway around the clock. The graph gives the sharp largest mean error across a half turn for three clock sizes.](overlap.png)

## The experiment on paper

On each trial choose a fair sign. Apply a phase ramp that advances by one thirty-second of a turn per bin, or the same ramp backward. Keep the choice hidden. This preserves every individual bin intensity. Across one step, a wave entering a balanced combiner leaks $\sin^2(\pi/32)=0.960736\%$ into the dark port. Across sixteen steps both ramps change the relative phase by half a turn and the bright and dark ports exchange roles. The same two-line calculation works for ordinary coherent light and for single-particle amplitudes.

The dots in the picture represent the overlaps left after the unobserved sign has been averaged out. The squared distance between two dots, divided by four, is the wrong-port probability. For n even and an intensity-preserving phase memory the sharp largest mean error for opposite pairs at neighboring mean error at most e is

$$
\min\left(1,\frac{e}{\sin^2(\pi/n)}\right).
$$

The exact zero case is exceptional. Zero distance across every neighboring pair puts every dot in the same place. Any finite tolerance eventually permits a complete reversal as the number of bins grows. The formula concerns a **mean around the clock**. It need not bound an individual pair by the same number. It assumes unchanged populations and a single linear quantum channel. A lamp that loses light selectively needs a separate loss model.

## Reversal when the occupied pair is hidden

A second question concerns [the circuit in 29K](reverse.md). It gets one use of an arbitrary forward instrument, an input to send backward, and a success or failure output. Suppose only two bins of a wave can be occupied. If those bins can be any neighboring pair, how expensive is it to keep the phase exactly? For eight bins the following numbers apply to a transparent forward wire when the circuit must also handle all other instruments.

| Allowed pairs | Mean independent launches per successful reversal |
|---|---:|
| Occupied pair supplied by a separate tag | 16 |
| Four fixed disjoint pairs | 16 |
| Two separate four-bin chains | 32 |
| A single eight-bin chain | 64 |
| The whole ring, including its closing link | 64 |

Overlaps connect the required responses. Removing one comparison from the ring still leaves a connected chain. This is a cost in successful attempts under a specified access rule. It is **not a storage duration**. At a 1% tolerance for the normalized two-bin comparison, the optimal scale falls from 64 to 59.63 at eight bins and from 1,024 to 302.57 at 32. See [exact costs](overlap-data.csv) and [cuts](overlap-links.csv). The device that minimizes cost need not produce the worst possible long-delay error.

## An independent laboratory question

Prepare an eight-bin system with a uniformly chosen neighboring pair. Send two independently synthesized waves on that pair, one with relative phase $\phi$ and a second with phase $-\phi$ or $\pi-\phi$, chosen by a hidden fair bit. Choose $\phi$ uniformly from the four quarter-turn phases. Supply one copy of each **single-excitation state** to a joint analyzer. Its only task is to guess the bit. Each guess counts, including guesses made on failed detections. Unrestricted bright beams carry extra copies of the information.

| Available information | Best probability of a correct guess |
|---|---:|
| Read only the time bins | 50% |
| Any joint quantum analyzer, unknown pair | 65.089% |
| Pair identity also supplied, phase hidden | 75% |
| Unknown pair but only two real signs used as phases | 90.089% |

The last case is a failed calibration. Substituting two phases for four can imitate a dramatic improvement in the apparatus. A single known phase permits 96.711%. These are [ordinary quantum discrimination limits](overlap-sign.csv). They do not require a coherent reversal device. The positive spectral projector supplies the optimal joint measurement in principle. Realizing that projection with a passive interferometer alone is unproved.

**Proposed test.** With independent trials, at most .002 absolute systematic bias and the four-phase source, reject the unmarked model at **268 or more correct guesses in 377 attempts**. [Binomial tails](overlap-cost.csv) give size .00969 or less and power at least .9556 for an analyzer attaining the marked ideal within budget. The [synthetic batches](overlap-trials.csv) are a simulation check. A failure to reject does not prove the pair was hidden. Calibrate state preparation and time alignment separately. Randomize labels away from the analyzer, audit stray light and correlations, and characterize detection losses, dead time, extra photons, dark events and the clock reference. Assign an explicit bit on every shot, using a fair coin for undecided readouts. Without the calibration budget the numerical test is inapplicable.

A violation would first challenge the information supplied to the analyzer or the measurement model. No result establishes a new fundamental effect. The sign test concerns a decision from two quantum systems. The separate circle picture gives an especially simple explanation of memory failure using classical waves alone. Both are about what phase information reaches the boundary. Neither selects one trajectory through spacetime, derives a unit of action, or supplies the physical cause of a unique event.

[Detailed mathematics](overlap-proof.md) · [Distant-pair check](overlap-distant.csv) · [Random gates](overlap-gates.csv) · [Figure source](overlap_plot.py)
