# 29Z · Optimal wave return with an energy-invariant reader

[Reader's account](reader.md) · [Prior results and design](reader-protocol.md) · [Energy allocation problem](ladder-proof.md)

## 1. What is accessible?

Use the signal, common apparatus, total conservation and final energy support of [29Y §1](ladder-proof.md). Let $N=\lfloor W/\Delta\rfloor$ be two or three. Define
$$
H=1-2e,\qquad S=.8(1-e)+.2f=.4(1+H)+.2 f .
$$
Here e is the mean sign error and f is the mean frequency change **on separate preparations**. On an additional uniform sign ensemble read the apparatus only. All allowed effects commute with its free energy projections, so their probabilities are stationary under free evolution. An external timing reference would have to be included in the apparatus and its width. Let G be the best binary success probability under this restriction, and $D_{\rm read}=2G-1$ its advantage on a scale from zero to one. For unambiguous tests allow a third, inconclusive outcome. A prior randomization that is forgotten cannot be supplied to the reader.

**Claim.** For both widths $S\le5/6$. At equality the largest G at two gaps is $1/2$, whereas at three gaps it is $1/2+5\sqrt5/36$. Even at three gaps no positive-rate, zero-error answer is possible at that score. The devices attaining the two G bounds can implement **identical signal channels**. Near the optimum two-gap advantages are bounded by a square root of the deficit. These are statements about access to a memory. They do not assert an actual irreversible history of events.

## 2. A joint inequality on the wave and reader

Keep the letters $A_k,B_k,C_k,D_k$ of [29X](translate-proof.md) for the four probabilities in apparatus energy bin k, with lowercase letters for the subnormalized vectors, including a reference purifying any mixed preparation. Thus
$$
A_k=w_k-u_k,\quad B_k=u_{k+1},\quad C_k=v_{k-1},\quad D_k=w_k-v_k
$$
with missing entries zero. Every sign-conditioned memory difference after tracing the wave is a sum of off-diagonal terms. Pinch to the common energy bins, which leaves every allowed probability unchanged. The difference within k is
$$
a_k c_k^\dagger+b_k d_k^\dagger+\text{adjoint}.
$$
The optimal unrestricted binary advantage on two equally weighted states is half the trace norm of their difference, by projecting onto its positive and negative eigenspaces. Applying this after pinching and even granting access to a purifying reference can only help. The triangle inequality and the trace norm of a rank-one map give
$$
\boxed{D_{\rm read}\le\sum_k(\sqrt{A_k C_k}+\sqrt{D_k B_k})
\le\sum_{k=0}^{N-1}\sqrt{w_k w_{k+1}}.} \tag{1}
$$
For the second step combine the pair $\sqrt{A_{k+1}C_{k+1}}+\sqrt{D_k B_k}$ and apply Cauchy–Schwarz. This recovers the [adjacent-level bound](reader-protocol.md) already known from finite reference theory. In contrast the wave objective is
$$
H\le\sum_k(\sqrt{A_k D_k}+\sqrt{B_k C_k}).
$$

Both histogram bounds are attained together on a discrete ladder for any feasible table. Use the aligned rotations in [29X §3](translate-proof.md). The stay components within k are positive multiples of one vector, and the flip components are positive multiples of a second orthogonal vector. The sign measurement compares their equal sum and difference **within** each energy level. It attains the first bound in (1). No additional phase rotation between distinct energies is used. The second inequality in (1) need not be sharp in the presence of a wave constraint.

## 3. Why only two short sequences survive at the optimum

In the [29Y support argument](ladder-proof.md#3-upper-bound-on-h) choose
$$
q=13/12,\quad r=7/12,\quad c=5/12.
$$
These give $q-r=1/2$ and $(q-c)(q+c)=1$. For $N=2$ take $x=(-c,0,c)$, for $N=3$ take $x=(-c,-c,c,c)$. For each stay term,
$$
2\sqrt{A_kD_k}\le(q+x_k)A_k+(q-x_k)D_k .
$$
For each link $v_k,u_{k+2}$ the weights are $r-x_k=r+x_{k+2}=1$. The unused $u_1,v_{N-1}$ have strictly positive available weights. Summing gives $H+f/2\le q$, or $S\le5/6$.

For two gaps the middle site has **no link**. It contributes at most $w_1$ to $H+f/2$, since $\sqrt{(w_1-u_1)(w_1-v_1)}\le w_1-(u_1+v_1)/2$. Hence, writing $z=w_1$,
$$
S\le5/6-z/30,\qquad
G\le1/2+\sqrt{z(1-z)/2}. \tag{2}
$$
The second statement follows from (1) by maximizing over $w_0+w_2=1-z$. At equality in S the reader has no information at all. This does not require saturation of the reader bound or a choice of pointer. For deficit $\delta=5/6-S$ use $z\le30\delta$ in the second bound up to $z=1/2$ and the absolute maximum afterwards.

At three gaps, equality for S forces $u_1=v_2=0$, $v_0=u_2$, $v_1=u_3$. On the left end k of either pair $k,k+2$, the stay masses satisfy $D_k=4A_k/9$ and at the right end $A_{k+2}=4D_{k+2}/9$. Thus all optimal tables have
$$
w=(t,1-t,t,1-t)/2,\quad
u=(0,0,5t,5(1-t))/18,\quad
v=(5t,5(1-t),0,0)/18,\qquad 0\le t\le1.
$$
The two-gap optimum is the even pair alone. Both have $f=5/18,\ e=1/36$. Substituting the three-gap table into (1),
$$
D_{\rm read}\le \frac{5\sqrt5}{9}\sqrt{t(1-t)}\le\frac{5\sqrt5}{18}.
$$
The aligned device attains the bound. At $t=1/2$ the prior probability of each level is $1/4$.

## 4. Identical returned channel, even on entangled probes

For each aligned device the overlaps of the stay vectors are $2/3$, those of the two flip vectors are $5/18$, and all stay-flip overlaps vanish by the degenerate flag. Directly tracing the memory gives the Pauli channel
$$
\Phi(\rho)=\frac{25\rho+10X\rho X+Z\rho Z}{36},
\qquad X=|0\rangle\langle1|+|1\rangle\langle0|,\quad
 Z=|0\rangle\langle0|-|1\rangle\langle1|.
$$
All four matrix units have the same images independently of t. Linear extension to a passive reference therefore gives identical joint output with that reference. It is unnecessary to assume that all maximizers implement this particular map.

Vary the relative phase between the even and odd portions of the initial state. It cancels from every two-gap product and all stay-flip overlaps still vanish. Forgetting an equally random relative sign destroys the one-gap products and makes the invariant reader's success exactly $1/2$. This gives a second way to change G with the same channel. If a separate system records the random sign, handing that system to the reader changes the preparation and access assumptions.

With unrestricted coherent access for a pure preparation, the standard Pauli dilation has three flag amplitudes $\sqrt{25/36},\sqrt{10/36},\sqrt{1/36}$. Conditional on the sign the first two amplitudes form one vector with relative sign $+$ or $-$, while the last is an orthogonal component with identical weight in both cases. Their trace distance gives $G_{\rm free}=1/2+\sqrt{250}/36$. Equal channel Gram matrices identify the dilation supports up to an isometry, but that isometry need not preserve energy. This is consistent with [unrestricted channel compatibility](reader-protocol.md). The missing phase reference is a physical constraint.

## 5. Even rare answers need not be certain

At an optimum, equality in the wave bound forces the stay vectors to be positively parallel in each bin where both are nonzero, and likewise the flip vectors. This follows from equality in the real part of Cauchy–Schwarz. On the three-gap middle bin 1, write $a_1=a$, $d_1=(2/3)a$ and $b_1=c_1=b$. For any positive effect E in this bin set $u=\|\sqrt E a\|$, $v=\|\sqrt E b\|$. In the difference of its probabilities on the two signs, the cross term is bounded by $2(1+2/3)uv$. Their sum is $(1+4/9)u^2+2v^2$. The absolute difference divided by the sum is therefore at most
$$
\frac{1+2/3}{\sqrt{2(1+4/9)}}=\frac5{\sqrt{26}}.
$$
The other middle bin has the reversed ratio with the same bound. The outer bins have no sign contrast. Any allowed effect sums contributions from these bins. At equal priors its posterior probability for the more likely input is at most
$$
\frac12\left(1+\frac5{\sqrt{26}}\right)=.9902903378\ldots .
$$
This is attained by a rank-one projection within an occupied middle bin of the coherent aligned example, balancing the two denominator terms with matching phases. Thus even the highest confidence among very rare announcements is less than one. A stationarity restriction inside a coarsened energy bin can only further reduce access.

**Failure of continuity for certainty.** Perturb the two-gap reference to masses $((1-z)/2,z,(1-z)/2)$, keep the outer conditional flip probabilities $5/9$ in the allowed direction and leave the middle input alone. The aligned construction gives
$$
5/6-S=z/30,\qquad G=1/2+\sqrt{5z(1-z)/18}.
$$
So the square-root order of (2) cannot be improved. On the middle output the two subnormalized memory vectors are
$\sqrt z\,|{\rm stay}\rangle\pm\sqrt{5(1-z)/18}\,|{\rm flip}\rangle$.
Attenuate the larger amplitude to the smaller with an ordinary two-outcome filter, declaring the removed part undecided. The equal amplitudes allow a perfect sign test. The overall conclusive probability is $2\min(z,5(1-z)/18)$, positive for every interior z and tending to zero at the optimum. This is the familiar binary symmetric unambiguous filter. This control gives no guarantee of an error-free event at finite experimental precision.

## 6. Robust joint test and replication

Assign the randomized score described in [the reader's account](reader.md). From (2)
$$
.9S+.1G\le.8-.03z+\frac{.1}{\sqrt2}\sqrt{z(1-z)}
\le .8+\frac{\sqrt{.0059}-.03}{2}=.8234057287\ldots
$$
by setting $2z-1$ equal to a cosine. This is a conservative bound, without an assertion of simultaneous saturation. The three-gap optimum with coherent equal copies gives $.8+\sqrt5/72$. Move these by .001 toward each other. [Binomial tails](reader-cost.csv) give size .00999496 and power .95065444 at 58,658 or more successes out of 70,866. This is one new experiment testing access as well as return. The previous wave-only test cannot separate the two same-channel examples. The size calculation assumes independent launches, a common operation and verified preparation, score and support limits.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B LoopPhase/reader.py
python3 -B LoopPhase/reader_plot.py
python3 -B LoopPhase/verify.py
~~~

[Environment](README.md) · [Full density matrices](reader.py) · [Equal-channel tests](reader-data.csv) · [Near-optimal family](reader-near.csv) · [Random devices](reader-random.csv)

The evolution uses the explicit sector rotations of 29X. Compute both partial traces, compare the four matrix units to the displayed Pauli channel, diagonalize the pinched and unrestricted memory differences, and separately evaluate a fixed detector comparing the flags in every energy space. In the 48 main cases the largest matrix-unit error is below $2\times10^{-16}$. Confidence comes from the largest eigenvalue of either density matrix whitened by their sum on its support. The kernel checks test a one-sided perfect announcement, using eigenvalue cutoff $10^{-11}$. Kernel numerics alone cannot certify zero. Held-out weights .17 and .83 agree with the prediction. In the near-optimal table the perfect rate is the analytic filter value, while the confidence and kernel test use the evolved matrices.

For 288 additional draws test arbitrary random energy-block unitaries with one, two or three states per energy and pure or mixed preparations. The first implementation of the fixed flag analyzer assumed two states per energy and failed the dimension check. It now compares the first two when available and uses a fair random guess on unmatched dimensions. This correction leaves spectral discrimination unchanged. Seeds 2912801–2912802 control device draws and 50,000 binomial replications per hypothesis. Absolute tolerance $10^{-9}$. The trial calculation is a proposal and the wave and record examples are simulations, with no fundamental deviation from quantum mechanics.
