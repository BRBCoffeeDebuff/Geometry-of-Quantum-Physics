# A single translated pointer on an additive set

[Reader](alltotals.md) · [Prior comparison](alltotals-protocol.md) · [Checks](alltotals-check.md)

Independent positive contributions of action $I$ shift a common pointer by $s=cI$ in dimensionless position units, $c>0$. Include zero and arbitrary finite sums with repetitions in $\Gamma$. Assume no further information about composition. Use one fixed seed of excitation at most $n$ and the [47R single position channel](oneline-proof.md) with blur $\sigma\ge0$. Classical labels independent of the total can be included as there. For a total $q$, the receiver must give the exact label $q$ or be scored wrong. The criterion is worst conditional error, with no prior discount for large inputs.

Write $e(d)$ for the optimal fair binary error at separation $d$ for these $n,\sigma$. [47Q](softmeter-proof.md) computes this by one ground eigenvalue and [47R](oneline-proof.md) allows arbitrary decision regions. In the ideal zero-error regime use the centered box wave.

## 1 · Equally spaced finite labels

For $M\ge2$ consecutive labels at spacing $d$ the sharp minimum average error at uniform prior is

$$
P_M^*=2(1-1/M)e(d).
$$

Map any nonlabel to some valid label, which cannot worsen risk. Across each cut between $j$ and $j+1$, call an output above $j$ right and everything else left. The probability of a right decision at $j$ plus that of a left decision at $j+1$ is at least $2e(d)$. Indeed translate the observation origin to that pair's midpoint. This costs no change of seed. Sum over cuts. For an interior true label, a wrong answer contributes exactly once according to its direction, even if it skips several labels. Endpoints contribute once for errors toward the interior. Thus $M$ times the average error is at least $2(M-1)e(d)$. The symmetric optimizing wave and rounding to nearest, saturating at the ends, attain all these binary bounds at once. This extends the familiar Gaussian pulse amplitude modulation factor to a jointly optimized wave and classifier.

## 2 · All additive totals

The difference group $D=\Gamma-\Gamma$ is an additive subgroup of the real line. Every positive $\delta=b-a\in D$ supplies arbitrarily long equally spaced blocks in $\Gamma$ by taking $(M-1-j)a+jb$ for $j=0,\ldots,M-1$. This observation avoids any assumption that every small multiple is physically available.

* If the infimum of positive differences is $d>0$, it is attained since distinct sufficiently close approximants would have difference below $d$. Division with remainder then gives $D=d\mathbb Z$. Hence every contribution is a multiple of the largest common step $d$. Arbitrarily long blocks at this step imply worst-case error at least $2e(d)$. Rounding on the entire lattice achieves it or better for each input, with impossible outputs reassigned arbitrarily to valid ones. Therefore the minimax error is **exactly** $2e(d)$, including for missing levels. It is strictly below one since even vacuum gives positive mass to the central interval.
* Otherwise choose $\delta\downarrow0$. Even if the decoder is allowed a retained quantum partner and an arbitrary measurement, any two totals at distance $\delta$ have trace distance at most $\delta\sqrt{2n+1}$. Purify the input. The norm change under $e^{-i\delta P}$ is at most $\delta\|P\psi\|$ by spectral calculus. Pure-state trace distance is at most that norm, and discarding systems or measuring cannot increase it. This also holds at a bounded average excitation with classical side data by purification. Hence the fair binary error tends uniformly to $1/2$. The cut argument applies to any measurement and arbitrarily long blocks, forcing worst-case error **one**. The infimum of success can be zero even though every finite input in a countable list has a positive chance under some strategy.

For the necessity direction alone, fixed translated classical noise with any integrable density suffices by translation continuity in $L^1$. No quantum uncertainty relation is needed. The oscillator constraint supplies a uniform rate. The exact position-channel error in the first case need not be optimal with quantum readout. For $n=0$ use vacuum directly.

## 3 · Price, control and scope

* Perfect uniform recording by position is possible exactly for $\sigma=0$, $D=d\mathbb Z$ and $n\ge(\lambda(d)-1)/2$ from [47P](wavecall-proof.md). For positive blur and required error $\epsilon<1$, require $2e(d)\le\epsilon$. This is a consistency test of the specified apparatus.
* An estimate within a fixed tolerance $r>0$ can use the reading itself. With a Gaussian seed of variance $v$, success is $2\Phi(r/\sqrt{v+\sigma^2})-1$ for every total on the real line. Separate component channels, a resource increasing with the input, a bounded number of copies or a prior concentrated on a few small totals also change the problem.
* With centered seed the final mean excitation is $n_{\rm used}+q^2/2$. If $q=cI$ is a spectral label, an ideal coupling $\exp(-ic\hat I\otimes P)$ commutes with $\hat I$. It need not remove any of that action. Control work, saturation, reset and memory must be supplied. The rescaling $I\mapsto rI,\ c\mapsto c/r$ leaves every probability invariant. No universal $\hbar$ follows.
* [38Q](spacing-proof.md) asked only about recognizing zero, with exact cancellations in bounded phase range. Here a positive uniform success can suffice, but all totals must be named and translation of a common pointer is essential. Neither test establishes a premise of nature.
