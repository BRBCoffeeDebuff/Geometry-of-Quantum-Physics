# 90J · One fixed rule can reproduce every count table

[Index](README.md) · [Prior work and test design](everytable-protocol.md) · [Program](everytable.py) · [Data](everytable-data.csv) · [Assignments](everytable-assignments.csv) · [Counts](everytable-counts.csv) · [Input](everytable-input.csv) · [Windows](everytable-example.csv) · [Controls](everytable-controls.csv) · [Sensitivity](everytable-cost.csv) · [Replay](README.md#replay)

**The entire table of clicks can be imitated.** Take the three mixtures and the dim direct setting in [90G](threequiet.md). Split a pulse into ten windows. Give both counters the same rule. Fire only when **every** window clears one fixed threshold. By changing the hidden waveform, classical fields can produce any desired list of yes or no answers to the eight possible port questions. Both input energies and the integrated mutual coherence can be identical on every trigger.

The source has to be designed for the list of possible transformations. It need not know which one will actually be chosen. To match given probabilities we choose how often to emit each waveform. This is an explicit example of the danger of fitting an unobserved ensemble. It does not predict the probabilities.

![An example of eight possible port readings from ten windows, and the accuracy needed at high overlap](everytable.png)

For example the [listed pulse](everytable-input.csv) gives first port only at $0^\circ$ and $120^\circ$, second only at $240^\circ$, and both on the direct path. In the picture each cross is a cancellation in one window. The one physical setting on a given shot reads just its two rows. The remaining rows are predictions for repeated preparations of this same pulse. Independent output phase shifts in [90I](silentgaps.md) do nothing to these intensities. The rule is increasing in the energy of every bin. Its silent set is a union of regions and fails convexity, so there is no contradiction with the earlier inequalities.

## Statement and construction

Let $r_i$, $1\le i\le m$, be nonzero complex rows of length two, pairwise nonproportional. Each gives the output at a port for a particular route. Equivalent output phase choices count only once. Let $G$ be any positive-definite two-by-two Hermitian matrix with smallest eigenvalue $\lambda$. Write the two input fields as rows of a matrix $W$ of bin amplitudes and require $WW^\dagger=G$. The diagonal fixes each integrated energy. The off-diagonal fixes their complex overlap, using the convention $\sum A_k\overline{B_k}$.

There exists one positive threshold $h$ such that every binary word $b\in\{0,1\}^m$ is obtained by some $W$ with $m+2$ columns under the rule
$$
 b_i=\mathbf1\{\min_k |(r_i W)_k|^2>h\}.
$$
Here $h$ depends on $G$ and the finite row list, never on the word. This is an upper bound on the required bin count.

1. Choose a unit column $v_i$ in the kernel of each row and a unit $v_*$ outside every kernel. A finite union of complex lines cannot exhaust the plane. For $l\ne i$, $r_l v_i\ne0$ since their kernels differ. Let $\mu>0$ be the minimum of all these nonzero squared magnitudes and all $|r_l v_*|^2$.
2. In window $i$ put $\sqrt{\lambda/(2m)}$ times $v_i$ for a desired miss or $v_*$ for a desired click. Call the resulting block $V$. It has $VV^\dagger\le(\lambda/2)I$ by its trace. Every desired miss already has a zero. Every desired click has energy at least $\mu\lambda/(2m)$ in every window so far.
3. Factor $G-VV^\dagger=LL^\dagger\ge(\lambda/2)I$. Append the two columns $LU$ for a suitable unitary $U$. For a uniformly random $U$, either squared component of $r_i LU$ divided by $\|r_iL\|^2$ is uniform on $[0,1]$ by the normalized pair of complex Gaussian components. The chance that **any** fraction is below $1/(4m)$ is at most $2m/(4m)=1/2$ by addition. Hence some $U$ works. These two windows restore $G$ exactly and every energy in them is at least $\lambda\min_i\|r_i\|^2/(8m)$.

Take
$$
 B=\min\!\left(\frac{\mu\lambda}{2m},\frac{\lambda\min_i\|r_i\|^2}{8m}\right),\qquad h=B/2 .
$$
Every bit survives any per-window energy error bounded by $B/4$, including in the nominally dark windows. All these quantities have units of action or energy in one fixed frequency calibration. Optical mixing coefficients are dimensionless.

### From words to probabilities

For $s$ two-port settings with $m=2s$ distinct directions, let $P_j$ be any four-outcome distributions. Give the waveform for word $b$ probability $\prod_j P_j(b_{2j-1},b_{2j})$. The other factors sum out when setting $j$ is selected, leaving precisely $P_j$. Choose independently on each trigger and draw the actual route afterwards. This product extension is standard for disjoint contexts. The physical point of the construction is realizing all words **with the same detector and the same $G$**.

For the [conventional matched-pair prediction](threequiet-records.csv) the two descriptions agree on all four outcomes, including the 0.053397 dim double probability and 0.000091 mixed doubles. The pair calculation incorporates efficiency and dark events. The imitation reproduces the marginal gate records. It does not claim to reproduce independently characterized underlying detector noise or its response to other preparations. With independent repetitions the full joint laws of settings and count flags agree for every sample size. Any rejection rule based solely on these records has equal rejection probability for the two fitted laws. More triggers cannot cure this ambiguity.

## Limits that matter

* The example uses joint control of the two incident histories. It does not model two statistically independent sources, independently verified photon numbers, time-resolved records inside the gate, arbitrary new settings or separated observers. It supplies no Bell-local account of correlations with remote choices. Identical row directions up to phase give identical bits under this rule. Proportional rows at unequal gain impose ordering. Neither permits free assignment.
* The common threshold can be very small. With unit input energies and real amplitude coherence $c$, $\lambda=1-|c|$. At $c=0.9999$ our sufficient threshold is $2.0625\times10^{-7}$ in units of one input energy, with allowed error half as large. No fixed experimental sensitivity is claimed as $|c|$ approaches one.
* At exact rank one both incident waveforms are multiples of a single shape. With $G$ fixed, each output bin list is that shape's intensity times the known scalar $r_iG r_i^\dagger$. The rule then orders the bits by this scalar. For example at identical inputs one mixed output vanishes. With a rank-one pulse the relevant silent sets along its line are disks, so the [90G bound](threequiet.md) also applies. The discontinuity in what can be fitted comes with increasing required sensitivity.
* Integrating the power first removes all hidden freedom at fixed $G$. Each output has power $r_iG r_i^\dagger$. Independent probe measurements of how one dark time window changes a count can rule out **this** receiver. They do not establish a universal rule for real detectors.

## Reproduction

Run **python3 -B LocalExchange/everytable.py** in the [pinned environment](README.md#replay), seed 90010. The rows are the six balanced outputs and two direct outputs at $t=0.33$. The common filler is $(1,2)^T/\sqrt5$. All 256 patterns passed on each of four fixed matrices including the reserved complex case. Direct interference, matrix multiplication and the restored integrated powers agreed within $2.1\times10^{-15}$. The optical threshold calculation takes the fields as input without the desired word. A separate linear program found mixtures on 13 propagated patterns reproducing each of the two test tables within $10^{-9}$. The [controls](everytable-controls.csv) retain failures under integration, inadequate sensitivity and repeated rows. These are exact comparisons and numerical checks of constructed examples. No sampling accuracy about real counters follows.

**Decision.** Even full count data and fixed integrated coherence cannot identify the source and detector under only time-bin monotonicity in this finite experiment. The cost of the imitation is a tailored set of pulse histories, a particular sensitive response and the probabilities being fitted. Conventional quantum optics predicts this example more simply once the incident photon state and readout are specified.
