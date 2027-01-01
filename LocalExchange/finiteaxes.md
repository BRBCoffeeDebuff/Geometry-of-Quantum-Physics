# 77Q · A finite comparison for two intensity channels

[Index](README.md) · [Prior work and test design](finiteaxes-protocol.md) · [Program](finiteaxes.py) · [Data](finiteaxes-data.csv) · [Checks](finiteaxes-checks.csv) · [Designs](finiteaxes-grid.csv) · [Controls](finiteaxes-controls.csv) · [Trials](finiteaxes-trials.csv) · [Replay](README.md#replay)

**A finite menu of optical settings can work if we know what the meter can distinguish.** Let the receiver see two intensities separately. It may click only on the highest peak, require both peaks, or use complicated electronics. Increasing one intensity while holding the other fixed must never decrease the chance of a flash. The meter must not receive additional phase or setting information.

This still allows the bright-slot detector that defeated the first dimming comparison. To test it, split the two individual pulses in a slightly different way from the combined pulses. The difference leaves a margin for the rounding of a physical dial. It is particularly important near an almost dark port.

![Stretched single settings protect the comparison near a dark port. The second plot shows the number of grid bands needed by one sufficient estimate.](finiteaxes.png)

The cost is high. The design has 256 single settings and **131,072 possible combined settings**. Each pulse uses only one, and two adjustable angles select a combined setting. This proves finite feasibility in a model. It does not establish the simplest design or that a particular instrument can meet the tolerances.

## Exactly what the instrument does

Use two complex input amplitudes with intensities $x,y$ and no other accepted optical modes. Select one of the four [77O connections](halfsum.md#a-test-of-the-whole-response-class) uniformly after preparation. Apply route transmissions $s$ for either individual, $b$ for full and $h$ for dim total, identical on both arms of each combined setting. Apply a passive splitter **after** that selection. The two readout intensities sum to the transmitted intensity.

* For a combined connection choose an axis on the ordinary unit sphere from the following finite list. Divide the polar angle into $n$ equal bands and azimuth into $2n$ equal slices. Choose a cell with probability equal to its area divided by $4\pi$ and use its angular midpoint. Thus polar band $i=0,\ldots,n-1$ has weight $[\cos(i\pi/n)-\cos((i+1)\pi/n)]/2$. Conditional azimuth is uniform. An axis $(\theta,\phi)$ corresponds to the first output amplitude $\cos(\theta/2)A+e^{-i\phi}\sin(\theta/2)B$ for transmitted inputs $A,B$. Both combined connections use the same list.
* For a single connection choose $j$ uniformly among $0,\ldots,k-1$. Put $v_j=(j+.5)/k$, $\rho=.982$ and $a=(1-\rho)/2=.009$. Set the fraction going to the first output to
$$
q_j=\max(0,\min(1,(v_j-a)/\rho)).
$$
Use the complementary physical splitter setting for the other input if necessary. The prescribed **output** fraction law is the same for both.

Use $n=k=256$. The choice distributions differ between connections but never depend on the actual light. Fresh random choices, isolated controls and one common response $f(I_1,I_2)$ are essential. Even a memory-dependent $f$ is allowed conditionally on the full past. This restriction to two intensities excludes [77P's angular counterexample](turnbefore.md). Its response along an arbitrary ray was monotone but its angular acceptance need not be increasing in each intensity separately.

## Proof by pairing possible inputs

Hold the initial pulse fixed. We will construct a mathematical pairing of the settings. It is never used to steer the instrument. A single uniform sphere direction $w$ determines a cell and an ideal output fraction
$$
u=(1+w\cdot r)/2,
$$
where $r$ is the input's normalized Bloch vector. This formula follows by expanding the splitter amplitude. Projection of uniform spherical area onto any one axis is uniform on $[-1,1]$. Hence $u$ is uniform on $[0,1]$ **for every fixed input**. The combined setting uses the selected cell center. For comparison only, pair it with single label $j=\lfloor ku\rfloor$ (assign the null endpoint to the last bin). These have exactly the two implemented marginal distributions. The zero pulse has equal responses on all paths.

Let $p$ be the combined first-output fraction and $q$ the paired single fraction. The angle between $w$ and the selected axis is at most $\pi/n$ by going first along a meridian then along a latitude. An additional axis error $\alpha$ thus gives
$$
|p-u|\le e=\pi/(2n)+\alpha/2.
$$
The second fractions have the same bound. Suppose $|q-q_j|\le\delta$. If $q_j>0$ then $\rho q\le v_j-a+\rho\delta$. Thus $p\ge\rho q$ provided
$$
e+\frac1{2k}+\rho\delta\le a .
$$
Apply the same reasoning to the complementary fraction. If a nominal fraction is zero and $\delta=0$, its inequality holds automatically. With leakage $\delta>0$ only an almost dark combined output can fail this last step.

For either component $\sqrt p$ is the absolute sine or cosine of half an angle. Thus $|\sqrt p-\sqrt u|\le e$ even near zero. The event $p<\rho\delta$ implies $u<(\sqrt{\rho\delta}+e)^2$. Including both ends, the exceptional probability is at most
$$
\epsilon=2(\sqrt{\rho\delta}+e)^2.
$$
At $\alpha=.0008$ radians and $\delta=.0001$ the required margin is .00858725, below .009. The exception bound is .000541 rounded up. One may set the bound to zero for exact endpoints and no endpoint error.

Require $s/b\le\rho$ and $s/(2h)\le\rho$. Off that exceptional set the full total then dominates the larger single pulse **in each component**, since $x+y\ge\max(x,y)$. The dimmed total dominates the smaller, since $x+y\ge2\min(x,y)$. Monotonicity of $f$ and the correct setting marginals imply
$$
P(\mathrm{success})=\tfrac12+(r_L+r_R-r_B-r_H)/4\le\tfrac12+\epsilon/2 .
$$
Here the worst possible difference of the two sums on bad draws is two. This argument allows abrupt jumps and correlated intensities. The extra success allowance is at most .000271. No optical instrument needs to read $r$, $u$ or a winning label.

### Controls and boundaries of the proof

A uniform unstretched midpoint rule for the singles can fail. Put all the light in one input at equal single and full route transmission. The first combined fraction can reach $(1-\cos(\pi/(2n)))/2$ but the smallest single fraction is $1/(2k)$. A detector threshold between them accepts every nonempty single and misses some totals. For this particular example the dimmed total also contributes to the **four-rate** comparison. The [control table](finiteaxes-controls.csv) demonstrates failure of the individual dominance step only. It is not a four-rate violation. The unrotated peak example in [77P](turnbefore.md) does violate the four-rate inequality.

If the combined input ratio varies with the mixer setting, the common $r$ used in the proof is lost. Fixed equal arm attenuation within each route, or independent bounds on its effect on the realized axis and intensity, must be checked. Extra pulse shapes, complex phase information, electronic side signals and hysteresis driven by the current setting are outside this model. A common error in the distribution of a finite list can be bounded in total variation from its setting weights. Seeing similar average powers is insufficient.

## Quantum comparison and fixed decision

Use the [77P source, detector and gate](turnbefore.md#quantum-reference-and-fixed-decision), with one identical photon in each input mode, route transmissions $(.96,.98,.50)$ and intrinsic output efficiencies $(.98,.94)$. The inequalities hold with nominal ratios .979592 and .96. Match throughput for every setting, probe both ports and phases independently, and include missed gates, source fidelity, isolation, dark probability and recovery as before. The quantum response depends on output occupations and hence on whether the photons bunch. Equal mean first fractions for the two single distributions give the same one-photon probability as in 77P.

The combined probability of split occupation is $M=\sum_i w_i\cos^2\theta_i$. At $z=\pi/(2n)$,
$$
M=\tfrac14[1+\sin z/\sin(3z)] .
$$
Indeed $w_i=\sin z\sin\theta_i$ and $4\sin t\cos^2t=\sin t+\sin(3t)$. Summing the odd-grid sine progression proves the identity. Each bunched result has probability $(1-M)/2$. Numerical integration gives $M=.3333375\ldots$. A first formula for $M$ had the wrong coefficient and failed comparison with the implemented optical weights.

Use a total conditional allowance .004 including the .000271 leakage allowance, finite weight errors, residual calibration errors and all other biases. Use .001 joint calibration risk, at most .01 dark probability and .01 arbitrary source replacement. At the registered settings the nominal quantum success probability is .52902334. The controlled lower bound is .519733. The ceiling under the ordered model is .504. From **15,389 successes in 30,000 scheduled attempts**, reject the ordered classical model with its controls. Count every attempt. [Binomial tails](finiteaxes-trials.csv) give sampling risk .000966 rounded up and power above .9906. The two proposed 77P and 77Q tests together have combined false-rejection risk below .004 including calibration. No laboratory data.

## Replay

Run **python3 LocalExchange/finiteaxes.py** in the [replay environment](README.md#replay), seed 77017. [Direct optically weighted rates](finiteaxes-data.csv) use five responses and five inputs. The [resolution scan](finiteaxes-grid.csv) separates the proof condition from the performance of a chosen example. In 524,288 [random paired inputs](finiteaxes-checks.csv) under adverse errors the empirical exception fraction was .000242. These samples test the proof but do not estimate a laboratory rate. The independent trigonometric and occupation calculations agree to better than $10^{-9}$. The statistical check uses 50,000 synthetic batches.

The finite construction moves the burden from exact continuous randomization to two calibrated intensity channels, a slight transmission advantage and a large list of axes. Look for a lower-cost way to obtain the same ordering.
