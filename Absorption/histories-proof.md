# 30R · Count records once, even with a free initial boundary

[Reader explanation](histories.md) · [Literature and design](histories-protocol.md) · [Implementation](histories.py)

## Zero traffic

Use [30Q](balance-proof.md), with its unit payment, half inputs and no external supply. In half units let the store width be the integer $m=2K\ge1$. Positive m allows alternating zero-cost records. The start can be chosen separately for each history. With zero flow, the fill tracks the running sum of $\pm1$ steps plus a constant. A record works iff its range R, including the starting zero, is at most m. Allowing real starting levels gives the same possible words as allowing integer levels because the extrema are integers.

Let $A_m$ be the adjacency matrix of the path through $0,\ldots,m$, and $S_m(n)=\mathbf1^T A_m^n\mathbf1$. A feasible record appears once for every integer start that fits, hence with multiplicity $(m+1-R)_+$. The **number of distinct strings** is therefore

$$
D_m(n)=S_m(n)-S_{m-1}(n).
$$

At m = 2, $D_2(2k)=3\cdot2^k-2$ and $D_2(2k+1)=4\cdot2^k-2$ by counting excursions from the middle and ends. At twelve gates this gives 190, in contrast to 192 paths including starting levels. Returning to the same fill further requires zero displacement. The trace counts closed paths with their start, and is zero for odd length. For m = 0 each gate inevitably costs a half and **all** words attain that cost.

Substitute the positive vector $v_j=\sin[(j+1)\pi/(m+2)]$ into the adjacency recursion. Its eigenvalue is $2\cos(\pi/(m+2))$. Bounding $\mathbf1$ above and below by fixed positive multiples of v proves exponential growth with this base, even for a periodic path. Since $D_m\le S_m\le(m+1)D_m$, the largest asymptotic entropy per bit position in any zero-flow record is

$$
h_m(0)=\log_2[2\cos(\pi/(m+2))].
$$

The uniform measure on the distinct length-n words reaches $\log_2 D_m(n)$ bits by the usual maximum entropy bound. A consistent stationary realization follows below. This is the known [bounded running sum problem](histories-protocol.md). A pure alternating law with a fair initial bit has entropy rate zero instead. At m = 2, independent orientation of return pairs reaches the maximum $1/2$ from a fixed middle start. Neither the frequency nor the law of order is selected by the path constraint alone.

## How much transfer buys a bit of entropy?

Assume an upper bound c on the limsup expected gross traffic per gate. The output rule can depend on all gates. By 30Q, replacing any control by the greedy one from zero increases its minimum possible total cost by at most K. This bounded boundary adjustment is why **any** initial fill, even a hidden real variable correlated with every future label, causes no rate penalty.

Use $0<w\le1$ and add a self-loop of weight w at each end of $A_m$ to get M. Every label string from the fixed start is a unique clipped walk. An outward step at the wall pays 1/2 and all other steps pay zero. Thus the sum from zero of $w^{2C_0}$ is $Z_n=e_0^T M^n\mathbf1$, with $C_0$ the greedy cost from zero. For every probability law on strings, nonnegativity of relative entropy to the normalized weights gives

$$
H(B_1,\ldots,B_n)\le\log_2 Z_n-2\mathbb E C_0\log_2 w.
$$

Write $\rho(w)$ for the top eigenvalue of M. Again bounding by a positive eigenvector and taking the best weight gives an upper bound on the limsup entropy rate

$$
h_m(c)\le\inf_{0<w\le1}\ \{\log_2\rho(w)-2c\log_2 w\}.
$$

This is the [standard weighted path calculation](histories-protocol.md). To check equality here, choose the positive Euclidean unit eigenvector v. Define a stationary walk by $P_{ij}=M_{ij}v_j/(\rho v_i)$ and $\pi_i=v_i^2$. Symmetry of M verifies detailed balance. Reflection about the middle interchanges A with B, so each position is fair. The stationary mean traffic is $c_w=(\pi_0 P_{00}+\pi_m P_{mm})/2$. Averaging $-\log_2 P_{ij}$ over positive transitions cancels consecutive log v terms, attaining the bound for $c=c_w$. Observing labels loses at most $\log_2(m+1)$ bits over the **entire** record, since the initial level and labels recover the path. This is Shannon entropy of the visible labels. No claim of randomness against an observer given a hidden seed.

Continuity of the simple positive eigenpair gives every cost between zero at w = 0 and $1/[2(m+1)]$ at w = 1. The first case follows by a limit or the same walk with no loops. The second gives independent bits since both moves have probability one half at every level. Higher budgets leave the maximum at one bit. For m = 2, $w=.5$ gives mean .08704 units, at most .9278 bits per launch, and a same-bit triple probability .11285 **for this maximizing law only**. Other laws with the same budget need not give that probability. No physical reason for choosing this law was found.

## Triples with readout error

At K = 1 and zero transfer, three A wins need at least $3(.5-.005)>1$ units from storage. Three losses overflow it by the same reasoning. The inequality assumes a deterministic .005 bound per gate in net increments, stronger than the aggregate input budget of 30Q. A physical external battery, larger storage, uncontrolled reset or free electronic reporting invalidates the test.

Use the same [source, flag law and independent calibration requirements](balance-proof.md#the-observable-and-its-uncertainty) as 30Q. In 600 disjoint triples count all-equal raw A bits, accepting neither losses nor doubles as reasons to remove a gate. A single corrupted bit changes this count by at most one. Let $E\sim\mathrm{Bin}(1800,.006)$ dominate errors under either model by the conditional bound. Reject the zero-traffic model at 75 triples. Size is at most $\Pr(E\ge75)<10^{-37}$ under calibration. Under ideal independent fair bits each triple agrees with probability $2/8$. The miss bound is

$$
\Pr(E>36)+\Pr(\mathrm{Bin}(600,.25)\le110)<.000062.
$$

[Design figures](histories-test.csv) assume no probability of calibration failure in these bounds. If using both 30Q and 30R, a union bound including .009 total calibration failure probability keeps family size below .01. Different physical nulls remain distinct. Neither is a test of all geometric models or of quantum theory against random particles.

[Reproduce](README.md#replay) by running histories.py and histories_plot.py. Enumerated [counts](histories-counts.csv) for every word through length 12 and all four widths, including the closed walk check. [Weighted sums](histories-weights.csv) verify the direct clipped strings from zero against matrix powers, and bound the optimized sum between the fixed-start sum and the sum over starts. [Stationary checks](histories-data.csv) compare entropy to the pressure formula within $10^{-9}$ and traffic to a centered log-weight derivative with step $10^{-5}$ within $10^{-6}$. The endpoints match the sine formula and 30Q. Held-out width three and weight .37 passed. No simulations of unknown hardware and no fitted probabilities.
