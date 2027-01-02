# 91W · When a second payment can only hurt

[Index](README.md) · [Prior work and test design](payonce-protocol.md) · [Program](payonce.py) · [Data](payonce-data.csv) · [Vacuum](payonce-dark.csv) · [Power](payonce-power.csv) · [Replay](README.md#replay)

**Imagine a meter with a separate battery.** It could post a little credit now and top it up later, even if the light only triggers it once. Give it a fixed target for each launch and score its cumulative credit at several dates. When is that second payment helpful?

If an empty input always leaves the meter at zero and the signal contains just one excitation, **every best strategy pays at most once**. Once the meter starts paying, it can learn everything else it needs right then, provided it has time to do its local calculations. This leaves the amount open. In [91V](darkload.md) three different positive amounts at different possible outputs already beat a demand for an exact final answer.

![Collapsing a schedule lowers the error. With opposite last signs, a small blank response can allow a much larger late difference.](payonce.png)

## The price of a second payment

Let the signal be supported on the single-excitation sector of a finite train of time bins, possibly mixed. The choice of preparation fixes a target $Y\in[0,1]$. The receiver has an independent initial state, arbitrary local memory and supplies, no feedback to the source, and no new correlated input except those bins. It can simulate its future local operations at any deadline. Its cumulative load $0\le A_1\le\cdots\le A_n\le1$ stays zero on a vacuum launch with probability one. Minimize the expected sum of $w_j(Y-A_j)^2$ for fixed positive weights. There is no additional label or record to preserve.

1. Let $K$ be the first time the load is positive. For each $k$, the operation for the event $K=k$ on the arrived modes annihilates vacuum. Its probability on vacuum is a sum of squared norms, so each summand vanishes. Private outcomes and an independent apparatus state can be included by dilation.
2. A single excitation is either in the prefix with a vacuum future, or in the future with a vacuum prefix, in coherent superposition. The latter term is killed. After that event the remaining signal is vacuum even conditional on the receiver's retained quantum state. Linearity covers mixtures. This reasoning makes no assertion that a photon has been absorbed or that its energy went into the load.
3. At $K$, before posting, run the rest of the original policy on local blank modes and the retained state, including its random choices. This generates the same joint law of amounts and target, without knowing the target. On a history with no positive event keep zero. Otherwise pay once at $K$, in the amount
$$
 a_*=\frac{\sum_{j\ge K}w_j A_j}{W_K},\qquad W_K=\sum_{j\ge K}w_j .
$$
This is feasible. On each simulated path the old loss minus the new loss is exactly
$$
 \sum_{j\ge K} w_j(A_j-a_*)^2
 =\frac{1}{W_K}\sum_{K\le i<j}w_iw_j(A_i-A_j)^2 .
$$
Expand both squares to verify the cancellation of $Y$. Any further positive increase with positive probability costs strictly more. If two payments differ in cumulative level by at least $h$, their pair contributes at least $w_iw_j h^2/W_K$. With the full simulated record available, replacing the average by the conditional mean of $Y$ can only reduce loss again. The theorem concerns a choice of objective. Real hardware can split a payment.

**Limits.** An ignored deadline can host an arbitrary intermediate amount. A release cap of .5 per date with certain target one and an early guaranteed excitation makes two payments useful. Private forecasts available at the trigger can be included. A new correlated message arriving later cannot. With two excitations let a common first one open the load, then let the second reveal a fair high or low label perfectly. With unit weights, pay $1/3$ early and top up to one only for high. The score is $1/3$. Under one payment, waiting costs at least $1/2$ and paying immediately costs at least $1/2$ by best constant prediction. Random mixing cannot improve either. Continuous noiseless classical access to the first field and a later phase reference permits the same correction, even with one classical pulse.

## How much late contrast can a dark response imitate?

Use one excitation with mode vectors $(1,\pm1)/\sqrt2$. Let $A,B$ be the early and late amounts. For the early event $D=\{A>\tau\}$, let $q,\delta$ be its probabilities with a definite first-slot excitation and on vacuum. The two sign choices each give probability $(q+\delta)/2$. Keep the unconditional difference
$$
 \Delta=\mathbb E_+[B\,1_D]-\mathbb E_-[B\,1_D].
$$
Dilate the flagged operation, including private information. The two unnormalized vectors are $(u\pm v)/\sqrt2$, where $u,v$ have squared norms $q,\delta$ and are orthogonal by future excitation number. Their projector difference $uv^\dagger+vu^\dagger$ has nonzero eigenvalues $\pm\sqrt{q\delta}$ when both are nonzero. Subtract $\tau$ on the flag, since its probability is identical. The remaining amount is an effect scaled by at most $1-\tau$. Therefore
$$
 |\Delta|\le (1-\tau)\sqrt{q\delta}\le(1-\tau)\sqrt\delta .
$$
This holds even for a suboptimal controller. The square root is sharp. Apply a coherent first-slot filter with amplitudes $\sqrt q,\sqrt\delta$ on occupied and empty, pay just over $\tau$ when flagged, then interfere the retained and late modes. Raise to one only at the sum port. Its two unconditional probabilities are $(\sqrt q\pm\sqrt\delta)^2/4$. At $q=1$ a 1% false start rate and initial amount .1 permit a .09 contrast. The two-excitation example gives $2/3$ even on a perfectly silent blank.

## Replay and a proposed check

Run **python3 -B LocalExchange/payonce.py** in the [pinned environment](README.md#replay), seed 91023. Across [240 random optical schedules](payonce-data.csv), including six labels and eleven slots, direct continuation with empty modes and immediate processing agree within $10^{-8}$. Both variance identities pass, including zero-weight checks. The [optical calculation](payonce-dark.csv) compares the sum port with independent diagonalization. These checks sample a subset of receivers. The proof covers general instruments under the stated assumptions.

Use the [registered design](payonce-protocol.md) with $\tau=.05$ and 50000 trials per sign and on blanks. For the positive direction subtract $2(.002+\sqrt{\log(600)/100000})$ from measured contrast and compare to $.95\sqrt{\min(1,\delta_U+.0001)}$, where $\delta_U$ is the one-sided exact binomial upper limit at $1-1/600$. Reject only if the former exceeds the latter. Score missing positives at zero, missing negatives at one and missing blanks as flags. In [15000 simulated repetitions per setting](payonce-power.csv) the two-excitation control at 1% blank probability was caught in every run with 15% missing and none with 20% missing. Other settings are sensitivity checks. No experimental data.

Independently check source purity, relative phase, gate timing, efficiency, recovery and calibration near the threshold. Bound flagged event misclassification within the bias budgets or widen them. Keep dark events, misses and multiples. An unaccounted late message or a second photon spoils the inference. The limit uses ordinary quantum mechanics. It neither explains why the source prepared one excitation nor fixes a common amount of action.
