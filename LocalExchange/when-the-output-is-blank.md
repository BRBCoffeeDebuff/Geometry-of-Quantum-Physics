# What is left when the signal disappears?

[Research plan](../RESEARCH_PLAN.md) · [One pulse](../ONE_PULSE.md) · [Previous guide on clocks and energy](from-one-tone-to-an-energy.md) · [Tests and replay](README.md#replay)

Send two pulses carrying the same energy into a receiver. Give them distinguishable labels A and B, such as two orthogonal polarizations in separate time slots. Both disappear from view. Could the receiver tell whether A or B came first? Could it give back the **relative phase** between the two possible orders? Would any permanent mark be left after reversal?

These questions separate three jobs often assigned to a single detector click. A receiver can take in energy, preserve information about the wave, and leave a readable record. Doing one job well gives limited evidence about the other two.

## 1. Where does the energy go?

Start with a simpler signal, an atom with a known energy gap. Prepare a receiver in thermal equilibrium. Suppose the atom always ends in its ground state and the combined energy stays unchanged. Every available receiver state must lead to another state one gap higher. Reversibility keeps distinct states distinct. Repeating this argument builds [ladders of levels](unknownreceiver.md). We supplied the gap. The argument explains why that gap repeats under these conditions.

For a gap of $\log 4$ times the thermal energy $k_B T$, each successive level has a quarter of the weight of its predecessor. Reverse the coupling and feed in ground-state atoms until one comes back unexcited. The ideal chance of extracting at least three excitations is $1/4^3$, or **one in 64**. Here T is absolute temperature.

Finite data change this conclusion. In [a one-way test](upward.md) a sufficiently low failure rate forces at least eight distinct levels under the stated calibration. It cannot establish that the ladder continues forever. Two simulated receivers agree on their very rare forward failures but give reverse probabilities near 25% and 100%. In the second receiver an external drive moves the top level back to the bottom. The reverse test exposes it.

## 2. Can we keep only the counts?

With two labels, a register of counts has three possibilities after two arrivals. A register of ordered pairs has four. The difference is whether AB and BA can be told apart.

![Two labels at the same energy give different maximum acceptance probabilities depending on whether the storage operations commute.](keeporder.png)

Under a fixed reversible interaction, a thermal start, one physical blank output and the correct energy transfer on every success, [order-independent storage](keeporder.md) at the same gap accepts at most **87.5%** of equally likely labels. The precise assumption is that the two successful operations commute. A receiver storing ordered strings can approach 100%. Ordinary reversible registers can keep order too.

There is a direct phase test. Prepare equal amplitudes for AB and BA with opposite signs. If the successful operations are identical in either order the amplitudes cancel. If the final receiver states point in perpendicular directions there is no cancellation. This is geometry in the space of joint states.

[One simulated calibration](pairprediction.md) found 175 warning flags in 100,000 single launches. A flag meant either a nonblank or too much additional energy supplied by the apparatus. With the specified error allowance that predicted at least **97.90%** two-blank outcomes on a separate sample of opposite-sign pairs. The simulated result was **99.372%**. Leaving out the energy test admits a receiver that succeeds almost every time on single inputs and never on this pair.

## 3. Does a dark meter mean the wave is gone?

A dark meter might ignore a second polarization, a late pulse or a label carried away by the apparatus. [Counting distinct blank states](blankspace.md) shows why this matters. With four equally likely signals, an apparatus keeping only classical information and leaving one physical blank can succeed at most a quarter of the time. Allow two different physical blanks and that restriction can vanish in the presence of a mixed receiver.

We can replace this count with two measured rates. Here is the [proposed experiment](blankmode.md) with a two-state signal. All numbers are illustrative or simulated.

| Independent launches | What to measure | Worked example |
|---|---|---|
| Uniform random inputs | Probability p that the usual meter accepts | 93% |
| Same inputs, different meter | Probability a that **everything** leaving the receiver matches one known pure state | 90% |
| Half of an entangled pair as input | Accept, substitute a fresh copy of the known state, reverse the interaction and test for the original pair | At least 74.7% of all launches |

The guaranteed fraction is $a\max(0,a+p-1)$. For these numbers, $0.90\times0.83=0.747$. A memory that breaks entanglement can reach only $p/2=0.465$ in this test. That gap makes the example informative. It assumes no information can reach the reversing apparatus except through the retained receiver and the acceptance bit.

![The guaranteed return grows with occupation of one whole state. Copying the label into a system beyond the reach of reversal reduces recovery.](blankmode.png)

**Try to fool the test.** Let the visible output be blank every time while an overlooked part carries a copy of the label. In the example the visible reading gives 100%, the complete projection gives 50%, and recovery succeeds only 25% of the time. A perfect meter on the wrong part of the apparatus gives a confidently wrong prediction.

## Where does geometry earn its keep?

| Question | Short conventional calculation | What the geometric argument adds |
|---|---|---|
| Repeated equal energy transfers | Sum thermal weights on a specified ladder. | The exact transfer property itself forces ladders, with arbitrary starting spaces. |
| Two arrival orders | Add or subtract the two ordered products of transition operators. | Counting independent directions gives a sharp ceiling for every commuting storage model under the energy premise. |
| Recovering a phase | Propagate the joint state through the two interactions and project onto the original pair. | Two probabilities bound a different experiment without solving for the receiver. |

These are reductions in what an experimenter must specify. The derivations still use quantum states, the probability rule and reversible joint dynamics. They do not derive one irreversible outcome, the source of the gap, or the universal conversion between frequency and energy. No measurement has shown a discrepancy with quantum mechanics.

## Return to light, time and the boundary

Two light histories can have the [same shortest distance after sliding the clock](closest.md) and still be distinguishable in different ways. The phase between possible orders is another example of why a single distance can throw away information. These operations compare histories in state space. They give no evidence of light taking a shortcut through another time dimension.

The [boundary question](../RESEARCH_PLAN.md#holography-as-a-core-geometric-question) is now operational. Can a finite observation at a boundary certify that the *whole* outgoing wave is in a known state? [Two regions](tworegions.md) can share a classical label in circumstances where recovering an arbitrary wave would be a stronger demand. We need a quantitative limit on what the unobserved region can carry. A boundary description by itself supplies no such limit and establishes no theory of gravity.
