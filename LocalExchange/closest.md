# 63Q · Equal shortest distances give unequal decisions

[Index](README.md) · [Prior work and test design](closest-protocol.md) · [Program](closest.py) · [Data](closest-data.csv) · [Refinement](closest-steps.csv) · [Overlap curves](closest-series.csv) · [Replay](README.md#replay)

**The closest two waves can be made by sliding them in time is insufficient to predict the result of comparing them.** This rules out one concrete version of the project's time-distance hypothesis.

Start with the same light in two bands. In experiment A reverse the high band. In experiment B turn the phase in the middle half of each band. We choose B's turn so that the two changes have *exactly* the same minimum waveform distance, with the entire power spectrum fixed. In each experiment the reader must distinguish the original from the changed pulse, with two independent copies, equal odds and no clock synchronized to the launch.

![Two overlap curves have the same maximum. The best allowed decisions are 50% and 71.81%](closest.png)

In A no allowed measurement can beat 50%. In B even two ordinary timestamps reveal a change. The optimal joint measurement scores about 71.81%. These conclusions use conventional quantum predictions. There is no observation of new physics.

## The proposed distance and the counterexample

Use unit-normalized scalar pulses and allow a relative delay $v$ and a constant phase $\gamma$. With $S_v z(t)=z(t-v)$ define
$$
d(y,z)^2=\min_{v,\gamma}\|y-e^{i\gamma}S_v z\|^2=2-2M,\qquad
M=\max_v|\langle y,S_v z\rangle|.
$$
The projective angle minimized over translations is $\arccos M$. On $n$ identical product copies with one common shift the maximum match is $M^n$. Thus replacing the chord by that angle or computing the minimum on the whole product train cannot repair this comparison.

Use width units as in [63N](twobands.md). Let the reference have constant amplitude $1/\sqrt2$ in bands $[0,1]$ and $[r,r+1]$ above a positive carrier, $r\ge2$. Keep the same amplitude magnitude in both tests. Write $\operatorname{sinc}x=\sin(x)/x$.

* **A.** Multiply the second band by $-1$. The absolute overlap at shift $v$ is $|\operatorname{sinc}(v/2)\sin(rv/2)|$. Its maximum $M$ is at some $0<v<\pi/r$ or its negative. On the first rising half of the sine the logarithmic derivative is
$$
(r/2)\cot(rv/2)+\tfrac12\cot(v/2)-1/v .
$$
It decreases strictly from positive to negative since $\sin(v/2)<v/2$. After $\pi/r$ the decreasing sinc envelope bounds the product until the first sinc zero. Subsequent lobes are bounded by $1/\pi$. In particular $1>M\ge\operatorname{sinc}(\pi/(2r))\ge2\sqrt2/\pi$.
* **B.** Inside each band multiply the central half by $e^{i\alpha}$, with $\alpha=2\arccos M$. This uses just the distance result from A. In either band centered about zero, the changed and unchanged parts are each reflection symmetric with length $1/2$. Their integrals against the translation phase are therefore real numbers $b(v),a(v)$ of magnitude at most $1/2$. Both equal $1/2$ at zero. Since $0<\alpha<\pi/2$,
$$
|a(v)+e^{i\alpha}b(v)|^2\le (1+\cos\alpha)/2=M^2.
$$
Combining the two bands multiplies the magnitude by $|\cos(rv/2)|$. The bound is reached at zero. The best match in B is exactly $M$.

For $r=2$, $M=0.9080106162$ and $\alpha=0.86457101$ radians. A's best delay has magnitude 1.44648. One can shift and rephase the changed pulse in advance to put its maximum at zero with positive real overlap in both tests. No invariant decision changes.

## What a reader can see

In A, two copies are blind by the [disjoint total-frequency intervals](twobands.md) since $r\ge2$. In B use just $Z=\cos[(t_2-t_1)/4]$, with calibrated spacing subtracted. Its expectation is the squared modulus of the amplitude autocorrelation at a quarter width. Within either band there are three overlapping quarter intervals. For A and the original pulse the phase differences are all zero. In B the three relative factors are $e^{i\alpha},1,e^{-i\alpha}$. Thus
$$
\mathbb E_{\rm original}Z=\mathbb E_A Z=9/16,\qquad
\mathbb E_B Z=[(1+2\cos\alpha)/4]^2=(M^2-1/4)^2<9/16.
$$
The observable already proves strict separation. Absolute launch time cancels. The result also holds as a product of ordinary normalized optical powers.

## The geometry that survives

For any two pure waves with the same compactly supported spectral power $p=|Y|^2=|Z_{\rm wave}|^2$, set $c=\bar Y Z_{\rm wave}$, where $Z_{\rm wave}$ denotes the second spectral amplitude. With $n$ copies write $p_n=p^{*n}$ and $c_n=c^{*n}$ for convolutions. The largest difference of probabilities over invariant tests is
$$
V_n=\int\sqrt{p_n(E)^2-|c_n(E)|^2}\,dE,\qquad
P_{\rm best}=(1+V_n)/2 .
$$
Indeed at total frequency $E$ the two vectors have common squared norm $p_n(E)$ and inner product $c_n(E)$ by integration over the remaining coordinates. Diagonalize their difference of outer products on their two-dimensional span as in [63N](twobands.md), choosing the positive spectral projection measurably at each $E$. This supplies the optimum over invariant mathematical effects, with no assertion of simple hardware. The formula keeps an angle **at every total frequency** and weights by the common spectral probability.

In fact the closest-match bound $V_n\le\sqrt{1-M^{2n}}$ is **strict** for every finite $n$ unless these equal-spectrum, bounded-band waves are translates up to phase. To see this first align the second wave so $\int c=M>0$. The maximum exists and is positive by continuity, Fourier uniqueness and decay at infinity. Alignment leaves the invariant score unchanged. Average the strictly concave function $z\mapsto\sqrt{1-|z|^2}$ on the complex unit disk using probability $p_n\,dE$ and argument $c_n/p_n$. Its mean argument is $M^n$. Equality requires $c_n=M^n p_n$ almost everywhere. Taking Fourier transforms gives
$$
\widehat c(t)^n=M^n \widehat p(t)^n .
$$
Near zero the continuous ratio has the unique branch $\widehat c/\widehat p=M$ fixed by its value at zero. Bounded spectral support gives entire transforms, so the equality extends everywhere. Thus $c=Mp$ and $|c|=p$ forces $M=1$. This proves strictness without assuming the apparatus can measure absolute time.

## Checks and costs

Run **python3 -B closest.py** here. A first implementation used the full separation in the sine argument instead of half. The independent integration over eight quarter bands failed the match check. The corrected expression passes to $10^{-8}$ including [held-out separations](closest-data.csv) 2.5 and 3. The [overlap curves](closest-series.csv) use the individual subbands. The optimal scores use integrals of convolutions of these rectangular bands, piecewise linear before the square root. A separate lattice calculation at 4,096 tones per band agrees within $10^{-3}$. At separation 2 it gives $V_B=0.436200$ compared with $0.436202$ by integration. The [independent time calculation](closest-steps.csv) includes all tails in its norm accounting. Extending the half-window from 32 to 8,192 reduces the primary timing discrepancy from 0.0124 to 0.000032. A common shift of 11.2 and halving the time step change the refined means by less than $10^{-8}$. Without the restriction on the reader, the original and the unshifted A are orthogonal, allowing perfect discrimination with an aligned coherent projector. This breaks the clock assumption.

### A check on the reported percentage using only integers and fractions

Run **python3 -B LocalExchange/checks/closest_bound.py** from the repository root. The [standalone certificate](checks/closest_bound.py) brackets the maximum at $r=2$ by checking the derivative signs with alternating Taylor bounds. It gives $0.908010616213<M<0.908010616215$. It then verifies
$$
0.718099<P_{\rm best,B}<0.718103 .
$$
Here is why the numerical bounds are rigorous. In B the two bands have the same internal phase profile. The three disjoint total intervals therefore have identical conditional calculations after removing their weights $1/4,1/2,1/4$. Work on one unit band divided into four quarters with phase labels $(0,1,1,0)$. At each quarter knot $j/4$ of the two-copy total let $a_i$ count ordered pairs of quarter indices $k,l=0,\ldots,3$ with $k+l+1=j$ and sum of phase labels $i$. Between knots interpolate these three counts linearly, because the convolution of two equal rectangles is triangular. Thus $p_2=\sum a_i/4$ and with $z=e^{i\alpha}$ we have $c_2=(a_0+a_1z+a_2z^2)/4$.

The squared integrand times 16 is $\sum_{i,j}a_i a_j[1-\cos((i-j)\alpha)]$. The three possible losses are $0,1-u,2(1-u^2)$ where $u=2M^2-1$ lies between zero and one. They decrease with $M$. Use the enclosing endpoints and round outwards. On each small subinterval with endpoint count vectors $v,w$, this quadratic is a convex combination with weights $(1-t)^2,2t(1-t),t^2$ of the three bilinear evaluations on $(v,v),(v,w),(w,w)$. Their minimum and maximum therefore bracket it everywhere. Apply integer square-root bounds and sum the rectangles on 100,000 subdivisions per quarter. The last rational comparisons in the program verify the displayed interval before decimal printing.

### Laboratory comparison

For a prospective test, prepare the three phase patterns with equal power spectra at $r=2$. Use repeated pairs with shared unobserved origin. Independently check their full complex spectra with a reference during calibration, then isolate the timing apparatus from it. The ideal three means are **0.5625, 0.5625, 0.33003**. Include phase and delay errors, imperfect matching, clock skew, pairing, losses and multiple detections in an absolute bias budget of 0.01 per mean. Score invalid pairs zero. At 10,000 independent pairs per pattern, reject any discrepancy above 0.06 at family sampling risk at most $6e^{-12.5}$. A measured difference alone cannot exclude a discontinuous distance rule under imperfect matching without a bound on its sensitivity. The exact counterexample is mathematical.

This eliminates a scalar minimum as a complete description of this discrimination experiment. It does not eliminate a variational description of propagation. The replacement still assumes complex amplitudes, product preparations and quantum probabilities, including how the frequency sectors are weighted. Testing the last input is more informative than naming the integral a new distance.
