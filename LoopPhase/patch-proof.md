# 29R · A common reversal on a cycle

[Physical picture and experiment](patch.md) · [Prior art](patch-protocol.md) · [Simulation](patch.py)

## 1. Access determines the optimization

Take orthogonal arrival modes $|j\rangle$, with the isometric recording

$$
|j\rangle\longmapsto |j\rangle|m_j\rangle_{EA}.
$$

E stays inaccessible throughout the test, A and the time mode are available for a single deterministic recovery. All other uncontrolled modes are included in E. The known pure markers have amplitude matrices $M_j$ with rows E, columns A, unit squared Frobenius norm and lost marginals $\rho_j=M_jM_j^\dagger$. No other side channel carries the input or the analyzer setting.

For a graph with nonnegative edge weights summing to one, test a balanced superposition on edge $(i,j)$ with uniform phase in $\{0,\pi/2,\pi,3\pi/2\}$. After recovery project onto that superposition and its opposite with scores $+1,-1$, assigning zero in expectation on all other outcomes. The mean is the contrast. Only the analyzer knows the chosen edge and phase. Loss and misrouting may depend on the state.

**Claim.** The optimal mean contrast is

$$
C_*=\max_{B_i B_i^\dagger=\rho_i}
\sum_{i<j}w_{ij}\operatorname{Re}\operatorname{Tr}(B_i^\dagger B_j).
$$

The matrices have a common arbitrarily large auxiliary space of columns. Equivalently optimize a positive block matrix with diagonal blocks $\rho_i$ and objective the weighted real traces of its off-diagonal blocks. Factorization of that matrix gives the $B_i$ as block rows, so $n\dim E$ columns suffice for the states. The complete graph gives exactly [Nuradha et al., Proposition 5.10](patch-protocol.md).

To prove the operational claim, dilate the recovery to an isometry. On time input i, keep only its component returning i, a contraction $K_i$ from A to residual modes. In the four-phase average, terms from a single input carry one power of the phase and the reversed routing carries its square. All average to zero. As in [29N](witness-proof.md), only the overlap of the two correctly routed components remains. Enlarge each $K_i$ to an isometry by appending $\sqrt{I-K_i^\dagger K_i}$ into a fresh, **different** orthogonal space for each i. This leaves every distinct-pair inner product unchanged. The new vectors are purifications of $\rho_i$. Conversely any such purifications arise by isometries on A, with padding as necessary, by matching Schmidt vectors. Condition these isometries coherently on the input time, leave time intact and discard the auxiliary output. This achieves all the chosen overlaps with one channel. It also shows why the input time must be available coherently.

For a single disclosed pair the optimum is the root fidelity
$F_{ij}=\|M_i^\dagger M_j\|_1$ by polar decomposition. Here and below $\|\cdot\|_1$ means the trace norm. This is the [two-state erasure result](patch-protocol.md). Simultaneous optimization for a tree attains all edge optima by choosing a root purification and successively aligning each child. On a loop this reasoning leaves the closing edge uncontrolled. Commuting $\rho_i$ admit common nonnegative square roots in one basis and always reach all pair optima. This includes the accessible-flag case of [27X](../WaveHistory/edges-proof.md).

## 2. One loop of pure marks

If $\rho_i$ are pure, choose representatives $|e_i\rangle$. Any corresponding purification has the form $|e_i\rangle|v_i\rangle$. On a single cycle with all adjacent overlaps nonzero write $\langle e_i|e_{i+1}\rangle=f_i e^{i\gamma_i}$, $\Phi=\arg\prod_i\langle e_i|e_{i+1}\rangle$ in $[-\pi,\pi]$. The optimal common score is

$$
\max_{\theta_i\ge0,\ \sum\theta_i=|\Phi|}\ \sum_i w_i f_i\cos\theta_i .
$$

Indeed, setting $y_j=e^{i\sum_{i<j}\gamma_i}v_j$ on the unrolled chain makes the objective the weighted real inner products of successive unit vectors. The final vector equals $e^{i\Phi}y_0$. In the real sphere metric, the sum of the successive angles is at least $|\Phi|$. Decreasing the angles to obtain equality can only improve the score. Walking along the phase arc from $y_0$ to $e^{i\Phi}y_0$ realizes any allocation of that total angle. If a link vanishes the remaining chain can be aligned exactly. With equal edge products $w_i f_i$ one can use equal angles, since averaging two nonnegative angles of sum at most $\pi$ never decreases the sum of cosines. Thus for uniform weights and $f_i=f$ the answer is $f\cos(\Phi/n)$. This agrees with the [twisted cycle spectrum, Eq. (29)](patch-protocol.md).

