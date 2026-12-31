# 67R · Random quarter-turns and a hidden correlation

[Index](README.md) · [Prior work and test design](quartermix-protocol.md) · [Program](quartermix.py) · [Data](quartermix-data.csv) · [Checks](quartermix-check.csv) · [Trials](quartermix-trials.csv) · [Enumeration](quartermix-exact.csv) · [Controls](quartermix-controls.csv) · [Limited independence](quartermix-limits.csv) · [Replay](README.md#replay)

**Turn each input wave by a random number of quarter cycles.** Mix the arms once and measure the hottest receiver. A common rotation cannot change the intensity anywhere. Independent rotations can prevent a source from consistently focusing on one receiver. The distinction is measurable even if nobody knows the phase origin in any arm.

There is a catch. In a 32-arm example **every group of three phase controls looks perfectly independent**. Yet all the wave energy ends up in at most two outputs. A wave with two units of energy would pass our photon comparison if the calibration stopped at triples.

![Tolerable phase imbalance for the 31-mode bound. Three-wise independent controls can still concentrate wave energy.](quartermix.png)

## What must be fixed

Use [67Q's](phasemixer.md) 31 local receivers, late random choice and total energy audit. Replace the mask list by a unit phase factor $z_x$ on each input. Then apply one fixed unitary $U$. The operational assumptions below apply conditional on each committed input, prior history and any relevant hidden information at the source.

1. Each phase factor has $\mathbb E z_x=0$, $|\mathbb E z_x^2|\le\gamma$. Any set of up to **four distinct** factors is independent. Fresh independent uniform quarter-turns satisfy this with $\gamma=0$. Allow fixed phase offsets on individual inputs.
2. Measure the matrix of single-input powers $P_{ix}=|U_{ix}|^2$. Let $s$ be the largest singular value of $P-\mathbf1\mathbf1^T/d$. Thus $s$ measures the largest amplification of a power variation about a uniform input. Require $s\le.10$ and $\gamma\le.20$ in the primary test. The intensity measurements alone do not certify unitarity, the random phase rule or isolation of the receivers.
3. Require actual transfer of energy from the fields and at most a half unit saved per receiver. At each launch use the largest of the local heat readings, subtract .02 for the error bound, cap at one, subtract .5 and keep the positive part. Allow arbitrary correlations of reading errors within their absolute bounds.

## Bound for imperfect optics

For any number of arms $d$, a sufficient condition and the resulting wave limit are
$$
 s^2\le\frac{1+\gamma^2}{d(2+\gamma^2)}
 \quad\Longrightarrow\quad
 \mathbb E\max_i q_i\le
 \frac1d+\left(1-\frac1d\right)\sqrt{\frac{1+\gamma^2}{d}},
$$
where $q_i$ is the fraction of wave energy sent to port $i$ before losses. Zero total energy gives zero credit. The same inequality holds for mixtures by convexity of the maximum. It suffices to prove the pure case.

**Proof.** Let input amplitude $a_x$ have power $p_x=|a_x|^2$ with sum one. For one row write $b_x=U_{ix}a_x$, $q_i=|\sum b_xz_x|^2$, $\mu_x=\mathbb E z_x^2$. Expand $q_i^2$. Every index appearing once gives zero. There are two balanced pairings and one more pairing with both conjugates on the same index. Counting the all-equal term just once gives
$$
 \mathbb E q_i^2=
 2(\sum_x|b_x|^2)^2-\sum_x|b_x|^4+
 \sum_{x\ne y}b_x^2\overline{b_y}^2\mu_x\overline{\mu_y}.
$$
Bound the last sum by $\gamma^2\sum_{x\ne y}|b_x|^2|b_y|^2$. Sum over rows and use $\sum_i P_{ix}^2\ge1/d$. With $u=\mathbf1/d$ and $P$ doubly stochastic this yields
$$
 \mathbb E\sum_i q_i^2
 \le(2+\gamma^2)\|Pp\|^2-\frac{1+\gamma^2}{d}\|p\|^2
 \le\frac{2+\gamma^2}{d}-\frac{1+\gamma^2}{d^2}
 +\left[(2+\gamma^2)s^2-\frac{1+\gamma^2}{d}\right]\|p-u\|^2 .
$$
Drop the last term under the stated condition. Each $q_i-1/d$ is the inner product of $q-u$ with a coordinate vector minus $u$. Cauchy–Schwarz followed by Jensen gives
$$
 \mathbb E\max_i q_i\le1/d+\sqrt{(1-1/d)(\mathbb E\sum_i q_i^2-1/d)} .
$$
Substitution proves the bound. The fourth moment is a [standard phase average](quartermix-protocol.md). Its use here gives a tolerance in terms of directly measurable powers.

At 31 arms the ceiling is .206070 for ideal choices and .209512 at $\gamma=.20$. Even $s=.127$ meets the sufficient condition at $\gamma=0$. An equiprobable choice from $\{\pm1,\pm e^{i\theta}\}$ gives $\gamma=|\cos\theta|$. The .20 budget allows about 11.54 degrees of axis separation error from a quarter cycle **if** the sign reversals and probabilities are exact. Equal thirds of a cycle also make both moments zero. Random signs alone give $\gamma=1$ and a weaker sufficient bound of .278065. At .25 the bound is .211419. Failure to certify .210 in those cases does not prove the actual wave attains it.

## Why a check of triples fails

Use $d=2^k$ arms indexed by binary strings $x$. A real lossless mixer has rows $(-1)^{a\cdot x}/\sqrt d$ with the binary dot product. Give each input the same amplitude. Draw independent uniform binary strings $a,b$ and independent random signs $s,t$. Apply
$$
 z_x=\frac{1-i}{2}\big(s(-1)^{a\cdot x}+i t(-1)^{b\cdot x}\big).
$$
Every value is an exact quarter-turn. For any three distinct strings the three signs in the first pattern are independent fair signs. Subtract the first address from the other two in binary arithmetic. The resulting vectors are distinct and nonzero, hence independent, and the overall sign supplies the first value. The second pattern is independent with the same property. Thus all triples of rotations are uniform.

The mixer, however, sends the first pattern entirely to $a$ and the second entirely to $b$. With probability $1/d$ they coincide, otherwise the outputs split equally. The expected largest fraction is $(1+1/d)/2$. At $d=32$ this is .515625, well above the independent bound .202503. With two units sent, at least one unit arrives somewhere on **every** launch. With permitted favorable heat errors the score is $.5-.210(2)=.08$ even with empty stores. Accurate error-free readings also give at least .06. These counterexamples concern the 32- and 64-arm versions of the independence argument.

[Enumeration](quartermix-limits.csv) checks every sign triple and both patterns. A first attempt using all characters on three four-valued coordinates failed even pairwise independence. Of 2,016 pairs, 224 have differences with only even entries, restricting their relative turns. Restricting the addresses to binary coordinates repaired triple independence. For five such coordinates under the real mixer each odd slope splits a factor of two, giving average maximum $(3/4)^5=.237305$. This violates the optical estimate but fails to produce the two-unit heat violation. The two-sign construction achieves both.

## Reproduction and cost

[Exact small systems](quartermix-exact.csv) check the complex moment identity with offsets, thirds, signs and imperfect quadratures. [Wave controls](quartermix-controls.csv) include mixed inputs and an imbalanced mixer made by rotating two output rows. A .27 radian rotation gives $s=.09234$. A .74 radian rotation gives .17887 and is outside the sufficient condition for ideal phases. Identical rotations on every arm allow total focusing. The [phase sweep](quartermix-data.csv) gives conservative ceilings, independent of these sampled maxima.

[Photon simulations](quartermix-trials.csv), seed 67018, 65,536 launches each, use the independent input occupations, recovered absorbers, uniform heat errors and exit audit of 67Q. The same-mode pair's averaged coincidence in one port is $\mathbb E\sum q_i^2$ from the expansion above. At 50% absorption the predicted excess is .02988, with .02934 simulated for ideal mixing and .03069 for the imbalanced mixer at $\gamma=.20$, sampling error .00094 each. As in [67Q](phasemixer.md), the conservative mean floor is .01954. Reject above .010 with .003 additional adverse change. [Conditional risk bounds](quartermix-check.csv) for the primary run are below $7.0\,10^{-12}$ for false rejection and .00133 for a miss.

A simple full implementation uses 62 random bits per launch. Verify the actual modulator response and its separation from the source, including timing, frequency changes and any work supplied. The four-wise assumption refers to **physical** phase factors. Testing a controller's marginal histograms cannot establish it. With the power matrix, absolute entry errors below $.02/31$ guarantee a spectral error at most .02 by the Frobenius bound. A measured $s\le.08$ would then suffice. One conservative categorical calibration uses 17,380,739 independent known launches per input for simultaneous two-sided failure probability at most .001 across all entries. That excludes separate phase, drift and calorimetry errors.

**Decision.** The common quarter-turn operation is useful for designing a test. Neither a shared angle nor a preferred fourfold unit follows. Replacing [67Q's relative tests](phasemixer.md) by single-input powers shifts the hard part to checking independent phase control. The remaining physical restriction is severe. One receiver with a whole unit saved could pay for a full mark without any current illumination. Can a longer record overcome that restriction?
