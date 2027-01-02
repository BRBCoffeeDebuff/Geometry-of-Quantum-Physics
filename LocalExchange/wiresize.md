# 87E · One wire, two different costs

[Index](README.md) · [Prior work and test design](wiresize-protocol.md) · [Program](wiresize.py) · [Data](wiresize-data.csv) · [Codes](wiresize-trials.csv) · [Optimization](wiresize-fit.csv) · [Control](wiresize-control.csv) · [Wire](wiresize-signal.csv) · [Replay](README.md#replay)

**The useful bit is expensive to read.** A splitter has seven settings, from one eighth to seven eighths. Return one extra bit to the wave that chooses the next click. Telling it whether the dial is high or low reduces the minimum number of starting positions from 64 to 58. Telling it whether the mark is odd or even reduces the count to **40**. Both messages fit down one wire. Only the second encoder must resolve every neighboring pair.

![High or low versus parity of an eighth. The parity code approaches half the starting states, while the coarse code loses its advantage.](wiresize.png)

## What the wire knows

Use the two-launch experiment of [87B](feedbackcost.md). Before the second setting is chosen, allow the seed update to use the first binary label and one of $L$ messages $f(i)$, a fixed function of the first cut $i$ alone. Allow arbitrary processing and merging. The readouts remain ordered. Require the product law of independent projective port measurements, equivalently of fresh classical ranks. We count initial discrete randomness. We grant the encoder, timing and arbitrary maps.

## A constraint from repeating the same message

Measure mass in units $1/m^2$. For each message, mark its cuts on the line from 0 to $m$ and add both endpoints. These marks partition the $m$ bins into intervals. Let $d_k$ be the **shortest** interval containing bin $k$ across all messages used.

For consecutive marked cuts $a<b$, take the difference of first A probabilities at those cuts **together with** the same second-bin event. The latter is obtained by differencing in the second setting. The update sees the same label and message in both terms. Hence the first bins $a+1,\ldots,b$ must supply mass $b-a$ to each next bin by that same A update. For the initial interval just use A at the first mark. For the final interval use B at the last mark. Thus every atom of first bin $k$ has weight at most $d_k$ even if the A and B updates differ.

There is a useful converse for constructing examples. If for each message one can split **each** interval into $m$ piles of its length by weight, send each atom to its pile number using just the message. Adding the piles over a prefix or suffix gives all required probabilities. This uses no click access.

## Exact one-bit minimum

For $1\le k<m$, upper bound $d_k$ by the gap from cut $k$ back to its preceding mark of the same message, using zero if needed. These gaps sum to the sum of the last indices of the messages. Add $d_m=1$. Thus for two messages the total is at most $(m-1)+(m-2)+1=2m-2$. Both end bins have cap one, so the interior average cap is at most two.

Bin $k$ needs at least $\lceil m/d_k\rceil$ positions. For even $m$, convexity of $m/x$ bounds the interior sum below by $(m-2)m/2$. For odd $m$, the integer inequality
$$
 \lceil m/d\rceil \ge \lceil m/2\rceil-\lfloor m/2\rfloor(d-2)
$$
holds with equality at 1 and 2 and right side at most 1 thereafter. Therefore the least total is

$$
 K(m,2)=2m+(m-2)\lceil m/2\rceil .
$$

To attain it, alternate messages. Divide the two end bins into unit pieces. Split each interior bin into doubles and a single if needed. Every interval of either message has length one at an end or length two. Doubles and pairs of singles exactly fill its piles. For two bins there is only one setting and four positions suffice.

For a contiguous division after cut $b$, only bin $b+1$ can have weights above one. Its cap is $r=\min(b+1,m-b)$. Use as many pieces of size $r$ as possible and one remainder if needed. The other bins are entirely singles, so in any interval containing that bin put its pieces in separate piles and complete them with singles. All other intervals are trivial. The best contiguous cost for $m\ge3$ is $m(m-1)+\lceil m/\lceil m/2\rceil\rceil$, i.e. $m(m-1)+2$. An arbitrary number of monotone contiguous groups leaves at least $m-L+1$ all-single bins.

## Scaling for more messages

For $1\le L\le m-1$ the same last-index bound gives $\sum_k d_k\le Lm$. The first-side cap from [87B](feedbackcost.md) also applies. Hence $K$ is at least $m^2/L$ by convexity, and at least order $m\log m$ by the edge bound. A uniform first bin and an atom weight cap $d_k/m^2$ imply seed entropy at least $2\log_2m-\log_2 L$ by averaging the logarithm and applying Jensen.

For the upper bound take $R$ the largest power of two at most $L$ and send $i\bmod R$. Every full gap has length $R$, the shorter ones touch the ends, and $d_k=\min(k,m+1-k,R)$. Split the mass $m$ in each bin greedily into powers of two at most $d_k$. Whole pieces of the largest allowed power cost at most $2m/d_k$ per bin. The remainder needs at most $1+\log_2 R$ pieces. In a full gap pack largest first. All remaining capacities are multiples of the next piece, so it fits. In a short end gap use [87B's outer-end argument](feedbackcost.md). This establishes

$$
 K(m,L)=\Theta(m^2/L+m\log m).
$$

The optimal entropy is $2\log_2m-\log_2 L+O(1)$ bits. To check the upper bound let $D$ be the largest power of two at most $d_k$. For an atom picked by weight in that bin, the average of $\log_2(D/W)$ is bounded by $(D/m)\sum_{j\ge1}j2^{-j}\le2$ because the remainder has at most one piece of each smaller power. Average over $k$. Moving from $D$ to $d_k$ costs less than one bit, from $R$ to $L$ less than one, and the edge penalty is at most $(2/m)\sum_{k=1}^R\log_2(R/k)$, bounded by the integral. The constant in the state count is not optimized for general $L$.

## Failed control, numerical checks and a small experiment

The [enumeration](wiresize-trials.csv) tested all binary codes through 12 bins up to relabeling, using the atom bound. Independent [real-mass optimization](wiresize-fit.csv) allowed each seed a separate later rank for each message and label on all codes for three and four bins. Zero solver gaps, zero reported constraint residual. Direct integer checks for every $L$ through 24 bins and selected larger menus up to 97 gave zero error in every binary probability. Feeding a coarse bit to the unchanged alternating controller gives a worst error .0625 at eight bins even after trying both names of the bit.

A low-cost bench check concerns that **specific** controller. After inspecting the controls we selected settings $(1/8,1/2)$ for fresh validation with the fixed wiring in the [signal table](wiresize-signal.csv). The ordinary decoder receives 1. AA has probability $1/16$. Force the bit to 0 without touching the splitter. AA now has probability zero. This is a prediction of the programmed table, also obtainable with classical electronics. Use 5,000 independent starts per arm, randomize arm, count every trigger and allow .003 independently calibrated bias in each rate, including bad records and gain error. Reject equal underlying rates if the ordinary-minus-forced difference exceeds .006 plus $\sqrt{\ln(100)/5000}$ by one-sided Hoeffding at .01. With the proposed gap this has power above .99 even after opposing biases. Use only this comparison for validation. The enumeration selected the settings and supplies no experimental evidence. A null at the calibrated precision challenges the wiring and preparation.

**Decision.** Sending little information about the dial may demand a very sensitive meter. A bit chosen using the seed, arbitrary analog gain transmission, or a new noise source changes the hypotheses. The next question is whether a finite setting message can overcome the smooth-dimension limit when gains range continuously.
