# 34W · Finite output space for a coherent decoder

[Reader explanation](decode.md) · [Screened claims](decode-protocol.md) · [Simulation](decode.py)

## 1. Model and primary observable

An unknown qubit has logical states $k=0,1$ at distinct positive energies $E_k$. A separate reference carries the opposite energy so $|0,1\rangle$ and $|1,0\rangle$ have the same total. Use the equal positive superposition of these as input and test the same state on output and reference, with the bank empty and no other outputs except an auxiliary space of dimension $d$. This is an unconditional entanglement fidelity including any failure to clear the bank. It is not single-state fidelity after announcing a successful trial.

With a single excitation, [34S](collect-proof.md) and [34U](array-proof.md) transfer each tone fully to its normalized collective mode. No repeated-site transition is possible. Include calibrated mode phases in the following amplitudes. Let

$$
|k\rangle\ \longmapsto\ \sum_{i=1}^M |i,k\rangle |x_{ki}\rangle_E,\qquad
\|x_{ki}\|^2=p_{ki},\qquad \sum_i p_{ki}=1 .
$$

The inaccessible system $E$ includes purifications of all external reports. In the main case its subspaces for different sites are orthogonal, with
$x_{ki}=\sqrt{p_i}\,v_{ki}$, $\|v_{ki}\|=1$, $z_i=\langle v_{0i},v_{1i}\rangle$. A site report is compatible with additional phase or tone information inside each sector. We initially assume identical site weights for both tones.

Permit arbitrary energy-conserving isometries on the bank and blank local resources. The successful part of each is a contraction $A_k:\mathbb C^M\to\mathbb C^d$ transferring $k$ into its corresponding output. The register is energy degenerate. Every other local degree of freedom must be reset for success. Unrestricted failure subspaces allow unitary completion. Different $k$ sectors can use different maps without a time reference since success preserves their respective energies. Extra inaccessible local systems containing information on success count in $d$. Changing that rule is a different resource comparison.

Write $X_k$ for the matrix with rows $x_{ki}$ in an orthonormal environmental basis (components written without conjugation). The two unnormalized amplitudes for the output and reference tests are $(A_0X_0\pm A_1X_1)/2$. Hence

$$
F=\tfrac14\|A_0X_0+A_1X_1\|_F^2,\qquad
T=\tfrac12\sum_k\|A_k X_k\|_F^2 . \tag{1}
$$

Here $T$ denotes the probability of transfer into the correct energy with blank bank, not a sweep time. It is the sum of the two sign probabilities, and can be one with zero phase sensitivity. In a usual quantum channel description the auxiliary label indexes Kraus operators. We restrict the success part and explicitly count failures, as distinct from unrestricted erasure of the site subspace.

## 2. Perfect location marks and equal profiles

**Claim.** Put $w_i=p_i(1+|z_i|)/2$. Then

$$
\boxed{\ F_{\max}(d)=\sum_{i=1}^{\min(d,M)}w_i^\downarrow \ } .
$$

The arrow orders weights from largest to smallest. The values of $p_i$ need not be equal to one another. For $u_i=A_0|i\rangle,\ v_i'=A_1|i\rangle$, orthogonality across sites reduces (1) to a sum of terms

