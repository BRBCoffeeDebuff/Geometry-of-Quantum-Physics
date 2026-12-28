# 27M · Where the three-direction proposal fails

[Reader](three.md) · [Protocol](three-protocol.md) · [Sharp bound](three-proof.md) · [Code](three.py) · [Plot script](three_plot.py)

## One decision, no fitted thresholds

Use the [earlier source and homodyne current](shadow-test.md#single-primary-comparison), now with a random choice of three local oscillator phases after the tag. Each tagged preparation gives just one current. Check gain, vacuum normalization and saturation separately. Verify the relative phases against an external coherent signal on each input. Bound setting imbalance and leakage, false tags, missing trials and correlations across resets. The calculation requires independent launches, a validated joint error budget and a linear readout common to all hidden amplitudes outside that budget. A finite calibration range cannot by itself justify the last premise.

The tag $A$ precedes the setting. For every launch compute $Y=A[h_s(\hat X)-C]$, where $C$ is the [sharp classical bound](three-proof.md#sharp-stability-bound) and $s=1.8086899142703$ was fixed analytically. Assign zero score to missing readings and retain the tag. Allow $\delta$ in unconditional mean for all exceptional trials, including misses on the alternative side. At $n$ independent launches reject the positive-plane readout if

$$
\bar Y>\delta+\sqrt{\log(100)/(2n)} .
$$

This is a single one-sided 1% test by Hoeffding. The score is $1/s$-Lipschitz. Under the quantum preparation the tag probability is $p=1/e$ and the mean is at least $p[F(s,\eta)-\epsilon/s-C]-\delta$. Thus with $G=p[F(s,\eta)-\epsilon/s-C]-2\delta>0$, a sufficient launch count for 95% power is $\lceil(\sqrt{\log100}+\sqrt{\log20})^2/(2G^2)\rceil$. The power bound is conservative. Blank cells in the [precision table](three-precision.csv) indicate that it gives no guarantee.

| Design | Reading error | Angle error in radians | Exceptional probability | Survival needed for positive guaranteed gap |
|---|---:|---:|---:|---:|
| Perfect | 0 | 0 | 0 | Above 94.9922% |
| Prespecified | 0.01 | 0.001 | 0.0015 | Unattainable |
| Tighter sensitivity check | 0.002 | 0.0002 | 0.00025 | Above 96.4007% |

For 95% survival, even perfect calibration needs about 126 billion launches for this particular sufficient-count formula. The planned classical bound 0.673342 already exceeds the nominal 0.666688. The primary benchmark cannot separate the models. At 99% survival with tighter errors, 1,128,279 launches suffice. That is a sensitivity study. None of the secondary rows is an additional primary decision. The earlier continuous-angle design offers a far larger margin at 95%.

## Independent checks and broken controls

[Mean scores](three-effect.csv) agree to better than $10^{-8}$ between oscillator wavefunction integration and truncated-moment formulas. For the periodic score use its cosine series with odd harmonics $k$, coefficients $-4/(\pi k)^2$ and constant $1/2$. The quadrature characteristic function is $(1-\eta t^2)e^{-t^2/2}$ at $t=k\pi/s$. The first ten odd harmonics already leave a negligible tail. Direct integration to $9s$ omits less than $10^{-50}$ probability here. The algebraic sign certificate uses no quadrature.

[Cartesian grids](three-grid.csv) with sides 29 to 481 test both scores at many points and show failure of the 27L bound on the same settings. [Angular checks](three-angle.csv) use 120,000 random vectors for each error specification, with adverse signed reading errors, plus an independently solved saturating vector in each case. [Periodic failures](three-alias.csv) include a classical vector with radius $4001s$ that scores one with only 0.00014431 radian errors. A finite grid would be poor evidence for the universal bound.

Seed 271300. Draw a chi-square with one or three degrees of freedom for the squared quantum reading and a random sign. Draw actual projections for each classical control. Errors are independent uniform on the valid interval except for the adverse misalignment example, which also uses the worst reading offsets. All 300,000 launches per example are accounted for. No misses simulated. [Results](three-test.csv) · [Per-setting score sums and signed counts](three-data.csv), with bins in units of $s$ split at $-2,-1,0,1,2$ and both tails retained.

| Model | Tags | Mean per launch | Sampling standard error |
|---|---:|---:|---:|
| One, 95% survival | 110,533 | −0.002178 | 0.000256 |
| One, no loss | 109,967 | 0.002242 | 0.000245 |
| Half survival | 110,795 | −0.047401 | 0.000334 |
| Ideal saturating vector with added noise | 110,066 | −0.002957 | 0.000259 |
| Misaligned saturating vector | 109,787 | 0.000731 | 0.000509 |
| Angle leaked to source | 110,421 | 0.119218 | 0.000285 |

Only the deliberately broken early-choice control exceeded 0.00427043. Three axes settle the ideal mathematical question for the specified source. A failure to reject in a noisy instrument would establish neither a positive hidden plane nor a failure of quantum mechanics.
