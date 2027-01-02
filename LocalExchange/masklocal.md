# 77Y · One more random sign protects the comparison

[Index](README.md) · [Prior work and test design](masklocal-protocol.md) · [Program](masklocal.py) · [Data](masklocal-data.csv) · [Checks](masklocal-checks.csv) · [Controls](masklocal-controls.csv) · [Bias](masklocal-bias.csv) · [Sampling](masklocal-samples.csv) · [Trials](masklocal-trials.csv) · [Replay](README.md#replay)

**One extra coin replaces a very demanding optical assumption.** In [77X](randomsum.md) we had to check that switching the sign of an incoming wave preserved its shape to high accuracy. Keep the same eight paths. On interference trials, choose the desired output and look up its row of signs. Then, with probability one half, **reverse every sign together**. Send each switch just its final plus or minus instruction.

For ideal optics this changes nothing observable. The entire wave acquires at most a common phase of half a turn, so the energy in every output stays the same. For an imperfect device the effect can be dramatic. Even a switch that completely rewrites the shape of the pulse cannot tell which output was chosen by seeing its instruction alone.

![Eight sign patterns beside their reversals. Each individual switch sees either sign equally often for every target. A two-shape device wins every original check but loses the reversed ones.](masklocal.png)

**Try the second column.** Without a reversal its sign tells you whether the desired output number is even or odd. With the reversal either sign is possible for every number. The entire pattern still identifies the output. The diagram is a recipe for local controls and a statement about what information they receive, not a restriction on how much a classical wave can carry.

## The physical comparison

Keep [77W's isolated receivers and energy thresholds](pathcheck.md) and [77X's random test](randomsum.md). On every prepared launch independently choose one branch.

1. With probability .20 measure directly. One point for exactly one paid mark. It costs at least one action unit at that receiver. Each separate reserve is at most .50 unit. There is no outside supply or transfer between receivers.
2. With probability .80 choose one of eight targets uniformly. Reverse the whole sign pattern using a second independent fair bit. Check the action at the target and in all other outputs together. Score one for two valid readings at most 1.18 and .04 respectively. A good pass implies true actions at most 1.30 and .08. Count a valid zero. A missing reading fails.

Keep all other launches with zero score. The key change is that either setting of a local switch may now create **any** local waveform. The input state, hidden variables, common random seeds, stores and previous history can be fixed before the new choices. Each local output may depend on these and its one received sign. A common downstream linear isometry acts on the resulting path components. Its outputs account for the whole action. It cannot adapt to the label. The local devices cannot exchange their instructions, learn the reversal flag separately, or share a control signal that supplies the missing information.

The optical assumption retained is a bound on action. If the direct route could deliver $A_j$ to path $j$, require $A_j\le1.04\|g_{j,b}\|^2$ for each local output $g_{j,b}$ entering the common mixer, for both signs $b$. This is needed only for one path able to fund a direct mark whenever any can. A uniform guarantee is the simpler experimental specification. An earlier random choice by a switch can be included in its seed, provided it is independent of the current routing and label. Local response need not be linear. The final common mixer does.

## Proof in two steps

**Fix the relevant path.** If none could deliver .50, direct success is impossible on a good trial. Otherwise select one such path $j$ without using the random instructions. Write the target as $h$, its Walsh sign as $s_{hj}$ and the random common multiplier as $R=\pm1$. The instruction $b=R s_{hj}$ is independent of $h$. Even conditional on that instruction, all eight labels remain equally likely.

**Fix its received sign.** Its local output $g_{j,b}$ and normalized direction $v_b$ are fixed. Other paths can vary with the target. Orthogonality at the mixer input gives $|\langle v_b,g\rangle|=\|g_{j,b}\|$ for the combined field $g$. With common isometry $U$ and disjoint complete output projectors $Q_h$, the fractions $a_h=\|Q_h Uv_b\|^2$ add to one. On a good pass the [77X projection inequality](randomsum.md) gives
$$
 \sqrt{.50/1.04}\le\sqrt{1.30\,a_h}+\sqrt{.08(1-a_h)}.
$$
It requires $a_h>1/7$. At most six labels can pass at this fixed local sign. The same reasoning applies at its other sign, regardless of how different the two shapes are. Thus **at most twelve of the sixteen equally likely checks** can pass when a direct mark could be funded. This need not be six in each of the two panels of the diagram. Partition by the sign received at the chosen path.

The best good-trial score is bounded by $\max(.80,.20+.80\times12/16)=.80$. The [six-label construction](randomsum-example.csv) uses ordinary scalar signs, so both global choices give the same readings. It attains twelve with the allowed under-reading. A vacuum input can instead pass all the checks and never fund a direct mark. The .80 bound is sharp.

## What fails without the reversal?

Here is an eight-for-eight counterexample with **exact readings** and a switch on one path with only two settings. Number paths from zero.

* Leave path zero empty. Put .50 unit on path one and spread .70 equally across the other six paths. The direct meter on path one can make its payment from this and a half-unit initial store.
* In the check arm let path one produce two orthogonal internal amplitudes $(1/2,b/2)$, where $b$ is its received sign. Both settings preserve .50 unit. The six other populated paths just apply their own signs.
* A fixed optical routing takes the two components from path one as coordinates zero and one of the normalized Walsh mixer. The remaining six enter normally. Complete the unused inputs and outputs by a permutation.

Without reversal, the first Walsh coordinate should always have positive sign. The action at the target is
$$
 \frac{(1+6\sqrt{.70/6})^2}{8}=1.162347538\ldots .
$$
All other outputs together carry .037652462. Both exact readings pass on all eight targets. With a global reversal the first component stubbornly keeps its sign. The two half-amplitudes cancel in the target and the six others give .525, leaving .675 elsewhere. Every reversed target fails. The [full table](masklocal-data.csv) gives the sixteen outcomes. A fair reversal cuts this device's overall score from one to .60.

## Which errors matter?

If the reversal probability is $q$, at a fixed sign on a nonconstant column four of the target weights are proportional to $q$ and four to $1-q$. The six largest together give at most $1-\min(q,1-q)/2$ after normalization. A constant column gives at most .75. The [scan](masklocal-bias.csv) enumerates these weights. Only the uniform point is claimed sharp in general. If one can bound the conditional target law at each sign to within total variation $\epsilon$ of uniform, the .75 bound becomes $.75+\epsilon$ by the definition of total variation.

**Lost action is fatal if unbounded.** A single .50-unit wave can pay directly with the reserve. If its switch can absorb the entire wave in the check branch, the valid vacuum reading always passes. Even perfect masking then permits a score of one. Other failure cases are cross-path communication, label-responsive mixing, pooled stores or a powered receiver. Replacing each complete switch by an apparent scalar measured on one waveform cannot rule these out.

## Quantum prediction, readout and decision

Use one photon in a common envelope with equal amplitudes in all eight paths. The ideal check maps the state to $R|h\rangle$ and global reversal leaves every probability invariant. With measured transmission .60 to the chosen apparatus and .79 independent direct efficiency, ideal direct probabilities are .474 for one mark, .526 for silence and zero for coincidence before faults. On each of the sixteen settings require the calibrated reference photon to have at most .01 probability of reaching a residual output given transmission. Thus leakage costs at most .006 before other failures.

Allow .03 harmful events per branch conditional on the past including this leakage. Keep [the earlier preparation, calorimeter, gate, recovery, dark-event and reserve checks](pathcheck.md). Independently test all sixteen settings, the randomizer, what signals actually reach each switch, both transmission ratios for every path, and any unmonitored route to the mixer. Reference calibration can establish the alternative's performance. The continuous upper bound requires a physical guarantee of local information and energy accounting for the admitted inputs. No real apparatus has been certified here.

The resulting ceilings and floors are .83 and $.20(.474)+.80-.03=.8648$. **Reject at 4,232 successes in 5,000 scheduled launches.** [Binomial comparison](masklocal-trials.csv) with the [conditional argument](blankchoice.md) gives sampling risk at most .000952 plus .001 joint calibration risk, and at least .99991 conditional power. If all seven planned decisions 77S–Y are used, the total allocated risk is at most .014. Bias scans and counterexamples add no decisions.

## Checks and judgment

Run **python3 LocalExchange/masklocal.py** in the [replay environment](README.md#replay), seed 77025. The code uses a complete 16-coordinate unitary for the counterexample and explicitly enumerates each target and local sign. Both analytic powers agreed within $10^{-9}$. The [384 perturbed and random devices](masklocal-checks.csv) with one to eight internal modes per path reached twelve and never exceeded it. [524,288 synthetic launches](masklocal-samples.csv) gave .60058, .80003 and .89014 versus .60, .80 and .89 for the two-shape device, the six-label construction and the reference with leakage alone. Standard errors were at most .00068. Synthetic batches verify the tails separately.

[55K](../OpticalStates/lateword.md) already hides a target from a single location. Here **every** path can be occupied and carry information. Conservation at the path that could fund a mark makes its local ignorance relevant. The ordinary quantum calculation takes a single Walsh transform. The additional payment hypothesis still needs separate premises about the receiver and unit of action. This is explanatory progress on what a hidden wave could do, with no evidence for new fundamental physics. The next cost to challenge is the need to measure small amounts of residual light independently.
