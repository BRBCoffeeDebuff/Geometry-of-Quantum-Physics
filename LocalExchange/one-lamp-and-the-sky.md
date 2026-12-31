# What one lamp must remember about the sky

[Research plan](../RESEARCH_PLAN.md) · [One pulse](../ONE_PULSE.md) · [Index and replay](README.md) · [Earlier guide](how-much-a-frequency-carries.md)

**A light detector gives one answer. Can it get by with only one way of receiving light?** Send in a circularly polarized beam, always of the same handedness, and try every arrival direction. If the receiver is continuous and linear in the incoming wave, one complex amplitude has to vanish somewhere. A lamp that can respond in every direction must collect more than one amplitude. Even if the display always looks the same, some two directions leave perfectly distinguishable responses in the full system.

The clue is a geometric twist of light. We found a short way to test what that twist implies for a receiver. We also tried to use it to explain why the lamp might receive a fixed amount of action. That part failed.

## Try a walk around a globe

Start at the north pole pointing south along a meridian. Walk to the equator. Turn your path east, taking care to keep your arrow pointing south. Follow the equator for a quarter turn. Now walk back up the new meridian, still carrying the arrow without twisting it. At the pole it is at right angles to its original direction.

On this globe each point means a direction of travel for light. The arrow is perpendicular to that direction. A circular wave converts the right-angle turn into a quarter-cycle phase difference. Interference reveals it. Carrying the calculation across the whole sphere gives two full turns of phase. [The calculation and a check against direct rotations](skyturn.md)

A single receiver amplitude that never vanished would give every incoming circular wave a reference phase. Make the amplitude real and positive and the phase choice would work smoothly everywhere. The two turns prevent this. Even with many outputs, pick one direction and retain only the part that matches its output. This is again one amplitude. It must vanish for some other direction. That is why the two responses have to be orthogonal.

There is a qualification. The complete response includes any part that escapes into the surroundings. Orthogonality there need not be visible on the display.

## Compare three explanations of the response

| Starting assumption | What it predicts | Where it fails |
|---|---|---|
| [Fixed electric sensors](skyport.md) | With two sensor amplitudes the weakest response is at most half of the strongest. Three equal sensors cover every direction equally. | Coupling strength that changes with direction can make even two outputs appear uniform. |
| [Smallest possible peak change](slowbend.md) | Turn the beam slowly. If the largest rate of change of the normalized response is as small as the twist permits, the result is the familiar three-component response. | Minimizing the average squared change leaves different answers. A physical reason to minimize the peak is missing. |
| [Measured interference](rightsign.md) | At right angles the largest orientation-averaged signed overlap is +½. With equal nonzero gains, reaching it forces the three-component response. | An intensity comparison alone cannot tell +½ from −½. The experiment needs a phase reference. |

![All four receivers minimize mean squared change. Only the blue curve keeps the peak as low as possible](slowbend.png)

The ordinary calculation is especially short. Rotate a circular electric vector by an angle $\alpha$ between the two directions. The overlap is $(1+\cos\alpha)/2$. Square it for the power accepted by a matched filter. At 90° that is ¼. The minimum-peak proof explains why this particular rule could arise. It takes longer than using the ordinary electric vector directly. None of this implies a ray finds a shortcut through time.

## The most informative experiment

Use two coherent arms. Choose the first direction at random. Favor second directions for which the incoming circular fields overlap strongly. Rotate the polarization frame by the shorter turn between the two directions and balance the ordinary travel phases. Recombine the receiver responses. Count every launch, including those that produce no report.

With this choice of directions, a single bright rate measures how much of the receiver's squared response can be explained by a fixed linear map of the three electric components. This works even for a receiver that treats north and south differently.

| Fraction explained | Expected bright rate with 80% mean efficiency |
|---|---:|
| 100% | 66.67% |
| 90% | 64.00% |
| 80% | 61.33% |

[Proof and reproducible design](skydraw.md) · [Trial table](skydraw-trials.csv) · [Six-direction failure](skydraw-grid.csv)

With independent trials and total absolute rate bias below .0015, 3,200 or more bright reports in 5,000 launches challenge the claim that at most 80% is explained. Both modeled error probabilities for distinguishing that null from the ideal response are below .001. A fixed grid is a serious loophole. An example that looks perfect on six directions gives only 32.4% across the sphere. These are calculations and simulations. Any actual apparatus must preserve coherence long enough for the comparison.

## What about the amount?

Double a classical amplitude. The twist and the normalized overlaps stay fixed. An ideal absorber takes up four times the angular momentum. The geometry supplies an integer, while the amount still scales with incident energy.

A second line of investigation used the geometry of momentum conservation.

1. [Count distinct phase rotations](boundarykicks.md). A boundary that faithfully preserves all coherent combinations must have room for the independent phase patterns. An entropy bound on one state or a count of visible lamps does not give this capacity.
2. [Compare two copies](twinkick.md). Identical amounts turn the two arms by identical phases. A continuous range of rotation strengths prevents a common sampling failure. A pair sharing one fluctuating value can still pass every comparison.
3. [Compare two opposite pairs on different axes](crossedpairs.md). The axis of an unbalanced momentum tells the alternatives apart. Perfect sign readout, no unaccounted recoil, a covariant law depending only on the light's null wave vector and independent preparations force one momentum per angular wave number. This gives $E=\kappa\omega$ for that species. The scale is free, and the assumed individual excitations still need explanation.
4. [Choose partners late](latepair.md). Test how much agreement is present within a batch without assuming independent members. Even complete agreement leaves a common fluctuation from batch to batch possible.

## Decision for the larger project

The most economical result is the weighted interference test. It replaces a hypothesis about what nature minimizes with one measurable fraction. The strongest remaining objection is that the response being compared is the full coherent state, while an experiment may see only a small part of it.

We have no demonstrated departure from conventional quantum mechanics. We have not derived a physical holographic storage limit, a universal action scale, the preparation of one excitation or the occurrence of one irreversible detector record. The [next assignment](../RESEARCH_PLAN.md) asks which part of the angular result survives after some information escapes.
