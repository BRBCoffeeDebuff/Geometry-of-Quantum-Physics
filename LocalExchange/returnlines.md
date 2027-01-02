# 84F · A return trip removes the cable phase

[Index](README.md) · [Prior work and test design](returnlines-protocol.md) · [Program](returnlines.py) · [Data](returnlines-data.csv) · [Phase cycles](returnlines-trials.csv) · [Line changes](returnlines-lines.csv) · [Mesh](returnlines-mesh.csv) · [Replay](README.md#replay)

**Use the same wire in both directions.** Inject a tone, turn part of it into a different tone, and measure the returning signal. Then interchange the two frequencies. For example one wave goes out at frequency 1 and comes back at frequency 3. The other goes out at 3 and comes back at 1. Both have experienced exactly the same two cable losses. Their ratio tells us about the moving gate.

That ratio distinguishes a switch on the raw field from one on the action coordinate. It still leaves the two orientations of time in the filter calculation indistinguishable. With three frequencies we can also extract the quarter turn from [84E](foldedsigns.md), without knowing the cable phases.

![Random reciprocal lines give a spread of phases before cancellation and three separated values afterwards. Unequal outgoing and return lines defeat the ratio.](returnlines.png)

The method needs a calibrated source and readout **at the near end**, locked to one clock. It does not require knowing the field at the far end of the wire. Reciprocity of the wire is an independent physical premise. The converter may itself behave differently in the two directions.

## What the instrument reads

Take a matched scalar access line at each positive frequency $m=1,2,3$ in units of a common drive frequency. Exclude multiple reflections and unwanted side paths. Let $g_m$ be the nonzero complex transmission at that frequency, the same from the measuring plane to the gate and back in power-wave normalization. Reality gives $g_{-m}=\bar g_m$. This is a **complex** reciprocity condition, stronger than matching power losses. The measured coefficients of opposite signs of a real input can still be separated.

Drive a periodic real gate with Fourier coefficients $C_j$, $C_{-j}=\bar C_j$, real $C_0>0$ and $C_1,C_2\ne0$. Require repeatability over one measurement cycle. Use the coordinate family
$$
 H_m=|m|^\alpha e^{i\lambda\alpha\pi\operatorname{sgn}(m)/2}.
$$
Divide the incident field by $H$, multiply the result by the gate in time, then multiply by $H$ at the output. This only specifies the tested nonzero-frequency response. The comparison does not require a rule at DC or any interpretation of the conjugate of a real input as a second beam. The measured complex transfer for positive receiver $y$ and signed input $x$ is
$$
 T_{y,x}=g_y g_x C_{y-x}\frac{H_y}{H_x} .\tag{1}
$$
For each positive input $x$ use positive-frequency coefficients 1 and $i$ in turn, with the conjugate on the negative side. If the received values are $z_0,z_{90}$, then $T_{y,\pm x}=(z_0\mp i z_{90})/2$. Subtract separately bounded offsets. These readings use power amplitude, with squared modulus proportional to power. Using photon flux normalization at one end and power at the other would alter the result.

## Two predictions with no fitted line factors

Take the absolute value of the forward and reverse conversions. The gate coefficients have equal magnitudes. Therefore
$$
 |T_{3,1}|/|T_{1,3}|=3^{2\alpha}.
$$
This equals 1 for the raw field and 3 for either half-order control, a ratio of amplitudes. An experiment comparing powers would square it.

For the phase form the product
$$
 P=T_{1,-1}\,\overline{T_{3,1}}\,T_{3,2}\,T_{1,2}\,\overline{T_{2,2}}.
$$
The first factor contains the conjugated incident coefficient. Substitution gives
$$
 P=|g_1|^4|g_2|^4|g_3|^2\,|C_2|^2 |C_1|^2 C_0
 \,(9/4)^\alpha e^{i\lambda\pi\alpha}.
$$
Indeed the first two factors pair the two conversions using harmonic 2. The next two supply opposite signs of harmonic 1. The last removes twice the phase at frequency 2. All other line phases cancel. A clock offset of the drive also cancels. Even a different fixed clock offset per **input pair of quadrature probes** cancels, since each pair of opposite harmonic phases comes from one input. Relative phase slips between receivers or between the two quadrature launches are different.

Thus the three phases should be $0,+\pi/2,-\pi/2$ for raw, retarded and advanced respectively. This is a closure phase built for signed frequency conversion. The [general cancellation principle](returnlines-protocol.md) is familiar from interferometry.

## What the data cannot tell us

With different lines on the outward and return legs, call their factors $p_x$ and $q_y$. For any nonzero $H$ satisfying reality, the raw device with $p_x=g_x/H_x$ and $q_y=g_yH_y$ has **all** the same measured coefficients as (1), even if additional gate settings are tried. A constant positive rescaling of $H$ changes none of the predictions. At the three tones one may take $|g_m|=.7$ and $H_m=\sqrt{m}\exp(i\pi/4)/3^{1/4}$ for positive $m$. All the required line magnitudes are below one. Arbitrary values at finitely many tones do not establish a causal broadband realization. The example shows the ambiguity in the specified response data. Changing only the direction-dependent phases suffices to spoil the phase comparison.

The advanced half integral here is a sign control on Fourier data, with no claim of a physical influence from the future. A finite set of observations does not certify causality. A conventional driven wave system, classical or the coherent response of a linear quantum device with the requisite ancilla noise, gives the same mean products if it has the same transfer. Neither a discrete photon law nor an action unit is inferred.

## Reproduction and finite decision

Run **python3 -B LocalExchange/returnlines.py** in the [replay environment](README.md#replay), seed 8406. Use a .5 constant term, cosine amplitudes .24 and .20 with phases .63 and 1.10, and line transmissions of magnitudes .83, .81, .72 with phases .5, 1.8 and −1.1 radians. The numerical test filters real time series, changes quadratures and takes the return Fourier coefficients. Compare to (1) independently. All resolved cases including extra harmonics pass $10^{-10}$ at 32 points. The [mesh](returnlines-mesh.csv) includes unresolved grids.

The prospective comparison uses 2,000 independent cycles of six input launches, recording the three outputs simultaneously. Allow arbitrary dependence between readings in a cycle, with each centered complex read error bounded in modulus by .025 and systematic complex error at most .001 per demodulated mean. Since phase cycling averages two estimates, the same .025 bound holds on centered coefficient error. A simultaneous 99% radius on all six mean phasors is
$$
 e=.001+2(.025)\sqrt{\log(4\cdot 6/.01)/2000}=.00412\ \text{approximately}
$$
by two-sided Hoeffding and the union bound over real coordinates. Use magnitude intervals $\max(0,|\hat T|-e)$ to $|\hat T|+e$ for the ratio, allowing an unbounded upper end if necessary. For each product factor with $|\hat T|>e$, the phase error is at most $\arcsin(e/|\hat T|)$ by the tangent to its confidence disk. Add the five angles and use circular distance. If any disk includes zero or the sum reaches $\pi$, make no phase exclusion. Reject an order and orientation if either simultaneous interval excludes it. Calibrate leakage, receiver phase coherence, offsets, multiple reflections, independence and line reciprocity before relying on the budgets. The simulations use bounded random phase noise, with no real calibration data.

The retarded sample gives an amplitude ratio 3.010, interval [2.582,3.554] and phase $1.566\pm.232$ radians. The raw phase is $.007\pm.251$. The extra-harmonic and delayed controls pass. Removing harmonic 1 makes the phase inconclusive. A quarter-turn receiver slip makes the retarded phase appear raw even as the ratio still favors the half-order law. The nonreciprocal imitation reproduces **both** predictions. Across [300 randomized checks](returnlines-lines.csv), the noiseless formulas survive all reciprocal phases and losses tested.

**Assessment.** Reciprocity can replace detailed cable calibration. The five-factor test is more involved than measuring the wave at the gate and is useful only if the reciprocal path is easier to verify. It checks a proposed fractional order. It does not yet show what coordinate is forced by the complete collection of such comparisons.
