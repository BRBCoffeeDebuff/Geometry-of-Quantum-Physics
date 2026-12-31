# 64S · How empty can a dim time window be?

[Index](README.md) · [Prior work and test design](dimclock-protocol.md) · [Program](dimclock.py) · [Data](dimclock-data.csv) · [Trials](dimclock-trials.csv) · [Finite bands](dimclock-steps.csv) · [Replay](README.md#replay)

How empty can the dim part of a beat get if the same clock also names the color? Keep the clock running and compare three configurations. First count **all** reports in the dim window with the two arms open. Next close the mixer so that one exit receives only blue and count its blue reports there. Finally make that exit receive only red and count its red reports there. Always use rates per launch.

If mixing preserves the total number in each tag and window on average, the last two rates added together cannot exceed the first. Each spends a different part of the open count. This is useful even if the detector is too complicated to reconstruct, as in [64R](tinyripple.md).

![Open clock distributions and the signed excess as the phase is varied. The shaded interval is the only window used.](dimclock.png)

## Three counts

Use the two-mode preparation and beat phase $\theta=\Delta t\bmod 2\pi$ of [64O](beatlabel.md). Mix two arms on a real 50:50 coupler. In the second arm apply $D_B=\operatorname{diag}(1,e^{2i\delta})$ for the blue exit test or $D_R=\operatorname{diag}(e^{-2i\delta},1)$ for the red exit test. The two arm operations differ by an overall phase. Open reports from the arms must have the same means in these two arrangements for each tag. This follows for phase-blind local detectors, or in the mean with a uniform random launch phase and no inter-arm reference. Test it separately with the mixer removed.

Write $O_y$ for the two open arms summed for tag $y$ in one specified gate. Write $C_y$ for tag $y$ at the minus exit when using $D_y$. Assume that in each of the two closed settings the mean for its chosen tag summed over both outputs equals $O_y$. Then positivity alone gives
$$
 C_B\le O_B,\qquad C_R\le O_R,\qquad
 \boxed{S=C_B+C_R-O\le 0},\qquad O=O_B+O_R .
$$
The argument works for any fixed nonnegative weight of time. It requires no particular clock shape, perfect cancellation, equal tag accuracy, efficiency correction or hidden winning port. Other disjoint records included in $O$ can only weaken it. A positive imbalance allowance on each tag adds to the bound. If open arms differ, measure each matched open tag separately. Observing $S\le0$ is insufficient to prove either balance.

## How a familiar quantum limit emerges

For the numerical predictions only, take one excitation with incident amplitudes $(1,e^{-i\delta})/\sqrt2$, equal lossless links and symmetric color error $\epsilon\le1/2$. Pure colors have uniform clocks. Suppose the equal-weight clock has unit mass, a sinusoidal beat of visibility $V$ and the phase of the input, with neutral attenuation. The open arm phases are $\pm\delta$ so the open sum has density $(1+rV\cos\theta)/(2\pi)$ with $r=\cos\delta>0$. Each minus output $(I-D_y)z/2$ has mass $(1-r^2)/2$ in the selected color alone. For $|\theta-\pi|\le w$,
$$
 O=\frac{w-rV\sin w}{\pi},\quad
 C_B+C_R=(1-\epsilon)(1-r^2)\frac{w}{\pi},\quad
 V\frac{\sin w}{w}\le\frac{\epsilon}{r}+(1-\epsilon)r .
$$
If the same law holds at all these settings, minimize at $r=\sqrt{\epsilon/(1-\epsilon)}$ and take $w\downarrow0$. This yields the established quantum visibility limit $2\sqrt{\epsilon(1-\epsilon)}$ [from compatibility](dimclock-protocol.md). For perfect labels take $r\downarrow0$ through positive values. At exactly zero the open interference disappears and the comparison loses sensitivity. An additive imbalance $b$ costs $\pi b/(r\sin w)$ in the visibility inference. The ideal limit would be a poor choice for an experiment.

The ordinary optical and single-excitation quantum calculation sends amplitudes through filters $(\sqrt{1-\epsilon},\sqrt{\epsilon})$ and $(\sqrt{\epsilon},\sqrt{1-\epsilon})$, then squares the summed amplitude in each clock channel. This attains the limit. For a deliberately different field rule, draw color and ideal unfiltered time independently at each output using that output's spectrum. This gives $V=1$ while preserving both individual histograms under mixing. The joint histogram fails.

## One proposed instrument

Use a heralded two-frequency excitation, two matched paths, a phase mask and interchangeable final coupler. Fix $w=\pi/3$, $r=.4$ and $\epsilon=.01$. Stamp a color, port and beat phase on every valid event. Count the three indicators above in randomized blocks of 100,000 independent launches per configuration. A miss or ambiguous launch scores zero. Retain these and multiple hits in the raw log. Calibrate color confusion, spectral phase, throughput, response to a blank, timing jitter, phase drift, accidental and second excitations, and recovery on independent inputs. Check open equivalence, including whether switching changes the detector. The comparison concerns mean recorded reports, subject to the measured budget for lost and invalid trials. It gives no rule equating a fractional field deposit with a click.

| Rule | Open | Blue partial | Red partial | Expected excess | Simulated excess |
|---|---:|---:|---:|---:|---:|
| Joint filter | .311391 | .138600 | .138600 | −.034191 | −.03571 |
| Independent draws | .223068 | .138600 | .138600 | +.054132 | +.05676 |

With total adverse bias bounded by .006, reject the specified conjunction for $\widehat S>.025$. One-sided Hoeffding error is at most $\exp[-2(10^5)(.019)^2/3]<3.6\times10^{-11}$ for the single registered test, plus calibration risk. Missed rejection under the nominal independent model is below $4\times10^{-16}$ with the same allowance. These are design figures. At wrapped Gaussian timing jitter of one radian the excess falls to .01075 and the proposed test loses power. Plain guessing at $\epsilon=.5$ removes the distinction.

## Reproduction and a failed control

Run **python3 -B dimclock.py**. Seed 64019. Complex propagation through both couplers with midpoint quadrature agrees with the zero-width expressions within $10^{-8}$. For rectangular bands of width .2 at separation one and a literal delay $2\delta$ compensated at one carrier, the final excesses are −.0352764 and +.0521745. These are finite-band examples. The simple formula used a phase constant on each band.

An early implementation mistakenly removed the filters in the open comparison. It returned .223068 for the genuine filtered open rate and would falsely accuse that detector of failure. Summing records from the two filtered channels fixes it. This is a physical control as well as a programming check.

The raw inequality is simpler than fitting a detector. Its strong visibility interpretation still assumes a sinusoid. Can a finite comparison bound irregular clocks too?
