# 40N · Scale covariance versus transfer to a fixed gap

[Picture](charge.md) · [Screen](charge-protocol.md) · [Measurement and simulations](charge-check.md)

## 1. Exact obstruction

Let $G,C$ be strongly commuting nonnegative generators on the entire tested space. $G$ represents light, $C$ everything left unscaled. Write $H=G+C$. For a single $a>1$ let a unitary $V$ satisfy
$$
V^\dagger GV=aG,\qquad V^\dagger CV=C.
$$
Let the receiver interaction $U$ conserve $H$, meaning it commutes with every $e^{isH}$. If $VU=e^{i\phi}UV$ on the whole space for one fixed phase, **$U$ preserves every spectral projection of $C$ and of $G$ separately**.

Indeed $U$ then commutes with both $e^{isH}$ and $V^\dagger e^{isH}V=e^{is(aG+C)}$. Dividing the latter unitary by the former gives $e^{is(a-1)G}$. As $s$ ranges over the reals this supplies the whole $G$ group, and dividing out $G$ gives the $C$ group. The spectral theorem finishes the proof with no unbounded-operator subtraction. The result is an elementary joint conservation argument. Reversing it is false. Preserving each energy separately need not preserve phases under scaling.

If only expectation conservation is given, the same linear comparison gives separate **mean** conservation for all finite-energy inputs on which it applies. It does not give spectral conservation for a general noisy operation. If $C=C_{\rm detector}+C_{\rm source}$, their sum can remain constant while the detector gains. If a pointer has degenerate levels, it can retain a record at fixed $C$. If one transforms the whole experiment including the detector, the required invariance of $C$ can fail. None of these cases contradict the claim.

## 2. Independent launches

Let $L=VU$ be payment first and $R=UV$ scaling first. For a common input state write $\langle C\rangle_U$ for the value immediately after $U$ alone. Track all control work during $V$ separately. For finite first moments,
$$
\langle H\rangle_R-\langle H\rangle_L
=(a-1)(\langle C\rangle_U-\langle C\rangle_{\rm in}).
$$
This follows directly from $H$ conservation and $V^\dagger HV=aH-(a-1)C$. It requires no matching of the transfer probabilities. It is a mean balance, with no per-event conclusion. Rare large energies can change it substantially.

A stronger support statement avoids subtracting unbounded means. Start the detector at $C=0$ and the light in a band $I=[x,x+w]$. Suppose on the tested input $U$ leaves either zero or a charge at least $\Delta>0$. On $R$ every total energy is in $aI$. On $L$ an unpaid event remains in $aI$ and a payment $c$ gives total energy in $aI-(a-1)c$ by joint spectral calculus. Therefore if
$$
aw<(a-1)\Delta,
$$
a cut strictly between $a(x+w)-(a-1)\Delta$ and $ax$ selects precisely all paid $L$ events and no $R$ events. The variation distance between the final joint distributions, hence the output trace distance, is at least the left payment probability $p_L$. Equality of the detector rates alone implies no symmetry of the full histories.

A hard total-energy reading error at most $b$ in each order is harmless at the midpoint if $2b<(a-1)\Delta-aw$. More generally allow probability $\epsilon$ outside the initial band, keeping the ready state sharp. On $R$ the probability of crossing the cut spuriously is at most $\epsilon$. On $L$ the probability of payment *and* missing the cut is at most $\epsilon$, since on pulling back through $V$ that joint event requires a total energy outside $I$, and $U$ conserves total energy. Thus the difference of low probabilities is at least $p_L-2\epsilon$ before other errors. No assumption of an incoherent mixture of in-band and out-of-band waves is needed. This bound uses the sharp detector sectors and total-energy readout. A general uncalibrated instrument need not satisfy it.

## 3. Optional coherent comparison

For a path superposition define $\mathcal V=|\operatorname{Tr}\rho L^\dagger R|$. For a joint measurement with outcome laws $l_j,r_j$, inserting the measurement effects into the inner product of purifications and using Cauchy–Schwarz gives the known overlap bound
$$
\mathcal V\le\sum_j\sqrt{l_j r_j}.
$$
The integral with respect to a common dominating measure is equivalent. In the separated case jointly measure payment and total energy. No paid event has common support, giving
$$
\mathcal V\le\sqrt{(1-p_L)(1-p_R)} .
$$
For a pure input the smallest squared distance between the arms after a constant phase correction is $2(1-\mathcal V)$. At matched rates $p$ it is at least $2p$. Thus even approximate symmetry in amplitude has a price. In particular $\inf_\phi\|VU-e^{i\phi}UV\|\ge\sqrt{2p}$ if there is one such input. A global operator norm may be larger. The next example attains the state-specific bound.

## 4. An ordinary conserving receiver

Take label $j=0,1$ with $C=j\Delta$ and a continuous light energy $y\ge0$ in measure $dy$. At each total energy $E\ge\Delta$ rotate the two labels $(E,0)$ and $(E-\Delta,1)$ by angle $\arcsin\sqrt p$. Below threshold do nothing. This is a unitary direct integral, including the reverse transition. $V$ takes a light amplitude $f$ to $a^{-1/2}f(y/a)$ without acting on the label. Start at label zero with support above threshold. The two unpaid amplitudes agree. Paid outputs are
$$
L_1(y)=\sqrt{p/a}\, f(y/a+\Delta),\qquad
R_1(y)=\sqrt{p/a}\, f((y+\Delta)/a).
$$
The paid light centers are separated by $(a-1)\Delta$. The source argument difference is $d=(a-1)\Delta/a$. Consequently the fringe is the sum of $1-p$ and $p$ times the autocorrelation of the incident wave at shift $d$, up to the convention for complex conjugation.

A flat wave of constant phase and width $w$ gives $\mathcal V=1-p+p(1-d/w)_+$. At $w=d$ the two paid waves touch at one point of zero Lebesgue measure. With arbitrary normalized shapes in the same interval the [known supported autocorrelation extremum](../Retention/gate-protocol.md) gives
$$
\max \mathcal V=1-p+p\cos\!\left(\frac{\pi}{1+\lceil w/d\rceil}\right).
$$
To see it, group points by their remainder modulo $d$. Each sequence has length at most $\lceil w/d\rceil$ almost everywhere. After a common phase ramp the real shift form is the tridiagonal matrix with adjacent entries $1/2$. Its largest eigenvector has sine weights and the displayed cosine eigenvalue. Put the wave on the positive-measure set of longest sequences with those weights. This gives equality. The sharp shape claim assumes a frequency-independent rotation and both inputs above threshold. Equal **averaged** rates do not imply this assumption.

The formulas return unit visibility for no interaction and for $a=1$ by direct substitution before dividing by $d$. At fixed $a>1$ and certain exchange, sufficiently narrow packets give zero visibility. At fixed nonzero bandwidth and $a\to1$ the flat-packet visibility tends to one. Bandwidth and scale mismatch cannot be interchanged silently.

## 5. Physical scope

The result applies in mechanical energy units if conservation and the scale law refer to independently calibrated energies. Applied to free angular frequencies it is a statement about their generator. Converting the latter to energy requires a calibration. Only in an explicitly assumed mode law $E=\omega I$ can a payment be called action $I$ after dividing by its corresponding angular frequency. Scaling that mode and its energy together can keep the ratio unchanged. A fixed internal gap, a color-dependent debit and a reservoir-fed record are distinct hypotheses. The calculation supplies no reason for a particular action value or for irreversible detection.
