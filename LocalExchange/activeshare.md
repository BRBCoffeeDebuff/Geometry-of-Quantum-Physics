# 92R · Selection as optical loss

[Index](README.md) · [Prior work and test design](activeshare-protocol.md) · [Program](activeshare.py) · [Data](activeshare-data.csv) · [Parents](activeshare-parents.csv) · [Heavy tail](activeshare-heavy.csv) · [Rounding](activeshare-rounding.csv) · [Background](activeshare-background.csv) · [Replay](README.md#replay)

**A detector can miss a photon. A station can also miss being chosen.** The two losses have the same mathematical form in a large array. This gives a simple way to tell which sources are worth testing. It even supplies exact local instructions for a whole range of finite experiments.

For example, suppose each photon gets through the optics and triggers its gate with probability .75. If at least three quarters of the available stations receive light, prearranged local answers can reproduce the active count pattern of **any** single-input source in this experiment. Selecting fewer stations can reveal a conflict. For a source that sends a photon on only half the launches, the corresponding dividing fraction is .375.

![Larger sampling fractions hide differences. A fixed background per gate obscures a single photon as the array grows.](activeshare.png)

## The exact criterion in a growing array

Use [92P's matched active inputs](stationurn.md) with $k$ of $M$ stations chosen uniformly. Fix a proper photon count $N$ and independent detection efficiency $0<\eta\le1$. No background yet. Write $T_p X$ for the number retained from a nonnegative integer $X$ by keeping each item independently with probability $p$. Set $B=T_\eta N$. This is the number registered before any two registrations in the same gate merge. It is distinct from the measured number of lit gates.

Suppose $k\to\infty$ and $k/M\to a>0$. The least total variation distance of the active click table from the fixed-list class tends to zero **if and only if**
$$
 \boxed{B\ \stackrel{\rm law}=T_a R\quad\text{for some proper nonnegative integer }R.}
$$
Here $R$ counts potential answers in the limiting model, unrelated to a geometric adjustment. An exact match is available at every finite size with $k/M\ge a$ whenever this relation holds. At $a<\eta$ the criterion is equivalent to $N=T_{a/\eta}R$ in law. At $a\ge\eta$ take $R=T_{\eta/a}N$. These relations follow from composition of thinning and injectivity at positive transmission. Indeed $G_{T_p X}(z)=G_X(1-p+pz)$ determines an analytic generating function on an interval and hence the entire distribution.

Equivalently the critical fraction is $\eta$ times the [known minimum thinning parameter](activeshare-protocol.md) of the input count. It depends only on number statistics. A coherent source or any mixture of Poisson counts has critical fraction zero. Any nonempty law with a gap below an occupied number has minimum parameter one because a positive loss would fill the gap. At a vanishing active fraction the separate [92P limit](stationurn.md) applies. This is an operational interpretation of a prior invariant. No control of coherences follows from a count distribution alone.

## Why the two losses are interchangeable

**Construction.** Draw $R$ in advance. For actual fraction $b=k/M\ge a$, retain each instruction with probability $a/b$ and independently assign it to one uniform station among all $M$. A station answers yes when selected if it has at least one instruction. Conditional on any chosen group each instruction reaches that group with probability $a$ and is uniform inside. The full active occupancy pattern is therefore exact, even including collisions. When $b<a$ due to rounding, keep every instruction. The probability of any discrepancy can be bounded by $\mathbb E\min(1,R|b-a|)$ by using common uniform random variables. This vanishes by bounded convergence. No finite mean is needed.

**Necessity.** In the optical calculation, given $B=n$ the chance of a collision is at most $\min(1,n(n-1)/(2k))$. The measured count thus tends in total variation to $B$. If fixed lists approximate it, the sampled positive counts are tight. The total numbers of positive slips $R_M$ must also be tight. At fixed $r$ total positives, the sampled mean is $br$ and variance at most $br$ by sampling without replacement. For large $M$, $b\ge a/2$, so the probability of sampling less than $ar/4$ is at most $8/(ar)$ for positive $r$ by Chebyshev. This transfers tightness to the lists.

Take a subsequence with a limiting total $R$. For any fixed $r$ positives the probability that any given $s$ of them are all selected is $(k)_s/(M)_s\to a^s$ with falling factorials. Inclusion and exclusion give independent selections in the limit. Truncate the tight tail and then remove the truncation to conclude $B=T_aR$ in law. If this fails, even a subsequence with vanishing error is impossible. Different sizes may use unrelated shared random instructions.

## Two caveats that change the experiment

**A single finite size can do better.** Take vacuum or two photons with equal probability and $k\ge3$. Put $t=\eta/k$. The absence of triples forces $R_M\le2$. Matching the one-site probability $t-t^2/2$ and pair probability $t^2$ fixes the weights
$$
 w_2=\binom M2 t^2,\qquad w_1=Mt[1-(M-1/2)t],\qquad
 w_0=1-Mt+(Mt)^2/2 .
$$
These suffice by symmetry. Feasibility is exactly $(M-1/2)\eta\le k$. With three of four at .80 efficiency this holds despite $.75<.80$. With many more stations at the same ratio it fails. The [six-station test and its bias budget](threeslips.md) are a separate finite comparison. For one photon at .75, rounding the pool up to $\lceil4k/3\rceil$ can prevent exact equality at every off-boundary size while the distance still vanishes.

**A nonzero fixed background per gate ruins the approximation criterion.** With independent dark probability $0<q<1$ and one photon, the distance of the symmetric active table to background alone is
$$
 \eta(1-q)\max_j\Pr\{\operatorname{Bin}(k-1,q)=j\}.
$$
For a registered photon one uniform gate is forced on. Compare the remaining binomial count shifted by one with its mixture of shifted and unshifted versions under pure background. The variation distance of a unimodal lattice law from its unit shift equals its peak by telescoping. The peak tends to zero. For any fixed number of forced gates repeat the argument one gate at a time. Truncating the signal count then gives the same vanishing conclusion for any fixed proper source. Pure background has a fixed-list model. This is a loss of separation in the presence of noise. It does not imply exact agreement.

## Reproduction and decision

Run **python3 -B LocalExchange/activeshare.py** in the [pinned environment](README.md#replay), seed 92018. [400 cases](activeshare-data.csv) compare occupancy recursion, explicit assignment and optimization. [60 random parent distributions](activeshare-parents.csv) test the construction. An [infinite-mean Sibuya example](activeshare-heavy.csv) uses generating function $1-\sqrt{1-z}$, discussed by [Kella and Löpker](https://arxiv.org/pdf/2202.10296#page=18). Direct high-precision inclusion and exclusion verifies all silence probabilities without a number cutoff. The [rounding](activeshare-rounding.csv) and [background](activeshare-background.csv) tables check both exceptions to $10^{-8}$. A [leaked group identity](stationurn-leak.csv) again defeats the inference. These are mathematical and simulated checks.

**Decision.** The geometry of equal local wave pieces becomes a comparison of two probabilities of retention. The reduction simplifies the large-array question. It still assumes that a physical switch can hide all partner information at fixed local input. It supplies neither an action unit nor a microscopic reason for a click.
