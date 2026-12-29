# 37O · From additive silence rates to the joint law

[Picture](joint.md) · [One finite split](joint-finite.md) · [Checks](joint-check.md) · [Literature](joint-protocol.md)

## The observable comparison

Fix an ordinary incident wave and a finite list of output modes. Assign each mode a dimensionless strength $\tau_i\ge0$, with $t=\sum_i\tau_i>0$. An example is the [minimum cost of the mode's time history relative to silence](clock-proof.md), divided by one reference action. In a lossless passive network with one occupied input and known gains $g_i$, $\tau_i=t|g_i|^2$ with $\sum |g_i|^2=1$. This is an input calibration. Action weights are energy divided by **angular** frequency. Mixing unlike frequencies can consume work.

Let $Y=(Y_i)$ be the finite nonnegative reports in units of a candidate action step $c>0$. Energy readouts would give $Y_i=E_i/(\omega_i c)$ above a correctly defined zero. The scale converting distance into silence and the step $c$ are logically separate. Put

$$
B=P(Y=0),\quad B_i=P(Y_i=0),\quad U=2^{-\sum_iY_i},\quad F_j=E[U^j].
$$

Require for every $M=2^m$ that the direct vector law equal the sum law of $M$ independent identically distributed vectors, physically phase-matched copies at $1/M$ power with reset meters. There is no independence hypothesis between ports of one copy. Use

$$
B=e^{-t},\qquad B_i=e^{-\tau_i},\qquad F_2=e^{-t/4}F_1. \tag{1}
$$

**Conclusion.** The $Y_i$ have the joint law of independent Poisson counts of means $\tau_i$. Conversely these laws at all powers have the stated subdivision property and scores. For $t=0$, $B=1$ alone fixes the answer.

## 1. Why the two tests work

Apply the [faint-piece proof of 37N §1](symbol-proof.md#1-faint-pieces-determine-a-positive-jump-law) using the multivariate Laplace transform $\Phi(u)=E e^{-u\cdot Y}$ for $u_i\ge0$. The same tail argument with the sum norm gives tightness of a cell conditioned on activity. Positive roots give limiting transform $1+\log\Phi(u)/t$. Taking $u$ to infinity along the all-ones direction excludes a zero vector. Thus $Y$ has the law of a sum of a Poisson number (mean $t$) of independent nonnegative nonzero vectors $J$. This is a representation of probabilities. It does not identify an actual sequence of events in time.

Let $K$ count the positive components of $J$, and $V=2^{-\sum J_i}$. The port silence probability is $\exp[-tP(J_i>0)]$. The two log scores are $t(E V^j-1)$. Consequently

$$
H=\log B-\sum_i\log B_i=t E(K-1)\ge0,\qquad
D=\log(F_2/F_1)+t/4=t E(V-1/2)^2\ge0. \tag{2}
$$

$H$ measures excess recipients per launch. For two ports it is the mean number of increments shared between the two. $D$ measures the spread around a **specified** step, including any offset. By (1) both vanish. Each jump then has one recipient and total one. The probability it goes to $i$ is $-\log B_i/t=\tau_i/t$. The joint Laplace transform is

$$
\exp\left(\sum_i\tau_i(e^{-u_i}-1)\right).
$$

This proves independence by factorization and also proves the converse by addition of strengths. Disjoint shock types and thinning are classical results cited in the [screen](joint-protocol.md). The action test is the scalar version of [37M](harmonics-proof.md) with a different premise. The [finite proof](joint-finite.md) gives a second derivation of the exact conclusion by taking a limit of explicit couplings.

A simple prediction follows. Write $N=\sum_iY_i$ after (1). Then $P(N=0)=e^{-t}$, $P(N=1)=te^{-t}$, $P(N\ge2)=1-(1+t)e^{-t}$ and $P(Y_i=1\mid N=1)=\tau_i/t$. Conditional on $N=n$ the port counts are multinomial by division of probabilities. The one-event share comes from the prescribed individual blank law. There is no determination of the gains from silence-free geometry alone. The one-event probability never exceeds $1/e$.

## 2. How many waveforms?

The proof so far applies to **one input**. Even testing every positive strength at a fixed profile does not imply a general meter law. Here is an optional extension and its precise cost.

Assume joint subdivision and calibrated blank identities for every waveform in a fixed finite list of modes. Then $H=0$ makes the port reports independent at each fixed waveform. Assume in addition that the marginal law at port $i$ depends only on its own complex amplitude $z_i$. Independence at fixed input does not imply this locality of response.

Choose a profile with all $p_i>0$, $\sum p_i=1$. For distinct integral harmonics $k_i>0$ use

$$
z_i(t,\theta)=\sqrt{tp_i}\,e^{ik_i\theta}.
$$

One choice is $p_i$ proportional to $k_i(1-b^2)^2 b^{2(k_i-1)}$ from the [retimed disk boundary](harmonics-proof.md#how-the-time-boundary-supplies-a-family-of-test-pulses), renormalized over the measured modes. No property specific to this profile is needed.

Test the last equality in (1) at all time origins and throughout **a factor of two in power**, $1\le t<2$. The total spread vanishes, so each local marginal is the ideal count law there. For any nonzero local input with $x=|z_i|^2$ choose integer $m$ with $x=2^m t p_i$ and choose $\theta$ to match its phase. Locality and the subdivision law extend the Laplace transform to that strength by powers for $m>0$ and unique positive roots for $m<0$. Thus every marginal is fixed and so is every joint law under the blank identities. Arbitrary initial phase offsets simply shift the choices of $\theta$. A mode omitted from the profile remains untested. Two harmonics with the same frequency can also be handled this way if the meters truly have local response.

For continuous $F_j$ the single pooled expectation of $U^2-e^{-t/4}U$ suffices over any full-support distribution on this scan. Each conditional expectation is nonnegative by (2). Without continuity, zero average gives the result almost everywhere on the sampled set. Scanning is unnecessary if each port's normalized negative log Laplace transform has a limit as strength tends to zero at each phase. Its invariance along powers of two then makes it constant along each ray. One strength and all origins suffice in this case. These are exact statements about populations.

## 3. What breaks the inference?

* **Only a total and the means.** Positive jumps $(1,0),(0,1),(.5,.5)$ with probabilities .6, .2, .2 have ideal means and total at 70/30. $D=0$ while $H=.2t$. All strengths respect subdivision. The individual blanks reveal the shared payments.
* **Only the blanks.** Double every payment on port two. Now $H=0$ but $D=\tau_2/16$. Scaling every reported payment continuously preserves every zero indicator. Measuring $D$ requires an independent action calibration.
* **No joint subdivision.** Generate the ideal pair, and whenever both components are positive integers transfer half a unit from one to the other with a fair coin for direction. Both blanks, both means and the entire total survive. The pair $(1,1)$ ceases to occur. Two independent half-strength copies can give $(1,0)$ and $(0,1)$ with positive probability, violating the premise.
* **No local response.** Pay twice on the second port whenever the first port's power fraction differs from .7. Splitting leaves that fraction unchanged. The whole 70/30 scan passes and the 50/50 comparison fails. A continuous deviation proportional to the squared difference works too. Cross-talk is an apparatus hypothesis to test.
* **One strength or a sparse set of phases.** On the sixth harmonic let a unit jump double with probability $\sin^2(\pi\log_2(x/p_6))$ at local strength $x>0$. This preserves subdivision and passes at $t=1$ for every origin. It fails between powers of two. Alternatively double with probability $\sin^2(\arg z_6)$. Six equally spaced origins miss that defect entirely. This is permitted here because we dropped the optical representation used by 37M.

The distance supplies a natural way for silence rates to add. A device whose probability of silence follows another function need not obey (1). The same joint statistics follow immediately in standard coherent optics by transforming the amplitudes and counting in the output modes. A classical marked Poisson model works as well. The result cannot be extrapolated to a nonclassical single-excitation preparation.