$$
\frac{p_i}{4}(\|u_i\|^2+\|v_i'\|^2+2\operatorname{Re}[z_i\langle u_i,v_i'\rangle])
\le w_i\,\frac{\|u_i\|^2+\|v_i'\|^2}{2}.
$$

Each final multiplier is at most one and their sum is at most $d$ by contractivity. Sorting gives the upper bound. To attain it use the same selected sites in each branch. Route each to the same orthogonal auxiliary label in both branches, correcting the phase of the second by $-\arg z_i$ when needed. Leave all other sites untransferred. For a row isometry $A$ a unitary completion on occupied locations plus output slots is

$$
\begin{pmatrix}
I-A^\dagger A&A^\dagger\\
A&0
\end{pmatrix}.
$$

It is readily checked by squaring. This is an abstract interaction, not a passive optical circuit. For uniform sites and $d\le M$ one gets $T=d/M$ and $F=(d+\sum_{\rm chosen}|z_i|)/(2M)$. With no tone information $d=M$ recovers the state for every input. Exact location knowledge need not harm this logical qubit. With a perfect tone mark, the off-diagonal term vanishes for **every** decoder. The original equal collector at $d=1$ also gets $1/M$ when $z_i=1$, although it uses a coherent sum rather than selecting one site.

This is the finite example of a correctable location label stored in another subsystem. It uses the textbook correctability idea and a simple rank constraint. The eight-site pair recovery in [34V](marks.md) used two excitations and a fixed decoder. The numerical rates should not be compared as if the inputs were identical.

## 3. More general markers and a failed shortcut

For arbitrary $X_0,X_1$, let $s_d(B)$ denote the sum of the largest $d$ singular values. Trace bounds on (1) give

$$
4F\le s_d(X_0X_0^\dagger)+s_d(X_1X_1^\dagger)+2s_d(X_0X_1^\dagger).
$$

Indeed $A_k^\dagger A_k$ is a positive contraction of rank at most $d$ and $A_1^\dagger A_0$ is a contraction of that rank. A singular value decomposition of the cross term suffices for the third bound. At $d\ge M$ the diagonal terms are one and the polar alignment of the cross matrix attains the bound. This is the familiar trace norm in [two-path recovery](../LoopPhase/patch-proof.md). For smaller $d$ the three singular subspaces can disagree. The sum is generally only an upper bound.

For a site-only report with two different spatial profiles, at $d=M$ the result becomes

$$
F_{\max}=\frac{1+\sum_i\sqrt{p_{0i}p_{1i}}}{2}.
$$

A site occupation measurement can identify the tone when the supports are disjoint. For one uniform distribution and one with .65 at the first site and .05 at each other site, the [optimal match](decode-spatial.csv) is .919221. **Failed numerical choice.** Independently sorting the two branch weights paired different physical sites, failing the full-space assertion. The retained mismatched calculation uses descending site index to break weight ties after rounding to twelve decimal places. It gets .5 with perfect energy transfer. Using a shared site order gives the optimum at full dimension. For intermediate sizes these two constructions are only feasible examples when profiles differ.

For vacuum versus a single occupied tone, an orthogonal blank marker distinguishes vacuum from every location. With the vacuum accepted and $M$ uniform sites marked, $F_{\max}=(1+\min(d/M,1))/4$ by (1) with zero cross term. [Vacuum check](decode-vacuum.csv). A decoder preserving a qubit made of two occupied tones cannot in general preserve arbitrary superpositions of excitation number.

## 4. Resource and numerical accounting

For $d=M$ and uniform perfect site-only marks the pure final state factors into the recovered joint wave and a maximally entangled location register with its purifying external marker. The local auxiliary entropy is $\log_2 M$. Indeed for perfect transfer each contraction must preserve every occupied basis vector in norm. The columns are then orthogonal by positivity of $I-A^\dagger A$. An alternative local isometry cannot make the auxiliary pure without putting the same distinguishability somewhere else. With degenerate memory, no accessible side information and ideal isothermal recycling, resetting to a pure state requires an average free energy increase $k_B T_{\rm bath}\ln M$. This is a thermodynamic limit under those assumptions, not a compulsory energy per detector event. Using correlations with the external record changes the accounting.

The [solver](decode.py) exponentiates the single-excitation exchange, builds explicit unitary decoders, and compares the full wavefunction projection with an independent fractional allocation linear program to $10^{-9}$. [Eight sites](decode-data.csv), [nonuniform weights](decode-bias.csv), and [spatial controls](decode-spatial.csv) are deterministic. [Thirty random pairs](decode-random.csv), seed 340231, use arbitrary real and imaginary amplitudes, four dimensions of auxiliary access and a singular-vector construction. More precisely the dimensions tested are 1, 2, 4 and 8. The full-space upper bound is attained in all cases. These tests are not a probability sample from a laboratory.

[The test](decode-test.csv) uses $\lceil\log(100)/(2(.25-.01)^2)\rceil$ independent attempts per design by one-sided Hoeffding. Other profiles and dimensions are diagnostics only. The reference stays out of the recovery operation, and the final coherent projection is itself a measurement assumption. No dynamics selecting its actual result has been derived.

[Plot](decode_plot.py) · [Replay](README.md#replay)
