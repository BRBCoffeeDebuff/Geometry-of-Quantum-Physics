# A sharp clock allocation and a passive implementation

[Reader](fourlamps.md) · [Checks](fourlamps-check.md) · [Literature and protocol](fourlamps-protocol.md)

## Coherent ceiling

Use the [50V ensemble](paidref-proof.md) with $B>0$ total mean photon number. Fix signed fraction $h$ of the signal area. Denote the signal fraction by $r$. The total count distribution is independent of $r$. Vacuum scores $1/2$. With one photon, 50V gives
$$P_1=\tfrac12+\sqrt{r(1-r)}\,c(h),\qquad c(h)=\frac{\sqrt{1+h}+\sqrt{1-h}}{2}.$$
Every other nonempty sector scores at most one. At $r=1/2$ this upper bound is attained for all $k\ge2$ and $P_1$ is strictly maximal. Consequently the unique optimal allocation within this family is equal division, with
$$P_*(B,h)=1-\tfrac12 e^{-B}\big[1+B(1-c(h))\big].$$
Balanced opposite advances $h=0$ are best. For $B=0$ there is no distinction. With common pure loss before the receiver replace $B$ by $\eta B$.

## Four counters

First sort the balanced signals as in [50T](areacost-proof.md). Use orthogonal modes $R,H,V,A$ for reference, two signal axes and a blank. Let $s,t$ range independently over $\pm1$. Give the mixer rows
$$w_{st}=(1,s,t,st)/2.$$
Summing sign products proves orthogonality. On coherent input $\sqrt{B/2}(R+\sigma H)$, the output amplitude is $\sqrt{B/8}(1+s\sigma)$. Exactly two ports are bright, each of mean $B/2$, and both have $s=\sigma$. Similarly $t=\sigma$ for $V$. An arbitrary common time origin multiplies all amplitudes by one phase. Pick a uniformly random clicked port and report its two signs, with a random pair for none. Ideal on/off measurements give the ceiling $1-e^{-B}/2$. No quantum memory or feedback is needed. This derives an instrument for $h=0$ only.

## What fixed mean does and does not determine

Now assume **total-number block diagonality and the same vacuum probability for every label**. Every vacuum gives the same state, so $P\le1-P_0/2$ for any receiver. The transform attains this for any common number law by sending $k$ photons all in $(R+\sigma H)/\sqrt2$ or $(R+\sigma V)/\sqrt2$. All occupied output modes carry the correct sign in that sector. The occupation superposition is entirely in the two bright modes.

* For classical mixtures of coherent states with random intensity $I$ of mean $B$, common phase twirling and common vacuum probability, Jensen gives $P_0=\mathbb E e^{-I}\ge e^{-B}$. Fluctuations cannot improve on fixed intensity.
* For arbitrary allowed count statistics, $\Pr(K\ge1)\le\min(1,B)$, so $P\le(1+\min(1,B))/2$. Mixing adjacent integer occupations bracketing $B$ attains it. At $B=1$ perfect success forces one photon with certainty. This uses integer occupations as an input premise.
* Drop label-independent vacuum weights and impose only an average budget over labels. Send vacuum for both negative labels, one photon for both positives. At $B=1/2$ a single on/off measurement scores one, violating the common-vacuum ceiling. It changes the encoding. Drop the phase twirl and allow an external reference, and vacuum amplitudes can interfere with other counts. A vacuum probability then need not represent a classical blank event.

An ideal noiseless classical meter could resolve any nonzero bright output. Assigning Poisson counts with the usual action calibration to the same intensities yields the coherent result. No argument here derives the absolute action of a count.
