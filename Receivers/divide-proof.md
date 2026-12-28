# 32J · The geometric cost of dividing an exit

[Reader's version](divide.md) · [Precedents and frozen design](divide-protocol.md) · [Direct multiport calculation](divide.py)

## Which decisions are being compared?

A normalized classical pulse can have arbitrary unresolved coherent components represented by two vectors $A,B$ in the same complex mode space. Write $\|A\|^2+\|B\|^2=1$. This normalization fixes the signal energy unit on each admitted launch. All components see the same analyzer. Draw an independent uniform sign $\sigma$ after the preparation. Use the lossless transformation

$$
Y_\sigma=\sqrt p\,A+\sigma e^{i\phi}\sqrt{1-p}\,B,\qquad
Z_\sigma=\sqrt{1-p}\,A-\sigma e^{i\phi}\sqrt p\,B .
$$

The final pads see $(\sqrt q\,Y_\sigma+\sqrt{1-q}\,C,\sqrt{1-q}\,Y_\sigma-\sqrt q\, C,Z_\sigma)$, where $C$ is an auxiliary input. Use $1/2\le p<1$ and $1/2\le q<1$. The two transformations are unitary, so total output energy is $1+\|C\|^2$. With the auxiliary empty, to deliver the whole pulse to one of the three final pads requires at least one minus its existing energy in transfer. Direct redistribution in the accounting model attains this bound. A minimum selects a brightest pad. This is an explicit location and timing assumption about the decision.

For one photon in A, passive unitaries give output amplitudes $\sqrt{pq},\sqrt{p(1-q)},\sqrt{1-p}$ up to port phases. Ordinary number detection gives probabilities $pq,p(1-q),1-p$. The other input paths are in vacuum. The wave model may use arbitrary hidden light in B for the same nominal preparation. The auxiliary has an independent empty-input condition. A general vacuum field model would need to predict its own auxiliary response.

## Exact bound

Put $x_\sigma=\|Y_\sigma\|^2$. For $C=0$ the brightest divided pad has energy $q x_\sigma$ and the lone pad has $1-x_\sigma$. Thus a divided pad is possible only when $x_\sigma\ge 1/(1+q)$. The two signs satisfy
$$
\min(x_+,x_-)\le (x_++x_-)/2
=p\|A\|^2+(1-p)\|B\|^2\le p .
$$
The last inequality is the two-projector sum bound of [Miyadera and Imai, Theorem 2](https://arxiv.org/pdf/0707.4450) in a basis that diagonalizes their sum. The overlap is $2p-1$. Here the interference cancellation gives a direct proof, even for mixed signals. Hence the optimal probability of a divided winner is
$$
W(p,q)=
\begin{cases}
1/2,&p<1/(1+q),\\
1,&p\ge 1/(1+q).
\end{cases}
$$
The upper half is attained by A alone, allowing favorable ties. In the lower region align the input with $Y_+$ so it wins that setting. Mix equally with the opposite alignment for symmetry. Every admitted field loses at least one sign, so averaging over any common ensemble proves sharpness. When the sign is predictable the bound rises to the larger sign probability for fixed biased frequencies, and can become one for perfect knowledge. No hidden noncontextuality or independence of the final detector decisions is used.

The registered $p=5/8,q=1/2$ gives a strict gap $1-(1+q)p=1/16$ on the losing setting. At $p=2/3,q=1/2$ the three pads can tie for both signs. At $p=5/8,q=.62$ a divided pad can win strictly in both settings. Those controls are needed. The two settings by themselves cannot be reduced to one while allowing arbitrary incident directions, since a field can always align with a specified $Y_\sigma$.

### A sharp auxiliary threshold

If the ideal auxiliary has norm squared at most $r$, at the sign with $x_\sigma\le p$ the larger divided energy is no greater than
$$
\max\{(\sqrt{qp}+\sqrt{(1-q)r})^2,
(\sqrt{(1-q)p}+\sqrt{qr})^2\}.
$$
For the balanced case the two expressions coincide. In the lower region the first reaches $1-p$ first. To see this, at $r=p$ the two are equal and at least $p\ge1-p$, and below $p$ the first dominates. A fully coherent auxiliary parallel to A with $B=0$ attains the first expression simultaneously at both signs. Therefore the first possible double win occurs at
$$
r_*=\frac{(\sqrt{1-p}-\sqrt{qp})^2}{1-q}=.0056936062\ldots
$$
for the nominal design. This is a **per-launch energy ratio**, not a mean or an amplitude. The [curve](divide-light.csv) uses the balanced splitter. For $r=.006$ a sign on C selects either divided pad strictly. Give each sign probability $5/16$ and use A alone with probability $6/16$. Normalize the full pulse to one in each case. This law reproduces all the ideal photon outcomes without relying on detector errors. Its mean leak understates the conditional leak. The result excludes a mechanism only with an independently controlled auxiliary.

### Simultaneous finite errors

Allow the signal alone to miss each final energy by at most $\eta=.008$ in signal units, and assume passive optics of norm at most one on signal and auxiliary. The latter can inject an arbitrary coherent output vector of norm at most $\sqrt r=.02$. For either divided pad compare its energy to the lone pad by a diagonal form $M$ with entries $1,-1,0$ in the appropriate order. Its operator norm is one even for unresolved modes. If $s$ and $c$ are the two output contributions then
$$
|\langle s+c,M(s+c)\rangle-\langle s,Ms\rangle|\le2\sqrt r+r.
$$
Thus at least one setting still loses by at least $1/16-2(.008)-2(.02)-.0004=.0061$. Separately compare each divided pad to the lone one. The conclusion covers errors correlated with switch and field. If a paid pad may instead fall short of the brightest by less than .0061, this same registered comparison still works. There is no guarantee above that amount from this calculation.

### Earlier decision

Another explicit counterexample is a preparation of A alone with probability $p$ and B alone otherwise. Choose the brighter of the **two intermediate** outputs. For $p>1/2$ the first preparation chooses Y and the second chooses Z, independent of sign. Divide the selected Y energy equally and pay either tied daughter fairly. This uses a new decision stage and matches the three one-photon frequencies. Calling a completed event by a refined software label also leaves the original side probability unchanged. Neither mechanism enforces the final minimum. No physical detector model is derived by programming those choices.

## Experiment and verification

Use synchronized reference gates, a fresh sign after preparation, a three-pad switch, a controlled final splitter and the same gate length and recovery rule for all pads. Score the three-bit records 100 and 010 as one and the other six as zero. No-click and double records stay in the denominator. If a true paid pad goes unregistered that can only lower a correct score. False divided hits on lost or unrelated trials, incorrect assignments, imperfect settings beyond tolerance, compromised auxiliary inputs, extra signals and possible advance information about the coin must together add at most .010 in absolute probability. A class of untrustworthy launches of fraction $w$ costs at most $w$ conservatively. The resulting null is a measured rate at most .510. This is a one-sided test without an efficiency correction on the divided winner.

For the conventional comparator use the [32G gate model](third-proof.md#statistical-comparison). For occupation $n=0,1,2$ in A and empty other inputs the two disjoint sole probabilities are added, each with
$$
(1-d)^2[(1-\lambda+\lambda x)^n-(1-d)(1-\lambda)^n]
$$
for efficiency $\lambda=.96$, independent dark probability $d=.000002$ and individual port probability $x$. An independent enumeration sums all output allocations including missed photons and dark bits. This assumes no independent second source and no interference from other input modes. Model and simulate 1% vacuum and pair contamination separately.

In 4,096 iid trials reject at 2,253 or above. The binomial [size bound](divide-size.csv) is $1.56\times10^{-7}$ or less, conditional on calibration. At any alternative mean at least .58 the miss probability is at most .000051. Reserve the remaining error allowance below .01 for calibration failures. Record every herald, source timing, switch, detector recovery, gate and outcome. Independently check photon occupation and losses to establish power. Check the complex optical response over the occupied modes with calibrated single and interfering inputs, bounding each port's quadratic-form error in operator norm. Bound coherent leakage with phase-sensitive measurements or characterized source isolation. Average darkness alone cannot certify a per-pulse claim. For example if one can independently bound the *mean of the leakage ratio* by $2\times10^{-6}$, Markov bounds the fraction above .0004 by .005. A ratio of means without a lower bound on signal energy does not give this guarantee. Any additional exceptions must fit the remaining budget. Blank and deliberately injected calibration trials should audit all three assignments and timing. A null constrains the calibrated conjunction only.

[Matrix checks](divide-check.csv) use both direct propagation and a separate expansion of all energies. The complex-phase mixed holdout includes three incoherent components and bounded leakage. [Meshes](divide-mesh.csv) refine separately over intensity and relative angle. The exact best weaker-sign advantage $(1+q)p-1$ occurs at A, included on every grid. Grids are not independent trials. [Controls](divide-control.csv) include favorable exact ties, a less even divider, the sharp common ensemble, an auxiliary field and early localization. [Complete simulated records](divide-counts.csv) are sampled conditional on binomial sign totals, with simultaneous 99% prediction intervals checked over ten models, two signs and eight patterns. Only the registered test was used for the primary comparison.

The wave model takes three real signal coherence coordinates, their distribution, a localized unit and the final payment rule. The photon benchmark needs the prescribed input and the same two optical ratios. Both sides need a readout. The cost calculation rules out a possible ordering law. It supplies neither a transfer dynamics nor a physical clock.
