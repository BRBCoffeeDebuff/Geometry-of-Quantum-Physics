# How many states can hide behind one mark?

[Research record](README.md#research-record) · [Replay](README.md#replay) · [Previous guide](what-two-flashes-test.md) · [One pulse](../ONE_PULSE.md) · [Research plan](../RESEARCH_PLAN.md)

Imagine a counter with one lamp. Each time the lamp lights, a second instrument checks whether any light came back out. Count a success when the lamp lights and the monitored outgoing beam is empty. Keep every launch in the denominator.

**Could every success leave the entire apparatus in exactly the same microscopic state?** In a particular quantum model we can rule that out with nine carefully chosen waves. Even the best list of eight misses something.

This is a proof and a proposed experiment. No data have been collected. The model assumes ordinary quantum dynamics and the probability rule for a single excitation. The result tells us how much a visible mark can hide under those assumptions.

## First, a reason to be skeptical

Consider a pulse that can arrive in any of four distinct time slots or a coherent combination of them. Suppose the chance of success is one in eight for every such wave. The lamp could seem to have forgotten everything about arrival time.

If we know the apparatus started in one pure state, [reversibility](after-click.md) says that on success all four incoming directions must fit into four distinguishable outgoing states. The lamp can look identical. Something else must be different. If the monitored beam is empty, the difference has to be in the rest of the apparatus or its surroundings.

**Now change the preparation.** Half the time the machine is ready for slots one and two. The rest of the time it is ready for slots three and four. It can use the same two final states in both cases. Set the probability of absorbing a matched slot to one quarter. The average for each slot is one eighth. A [complete wave calculation](mixed-ready.md) checks every superposition and keeps all the unsuccessful outcomes. The four-state inference has failed.

Still, using just **one** final state would allow at most one success in sixteen for a uniform response on all four modes. Here is the reason in miniature. If a single accepting state has squared overlaps $b_i$ with different incoming wave and ready-state combinations, those overlaps must share a budget of one. The probabilities $p_i$ of the ready states also share a budget of one. In the simplest matching scheme the four rates are $p_i b_i$. Their square roots sum to at most one by Cauchy–Schwarz. Four equal rates can therefore be at most $1/16$ each. [61Q](mixed-ready.md#model-and-bound) proves that even arbitrary interference and mixed preparations cannot beat that bound.

## Testing the claim without knowing every wave

A previous [three-rate test](dark-train.md) assumed that attenuating and delaying a signal could never increase a reading. A receiver that combines waves can break that assumption. The following test dispenses with it.

Use three of the four time slots. There are three possible pairs. For each pair send a single excitation shared equally across its two slots. Start with opposite signs. Then turn the relative phase by one third of a circle, and then by another third. That makes **three pairs times three phases**. This familiar arrangement is called the Hesse SIC.

![A hidden phase gives a zero in each of the three pairs. Omitting one probe leaves a one-state explanation.](nine-waves.png)

The nine waves have an unusual symmetry. Match a receiver to any one of them. Every other wave has exactly a quarter of its power along that direction. Now imagine we forget to try one of the waves. Build a receiver that accepts just the missing direction with efficiency one half. Every wave we did try gives $1/4$ times $1/2$, which is **one eighth**. The missing wave would have given one half.

The [proof](nine-waves.md#why-eight-always-fail-at-this-table) goes further. For any fixed list of eight preparations in the four-mode space, even different ones, some receiver with just one accepting state gives all eight answers of one eighth. With the nine special preparations, the answers determine the response throughout the three slots. Their symmetry forces three independent directions with strength one eighth each. Even those three demand more than a single state can take, since $3\sqrt{1/8}>1$.

In conventional terms this reconstructs a three-by-three matrix instead of a four-by-four one. It saves seven of the sixteen real numbers needed to describe the unrestricted receiver. We give up learning anything about the fourth mode. A device completely blind to it can pass the test.

## What an experiment would report

The exact comparison still works if every true rate is strictly between **11.11% and 13.89%**, rounded here. The [precise open interval and statistical rule](nine-waves.md#a-sharp-common-margin) use exact fractions. Our example design schedules 200,000 trials per preparation with an absolute allowance of 0.2 percentage points for systematic bias. It needs a calibrated source, phase controls and trustworthy accounting for light that escapes. If an unobserved bath participates, its states count too. The test cannot tell us whether the information is in the counter, the laboratory or a distant piece of the environment.

This distinguishes two meanings of a unique outcome. The experiment can put a lower bound on how many microscopic states a single report needs. All of them might carry the same energy. All of them might give the same lasting mark. The argument supplies neither a particular payment nor a reason for seeing one definite event.

## Where the geometry helps

The phase angles compare waves across possible times. Their equal overlaps let us design the experiment and explain why dropping one wave is dangerous. For the [holography question](../RESEARCH_PLAN.md#holography-as-a-core-geometric-question), a boundary model that identifies a single visible event with one complete absorbing state has a concrete test. A boundary with more degrees of freedom can evade that conclusion. This does not establish a holographic law or an additional direction in spacetime.

The conventional quantum description is still doing essential work. Our next question is whether using the fewest possible hidden states, with energy conserved and a common average gain, forces the **same gain on every launch**. The [clock](../OpticalStates/what-a-date-costs.md) and [fastest-contact](what-a-contact-fixes.md) examples already show why the mean alone cannot do that.
