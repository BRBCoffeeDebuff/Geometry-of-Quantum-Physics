# 67T · Rare peaks under random quarter-turns

[Index](README.md) · [Prior work and test design](phasepeaks-protocol.md) · [Program](phasepeaks.py) · [Data](phasepeaks-data.csv) · [Trials](phasepeaks-trials.csv) · [Moments](phasepeaks-exact.csv) · [Optics](phasepeaks-optics.csv) · [Controls](phasepeaks-controls.csv) · [Replay](README.md#replay)

**One fixed mixer works if each wave gets a fresh random turn.** The [previous experiment](repeatheat.md) called for a completely different optical network on every launch. Here an array of equal splitters stays put. Each input phase changes by zero, one, two or three quarter cycles. The block test still distinguishes the two predictions. The price is stronger control of the correlations between those turns.

[Checking four at a time](quartermix.md) was enough to limit the *average* brightest output. It fails for rare bright spots. We give a classical example in which any four arms have exactly independent uniform turns. With a single intense launch it can produce a false rejection probability above .005, beyond our .001 requirement. With repeated attempts it can make the apparent effect much larger.

![A bound using increasing numbers of independent arms. A correlated control concentrates light even though all four-arm checks pass.](phasepeaks.png)

## The same measurement

Use [67S's experiment](repeatheat-protocol.md). Keep $d=2048$ isolated sites, $K=1$ in local reserve, $n=96$ launches and an audited upper total energy $U$. Score one if any site's cumulative irreversible heat lower bound exceeds $1+.009 U$. Require 10 such blocks in 64, no discarded gates. The source is allowed to send very bright waves. A receiver's gain must come from its own optical input or its initial reserve.

Let $F$ be a fixed unitary with $|F_{ix}|^2\le s/d$. Exact equal mixing gives $s=1$. After committing the incoming fields draw uniform phases in $\{1,i,-1,-i\}$ on all input arms. Conditional on this preparation and past, require any set of up to $2k$ distinct arms to have independent rotations. Fixed offsets on each arm are harmless. No common phase origin is needed. Use the same optics on all admitted modes or independent sector bounds.

## A moment bound

For one row and a normalized pure input write $b_x=F_{ix}a_x$, $R=\sum_x b_x z_x$ with $z_x$ the random turns, and $v=\sum_x|b_x|^2\le s/d$. Then
$$
 \mathbb E|R|^{2k}\le k!\,v^k .
$$

**Proof.** Every term in the expansion involves at most $2k$ arms, so its expectation is the same under full independence. A quarter-turn has the law of $(1-i)(S+iT)/2$ for two independent fair signs $S,T$. In any real projection $\Re(e^{i\theta}R)$ the squared real coefficients of all the signs sum to $v/2$. Expand the $2k$th moment. Odd multiplicities vanish and every even moment of a sign is one, bounded by the corresponding standard normal moment. Replacing the signs by independent standard normals thus gives the upper bound $(2k)!v^k/(4^k k!)$. Averaging the projection moment over $\theta$ gives $\binom{2k}{k}\mathbb E|R|^{2k}/4^k$. Division proves the claim. These are [classical sign moment tools](phasepeaks-protocol.md).

For a mixed covariance, convexity of $x^k$ gives the same bound on the $k$th moment of a port fraction. By Markov's inequality and the [large fraction implication](repeatheat.md),
$$
 p_{\rm wave}\le\min\{1,nd\,k!(s/(dt))^k\}.
$$
At $t=.009$, $k=18$, $s=1$ it is .020876. The false rejection probability is at most $8.5\,10^{-7}$ by the binomial bound. With $s=1.01$ the corresponding numbers are .024971 and $4.16\,10^{-6}$. The [moment table](phasepeaks-data.csv) gives sufficient levels. The first value in the ideal table meeting .001 uses 26 independent arms at a time. We retain the preregistered 36. This analysis does not show these orders are necessary.

The [arbitrary finite reserve result](repeatheat.md#any-fixed-reserve-and-any-positive-efficiency) survives. There $dt$ grows as a positive power of $d$. For fixed $s$ take $k=\lfloor dt/(2s)\rfloor$. Then $k!\le k^k$ gives a bound $nd\,2^{-k}$, which vanishes. In fact for $n\sim d^\beta$ any fixed $k>(1+\beta)/(1-\beta)$ suffices. The needed order may increase with the storage and the chosen growth law.

For photons, just pairwise independence kills the cross terms in the mean output probability. With a flat mixer every label is uniform, even for unknown incident direction. With nonflat optics physically permute outputs independently and uniformly before the stores to recover the same uniform label law if needed. This permutation changes no largest fraction. The [67S repeat probability](repeatheat.md) remains .425652 at half absorption and the miss bound is $9.1\,10^{-7}$. The held-out optical bound for $s=1.01$ needs no permutation for its wave guarantee.

## A four-wise independent failure

Use a real Walsh mixer of size 2,048. Illuminate equally only 64 inputs forming a six-coordinate binary cube. Higher address bits are zero. The following two kinds of sign patterns on the cube have very different outputs.

* A uniformly chosen Walsh row with a random overall sign focuses entirely in one of the 64 small outputs.
* Write an address as two three-bit strings $(u,v)$. Use the sign $(-1)^{u\cdot v}$ with dot product modulo two. Its unnormalized Walsh transform has magnitude eight everywhere, since summing over $v$ first fixes $u$. Randomize by a uniform invertible binary change of address, a random Walsh row multiplier and an independent overall sign. It still spreads uniformly.

Choose the first kind with probability $2/64$ and the second otherwise. **Any four distinct signs are independent.** All products of one to three distinct signs have mean zero by the overall sign and row multiplier. A product of four also has mean zero unless the four addresses sum to zero. In that case they form a parallelogram. The first kind contributes one. For the second kind the four-sign product is the sign of the alternating bilinear form $u\cdot v'+u'\cdot v$ on its two independent edge directions. The random change of address makes these a uniform ordered pair of distinct nonzero vectors. At fixed first edge the signs over all 64 second edges sum to zero by nondegeneracy. Removing zero and the first edge removes two positive signs. The mean is $-2/62$. Mixing gives $(2/64)-(62/64)(2/62)=0$. Vanishing of all nonempty subproducts through size four gives the uniform law by expanding the product of the sign indicators.

Draw two independent copies of this sign pattern and use the quarter-turn formula from the proof. Randomize all unused inputs independently. Every four turns are independent. In the real mixer the powers from the two sign patterns add with equal weights. Each small output repeats over 32 ports. If either pattern focuses, a large port gets at least $1/64$ of the total, above .009. If neither does, all shares are $1/2048$.

One 2,048-unit pulse supplies at least 32 units somewhere on a focused launch. This exceeds the threshold $1+.009(2048)$ with no help from storage. Keep the remaining gates dark. The success probability is $1-(31/32)^2=.0615234$, giving **.005521** probability of at least ten successes in 64 independent blocks. For a more expensive strategy multiply the pulse energy by four after each miss and stop sending after the first focus or eight attempts. The last lit pulse accounts for at least three quarters of the total. Therefore a focus still passes, with probability $1-(31/32)^{16}=.39829$. This needs up to 44,738,560 units in a block. It is an allowed stress test of this unknown-energy model, with no claim that the rest of the record looks like a photon source.

## Checks and limit

[Enumeration](phasepeaks-exact.csv) compares small masks against recursive complex moments. [Optical simulations](phasepeaks-optics.csv) include pure and rank-three waves. The sampled absence of very rare events is not a calibration. [Controls](phasepeaks-controls.csv) enumerate every pair of edge directions and every pair of focusing or spreading spectra, including direct propagation in 2,048 modes. The adaptive simulation gave .39836. [Photon checks](phasepeaks-trials.csv) include explicit random phase propagation for 32 arms and direct independent uniform labels for 2,048, giving .42693 ± .00247. Seed 67020.

Certify the **largest** individual transition power, the phase law after physical actuation, lack of side inputs, energy audit and local heat limits. With $s=1.01$ the per-entry excess above flat can be only $.01/2048$. The moment guarantee for the optics is conditional on the random control assumptions. An additional probability $\epsilon$ of a bad phase draw per launch can add $n\epsilon$ to the block upper bound by a union bound. Measurements of four arms alone are inadequate.

**Decision.** Independent quarter cycles give a finite phase implementation of the repeat argument. Shared phase operations do not guarantee any required joint law. The worst control exploits arbitrary brightness. Next use the actual recorded energy budget to check whether fewer receivers and less demanding statistics can suffice.
