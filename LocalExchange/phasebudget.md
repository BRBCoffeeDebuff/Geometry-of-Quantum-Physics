# 91K · A speed limit for independent phase programs

[Index](README.md) · [Prior work and test design](phasebudget-protocol.md) · [Program](phasebudget.py) · [Data](phasebudget-data.csv) · [Programs](phasebudget-mesh.csv) · [Boundary checks](phasebudget-ends.csv) · [Controls](phasebudget-random.csv) · [Power](phasebudget-power.csv) · [Replay](README.md#replay)

**Four sign patterns beat the fastest four harmonics under the same relative speed limit.** In [91J](manyflashes.md) the fourth pattern changed phase three times as fast as the basic clock. Give every pair the same maximum relative rate of one cycle per second. Allow enough brightness to deliver the whole signal in .60 seconds. The best four harmonics now need 2.40 seconds. Four independent programs can finish in 2.10.

The general limit is simple. Even with arbitrarily bright flashes, $m$ perfectly distinguishable patterns need at least $(m-1)/2$ seconds. At the limit the light must come in $m$ equal flashes spaced half a second apart. After removing physically irrelevant phases the signs must form a real Hadamard matrix. Such matrices exist, for example, for every power of two. No assumption about their existence in other dimensions is needed.

![Independent controls of four phase patterns and a comparison with the best harmonic clock](phasebudget.png)

## A counterexample with finite brightness

Use four illuminated intervals, each .15 seconds long, with a .50 second dark transition between adjacent intervals. Each signal is one row of the table. A minus sign reverses the phase of the illuminated wave.

| Signal | First | Second | Third | Fourth |
|---|---:|---:|---:|---:|
| 1 | + | + | + | + |
| 2 | + | − | + | − |
| 3 | + | + | − | − |
| 4 | + | − | − | + |

During each gap advance the phase of every changing sign by half a cycle in the **same** direction, and leave the others fixed. No pair changes relative phase by more than one cycle per second. Any two rows agree twice and disagree twice. Thus the four temporal modes are orthogonal. The familiar [Hadamard receiver](phasebudget-protocol.md) recovers the input index with certainty in the lossless mode model. The plotted lines coincide wherever the controls agree.

For $m$ equally spaced harmonic labels $0,\ldots,m-1$, a full turn of the base must now take at least $m-1$ seconds. Put $A$ for the time in seconds needed at peak intensity. [91J](manyflashes.md) gives a minimum of $\max\{A,[(m-1)^2+A]/m\}$. A real Hadamard construction takes $A+(m-1)/2$. For four labels this improves on the harmonic minimum for $A<1$. At $A=1.5$ the ordering reverses. Neither formula has been shown to be the general finite-peak optimum. A clock with a different rate limit on each individual control is a different comparison.

## The lower bound with arbitrary phase programs

Let $\mu$ be the common illumination probability on $[0,T]$. Ordinary pulses have $d\mu=p\,dt$. Allow atoms for the lower bound. Write the phases in cycles as $x_j(t)$, with every difference $x_i-x_j$ 1-Lipschitz. Put
$$
 q(t)=m^{-1/2}(e^{2\pi i x_j(t)})_{j=1}^m,\qquad
 B=\int q(s)q(s)^\dagger\,d\mu(s).
$$
Orthogonality of the temporal signals is equivalent to $B=I/m$. This is a statement about the average matrix of the instantaneous phase vectors. The vectors themselves need not explore the whole sphere.

At two times separated by $u\le1/2$ the changes of the $m$ phases lie in an arc of at most $u$ cycles. Projecting on the middle direction gives
$$
 |\langle q(t),q(s)\rangle|^2\ge K(t-s),\qquad
 K(u)=\cos^2(\pi\min(|u|,1/2)).
$$
For larger separations the lower bound is zero. This part uses no frequency comb and no photon hypothesis.

### A single reference-time distribution

Integrate $t$ uniformly over the whole time interval with **an extra quarter-second of weight at each endpoint**. Denote this unnormalized measure by $\nu=dt+(\delta_0+\delta_T)/4$ in the chosen units. For every possible illumination time $s$,
$$
 \int K(t-s)\,d\nu(t)\ge1/2.
$$
The unrestricted integral of $K$ on the line is $1/2$. Near the left endpoint the missing tail costs $\int_s^{1/2}K(v)dv$ for $s<1/2$. The extra atom contributes $K(s)/4$. Their difference is zero at both ends of $[0,1/2]$, and its derivative in the interior is $K(s)(1-\tfrac{\pi}{2}\tan(\pi s))$. Thus it is strictly positive in the interior. The same argument holds at the other edge, even when both tails are missing.

Draw a reference time $t$ from $\nu/(T+1/2)$. The expected return to that reference is
$$
 \boxed{\mathcal R=\frac{\int q(t)^\dagger B q(t)\,d\nu(t)}{T+1/2}
               \ge \frac{1}{2T+1}.}
$$
Indeed integrate the kernel bound over $s$ with its actual illumination law, then exchange the two integrals. If the signals are orthogonal the left side is $1/m$ and $T\ge(m-1)/2$. In ordinary seconds with maximum pair rate $f$ cycles per second, replace $T$ by $fT$ in the inequality. For nonorthogonal signals it still applies directly.

### Why equality forces isolated sign patterns

Suppose $B=I/m$ and $T=(m-1)/2$. Define $G(t)=\int K(t-s)d\mu(s)$. It never exceeds $1/m$. Equality in the averaged bound and continuity force $G(t)=1/m$ throughout. The strict endpoint correction forces $\mu((0,1/2))=0$. Evaluating $G(0)$ gives mass $1/m$ at zero.

Remove that atom and restrict to $[1/2,T]$. The removed term vanishes throughout this interval. Normalize the remaining measure by its mass $(m-1)/m$. Its kernel average is now $1/(m-1)$ on an interval of length $(m-2)/2$. The same endpoint argument applies to this scalar kernel alone. Induction gives equal masses at $0,1/2,\ldots,(m-1)/2$.

The $m$ vectors there form an orthonormal basis because their equally weighted projectors give $I/m$. Between successive samples the phase changes lie in a closed semicircle and their phasors sum to zero. Projecting on its midpoint forces every one to be at one of the two ends, equally many at each. Remove a common phase at each sample and the fixed initial phase for each signal. All entries of the resulting square array are signs. Orthogonality is exactly the real Hadamard condition. Conversely any such array works by the half-turn interpolation above. Finite peak power rules out atoms, so the endpoint cannot be reached by an ordinary density. Even in the idealized atom model three rows cannot meet the bound because an odd number of signs cannot sum to zero.

## Return experiment

Use one coherent input split equally among $m$ paths. Impose the actual $m$ phase programs in parallel. Apply the compensating phases $-2\pi x_j(t)$ for the randomly drawn **reference** $t$, held fixed during this launch. Recombine and measure the equal-sum port, integrating over the actual arrival $s$. This gives $\mathcal R$ as a normalized classical intensity or a one-photon return probability. The proof does not require observing the hidden arrival time. Match all spatial and spectral modes independently. Any uncontrolled record of the path can reduce the return.

For four programs and a total of one cycle the return must be at least $1/3$. Orthogonal programs would give $1/4$. Use 20000 independent attempts and include all silent, double and missing gates as returns. Reject the restricted clock and optical assumptions only for a recorded rate below
$$
 1/3-.02-\sqrt{\log(200)/40000}=.3018243\ldots .
$$
This allows .02 adverse shift with one-sided risk .005. Bound speed and phase resets throughout the gaps, timing, relative amplitudes, residual frequency labels, visibility, dark signals, wiring errors and source contamination separately. The adversarial [forecast](phasebudget-power.csv) has a .99 single-input probability, efficiency $\eta$ and independent dark probability .0001 at each of four recovered counters. Give every gate other than a collected single with no dark event a return. Only on this clean fraction $p=.99\eta(1-.0001)^4$ do the ideal single-click probabilities apply. Thus the scored expectation is $1-p(1-\mathcal R)$. If a hard reset made the four patterns orthogonal within a cycle, the power at .95 efficiency would be .98389. At .90 efficiency it would be below $10^{-18}$. This is a control that violates the rate limit, with no quantum anomaly implied.

## Numerical audit

Run **python3 -B LocalExchange/phasebudget.py**, seed 91011, in the [pinned environment](README.md#replay). Direct overlaps and a Hadamard decoder check the implemented phase ramps and plateaus. [Discrete programs](phasebudget-mesh.csv) minimize the largest kernel response over arbitrary illumination weights. The first run at $T=3.5$ and 240 intervals violated the requested $10^{-8}$ feasibility tolerance by returning a maximum constraint residual of $8.88\times10^{-8}$. Tightening both solver tolerances to $10^{-10}$ resolved it. The grid uncertainty from the nearest reference is bounded separately by $\pi T/(2n)$. At $T=1.5$ and 240 intervals the optimum is .25 within $10^{-8}$. At .73 the observed excess above the analytic lower bound was .0459. No tightness at arbitrary duration is claimed. [Endpoint integration](phasebudget-ends.csv) checks both missing tails. [600 arbitrary paths](phasebudget-random.csv) test the optical return under nonuniform illumination separately from the binomial experiments.

**Decision.** Harmonics are an avoidable restriction. Under the true pairwise speed limit, the general lower bound is sharp in the short-flash limit whenever a real Hadamard code exists. At finite peak brightness a gap remains. These results concern how quickly distinct records can become possible, with no derivation of their energy cost.
