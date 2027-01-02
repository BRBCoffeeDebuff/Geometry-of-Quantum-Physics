# 90Y · When the energy predicts the answer

[Index](README.md) · [Prior work and test design](readybalance-protocol.md) · [Program](readybalance.py) · [Data](readybalance-data.csv) · [Lists](readybalance-checks.csv) · [Controls](readybalance-control.csv) · [Power](readybalance-power.csv) · [Replay](README.md#replay)

**Read the two starting balances before choosing how to divide the light.** Each tells us when its detector will have enough energy to make a full payment to a separate load. If the two together hold exactly one spare pulse, the point at which A can first pay is the point at which B ceases to be able to pay. If they hold more, both can sometimes afford the payment. If they hold less, there are splits at which neither can.

For example, A holds .68 and B holds .56 of a pulse. After division A can pay whenever its share exceeds .32. B can pay while A's share stays below .56. The ambiguous strip is .24 wide. Predict the answer from one of the two balances chosen by a fair coin. If there is always a full payment and the split is uniform, this predictor will be wrong on exactly 12% of launches. Nobody needs to know a hidden label.

![Three funding intervals and the score for independent recorded balances in a photon comparison](readybalance.png)

## A prediction from imperfect stores

Use [79S's local accounts and causal deadline](conefill.md). Units are one incident pulse energy $E_0$, or action $E_0/\omega$ at a fixed angular frequency. A and B can receive at most $q$ and $1-q$ from the incident classical wave before the deadline. Count every other available supply as part of the initial reserves. They must be independent of the fresh uniform split $q$. Cap each at one for the following comparison. Write
$$
 r=1-R_A,\quad s=R_B,\qquad K=\mathbb E(R_A+R_B).
$$
A sole timely full payment of at least one to a load requires $q\ge r$ for A and $q\le s$ for B. Let $P$ be the probability of a sole payment. All other trials earn zero. Decide after collecting the record which prediction to use. With equal probability choose $r$ or $s$ and predict A above that cutoff and B below it. Let $W$ be the **unconditional** probability of a wrong prediction on a sole payment.

Then
$$
 \boxed{P+2W\le K.}
$$
Indeed the number of pads able to pay has conditional mean $1-r+s$ over splits. If only one can pay, both predictions agree on it. If both can pay, the random prediction is wrong half the time on a sole payment. On a zero-credit trial its contribution to the left is zero. Equality holds whenever the device always pays exactly one if at least one can. This proof even allows a controller that knows both shares. At $P=.99$ and $K=1.01$ at most .01 of all attempts are sole payments with a wrong prediction. When both available amounts are trustworthy on every launch, **a payment from a pad without enough energy is a simpler direct challenge**. The integrated test quantifies the accuracy of the predictor.

## Does the hidden cutoff coincide with the energy coordinate?

Now impose [90X's local response premise](hiddenreversal.md) for the payment bits themselves, including at controlled losses. Allow both payments and denote the mean number at a uniform full split by $M$. Suppose a common cutoff $T$ approximates the two lists with expected summed disagreement $D$ over uniform full splits. At each hidden draw the payment lists are subsets of the two affordable regions. The mean area left unused is **exactly** $K-M$. The distance between two unit steps is the distance between their cutoffs. The triangle inequality for the lists gives
$$
 \boxed{\mathbb E(|r-T|+|s-T|)\le K-M+D.}
$$
This is the actual coupling on the same hidden draw. By 90X one may take $D\le1-M+2\sqrt C$ for the sorted random-loss double rate $C$. At $M=1,K=1.02,C=.0001$ the expected total distance is at most .04. With exact threshold lists the bound is equality. Matching marginal histograms alone does not suffice. Two independent uniform numbers have the same distribution and mean absolute difference one third.

There is also a check without deliberately discarding light. Let $p_A(q),p_B(q)$ be individual full-payment probabilities, including doubles, and $\epsilon=\int_0^1(|p_A(q)-q|+|p_B(q)-(1-q)|)\,dq$. By the [one-dimensional transport identity](readybalance-protocol.md), the sum of the distances in mean absolute transport of the laws of $r$ and $s$ from uniform is at most $K-M+\epsilon$. Integrate the discrepancies of their cumulative probabilities against the two affordable regions. This last statement alone says nothing about which particular draw had the reserve.

## Instrument comparison

Prepare a narrowband single photon at angular frequency $\omega$, with $E_0=\hbar\omega$. Supply two separately metered local stores holding fractions $R,1-R$ with $R$ uniform and independent of the photon and switch. Their availability counts toward the wave budget even if the photon experiment makes no use of them. After preparation draw $q$ and choose a passive splitter with squared amplitudes $q,1-q$. Read independent loads with a fixed gate, accounting for all optical paths, extra supplies and stored energy. For independent photonic absorption a sole recorded unit goes to A with probability $q$ given the setting and a success. The predictor independently chooses A with probability $q$. Thus $W=P\int_0^1 2q(1-q)dq=P/3$. The ideal score $P+2W-K$ is $2/3$. The prediction assumes the preloaded stores do not steer or disturb the photon. The comparison is with an objective division of energy at every split. It does not distinguish a quantum photon from a whole classical packet routed with those probabilities.

For a preparation with probabilities $p_0,p_1,p_2$ of zero, one or two photons in the same input mode, use a common collection efficiency $\eta$ after full recovery. In the forecast credit exactly one measured unit overall. For $n$ photons the port counts and missing quanta are multinomial with probabilities $\eta q,\eta(1-q),1-\eta$. This gives every count pattern, including a cross-port coincidence of probability $2p_2\eta^2q(1-q)$. Here $P=p_1\eta+2p_2\eta(1-\eta)$. Two units at one load earn zero. A powered dark mark cannot count as delivered energy. Check background heat, late gates and detector dead time independently.

The individual score is one for a sole credit plus two if wrong, minus the clipped reserve sum. Its range is $[-2,3]$. Use $-2$ for lost records. Reject the joint wave and accounting assumptions only above the sample mean
$$
 .04+5\sqrt{\log(200)/(2\cdot2000)}=.221974\ldots
$$
on 2000 independent attempts. The one-sided risk is .005 provided all upward biases together are bounded by .04. Independently account for reserve error near a cutoff, split fidelity, energy resolution, timing and all unmonitored help. At $(.03,.96,.01)$ and $\eta=.8$ the expected score is .28533, and 20000 forecast runs give power .9959 (standard error .00045). For a pure photon at half efficiency the score is negative.

## Independent checks and decision

Run **python3 -B LocalExchange/readybalance.py** in the [pinned environment](README.md#replay), seed 90025. Finite linear programs optimize all three payment choices at every cell midpoint. For 180 configurations up to eight cells, using boundaries on the grid makes the capacity area exact. Another 850 arbitrary instruction lists passed the two inequalities within $10^{-8}$. Complete photon routing on 350000 draws per model checks the analytic forecast. A controller told the split before loading and an uncounted outside supply both defeat the score, as the [controls](readybalance-control.csv) show.

**Decision.** Near the least reserve, affordability can almost predict the paid answer. The proof assumed the size of a credited payment. The direction from a threshold to the amount still needs a physical premise.
