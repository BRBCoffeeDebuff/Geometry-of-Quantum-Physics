# 38R · An accurate clock can turn both ways

[Prior work](fold-protocol.md) · [Proof](fold-proof.md) · [Sharp cost of accuracy](fold-price.md) · [Experiment and checks](fold-check.md) · [The shared clock](spacing.md)

Imagine a ring with a mark at every angle. We want the phase at the marks to cover a full turn uniformly. Then the arrows at the marks cancel for any positive integer input. Asking whether the pointer returned to its starting state distinguishes an empty input exactly in this ideal model.

The simplest drawing is a ramp that climbs through one turn as we go around the ring. At the end, one full turn and zero have the same phase. The problem appears **halfway through applying the ramp**. The two sides of the cut then disagree by half a turn. That jump puts so much weight into high angular momenta that the mean kinetic energy is infinite.

There is a way around the jump. Climb through one turn on the first part of the ring, then come back down on the remaining part. Every phase is still equally represented. The blank probability is the same throughout. What changes is the motion.

| Profile, input one | Chance of momentum $+\hbar$ | Mean momentum at the end | Final kinetic energy in units of $\hbar^2/(2I)$ |
|---|---:|---:|---:|
| Ideal ramp with a cut | 100% | $+\hbar$ | 1, with infinite cost at intermediate stages |
| Equal slopes up and down | 18.01% | 0 | 4 |
| Return on the last tenth | 79.96% | 0 | 11.11 |
| Return on the last fiftieth | 95.99% | 0 | 51.02 |

Here $I$ is the rotor's moment of inertia. On the shorter return the phase changes faster. Most trials can show forward momentum while rarer, larger reverse values exactly cancel it.

![A dashed ramp, a symmetric triangle and a short return all give the same blank statistics. The two continuous masks give different momenta and the cost of almost always reaching plus one diverges.](fold.png)

## Why a meter could mislead us

With the short return on the last tenth, a screen covering just the momentum labels $-4$ to $4$ sees 89.03% of all trials. Those visible contributions alone suggest a forward mean of $0.849\hbar$ per launch. Include the rest and the mean vanishes. Renormalizing by the visible count makes the bias worse.

It is possible to come arbitrarily close to one particular positive momentum in probability. It costs more and more kinetic energy. Even with the best shaping, in the high-accuracy limit, halving the remaining probability of a miss approximately doubles the minimum cost. The [sharp asymptotic result](fold-price.md) keeps the clock test exact throughout the sequence of designs.

## The limits matter

We assumed the wave on the ring starts uniformly and its density stays fixed during the imprint. That can model an ideal phase-only operation with the free rotation suspended. In a freely moving ring the density can change and the resulting torque can be nonzero. The [earlier physical work](fold-protocol.md) studies that effect. Even changing the initial density allows a smooth clock with a different mean transfer.

The geometry separates a comparison of phases from a directed payment. Conventional quantum mechanics gives the same answer by taking Fourier coefficients. The unit $\hbar$ is already in the rotor model. And the light can keep all its energy while the control supplies the motion.

[Table](fold-data.csv) · [Test the momentum directly](fold-check.md) · [Code](fold.py) · [Research record](README.md)
