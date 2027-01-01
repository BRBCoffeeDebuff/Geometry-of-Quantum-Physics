# 81C · Five settings suffice and three cannot

[Index](README.md) · [Prior work and test design](smallmenu-protocol.md) · [Program](smallmenu.py) · [Data](smallmenu-data.csv) · [Sectors](smallmenu-sectors.csv) · [Grid](smallmenu-grid.csv) · [LP](smallmenu-relaxation.csv) · [Trials](smallmenu-trials.csv) · [Design](smallmenu-risk.csv) · [Replay](README.md#replay)

**Five settings suffice. Three cannot work.** The detector prepares two energy stores before it knows which setting we will use. Its wiring assigns each sign to a physical pad. Allow the builder to choose the cheapest fixed wiring. The five cuts shown below still require an average of 1.012225 spare pulses to guarantee every requested payment. This settles a much smaller case than [the twelve-setting test](allpreloads.md). The margin above one shrinks substantially.

![Three curved cuts of quarter area and two diameters force a cost above one even for the cheapest of sixteen inequivalent assignments.](smallmenu.png)

We count maximum local requirements of a hypothetical receiver. Nothing here derives a discrete payment size or says that real qubits contain an arrow. The simpler [single balance](resetprice.md) continues to meet the marginal frequencies with one spare unit. The conventional pure-state calculation is just a squared overlap, followed by a separate specification of the supplying circuit if we want an energy record.

## Why three never suffice

Use [81B's definitions](allpreloads.md). For setting $i$ call the less likely sign rare and its probability $p_i\le1/2$. The demand $D_i$ is $1-p_i$ when rare and $p_i$ otherwise. For any one hidden point assign each setting an independent fair wiring coin, flipped once in the **design**. Averaging over all designs for this point gives the expected sum of the two pad maxima as

$$
 D_{(1)}+\tfrac12 D_{(2)}+\tfrac14 D_{(3)}
$$

with decreasing order. The largest demand is always paid on its side. The next largest adds to the total exactly if on the other side. The smallest contributes only if the first two agree and it differs.

Put $d_i=1/2-p_i$. Replacing every demand by $1/2$ gives $7/8$. The positive deviations have weight at most one, the negative ones at least $1/4$. After averaging over hidden points, the increase for each setting is at most

$$
 d_i[p_i-(1-p_i)/4]=3d_i/8-5d_i^2/4\le9/320 .
$$

Thus **some fixed wiring** costs at most $307/320=.959375$. No independence between potential answers was used. Smaller menus can be padded with repeated questions, then the extras dropped. This argument also rules out arbitrary joint laws with these marginals for three questions.

## Five explicit directions

Take the preparation along $z$. Use two balanced axes along $x,y$ and three axes of height $-1/2$ whose transverse projections have azimuths $0,120,240$ degrees. The corresponding positive probabilities are $1/2,1/2$ and three copies of $1/4$. In the [uniform projected disk](stretchdisk.md), the first two tests cut along diameters. At angular distance $t$ from a tilted axis's azimuth the conditional probability of its rare sign is

$$
 h(t)=\frac{3\cos^2 t}{1+3\cos^2 t}\quad (|t|<\pi/2),\qquad h(t)=0\quad\text{otherwise},
$$

using the principal angular difference. This follows by comparing $\sqrt3 r\cos t$ with $\sqrt{1-r^2}$ for uniform $r^2$. The three rare requirements compare the **same** radius with their cutoffs. They are nested at fixed azimuth.

Divide the circle into twelve 30° sectors. The two diameter signs and the order of the active tilted cuts are fixed on each interior. The three possible probability masses for an active cut on a sector are successive differences of

$$
 H(t)=\frac{t}{2\pi}-\frac{\arctan(\tfrac12\tan t)}{4\pi}
$$

at $0,\pi/6,\pi/3,\pi/2$, with the limiting value $H(\pi/2)=1/8$. Indeed $H'=h/(2\pi)$. Subtract nested masses, starting at $1/12$, to get [every sign word by sector](smallmenu-sectors.csv). For each word add the largest demand on each pad. Exchange of the pad names leaves sixteen assignments. The bit order is the three tilted signs then the two balanced ones, with the first sign's wiring fixed. The two smallest means occur for masks 4 and 9.

The [program](smallmenu.py) certifies the lower bound $1.012$ using rational arithmetic. It brackets $\sqrt3$ between neighboring trillionths by squaring, brackets both arctangents by 120 alternating terms and the next term, and uses Machin's formula for $\pi$. All sixteen means are affine in the three masses, so checking the eight corners of that enclosing box suffices. No search tolerance or statistical confidence enters the conclusion. Letting the wiring change with the old hidden point would instead allow the controller to send every potential requested payment to one pad. The simulation gives about .665 in that broken control.

## The remaining four-setting problem

Allowing arbitrary joint answer tables is too generous. For sign words encoded by integers $1,2,3,4,5,6,8,9,10,12$, give masses $111,149,120,149,120,51,141,99,30,30$ in thousandths, zero elsewhere. The rare marginals are .30, .35, .35 and .45. All eight wirings cost at least 1.02595. This artificial table cannot come from our disk. Each of these rare cuts misses a neighborhood of the center, yet the word zero has no mass. The [related LP](smallmenu-relaxation.csv) is an upper relaxation.

Exploratory differential evolution on genuine disk positions found a four-setting cost near .98389. This provides no global bound. Additional searches on line arrangements, circular cuts and [projected solid angles](https://arxiv.org/abs/2205.12241) motivated the area approach. The [original screen](smallmenu-protocol.md) records the comparison. Neither this search nor counting the possible words settles four.

## A bounded measurement and checks

As in [81B](allpreloads.md), read each preload clipped to $[0,.75]$ before a private setting choice. Sample each balanced question with probability $.5/3.25$, and each tilted question with probability $.75/3.25$. Add 3.25 to the clipped sum on any missed, late, multiple or invalid payment, unreadable launch, or excessive extra work or cross-supply. For each pad its largest demand is at most 3.25 times its witnessing question's probability. The two positive maxima have distinct witnesses. Thus if valid arrivals can undershoot the nominal required preload by at most .01, the mean score is at least $1.012-.02$ before other errors.

Assume independent calibration limits of .004 on geometric effects, .003 on mean clipped readings and .002 in flag probability. An example of the first budget is preparation chord error .001 and at most .0006 radians per axis by the [81A sign bounds](unequalpads.md), multiplying the union error by 1.5. Independently bound credit error, tolerance on actual payment and admitted work to sum to .01. The resulting floor exceeds .978. The uniform common balance has mean clipped sum .9375, at most .947 including the specified meter and flag errors. These are specific hypotheses. The tighter comparison uses the known uniform law of that comparator.

With 325,000 independent launches challenge the sign receiver for mean at most .962 and the uniform controller above .962. The respective bounded-variable Chernoff risks on $[0,4.75]$ are below .000013 and .000041. These are prospective calculations. Keep every launch and count uncertain readings adversely. The design is exploratory and selected for simplicity, with no experimental data.

Run `python3 -B LocalExchange/smallmenu.py` in the [replay environment](README.md#replay), seed 81003. Optional `--search` repeats three exploratory optimization runs. A separate midpoint integral through 120,000 angles agrees with all sixteen means to $4\times10^{-11}$. Direct three-dimensional signs from 400,000 inputs passed .004 absolute tolerance. Each minimum-cost wiring has individual sampling standard error about .00037. The sixteen estimates share inputs.

**Decision.** The minimum is four or five. Resolve the geometric four-setting case before treating five as optimal.
