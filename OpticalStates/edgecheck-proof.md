# 58T · A failure of adjacent scores and a replacement using one projection

[Reader](edgecheck.md) · [Checks](edgecheck-check.md) · [Literature and protocol](edgecheck-protocol.md)

### A bounded-action copy

Use [58R](weakcurrent-proof.md) with $c^2=1-e^{-2\lambda/n}$ and $\gamma=\sqrt{1-c^2}$. For signs $S_i=\pm1$ and $X_i=2Z_i-1$, set $X_0=0$ and $X_i=cS_{i-1}$ thereafter. The ordinary affine probe gives $E[S_i\mid\text{past}]=c^2 S_{i-1}$. All signs are fair and adjacent products average $c^2$, fixing every adjacent table. Products two steps apart have mean $c^4$ instead of $c^2$. This is already a simple check against this particular copy.

Give the two amplitudes relative phase $\pm\arccos(\gamma^{i-1})$ for $i\ge1$ with independent fair orientation. At zero align phases. The mean quadrature in phase is $\gamma^i$ and the perpendicular mean vanishes. The entire average fringe scan at each time agrees. Absolute movement still grows as required by 58R.

For the recorder in [58S](recordedge-proof.md) take a triangle in every bin $i\ge1$ starting and ending at zero with central height $Hc S_{i-1}$. It has mean $HX_i/2$. In bin units $\int f^2=(n-1)H^2c^2/3$ and $\int |f'|^2=4(n-1)H^2c^2$. Cauchy–Schwarz in frequency gives

$$
\mathcal A(f)\le\|f\|_2\|f'\|_2\le 2(n-1)H^2c^2/\sqrt3\le4\lambda H^2/\sqrt3.
$$

The phase manipulations need their own apparatus. Only the channel writing the share is priced here. Thus the first two scores cannot force the logarithmic action growth.

### Replace the law with two measured expectations

Predeclare any predicted normalized vector $q_i$ computed from reports strictly before $i$, with second squared magnitude $P_i$. The actual two-arm vector $u_i$ has second squared magnitude $Z_i$. Require a calibrated two-mode rotation at an independently drawn uniform time, isolated until intervention. The same pre-switch state must occur as on uninterrupted launches. Let $\delta$ be the mean measured fraction orthogonal to $q_i$. Pathwise,

$$
|Z_i-P_i|^2\le 1-|\langle q_i,u_i\rangle|^2.
$$

Indeed the Hermitian difference of the two rank-one projectors is traceless with eigenvalues $\pm\sqrt{1-|\langle q_i,u_i\rangle|^2}$. Its second diagonal entry is the difference of shares. This proves $\sum_i E(Z_i-P_i)^2\le n\delta$. The same estimate for a mixture follows by averaging.

From uninterrupted runs estimate the expectation $B_b=E T_b(P)$ of one prefix statistic, with lag cutoff $b$ fixed before testing,

$$
T_b(P)=\frac1\pi\sum_{r=b}^{n-1}\sum_{i=0}^{n-r-1}\frac{(P_{i+r}-P_i)^2}{(r+1)^2}.
$$

Require that the recording primitive has bin averages $H(M_i-1/2)$ with $(\sum_i E|M_i-Z_i|^2/n)^{1/2}\le\rho$. The same rectangle bound as 58S gives $E\mathcal A/H^2\ge E T_b(M)$. The triangle inequality in the joint norm of random weighted pair differences, with $\sum_{r\ge b}(r+1)^{-2}\le1/b$, gives

$$
\boxed{\frac{E\mathcal A}{H^2}\ge
\left[\sqrt{B_b}-2\sqrt{\frac{n}{\pi b}}\,(\sqrt\delta+\rho)\right]_+^2.}
$$

No prior on the labels or calibrated transition kernel is needed in this inequality. Only two real averages are used for fixed $b$, although many settings and many independent launches may be needed. Under ideal positive diagonal probes use $P_i=(1+\tanh(u K_i))/2$ with $u=\operatorname{atanh}c$ and $K_i$ the sum of the first $i$ signs. Set $q_i=(\sqrt{1-P_i},\sqrt{P_i})$. Multiplication of amplitudes gives $\delta=0$ exactly and $B_b=L_b$ from 58S. This recovers the growing lower bound when the measured scores attain the ideal values, irrespective of how the reports were made.

### Loss of identification

A controller learning the probe setting in advance can substitute the target vector only on interrupted runs. Dark output then gives no information about the recorded trajectory. Likewise a disappearing input can fake darkness. Require both output energies and the calibrated total, or count missing runs against the tested alternative. Finite unpriced writing errors can defeat a growth claim.
