# 88X · A smooth test of sharing with one reference wave

[Index](README.md) · [Prior work and test design](smoothsplit-protocol.md) · [Program](smoothsplit.py) · [Data](smoothsplit-data.csv) · [Focusing limits](smoothsplit-sizes.csv) · [Controls](smoothsplit-trials.csv) · [Replay](README.md#replay)

**Give a meter diminishing credit as its reading rises.** In units of a chosen amount $L$, give a full unit a score of $1-e^{-1}=0.6321$. Give a half unit $1-e^{-1/2}=0.3935$. Two halves now score 0.1548 more than one whole. A blank scores zero. This lets us look for sharing without asking whether a pointer moved by an infinitesimal amount.

The geometric question is whether turning a three-port analyzer can increase the average sum of these scores. Two kinds of phase controls suffice to compare the entire analyzer with an aligned one. We only need the average sum, even if the distribution of individual meter responses depends on the whole instrument.

![A limit on focusing with a single uniform phase and the smooth score for a split](smoothsplit.png)

The left panel starts with equal waves. Set their individual phases, change the phase of their uniform component once, then adjust the phases at the outputs. This small version of phase-only holography can focus all the power on any one path up to four paths. At five, 3.2% must remain outside. The right panel shows why a smooth score responds to the size of the smaller deposit. Neither plot uses a quantum of action.

## The measurement

Let $Q_i\ge0$ be three simultaneous, additive, finite analog deposits, $S=\sum_i Q_i$, and $L>0$ a fixed calibrated amount with the same units. Use
$$
 f(q)=1-e^{-q/L},\quad M=\mathbb E\sum_i f(Q_i),\quad A=\mathbb E f(S),
 \quad W=\sum_i f(Q_i)-f(S).
$$
No bound on the mean action is needed. Since $f(x)+f(y)-f(x+y)=f(x)f(y)$, grouping any two ports gives
$$
 W=f(Q_0)f(Q_1)+f(Q_0+Q_1)f(Q_2).
$$
Thus $0\le W\le2$. It vanishes precisely when at most one amount is positive. This is a special case of the known convex expectation criterion in the [screen](smoothsplit-protocol.md). Taking the two largest readings first gives the sharp bound
$$
 \Pr(\text{two or more readings at least }r)\ \le\
 \min\{1,(M-A)/(1-e^{-r/L})^2\},\qquad r>0 .
$$
Mixing $(r,r,0)$ with a blank attains the linear part. This direct diagnostic needs no remote experiment. The next question is what forces $M-A$ to stay zero.

## From phase tests to a prediction

Use an independently selected local analyzer with transfer matrix $U$ and two remote choices $I,F$ as in [88T](threerays.md). Include all trials. The equality of the complete local record across these choices remains a physical requirement. Only the following average comparisons enter the proof.

1. At alignment, the path choice has $\mathbb E W\le b$, for example zero when every wrong port is dark and each tag has just one permitted port.
2. At any intermediate $U$, the sum $M_I$ changes by at most $\delta$ under $U\mapsto UD$, for any diagonal unitary $D$. In the Fourier choice $M_F$ changes by at most $\epsilon$ under $U\mapsto UP_z$ with $P_z=I+(z-1)hh^\dagger$, $h=(1,1,1)^T/\sqrt3$, $|z|=1$. This changes only the phase of **one** Fourier mode. Take the discrepancy between $M_I$ and $M_F$ at fixed $U$ to be at most $\sigma$. Include implementation errors in the comparisons. Each step must concern the same instrument as the next step's starting point.
3. For the path choice, the mean score on the total can fall by at most $\tau$ from alignment to the chosen setting. A fixed total law suffices. Mere conservation of the average amount does not in general fix its nonlinear score.

Then at any target in the path choice,
$$
   M_I(U)-A_I(U)\ \le\ b+7\delta+6\epsilon+12\sigma+\tau .
$$
Apply the previous bound at the desired resolution. At exact symmetry, no signalling, stable total score and perfect alignment, splitting is impossible. There is no tagged response function, independent-arm readout or equal tag frequency in this argument. It gives **no destination probabilities**. One may derive the phase hypotheses from a stronger assumption that a preparation in a basis ray is indifferent to phases of that basis. The comparison assumptions themselves must be tested.

**Proof of the finite path.** A bank $D$ costs $\delta$ in $M_I$. A phase $P_z$ costs two remote comparisons plus the Fourier phase comparison, hence $2\sigma+\epsilon$. The construction below uses seven banks and six such phases. Telescope from the identity, then subtract the score for the total. No limit on a dense group or continuity assumption is needed.

## Making a reference wave by phase alone

The following construction works in dimensions $2\le n\le4$, with $h_k=1/\sqrt n$. For any unit target $v$, choose $\theta_k$ so that
$$
  2\sin(\theta_k/2)=\sqrt n\,|v_k|,\quad 0\le\theta_k\le\pi .
$$
This is possible since $\sqrt n\le2$. Let $w_k=e^{i\theta_k}/\sqrt n$. The chords $w_k-h_k$ have precisely the desired lengths. Here is the extra requirement for a passive reference. Both $w$ and $w-h$ have norm one. Thus $c=h^\dagger w$ has real part $1/2$. The number $z=(c-1)/c$ has modulus one, and $P_z w=w-h$. A final diagonal bank fixes the output phases. A zero target component needs no phase convention. Hence a product $V=D_2P_zD_1$ sends $h$ to $v$ exactly.

To put a phase $\lambda$ on $v$ alone use $V P_\lambda V^\dagger$. In an orthonormal eigenbasis of $U$ remove one common eigenphase, then put the relative phases on the other $n-1$ eigenvectors. The common phase is absorbed into a diagonal bank. Adjacent banks combine, giving at most $3(n-1)$ uniform phases and $3(n-1)+1$ banks. Repeated eigenvalues cause no singularity. This is an upper bound. General gate universality and the optics of double-phase encoding are prior work.

**What fails at five.** At fixed $z$ the largest possible modulus in a specified output, starting from $h$, is the absolute row sum of $P_z$ divided by $\sqrt n$. Independent input phases attain this triangle bound. With $t=|z-1|\in[0,2]$ the result is
$$
 \frac{\sqrt{1-(n-1)t^2/n^2}+(n-1)t/n}{\sqrt n}.
$$
Differentiating gives the maximum at $t=\min(\sqrt n,2)$. Thus the best power is one through four modes and $(3-4/n)^2/n$ thereafter. This only limits the stated one-step preparation. Extra phases or a different reference change the problem.

## What the result costs

* Without the total comparison a single amount $1.54617527L$ at alignment and two halves of $L$ elsewhere give the same sum of scores. Use either law independently of the remote choice. This passes every phase comparison of the sum. Replacing $f$ with a linear score is worse, giving $W=0$ for every split.
* Keep the total at $L$, use one port at alignment and split at other settings regardless of the remote choice. This respects no signalling. Some phase comparison must now fail. Conversely a random single-port deposit with any common positive size law, or blanks mixed into it, passes the exact comparisons if the total law is stable. Thus the phase assumptions perform real work and leave the amount unconstrained.
* The short conventional calculation starts with a single excitation at the receiver and passive loss. At most one absorber can gain that excitation, so $W=0$ for ideal energy meters. Ordinary classical waves can split continuously. A deterministic equal split of $L$ across two outputs predicts $W=0.154818\ldots$. The phase and alignment hypotheses on the remote ensembles need separate justification. This construction does not select a theory of matter or explain a permanent record.

## Precision and replay

On a stored analog record measure $W$ directly. For a single predeclared setting and 100,000 independent launches, the one-sided 95% Hoeffding margin is $\sqrt{2\log(20)/100000}=.007741$. Each partial derivative of $W$ is between zero and $1/L$. If each nonnegative reading is within $.0005L$ of the true amount, allow an additional .0015. Reject a specified budget if the sample mean minus both margins exceeds it. At sample mean zero the corresponding conservative upper bound on the probability of two deposits of at least $.5L$ is about 6%. A null leaves very small splits unresolved. Use separate blocked, known-total, two-input and delayed injections to check zero offset, saturation, cross talk and time windows. Count losses and missed gates. A bound that excludes overflow events must add their probability cost.

For a diagnostic of the geometric explanation, compile a held-out analyzer and compare the consecutive settings. The 13 changes require up to 25 differences of $M$ including the remote switches. With $m$ independent launches per cell and bounded sums in $[0,3]$, add $3\sqrt{\log(50/\alpha)/m}$ per difference for simultaneous error $\alpha$ by two-sample Hoeffding. Allocate separate errors for alignment, total and endpoint if combining the tests. Direct endpoint measurement is far more efficient. Without independently justified phase symmetries the chain just redistributes the measurement burden. A discrepancy in an unconditional remote comparison is first a source, isolation or instrument alarm.

Run **python3 -B LocalExchange/smoothsplit.py**. Seed 88307. Complex Schur eigenvectors were used to choose the gates. Independent Fourier propagation of 1,065 analyzers gave frame errors below $4.5\times10^{-15}$ in Frobenius norm, including nearly repeated eigenphases. The independent arithmetic check forms all eight binary patterns with artificial probabilities $f(Q_i)$. Their expected number beyond the first equals $W$ to $10^{-12}$ even on a heavy-tailed sample. These fictitious bits are a calculation check only. The score does not assert any conversion from energy to clicks.

**Decision.** Keep the smooth diagnostic and the explicit optical construction. They remove a sharp zero test and unobservable tag laws from this exclusivity argument. They leave a stable total score, the two phase symmetries and alignment to explain. No minimum physical travel time or holographic model of spacetime follows.
