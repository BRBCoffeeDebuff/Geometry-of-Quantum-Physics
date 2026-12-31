# 39P · A reference pulse has a price

[Reader](pilot.md) · [Unknown amplitude](pilot-proof.md) · [Literature](pilot-protocol.md) · [Sign data](pilot-sign.csv) · [Instrument](pilot-check.md)

## The smaller task

Announce $r=|t|$ but keep its sign secret. Write $S$ for the mean received signal photon number at this magnitude and $R$ for that of a coherent reference. The target is the sign **relative to the sender**, encoded as a classical choice of $\pm r w_f$. For the finite reference, use two orthogonal modes in the joint coherent states with amplitudes
$$
e^{i\theta}(\sqrt R,\ \pm\sqrt S),
$$
averaged over one common uniform phase. The receiver has no further access to the sender's phase. Absolute playback of an unknown optical phase would require a further operation. We score the chosen classical waveform in agreed coordinates. This is the [weak-reference model of van Enk](pilot-protocol.md). The unknown rotation is on the **carrier encoding**. Multiplying a positive-frequency amplitude by an arbitrary phase need not preserve time support of the real field.

## From a sign to a penalty

Conditional on a measurement outcome, let $p$ be the posterior probability of plus for equal priors. The best reply is $r(2p-1)w_f$ by completing the square. The conditional excess averaged over the two possibilities is $Kr^2\,4p(1-p)$. For pure alternatives of overlap magnitude $d$, the optimum mean of $4p(1-p)$ is $d^2$ by [Katz et al., Theorem 2](pilot-protocol.md). One direct verification is to sum the two likelihoods against the common mixture. Cauchy–Schwarz gives
$$
\mathbb E[4p(1-p)]\ge\left(\mathbb E[2\sqrt{p(1-p)}]\right)^2
=\left(\int\sqrt{dP_+dP_-}\right)^2\ge d^2.
$$
The last inequality follows by inserting the measurement resolution of the identity into the overlap and applying Cauchy–Schwarz on each effect. Choose phases so the overlap is nonnegative. In the symmetric and antisymmetric orthonormal basis, the two states have coordinates $(\sqrt{(1+d)/2},\pm\sqrt{(1-d)/2})$. Measure along the two diagonals. The posteriors are $(1\pm\sqrt{1-d^2})/2$, attaining equality for both signs. Equal average and worst-sign performance makes this minimax. For identical states output zero.

With an ideal reference the overlap is $e^{-2S}$, so the worst-sign expected excess is $Kr^2 e^{-4S}$. The minimum probability of a wrong hard decision is $(1-\sqrt{1-e^{-4S}})/2$. When $Kr^2>10^{-4}$ the tolerance balls are disjoint. Every decision to produce a reply in one of them can be turned into a sign test, assigning all other replies arbitrarily. Guessing the sign optimally and playing its exact optimum reaches the lower bound on failure probability. For $Kr^2\le10^{-4}$ silence always meets the tolerance. Minimizing failure probability and minimizing mean cost are different objectives.

## Resolve the common phase

The phase average removes coherences between different total photon numbers. For $L=R+S>0$ the sector $n$ has weight $e^{-L}L^n/n!$ for either sign. It contains the pure symmetric $n$-fold product of the normalized one-particle vector $(\sqrt R,\pm\sqrt S)/\sqrt L$. The overlap magnitude is $d_n=|(R-S)/L|^n$ with $d_0=1$. All outcome probabilities are determined by block diagonal effects. Measuring the sector and then using the corresponding optimal pure-state measurement is allowed. Summing the sector losses gives
$$
\boxed{\min\max_{\pm}\mathbb E\ell=Kr^2\sum_n e^{-L}\frac{L^n}{n!}d_n^2
=Kr^2\exp\!\left[-\frac{4RS}{R+S}\right].}
$$
At zero total energy the exponential factor is one. At $R=0$ the two density operators coincide. As $R\to\infty$ the perfect-reference formula returns. For disjoint tolerance balls the minimum failure probability is the sector average of $(1-\sqrt{1-d_n^2})/2$. The expected excess of a hard sign decision is $4Kr^2$ times that probability. These estimates allow arbitrary classical replies at the receiver. In the general unbalanced case the posterior magnitudes can vary with $n$.

At a fixed total photon budget the exponent is largest at $R=S$. This counts received photons. It is also an energy comparison for identical mode spectra. Loss replaces launched means by the received means under pure attenuation. A fixed external phase standard that reveals the unknown rotation changes the experiment.

## Two instructive examples

* At $r=1$, with one mean signal photon and an ideal phase standard, the predicted mean excess is about $0.0000854$. With the reference also at one the answer is about $0.000631$. At the same total of two, allocating 1.5 and 0.5 raises the penalty to about $0.001041$. The [number-basis solve](pilot-sign.csv) checks both assignments. Two matched pairs with totals $S=R=2$ bring the soft decision to about $0.0000854$ but the hard decision still costs about $0.000171$. The table combines phase-aligned preparations. Independent random rotations for separate pairs require a separate block model.
* For $m$ unit-brightness copies and an ideal reference, the hardest **announced magnitude** need not be one. Maximize $Kx e^{-4mx}$ on $x=r^2\in[0,1]$. For integer $m\ge1$ the peak is $K/(4em)$ at $x=1/(4m)$. This already excludes four copies. For a fixed finite reference substitute $S=mx$ in the boxed expression. Its derivative has the sign of $1-4mR^2x/(R+mx)^2$ for $R>0$, so the endpoints and roots suffice. With no announcement the [nine-state bound](pilot-proof.md) is stronger. A single device must handle the entire amplitude interval.

At balance the nonvacuum signs are orthogonal in every sector. A 50/50 mixer sends the light to one of two different ports. A single click identifies the sign and no click calls for silence. This attains the squared-error optimum in the ideal model with three distinct replies. Leaving out the no-click launches would erase the entire cost.
