# 78J · Stopping the same circuit at different stages

[Index](README.md) · [Prior work and test design](intercept-protocol.md) · [Program](intercept.py) · [Data](intercept-data.csv) · [Paths](intercept-paths.csv) · [Marginals](intercept-read.csv) · [Controls](intercept-controls.csv) · [Samples](intercept-samples.csv) · [Seven settings](intercept-trials.csv) · [Replay](README.md#replay)

**An uninterrupted wire and a path reconstructed at the far end of an interferometer can give exactly the same readings. They carry different guarantees.** If we stop the light before a wire enters another splitter, all earlier stages are intact. If we let it interfere and then rebuild the initial pattern, the optical amplitudes can return perfectly without requiring every possible route through the device to end where it began.

![Five consecutive splitters restore the original basis. A positive route mixture reproduces each individual observation but fails an added requirement about the ends.](intercept.png)

This gives a second negative result for [our seven-setting test](samerow.md). Let the light interfere as often as desired in a fixed feed-forward network. Choose only **where to stop it**. Reusing the same physical segments can improve the simple two-in-seven transmission limit of [78I](fixedbank.md) but cannot beat the six-in-seven parity bound. This statement concerns alternative observations on a fixed input. It does not assign actual trajectories to photons.

## The positive route construction

Model one finite acyclic network of lossless mixing vertices with directed wires. Add empty inputs and explicit dump outputs for passive loss. One photon enters in an arbitrary fixed state. A section is a set of wires meeting every complete directed route exactly once. Choose one such section at which to terminate and read the photon. The choice cannot change the fields arriving at it. Keep all exits, including dumps, in the accounting. Each reused event is membership on the very same uninterrupted wire or fixed bundle, with the same sensitive region. A detector loss shared across appearances can be included via preassigned local coins.

Calculate the optical probability on each wire with the **full undisturbed wave**, including interference. The sum entering each mixing block equals the sum leaving. Thus the wire probabilities form a unit nonnegative flow. Send a random token into the graph with the input probabilities. At each visited block of total flow $w>0$, choose outgoing wire $e$ with probability $w_e/w$. Zero-flow blocks are never reached. Induction in topological order gives probability $w_e$ of using each wire. For a block with internal restrictions, take the vertex to be a single mixing element and keep bypass wires separate. General matrix sparsity can be handled by the [prior flow results](intercept-protocol.md).

One sampled route now defines an answer at every possible section. Every section has exactly one crossing, so all its separate single-photon probabilities agree with the wave calculation, including zeros. Membership on a repeated segment is identical. The construction is **preparation dependent** and uses the full wave at every mixer. It makes no prediction for a second measurement after the first one has disturbed the wave. It is generally nonlinear in the preparation and is not one common parent optical measurement on all states.

If each of ten scored names really is the same segment at both appearances, this gives the joint table of [78G](samerow.md). The sum of scored occurrences across the seven sections is even on every trajectory and at most seven, hence at most six. Randomizing the sections uniformly cannot exceed $6/7$. This rules out the proposed signal in the very photon reference intended to show it.

The limit on the score **alone** can be attained trivially. Order the sections $1,7,2,5,3,4,8$. Route one bright beam through three successive stretches named 17, 25 and 34, each read at its two named sections, then dump it in 8. Put the other scored paths on empty bypasses. This accounts for six successes. It does not realize the prescribed projectors or their full label probabilities. The argument above needs no claim of attainability of a complete optical measurement.

## A concrete clash with an extra endpoint rule

The [Hofmann example](https://arxiv.org/pdf/2312.13670#page=2) uses a three-path circuit returning to its original basis after five splitters. Some labels in the drawing denote a continuous bypass of a splitter. The first and last appearances of the original basis instead have a sequence of mixing operations between them.

For $\psi=(2,2,1)/3$, use the unit rows
$$
 f=(1,1,-1)/\sqrt3,\qquad D_1=(0,1,-1)/\sqrt2,\qquad D_2=(1,0,-1)/\sqrt2 .
$$
Ordinary squared projections give $P(f)=1/3$ and $P(D_1)=P(D_2)=1/18$. This agrees with Eq. 7 of the linked preprint. The Fig. 2 caption gives $2/9$ for $P(f)$, which is instead the **excess** over $P(D_1)+P(D_2)$. This observation concerns that copy only.

The paper's Eq. 5 requires routes through $f$ that return to the correct endpoint label. A route through $f$ avoiding both $D_1$ and $D_2$ must go from 1 to 2, as the diagram shows. Thus any coupling respecting the physical connections must have
$$
 \Pr(1\to2)\ge P(f)-P(D_1)-P(D_2)=2/9 .
$$
The first and last probability of label 1 agree, so at least as much probability must enter label 1 from other labels. At least **four ninths** of the routes in a coupling must then switch endpoint names. The following integer weights over eighteen equally likely tickets attain the bound. Read each word from left to right, one entry per stage in the diagram.

| Route | Tickets |
|---|---:|
| 1 1 f f 2 2 | 4 |
| 1 1 f f D2 1 | 1 |
| 1 1 P1 S2 S2 1 | 3 |
| 2 S1 S1 S2 S2 1 | 4 |
| 2 S1 S1 P2 2 2 | 3 |
| 2 D1 f f 2 2 | 1 |
| 3 S1 S1 S2 S2 3 | 2 |

No such route is directly measured from end to end. The construction shows what is compatible with the individual section statistics **once the endpoint requirement is removed**. It does not refute the published inequality under its stated premise.

## What a real intervention changes

For the same input, perform a complete path measurement after the first splitter and forget the outcome, allowing the photon to proceed. Model this as ideal dephasing. Then $P(f)$ becomes $5/27$ instead of $1/3$. The positive coupling of the original marginals describes neither these new statistics nor counterfactual blocked-path experiments. Similarly a classical phase-preserving wave propagates differently from an incoherent sum. No click law for arbitrary classical fields follows from the flow.

Run **python3 LocalExchange/intercept.py** in the [recorded environment](README.md#replay), seed 78010. Stepwise splitter propagation and separate direct projections agree within $4\times10^{-16}$ over 37 inputs. The flow assignment agrees with every section to the same tolerance. The program also enumerates possible connected routes, solves a minimum endpoint-change linear program, and repeats with exact return required. The balanced input gives a minimum change of $2/9$, and the three individual basis inputs permit zero. Sampling to 262,144 routes per selected input verifies the separate marginals within the registered tolerance. Those simulated paths are a computational device, not experimental evidence.

**Decision.** Stop trying to enforce repeatability solely by cutting the same fixed network. An active change of the optics is needed within these designs. Can we bound what an arbitrary local response can learn from tiny imperfections in active settings, without requiring that response to be smooth?
