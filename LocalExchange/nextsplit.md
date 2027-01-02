# 86Q · Three checks for a reversing detector

[Index](README.md) · [Prior work and test design](nextsplit-protocol.md) · [Program](nextsplit.py) · [Data](nextsplit-data.csv) · [Synthetic tests](nextsplit-trials.csv) · [Power](nextsplit-power.csv) · [Omission](nextsplit-omit.csv) · [Stress cases](nextsplit-audit.csv) · [Replay](README.md#replay)

Try the four splitters below. A detector that changes its mind as power rises can hide a reversal in all four records. Now give the left detector the same pulse as in split 2, but give the right detector the pulse from split 3. Send the rest elsewhere. A specific four-instruction imitation that was perfect on the full splits now fires both counters on **16.47%** of launches. An ideal one-photon source still gives zero.

![Full and partial splits, and the four distinct masses that rule out a four-label simulation](nextsplit.png)

This one example suggests a general test. Three extra settings suffice for these four splits at high efficiency, even if both detectors can respond in arbitrary ways to local power. The test still needs a physical reason to limit the amount of shared information.

## What to prepare

Take fixed incident waveform, compensated phases and delays, with a three-output passive mixer. For fractions $p_i,1-p_j,p_j-p_i$ use $i=j$ or $j=i+1$. Send the last output to a dump isolated from both detectors. Draw the settings independently of the source and detector state. For the wave model local response probabilities $a_i,b_j$ can depend arbitrarily on the common label and the respective local waveform, with independent private inputs. Thus
$C_{ij}=\mathbb E[a_i b_j]$. No ordering of either response is needed. Keep every trigger.

For an ideal photon with efficiency $\eta$, A alone and B alone have probabilities $\eta p_i,\eta(1-p_j)$. Both is zero and neither is $1-\eta(1+p_i-p_j)$. For the [86O](ninecuts.md) source with 0.001 two-photon probability and dark probability 0.0001, replace the two detection probabilities in its empty-gate formula by these same $\eta p_i,\eta(1-p_j)$. This accounts for two photons entering the same counter as well as separated photons. Coherent waves and independent local Poisson counters give the product of marginals. Here the wave null allows much more coordination.

## A nested quantity even when the responses reverse

At full split $j$ let $s_j,d_j$ be probabilities of A alone and neither. At each label define $E_j$ as the event that $a_i>t$ for **some** $i\le j$, where $0<t<1$. Its mass $W_j$ is cumulative by definition. At most $K$ labels give at most $K-1$ distinct internal masses, even though the labels in use at a particular split can change completely.

The following ranges must contain $W_j$,

$$
s_j-\frac{t}{1-t}d_j\ \le W_j\le\
s_j+d_j+\frac{C_{jj}+\sum_{i<j} C_{i,i+1}}{t}
+\sum_{i=2}^{j-1}d_i .
$$

Use empty sums at the ends. If every upper-triangular pair is tested instead, the two last terms may be replaced by $\sum_{i\le j} C_{ij}/t$.

**Proof.** The lower bound follows from the current high labels alone by [86P](fourcuts.md). For the upper bound, B silence accounts for at most $s_j+d_j$. The mass of B activity on $E_j$ is at most $C_{jj}/t+R_j$, where $R_j=\mathbb E[{\bf1}_{E_{j-1}} b_j]$. We have $R_1=0$ and $R_2\le C_{12}/t$. For $j\ge3$ separate the labels on which $a_{j-1}>t$. They contribute at most their share of $C_{j-1,j}/t$. Every other contributing label already lies in $E_{j-2}$. There use

$$
b_j\le b_{j-1}+(1-a_{j-1})(1-b_{j-1})+a_{j-1}b_j.
$$

Indeed the excess on the right is $a_{j-1}b_{j-1}+(1-a_{j-1})(1-b_j)\ge0$. Thus $R_j\le R_{j-1}+d_{j-1}+C_{j-1,j}/t$. Iterate. With all pairs measured use the union bound directly. The argument does not presume that hidden response probabilities can be reconstructed from individual trials.

**Design.** With no doubles and $h=1-\eta$, accumulated blank allowances cost $(j-2)_+h$ at the right of interval $j$. At $\eta=.95$ fit four intervals of widths .05, .05, .10, .15 with all five gaps .13 before threshold allowances. This puts $\eta p_i$ at .13, .31, .49, .72. Set $t=1/3$ as registered. Even after the .025 reduction on the left there is room for sampling error. This design suffices. No optimality among sparse menus has been proved.

## A counterexample and the actual test

Assign weights $(.16,.19,.37,.28)$ and choose A supports $\{1\},\{1,2\},\{1,3\},\{1,2,3\}$ in sequence. B uses the corresponding complements. Within each support use a common firing probability equal to the required marginal divided by the support mass. Each is at most one. All ten ideal tables are exact **except** $(2,3)$, where the shared second label yields $.19(.31/.35)(.46/.47)=.164705\ldots$. Omitting this pair would invalidate the exclusion for this menu. See the [records](nextsplit-omit.csv). With a continuous shared position, the complementary thresholds reproduce all ten. If the label distribution can depend on the splitter, three labels can simply name the three nonzero ideal records with their required probabilities. Either escape defeats a broader interpretation.

* Register full and adjacent pairs only. Interleave settings with fixed totals, reset and separate gates beyond detector recovery. Monitor dark counts, spillover and discarded-port feedback. At fixed local power audit waveforms, absolute arrival times, trigger counts and unconditioned local rates as the other power changes. A phase, delay or sideband giving away the partner's setting breaks the local response model. Equal measured averages cannot establish hidden invariance. Bound residual errors independently or forgo the physical exclusion.
* At 100,000 independent launches per pair take 19 one-sided exact binomial limits at tail .01/19, two per full $s$, one per full $d$ and one per measured $C$. Enlarge by .001 per probability. Reject four or fewer labels only if the four enlarged ranges are strictly inside $(0,1)$ and separated in order. At least one label must then enter before each of the four masses, and one remain outside the last. The three further pairs, other efficiencies and sample sizes are diagnostic.
* The [simulation](nextsplit-data.csv) gives a gap of 0.06915 after errors. All ten pairs give 0.07823. At 85% efficiency both checks are inconclusive. Using adverse count quantiles as in [86P](fourcuts.md), 40,000 gates per pair suffice for at least 99% power under the registered source and bias. At 100,000 the guarantee survives .002 bias per field but fails at .004. These are [design calculations](nextsplit-power.csv), not data from an instrument.
* Run **python3 -B nextsplit.py** in a disposable copy. Seed 8617. [9,000 direct tables](nextsplit-audit.csv) test the inequalities with unordered responses, deterministic reversals and thresholds, tolerance $10^{-9}$. The explicit omission model and continuous position are checked separately.

**Decision.** Replacing hidden monotonicity by a few physical comparisons is useful. The strongest remaining premise is a finite common label. An actual synchronized phase takes a continuum of values. Test a measured source of phase uncertainty next.
