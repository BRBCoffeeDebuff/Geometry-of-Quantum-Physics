# 61R · Nine waves rule out one accepting state

[Index](README.md) · [Prior work and test design](nine-waves-protocol.md) · [Program](nine-waves.py) · [Data](nine-waves-data.csv) · [Tests](nine-waves-tests.csv) · [Probes](nine-waves-probes.csv) · [Replay](README.md#replay)

Prepare a single excitation in a pair of time slots. Use three pairs, and three relative phases for each pair. In every case count the same event, for example a click with vacuum in the monitored outgoing beam. **Nine probabilities near one in eight can exclude a single final state behind that event**, even if the receiver starts in a mixture. We can drop the assumption that a dimmer delayed pulse never wins.

The number nine has a precise meaning. For any fixed list of eight preparations in a four-mode space, one can build a device with just one physical accepting state that gives exactly one in eight on all eight. This holds even for mixed probes. The proof counts independent binary probabilities in a specified experiment. A different instrument that also reads a reference, or a device with known initial purity, is a different problem.

![Three phase choices for each pair reveal the coherent imitation. When one probe is dropped a smaller device can fit the remaining eight rates.](nine-waves.png)

## Assumptions and scope

Use [61Q](mixed-ready.md#model-and-bound). The preparation entering the receiver is a normalized state on four modes, independent of the receiver's ready state. The latter can be any mixture. A common closed isometry acts on them. Count the full dimension of the accepting output sector, including every interacting environment and any retained optical degrees of freedom. Each probe yields one probability $\operatorname{Tr}(\rho E)$ for the same acceptance effect $0\preceq E\preceq I$. One accepting direction is possible precisely when

$$
\operatorname{Tr}\sqrt E\le1 .
$$

This criterion uses the freedom to choose the mixed ready state and unrestricted isometry, including extra blank failure coordinates. A nonzero effect in the criterion can have rank greater than one.

Only a specific table must be separated. The four-mode target $E=I_4/8$ is realizable with two accepting directions. The experiment need not reconstruct all effects, certify this target everywhere or determine all possible sector dimensions. Single-photon quantum theory is both the model and the comparator. With classical waves the same calculations describe a linear intensity response, and require a separate detection law for a binary record.

## Why eight always fail at this table

Fix $m\le8$ normalized inputs $\rho_j$. Start with $E=I_4/8$ of trace $1/2$. Keep the affine equations $\operatorname{Tr}(\rho_j E)=1/8$, positivity and a nonincreasing trace. We can reach rank at most two.

Indeed, on a support of dimension $r\ge3$, Hermitian perturbations have $r^2>m$ real coordinates. Some nonzero $H$ on this support gives $\operatorname{Tr}(\rho_jH)=0$ for every $j$. Choose its sign so $\operatorname{Tr}H\le0$. It has a negative eigenvalue. Increase $t$ in $E+tH$ from zero until the first eigenvalue on that support reaches zero. This happens at finite positive $t$ because the starting restriction is positive definite. All constraints remain and the rank decreases. Repeat. Positivity and trace at most $1/2$ already guarantee the effect is below the identity.

For the resulting effect $E'$,

$$
\operatorname{Tr}\sqrt{E'}\le\sqrt{\operatorname{rank}(E')\operatorname{Tr}E'}\le1 .
$$

The [61Q converse](mixed-ready.md) explicitly constructs the smaller receiver. This is an application of [known complex semidefinite rank reduction](nine-waves-protocol.md). It does not require the probe matrices to be independent. Matching every rate exactly also matches independent repetitions of those settings, however many are taken. We make no lower-bound claim for collective probes, ancillary measurements or randomized protocols with a larger support of possible settings.

## The nine waves

Use the first three modes. Write $\omega=e^{2\pi i/3}$. Take the three vectors

$$
(0,1,-\omega^j)/\sqrt2,\qquad j=0,1,2,
$$

and their two cyclic coordinate shifts, appending a zero fourth component. The phases advance by one third of a turn relative to the starting minus sign. These are the [Hesse SIC](nine-waves-protocol.md), a known family of nine equally inclined complex rays. On the three-dimensional space their projectors $Q_i$ add to $3I_3$. Two different rays have squared overlap $1/4$. For a common missing coordinate this follows from $|1+\omega|=1$. Otherwise they overlap on one coordinate only.

Let $B$ be the compression of $E$ to those three modes, and $q_i=\operatorname{Tr}(Q_iB)$. The nine projectors span all Hermitian matrices there because their Gram matrix is $(3I_9+\mathbf{1}\mathbf{1}^{\mathsf T})/4$, which is invertible. At $q_i=1/8$ all nine equations force $B=I_3/8$. Then

$$
\operatorname{Tr}\sqrt E\ge\operatorname{Tr}\sqrt B=3/\sqrt8>1.
$$

For the inequality, the eigenvalues of a compression in descending order are bounded above by the corresponding eigenvalues of the full matrix by the variational principle. Thus one accepting state is impossible. Nine suffices, and the preceding argument proves minimality for the specified table. Full arbitrary four-mode effect tomography needs 16 independent real probabilities. The saving comes from giving up the fourth mode and using a one-sided conclusion.

**Omit any probe.** If $j$ is missing, $E'=Q_j/2$ extended by zero gives $1/8$ on all the others and $1/2$ on the omitted input. Its trace square root is $1/\sqrt2$. The figure uses the independent rank-reduction algorithm, which sometimes finds zero on the omitted input instead.

## A sharp common margin

The test survives even if **each true rate lies strictly between $1/9$ and $5/36$**, or equivalently within $1/72$ of $1/8$. To see it, let $m$ be their mean and $v$ their variance with divisor nine. Multiplying by the Gram inverse gives

$$
B=\tfrac43\sum_i q_i Q_i-3mI,\quad
\operatorname{Tr}B=3m,\quad \operatorname{Tr} B^2=3m^2+12v .
$$

Hölder's inequality on the eigenvalues gives $(\operatorname{Tr}B)^3\le(\operatorname{Tr}\sqrt B)^2\operatorname{Tr}B^2$. For example write each eigenvalue as $(\sqrt\lambda)^{2/3}(\lambda^2)^{1/3}$. Put $a=1/9$, $b=5/36$. Averaging $(q_i-a)(b-q_i)\ge0$ gives $v\le(m-a)(b-m)$. Hence

$$
9m^3-m^2-4v\ \ge\ 9m^3-m^2-4(m-a)(b-m)
=9(m-1/9)^2(m+5/9)>0.
$$

Therefore $(\operatorname{Tr}B)^3>\operatorname{Tr}B^2$ and $\operatorname{Tr}\sqrt B>1$. The lower corner $B=I_3/9$ with the fourth mode blank is a one-state device by 61Q. The radius is sharp for this symmetric box on this design. No optimization over possible noisy designs is claimed.

## Attempts to fool it

* The [hidden sign receiver](dark-train.md) uses the vector $(1,1,1,-1)/\sqrt8$ for absorption. It matches the old grouped test. On the nine waves it gives the triple $0,3/16,3/16$ three times.
* Even every real input can be fooled. Take $E'=(I_2\otimes\begin{smallmatrix}1&i\\-i&1\end{smallmatrix})/8$, meaning two identical diagonal blocks and zero between blocks. Both nonzero eigenvalues are $1/4$. The trace square root is one and all real unit inputs give $1/8$. Complex phases reveal the discrepancy. A common rephasing of both mode coordinates and probe descriptions changes none of the predictions.
* An effect with $I_3/8$ on the tested space and zero on the fourth mode gives the same nine answers as $I_4/8$. The measurement therefore says nothing about flatness on the entire space. It does exclude one accepting direction in both cases.

## An experiment with a single decision

Use three orthogonal, phase-calibrated temporal modes and a single excitation distributed coherently between two of them at a time. Choose the pair and phase independently of the receiver and randomize the order of the nine groups. Keep all 200,000 trials per group, 1.8 million total. Mark only the specified joint event as one. Retain missing and invalid trials in the denominator and include possible misclassifications in the error budget. Calibrate mode overlap, relative phase, source impurity, residual light outside the monitored band, efficiency, recovery, accidental coincidences and dark events separately. Require at most 0.002 absolute bias per rate, including any effect of imperfect preparation. An unknown loss can hide whether the field is really empty. In that case state the event using the actual monitor outcome and count the monitor and all its output modes as part of the apparatus.

Predeclare rejection of the one-direction model **only if**

$$
\max_i|\widehat q_i-1/8|+0.008 <1/72.
$$

Sampling allowance 0.006 plus bias 0.002 gives this margin. Under independent trials the probability of any confidence failure is at most $18\exp[-2(200000)(0.006)^2]<1.01\times10^{-5}$. For the ideal flat effect, even with the full adverse bias, the probability of missing the criterion is at most $18\exp[-2(200000)(1/72-0.010)^2]<0.0425$. The bound includes all nine settings. The five simulated devices and three bias choices illustrate one fixed decision. The two earlier protocols are distinct proposed experiments. These calculations require fresh data.

[Program](nine-waves.py) and [simulated comparisons](nine-waves-probes.csv) use seed 614503, 20,000 experiments per case, and biases $0,\pm0.002$. The two flat-on-three examples rejected every time. The three one-state controls never did. These frequencies supply no experimental evidence. [Independent checks](nine-waves-tests.csv) use 80 lists of each length one through eight with pure, mixed and repeated inputs, plus nine omissions. They reconstruct actual accepted amplitudes after rank reduction. Direct linear solves agree with the symmetric inverse. [All 512 box corners](nine-waves-data.csv), extra phase origins and 100 real inputs are included, tolerance $10^{-8}$. The tiny signed residuals near zero in the checks are floating point errors.

**Assessment.** The three pairs and three phases remove a physical ordering premise at the cost of more preparations. The proof is conditional on the quantum model and an accurately defined output. Counting at least two possible microscopic states behind a visible mark gives neither the amount of action transferred nor a mechanism selecting one mark. A claim of a universal action unit would need an independent constraint on what those states can receive.
