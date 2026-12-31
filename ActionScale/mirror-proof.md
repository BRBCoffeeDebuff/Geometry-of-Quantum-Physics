# 33C · A scalar thermal ratio versus a transition identity

[Reading the picture](mirror.md) · [Prior work](mirror-protocol.md) · [Direct checks](mirror-check.csv)

## The distinction between clocks and energy

Use a finite state space, commuting mechanical energy $H$ in joules and angular generator $K$ in inverse seconds, and a joint orthonormal basis. Let $T$ be a nonzero contraction with $[K,T]=\omega T$, $\omega>0$. This $T$ is a transition operator local to this note. A successful upward attempt is the branch $T$, a downward one is $T^\dagger$. Use a common fresh Gibbs state $\rho=e^{-\beta H}/Z$ on either attempt, $0<\beta<\infty$. Assume temperature-independent couplings and reciprocal calibration. With $t_{ji}=\langle j|T|i\rangle$, $g_{ji}=E_j-E_i$, define unconditional probabilities per attempt

$$
A=\operatorname{Tr}(\rho T^\dagger T)=\sum_{ji}\rho_i |t_{ji}|^2,\qquad
B=\operatorname{Tr}(\rho TT^\dagger)=\sum_{ji}\rho_j |t_{ji}|^2.
$$

The single angular gap is common to all active entries. In isolated standard quantum mechanics $H=\hbar K+\mathrm{const}$ implies $[H,T]=\hbar\omega T$. The proposed inference withholds this assumption and uses a separately supplied mechanical step $d>0$. For a driven realization $K$ can be a label generator or an effective rotation in a controlled frame. A probe at one physical frequency in a closed energy-conserving system cannot supply several different bare gaps without some other system exchanging energy. The rate comparison by itself does not rule out such a system.

## Counterexample and classification of the all-temperature data

In the example $K=\operatorname{diag}(0,0,1,1)$, $H=\operatorname{diag}(0,1/2,1,3/2)$ in the chosen units. Take $T$ to map the first pair to the second by any two-dimensional unitary and to vanish on the second. Then $T^\dagger T$ and $TT^\dagger$ are the same two projections independent of the map. At **all** temperatures

$$
A=\frac1{1+e^{-\beta}},\qquad B=\frac{e^{-\beta}}{1+e^{-\beta}} .
$$

For identity pairing $g=1$ always. For the exchange, up to a sign, the distribution of $g$ on upward successes puts masses $1/(1+e^{-\beta/2})$ and $e^{-\beta/2}/(1+e^{-\beta/2})$ at $3/2$ and $1/2$. Its mean is $1+\tfrac12\tanh(\beta/4)$. Raising just the highest energy by .07 changes $B/A$ from .25 to .24229 at $\beta=\log 4$, a broken control.

In general $B=e^{-\beta d}A$ on an open inverse-temperature interval is equivalent to equality of the two finite measures

$$
\sum_{ji}|t_{ji}|^2\delta_{E_j}=\sum_{ji}|t_{ji}|^2\delta_{E_i+d}.
$$

Multiply by $Z$. The two sides now have equal Laplace transforms. Their difference is a finite sum of distinct real exponentials, analytic in $\beta$. Extend to positive $\beta$ and successively isolate the smallest remaining exponent as $\beta\to\infty$. The converse follows by integration. These measures fix weighted endpoint lists up to the shift. Their equality alone does not decide which source and target occur together. If all active initial energies are the same, it does force the unique gap.

## First remedy, one mean at one temperature

On active pairs define probability weights $P_{ji}=\rho_i|t_{ji}|^2/A$ and $Q_{ji}=\rho_j|t_{ji}|^2/B$. At a **single** $\beta$ satisfying the stated ratio,

$$
Q_{ji}=P_{ji} e^{-\beta(g_{ji}-d)},\qquad
D(P\Vert Q)=\beta(\mathbb E_P g-d)\ge0.
$$

The inequality follows also from $\mathbb E_P e^{-\beta(g-d)}=1$ by Jensen. Strict convexity gives equality precisely at $g=d$ on every active link, since all initial Gibbs weights are positive. Thus one extra measured mean at that temperature suffices for exact identifiability. The direction of conditioning matters. The mean is for upward successes with failures reported separately, not a difference of separately averaged upper and lower energies from unknown pairings. At infinite temperature the criterion loses force.

