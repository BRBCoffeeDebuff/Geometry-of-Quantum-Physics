# 27H · Checking the finite-resolution comparison

[Explanation](gaps.md) · [Proof](gaps-proof.md) · [Frozen comparison](gaps-protocol.md) · [Numerical implementation](gaps.py)

## One local apparatus

One input mode, one source clock, a gated absorber and a recorder for all marks. Prepare two photons in a normalized rectangular spectral amplitude mode of full width $W$ centered on a positive optical carrier well above $W/2$. The classical comparison allows **arbitrary** input pulses, even correlated with the detector state, subject to the stated mean budgets. Both use the same time and spectral calibration and the same electronic recording convention. The tested receiver has at most 1.5 units available at once and each physical event costs at least one from that supply. A given classical pulse has a well-defined flux. Any conversion of that flux to time tags is additional dynamics. The ordinary quantum prediction uses ideal time-resolved photodetection followed by the given response. It supplies no classical per-shot incident action curve.

With $W=100$ kHz use dimensionless times $y=Wt$ and a gate from $-4$ to 4, or 80 microseconds total, with edges padded for timestamp errors. Log triggers, including no mark, one mark, two marks, additional marks and out-of-gate saturation. The entire gate defines the coincidence window. Use well-separated trials, independently prepared modes or adequate isolation and a recovery guard. The rectangular spectrum has infinite time tails. Budget any adjacent-pulse leakage, dead time at gate edges and spectral approximation independently. Gates on an uncharacterized periodic train need not be independent.

For exactly two recorded marks, with separation $\hat d$ in these units, score

$$
 Z=\tfrac12\min(500,1/(\hat d+0.0002)).
$$

