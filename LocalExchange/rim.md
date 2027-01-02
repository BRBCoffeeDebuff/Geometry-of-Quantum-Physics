# 80P · When the angle limit cannot be attained

[Index](README.md) · [Prior work and test design](rim-protocol.md) · [Program](rim.py) · [Data](rim-data.csv) · [Subregion](rim-grid.csv) · [Bands](rim-bands.csv) · [Protocols](rim-trials.csv) · [Precision](rim-risk.csv) · [Replay](README.md#replay)

**At 45° every fixed finite list of possible turns fails somewhere.** Give the device just one extra degree and a list of seven can work. At 45° it can also work if it is allowed messages that sometimes run very long, even though the average length is finite.

The reason appears near the equator. For a perpendicular preparation the device already has to use every opportunity to reverse the sign. Move the preparation a little off the equator. The quantum answer changes only quadratically. Close to a tangency, the best direction to turn varies too quickly for any fixed number of choices to keep the loss that small.

![Near the equator three choices must miss more opportunities than the quantum law permits. With positive angular slack a regular finite menu suffices.](rim.png)

These statements concern one deliberately restricted task. The device knows the incoming arrow, receives a message from someone who knows the preparation and has to imitate the return probability. It is **given the quantum target**. This is a cost of imitation, with no derivation of the target or reason to postulate a sender in nature.

## The exact question

Let $a$ be a fixed public unit vector. Prepare each pure direction $s$ using the [cosine law](returncost.md) for the hidden arrow $x$. The [80O sender](menucost.md) knows $s,x$, and the receiver can use $x$, a message with at most $M$ values per launch and shared or private coins independent of $s$ given $x$. Require $d(x,x')\le L$ and the final sign along $s$ to have

$$
 \Pr(s\cdot x'<0\mid s)=g(s)=\tfrac12[1-(s\cdot a)^2].
$$

This is the ideal qubit return test following an ignored projective measurement. The conventional derivation sums the two products of transition probabilities. We require no first answer and no other final setting. For the impossibility proof it suffices to require the curve for almost every input.

At fixed $s$, $v=(s\cdot x)^2$ is uniform on $[0,1]$ and the dot product is positive. For $0\le L\le90^\circ$ a negative is possible only if $v<\sin^2 L$. Below 45° the target exceeds that ceiling in an open band. At 45° the ceiling is exactly one half.

## Why finitely many choices fail at equality

For $0<h\le .04$ take preparations uniform on the band $|a\cdot s|\le h$. Write $B$ for a negative last sign. For every $M\ge2$ we will prove

$$
 \Pr(B\mid\text{band})\le\tfrac12-.32\, h^{3/2}/M^2 .
$$

The projection prediction is $1/2-h^2/6$. Choose $h=\min(.04,M^{-4})$. The bound is strictly smaller for every finite $M$. A single choice is already included by allowing a duplicated second choice.

### Count the directions the device cannot reach

It is convenient to start with uniform $s$ on the whole sphere and count band events before dividing by their probability $h$. By [80L](returncost.md), $x$ is then uniform. Given $x$, the variables $v$ and preparation azimuth about $x$ are independent and uniform. Put $k=|a\cdot x|$, also uniform on $[0,1]$. Choose the sign of $a$ facing $x$ when defining coordinates, which does not change the band. In these coordinates the axial cosine of $s$ relative to this signed axis is

$$
 kt+A\cos\phi,\qquad t=\sqrt v,\quad A=\sqrt{1-k^2}\sqrt{1-v}.
$$

It has minimum $u=kt-A$. At fixed $x,v$ denote the fraction of azimuths inside the band by $b$. Conditional on all receiver coins the $M$ available turns cover at most $M\beta/\pi$ in azimuth fraction for negatives, with $\beta=\arccos\sqrt{v/(1-v)}$ for $v<1/2$, by [80N](memoryangle.md). The encoder can pick any of them. The fraction inside the band that cannot give a negative, expressed as a fraction of the **whole** circle, is at least $(b-M\beta/\pi)_+$. This argument permits the directions to vary with $x$ and uses no rotational symmetry of the device.

### Keep only a small region near tangency

Use $d=1/2-v$ in $[0,.025]$ and $-5h\le u\le h$. Here $d$ denotes a scalar deficit, distinct from the angular distance function above. The inverse coordinate and Jacobian are

$$
 k=t u+\sqrt{1-v}\sqrt{1-u^2},\qquad
 J=\frac{\partial k}{\partial u}=t-\frac{\sqrt{1-v}\,u}{\sqrt{1-u^2}}.
$$

Throughout this box $0<k<1$, $J>.65$ and $A=t\sqrt{1-v}\sqrt{1-u^2}-(1-v)u\le .605$. The maximum axial cosine $u+2A=2t\sqrt{1-v}\sqrt{1-u^2}+(2v-1)u$ exceeds $h$. These estimates follow by inserting $.475\le v\le .5$ and $-.2\le u\le .04$.

At angular offset $w$ from the minimum the cosine is $u+A(1-\cos w)$. The inverse offset as a function of rise $z$ has derivative $1/\sqrt{z(2A-z)}$. Integrate from $(-h-u)_+$ to $h-u$. This gives

$$
 \pi b\ge \sqrt{2/A}\,\Delta(u)\ge 1.8\,\Delta(u),
 \qquad \Delta(u)=\sqrt{h-u}-\sqrt{(-h-u)_+}.
$$

Also $\sin\beta=2\sqrt d/\sqrt{1+2d}$, so $\beta\le\tan\beta\le 2.1\sqrt d$. Thus the unavailable fraction of **all launches** within the band that nevertheless have $v<1/2$ is at least

$$
 \frac{.65}{\pi}\int_{-5h}^h\int_0^{.025}
       [1.8\Delta(u)-2.1M\sqrt d]_+\,dd\,du.
$$

The integrand becomes zero before the upper limit since $\Delta^2\le2h$ and $M\ge2$. The inner integral of $(P-Q\sqrt d)_+$ is $P^3/(3Q^2)$. Setting $u=hy$ leaves the constant

$$
 \frac{.65(1.8)^3}{3(2.1)^2\pi}
 \int_{-5}^{1}(\sqrt{1-y}-\sqrt{(-1-y)_+})^3dy > .32 .
$$

For an elementary check the integral equals $2^{7/2}/5+\sqrt2[2(1-r)-2(1-r^5)/5]$ with $r=\sqrt{5-\sqrt{24}}$, by writing $-y=\cosh w$ below $-1$. The constant is .3309245 to seven places. For the strict inequality one may use $r<.32$, $\sqrt2>1.41$ and $\pi<22/7$.

The missing joint mass is therefore at least $.32 h^{5/2}/M^2$. Within the band exactly half the trials have $v<1/2$ since $v$ is uniform for each input. Divide the missing mass by $h$ and subtract it from that half. This proves the bound.

## Two ways the obstruction disappears

**Allow any positive angular slack.** For $45^\circ<L\le90^\circ$ the maximum of the [regular menu](menucost.md) tends to $\sin^2L>1/2$. Choose $M\ge2$ with $B_M(L)\ge1/2$. Use a shared random rotation of the menu about $x$. At each $s$ the chance of a negative option equals $B_M(L)$ by rotational symmetry of the input and menu. There is always a nonnegative option since at least one transverse projection is nonnegative. When a negative is available, select it with probability $g(s)/B_M(L)$, selecting a nonnegative option otherwise. Send its index. Seven options suffice at 46° and 69 at 45.01°. These are sufficient sizes for this construction. They need not be optimal. The same argument at 45° works if a fixed open band $|a\cdot s|<h_0$ is left out, since the largest required rate then lies strictly below one half.

**Allow unbounded message lengths at 45°.** If $v\ge g(s)$ send a stay command. Otherwise $v<1/2$. Choose the first integer $j\ge1$ with $\pi/2^j<\beta$. The nearest of $2^j$ equally spaced turns to the direction directly away from the preparation gives a negative sign. Send its index. A common tangent basis can be fixed measurably with a separate convention at the poles. The success probability is exactly $g(s)$ by uniformity of $v$. This sender explicitly uses the target.

A prefix code sends $j$ ones, a zero and $j$ index bits, with $j=0$ for staying. For $m\ge1$ the event $j>m$ implies $\beta\le\pi/2^m$, so its probability is at most

$$
 \tfrac12-\frac{\cos^2(\pi/2^m)}{1+\cos^2(\pi/2^m)}
 \le\frac{\pi^2}{2\cdot 4^m}.
$$

Since $\Pr(j>0)\le1/2$, the expected length is at most $2+\pi^2/3$ bits, uniformly in $s$. The rule terminates almost surely. The tail bound counts messages only. It supplies no fixed deadline or physical device able to resolve arbitrarily close directions.

## Independent checks and experimental value

Run `python3 -B LocalExchange/rim.py` in the [replay environment](README.md#replay), seed 80016. At $M=3,h=.04$ the two quadratures over the retained region using $k$ and $u$ give .0005056684 and .0005056684 for the normalized unavailable contribution at 512 nodes per axis. The lower sum for the simplified integrand rises from .000116 to .000285 over the reported refinements. The conservative proof uses .0002844444. The discretizations are not independent trials.

With 240,000 vector draws per case the variable code at perpendicular input gave .500950 negative, mean length 3.44 and peak 21 bits. Truncating at $j=2$ gave .447167. At 46° the seven choices gave .500717. The held-out input with $s\cdot a=.17$ gave .485450 and .485683 against .485550. A floating point comparison of the two-choice equality at 60° originally selected three. The script allows $10^{-14}$ in that menu search and the exact formula gives two.

**A weak experiment.** Use a separate preparation randomized uniformly in the stated band with independent launches and a certified 45° maximum. With three choices, $h=.04$, the proven separation is only $1.77778\times10^{-5}$. The preselected midpoint is .4997244444. Reject the model when the negative fraction exceeds that midpoint. Using a total bias allowance of one eighth of the gap and Hoeffding's inequality gives a sufficient **77,712,246,889** trials for each one-sided error probability below .001. Keep unresolved records in the denominator and bound their influence with all preparation, axis, timing, side-channel and readout errors within about 2.22 parts per million. Exact cap control is particularly implausible. This design is impractical. The [one-bit test](menucost.md) is more informative if its assumptions can be established.

**Assessment.** A strict finite resource and a finite mean lead to different mathematical answers. None of these constructions explains the projection law. The next question is how far the arrow must move when a freely chosen last setting tests the whole post-measurement state, even with the preparation fully available.
