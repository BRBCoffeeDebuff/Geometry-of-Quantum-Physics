# 36T · Exchanging a wave probe

[Read first](reverse.md) · [Bound](reverse-proof.md) · [Frozen design and references](reverse-protocol.md)

## Primary experiment

Calibrate the two amplitude gains $2$ and $1/2$ using independent weak sine and cosine signals with known relative phase and energy. Use the calibrated blank mode and a wave of real amplitude $d=1$ in units of [36S](ruler.md). Choose one of two routes per launch with a randomized balanced assignment fixed in advance.

* First route. Send the blank through the forward drive. Displace the result by $-d$ and ask whether the same receiver stays quiet.
* Second route. Prepare the wave at $d$, send it through the reverse drive, and ask whether the receiver stays quiet at zero.

Count every window, including losses and failed preparations. Use the difference of the reverse and forward quiet fractions. In the ideal reciprocal case the difference is zero with both rates $.8e^{-.4}=.536256$. The classical wave-label recipe changes a real amplitude to twice its value and back, with ordinary Poisson registration. Its rates are $e^{-1}$ and $e^{-1/4}$, difference .41092134. Both also predict perfect blank return. The two simple alternatives have equal peak rates **within each model**. The raw difference used for this blinded comparison does not replace the normalized ratio of the general theorem.

[Primary decision](reverse-test.csv) assigns the label recipe above .20546067 and ideal otherwise. With $n$ independent launches in each arm and adverse bias at most .002 per arm, Hoeffding gives directional error at most
$$
\exp[-n(.20546067-.004)^2].
$$
At **114 per arm** this is below .01. Use this only for the predeclared binary choice. An intermediate preparation or calibration error can fit neither. A wrong classification rejects the corresponding calibrated model. At $d=.25$ the difference falls to .0450834 and the analogous budget becomes 13,396 per arm. This held-out diagnostic and the following checks carry no additional confirmatory tests.

## Before interpreting a reciprocal ratio

Measure both peak rates at zero separately. Verify centering with symmetric displacements about both axes. Test shift transport on blank and driven inputs, closure of vacuum return and substitution of the two randomized mixtures on independent settings. A finite check of these controls cannot establish the exact assumptions of [the proof](reverse-proof.md). For the conditional precision bound use confidence intervals on the four positive probabilities in Eq. 3. An upper bound on the log difference uses the upper reverse offset, lower reverse peak, lower forward offset and upper forward peak. Allocate simultaneous error across the intervals and add bias before taking logs. The two-arm primary sample is not a four-rate precision claim.

The main systematic is loss between the underlying preparation and the recorded plane. Calibrate transmission and detector efficiency independently, together with dark probability, live time, timing gates, mode overlap, reference amplitude, split ratio and phase. Report all missed events. A common power efficiency $a$ in the countermodel gives forward quadrature variances $s_x=1+a(h-1)$ and $s_y=1+a(1/h-1)$ in vacuum units. Put $C=2/\sqrt{(1+s_x)(1+s_y)}$. The two predictions are $C e^{-2d^2/(1+s_x)}$ and $C e^{-2d^2/[h(1+s_y)]}$. At $a=.5$ the difference is .142922. Thus the raw decision can classify an imperfect source as the closer ideal option. Independent dark events multiply each rate by its own survival probability. Retire the nominal rule when joint calibration ranges exceed its bias budget.

## Ways to fail

* A shared instruction can be undone. In a classical drive let an unobserved memory keep an added random shift, and let the reverse operation subtract it before applying $S^{-1}$. Return is perfect. The same measured mixture prepared without the memory need not return, breaking substitution. The memory cannot be silently dropped from the input description.
* A fresh independent displacement **between** two ideal drives with real-coordinate standard deviation $\sigma=.1$ lowers the blank return to .959854. [Noise control](reverse-noise.csv) verifies that the convolution still holds with the actual return scan in place of the blank. Treating that scan as perfect would fail. A driven device is distinct from a passive reassignment of the time labels.
* The proof is insensitive to off-axis covariance in the ideal case. [1,400 stress cases](reverse-stress.csv) vary the sign and magnitude of correlation including determinant saturation, with two probe sizes, four gains and different axial imbalances. These test covariance inequalities. Some covariance pairs may lack a common physical implementation on a closed set of signals. No such extension is used in the test.

## Reproduction

Run [reverse.py](reverse.py) and [reverse_plot.py](reverse_plot.py) in the [replay environment](README.md#replay). Deterministic. Absolute target $10^{-8}$. [Rate table](reverse-data.csv) includes the smaller gain of 36J. [Sweep](reverse-sweep.csv) compares both orders with the independent random-shift score. [Quadrature](reverse-mesh.csv) integrates the two mixtures with 8 to 256 nodes per real direction, compared with the analytic Gaussian convolution at $(.27,-.44)$. At gain 2 and the ordinary-wave endpoint, the 8-node error is .022. All final errors are below $10^{-9}$. The code checks the rates against propagation of the known input variances and the ideal jitter response against the independent occupation-space matrix of 36S.

The experiment uses a single mode, a reverse setting, calibrated wave controls and one bit per launch. It gives an additional optical prediction under exact substitution and an inverse. Standard quantum mechanics already gives the same result for an ideal squeezed mode. The mechanism for a reciprocal response is open.
