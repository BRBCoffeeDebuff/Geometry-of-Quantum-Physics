# 92O · A shared coin works for two ports

[Index](README.md) · [Prior work and test design](threecaps-protocol.md) · [Program](threecaps.py) · [Data](threecaps-data.csv) · [Pairs](threecaps-pairs.csv) · [Sources](threecaps-sources.csv) · [Thresholds](threecaps-thresholds.csv) · [Power](threecaps-power.csv) · [Replay](README.md#replay)

**Give the two meters a shared coin.** Let one threshold be uniform between zero and one and set the other to one minus that value. Whenever the two illuminated fractions sum to at most one, the [continuous brightness law](capwaves.md) now reproduces the complete two-port quantum record. This holds across the entire splitter dial, even when both arms are attenuated. The coincidence difference disappears.

Three gates give a useful warning about what we are testing. Divide the beam equally and ask if at least one of two randomly selected gates marked. Compare that rate with one gate sometimes receiving the whole pulse and sometimes receiving half. The best coordinated uniform thresholds lose to **an ordinary coherent laser** by about three percentage points in the example. This disqualifies the comparison as a general test of quantum light. It can test that threshold law.

![Maximum coordination at fixed brightness and the predicted excess for several sources.](threecaps.png)

## Two ports agree

Let $W$ be the action in [92N's calibrated units](capwaves.md), and $f(t)=\mathbb E\min(1,tW)$. At transmissions $u,v\ge0$, $u+v\le1$, the two events are $U<uW$ and $1-U<vW$ with the same uniform $U$. Their union has conditional probability $\min(1,(u+v)W)$. The marginal probabilities $f(u),f(v)$ and the union $f(u+v)$ determine all four bit probabilities. For $f(t)=1-G(1-t)$ these are exactly the photon predictions when each photon goes to at most one registered port. Independent dark events preserve the match. The construction is the [two-dimensional simplex mixture](threecaps-protocol.md). It is exact on the whole interval with the unbounded wave law. The bounded version covers any fixed finite set above its cutoff.

## Three simultaneous ports

Let $h\le1$ be total transmission including efficiency. Put $t=h/3$ at each of three identical gates. Choose the pair for scoring uniformly, independently of the entire record. Let $A$ be the probability of at least one mark in the chosen pair. Measure $f(h)$ and $f(h/2)$ on independent random diversions of the same source. Ignore dark counts for the theorem, or cover their effect by a probability allowance.

For each fixed $W$, require each gate to have mark probability $p=\min(1,tW)$. Allow any dependence. Let $K$ be the number of marks among the three. The pair union score given $K=0,1,2,3$ averages to $0,2/3,1,1$. These are the values of a concave piecewise linear function of $K$. Its value at the mean $3p$ bounds the conditional average from above. Consequently
$$
 A\le\mathbb E\frac{\min(1,3p)+2\min(1,3p/2)}{3}
   =\boxed{\frac{f(h)+2f(h/2)}3}.
$$
The bound is sharp. Put three thresholds at equal spacings around a unit circle with one common uniform rotation. The number falling in an interval of length $p$ is always a nearest bounding integer to $3p$. This attains the concave interpolation, even with the same distribution of thresholds at all brightnesses.

For one populated input and vacuum elsewhere, standard passive routing and independent detection give $A=f(2h/3)$ with $f(t)=1-\mathbb E(1-t)^N$. This curve is concave, strictly so in the interior if $\Pr(N\ge2)>0$. Since $2h/3$ is the weighted mean of $h$ and $h/2$, the photon prediction strictly exceeds the threshold ceiling at every positive efficiency in that case. There is no need to infer the distribution of $W$ or assume finite moments. Ordinary Poisson counting at fixed laser intensity is a direct counterexample to any broader claim. Its conditional probability follows an exponential, so the capped response premise fails.

At $h=.90$ the [dark-free excesses](threecaps-sources.csv) are .045 for two photons, .029930 for a coherent pulse of mean three, only .000045 for the previous almost-single source and zero for one photon. The latter two are too small for the proposed bias allowance.

## Why the exact single is different

With only vacuum and single photons the calibrated curve is linear. The simultaneous comparison above gives equality. Across **all** splits, exactly one photon can still be reproduced for $h\le 2/3$. For example use $W=1$ and randomly permute the thresholds $V,2/3-V,2/3+V$ with $V$ uniform on $[0,1/3]$. Each is uniform on $[0,1]$. The two smallest sum to $2/3$, precluding coincidences. For higher efficiencies illuminate each pair with equal halves in separate settings. The three potential half-input answers would have to be pairwise exclusive yet have means summing to $3h/2>1$. This is [30N's earlier argument](../Absorption/locality-proof.md). It requires a common response to the same local input across settings. The simultaneous test only needs the stated conditional calibration. Neither is a Bell experiment.

## Checks and limitations

Run **python3 -B LocalExchange/threecaps.py** in the [pinned environment](README.md#replay), seed 92015. [50 integrated split laws](threecaps-pairs.csv) compare interval lengths with explicit number routing. [151 linear programs](threecaps-data.csv) optimize over all eight strings and compare with the rotating thresholds. [125 split controls](threecaps-thresholds.csv) test the exact single case. Tolerance $10^{-8}$. The first interval implementation omitted the two cuts where a rotated threshold passes zero. The linear program caught it. Adding the wrap points restored agreement.

The [registered test](threecaps-protocol.md) uses a laser of mean three, dark probability $10^{-5}$ per gate and $h=.90$. Keep the complete gate record on 200,000 trials per arm. Score a random pair in the equal split. On the other arm score one gate at $h$ with probability $1/3$ and $h/2$ otherwise. Count missing pair data as zero and missing single data as one. Reject the calibrated model if the empirical excess exceeds $.002+2\sqrt{\log(400)/(2N)}=.00974046$ for this $N$. Risk at most .005 assumes independent trials and .001 adverse bias per rate, including split matching, timing, stationarity, dark events and recovery. The uniform threshold premise must hold conditional on brightness. A good fit to averaged attenuations is insufficient.

In [10,000 simulated repetitions per condition](threecaps-power.csv) the expected excess with background was .029931. Every intact run exceeded the cutoff, but only 36.69% did at 2% missing. This is a design check on a detector hypothesis. It supplies no novel light source or evidence of a universal action scale.