A two-time mechanical energy measurement on the same upward attempt samples $P$ in this model. The initial Gibbs ensemble commutes with $H$, so a nonselective initial energy measurement does not alter the ensemble. Sum over any energy degeneracies. Include the meter backaction in success calibration and account for separate control work. An independent integrated energy balance can measure the same mean only if the measured work is attributable to those successful transfers. This criterion uses no thermal double. Exact equality is a mathematical limit. A finite mean tolerance alone is no proof of zero dispersion.

## Second remedy, one paired null

In the same energy basis prepare $|\Psi_\beta\rangle=\sum_i\sqrt{\rho_i}|i,i\rangle$. Let $L=(T\otimes I)|\Psi_\beta\rangle$, $R=(I\otimes T^{\mathsf T})|\Psi_\beta\rangle$. Complex conjugation convention on the copy matters. The components on $|j,i\rangle$ are $t_{ji}\sqrt{\rho_i}$ and $t_{ji}\sqrt{\rho_j}$, respectively. Their squared norms are $A,B$. A right adjoint instead of a transpose generally gives the wrong phase.

Let $a=e^{-\beta d/2}$. Prepare a path control with amplitudes $(a,-1)/\sqrt{1+a^2}$. On the two paths apply dilations of the respective contractions with an identical success flag and no other distinguishing record on success. Interfere on a balanced mixer. The probability of a success in the nominally dark exit is

$$
p_-=\frac{\|aL-R\|^2}{2(1+a^2)}
=\frac{\sum_{ji}\rho_i|t_{ji}|^2(a-e^{-\beta g_{ji}/2})^2}{2(1+a^2)} .
$$

Replace the minus sign by plus for $p_+$. Failure has probability $1-(a^2 A+B)/(1+a^2)$. All three outputs are counted. Thus even without a separate ratio measurement an exact null forces every active gap to equal $d$. This is the operator relation $\rho^{1/2} T=aT\rho^{1/2}$, equivalently $\rho T\rho^{-1}=e^{-\beta d}T$. Its connection to detailed balance and the thermal double is [prior work](mirror-protocol.md). Squaring was legitimate since all the relevant eigenvalues are real and positive.

When $B=a^2 A$, set $F=\langle L,R\rangle/\sqrt{AB}=\sum\sqrt{P_{ji}Q_{ji}}$. This affinity lies in $[0,1]$, and $p_-=B(1-F)/(1+a^2)$. Equal norm after balancing does not imply identical direction. In the crossed case at $\beta=\log 4$, $a=1/2$, $F=2\sqrt2/3$ and $p_-=.16(1-2\sqrt2/3)=.00915055\ldots$. The straight case has $F=1$. Random phase flips with visibility $v$ and a residual phase $\varphi$ replace $F$ by $v F\cos\varphi$. A 5% loss of visibility gives .008 on a straight map, sufficient for a false rejection.

## Independent checks and statistical limits

The [calculation](mirror.py) forms 16-component complex vectors directly, and independently loops over mechanical transitions. The [five cases at five temperatures](mirror-check.csv) agree better than $10^{-11}$ with no sampling in that comparison. Mixing with a unitary whose off-diagonal magnitudes are $|\sin\theta|$ gives a wrong-link fraction $\sin^2\theta$. The complex case with $\theta=.61$ has .32818 wrong upward transfers and only .003003 dark probability. Its observed count does not reject in the frozen test. Substitution of the adjoint gives .09095 on the same input. The small positive numerical value on the straight case is squared roundoff at order $10^{-33}$. The first figure draft clipped the peak near inverse temperature 2.2. The vertical range now covers it.

Use $n=65536$ independent controls, one threshold of 263 dark successes, seed 3303001 for [synthetic multinomial records](mirror-test.csv). No results are discarded. Under a verified total bias at most .001 on the unconditional dark rate, a valid null has rejection probability at most $\Pr(\operatorname{Bin}(n,.001)\ge263)<2.69\times10^{-75}$. The ideal crossed alternative has miss probability bounded by $\Pr(\operatorname{Bin}(n,.00915055\ldots-.001)\le262)<1.97\times10^{-39}$. These are numerical binomial evaluations. The control rows are stress tests, not additional rejection opportunities. The guarantee for equal strengths of crossed and straight links is poor, with worst-case miss about .966.

This exceptionally low sampling risk excludes errors in verifying the bias bound. Require independent calibration of the joint thermal purification including phases, copied basis, path amplitudes, transposed controlled gates, relative phase, mode overlap, loss, flag leakage, dark counts, frequency and separate energy scale. Unobserved control energy or a which-path trace can invalidate interpretation. Two independent thermal samples do not give the required pure state. The conditional proof concerns the active transitions of this one operator. It neither certifies the entire Hamiltonian nor derives a quantum law for a single detector outcome.
