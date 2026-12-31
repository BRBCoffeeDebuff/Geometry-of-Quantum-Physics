# 42F · Window measurements, escape and error budgets

[Guide](inside.md) · [Proof](inside-proof.md) · [Frozen protocol](inside-protocol.md)

## Narrow windows and the continuum

For $[-1,1]$ and $[9,11]$ the [edge table](inside-edge.csv) gives the rigorous interval $1.368550<s_*<1.379479$. The [script](inside.py) computes both endpoints with rational checks.

* The trial $f$ has constant spectral amplitudes in twenty unit bins from 0 to 20. Use weights $(17,44,40,-4,-59,-74,-8,139,310,1000)$ then the reverse, normalized by the Euclidean norm. The band fraction is twice the squared central coefficient. The time kernel is $\sin(d)/(\pi d)$ for frequency difference $d$. Its bin integrals equal $[P(d+1)+P(d-1)-2P(d)]/\pi$ at the bin-center difference, for $P''=\sin(d)/d$. Integrate the first 66 terms of the even series twice. On $|d|\le20$ the kernel error before division by $\pi$ is at most $20^{132}/133!$ by the sine series or the cosine integral. Multiply by the squared sum of absolute weights. Use $3.14159265<\pi<3.14159266$. This bounds $(1+\langle H\rangle_f)/2$ from below. A first implementation omitted the half on the identity term and returned 1.86855. The independent Fourier calculation and the upper bound rejected it. The script retains that cross-check.
* By [Corollary 4](inside-protocol.md) $h\le1+\|\sqrt A B\|=1+\sqrt{\|BAB\|}$. The squared Hilbert–Schmidt norm of $BAB$ is $2\pi^{-2}\int_0^2(2-d)(\sin d/d)^2\,dd$. Expand $(1-\cos(2d))/(2d^2)$ through degree 28, bounding above by the last positive partial sum because the remaining terms alternate with decreasing magnitude. Compare fourth powers in rational arithmetic. The numerical full-line prolate calculation gives a tighter estimate for this upper comparison. It does not certify the positive-frequency optimum.
* The [finite subspace](inside-finite.csv) of $f$ and successive delayed band waves would suggest a positive minimum even without a window promise. Its split minimum drops from .000462 with one mode to $6.2\times10^{-9}$ with four. At 16 the smallest numerical eigenvalue is slightly negative from roundoff. We omit inferred probabilities there. Truncation changes the claim.

## Identical marginal images

Write $x$ relative to carrier 10. The second wave $g_k=e^{ik\pi x}\mathbf1_{[-1,1]}(x)/\sqrt2$ is orthogonal to $f$ for each positive integer $k$. Its time envelope is $\operatorname{sinc}(t/\pi-k)/\sqrt\pi$ with normalized sinc. Each unit bin contributes its own central oscillation times $\operatorname{sinc}(t/(2\pi))/\sqrt{2\pi}$ to the first wave. Both spectra have sharp edges, so rms time control is unavailable.

Average over the same chamber rectangle as in the wide test, with decay .5. Denote the two row amplitudes by $r,u$. The symmetrized input with one of each gives single-chamber storage $2\mathbb E|ru|^2$ and independent split storage $(\mathbb E|r|^2\mathbb E|u|^2+|\mathbb E[r\bar u]|^2)/2$. The mixture of two equal products gives $(\mathbb E|r|^4+\mathbb E|u|^4)/2$ and $[(\mathbb E|r|^2)^2+(\mathbb E|u|^2)^2]/4$. Both have marginal $(|f\rangle\langle f|+|g_k\rangle\langle g_k|)/2$. At [delay $128\pi$](inside-data.csv), single-chamber probabilities are $5.97\times10^{-8}$ and .005004. The numerical family uses a trial wave slightly below the exact optimum. Step 5 of the proof treats the exact edge.

The [quadrature audit](inside-grid.csv) separates time and pitch refinement from frequency order. At $k=128$ the coarse 48-node band quadrature gives .000561 instead of $5.97\times10^{-8}$. At 384 and 512 nodes the results agree within $2\times10^{-15}$ in probability. [DOP853](inside-time.csv) independently propagates both analytic waves at relative tolerance $2\times10^{-10}$ from time $-72$. The omitted past contributes at most $e^{-33}$ in amplitude by Cauchy–Schwarz. All three checked delays satisfy the $10^{-7}$ target with maximum amplitude discrepancy below $10^{-10}$. These are deterministic comparisons. The optional sampling seed was unused.

## Wider windows and an instrument decision

Use the [42E two-lamp test](twopoles-check.md), including dark correction, fresh launches, independently reset controls, full trigger logs, losses, coincidence window, splitter and detector calibration. Lamp A has one photon each time. B sends vacuum or a pair with equal probability. Both have known mean one and at most two per trigger. A time gate on $[-3,3]$ and a spectral gate on $[6,14]$ are measured on separate fresh samples **before** the splitter. For the chamber comparison use uniform stops in $[-6,6]$, pitches in $[2,18]$, decay .5 and independent arms. For direct counting collect the full time gate before splitting.

For calibration assume number-resolving counts with flat efficiency .80, dark corrections and a residual systematic allowance of .005 per fraction. The corrected sample average estimates a fraction because each launch has mean one and B's nonempty events all carry a pair. Require a bounded per-launch range of length at most $2/.80$, for example by clipping to two counts before scaling and separately bounding clipping bias, false counts and losses. Check calibration against known singles and pairs, including pileup, recovery and off-window leakage. A missing independent total or an unbounded occupancy invalidates this rule.

Use 46,809 launches per window. One-sided Hoeffding error above .02 is at most .0025 for each. Require a measured sum at least 1.85 to support 1.80 after subtracting twice $(.02+.005)$. Otherwise return inconclusive. For the broadband test alone one can drop the spectral check and require a measured time fraction at least .825. None of these rules conditions the signal data on successful detection.

| Receiver | Minimum B score | Midpoint for choosing B | Sufficient further launches |
|---|---:|---:|---:|
| Independent chambers | .00003839023 | .00001919511 | 128,117,845 |
| Direct broadband | .062874063 | .0314370315 | 531 |

Use full values in the [decision table](inside-test.csv), counting a score equal to the midpoint for B. A predicts zero. Use the [42C Chernoff calculation](spread-check.md#score-and-rejection-rule) with $10^{-5}$ separately certified bias per prediction, $\log(200)$ in the numerator and independent test launches. The bound on a wrong conclusive decision is .005 for testing plus .005 for calibration, unconditional over all data. This does not ensure frequent conclusive decisions near calibration threshold. Split storage at 1.80 is primary. Other parameters and broadband are alternative designs, with no joint multiple discovery claim. A low score challenges B and the stated calibration assumptions. Nothing here selects a fundamental theory. Classical coherent waves fit the filter and require a separate counting model as in 42E.

Run [inside.py](inside.py) and [inside_plot.py](inside_plot.py) under [Replay](README.md#replay). Six tables and a figure reproduced byte for byte. The script name avoids shadowing Python's fractions module.
