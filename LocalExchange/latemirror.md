# 76M · Rotate the first memory after both writes

[Index](README.md) · [Prior work and test design](latemirror-protocol.md) · [Program](latemirror.py) · [Data](latemirror-data.csv) · [Controls](latemirror-controls.csv) · [Partial copies](latemirror-scan.csv) · [Trials](latemirror-trials.csv) · [Replay](README.md#replay)

Write two labels into memories. Only after both are written, toss a coin. Either read the two directly or first reflect the first memory about the equal superposition of its labels. Compare the labels in both experiments. A memory that can undergo this operation must still preserve phase during the test.

For three labels, **perfect agreement after reflection forces one-in-nine agreement without it**. At 98% reflected agreement, the original repetition rate lies between 3.87% and 21.47%. Even given the second label, no separate system can guess the original first label with probability above 58.58%.

![Direct agreement rates for three labels and the sharp upper limit on an independent guess for three, four or seven labels](latemirror.png)

The repeated fraction happens to be the same as in [76K](reflectedbins.md) at perfection. The prediction here is narrower in meaning. The second label could always be 1. It is the conditional distribution of the **first given the second** that is fixed. No account of how the two records were originally produced is required.

## One late choice, with arbitrary prior dynamics

Let $A,B$ be accessible registers of $d\ge2$ levels each, in any joint state with an outside system $E$. At the late choice, include all hidden apparatus and a purification in $E$. Read $B$ in its standard basis, obtaining $j$. On $A$ choose a standard reading or a calibrated reflection $R=2|s\rangle\langle s|-I$ followed by that reading, where $s$ has all entries $1/\sqrt d$. Equivalently the reflected success projector on $A$ at this $j$ is onto $w_j=R|j\rangle$. These alternatives act only on $A$. They share one preparation independent of the choice. A null, if present, needs a specified label and action of the reflection or a separate calibrated error allowance.

Let $t$ be the probability of agreement with reflection and $r$ the probability of ordinary repetition. No trial sees both alternatives. An outside guess of the ordinary result may use $j$ and arbitrary measurements on $E$ with no access to $A$ or subsequent leakage. Denote success by $G$. The relevant projections and inner products are the same in normalized coherent wave modes, with intensities replacing probabilities. Interpreting the limit on quantum side information uses the quantum measurement rule.

### Ordinary repetition

Put $c=(1-2/d)^2$ and $H(t,c)=(\sqrt{tc}+\sqrt{(1-t)(1-c)})^2$. For $d\ge3$ the exact interval is
$$
 \boxed{\big[\sqrt{tc}-\sqrt{(1-t)(1-c)}\big]_+^2\ \le r\le H(t,c).}
$$
For two labels reflection just exchanges them, so $r=1-t$.

**Proof.** In the direct sum over $j$, resolve the state into the subspace along $w_j$ and its perpendicular complement. The two parts have lengths $\sqrt t$ and $\sqrt{1-t}$. Project these parts onto the coordinate $j$. The first has projected length $\sqrt{tc}$ and the second at most $\sqrt{(1-t)(1-c)}$. This gives both inequalities. They are sharp using just one fixed value of $j$. Within the plane of the two directions choose parallel or opposite projected components. If one can cancel the other, place any leftover norm perpendicular to both, possible at $d\ge3$. Convex mixtures cover the interval. This is [standard angle geometry](latemirror-protocol.md).

At $t=1$ every occupied $j$ leaves $A$ along $w_j$, hence the conditional probabilities are $(2/d-\delta_{ij})^2$. A uniform distribution of $j$ is additional data. A product of a fixed second label and its reflected first state attains the perfect score. This disproves an inference to entanglement, a unique earlier dynamics or a uniform marginal.

### How much could have been copied?

Define
$$
 m=\min(c,4/d^2),\quad M=\max(c,4/d^2),\quad
 b=\max(m,\min(t,M)).
$$
Then
$$
 \boxed{G\le H(t,b).}
$$

Measure the outside system to make its guess $i$ using $j$. This can be done before the late choice since it commutes with local measurements. Take a direct sum over $i,j$ with purifications of the subnormalized conditional states. The success projection onto coordinate $i$ has squared overlap $|R_{ij}|^2$ with the reflected direction. If $t>M$, the angle between the two success spaces is at least $\arccos\sqrt M$. The triangle inequality for angles from the state to these spaces gives $\arccos\sqrt G\ge\arccos\sqrt M-\arccos\sqrt t$. For $t<m$, apply the same argument to the complement of the reflected success space, whose maximum squared overlap is $1-m$. In between use $G\le1$.

For the outer pieces, fix $i,j$ giving the relevant extreme and prepare a vector in the plane of $i$ and $w_j$ giving the upper overlap. The guesser always says $i$. In the middle, mix direction states with the two extreme overlaps and save an exact classical copy of the coordinate. This proves sharpness as a function of $t$ alone. The separate extrema for $G$ and $r$ need not occur on the same state.

For three labels any perfect copy requires $1/9\le t\le4/9$. With uniform $j$ and a reflected vector for each $j$, adding a perfect external copy changes the reflected agreement from 1 to $\sum_i|R_{ij}|^4=11/27$, leaving ordinary agreement at $1/9$. A partial copy interpolates between these values in the [specified implementation](latemirror-scan.csv). Other implementations need not follow that line.

## Attempts to defeat the comparison

Run **python3 latemirror.py** here. [Boundary states](latemirror-data.csv) attain the two intervals at 2, 3, 4 and 7 labels. [Controls](latemirror-controls.csv) include arbitrary complex states, two unsharp updates, a biased last label and a copied first register. Density matrix projectors and direct amplitudes agree within $10^{-9}$. At the endpoints, evaluating a square root at a numerically rounded probability lost half the significant digits. The replay checks the achieved probability separately and evaluates equality at the exact design parameter.

**Primary check.** Randomly assign fresh preparations to 3,000 reflected attempts and 3,000 direct attempts with a precommitted external decoder. Include all failures. Independently calibrate the complete register action, loss, classification and the timing of the choice. Verify the decoder cannot read the first register. For independent attempts put $b_0=.005+\sqrt{\log(1000)/6000}$. Use $t_-=\hat t-b_0$ and $G_-=\hat G-b_0$. Reject if $t_->4/9$ and $G_->H(t_-,4/9)$. The two one-sided sampling risks .001 each plus .001 joint systematic failure give total at most .003. This is an upper-tail check only.

In the [simulations](latemirror-trials.csv), seed 76013, preparation informed by the setting imitated $t=.98$ with $G=.95$. These rates are incompatible with one common state. All 20,000 campaigns rejected the imitation even with adverse .005 biases. None rejected the computed boundary models. Independent binomial summation confirms the power. For example observed rates at least .94 and .91 suffice, with conditional probability above .99 under the adverse alternative by Hoeffding bounds. A real discrepancy first challenges setting independence, readout leakage and control calibration.

**Assessment.** The late reflection replaces a detailed projection assumption with access to a coherent register. It limits how much information could already have escaped as a separate copy. It does not explain an irreversible event. A new physical issue arises if the label states themselves store different energies. Which preparation or reference could support the required coherence?
