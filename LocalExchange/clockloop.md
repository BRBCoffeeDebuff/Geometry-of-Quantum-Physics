# 64V · What a randomized four-arm comparison can see

[Index](README.md) · [Prior work and test design](clockloop-protocol.md) · [Program](clockloop.py) · [Data](clockloop-data.csv) · [Gates](clockloop-gates.csv) · [Trials](clockloop-trials.csv) · [Replay](README.md#replay)

What did the [partial comparisons](halfclock.md) throw away? Put back all the exit reports. A four-arm mixer has a useful feature. One output is a quieter version of the **same** two-color wave. Each other nonempty output has only one color and therefore a flat clock.

Turn one phase knob at random. Give each time stamp a signed weight from that knob. The change on inserting the mixer isolates precisely the part of the clock pattern left over after removing the average and the ordinary beat. It even works if some reports are concentrated at single times.

![A thirteen-peak clock evades all twelve evenly spaced settings. Randomized angles expose its thirteenth harmonic.](clockloop.png)

**Scope.** This is a conditional identity for one measured clock distribution. It uses neutral attenuation at the powers in this device. It makes no claim of stable recovery of a response at other color ratios, where [64R](tinyripple.md) applies. A single weighted histogram contains many numbers. A finite test of one score can only certify that score.

## Build the return with two pairs of couplers

Let $m$ be uniform probability on the circle and $M$ the reference time distribution for equal powers and relative phase zero, with $\theta=\Delta t\bmod 2\pi$. Use the lossless calibrated preparation in [64S](dimclock.md), with local identical readouts, no common phase reference, translation of $M$ with input relative phase, a uniform pure-color clock and zero blank. Record all ports and both color tags. Require that reducing the power of a given field scales its mean measure in proportion. This assumes the response to scalar attenuation, not how it varies on changing the color ratio. In a one-excitation implementation this is a premise about branch weights.

Split equally into four arms indexed by $i,j=0,1$. Set initial blue phase to $-\alpha$ and apply the red and blue factors $(e^{-ij\alpha},e^{ii\alpha})$, where the first $i$ in each exponent denotes the imaginary unit and the arm indices are integers. Equivalently, advance blue by $\alpha$ on the second row and retard red by $\alpha$ on the second column. The relative phases are $-\alpha,0,0,\alpha$.

Mix rows and columns with the real normalized sum and difference transform. The double sum exit has amplitudes proportional to
$$
 \left((1+e^{-i\alpha})/2,\,e^{-i\alpha}(1+e^{i\alpha})/2\right)
 =e^{-i\alpha/2}\cos(\alpha/2)(1,1).
$$
Each single difference keeps one pure color with half the remaining power. The double difference is blank. Thus the two observable mean measures are
$$
 O_\alpha=\tfrac14(T_\alpha M+2M+T_{-\alpha}M),\qquad
 C_\alpha=\tfrac{1+\cos\alpha}{2}M+\tfrac{1-\cos\alpha}{2}m .
$$
The usual wave or one-excitation quantum intensity obeys $O_\alpha=C_\alpha$ for every angle because the same unitary mixer acts on both colors. Timing skew and unequal losses can undermine this apparatus equality.

## One weighted comparison

Draw $\alpha$ uniformly on the circle. Set $a=\int\cos\theta\,dM$ and $b=\int\sin\theta\,dM$. Then as signed measures
$$
 \boxed{R=-4\,\mathbb E_\alpha[\cos\alpha\,(O_\alpha-C_\alpha)]
     =M-[1+2a\cos\theta+2b\sin\theta]m.} \tag{1}
$$
Indeed averaging either translate against $\cos\alpha$ gives $(a\cos\theta+b\sin\theta)m$, by interchanging the two integrations against any bounded test function. The middle open terms average to zero and $\mathbb E\cos^2\alpha=1/2$. This is the first Fourier projection, related to [Wilson's equation and phase cycling](clockloop-protocol.md). No density assumption was made on $M$.

If $R=0$ on all gates, the clock is exactly sinusoidal. Conversely that form implies full unlabelled equality. For one gate $B$, $R(B)$ gives its exact probability error from that projection. A bound $\eta$ on the absolute open-minus-closed difference for that gate at every angle gives $|R(B)|\le8\eta/\pi$. The directly weighted score can also be estimated without bounding every angle. Miscalibration in the difference of the two weighted means must be included.

## Recover the color constraint without fitting the clock

Let $H=[-\pi/2,\pi/2)$, $W=[\pi-w,\pi+w)$ modulo a turn and $G$ the average of the two indicators of $W\pm\delta$. Set $r=\cos\delta>0$. Equation (1) gives
$$
 M(H)=1/2+2a/\pi+R(H),\qquad
 M(G)=w/\pi-r\sin(w)\,2a/\pi+R(G).
$$
Here $M(G)$ is the open dark probability in **the separate two-arm experiment** [64S](dimclock.md). Require its two closed partial reports summed to be within $b_C$ of $q(1-r^2)w/\pi$, with $q=1-\epsilon$ from pure-color calibration. Allow those reports to exceed $M(G)$ by at most $b_S$. For $0<w<\pi$,
$$
 \boxed{M(H)\le\frac12+\frac{w}{\pi\sin w}\left(\frac{\epsilon}{r}+qr\right)
 +R(H)+\frac{R(G)+b_C+b_S}{r\sin w}.} \tag{2}
$$
Use upper confidence limits on the signed residuals if measuring them. Clock rotations give the same comparison on any chosen half with its corresponding dim window. At exact balance take $r=\sqrt{\epsilon/q}$ and let $w\downarrow0$ to recover the ordinary maximum $1/2+2\sqrt{\epsilon q}/\pi$ for $0<\epsilon\le1/2$. For perfect labels take $r\downarrow0$ separately. The previous counterexample at .589504 requires nonzero residuals.

The finite cost matters. At 1% error with this choice of $r$ and $w=\pi/4$, the term before errors is .570356. Every .001 of error inside the last numerator costs .014071 in the upper bound. For the [64U clock](halfclock.md) the numerical residuals on $H,G$ are .000879 and .001658. The latter matters despite its small size. For a single weighted gate, Hoeffding requires up to $\lceil64\log(2/.01)/(.001)^2\rceil$ independent launches per configuration to guarantee .001 accuracy at 99% by this conservative method. Multiple gates require simultaneous coverage. The test below has a much larger target effect.

## Try to fool it

Use density $1+.8\cos(13\theta)$ for the balanced clock. It has the right total and is positive. A regular scan over twelve phases gives $\cos(13\alpha)=\cos\alpha$ at every setting, so the change vanishes for **every gate**. Fourteen phases also fail. In general $k=L+1$ evades $L$ equally spaced phases starting at zero. Uniform continuous randomization tests a specified score without a cutoff. A digital approximation needs its own alias or regularity analysis.

The registered demonstration uses one score, $-4\cos\alpha\cos(13\theta)$, per trigger at either setting, differenced open minus closed. Keep misses and invalid reports as zeros, record them and bound their effects independently. Calibrate phase control, arm timing, throughput, the supposedly empty output, clock resolution and recovery. For example Gaussian phase noise of standard deviation $\sigma$ on the time stamp scales the thirteenth harmonic by $e^{-169\sigma^2/2}$. At .2 radians only 3.4% remains. Randomize both configuration and phase.

| Simulated clock | Predicted change | Simulated change | Sampling standard error |
|---|---:|---:|---:|
| Joint color filter | 0 | .00031 | .00892 |
| Independent labels and ideal times | 0 | −.00690 | .00894 |
| Thirteen peaks | .4 | .39139 | .00886 |

With 100,000 independent launches per setting, reject zero change if the absolute difference exceeds .12, for total adverse bias at most .02. Each score lies in $[-4,4]$. The two-sided Hoeffding risk is at most $2\exp[-2(10^5)(.10)^2/128]<3.3\times10^{-7}$ plus calibration risk. The nominal thirteen-peak miss risk is below $1.4\times10^{-46}$. These guarantees are for one specified alternative and score. The independent rule passes here and fails the [tagged comparison](dimclock.md). Both kinds of information are needed.

Run **python3 -B clockloop.py**, seed 64022. The code propagates complex inputs through the four arms, draws ports and actual times, and checks regular quadratures separately. Trigonometric projections at 28 or more sampled settings in the table agree to $10^{-9}$. [Window calculations](clockloop-gates.csv) use 512 to 32,768 cells, including a point-mass control. The budget column uses the signed partial excess and the rounded grid gates to reconstruct the bright probability. Grid rounding explains the remaining discrepancy, below .00004 on the finest grid. The plot's error bars are three simulated standard errors. No laboratory data enter.

The optical reconstruction helps explain timing under a color classification. It does not yet connect a time stamp to the amount of action in that very event.
