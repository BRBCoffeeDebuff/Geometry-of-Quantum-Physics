# 42U · A phase test that preserves every variance

[Explanation](onefilter.md) · [Proof](onefilter-proof.md) · [Predeclared comparison](onefilter-protocol.md) · [Solver](onefilter.py) · [Plot](onefilter_plot.py)

## What to send and read

Set time in units of the pulse width $r$ and use angular rates. On the positive half-line choose $h=\sqrt{2\pi}\,t e^{-t}$, zero elsewhere. Its Fourier transform is $\sqrt{2\pi}/(1+i\omega)^2$, so $A(h)=1$. The rate-one filter gives $k=\sqrt{2\pi}(t^2-t)e^{-t}$ on the same support. Indeed the causal impulse response is $-\delta(t)+2c e^{-ct}\mathbf1_{t>0}$, so for $c=1$ its convolution with $h$ gives $k$. At any rate the multiplier has unit magnitude.

On independent preparations use the two digital weightings $h,k$ on a calibrated linear receiver, or use the two receiver modes directly. Average the cosine of the dimensionless weighted reading and subtract the bypass average from the filtered average. A physical filter on the incoming field pulls the test back by its **adjoint**. Use time-reversed receiver weights in that arrangement for this time-reversal symmetric source. A capacitive termination on a line of impedance $Z_0$ gives the specified response at rate $1/(Z_0 C)$ in physical units. This is an ideal single-pole response. A real optical cavity must match it on the analysis band in a stated frequency convention.

| Preparation | Bypass | Filtered | Change |
|---|---:|---:|---:|
| Gaussian with variance one | .60653 | .60653 | 0 |
| Paired process alone, jump three | .69467 | .68031 approximately | −.01436 |
| Paired displacement plus vacuum | .42134 | .41263 | −.00871 |
| Gaussian with variance two | .36788 | .36788 | 0 |

The paired process alone can be generated as classical data. [42R](pairweyl.md) excludes its literal canonical measurement law. For the physical alternative use vacuum and an ordinary random coherent displacement with the projected pair law as in [42T](bandpairs-proof.md). The phase filter preserves the strength of the full quantum vacuum input. A measured difference would challenge the specified statistical invariance of this input ensemble. Any conventional drive with the same joint amplitude law gives the same result.

## Precision and cost

At jump three and unit rate, use the [preselected contrast](onefilter-score.csv) of −.0087093644 versus zero. Pair the two independent settings by trial and use **3,273,655 per setting**. Below −.0043546822 reject invariance, above it reject this pair forecast, with directional error .01 conditional on systematic mean error .0005 per setting. Hoeffding for independent differences in $[-2,2]$ gives $\exp[-n(.0043546822-.001)^2/8]$ using the unrounded margin. Only this point is confirmatory. Rate four at jump three and all jump-one cases lack the stipulated margin. A common departure of both means from the specified absolute levels needs a separate calibration check.

[Bandwidth budget](onefilter-band.csv). Suppose only the extra displacement is projected to $1/B\le r|\omega|\le B$. Omitted variance of the paired reading is $2/(1+B^2)$ by direct integration of $|\widehat h|^2|\omega|$, unchanged by the filter. The cosine mean error after averaging full vacuum is at most $e^{-1/2}\sqrt{2/(1+B^2)}$ by Cauchy–Schwarz. With $B=5000$, $r=100$ ns this costs .000172 in bias and requires a drive band of about 318 Hz to 7.96 GHz at 10.49 fW in the stationary idealization. The physical **receiver** must separately realize the full test or bound its own truncation. A source power bound alone does not certify this.

Calibrate gains, impulse responses, efficiency and correlated backgrounds by independent blank and coherent broad-band sweeps. Include drive generation accuracy. A mean absolute error .0002 in the reading and .00005 arbitrary corrupted fraction use another .0003 of score bias, leaving little room. Keep all triggers, wait for device recovery and prepare independently. Count any calibration failure probability in addition to sampling error. A finite duration, receiver bandwidth and statistical resolution make the ideal symmetry impossible to verify universally. This is an illustration of its vulnerability. No hardware run is claimed.

## Reproducible checks

1. [Endpoint calculation](onefilter-data.csv). For each rate use the causal convolution above. In the pair exponent set $t=\tan z$ on the positive half-line. The positive square has kernel $1/\sin^2(z-w)$, with diagonal evaluated by the derivative. The other half-line integrates analytically, giving a single integral with measure $dt/t$. Use Gauss–Legendre at 32 through 512 nodes. Zero jump means the variance limit. Rate zero is a code label for bypass.
2. Independently use the Cayley circle and a Fourier series of the exponential of the test at 512 through 8192 nodes. The worst score discrepancy is $1.17\times10^{-5}$ initially, missing the target. At the last refinement it is below $7.2\times10^{-8}$ across the whole rate and jump set, including the two held-out rates. The Gaussian predictions agree with $e^{-1/2}$ before adding vacuum.
3. [Delay control](onefilter-delay.csv). Translations should have no effect. A spurious .00899 score change at 512 nodes can be as large as the intended signal. The worst error at 32,768 still exceeds $10^{-5}$. At 131,072 nodes it is below $1.15\times10^{-7}$. The displaced corner of the causal waveform is poorly resolved on a coarse circle. These are deterministic numerical errors, separate from sampling and model error.

Run `python3 -B OpticalStates/onefilter.py` and `python3 -B OpticalStates/onefilter_plot.py` from the repository root per [Replay](README.md#replay). No seed or fitted parameter enters the quadrature.
