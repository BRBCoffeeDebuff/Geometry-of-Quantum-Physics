# 64O · Can a perfect color label coexist with a timing beat?

[Index](README.md) · [Prior work and test design](beatlabel-protocol.md) · [Program](beatlabel.py) · [Data](beatlabel-data.csv) · [Clock grid](beatlabel-steps.csv) · [Finite bands](beatlabel-band.csv) · [Trials](beatlabel-trials.csv) · [Replay](README.md#replay)

Two colors can produce a beat. Repeated detections favor some parts of the beat cycle. Can each of those detections also tell us **with certainty** which color arrived?

In an ordinary joint quantum measurement the answer is known. A perfect frequency label rules out the beat between the two colors. Our count model, taken on its own, leaves a loophole. One could simply draw an energy from the spectrum and draw a time independently from the interference pattern. Each list would look right.

There is a way to expose this choice. Compare two arms with and without the final mixer. **Keep the color attached to each time** and add up the records over the two exits. A physical extra assumption is that a lossless final mixer preserves that combined histogram. For one suitable delay, preserving it at two phase settings alone already rules out any modulation with perfect labels.

![The separate-draw model changes the blue histogram on recombination. Timing contrast is constrained by the label error.](beatlabel.png)

## Preparation and observable

Use two normalized action modes, called red and blue, with the same spectral shape translated by angular frequency $\Delta>0$. Their disjoint supports have width less than $\Delta$. Use clock phase $\theta=\Delta t\bmod 2\pi$ relative to the source. A flat phase response and the Fourier convention $e^{-i\omega t}$ give the usual intensity on this clock,
$$
 [a^2+b^2+2ab\cos(\theta-\phi)]\,d\theta/(2\pi)
$$
for mode amplitudes $a,b e^{i\phi}$ with $a,b\ge0$. Indeed folding time retains Fourier coefficients only at lags $k\Delta$. Within these two bands only zero and $\pm\Delta$ have overlap. Use $a^2+b^2=1$ for one excitation and unnormalized intensities for the branches. This clock does not measure a flight time or select a minimum path.

Let $M_y(a,b)$ be the nonnegative **mean measure of reports** of color $y$ around the clock at relative phase zero. The following is a conditional model of the mean. It does not require a quantum probability operator, a Poisson output law or a probability density in time.

1. The integrated mass is $p_y a^2+q_y b^2$, calibrated on red and blue, as for a tag obtained by coarse energy bins in [64B](colorcost.md) with sharp payment and no background. Here $p_y,q_y$ are known conditional probabilities. A further loss outcome is possible. The two sharp tags use $(p,q)=(1,0),(0,1)$.
2. Varying relative phase by $\phi$ translates this measure by $\phi$. Overall phase has no effect. Single-color clocks are uniform. Start with a calibrated neutral half split, $M_y(a/\sqrt2,b/\sqrt2)=M_y(a,b)/2$. This last condition holds for per-excitation frequencies times branch probabilities and must be checked for a nonlinear intensity meter.
3. Split equally into two arms. The second applies phases differing by $2\delta=2\pi/3$ on the two modes. Set its common phase to align red with the first arm or align blue instead. Require **at every input** that recombination by an ideal balanced coupler preserves the sum of the two measures for each tag. The two open arms include the actual relative phase shift. This is not a requirement that the delayed clock equal the undelayed one.

Only the integrated law in condition 1 comes from the earlier work. The paired histograms, phase response and optical assumptions are additional premises.

## Why the sharp label eliminates every harmonic

Let $H_k(a,b)=\int e^{ik\theta}\,dM_y(a,b)$ for $k\ne0$. Align red. Removing the common phase of the beat at the arm midpoint, the open sum is $\cos(k\delta)H_k(a,b)$. On recombination one output has amplitudes $a,b\cos\delta$ after the same phase correction. The other has only blue and hence zero harmonic. Thus
$$
 H_k(a,b/2)=\cos(k\pi/3)\,H_k(a,b). \tag{1}
$$
The other alignment gives the same equation with $a$ halved. For a sharp **blue** tag, positivity bounds the magnitude on the left after $j$ halvings by $4^{-j}b^2$. The multiplier on the right has absolute value at least $2^{-j}$ for every integer $k$. Let $j$ increase. Every nonconstant harmonic vanishes. Switch the alignment to prove the same for red. Uniqueness of finite measures from their Fourier coefficients gives the uniform clock. The proof never assumes a sinusoidal response.

For a noisy blue tag, after $j$ halvings,
$$
 |H_1(a,b)|\le 2^j p_y a^2+2^{-j}q_y b^2.
$$
An absolute complex defect $d_i$ in (1) at input $(a,b/2^i)$ adds at most $\sum_{i=0}^{j-1}2^{i+1}d_i$ to this bound. At equal shares with symmetric confusion $\epsilon$, apply the other alignment to the red tag. Three steps bound twice the magnitude of the summed first harmonic by $2(8\epsilon+(1-\epsilon)/8)=.4075$ when $\epsilon=.01$. Only for a sinusoidal total histogram is that twice-moment statistic ordinary visibility, capped at one as in the plot. The exact conclusion requires all the calibration hypotheses, including their accuracy on attenuated inputs.

A half-beat delay has $\cos\delta=0$. It kills the incident first harmonic in the open sum already. Both alignments at that delay can miss the counterexample below.

## Standard comparison and deliberate failure

In the conventional calculation each positive effect satisfies $|E_{12}|\le\sqrt{E_{11}E_{22}}$. Integrate over time, use Cauchy–Schwarz for each tag, and sum. Equivalently use the [prior compatibility bound](beatlabel-protocol.md). At equal shares the visibility is at most $\sum_y\sqrt{p_yq_y}=2\sqrt{\epsilon(1-\epsilon)}$, or .1990 at 1% error. Transmitting amplitudes $\sqrt{p_y},\sqrt{q_y}$ to each tag and then measuring the folded clock attains this value. The same filtered intensity follows from ordinary linear waves. A sharp classification of frequency bands is weaker than measuring the exact energy in those bands.

For the failing response, at each exit use the full unfiltered clock and give each mark an independent tag with probability $(p_y a^2+q_y b^2)/(a^2+b^2)$ at that exit. Set a blank to zero. All integrated tags and the unlabelled mean clock obey the required balances, since the coupler preserves intensity at every time. Even [64B's joint count and total energy](colorcost.md) can be retained by assigning independent spectral frequencies at the prescribed rate to Poisson events. The **combined** tag and clock balance fails. This is a hypothetical nonlinear response to a known field, outside ordinary single-copy quantum measurement.

## Numbers and decision

At balanced input, $\phi=0$ and 1% color error, use the score $\mathbf1_{\rm blue}\cos(\theta-\pi/3)$ for red alignment. A missing report scores zero. The model comparison uses one excitation, with a gate containing the entire pulse and both exits. Include extra, invalid and dark events in a declared error budget and assign ambiguous trials zero. Triggered high-power detector energy cannot itself verify a frequency tag.

| Model | Open mean | Recombined mean | Simulated difference |
|---|---:|---:|---:|
| Filter and clock | .02487 | .02487 | .00156 |
| Separate draws | .12500 | .05150 | −.06933 |

[Trial simulation](beatlabel-trials.csv) uses seed 64015 and 50,000 launches per setting. Reject paired balance for absolute difference above .04 given absolute systematic error at most .005. The two-sided sampling bound is $2\exp[-50000(.035)^2/4]<5\times10^{-7}$ by Hoeffding. With the stated broken model even the adverse margin is .0285, giving missed rejection below .00004. Include the separate risk of calibration error. Measure arm transfer, differential loss, color leakage, timing jitter, clock phase, and detector linearity at each brightness. Randomize configurations and keep every launch.

Run **python3 -B beatlabel.py**. Two explicit couplers, independent [circular quadrature](beatlabel-steps.csv) and the overlap formula agree within $10^{-10}$. Finite-width modes require care. The exact iteration uses constant phase steps on each band, realized in the ideal model by a two-mode phase operation. A literal delay also changes phase *inside* each band. The [literal-delay check](beatlabel-band.csv) uses a uniform spectrum of width .2 at unit separation, delay $2\pi/3$, and compensation at red center. The broken prediction becomes −.07236145, changing by less than $5\times10^{-9}$ from 512 to 2,048 cells. The filter comparison still cancels. A physical delay alone does not perform the exact iteration on finite-width modes.

This establishes an obstruction conditional on a testable joint balance. It is weaker than the conventional visibility bound at finite error. It does not derive the amount of action or justify attaching an exact spectral energy to an independently sampled arrival time.
