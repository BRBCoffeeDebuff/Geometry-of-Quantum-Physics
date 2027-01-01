# 74V · When the shortest route stands still

[Index](README.md) · [Prior work and test design](ringcurrent-protocol.md) · [Program](ringcurrent.py) · [Data](ringcurrent-data.csv) · [Graphs](ringcurrent-graphs.csv) · [Rings](ringcurrent-circle.csv) · [Derivatives](ringcurrent-deriv.csv) · [Trajectories](ringcurrent-sim.csv) · [Trials](ringcurrent-trials.csv) · [Replay](README.md#replay)

**A wave can stand still in every intensity reading while its phase points around a ring.** Put equal waves on four sites. Give each wave a quarter turn more phase than the previous one. A single hidden marker drawn uniformly can stay put forever and give the right four probabilities. That is the shortest possible motion.

Now break one link. Immediately the probabilities on one side start growing and on the other side shrinking. The opposite link must carry a flow. If a rule for that link cannot change instantly when a distant link is opened, the same flow must already have been present on the intact ring. The shortest motion inferred from the intensities alone fails this test of locality.

![Four phase steps around an intact ring. After opening the top link the right population either rises or falls depending on the sign of the phase step.](ringcurrent.png)

The **wave** effect can be measured. The claim about a hidden trajectory requires an extra premise. Ordinary complex wave propagation predicts both curves with no marker. This distinction matters for the project's idea that light selects the smallest distance in a space of possible histories.

## What is being minimized?

The [shutter escape](shutter.md) sends one marked location alongside waves on all paths. Keep both waves to the mixer. Already for two balanced mixing stages (Hadamard, relative phase $\phi$, Hadamard) the output is $\cos^2(\phi/2)$ on the first arm. Deleting the unmarked wave after the first stage instead gives $1/2$ for all $\phi$. [Single-particle models with a marker and a wave are prior work](ringcurrent-protocol.md). We ask which motion is required *given* the wave and an exact single-location distribution.

On a finite simple graph let $i\dot a=Ha$, $H=H^\dagger$ in frequency units, and normalize $\sum_i|a_i|^2=1$. Only nonzero off-diagonal entries permit jumps. Require the marker population $p_i=|a_i|^2$ at each time. Its net flow $f_{i\to j}$ is the ensemble probability per unit time crossing from $i$ to $j$ minus the reverse. Ordinary differentiation gives
$$
 \dot p_j=\sum_i J_{i\to j},\qquad
 J_{i\to j}=2\,\mathrm{Im}(\bar a_j H_{ji}a_i)=-J_{j\to i}.
$$
Only the sums are initially imposed on $f$. They conserve total probability. A change of local phase convention, with $H$ transformed too, leaves each $J$ unchanged. Arbitrary unitary mixing of sites changes which physical location is being counted.

For a given net flow, traversals per time are at least $\sum_{\{i,j\}}|f_{i\to j}|$. Use only positive directions to attain this. The conditional jump rate at a populated site is $[f_{i\to j}]_+/p_i$. At a vacant site no outgoing mass is possible. With $f=J$ this is exactly the known [Bell minimal jump prescription](ringcurrent-protocol.md). Adding equal forward and backward traffic keeps the same current. The metric here counts links and is dimensionless. It represents neither energy nor elapsed time nor action.

With only $\dot p$ fixed, any extra circulation conserves every population derivative. On a tree a cut splitting the tree into two parts fixes each link by summing the derivatives on either side. On a single cycle with a chosen orientation the ambiguity is one scalar, $f_e=J_e+c$ around the cycle. For positive populations a shortest flow chooses $-c$ a median of the $J_e$, by minimizing the sum of absolute deviations. A uniform circulation disappears entirely.

## What can a rule with finite spatial reach know?

Consider an edge $e=uv$. Keep the same initial wave and allow independent removal of other Hamiltonian links at that instant. Assume the resulting ensemble net flow at $e$ is unchanged when all links outside the subgraph induced by vertices within $R$ graph steps of $u$ or $v$ are dropped. In particular, edges crossing out of that subgraph may be removed. This is a **response assumption on net flow**, stronger than requiring jumps to use live links. A rule with prior global information could fail it. The initial field, node labels and local couplings are held fixed. We compare right derivatives, without assuming that subsequent wave evolution is identical.

**Cut criterion.** If the shortest simple cycle through $e$ has more than $2R+2$ edges, or none exists, this requirement forces $f_e=J_e$. No shortest-motion axiom is needed.

* Measure distances to the nearer endpoint. Removing $e$ itself makes no difference to these distances. If a path from $u$ to $v$ avoiding $e$ survives inside the retained patch, it must pass from the radius-$R$ ball of $u$ to that of $v$ in the graph without $e$. They overlap or have adjacent vertices. This gives an alternative path of length at most $2R+1$, hence a cycle of length at most $2R+2$. Conversely such a cycle fits inside the patch.
* Without such a cycle, $e$ is a bridge in the retained network. Summing $\dot p$ on one side fixes the net flow to its wave value. The wave formula on $e$ is unchanged by the cuts. The assumed invariance transfers the answer back. An error at most $\epsilon$ in this invariance gives the same absolute error bound on $f_e$.
* The length threshold cannot be enlarged in general. On a ring of length $L\le 2R+2$ every edge can see the entire ring. A rule may subtract the median circulation on that ring when all sites are occupied, and otherwise use the standard current. One can make this a rule on all graphs by targeting a particular labeled cycle of that length whenever it is present, changing only its edges. The entire target cycle lies in each affected patch. There is no reference to unseen links. For $R=0$ every simple edge is forced.

## A counterexample in four sites

Set nearest-neighbor $H_{k+1,k}=-g$ including the closing link, with $g>0$ and zero diagonal. For $L$ divisible by four and $a_k=i^k/\sqrt L$, $Ha=0$. Yet $J_{k\to k+1}=2g/L$ everywhere. The shortest prescription compatible with the populations alone costs zero. A rule insensitive to the stated distant cuts, for $L>2R+2$, costs **at least $2g$ crossings per time**. The current-preserving minimum attains that cost. This is an ensemble rate, not a claim of deterministic revolutions.

Cut $3$–$0$ on the four-site example. The initial derivative of $p_2+p_3$ is $g/2$ with the positive phase step and $-g/2$ with the negative one. At $gt=.25$, direct exponentiation of the open-chain matrix gives .622436 and .377564. With no cut both remain .50. A globally recalculated shortest rule can choose zero motion before the cut and the correct tree flow after it. It is observationally indistinguishable here. The failed combination is the global minimum with the specified local response.

**A failed numerical shortcut.** The first linear program allowed a vacant node to relay probability instantly, paying for both links. It returned .828160 instead of .855669 in the five-site zero-input example, replicate 4. A nonnegative rate multiplied by zero occupancy cannot provide outgoing probability at that instant. Removing such sources also eliminates incoming flow there since $\dot p=0$. The [relaxed column](ringcurrent-data.csv) preserves the failure. This correction concerns ordinary jump intensities, not a general theory of singular simultaneous multi-link events.

## Test and limits

An engineered four-mode network with calibrated coupling and two opposite phase preparations can measure the change using intensities, or inject one excitation and count the unconditional probability of a report on the right. The latter uses one fixed gate and full recovery between launches. Retain misses, log multiple marks, and include them by the rule 'at least one on the right'. Verify the initial phase, link suppression, coupling scale, duration, detection efficiency and loss independently. Bound differential background, imperfect source numbers, switch transients and timing contributions within .005 per probability or withhold the comparison.

For 4,096 independent launches per sign, reject a phase-blind response only for a difference above $.010+\sqrt{\log(1000)/4096}=.051067\ldots$ at one-sided .001. With uniform efficiency .90 and otherwise ideal single excitation the difference is .220385. At adverse bias all 20,000 simulated nominal experiments rejected, as did one of 20,000 phase-blind controls. At .20 efficiency only 658 rejected. This is a wave check. It cannot certify the hidden crossing cost.

Run `python3 -B LocalExchange/ringcurrent.py` in a disposable copy, seed 74022. Independent bipartition tests cover every labeled graph through six sites with a designated live edge, up to relabeling, at radii 0–3. Flow programs check random trees and rings to $10^{-8}$. The centered difference [refinement](ringcurrent-deriv.csv) uses exact matrix exponentials. [Marker simulations](ringcurrent-sim.csv) draw actual jumps from the local amplitudes and compare a separately propagated probability vector. With 256 steps the maximum deterministic population error is below .000057 and the sampling discrepancy below .0022 on 140,000 draws per case. Synthetic hops on the intact ring average about .50 by $gt=.25$ even though its intensity never changes.

**Decision.** A local response to cuts can recover a wave current even when minimum travel alone loses it. The wave equation, squared intensities, a chosen location basis and one initial marker were still supplied. The conventional calculation needs no marker or optimization. Next ask whether a local marker account survives when the phase is shared with another system and what information could safely be recorded.
