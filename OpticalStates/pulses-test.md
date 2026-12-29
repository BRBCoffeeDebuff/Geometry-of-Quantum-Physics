# 38O · A finite shift test for a bounded linear receiver

[Reader](pulses.md) · [Proof](pulses-proof.md) · [Frozen test](pulses-protocol.md) · [Data](pulses-scores.csv) · [Decision parameters](pulses-test.csv)

## Instrument and alternatives

Store one optical mode, calibrated with vacuum quadrature variance one. On each launch prepare a pure squeezed vacuum of variance $v=1/4$ along the chosen quadrature and variance 4 along its conjugate. Displace along the chosen axis by mean $m$. The ideal mean occupation is $9/16+m^2/4$. Randomly draw $m$ with density proportional to $\operatorname{sinc}^4(0.15m)$ restricted to $[-64,64]$. This is a demanding range, up to 1024.5625 mean excitations. An independent local oscillator defines the axis. Use reference homodyne measurements on separate calibration runs to check phase, squeezing, gain, loss and shape.

For each scheduled launch record $m$, the ready-state bit $Y$ (one for a blank), time, applied controls and any failures. Estimate the mean of $Y\cos(2.12m)$ without selecting on the bit. No energy resolution is needed. The signed score is dimensionless and can be negative.

1. The Gaussian model predicts $\Pr(Y=1\mid m)=g_v(m)$ from the [proof](pulses-proof.md). The [oscillator translation](level.md) and a supplied nonlinear two-state rotation both implement it. A classical sampler of this quadrature followed by the corresponding coin gives the same score.
2. The competing model permits arbitrary predetermined linear pulses using the same quadrature, with independently certified total width $W\le1.5$. Include all active dimensions and always count the full spectral spread. Bound the pulse amplitudes and duration using independent calibrations with guard bands for drive error. Couplings to a rotating quadrature, a nonlinear generator, conditional preparation or an uncounted mode require a new analysis.

The twelve-push illustration has $W=4.8$. It is outside this primary comparison. No result at 1.5 tests that example directly.

## Conservative separation

Let $a=0.15$, $\omega=2.12$ and $M=64$. Before truncation the density is $p(m)=3a\,\operatorname{sinc}^4(am)/(2\pi)$ by the four-uniform convolution at zero. Its spectral support ends at $4a=0.6$. Since $\omega>1.5+0.6$ the all-line score vanishes identically in model 2. A direct tail estimate gives
$$
\eta=\Pr(|m|>M)\le u=\frac1{\pi(aM)^3}=0.0003597795\ldots .
$$
Thus the finite score of model 2 has magnitude at most $u/(1-u)=0.0003599090\ldots$. The actual excluded mass is about 0.000137.

In model 1 the all-line answer is
$$
D=\frac{3a}{\sqrt{2\pi}}\mathbb E\exp[-5(\omega+U)^2/8]=0.0117568199\ldots,
$$
where $U$ sums four independent uniforms on $[-a,a]$. The [rational check](pulses.py) uses the odd degree 25 Taylor polynomial of $e^{-z}$ at zero, a lower bound for $z\ge0$ by the sign of the remainder. Start with the powers of $\omega$ and update the moments four times by the binomial formula using uniform moments $a^k/(k+1)$ for even $k$ and zero otherwise. Replacing $1/\sqrt{2\pi}$ by the lower bound 0.3989 still gives $D>0.01175$. Hence the finite score is at least $(0.01175-u)/(1-u)=0.0113943199\ldots$. Integrating the truncated distribution directly gives 0.0117584311.

## Decision and confounds

Use the midpoint of these conservative endpoints, $0.005877114465\ldots$. Allow 0.001 adverse bias in each model. For independent terms in $[-1,1]$ the one-sided Hoeffding bound is $\exp(-nt^2/2)$, with $t$ half the endpoint separation less 0.001. Fix **451,374 launches** for at most 1% risk in each direction under the respective assumptions.

* Above the midpoint reject model 2 with its width budget. Below the midpoint challenge model 1 at this calibration. Equality or overlapping uncertainty gives no decision. Missing bits receive both possible values and the entire resulting interval must lie on one side. Verify recovery and independence before using the bound.
* A possible bias allocation is 0.0003 for wrong bits, 0.0004 for input and weight errors and 0.0003 for residual drift and response error. This requires actual bounds on the signed mean. A total variation error $\delta$ in a joint input law can shift it by $2\delta$. Width certification is a separate condition. Calibration failure risk must be accounted for in addition. There are no measured precisions here.
* In a diagnostic varying the actual displacement and its noise scale by 2% while retaining nominal weights, the target score moves to 0.01251. This exceeds the example input budget. At ordinary vacuum variance the score is only 0.00251. A single spin with width 2.12 gives about 0.14255, illustrating how the test fails if the control bound is ignored. These are sensitivity checks. The primary decision was fixed for one width, one squeezed input family and one weight.

A positive score above the certified range excludes a limited class of controls. It cannot identify the detector spectrum, demonstrate an action unit or discriminate quantum mechanics from a geometry that reproduces the same probabilities.
