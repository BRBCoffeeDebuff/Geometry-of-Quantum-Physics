# 85G · A photon read by adding local measurements

[Index](README.md) · [Prior work and test design](localsum-protocol.md) · [Program](localsum.py) · [Data](localsum-data.csv) · [Checks](localsum-checks.csv) · [Trials](localsum-trials.csv) · [Replay](README.md#replay)

**The signal paths can stay apart.** Put one reference beam next to each path and measure a signed wave component there. A later observer adds the signed readings and checks whether their sum is unusually far from zero. A single photon changes the spread of the sum, even though the average sum remains zero.

In the [64-path test](warmfront.md) this changes the alarm rate by **19.36 percentage points**. Moving every reference through the same random angle does nothing. Giving each reference an independent unrecorded random sign leaves **0.30 points** for this sum. A common rule for rotating two wave components does not align 64 separate instruments. The experiment needs a shared *relative* calibration. The result is available only where the records have come together.

![Quadrature densities with a two-sided alarm and how three reference policies behave with increasing path count](localsum.png)

## Known construction and exact comparison

[Array homodyne detection and two-mode experiments](localsum-protocol.md) supply this construction. In vacuum standard deviations, site $j$ measures $X_j=e^{-i\theta_j}b_j+e^{i\theta_j}b_j^\dagger$. Different sites commute. Add with real weights $r_j$, $\sum r_j^2=1$. This is exactly a quadrature of the normalized mode $u_j=r_j e^{i\theta_j}$, by linearity. The optical inputs need never be transported to a common receiver. The statistic uses a shared phase reference, local interference with reference light, classical communication and the ideal bright-reference limit. No earlier decision at a single site is implied.

Keep the [same input and channel](warmfront.md). In mode $u$ the incident state is a mixture of vacuum and one photon with one-photon weight $h=u^\dagger G u$. A blank gives a normal sum of variance $1+2\mu$. Express the sum $Y$ in those blank standard deviations. Its characteristic function on signal shots is

$$
 e^{-t^2/2}\left(1-\frac{\eta h}{1+2\mu}t^2\right).
$$

Indeed the input vacuum characteristic function is $e^{-t^2/2}$ and the first oscillator state multiplies it by $1-t^2$ since its quadrature density is $x^2\phi(x)$, with $\phi$ standard normal. Replace the input argument by $t\sqrt{\eta/(1+2\mu)}$ and multiply by the remaining Gaussian noise factor. Hence

$$
 p_1(y)=\phi(y)\left[1+\frac{\eta h}{1+2\mu}(y^2-1)\right].
$$

The best contrast for this sum selects $|Y|>1$. Integration by parts gives

$$
 d=2\Phi(-1),\qquad a-d=2\phi(1)\frac{\eta h}{1+2\mu}.
$$

Here $\Phi$ is the standard normal cumulative distribution. At $\eta=.6,\mu=.25$ the blank probability is .31731 and a matched mode gives .51089. The gap is smaller than the .384 obtained by matched photon counting. A single site's marginal has $h=1/n$ on the uniform wave regardless of the other reference settings.

## Phase errors and controls

On equal paths with matched magnitudes, phase errors $\epsilon_j$ give $h=|\sum_j e^{i\epsilon_j}/n|^2$. Common drift preserves one. Alternating signs on an even array give zero. Independent identically distributed errors give $E h=1/n+(1-1/n)|E e^{i\epsilon}|^2$. For Gaussian width .8 radians the 64-site contrast becomes .10350. Independent fair signs give $E h=1/n$. This is a result for the sum. If the signs are logged they can be undone, and even unlogged signs leave a change in the full set of squared readings.

A site alone sees exactly the same marginal whether the other sites align or reverse. The pulse and the references are supplied beforehand. There is no use of a distant setting to alter a local signal or timestamp. Joint readout has a communication delay.

## Independent checks and instrument

Run **localsum.py** per the index, seed 8507. The [number-state check](localsum-checks.csv) sums normalized oscillator wavefunctions weighted by the returned photon count law at three cutoffs. The [independent simulation](localsum-trials.csv) draws a full vector of local quadratures before summation. In coordinates rotated by the chosen reference phases the one-photon wavefunction is proportional to $(c+is)\cdot x$ times the product vacuum wavefunction, with real and imaginary parts $c,s$ of the normalized amplitude vector. Its squared modulus is a mixture with weights $\|c\|^2,\|s\|^2$. Along the selected real direction replace one vacuum Gaussian by a random sign times the square root of a chi-square variable with three degrees of freedom, then add independent thermal beam splitter fluctuations. This samples the joint measurement only. It supplies no joint values for incompatible quadratures. Deterministic checks passed $10^{-8}$ and the largest marginal discrepancy in 61,440 shots per setting was 3.36 standard errors.

For one primary comparison randomize common versus independently shuffled signs on 64 paths. Use the same signal preparation and standardized sum. The predicted difference is .19055. With 50,000 independent trials per arm the two-sided .001 Hoeffding allowance is .01233. Calibrate the relative phases, common-mode electronic pickup, background covariance, effective transmission, reference strength and source purity separately. Use an independent blank calibration for normalization. Reject the idealized apparatus only past the full prediction range enlarged by sampling and calibration error. Include missed and saturated readings with worst-case bounds. Other variants are numerical controls.

A classical random field with matching second moments reproduces the change of variance. Its full density still depends on the noise and input model. This calculation explains the role of phase in detecting a supplied photon. A finite reference, the cost of its distribution, the action unit and the origin of a single outcome remain separate questions.
