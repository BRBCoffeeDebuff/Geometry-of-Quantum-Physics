# 38A · Two calculations and an independent family of trial bounds

[Reader version](earliest.md) · [Theorem](earliest-proof.md) · [Frozen design](earliest-protocol.md) · [Environment](README.md#replay)

~~~sh
python3 -B OpticalStates/earliest.py
python3 -B OpticalStates/earliest_plot.py
~~~

## Test waveforms and numerical errors

Choose $v=n t^{n-1}$ on $0<t<1$, then $-1$ on $1<t<2$, with $n=1,2$. The second lobe returns the primitive to zero. The first case is the unit tent of total action $A=4\log2/\pi$. The deadline is 1. Put $p=1/2+i\eta$. Integrating the rotating fractional response by the beta integral gives
$$
S_n=\frac{(n!)^2}{2n\pi\left|\prod_{j=0}^{n-1}(p+j)\right|^2}.
$$
Separately, the real causal coordinate through the deadline is $q(t)=n!t^{n-1/2}/\Gamma(n+1/2)$. At distance $r=1-t$ use the beta integral on $0<r<1$ and gamma reflection to obtain its unitary log spectrum
$$
|U_n(\xi)|^2=\frac{(n!)^2}{2\pi}
\frac{\tanh(\pi\xi)}{\xi\prod_{j=1}^n(j^2+\xi^2)} .
$$
[Integrating Eq. 3](earliest-data.csv) over both signs agrees with $S_n$ to $10^{-9}$ including the held-out calibration and the ramp. Beyond $|\xi|=12$ the hyperbolic correction is below $10^{-28}$ for the tested $c\le .999$. The algebraic tail is integrated after inversion of the frequency variable. The two cases report absolute action. Only the tent uses the tent normalization.

[Direct time computation](earliest-time.csv) uses the convolution routine of 37Z, including an extra time-varying rotation through $.27\sin t+.71t^2$ in fixed time units. A .5 delay gives one quarter of the maximal tent value since the first-lobe intensity is proportional to time. An advance gives more and violates causality. A scalar meter gets .72134752 of the total through this deadline but fails the nonzero phase requirement.

## Eliminate the future without the predicted transfer function

[Finite variational calculation](earliest-grid.csv). Use normalized interval indicators in the **future** at distances $r\in[e^{-L},e^L]$, equally spaced in log distance. These are trial coordinates in the action completion. Integrate the kernel $1/[\pi(t-s)]$ directly to get the skew matrix $D$ of the future block. The diagonal is zero by antisymmetry. Adjacent intervals use the antiderivative of the logarithm. Far pairs use a log-ratio and Gaussian quadrature. The matrix is Toeplitz because normalizing the indicators cancels the change of scale.

For the tent the forcing $m=QJu$ before projection is
$$
m(t)=\frac{4}{\pi\sqrt\pi}\left(\sqrt{1+t}\operatorname{asinh}(1/\sqrt t)-1\right)
$$
in positive time from the cut. Integrate it against the indicators. Solve $(I+i cD)(a+i b)=-i c m$ and evaluate the resulting cost both by substitution and by the inner product of the solution with the forcing. No candidate filter output drives the solve. Restricting possible continuations gives an upper bound in exact arithmetic. The tabulated solutions are numerical estimates without interval arithmetic.

At $c=.95$ and $L=16$, 128 intervals give .30955531, 1,024 give .30573042, compared with .30566856 from the convolution. The latter finite result remains high by .00006185. At .999 the corresponding excess is .002518. Varying extent alone cannot remove the resolution error. These are deterministic truncation and discretization effects. The $10^{-9}$ test applies to the continuum identities and linear solve check, not finite-section convergence.

**A measurement using two signals.** Use a real first input with coordinate $y=u+a$ and a real second input with coordinate $b$ silent through the cut. Measure their two full norms, their signed comparison and the first signal's early squared reading. The last cannot exceed the first two squared norms minus twice the comparison. Any single well-calibrated pair supplies this check. At the finest .95 grid the added squared norms are .459551 and .826351 and the comparison predicted by (1) is .826351 in absolute units. The step basis has jumps and need not represent finite physical energy. Smooth or taper it, synthesize with the causal half derivative, and recompute the actual bound for measured drives. A finite check can falsify a claim. It cannot certify (1) for all pairs.

## One fixed device comparison

[Primary design](earliest-test.csv). At .95 compare the rotating memory with itself delayed by half a lobe. Both are ordinary signal processors. An optical implementation reading calibrated coherent quadratures with those filters has the same mean-field response. Subtract independently measured noise power when inferring squared signals from repeated quadrature measurements. The conventional quantum count model would need the actual measurement coupling. No photon-count prediction follows here.

Use the deadline integral divided by independent full input action. The predictions are .30566856 and .07641714. In an optional binary encoding with these probabilities, .19104285 is the midpoint. Above favors the immediate rule and below the delay. Leave equality undecided. A one-sided Hoeffding error of .01 per law requires 192 independent trials with absolute probability bias at most .005. Check absolute fit before attribution. This is a comparison between two designs. To reject the universal inequality use an upper bound on the right side and a lower bound on the recorded fraction, with all errors included.

Measure timing and shape on an independent reference channel. Bound lost channels, filter age truncation, drift, orientation mismatch and recovery after the previous pulse. [Calibration sensitivity](earliest-sensitivity.csv) shows that changing $c$ from .95 to .952 moves the maximum by almost .004. Count missing trials both ways and withhold the nominal decision when the bias budget fails. Other profiles, grids and scores are diagnostics.
