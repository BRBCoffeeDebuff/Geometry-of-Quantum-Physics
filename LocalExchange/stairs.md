# 62M · Two affordable marks can fail together

[Index](README.md) · [Prior work and test design](stairs-protocol.md) · [Program](stairs.py) · [Data](stairs-data.csv) · [Scaling](stairs-limit.csv) · [Refinement](stairs-steps.csv) · [Replay](README.md#replay)

Put two bits on the first two links. Either can cost 0.34 hopping units with the other free and both will eventually report the passage reliably. Charge 0.34 for each and the conclusion fails. The predicted persistent chance of missing at least one mark is about **1.98%**.

The reason becomes visible if we draw the energy landscape from the far side. At the start, both increases are still ahead. After the first bit, only one remains. Together the two increases create a deeper well. For a long row of equally expensive bits the critical cost **per bit** falls as the inverse cube of the number of bits.

![The joint critical gap decreases faster than the critical gap of the last bit on its own. The scaled critical gap approaches a constant](stairs.png)

## A finite test for any list of costs

Use the half-line with one ready bit per bond $1,\dots,M$. Each crossing flips that bit in either direction. Let $d_j=D_j/J\ge0$ where $J>0$ is the hopping energy. A pulse starts at site zero. A path to site $n$ sets exactly the first $\min(n,M)$ bits, even with backtracking. This follows from parity across each cut and also directly by invariance of the span of those joint basis states. No measurements are made en route. Each site has a single compatible memory string.

Index the first $M$ sites by $i=n+1$. Put $w_i=\sum_{j=i}^M d_j$, the energy still owed. Measured from the bottom of the outgoing band, the form of [62L](step.md) becomes
$$
\sum_{i=1}^\infty |x_i-x_{i-1}|^2-\sum_{i=1}^M w_i|x_i|^2,\qquad x_0=0.
$$
Here $x_1$ is the source. The cheap tail extension in 62L reduces the negative index to that of $L-W$, with $L$ the finite difference matrix ending in diagonal 1 and $W=\operatorname{diag}(w_i)$. Since increments sum to the original coordinates, $(L^{-1})_{ij}=\min(i,j)$. Thus
$$
C_{ij}=\sqrt{w_iw_j}\min(i,j),\qquad
\boxed{\Pr(\text{all set at }t)\to1\quad\Longleftrightarrow\quad
\lambda_{\max}(C)\le1.}
$$
Indeed, conjugating the form by $L^{-1/2}$ gives $I-L^{-1/2}WL^{-1/2}$, whose subtracted matrix has the same eigenvalues as $C$ by exchanging the factors. Count eigenvalues **above** one for the number trapped. Zero costs cause no difficulty. The upper edge cannot trap since the costs are nonnegative. The [constant-tail spectral argument](step.md#why-the-spectral-criterion-gives-the-reading) then gives the asserted probability, including equality. This is the standard [threshold Green matrix](stairs-protocol.md). Its trace $\sum_j j(j+1)d_j/2\le1$ is a quick sufficient test only.

With two equal costs $d$, the determinant at threshold is $(2-2d)(1-d)-1$. Its first zero is $1-1/\sqrt 2=0.292893\ldots$, below either individual limit 1 or 0.381966. At 0.34 the largest eigenvalue of $C$ is 1.16083. The full scalar chain has one trapped mode. Its source weight times its weight on sites 0 and 1 gives the persistent miss probability by 62L.

## Why a cube

For common unit costs let $C_M$ be the matrix above. Its entries contain one factor from the length over which the wave can bend and another from how many bits remain. Summing over sites supplies the third. More precisely $d_{\rm crit}=1/\lambda_{\max}(C_M)$. On the unit square use a constant kernel $(C_M)_{ij}/M^2$ on cells of side $1/M$, ordered from the source. The corresponding integral operator on normalized cell indicators has matrix $C_M/M^3$ and kills their orthogonal complement. The kernels converge uniformly to
$$
\sqrt{1-x}\min(x,y)\sqrt{1-y}.
$$
This gives operator norm convergence by the square integral bound. The limiting norm is positive. Its reciprocal $c$ is the lowest eigenvalue of
$$
-f''=c(1-x)f,\qquad f(0)=0,\quad f'(1)=0,
$$
because $\min(x,y)$ inverts the second derivative with a minus sign and precisely those boundary conditions. Therefore $M^3d_{\rm crit}\to c$ and even the **total** affordable lift $M d_{\rm crit}$ falls as $c/M^2$.

The first root lies between 1 and 15. The unweighted comparison gives $\pi^2/4$ as a lower bound and $9\pi^2/4$ for the second eigenvalue. The trial function $x$ gives 12 as an upper bound on the first. Shooting from unit initial slope gives $c\approx7.83734744$. At 512 the [discrete value](stairs-limit.csv) is 7.79161, 0.584% lower. This is convergence with size, separate from propagation errors.

## What could be measured

Run **python3 -B stairs.py** here. At dimensionless time 60 read both bits on every fresh preparation and score any zero. With gaps $(0.34,0),(0,0.34),(0.34,0.34)$ predicted failure rates are 0.000011, 0.001020 and 0.017855. The short [tail controls](stairs-steps.csv) expose reflection. Explicit propagation of up to four bits agrees with the large scalar chain within $10^{-8}$. The stationary column in the table uses a large finite tail as a bound-state approximation, excluding levels within $10^{-10}$ of the band. No random draws were used.

With the [registered](stairs-protocol.md) 40,000 trials per setting, a union bound on sampling errors above 0.012 is $6e^{-11.52}$. Calibrate hopping, each bit gap, joint read errors, timing and loss to combined bias below 0.003. Reject a finite prediction at absolute error above 0.015. This resolution is marginal for the joint case and does not cleanly separate two uncertain rates. The three-bit example at the same gap has a much larger signal but was outside the primary three settings. It would require its own prospective test.

An ordinary coherent chain with the same site energies predicts the same answer. The model preserves energy because the energy of the wave can decrease as the bits rise. Resetting those bits and stabilizing them against thermal noise are separate costs. This argument concerns simultaneous copies of a passage in one prepared system. It gives no general law for copying information or selecting a branch.
