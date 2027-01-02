# 81V · One splitter can suggest several action steps

[Index](README.md) · [Prior work and test design](recount-protocol.md) · [Program](recount.py) · [Data](recount-data.csv) · [Effects](recount-effects.csv) · [Tomography](recount-fit.csv) · [Phase](recount-scan.csv) · [Trials](recount-trials.csv) · [Replay](README.md#replay)

Send five identical units through a lossless splitter. One meter reports how many arrived on the left. A second meter takes a random sample of two without replacement and multiplies the sample count by 2.5. Both meters report the right mean at every angle. Both report five in total. Both have perfectly dark ports when all the light goes to one side.

**Both attain the angular optimum. They infer different action steps.** The first infers one unit, the second 2.5. A meter can lose sensitivity to the angle and add fluctuations in just the proportion that keeps the cost product unchanged. The underlying splitter and its phase reference can stay exactly the same.

![Balanced input histograms for two calibrated meters and a detector change invisible at zero phase](recount.png)

This counterexample concerns what the meter reports. In the balanced example, the sampled number differs from the actual left input on **93.75%** of trials. If those numbers are real deposits a local energy account has to explain the difference.

## Conventional comparator and scope

Use a fixed number $n\ge1$ in one optical input and vacuum in the other, a passive lossless beam splitter and one common angular frequency. Take $b$ as the independently specified optical action per excitation, $\hbar$ in ordinary quantum optics. All energies below are divided by $\omega$ to give action. We deliberately grant this structure to test what the splitter can imply even in this favorable case.

With $p=\sin^2\theta$, $q=1-p$, let $|k\rangle$ have $k$ excitations on the left and $n-k$ on the right. The pure outgoing state has amplitudes

$$
 v_k=\sqrt{\binom nk p^k q^{n-k}}e^{ik\phi}.
$$

The angle and phase are independent controls. Their squared projective speeds are $n$ and $npq$ by differentiation, subtracting the common phase component. They can be measured without specifying a meter for the final deposits. A fixed measurement with input-independent auxiliaries reports $X=bU,Y=b(n-U)$ with $0\le U\le n$. The scored record consists of this pair alone. Extra flags, settings or an original count retained in the scored record can change the speed. Assume $\mathbb E U=np$ throughout the tested sweep. This already implies perfect poles.

First randomize the relative phase uniformly and independently on each trial, without providing its value to the readout. This removes cross terms. Equivalently use a meter diagonal in $k$. Now the observations have the ordinary classical description

$$
 K\sim\operatorname{Bin}(n,p),\qquad U\mid K=k\sim L_k,
$$

with fixed, otherwise arbitrary conditional distributions. Only this law is needed for the following calculation. For a coherent experiment without a path measurement this is a representation of the statistics after phase averaging.

## The two inequalities point in different directions

The mean calibration implies $\mathbb E[U\mid K=k]=k$. Compare the coefficients in the independent Bernstein basis $\binom nk p^k q^{n-k}$, or divide by $q^n$ and equate powers of $p/q$. Let $C$ be the integral over uniform $p$ of squared speed of the square-root probability vector per unit $\theta$, $D$ the integral of $\mathbb E[(X-pnb)^2]/(pq)$, as in [81T](smallstore.md). Then

$$
 n-C=\int_0^1 \frac{\mathbb E\,\operatorname{Var}(K\mid U)}{pq}\,dp,\qquad
 D/b^2-n=\int_0^1\frac{\mathbb E(U-K)^2}{pq}\,dp.
$$

Indeed the binomial score in $p$ is $(K-np)/(pq)$. The observed score is its conditional expectation at $U$, by differentiating the finite mixture against the sum of the $L_k$ as dominating measure. Multiplying the resulting Fisher information by $pq$ gives the squared speed in our angle convention. Apply total variance, then use conditional unbiasedness for the second identity. All costs are finite since the two poles are noiseless, $U$ is bounded and every interior component has a factor $pq$.

Thus the geometry supplies **$C\le n$** while calibration gives **$D\ge nb^2$**. Requiring $D\le nb^2$ already forces the noiseless count $U=K$ on every component. It is not a consequence of passivity of the splitter. For a fully coherent sweep at fixed phase the first inequality still follows by inserting the measurement effects in the state overlap and using Cauchy–Schwarz. The two exact loss identities use the diagonal description.

## All apparent steps at exact efficiency

With fixed sum $nb$, [44E](../OpticalStates/divider-proof.md) says $CD=(nb)^2$ forces an integer $m\ge1$ with $U=(n/m)J$ and $J\sim\operatorname{Bin}(m,p)$. Here $C=m,D=b^2 n^2/m$ and the inferred step is $nb/m$. In particular $m\le n$. Every such $m$ occurs. In the diagonal description the **unique** kernel is

$$
 \Pr(J=j\mid K=k)=
 \frac{\binom{k}{j}\binom{n-k}{m-j}}{\binom{n}{m}} .
$$

Use zero for impossible binomial coefficients. To see existence, sample $m$ of $n$ independent Bernoulli outcomes without replacement. Their unconditional law is that of $m$ independent outcomes. Equivalently multiply the desired Bernstein polynomial of degree $m$ by $(p+q)^{n-m}$. Uniqueness follows by the same coefficient comparison as for the mean. No distinguishable optical labels need exist. An electronic processor can draw this law from the integer count alone.

If the **entire phase scan** gives these same distributions, the effects on this input sector are uniquely the diagonal ones. For each event expand $v^\dagger E v$ in Fourier modes of $\phi$. At fixed offset $l\ge0$, the coefficient after removing $q^n(p/q)^{l/2}$ is a polynomial in $p/q$ with coefficients proportional to $E_{k,k+l}$. Thus all off-diagonals vanish. Hermiticity handles the other offsets. A scan of $2n+1$ equally spaced phases and $n+1$ distinct interior fractions suffices for this exact polynomial comparison under the trusted sector model. Even if only separate optimality at every phase is postulated, the apparent $m$ is constant. The variance at a balanced input is continuous in phase and restricted to the finite set $n^2/(4m)$.

## A phase reference can expose a blind spot

At $n=5,m=2$ take the three diagonal effects above. Add to entries $(2,3)$ the three numbers $.08i(1,-2,1)$ and to $(3,2)$ their conjugates. On this block the two outer effects have diagonal pairs $(.3,.1)$ and $(.1,.3)$, the middle has $(.6,.6)$. Each determinant remains positive. The perturbations sum to zero even when weighted by $j$, so normalization and the first moment hold at **all** phases. All probabilities on the real meridian are unchanged. At $p=1/2$, however, the probability of $U=2.5$ becomes $.5+.1\sin\phi$. This is a physical positive measurement on the joint modes. It is not an example of independent isolated calorimeters.

Use $\phi=\pi/2$ as the held-out setting, calibrated by an independent interferometer. Under sampling, the half-payment rate is .50, under the modified measurement it is .60. For 4,000 independent launches the two-sided .01 Hoeffding margin is $\sqrt{\log(200)/8000}=.02574$ to rounding. Test the sampling model with fixed amount windows, uncertain and lost events assigned adversely. Account independently for phase, splitter fraction, mode content, incident number purity, recovery, dark signals and readout errors. An excess identifies a failure of the diagonal measurement model or calibration. Ordinary coherent physics permits both models.

## Checks and consequence

An independent matrix exponential implements the splitter. Solving for a response matrix from its output populations at $n+1$ angles recovers the combinatorial answer to $10^{-8}$ or better. Asking for $m=n+1$ fails held-out settings. With the primary sample of two, direct simulation at 200,000 launches gives .49974 half payments, .937125 changed amounts and mean absolute change 1.12548 optical units. Numerical differentiation of the merged report distribution and independent angle quadrature agree with the two loss identities. A hidden fair mixture of the two- and five-sample meters gives $C\simeq3.28252$, $D/b^2=8.75$ and product excess about 3.722 in squared optical units. A common mean does not guarantee optimality.

Run `python3 -B LocalExchange/recount.py` with the [recorded environment](README.md#replay), seed 81022. This is a conditional classification, using standard [binomial optics, symmetric-state sampling and tomography](recount-protocol.md). It separates a phase geometry from the extra assumption of a faithful action meter. The next question concerns the smallest local store or exchange needed to realize the apparent steps as actual pad energies.
