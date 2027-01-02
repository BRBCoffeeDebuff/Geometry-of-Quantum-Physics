# 87C · A stationary wheel can still remember

[Index](README.md) · [Prior work and test design](stillwheel-protocol.md) · [Program](stillwheel.py) · [Data](stillwheel-data.csv) · [Minimum counts](stillwheel-trials.csv) · [Moves](stillwheel-moves.csv) · [Replay](README.md#replay)

**A wheel that looks freshly prepared can still carry the entire past.** Label each position by a bin and give it a probability. Allow the first setting to move the wheel, sending each position to another of equal probability. The next bin can have the right distribution even conditional on the first click. Yet reversing the move given the command recovers the previous position exactly.

For four bins the minimum rises from [12 positions](feedbackcost.md) to **14**. Across large menus the reversible design still needs only order $m\log m$ positions. It preserves a chosen unequal weighting. Every claim concerns two readings.

![Comparison of the construction, a necessary count and fixed motion. The four-bin wheel has four unit positions at each edge and two singles plus a double in each middle bin.](stillwheel.png)

## Smallest example and necessary count

Use [87B's timing, product target and mass units](feedbackcost.md). A stationary move is a permutation preserving each position's weight. The same bins are read on the same wheel both times. For the four-bin drawing use sixteenths. At cut 1 put one unit from the first bin into every destination. At cut 2 send two singles to each end, one double to each middle bin from the first half. At cut 3 send a single from the last bin to every destination. Match the remaining positions by equal weight. These are three actual permutations. Only the first setting chooses between them.

Each bin $k$ has mass $m$, and the [first-side bound](feedbackcost.md) caps each weight at $r_k=\min(k,m+1-k)$. Now each destination must also contain a subset of total $i$ for **every** cut $i$. These are the positions reached from the first $i$ bins. An all-double bin at $m=4$ fails at cut 1.

For real weights in increasing order, if the current sum is $x<m$, the next piece is at most $\lfloor x\rfloor+1$ or that integer total could never be made. Starting at zero, iterate $x\gets x+\min(x+1,r_k)$ until at least $m$. This integer upper envelope on the sum gives a lower bound on the number of positions in bin $k$. It combines the cap with the [complete partition condition](stillwheel-protocol.md).

The sum of these bounds for $m=2$ through 9 is respectively 4, 8, 14, 19, 26, 33, 42, 48. [Integer matches](stillwheel-trials.csv) attain every one. For each cut the program subtracts all possible destination subsets of the right mass from the prefix inventory by weight, retaining feasible residual inventories. Zero residual guarantees a permutation because the complement has exactly the remaining inventory. The first shortest arrangement tried at eight bins fails at cut 3. The twentieth works. Individual complete partitions alone are insufficient.

## A construction for any menu

Here is a way to make many small pieces near the ends and a few large pieces in the middle. Use scales $s=1,2,4,\ldots$. At scale $s$ remove $2(s-1)$ bins on the left and $2(s-1)+((m+4)\bmod s)$ on the right. Keep the middle interval $I_s$ of length $n_s$ until empty, then take all later lengths zero. The intervals are nested, $n_1=m$, and $n_s$ is divisible by $s$. At a doubling, each end moves in at least $2s$ where the new interval exists, since the remainder modulo $2s$ cannot decrease.

In bin $k$ set $B_s(k)=n_s$ inside $I_s$ and zero elsewhere. Give it $(B_s(k)-B_{2s}(k))/s$ positions of weight $s$. These are nonnegative integers. Their masses telescope to $m$. To make the permutation for cut $i$ we must choose total weight $i$ in **each** destination bin while spending precisely the prefix's stock of each weight.

Let $c_s$ count the prefix bins in $I_s$. Assign a number $A_s(k)$ at each destination inside the interval by rounding $c_s$ up or down to adjacent multiples of $s$, keeping total $n_s c_s$. This is possible because $s$ divides $n_s$. Set $A_s=0$ outside. At the first scale $A_1(k)=i$. At every destination,

$$
 0\le A_s-A_{2s}\le B_s-B_{2s}.
$$

Indeed if $c_{2s}>0$ then $c_s\ge c_{2s}+2s$. Even rounding the former down by less than $s$ and the latter up to the next multiple of $2s$ preserves order, since rounding the former down still reaches any multiple of $s$ below it. The other cases are immediate. Apply the same argument to the suffix counts $n_s-c_s$ and the complementary roundings $B_s-A_s$.

Select $(A_s-A_{2s})/s$ positions of each weight in each bin. The selected mass telescopes to $i$. Across bins the total selected mass at weight $s$ is $n_sc_s-n_{2s}c_{2s}$, exactly the mass of that weight in the prefix. Match equal weights bijectively on the selected side and then on the complement. There is no need to know the next setting.

**Cost.** The total count is $\sum_s(n_s^2-n_{2s}^2)/s$. Each scale costs at most $20m$ positions since $n_s-n_{2s}\le10s$, and there are $O(\log m)$ scales. The first-side bound alone costs order $m\log m$. The minimum seed entropy is $\log_2 m+O(1)$ bits. For the construction let $W$ be the weight seen by an initial draw. Then $\Pr(W<s)=1-(n_s/m)^2\le 10s/m$ at dyadic $s$. Summing the resulting geometric tail for $\log_2(m/W)$ gives bounded mean, and the entropy is $\log_2 m$ plus that mean. A uniform first bin already requires $\log_2 m$ bits.

## Checks and limitations

The independent small search above uses the analytic lower bound to stop at the first match. The general code builds permutations explicitly and verifies bijection, invariant weights, both label masses in every destination for every cut through 64 bins and at 97, 128, 255 and 512. At 128 bins it uses 3,924 positions against a lower bound of 1,772 and 16,384 for fixed evolution. [Moves](stillwheel-moves.csv) show all cuts of the eight-bin construction. Its size need not be optimal. Calculations are integer except entropy and plotting.

For a physical four-bin test reuse [the nine-program certificate](feedbackcost.md#what-could-be-rejected-with-binary-readings), including its error and replication budget. If $e<1/160$, the edge bins still require four positions each. Each middle destination needs subsets with masses near $1/16,2/16,3/16$, each to within $2e$, by taking differences for the second bin. Include the empty subset and the whole bin of mass within $4e$ of $4/16$. These five ranges are disjoint, so at least three positions are needed. Reject at most thirteen states **only** under the calibrated invariant-permutation and ordered-read assumptions. The previous and this interpretation use the same simultaneous event.

There is no new prediction for independent projective measurements. Classical control gives the same tables. Full knowledge of the final position and command still determines the old label. An unchanged marginal law never pays for a fresh independent physical reset. How much of the setting itself must the controller know?
