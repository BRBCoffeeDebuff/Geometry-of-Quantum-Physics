# A linear certificate from a binary monitor at one efficiency

[Reader](oneblink.md) · [Checks](oneblink-check.md) · [Literature and protocol](oneblink-protocol.md)

## Setup

Use the [51G first principles and assumptions](countback-proof.md) for a single-pass phase orbit with shifts $-1,0,1$ per photon. Total count sectors including the reference are classical after randomizing the common phase on all received modes. No external system can retain a correlated phase or encode the randomized choice. The sign detector may be any measurement fixing a classical record before learning the axis. On random separate launches a fixed on/off monitor has click probability for sector $k$ at least $q_k=1-(1-\eta)^k$ with $\eta=.20$. This needs only a lower response guarantee. Independent thinning followed by threshold detection is one way to get it. Overcounts are allowed.

Let $Q$ be the monitor click probability, $P$ the correct-sign probability, and $p_1$ the probability of total count one at the common input. Missing monitor data count as a click and missing answers as failures. For 4,096 axes and .001 radian phase error, [the grid argument](countback-proof.md) gives $\epsilon=.001+\pi/(4\cdot4096)$ and maximum gains over chance
$$g_0=0,\quad g_1=\sqrt2/\pi+\epsilon,\quad
g_2=\min(1/2,\sqrt{22}/(3\pi)+2\epsilon),\quad g_{k\ge3}=1/2.$$
The cap in $g_2$ is active. Thus the finite test needs only the exact one-photon geometric result and a trivial cap for higher counts.

Choose $c=\max(g_2/q_2,1/(2q_3))=25/18$ and $d=g_1-cq_1=0.1735721279\ldots>0$. Each sector satisfies $g_k\le cq_k+d\,1_{\{k=1\}}$. This is the smallest $c$ with the stated upper bounds for sectors other than one. Therefore
$$P-cQ\le1/2+d p_1,\qquad
p_1\ge\max(0,(P-cQ-1/2)/d).$$
No moment of $k$ enters. This is a conservative certificate under specified response and angle uncertainty. It is not an optimal inference from all possible records.

For exact efficiency .20 a definite single photon and the mixture with $p_2=5/9,p_0=4/9$ give identical $Q=.20$. The ideal continuous scores are $1/2+\sqrt2/\pi$ and $1/2+(5/9)\sqrt{22}/(3\pi)$ by [51F](paidcurve-proof.md). At $\eta=.95$ the same affine strategy gives $d<0$. A monitor near saturation poorly distinguishes one from multiple photons by their relative click rates. This particular lower bound then fails.

An optical field that is a classical mixture of coherent states has $p_1=\mathbb E[I e^{-I}]\le1/e$ under Poisson counting with total intensity $I$. A valid lower bound above .8 excludes that preparation class. With a new independent vacuum label sent directly to the decoder, sign predictions could be perfect regardless of photon number. A supplied reference phase correlated across sectors also changes the model.