The invariant is a phase in the space of marks. Rephasing each representative changes individual links while preserving the loop product. Opening the cycle or losing a link removes this obstruction. No singular physical time or spacetime shortcut follows.

## 3. Two phase sectors with an arbitrary mixed lost state

On a uniform cycle of $n\ge3$ times fix orthogonal projections $P+Q=I$ on E. Set $\omega=e^{2\pi i/n}$, $U=P+\omega Q$, $Z=P-Q$, $a=\cos(\pi/n)$, $b=\sin(\pi/n)$. Take $M_j=U^j M$ and define

$$
X=M^\dagger P M,\quad Y=M^\dagger Q M,\quad
D=\|X-Y\|_1,\qquad F=\|X+\omega Y\|_1.
$$

The positive X and Y have traces summing to one. They represent the two subnormalized conditional states on the accessible patch up to transpose. F is the common tagged-pair optimum. The raw uncorrected signal depends only on the two traces.

**Optimal common contrast.**
$$
\boxed{C_*=a^2+b^2D.}
$$

Here is a direct proof allowing arbitrary recovery dilations. All purifications can be written as $B_j=U^j M V_j$ with $V_jV_j^\dagger=I_A$ after padding. Put $\widehat V_m=n^{-1}\sum_j\omega^{-mj}V_j$ and $L_m=\widehat V_m\widehat V_m^\dagger$. Then $L_m\ge0$ and $\sum_m L_m=I_A$ by Parseval. The mean overlap is

$$
\sum_{m=0}^{n-1}\left[
\cos(2\pi m/n)\operatorname{Tr}X L_m+
\cos(2\pi(m+1)/n)\operatorname{Tr}Y L_m\right].
$$

Terms other than $m=0$ for X and $m=-1$ for Y have cosine at most $c=\cos(2\pi/n)$. Thus the objective is bounded by $c+(1-c)(\operatorname{Tr}X L_0+\operatorname{Tr}Y L_{-1})$. The parenthesis is a binary discrimination success, bounded by $(1+D)/2$ since $L_{-1}\le I-L_0$ and the positive spectral projection of $X-Y$ maximizes $\operatorname{Tr}(X-Y)L_0$. This is the ordinary Helstrom calculation, closely related to [Spehner and Orszag, Eqs. (8)–(9)](patch-protocol.md).

For equality take the nonnegative spectral projection H of $X-Y$ and set $V_j=H+\omega^{-j}(I-H)$. The accessible unitary acts by transpose on columns in this convention. Only the two correct Fourier indices occur and even the wrong guesses incur exactly c. Thus the bound holds with equality at every edge. No postselection or pair information is needed. The score is dimensionless and unchanged under reversal of the phase step, common basis changes and relabeling sectors. Perfect sector discrimination gives one. For identical equal-weight sector states the score is $a^2$, less than the pair score a.

## 4. What does every pair optimum together determine?

Even if all tagged edges give the same known F and the orbit above is exact, the **sharp interval**, allowing sufficient patch dimension, is

$$
\boxed{(1+a)F-a\ \le C_* \le\
a^2+b\sqrt{F^2-a^2},\qquad a\le F\le1.}
$$

To prove this put $A=X+Y$, $B=X-Y$. Apart from a global phase, $F=\|aA-i bB\|_1$. Test the trace norm against the unitary $\cos t\,I+i\sin t\,\operatorname{sign} B$ with either sign on its kernel. Maximizing the real part in t gives $F\ge\sqrt{a^2+b^2D^2}$. For the converse take a maximizing unitary and diagonalize it. In that basis let $u_j=A_{jj}$, $v_j=B_{jj}$, so $|v_j|\le u_j$. Then

$$
F\le\sum_j\sqrt{a^2u_j^2+b^2 v_j^2}
\le\sum_j(a u_j+(1-a)|v_j|)\le a+(1-a)D .
$$

The middle inequality is the chord bound for the convex function $\sqrt{a^2+b^2 x^2}$ on $0\le x\le1$. The last uses trace-norm contraction under taking the diagonal, or directly maximizing against diagonal signs. Substitute both bounds on D into §3.

