# 78E · Six dials with finitely many positions

[Index](README.md) · [Prior work and test design](sixdials-protocol.md) · [Program](sixdials.py) · [Data](sixdials-data.csv) · [Arithmetic](sixdials-checks.csv) · [Samples](sixdials-samples.csv) · [Failures](sixdials-controls.csv) · [Calibration example](sixdials-trials.csv) · [Replay](README.md#replay)

**Count how many times a lamp can switch as one dial turns.** Hold the other five dials fixed. The light at a port varies as a simple combination of sines and cosines. However precisely the source has prepared the pulse, the port can cross its threshold only a few times. We can therefore put a bound on the error from using a finite set of positions. We never have to try every combination.

![The uniform error bound shrinks with the number of bits. Sharing the same setting index or shifting it can spoil the count even when both dials have correct histograms.](sixdials.png)

For the [three-counter experiment](dimonce.md), 14 independent random bits for each of six controls suffice in one ideal mesh with a specified calibration margin. That is 84 bits per launch plus the dimming bit. The positions are **unevenly spaced in angle**. Fourteen bits of random input do not imply that a 14-bit actuator has enough precision.

## A real failure of the shortcut

Put all the wave in the first path at total action $7/3$ times a common cutoff. Use full transmission for this diagnostic. Two settings alone determine the output fractions. Give their independent cumulative probabilities the names $u,v$. The shares are
$$
 (1-\sqrt u,\ \sqrt u(1-v),\ \sqrt u\,v).
$$
The continuous experiment gives $6/7$ sole reports. At 16,384 equally likely midpoint *probabilities* for each setting, exact enumeration by interval counts gives 0.85714250. Reuse the first index for the second and it falls to 0.75812. Shift the reused index by half a cycle and it rises to **0.90759**. The individual histograms pass in all three cases. This example breaks independence. It compares full-transmission probabilities and does not by itself test the two-transmission decision.

## The optical settings

Let $R_{ij}(\theta)$ denote a real plane rotation, with block rows $(\cos\theta,-\sin\theta)$ and $(\sin\theta,\cos\theta)$, ordered paths $1,2,3$. Program
$$
 U=R_{23}(\beta)R_{12}(\alpha)
 \operatorname{diag}(1,1,e^{i\chi}) R_{23}(\gamma)
 \operatorname{diag}(1,e^{i\phi},e^{i\psi}).
$$
The continuous target laws are independent. On $[0,\pi/2]$ the cumulative distributions are $\sin^4\alpha,\sin^2\beta,\sin^2\gamma$. The phases are uniform on $[0,2\pi)$. This is [standard triangular synthesis](sixdials-protocol.md) with output phases omitted.

To check the law, multiply on the left by three extra independent uniform phases. The first column then has the uniform complex sphere law. Its squared moduli are the three shares above, uniform in area since the change from $w=\sqrt u,v$ has Jacobian $w$ and the density of $w$ is $2w$. Given that column the last three factors implement a Haar basis change in the remaining two-plane. Indeed in that block the first vector has a uniform share and independent phases $\phi,\phi+\chi$ modulo $2\pi$. The phase $\psi$ of the second vector is independent. This proves the Haar claim with extra output phases. Removing them leaves every integrated action unchanged even for complex off-diagonal coherence. Input phases cannot be discarded by this argument.

## A uniform finite bound

Condition on the pulse, past, three thresholds and transmission. Any chosen event of the three raw flags is allowed. Take independent actual settings with cumulative distributions within $D_k$ of the six ideal laws in supremum distance. All settings stay in the indicated domains. The product assumption is conditional on this history and preparation. Write $P$ for the ideal event probability, $\tilde P$ for the implemented one. Then
$$
 |\tilde P-P|\le 10D_\alpha+4D_\beta+12D_\gamma+
 4D_\chi+6D_\phi+6D_\psi .
$$
Here is a proof including discrete atoms.

1. Keep every setting except one fixed. Each cutoff comparison is the sign of $x_i-aT_i$, with $x_i=(UAU^\dagger)_{ii}$. A rotation enters the amplitude as a constant plus a sine and cosine, so the real comparison has harmonics of degree at most two. Multiplying by $e^{2i\theta}$ gives a polynomial of degree at most four in $e^{i\theta}$. A nonzero comparison has at most four roots counting multiplicities on the rotation interval. If there is no constant term in the amplitude, only a constant and the second harmonic occur in the action, giving at most two roots there. A phase control gives only a constant and the first harmonic in the action, hence at most two roots in one turn. A comparison identically zero is always true.
2. For $\alpha$ the first row mixes two rows without a fixed contribution. The others can have one, giving $2+4+4$. For $\beta$ only rows two and three mix, giving $0+2+2$. For $\gamma$ use $4+4+4$. For $\chi$ the first row is unaffected, giving $0+2+2$. For the two input phases use $2+2+2$ each.
3. A crossing contributes at most one jump in a binary flag. A tangency can give a point where a flag turns on and immediately off. Count both jumps, covered by root multiplicity. Endpoint jumps also fit. Thus the total variation of any Boolean function of the flags along this dial is at most the tabulated sum. The event indicator can be written as a constant plus signed steps at the jumps, choosing an open or closed step as necessary. Each step's expectation changes by at most $D_k$, since the same bound holds for left limits of the cumulative functions. This also handles coincidence of roots from different flags.
4. Replace the six marginal laws one at a time, integrating over the other five at each step. Independence keeps their joint law the same across that replacement. Add the absolute errors. Averaging over the held-fixed data preserves the bound. It controls probabilities of flag events, without asserting closeness on arbitrary subsets of the unitary group.

## Using the budget

Use independent uniform indices $j=0,\ldots,n-1$ and set each dial to its inverse cumulative function at $(j+1/2)/n$. Each $D_k=1/(2n)$. The six-dial bound is $21/n$. At $n=16384$ this gives .00128174. Allow another .000025 per control in cumulative probability, giving total at most **.00233174**. For example, if each actual setting's target cumulative coordinate differs from its assigned midpoint by at most .000025, the bound follows by sandwiching cumulative functions. Alternatively sort the calibrated coordinates and check their deviations from both adjacent empirical cumulative levels. The program illustrates this with a small deterministic error on each independent dial. It supplies no hardware calibration.

The [row-angle approach](dimonce.md) would allow a uniform sine distance of $.0025/12\simeq .0002083$ using the same budget. In the first quantile cell the midpoint for $\alpha$ is already about .074 radians from zero. The present method tolerates such rare large displacements because it controls probabilities of crossing. Cross-talk that spoils the product structure requires separate evidence or a different bound. Verify actual phase and coupling tables across modes with independent interferometric calibration, including drift and temporal correlations. Certify the generator and the isolation of the controls. Shared electronics can invalidate all six marginal checks.

This leaves at least .0025 of [78D's .005](dimonce.md) for other harmful changes on the wave side. A lossless common mixer still preserves a single photon's total probability. Keep the same 7,488 of 8,192 rule, calibration risk and power calculation, without another decision. The conventional one-photon prediction is still the simpler calculation. Only detector assumptions distinguish these models.

## Replay

Run `python3 LocalExchange/sixdials.py` in the [project environment](README.md#replay), seed 78005. Matrix products agree with independent amplitude propagation and unitarity to better than $10^{-8}$. Independent complex Gaussian QR tests, with phases corrected, and continuous or quantized circuits agreed within the registered sampling tolerances at 4,096, 32,768 and 262,144 trials. For instance the complex field gave .85208 with the finite circuit and .85077 with QR in the largest run. The dimming bit was used except in the one-port diagnostic. Continuous and finite simulations share their underlying uniforms. Independent QR uses a separate bit. Setting refinement for the first path uses deterministic counts, separate from sampling.

A uniform first rotation angle gives probability .5 of keeping at least half the light in path one, twice the correct value. At a tangential maximum of $(1-\cos\chi)/2$ with cutoff one, an odd midpoint phase grid gives exactly one hit among $n$ points versus zero continuous probability. Both are saved as controls. A finer grid or more shots cannot repair a wrong input law.

**Next.** Does the three-counter obstruction require a hard cutoff, or does it survive identical independent probabilistic receivers?
