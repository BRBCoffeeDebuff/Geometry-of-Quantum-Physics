# Who shares the clock?

[Research plan](../RESEARCH_PLAN.md) · [Previous guide](what-the-receiver-sees.md) · [Reproduce the tests](README.md#replay)

An experimenter sends the same pulse through one of seven mixers, chosen at random. Each mixer has four exits, all watched at once. In the ideal photon calculation one receiver answers. Can a classical wave and four very clever receivers do the same?

**First ask what the receivers can see.** Change the phase at an exit. A power meter sees no change at all. A reader with a reference wave can see a change by interference. No list of direct power checks settles which kind of reader we have.

## Try it with a clock face

Three people watch the same clock. It shows a random time. One should speak half the time and the other two a quarter each. Can they ensure that exactly one speaks, without hearing each other?

One speaks from nine to three clockwise. The second takes three to six. The third takes six to nine. They never needed to know **in advance** what time the clock would show. They needed a common dial during the experiment.

![One angular period split among three receivers. Independent rotations can remove this coordination, while a uniformly spaced set of rotations can leave it untouched.](sharedclock.png)

[The wave construction](sharedclock.md) does this with one rule at all four stations. The response repeats many times around a phase circle. Tiny changes at the mixer shift each reader's firing interval. This copies the entire reference distribution for all seven settings, including missed reports under a specified loss model. It works even with a random source angle. It needs synchronized readers, selected phase changes and very fine sensitivity. A common mathematical quarter-turn $J$ supplies none of those physical resources.

## Give one reader a private angle

Put a phase control at station B. Turn it independently and uniformly on each launch, with the angle hidden from the readers. A photon counter's direct probabilities are unchanged. Can the classical imitator still arrange for one reply every time?

**Yes.** But there is a price in the names of the replies. Look at the orange path below. It goes to the same station in settings 4 and 8.

![One triangle remains when B rotates independently. The rate of exactly one mark can reach one even where the full distribution cannot.](twoplates.png)

Keep every launch, including empty gates. Credit a single supported answer with one exception. Give zero credit for **48 in setting 8**. In the ideal photon case only one quarter of one setting loses credit. The score is $27/28$ times the efficiency. In the classical family the score is at most $6/7$. Dividing the two gives the limiting efficiency $8/9$. [Eight short arguments and nine cards](twoplates.md) show both why that limit holds and how a wave model can reach it. This is specific to the stated wiring and phase-only error model.

## Which assumptions can be tested?

| Concern | Result | What still has to be justified |
|---|---|---|
| A finite device can choose only finitely many optical settings. | [78L](finiteball.md) gives a finite construction for small general optical errors if the set of waves producing silence is convex. | A physical reason for that shape at each hidden state. |
| Some repeated paths could be distinguishable. | [78M](unsafeport.md) tolerates one fixed exception among the weak paths using all six candidate scores. A moving exception can defeat the test. | Which paths are identical at the receiver and for how long. |
| The receivers have no phase lock to the source. | [78N](sharedclock.md) shows how an unknown common angle can coordinate them. Even 512 private angle choices can leave a fine response unchanged. | Independence and angular resolution. |
| Several independent controls are expensive. | [78O](twoplates.md) uses one for the label test or any two for the simple one-answer test. | Uniform private phases and the same complete local waveform up to phase. |

These are alternative assumptions. Their error allowances cannot simply be combined. No apparatus has been calibrated here.

## What does this buy us toward a geometric explanation?

The phase circle explains exactly how the imitation works and how it fails. This is geometry in the space of possible wave states. It supplies no evidence for a shortcut through spacetime. The photon prediction still takes fewer assumptions for this comparison. The device that gives a lasting discrete mark, the fixed amount of action and a derivation of the source remain open. A boundary description must retain relative phase information if it is to predict which records can occur together.
