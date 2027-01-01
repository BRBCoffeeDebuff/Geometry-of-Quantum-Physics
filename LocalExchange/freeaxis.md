# 80Q · How far a freely tested arrow must move

[Index](README.md) · [Prior work and test design](freeaxis-protocol.md) · [Program](freeaxis.py) · [Data](freeaxis-data.csv) · [Disk cuts](freeaxis-cuts.csv) · [Assignments](freeaxis-grid.csv) · [Trials](freeaxis-trials.csv) · [Replay](README.md#replay)

**Even a device that knows the entire preparation must sometimes turn the hidden arrow through more than a right angle.** The least upper limit that works for every preparation, first result and later detector axis is **102.547°** to three decimal places. A device with this much reach can reproduce every required pair in the model. A smaller uniform allowance fails for some preparations.

Why so much? Consider a first result that almost always goes the other way. The few arrows giving the rare answer crowd one edge of the sphere. The second measurement can test any direction, so these arrows must spread out to form a complete new distribution. There are too few near either end of the crowded edge to supply the far side of that distribution with short turns.

![The incoming latitude tail meets the required tail at the least possible angle. Smaller or independent turns give different peak behavior.](freeaxis.png)

The number describes a **worst-case change of a hidden state**. It is neither a typical turn nor a distance in spacetime. The [previous 45° threshold](rim.md) concerned only returning to the input direction, with no required first sign.

## What is being minimized?

Take unit vectors and normalized sphere area $\sigma$. The pure preparation $s$ gives an incoming arrow with density $4(s\cdot x)_+$. Measure $Y=\operatorname{sgn}(a\cdot x)$. Given $s,x,a,Y$, allow any stochastic replacement $x'$, completed before the choice of $b$. The second answer is $Z=\operatorname{sgn}(b\cdot x')$. For each input and first axis minimize the largest required angle up to sets of probability zero, then take the worst case over inputs and axes. We construct one measurable rule for all of them.

