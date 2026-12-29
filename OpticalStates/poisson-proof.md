# 39F · Two positive contributions suffice for an upper bound

[Reader](poisson.md) · [Screen](poisson-protocol.md) · [Checks](poisson-check.md)

## The exact records

Use [39B units](chirp-proof.md), a matched pitch scan $r=-1/4+t/(2T)$, $T=F/g^2$, $F=\log(2)/(2\pi)$, $g=1/128$, receiver momentum initially zero. The two separate instruments measure $k\ge1/2$ after the sweep and incoming photon number $n\ge3$ before any sweep. Use a single optical mode and the same preparation law in each arm. Write $r_n$ for the receiver hit probability at input number $n$, distinct from the control $r(t)$.

The exchange preserves total photon number plus receiver momentum. For fixed input $n$, label the joint state by $k\le n$ with remaining photon number $n-k$. In the phase-following frame, subtracting an input-sector scalar, its diagonal is $k(k-1)-2r(t)k$ and the $k\to k+1$ link is $-g\sqrt{n-k}$. The measured event sums **all** $k\ge1$. A single photon can transfer no more than one step, while several can. Vacuum gives $r_0=0$ because $k\le0$, even if the receiver goes backward. The full dynamics is the direct sum of the sector evolutions. The [ordered path argument](band-proof.md#step-4-remove-the-cutoff) applies at each finite $n$.

Both effects commute with the conserved sum. Therefore cross terms between different incoming numbers vanish with this initial receiver and these readouts. A coherent state of mean $u=|\alpha|^2$ has Poisson weights $p_n(u)=e^{-u}u^n/n!$ and contrast
$$
D(u)=\sum_{n\ge0}c_np_n(u),\qquad c_n=r_n-\mathbf1_{n\ge3}.
$$
A mixture, with arbitrary phase, brightness and correlations, has contrast $\int D(|\alpha|^2)d\mu(\alpha)$. Thus its supremum equals the supremum for one coherent state. This is [Kovtoniuk et al., Eq. (5)](https://arxiv.org/pdf/2310.14263#page=3). The same records cannot detect coherences of a state with these number statistics. Positivity of the coherent-state measure is a sufficient condition for our inequality. Satisfying it does not imply that such a measure exists.

## A calibration-only theorem

Suppose $r_0=0$, $r_1\le a$, $r_2\le b$, with $a,b>0$. The monitor is ideal. For every $n\ge3$ one has $c_n\le0$ by the normalization of a binary probability. Hence
$$
D(u)\le e^{-u}(a u+b u^2/2)\le C(a,b),
\qquad
C(a,b)=e^{-u_*}(a u_*+b u_*^2/2),
\quad u_*=\frac{b-a+\sqrt{a^2+b^2}}{b}.
$$
Indeed differentiation leaves a quadratic $a+(b-a)u-bu^2/2$ with one positive root. This bound is sharp with **only** these sector constraints for $a,b\le1$. A number-diagonal binary effect with responses $(0,a,b,1,1,\ldots)$ attains it on a coherent pulse with mean $u_*$. There is no claim that this auxiliary effect is the swept receiver.

Apply this with $0.48\le r_1\le0.50$ and $r_2\le0.85$. Then the entire mixture class has $D\le0.38126035$ rounded up. An ideal one-photon preparation has $D=r_1\ge0.48$. With $b=1$ the less informative limit is 0.419982 rounded up. That leaves a gap in ideal probabilities but insufficient margin against two adverse errors of 0.04. This failure concerns a common cut fixed for that calibration interval.

The light model and the receiver model matter separately. A continuous wave plus the [classical canonical receiver](bright-proof.md) has a different exclusion. A coherent state in a quantized device has number fluctuations even at fixed coherent amplitude. The classical Hamiltonian energy threshold cannot be applied to the mean of that state as if every realization shared that energy.

## Checking the particular sweep

No truncation of the incident brightness is required. For given $r_0,\ldots,r_K$, $K\ge2$, complete the unknown $c_n$ by either $-1$ or $0$, giving
$$
L_K(u)=\sum_{n=0}^K r_n p_n(u)-\Pr_u(n\ge3),\qquad
U_K(u)=L_K(u)+\Pr_u(n>K).
$$
These sandwich $D$ pointwise. For both completions the second derivative is the expectation of $c_{n+2}-2c_{n+1}+c_n$, bounded in absolute value by four. This follows by differentiating the absolutely convergent series twice with the continuous extension at zero. On a grid of step $h$ the linear interpolation remainder is at most $h^2/2$. Beyond $u=6$ even $e^{-u}(u+u^2/2)$ decreases from $24e^{-6}$, below the measured numerical maximum of $L_K$ for the reported primary sweep. Thus the maximum sampled lower endpoint and the maximum sampled upper endpoint plus $h^2/2$ bound the supremum **conditional on the sector values**, with the exterior included.

With the [computed $K=12$ inputs](poisson-data.csv) the [bracket](poisson-bounds.csv) at $h=0.00005$ is approximately $[0.3428137238,0.3428137313]$, near $u=1.4694$. The grid and occupation uncertainty have analytic bounds. The floating-point values for $r_n$ have numerical cross-checks, without a rigorous interval certificate. Uniform absolute sector error $\epsilon$ would move either endpoint by at most $\epsilon$ because the Poisson weights sum to one.

The two-level illustration uses the known Landau–Zener formula with coupling $g\sqrt n$. In this pair model the long-passage response is $1-2^{-n}$, hence the coherent response is $1-e^{-u/2}$. This comparison does not assume a uniform two-state approximation for arbitrarily large occupations. The primary bound needs no two-state dynamics.

## Direct comparator

If the monitor can distinguish exactly one photon, use that event alone. A coherent state scores $ue^{-u}\le1/e$ with equality at one. Averaging cannot increase the maximum. An ideal single photon scores one. This is [Rivas and Luis, Eq. (3.5)](https://arxiv.org/pdf/0809.3034#page=4). More generally both of our effects are number diagonal. Given an ideal full number readout one can sample the two binary laws by classical randomization with calibrated probabilities $r_n$ and the known threshold. Thus these statistics alone do not require a new geometry of optical preparations.