**Attainment, with matching raw signal.** Use two blocks of dimension two on each patch, $Z=\operatorname{diag}(1,-1,1,-1)$. Let $|+\rangle=(1,1)^T/\sqrt2$ and W be the real two-dimensional Hadamard matrix normalized to be orthogonal. Define
$$
t=(F-a)/(1-a),\quad p=(1+\sqrt{1-F^2}/b)/2,
$$
$$
M_{\rm A}=\sqrt{1-t}|+\rangle\langle+|\ \oplus\sqrt{t/2}\,I_2,
\qquad M_{\rm B}=W\operatorname{diag}(\sqrt p,\sqrt{1-p})W^T\ \oplus 0_2 .
$$

For A the first block contributes zero D and $(1-t)a$ to F, the second contributes t to both. For B, $D=2\sqrt{p(1-p)}$ and $F^2=1-b^2(2p-1)^2$ from the squared Hilbert–Schmidt norm plus twice the absolute determinant of its two-dimensional matrix. The two sector traces are $1/2$ each for both devices. Their entire untreated signal channels therefore agree, with Gram entries $(1+\omega^{j-i})/2$. The **full** signal and accessible patch need not agree. Direct sums weighted by square roots of mixing probabilities interpolate both endpoints at fixed F and raw channel. This may require larger patches. No claim is made about every dimension or a general orbit with more than two eigenvalues.

At $n=3$, $F=5/8$, D is $1/4$ or $\sqrt3/4$. The two optima are $7/16$ and $(4+3\sqrt3)/16$. Uncontrolled relative phases and the inaccessible environment matter. A blind comparison of a raw fringe with the tagged-pair limit could misidentify the cause of a deficit.

## 5. What a time label would change

Let $\Delta$ be complete projection in the arrival basis with the answer unavailable to recovery. A branch that creates a perfect permanent copy of the time outside the accessible system has this same effect after tracing it out. Mixing this branch independently with probability r multiplies every edge score by $1-r$. This statement requires the specified projection or an equivalent untouched copy and a fixed ordinary recording channel on the remaining trials. A mere noisy report is a different hypothesis. If the copy is coherent and later returned, it no longer counts as untouched.

Moreover $\Delta(\sigma)=n^{-1}\sum_{m=0}^{n-1}D^m\sigma D^{-m}$ with $D|j\rangle=\omega^j|j\rangle$. The equality holds on systems entangled with any reference, by applying the geometric sum to each off-diagonal block. Unknown independent phase kicks and a full unrecoverable measurement are consequently indistinguishable by any subsequent experiment on these same accessible outputs. This does not extend to returning the missing environment, correlated future kicks or reading the putative record itself. An extra variable with no effect on preparation, transition, future controls or readouts is unidentifiable by construction.

The measured probability in [the test](patch.md) is $1/2+.90(1-2\cdot.02)C/2$ from fair completion and the calibrated symmetric decision error on registered trials. The largest null probability is at $r=.25$. Its positive bias and the target's negative bias each cost .003. [Exact tails](patch-cost.csv) specify the one rejection rule. [Controls](patch-trials.csv) include $r=1-C_{\rm A}/C_{\rm B}$, which matches the lower-device **optimized score** only. The quarter-phase and quarter-record channels match for every accessible input, a stronger statement.

## 6. Checks, errors and reproduction

[Direct propagation](patch.py) uses normalized amplitude matrices, alternately computing raw, single-edge polar, common, and fully accessible returns. With both registers the known preparation conditioned on each time has an inverse, so all outputs can be mapped to one common marker. The full-access control uses that final common state. [Random checks](patch-random.csv) include 240 cases of rank, basis and phase changes. An initial endpoint calculation rounded p slightly above one for a balanced pure marker, producing a failed square root. The code now sets the algebraic endpoint exactly, and avoids amplifying roundoff when $F=a,D=0$. Interior cases are calculated directly. Primary comparisons have $10^{-9}$ tolerance. The rank-one upper endpoint permits $10^{-8}$ for the extra square root.

[The separate optimization](patch_sdp.py) first uses a positive Gram matrix of the accessible isometries with identity diagonal blocks. In addition, for both three-time examples and three irregular weighted graphs, it builds the Choi matrix of an arbitrary channel from time and A back to time. Its only constraints are positivity and trace preservation. The cost matrix is built from each phase-cycled input density and analyzer observable before any simplification. Missing outputs can be routed to the maximally mixed time state for the same zero score. [Across 18 cases](patch-optima.tsv), the largest difference between applicable methods was $2.25\times10^{-9}$ or less. NA entries indicate comparisons not attempted. SCS used tolerance $2\times10^{-9}$ and a limit of 100,000 iterations. The check threshold is $10^{-6}$. The exact claim relies on the proof. This optional TSV is regenerated by adding <code>--save</code> to the optional command and is outside the byte comparison of CSV and PNG files.
