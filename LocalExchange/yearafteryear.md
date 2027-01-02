# 87K · One fixed wheel cannot keep supplying fresh choices

[Index](README.md) · [Prior work and test design](yearafteryear-protocol.md) · [Program](yearafteryear.py) · [Data](yearafteryear-data.csv) · [Controls](yearafteryear-trials.csv) · [Words](yearafteryear-words.csv) · [Test](yearafteryear-risk.csv) · [Replay](README.md#replay)

**A wheel can look fresh for a chosen number of turns. One fixed wheel made of finitely many rigid motions cannot do it forever on its own.** Suppose the stored wave is all the memory there is. Even if the rule selecting the motion has an extremely complicated boundary, the controller must add at least one bit of randomness per launch to maintain independent fair clicks indefinitely. The cost drops if the wave can stretch and reveal ever finer detail.

![A constant quarter turn and a finite wheel plateau in entropy. Random flips and an expanding baker can maintain a positive rate. The right panel shows the small biases in empirical estimates.](yearafteryear.png)

## What counts as new information

Fix the gain. The hidden state $X_t$ lies in a compact metric space and has the same probability law $\mu$ at every step. A stationary device chooses a discrete symbol $J_t$ from a fixed measurable probability kernel given $X_t$, with no further dependence on the past. Include in this symbol the visible label $B_t$ and enough information to specify the branch taking $X_t$ to $X_{t+1}$. The label can be a deterministic threshold on the state. Each branch is $K$-Lipschitz on its own domain, $K\ge1$. Switching may be discontinuous. Use a finite alphabet, or a countable one with $H(J_t)<\infty$.

Measure in bits. The input budget is $r=H(J_t\mid X_t)$. A deterministic switch has $r=0$ even if the tally of different commands has large entropy. This definition requires the state to include the **entire persistent controller**. A missing memory could otherwise look like fresh noise.

**Result.** If $K=1$, the joint symbol entropy rate equals $r$, and the observable label entropy rate is at most $r$. More generally suppose the space can be covered by at most $A b^{-d}$ sets of diameter at most $b$ for all sufficiently small $b$. Then

$$
 r\le h(J)\le r+d\log_2 K,\qquad h(B)\le h(J).
$$

For a deterministic stationary bijection with a measurable inverse whose corresponding inverse branches also stretch by at most $K$, one has the stronger bound

$$
 h(B)\le \tfrac{d}{2}\log_2 K .
$$

For the two-mode sphere take $d=2$. A deterministic reversible device of this class giving independent fair readings needs $K\ge2$. A stationary finite switch of rotations, even when selected using [87J's irregular sets](cutthecap.md), has label entropy rate zero if deterministic. If it adds random commands, independent readings at first probability $p$ require $r\ge h_2(p)$, the binary entropy. At 70/30 this is .8813 bits per step. This is a conditional information requirement. No heat or action scale is implied.

## Why arbitrary measurable switches are allowed

Write $H_n=H(J_0,\ldots,J_{n-1})$. The rate $\lim H_n/n$ exists by stationarity and subadditivity. Conditioning on the initial state gives $H(J_0,\ldots,J_{n-1}\mid X_0)=nr$ by the chain rule, since each state is determined by the previous state and symbol. This proves the lower bound.

We use a small prediction lemma. For any $\epsilon>0$ on a finite alphabet there is a continuous, strictly positive vector of probabilities $q(x)$ whose expected log loss $\mathbb E[-\log_2 q_{J_t}(X_t)]$ is below $r+\epsilon$. To see this, first mix the true probability vector with a small fraction $\lambda$ of the uniform vector. This increases expected loss by at most $-\log_2(1-\lambda)$. Approximate the original vector in $L^1(\mu)$ by continuous vectors, project onto the probability simplex and apply the same mixing. Continuous functions are dense for a Borel probability on a compact metric space by regularity and continuous separation of closed sets. Projection is nonexpansive in Euclidean norm, and logarithms are Lipschitz away from zero. Take the approximation sufficiently close.

Uniform continuity of these finitely many log scores gives a $\delta>0$ at which moving the argument by at most $\delta$ adds at most $\epsilon$ to loss. Thus, whenever past side information puts $X_t$ in a set of diameter $\delta$, predicting at a representative of that set costs at most $r+2\epsilon$ **on average**. This follows because conditional entropy is no larger than expected log loss for any prediction from that information. Here the side information has only countably many possible values. No continuity of the original switching sets is used.

Quantize $X_0$ into a finite cover of diameter $\delta K^{-(n-1)}$, taking the first containing set to make a partition. Send its index. After the first $t$ symbols are known, the compatible states at time $t$ differ by at most $\delta$ because they followed identical branches. Consequently

$$
 H_n\le \log_2 N(\delta K^{-(n-1)})+n(r+2\epsilon),
$$

where $N$ is the cover size. Divide by $n$, take the limit and then send $\epsilon$ to zero. At $K=1$ compactness alone suffices. For countably many symbols merge the tail for prediction only. Send its exact identity when used at an extra mean cost at most $\Pr(\text{tail})H(J\mid\text{tail})$, tending to zero by finite marginal entropy. Subsequent steps always have the full preceding symbols.

For the reversible deterministic case start with a cover of the **middle state** $X_{\lfloor n/2\rfloor}$ at diameter $\delta K^{-\lceil n/2\rceil}$. Encode the symbols forwards from there and the preceding symbols in reverse order. In reverse, the outgoing label and branch of the preceding point are deterministic measurable functions of the current state. Apply the lemma in both directions with the smaller of the two tolerances. The logarithm of the cover size now grows at most half as fast. This proves the final inequality. Invertibility of the full piecewise transformation and control of inverse stretch are used only here.

These are arguments about the distribution of symbols over time. No bound on topological entropy of arbitrarily cut regions is asserted. See [the literature checkpoint](yearafteryear-protocol.md) for the polytopal, globally continuous and contracting precedents.

## Checks that distinguish the premises

| Receiver at fixed balanced gain | Exact entropy of the first $n$ outputs in bits |
|---|---:|
| Uniform sphere, quarter turn about a horizontal axis | $\min(n,2)$ |
| Random interchange of powers with independent probability $f$ per gap | $1+(n-1)h_2(f)$ |
| Cyclic six-bit register with a uniform initial word | $\min(n,6)$ |
| Unit square baker, uniform area, first-half cut | $n$ |

The quarter turn cycles two independent signs and their complements. For the random interchange, the first sign and the flips can be reconstructed from the output word. At $f=1/2$ this attains the one-bit budget. The register repeats. The square baker sends $(u,v)$ to $(2u-b,(v+b)/2)$ where $b=\lfloor2u\rfloor$. This moves successive binary digits of an ideal real into view. Both directions stretch by two on their respective pieces, attaining the two-dimensional bound on a **square**. This example grants infinite precision and a discontinuous seam. It does not establish sharpness for an area-preserving spherical apparatus.

The code compares exact word counts with 262,144 independent simulated trajectories per control through 12 launches. Seed 8711. All word probabilities lie inside joint 99% Hoeffding bands. At twelve launches a flip rate .18 gives 8.48085 bits. The sample estimate is .01418 bits lower. The baker loses .01113 bits in the estimate and recovers its initial coordinates under reversal to $10^{-9}$. These finite-sample deviations cannot establish an asymptotic entropy rate. An initial code check failed for the empty list of transitions at one launch. Initializing its transition count separately for every word fixes the base case.

For the **specific fixed quarter turn**, test first-third agreement on 100 independent triples. Record all triggers and allow .02 total error from classification, missed records and motion faults. The first and third signs are opposite ideally. Reject the calibrated model at ten or more agreements. The [binomial calculation](yearafteryear-risk.csv) gives false rejection below .000035 and miss probability below $5\cdot10^{-17}$ for independent fair readings with the same error budget. No such universal short test exists over all measurable rotation switches by [87J](cutthecap.md#one-fixed-receiver-can-pass-any-prescribed-finite-menu-and-length).

**Decision.** Given one fixed stationary nonexpanding apparatus, the apparent source of perpetual independent records has been located in the stochastic control input. Stretch and unbounded precision are an alternative. Independent product preparations still have the simpler account. The remaining practical question is how to convert measurable switching resolution into a finite bound on the number of independent readings.
