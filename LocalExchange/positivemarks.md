# 88W · Blank launches and single-port transfer

[Index](README.md) · [Prior work and test design](positivemarks-protocol.md) · [Program](positivemarks.py) · [Data](positivemarks-data.csv) · [Controls](positivemarks-trials.csv) · [Scan](positivemarks-scan.csv) · [Replay](README.md#replay)

**Count how often all meters stay quiet.** Suppose each of three meters moves on 24% of trials. It is tempting to say that something arrived 72% of the time. But two meters might move together. In the example below they do so on 36% of trials and all three stay still the remaining 64%. Even the full local record can be independent of the distant setting in this example.

![Two distinct explanations with exactly the same probability of a positive reading on each port](positivemarks.png)

Here is where the geometry helps. The [two-frame argument](threerays.md) can fix the **mean number of moving meters** as the analyzer turns. At alignment at most one meter moves, because the two wrong directions are dark. If the blank rate also stays fixed, moving a second meter anywhere becomes impossible. Nothing in this argument specifies how far the moving meter goes.

## A conditional exclusivity theorem

The remote choices $a=I,F$ assign the three rays $u_{aj}$ as in 88T. Bob independently chooses any orthonormal frame $B$ with output rays $b_i$. Write $x_{aji}=|\langle u_{aj},b_i\rangle|^2$. Let $Q_i\ge0$ be simultaneous finite deposits in any common action units, $K=\sum_i 1_{\{Q_i>0\}}$ and $\beta(B)=\Pr(K>0\mid B)$. Require no signalling for the entire local record, including blanks, and remote tag masses $w_{aj}$ independent of $B$.

For each output separately assume
$$
  \Pr_a(j,Q_i>0\mid B)=g_{aji}(x_{aji}),\qquad g_{aji}(0)=0.
$$
The functions may differ. In particular we do **not** require a positive reading with certainty at unit projection. This symmetry includes independence from the completion of $b_i$ to the other two outputs. [88V](unusedpair.md) tests changes to the ray. Completion independence is an extra device premise.

**Claim.** There are constants $c_i\ge0$ with $g_{aji}(t)=c_i t$. For either remote choice,
$$
 \Pr(K=2\mid B)+2\Pr(K=3\mid B)=\beta(I)-\beta(B).
$$
Consequently the fraction with a split lies between half the right side and the whole right side. A fixed probability of any deposit forces exclusivity including in the presence of losses. With no blanks the tag weights are $1/3$ and the chance of port $i$ given tag $j$ is exactly $x_{aji}$.

**Proof.** Fix a port. Its ray can be arbitrary. Write $x$ for the path powers of a candidate ray and $s=\sum\sqrt{x_j}$. The rays $\sqrt x$ and $(1,e^{i\theta},e^{i\theta})/\sqrt3$ have identical ordered Fourier powers when $\cos\theta=(3s^2-5)/4$. Apply no signalling to the port positivity event on each ray. Their equal Fourier totals force the same path total, equal to that at uniform powers. Thus the total is a constant $c_i$ in both frames. At a vertex only one term survives, so all full-projection joint masses are $c_i$. Exchanging a share with zero and then merging two shares gives the same additive, nonnegative function of the share on each tag, hence $c_i t$. This is [88T's argument](threerays.md) without its full-projection premise.

Linearity of expectation gives $\mathbb E K=\sum_i c_i$. At $B=I$ with $a=I$ every tag permits only its own port, hence $\mathbb E K=\beta(I)$. Subtract $\Pr(K>0)$ at the chosen frame, which proves the identity. In the lossless case $c_i\le w_{aj}$ for every $i,a,j$ by choosing $b_i=u_{aj}$. Since $\sum_i c_i=1=\sum_j w_{aj}$, all equal $1/3$. With blanks these weights need not be identified. The all-blank case imposes no constraint on them.

## What fixes the amount?

Suppose the same projection premise also holds for each event $Q_i\in A$ for Borel $A\subset(0,\infty)$. The proof gives a positive measure $\nu_i$ in place of $c_i$, obtained from that port at unit projection. If the blank rate is constant, the full nonblank joint law is
$$
 \Pr_a(j,\text{only }i\text{ positive},Q_i\in A\mid B)=x_{aji}\nu_i(A).
$$
The measure has mass $c_i$. The blank joint mass is $w_{aj}-\sum_i c_i x_{aji}$. In the lossless case if the **conditional** total amount law given each tag is also unchanged under permutations of the output ports, all three measures agree by alignment. Even then, their common normalized law may be any positive law. For example use an independent uniform draw on $[N,2N]$ for the entire deposit, $N>0$. The record is exclusive and the size is continuous. The weaker positivity premise alone imposes still less. No universal unit of action follows.

## Attempts to evade the theorem

* Give each remote tag weight $1/3$ and start with ordinary joint single-port masses $g_{aji}=\eta x_{aji}/3$, with joint blank mass $(1-\eta)/3$ for each tag. For a fixed $B$ put $e=\min_{a,j,i} g_{aji}/2$. For **every** tag in both frames subtract $2e$ from each single, add $e$ to each pair-only outcome and $3e$ to the blank. This leaves every tagged port marginal unchanged, all entries nonnegative and both full no-signalling marginals unchanged across distant choices. For the analog version use one fixed positive amount on every occupied port. The total can change between launches. For $B=\mathrm{diag}(1,1,e^{2\pi i/3})F$ both overlap tables are flat, by direct multiplication. The split probability is $\eta/2$, the largest possible since $\mathbb E K=\eta$. The blank rate rose by the same amount. At $\eta=.72$ the two models in the plot have identical mean total action too.
* Remove the projection premise. Whenever all overlaps in both frames are nonzero, replace every single by a three-way equal split of its amount. Otherwise keep the original law. This preserves the blank rate, the total amount, exact darkness and both no-signalling marginals. A tag can now respond to how the analyzer was completed. The simulation uses a $10^{-13}$ power cutoff to protect numerical zeros.
* Ordinary coherent wave splitting from a locally assigned pure ray gives $Q_i=N x_{aji}$. Directly imposing it on the two remote choices fails already at $B=I$. Path labels give one nonzero port, Fourier labels give three. Such a remote preparation rule would send a message. Ordinary local wave optics does not grant that rule. Compare [74N](gaincurve.md).

The shortest quantum model uses the normalized correlated qutrit pair and a single excitation at Bob. Contracting both analyzers gives joint probability $x_{aji}/3$. Passive outputs with efficiencies $\eta_i$ give $c_i=\eta_i/3$ and the rest blank. The one-excitation sector already rules out two absorptions. The geometric proof replaces this postulate here with calibrated darkness, symmetry, remote consistency and the blank-rate condition. It does not derive the source or the material response.

## What a laboratory could check

Randomize $I$ and the displayed equally spread frame, and independently randomize the remote basis. Use all launches in a fixed time window, report the full pattern and the remote-choice differences before pooling. For the two models at .72 the predicted blank-rate contrast is 0 versus .36. At 5,000 independent launches per cell compare the blank change within each of the two remote choices to $\sqrt{\log(80)/5000}=.02961$ plus a worst-case calibration allowance, family error at most .05. Excess blanks alone do not identify splits without the port symmetry. Test the identity directly with the counts of two and three occupied ports. Dark events, dead time, cross talk, multipair input, clipping and setting-dependent attenuation need independent blocked, injected and delayed-window controls. A finite threshold tests the corresponding registered pattern only. Arbitrarily small positive deposits can be missed. A null bounds these two settings at the calibrated sensitivity.

Run **python3 -B LocalExchange/positivemarks.py**. Seed 88306. Separate pair propagation and the conditional absorption model agreed to $10^{-12}$. For 15 frames and four efficiency vectors, a 48-cell linear program maximized split probability with and without the blank condition. All 60 constrained maxima were zero to $10^{-9}$. The free equally spread case attained the bound at each common efficiency. No laboratory data were used.

**Decision.** A testable population statistic closes a real loophole in an argument for exclusive transfer. It leaves the amount, record formation and origin of the optical symmetry open.