Otherwise score zero. The mean score over all launches lies between 0 and 250. [Equation 3](gaps-proof.md#what-a-mean-spectrum-controls) for mean incident action 2.01 or less in band and 0.00001 or less outside yields the composite upper bound

$$
 q_0=(\sqrt{2.01}+\sqrt{500\times0.00001})^2+0.001\times250
     =2.46549938\quad\text{(rounded)}.
$$

This allows up to 0.001 probability of invalid records per launch. The maximum otherwise valid timestamp error is 0.0001 per mark, or 1 ns. These numbers are a demanding example. They have not been established for hardware.

## Analytic quantum lower bound

With $\operatorname{sinc}y=\sin(\pi y)/(\pi y)$ the pulse density is $p(y)=\operatorname{sinc}^2 y$. Its Fourier transform in cycles per unit time is $(1-|u|)_+$. By the [two-mark law](gaps-proof.md#ideal-obstruction), or by convolution, the ideal absolute separation density at $d>0$ is

$$
 G(d)=4\int_0^1(1-u)^2\cos(2\pi ud)\,du
     =8\frac{z-\sin z}{z^3},\qquad z=2\pi d.
$$

Its limit is $4/3$. For both marks in the gate define $G_4(d)=2\int_{-4}^{4-d}p(y)p(y+d)\,dy$ for $0<d<8$, zero elsewhere. This density integrates to the probability of a pair falling inside. No division by that probability is made.

For $D=0.5$ and $0<d\le D$, use $\cos v\ge1-v^2/2$ and bound each omitted tail using $p(y)\le1/(\pi y)^2$. This gives

$$
 G_4(d)\ \ge\ 4/3-\frac{4\pi^2d^2}{15}
       -\frac{4}{3\pi^4(4-D)^3}.
$$

Indeed both factors on each omitted tail are bounded by $1/(\pi t)^2$ with the nearer distance $t\ge4-D$. For $d\in[0.001,D]$ assume a second event can be recorded after the first. Two timestamp errors can increase the denominator to at most $d+0.0004$. Write $v(d)=\min(500,1/(d+0.0004))$. Its integral over this range is $500(0.0016-0.001)+\log(0.5004/0.002)$. For the negative quadratic term use $\int d^2v(d)\,dd\le D^2/2$ over the range.

Assume at least 0.999 probability of the intended two-excitation mode, independent efficiencies at least 0.92 for both marks at these separations, and at most 0.001 unconditional probability of disturbance beyond these effects, including spurious marks or failed timing. Only nonnegative scores are used on other launches. Thus

$$
 q_1=0.999(0.92)^2\tfrac12
 \left[\left(\tfrac43-\frac4{3\pi^4(4-D)^3}\right)
 \int_{0.001}^{D}v(d)\,dd-\frac{4\pi^2}{15}\frac{D^2}2\right]-0.001(250)
 =2.89214843\quad\text{(rounded)}
$$

is a conservative lower bound. The quantum and small-store ranges have a 0.42665 margin. No inference about the detector follows if the assumed calibration fails.

## Predeclared decision and controls

For independent launches normalize by 250. For $0<u,v<1$ define $D_{\rm bin}(u,v)=u\log(u/v)+(1-u)\log[(1-u)/(1-v)]$. For a bounded variable on $[0,1]$, convexity bounds its exponential moment by that of a Bernoulli variable with its mean. Optimizing the exponential tail gives the usual Chernoff bound $\exp[-M D_{\rm bin}(u,v)]$ on the specified side of the mean. At $M=300000$ reject the composite small-store claim if $\bar Z>q_0$ and

$$
 M D_{\rm bin}(\bar Z/250,q_0/250)>\log100
$$

with continuous endpoint conventions. The critical score is 2.60363. At 108,906 launches a cutoff of 2.6961137585536 suffices for at most 1% false rejection and at least 95% power against $q_1$ using both tails. [Calculation](gaps-design.csv). This is one prespecified clock and score. Multiple settings require a new family rule. The guarantees assume the numerical calibration bounds hold. If estimated, include their failure probabilities as well.

The spectral means must cover **all** usable input, including auxiliary ports. Test calibration with independent reference fields and a monitored random subset of launches. Bound dynamic range, background, band edges and leakage outside the instrument's passband. A finite sample of unbounded pulse energies alone supplies no distribution-free upper confidence limit on the mean. Physical upper bounds or separately justified tail limits are needed. Measure efficiency, false pairs and recovery with independently timed single and double inputs, vacuum gates, successive gates and variable pulse spacings. Verify the actual energy transfer time relative to the timestamp. The assumed storage ceiling requires a separate physical argument or isolated instrument calibration. A powered amplifier, hidden recharge path or delayed registration can change the comparison.

## Reproducibility and failures

[Counts by input](gaps-counts.csv) · [Scores and sampling uncertainties](gaps-test.csv) · [Gap contributions](gaps-parts.csv) · [Plot](gaps_plot.py). Seed 270800. Sample quantum times individually with a Cauchy proposal of density $1/(1+\pi^2y^2)$. The acceptance probability $(p(y)+\sin^2(\pi y))/2$ gives the target law with mean acceptance 1/2. This is a numerical sampling device. No launched trials are dropped. The wheel and the large-store control use separate inversion of $1/2+\operatorname{Si}(2\pi y)/\pi-yp(y)$, with common offsets on a comb or independent thresholds, respectively. The [large-store construction](wheel-proof.md#the-sharp-balance-restriction) uses capacity up to the actual total and charge correlated with the thresholds.

Use true source probabilities $(0.0002,0.0003,0.999,0.0005)$ at occupations 0 through 3, independent efficiency 0.94, uniform gate dark times at Poisson mean 0.0002, nonparalyzable recovery 0.001 (10 ns) and independent uniform jitter ±0.0001. True arrival times outside the gate are excluded. Timestamp errors can place the reported time just outside the gate. The simulation reports in-gate multiplicities including zero. It does not include independent trials bleeding into each other.

| Model | Zero | One | Two | More | Mean ± sampling SE |
|---|---:|---:|---:|---:|---:|
| Quantum | 2,196 | 46,334 | 251,311 | 159 | 3.5623 ± 0.0255 |
| Wheel | 2,046 | 46,673 | 251,114 | 167 | 0.6294 ± 0.0006 |
| Larger store | 2,134 | 46,507 | 251,182 | 177 | 3.5612 ± 0.0255 |

* [Direct density integral](gaps-density.csv) checks the Fourier expression at seven separations with omitted-tail bounds below $10^{-8}$. [Quadrature refinement](gaps-quad.csv) integrates the gated pair density and the triangular error law, separately from Monte Carlo. The pure two-photon gate with nominal loss, recovery and jitter but no dark events gives 3.55106. The last two orders differ by less than $10^{-12}$. This value and the simulated mixed-source mean refer to slightly different models.
* [Sensitivity](gaps-sensitivity.csv) varies cap, error, recovery and leakage. At the chosen cap, increasing time error and dead time tenfold gives a conservative quantum lower bound of 1.63. Raising the out-of-band allowance alone to 0.001 raises the store bound to 4.76. Either removes the guaranteed contrast. A cap of 200 has a larger computed margin in the ideal design than 500. This diagnostic does not change the predeclared test.
* A low score need not favor a particular mechanism. A high score can challenge the waveform supply, the storage ceiling, the timing model or the per-event action hypothesis jointly. The larger store matches the quantum example by construction. No new empirical distinction from conventional quantum mechanics has been demonstrated.
