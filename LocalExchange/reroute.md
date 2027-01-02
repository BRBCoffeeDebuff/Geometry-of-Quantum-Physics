# 78P · How a triple report defeats a simple count

[Index](README.md) · [Prior work and test design](reroute-protocol.md) · [Program](reroute.py) · [Data](reroute-data.csv) · [Wiring](reroute-wiring.csv) · [Forest search](reroute-trees.csv) · [Mesh](reroute-mesh.csv) · [Samples](reroute-samples.csv) · [Trials](reroute-trials.csv) · [Replay](README.md#replay)

**A triple report can hide two mistakes in one bad launch.** We tried to save one of the two independent phase controls used in [78O](twoplates.md) by moving the wires between the four receivers. The best possible ceiling on a classical imitation, using only the fraction of good launches, is **13/14**. The hoped-for $6/7$ fails.

![The rewired experiment with station A privately rotated. A classical strategy produces one report on six settings and sometimes three reports in setting 1.](reroute.png)

In the illustrated wiring, A gets paths 13 and 28. The imitating receiver always answers on 13 and never on 28. At setting 1, readers B and C arrange to answer together half the time. At the other six settings there is always one answer. The sample gave 50.082% triples at setting 1. This is a simulated classical strategy, with arbitrary angular precision. The direct photon model has zero ideal triples.

## What changed

Use the [same experiment and phase assumptions](twoplates.md#the-two-preparations). Each repeated supported optical row still arrives at the same physical receiver up to scalar phase. Allow a permutation after each mixer. All ports are observed, including guards, and any guard report is a failure. Only one receiver gets a private uniform rotation, in addition to the unknown uniform common angle. There is no permission for a controller to send setting information by timing, loss, polarization or other channels. The two occurrences of a guard may go to different devices.

There are 1,632 assignments to the ten supported paths before filling spare addresses with guards. The private paths form a **matching**, a set of disjoint pairs of settings. There are 51 such sets including the empty set. Exactly 50 can occupy one port in a proper four-receiver assignment. An empty port would leave three others with space for at most nine repeated names. The empty set is the control with the plate off.

For each possible choice remove the private links from the graph of settings. Four choices allow the remaining vertices to be divided into two groups so every remaining link crosses between the groups. These are the only helpful placements.

| Private paths | One side of the division | Smallest number of supported names moved from 78G | Highest attainable sole-supported probability |
|---|---|---|---|
| 13, 28 | 4, 5, 7 | 3 | $13/14$ |
| 17, 24 | 3, 5, 8 | 3 | $13/14$ |
| 15, 37, 48 | 2, 3, 7 | 2 | $13/14$ |
| 25, 37, 48 | 1, 4, 8 | 2 | $13/14$ |
| All other choices | No such division | varies | 1 |

The registered order prioritizes fewer private supported names, then fewer moves and lexical order. This gives 13 and 28 at A. Move 24 to D, 28 to A and 78 to B. The [complete wiring](reroute-wiring.csv) includes the dark exits. A possible physical implementation needs active routing, isolation and phase calibration across all admitted modes. A software rename cannot change which receiver saw the wave.

## Upper bound without excluding collisions

As in [78O](twoplates.md), condition on the pre-existing state and couple the private answers as fixed bits, one per private path. Leave the common phase random. Each remaining name then has equal marginal firing probabilities at its two ends. They need not give the same answer on each trial. Suppress guards for an upper bound.

Write $n_v$ for the number of supported marks at setting $v$, and give the two sides signs $s_v=+1,-1$. In
$$
 \sum_v s_v(\mathbb E n_v-1)
$$
each unrotated link contributes zero by equality of its two marginals. Each private link contributes an even integer because its bit is fixed at both ends. Subtracting the sum of seven signs leaves an odd integer. Its absolute value is at least one. Since $0\le n_v\le3$,
$$
 1\le\sum_v\mathbb E|n_v-1|\le 2\sum_v\Pr(n_v\ne1).
$$
Average over the conditioning. At least half a failure in seven settings is unavoidable. The factor of two cannot be dropped. If triple reports are impossible it improves to one, but that restriction on the competing model needs justification.

## Why all the stated ceilings are sharp

For the first wiring activate 13 permanently and keep 28, 34, 37 off. The other six paths form the cycle $1,5,2,4,8,7,1$. Each has marginal one half. At setting 1 the two cycle answers agree. Elsewhere on the cycle they are complementary. This is possible with tiny phase changes because the two appearances of a path are required to have the same **probability**. Only the private paths have been coupled to identical bits.

Use [78O's fixed classical input and power lookup](twoplates.md) and a shared clock without a source lock. For every half path read the sign of $\sin(K\arg z)$, with $K=4096$ even. Choose phase $+\pi/(2K)$ or $-\pi/(2K)$ independently in the design for each occurrence. This selects either sign of $\cos(K\theta)$ for a fresh unknown common angle $\theta$. Take equal signs for the two half paths beside the permanent mark, opposite signs when they are the only two candidates. Neither phase sign affects direct counting of the photon. The example relies on accurately chosen phase shifts and distinguishable powers, as allowed by the classical family.

The [enumeration](reroute-data.csv) gives a certificate for every choice. Entries in the last ten columns are **twice** the marginal report probability. Private entries are zero or two. In each setting there is either one permanent report, two complementary half paths, or one permanent report plus two equal half paths. Only the third pattern loses, with probability one half. Counting these rows verifies the lower bounds without relying on a numerical optimizer. The other placements including no plate have constructions with no third pattern. Thus even with arbitrary rewiring **two** private receivers are necessary for the original $6/7$ sole-report test in this family. [78O](twoplates.md) gives sufficiency with the original wiring.

## Failed routes, numerical checks and decision

* A contradiction on a tree of matched marginals does not always exist. The [forest search](reroute-trees.csv) found none for ten of the 24 private bit cases in the four useful placements. The signed count still works because it can use every remaining edge at once.
* A separate linear optimization over every possible subset of unrotated answers, with just the marginal equalities, gives exactly the same ceilings. Primal and dual solutions are checked as fractions. The 16, 128 and 1,024 cell optical grids agree with the constructions below $10^{-9}$. At 50,000 random launches per setting, including the common-only control, maximum flag-pattern discrepancy was .00454. The settings in the two constructions have individually designed phases. Erasing those phases is a separate control.
* Run **python3 LocalExchange/reroute.py** in the [recorded environment](README.md#replay), seed 78016. All normalized bases, including setting 5, reproduce direct powers within $10^{-12}$. A single photon still gives sole probability $\eta$, whatever the permutations and phase signs.
* With .005 adverse uncertainty per launch on each side the protected classical ceiling is .9335715 and the photon rate is .945. At 2,048 scheduled launches the first threshold meeting the .001 tail criterion is 1,946. Its protected power is only **.163**, far below the .99 requirement. The $6/7$ row of the trials table is an unattainable target for one plate. **Do not adopt this design.** No additional decision or risk allocation.

The short signed count indicates exactly which information was thrown away. Can the instrument retain the size of a mistake while using one private control and no special treatment of a particular path?
