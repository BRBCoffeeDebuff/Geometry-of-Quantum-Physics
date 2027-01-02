# 87P · Slow and long are different limits

[Index](README.md) · [Prior work and test design](twoorders-protocol.md) · [Program](twoorders.py) · [Data](twoorders-data.csv) · [Trials](twoorders-trials.csv) · [Replay](README.md#replay)

**A nearly perfect transfer can look steady for thousands of cycles.** At the common half-turn, if even a tiny fraction remains at the center, repeating the same coherent cycle eventually cancels the average drain on the source. The detectors can still exchange action with each other. Exactly complete transfer is exceptional. It repeats forever in the mathematical model with unrestricted stores.

![The mean total and the two individual mean readings have different long-time limits](twoorders.png)

For fixed gains 70/30 and share .10, the first negative total occurs on cycle 4 at $T=32$, cycle 47 at 64 and cycle 885 at 128. At 512 it has still not appeared after 4,096 cycles. These are simulations of reuse, not observed photon arrivals. The duration units are those of the programmed sweep.

## What the two averages measure

Use [87O](twopatterns.md). For $0<q<1$ put $f_i=u_i/q$, $b_i=r_i/q$, $\theta=\arcsin\sqrt q$. The readings in units of $N$ are

$$
 y_{j,i}=f_i\sin^2((2j+1)\theta)-b_i\sin^2(2j\theta).
$$

Both occupation factors have Cesàro mean $1/2$ because $e^{4i\theta}\ne1$. In fact the average of $\sin^2((2j+d)\theta)$ over $0\le j<n$ is

$$
 S_{n,d}=\frac12-\frac{\sin(2n\theta)\cos(2(n-1+d)\theta)}{2n\sin(2\theta)} .
$$

Expand the square and sum a geometric series. The odd case is [Boyer et al., Lemma 2](twoorders-protocol.md). Thus

$$
 L_i=\lim_{n\to\infty}\bar y_{n,i}=\tfrac12(f_i-b_i),
 \qquad |\bar y_{n,i}-L_i|\le
 (f_i+b_i)\min\{1,1/(2n\sin(2\theta))\}.
$$

The source mean is zero since the patterns each sum to one. The *sum* of total gains over $n$ cycles is bounded by $\sin\theta/|\sin 2\theta|$ by summing [87N](twomirrors.md). Individual sums can grow linearly with opposite signs. At $q=0$ all readings vanish. At $q=1$ every cycle has gains $u_i$ and drains one $N$ from the source. A repeated zero phase produces $u_i$ even for imperfect transfer.

For intuition, put $\alpha=\pi/2-\theta$. The total on cycle $j+1$ is $\cos\alpha\cos((4j+1)\alpha)$. When $\alpha$ is small, the sign first flips after about $\pi/(8\sqrt{1-q})$ cycles. No bound uniform up to $q=1$ can force a vanishing average.

## The two limits

Fix a star with distinct branch frequencies and nonzero links throughout the interior. Let $w$ and $h$ label the lowest and highest branches. The center starts below and ends above all of them. In the interior the secular equation

$$
 \lambda-h_{00}-\sum_i |h_{0i}|^2/(\lambda-d_i)=0
$$

is strictly increasing between its poles with one root on either exterior interval. The extremes stay simple also at the endpoints. Compactness gives positive gaps for this draw. Applying the [gapped adiabatic theorem](twoorders-protocol.md) to both extremes gives $u\to e_w$ and $r\to e_h$, where the latter follows by following the initial highest branch to the center. Here $e_i$ are unit intensity vectors. Phases need not converge.

* For each fixed number of cycles take $T\to\infty$ first. The odd occupations approach one and the even occupations zero. Taking the long mean afterwards yields $e_w$.
* Take the long mean first and then let $T$ grow through **imperfect** sweeps. This gives $(e_w-e_h)/2$. For each fixed draw, $U_{00}(T)$ is entire by the bounded time-ordered series, with value 1 at zero, so perfect durations are isolated. The unrestricted second limit could fail if there are arbitrarily late exact zeros. We do not discard that possibility for a fixed draw.

For a continuous share density the exceptional pairs of durations and shares have joint measure zero by Fubini. Thus for almost every duration the second argument works almost surely, and bounded convergence gives the corresponding ensemble limits along those durations with distinct branches almost surely. In the binary uniform case port 1 then goes from the value $p$ in the first order to $p-1/2$ in the second, since the high branch is the other one. These are signed means. At an exact binary tie with equal links the two patterns coincide by symmetry, giving zero long means for imperfect sweeps.

## A finite test

At the primary setting $T=32$, $q=.97611738$, predict $L_1=.354719$ and $L_2=-.354719$. The 256-cycle mean for port 1 was .357476 with mathematical allowance .005506. A fresh central wave of the same shares would give .766355. Zero offsets give the same false alternative. Reject the common half-turn model if the absolute difference from calibrated $L_1$ exceeds **the upper bound on the finite-length allowance plus .004**. For instance certify $q\in[.975,.977]$ and $f_1+b_1\le .88$, which give allowance below .00574 and threshold .00974. Require .002 each for the observed mean and calibrated $L_1$, using independent forward and reverse probes. Include cumulative phase, reset, loss and meter drift. The one record suffices under simultaneous hard bounds. For statistical coverage allocate .05 across all summary bounds. If the interval reaches exact transfer the long-mean comparison is inconclusive. Keep all misses and overflows.

This test consumes 256 forward and 256 reverse legs with stable settings. Initial action above $256N$ in each store is sufficient. The infinite record is a mathematical limit of increasing resource budgets. It would exhaust a finite donating store. The imposed sweep, reset and any replenishment still need a physical work account. Zero net source action alone does not prove zero external work.

## Reproduction and interpretation

Run **python3 -B LocalExchange/twoorders.py**, [87M propagator](sweepagain.py). Direct matrix iteration and the finite sum differ by less than $3\times10^{-12}$ for all valid controls. Projecting numerical matrices to their nearest unitary by polar decomposition shifted entries by less than $8.3\times10^{-13}$. Coarse and refined independent time slices differ from ODE probabilities by at most $1.60\times10^{-6}$ and $10^{-7}$ respectively. At the longest durations refinement stops helping at the numerical floor. The table uses zero for a negative total not reached in the window. Control columns for recentering and zero phase give the counterfactual half-turn prediction.

These results are consequences of conventional coherent rotations. Their physical value is to distinguish a transient from a lasting transfer. Neither the half in the mean nor the ideal unit gain fixes the size of $N$. Next, determine whether an exceptional finite duration could make exact transfer occur on a positive fraction of the original share ensemble.