Ordinary projectors give $P(Y=y,Z=z)=(1+y\,s\cdot a)(1+yz\,a\cdot b)/4$. For a reported pole $n=ya$ the branch has probability $(1+s\cdot n)/2$. On each nonzero branch, [pure-state hemisphere inversion](../Receivers/hemisphere-proof.md) forces the outgoing density $4(n\cdot x')_+$. Briefly, the sign transform determines the odd measure. At a pure target its variation already uses all the available probability, which fixes the even measure by positivity. This step uses the full family of second axes.

We must therefore couple the incoming distribution restricted to $n\cdot x>0$ with the outgoing cosine distribution. [80K](mandatory.md) forced an independent redraw when the device could not use $s$. Here we make full use of that extra label.

## The edge with too few arrows

Let $\alpha=\arccos(s\cdot n)<\pi$, choose $e$ perpendicular to $n$ toward $s$, and $k$ perpendicular to both. At $\alpha=0$ choose any fixed transverse basis. Write

$$
 x=\cos\lambda\,(\sin\theta\,e+\cos\theta\,n)+\sin\lambda\,k,\quad
 -\pi/2<\lambda<\pi/2,\quad \alpha-\pi/2<\theta<\pi/2 .
$$

The height angle $\lambda$ and longitude $\theta$ are independent on the branch. Their respective densities are

$$
 \frac{2}{\pi}\cos^2\lambda,\qquad
 \frac{\cos(\theta-\alpha)}{1+\cos\alpha}.
$$

This follows by multiplying the area factor $\cos\lambda$ by $s\cdot x$ and normalizing over the allowed interval. In particular, for $0\le l\le\pi/2$,

$$
 H(l)=P(|\lambda|>l)=1-(2l+\sin 2l)/\pi .
$$

As $\alpha$ approaches $\pi$, longitude tends uniformly to $\pi/2$. In the limit $x=\cos\lambda\,e+\sin\lambda\,k$. No actual trial is conditioned on an impossible result. A universal angular cap must hold for the limiting distribution as well. For example, replacing $x$ by this limiting arrow changes its angle to any $x'$ by at most $\pi-\alpha$. Equivalently, limiting couplings exist by compactness and a closed angular constraint survives weak convergence.

The outgoing arrow has coordinates $(U,V,W)$ along $(e,k,n)$ where $(U,V)$ is a uniform unit disk and $W=\sqrt{1-U^2-V^2}$. To stay within $L=\arccos(-c)$ for $0\le c\le1$ we require $x\cdot x'\ge-c$. In the limit the best sign of $\lambda$ agrees with $V$. For $U<0$, the best dot product $U\cos l+|V|\sin l$ increases with $l=|\lambda|$. Thus disk points with

$$
 U\cos l+|V|\sin l<-c
$$

require $|\lambda|>l$. Denote their area fraction by $Q_c(l)$. If $l\ge\arccos c$ it is zero. Otherwise rotation in the upper half disk gives

$$
 Q_c(l)=\frac{2}{\pi}\int_c^{\cos l}(\sqrt{1-z^2}-z\tan l)\,dz
 =\frac{\pi/2-l-\arcsin c-c\sqrt{1-c^2}+c^2\tan l}{\pi}.
$$

Every admissible universal cap must have $Q_c(l)\le H(l)$ at every latitude. At 90° take $l=60^\circ$. The required fraction is $1/6$, yet only .057669 of the arrows can supply it. This also rules out all smaller angles.

## Why this necessary condition suffices even away from the edge

For a disk draw let $R$ be the smallest $l$ with $U\cos l+|V|\sin l\ge-c$, taking $R=0$ if $U\ge-c$. Its tail is precisely $Q_c$. By monotone quantile coupling we can match $R\le|\lambda|$ almost surely whenever $Q_c\le H$. Use the sign of $\lambda$ for $V$. That sign is fair and independent of $|\lambda|,\theta$. This realizes the right disk law and obeys the cap on the edge.

For any actual longitude use this same construction, and reflect $U$ if $\theta<0$. Since $\theta$ was independent of the latitude and the new coins, the disk is still uniform conditional on $\theta$. With $U$ denoting the pre-reflection value the dot product is

$$
 \cos\lambda\,\bigl(|\sin\theta| U+\cos\theta\, W\bigr)
   +|\sin\lambda|\,|V|.
$$

For negative $U$ it is at least the edge value. For nonnegative $U$ it is nonnegative. This proves sufficiency over the entire preparation range. The construction sacrifices typical displacement to limit the worst case. For $s=n$ it is simpler to leave the arrow unchanged.

For an explicit sampler, $p=H(|\lambda|)$ is uniform. If $p\ge Q_c(0)$ draw uniformly from $U\ge-c$ in the upper half disk. Otherwise solve $Q_c(r)=p$. At this positive threshold take

$$
 U=-c\cos r-w\sin r,\qquad |V|=-c\sin r+w\cos r .
$$

The Jacobian in $(r,w)$ has magnitude $w$. Thus draw $w^2$ uniformly on $[c^2\tan^2r,1-c^2]$. Apply the sign and reflection rules above. This samples the conditional disk coordinates including the atom at $R=0$.

## Finding the sharp angle

On the active interval the discrepancy $\pi(Q_c-H)$ equals

$$
 l-\pi/2+\sin 2l-\arcsin c-c\sqrt{1-c^2}+c^2\tan l.
$$

Its derivative is $4\cos^2 l-1+c^2/\cos^2 l$. The endpoints have nonpositive discrepancy. For $0<c<1/4$ the sole interior local maximum occurs at

$$
 l_c=\arccos\sqrt{\frac{1+\sqrt{1-16c^2}}8}.
$$

The other root gives a minimum. At $c=1/4$ the derivative is nonnegative. The local maximum decreases strictly with $c$ since $\partial_c(\pi Q_c)=-2\sqrt{1-c^2}+2c\tan l<0$ in the active interval. Thus exactly one root of $Q_c(l_c)=H(l_c)$ lies between zero and $1/4$. It is $c_*=.217235785526\ldots$, with $l_*=64.387806^\circ$. Both fractions there equal .03642408. The least uniform cap is

$$
 \boxed{L_*=\arccos(-c_*)=102.546729^\circ\ \text{approximately}.}
$$

It is attained as a uniform bound. Its necessity comes from increasingly rare branches. In particular at a nonzero separation $\alpha$ the limiting argument already implies a lower bound $L_*-(\pi-\alpha)$ for that branch by moving it to the edge. No claim of optimality for each separate input is needed.

## Numerical challenges and limitations

Run `python3 -B LocalExchange/freeaxis.py` in the [replay environment](README.md#replay), seed 80017. Vertical disk slices check the rotated area formula to $10^{-10}$. A completely separate matching uses direct vector dot products, semicircle quantiles and scrambled disk points, searching for a matching with zero forbidden pairs. The discrete answer moved from 106.37° at 64 points to 103.04° at 1,024. Those are finite-grid values, with no estimate of continuum error from the bisection tolerance alone.

The conditional trials used 210,000 draws per case. At the reserved 137° separation in a rotated frame the bounded construction gave maximum second-sign probability error .002083 or less. Retaining one transverse component and matching longitude ranks also passed these sign tests but required turns up to 136.27°. Leaving the arrow unchanged gave an error of .5. At 179° the bounded construction reached 102.5465° and independent redraw reached 179.05°. The first branch at this last setting occurs only about 76 times per million launches. Direct conditional simulation greatly oversamples it. Rows at 180° describe the mathematical limit alone.

An early scratch simulation reversed the truncated longitude weights while preserving the interval. This passed the final sign checks, which are insensitive to that error. The corrected sampling verifies pointwise that $\sin(\theta-\alpha)=-1+(1+\cos\alpha)p$ for a uniform $p$ and separately checks its mean. A sparse matching routine was also replaced by an equivalent dense assignment for replay speed. Only corrected runs supply the tables.

**Assessment.** The geometry identifies a sharp conditional cost of imitating two projections with unlimited label knowledge. The model still assumes a pure cosine law, a sign detector, accessible preparation information and a mechanism for the update. Conventional projectors remain shorter. No finite selection of measurements is claimed to determine this entire distribution. Next seek a finite falsification test for the more modest 90° restriction, retaining the first-branch probability and all failed launches.
