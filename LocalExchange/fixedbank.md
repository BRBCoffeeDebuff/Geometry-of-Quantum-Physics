# 78I · The cost of opening shutters late

[Index](README.md) · [Prior work and test design](fixedbank-protocol.md) · [Program](fixedbank.py) · [Data](fixedbank-data.csv) · [Rational check](fixedbank-cert.csv) · [Propagation](fixedbank-checks.csv) · [Samples](fixedbank-samples.csv) · [Controls](fixedbank-controls.csv) · [Tails](fixedbank-trials.csv) · [Replay](README.md#replay)

**A fixed bank keeps the light identical by wasting too much of it.** Build all ten output paths once. After the light has reached those paths, open only the shutters for the chosen setting. Each particular path helps on just two of the seven choices. Even a perfect single photon can give a valid mark on at most **two trials in seven** on average. The [parity test](samerow.md) needs more than six in seven.

![The incidence matrix of the ten taps and the gap between a fixed bank and an active mixer.](fixedbank.png)

Consider light delivered entirely to tap 17. It is useful in settings 1 and 7. In all other settings it goes to the dump. Spreading the pulse among more taps cannot improve that average because every column has exactly two uses. Filtering out the dump events would make the surviving photon record look excellent while deleting most trials.

## The passive limit

Use the [seven choices and ten supported rows of 78G](samerow-data.csv). Commit the incident state or waveform before an independent uniform choice. All tap outputs are distinct and available at the same stage of one fixed passive transformation, with no other occupied inputs. A tap may be sent to its named receiver when selected and is dumped otherwise. Require isolation from all other settings including backaction from downstream shutters. A failed transmission is a blank. There is no recombination or borrowing from other paths after selection.

Let $w_e$ be the probability of finding the photon at tap $e$, or the fraction of unit classical action there. Passivity gives $\sum_e w_e\le1$. The mean useful probability or action is at most
$$
 \frac17\sum_{i}\sum_{e\ni i} w_e = \frac27\sum_e w_e\le\frac27 .
$$
This holds with arbitrary tap strengths and upstream imperfections. Further attenuation can only hurt. The action calculation does **not** bound a nonlinear classical counter's click probability. The photon calculation uses one excitation, ordinary absorption and no spurious marks. Every exposure, including an empty one, stays in the denominator.

## Exact construction on all inputs

Let $P_e$ denote the rank-one projectors from the ten normalized real rows and $G_i$ the sum of the complementary projectors for setting $i$. Each basis resolves the identity. Thus
$$
 2\sum_e P_e + \sum_i G_i=7I .
$$
Make one optical row per supported path of amplitude $\sqrt{2/7}$ times its unit row, and one per guard **occurrence** of amplitude $1/\sqrt7$ times its unit row. The resulting $18\times4$ matrix has orthonormal columns and can be completed to a lossless 18-mode device by adjoining fourteen empty inputs. The guard occurrences can be dumped. The ten tap effects are exactly $(2/7)P_e$. This construction is sufficient, with no claim of a minimal number of modes.

On the prepared state $\psi=(0,1,-1,0)/\sqrt2$ all the guards vanish. Each setting gives the exact projected label distribution times $2/7$. For instance path 15 has ideal probability $1/2$ and its tap carries $1/7$ of the input. At 95% downstream efficiency the net valid single probability is only $19/70$. An active basis chosen **before** forming the signal outputs would give .95.

## Would relabeling a measurement help?

For a single known input, a program can disregard the fixed measurement and draw the requested labels from a table after it learns the setting. That has no implication for which physical port received light. If instead the requirement is to produce the effects $\eta P_e$ for **all** inputs by classical processing of a fixed measurement, the same limit applies.

To see this, pre-draw the classical processing randomness for each setting. The parent measurement can then be grouped into finitely many positive effects for joint lists of labels, one per setting. A list contributing to a scored label $e$ has an effect between zero and $\eta P_e$. It must have support in that one ray. It cannot contribute to another distinct ray. Hence the total effect of all lists is at least $\eta\sum_e P_e$ by retaining one occurrence per ray. Taking its expectation in $\psi$ gives $1\ge7\eta/2$. Our construction attains the bound, treating the complement as a blank. This is the elementary rank-one support argument behind [known compatibility results](fixedbank-protocol.md).

There is no contradiction with [78H's card deck](lostone.md). That deck is tailored to one preparation and can encode three disjoint answers at a time. A terminal tap carrying one photon supplies only one path. The distinction between a law on one input and an optical measurement on every input matters.

## Checks and decision

Run **python3 LocalExchange/fixedbank.py** in the [replay environment](README.md#replay), seed 78009. Rational outer products certify the identity. Independently, a numerical null-space completion followed by propagation agrees with seven separate basis transformations scaled in probability by $2/7$ within $3\times10^{-16}$ on basis states, the specified photon and batches of 256 and 8,192 complex inputs. Conservation errors were below $10^{-15}$. The 4,096, 32,768 and 262,144 gate simulations check the separate label and blank probabilities. Unequal transmission loses power. Omitting attenuation would require 3.5 units of output action for one unit of this input. Reprogramming upstream or generating labels in software changes the physical model.

The ideal bank's probability of exceeding [78G's registered count](samerow.md) or meeting it in 2,048 launches is below $10^{-706}$ with independent choices. Stop this design. It protects identity only with the downstream isolation premise and the one-photon reference is much too weak. No new test is proposed.

**Next.** A light path can instead participate in several stages of interference. Check whether a fixed network with a choice of where to interrupt it can combine identical physical waves with a useful parity violation.
