# 83T · When the bright sample sees half as much

[Index](README.md) · [Prior work and test design](halfsample-protocol.md) · [Program](halfsample.py) · [Data](halfsample-data.csv) · [Power](halfsample-trials.csv) · [Fit](halfsample-fit.csv) · [Products](halfsample-product.csv) · [Cutoffs](halfsample-cutoff.csv) · [Joint](halfsample-joint.csv) · [Tails](halfsample-tails.csv) · [Mismatch](halfsample-slope.csv) · [Replay](README.md#replay)

**An imperfect cancellation can still separate the two questions.** The [14% example](twoceilings.md) admits a device that gives both records. Its data can nevertheless force the conclusion that the original source was entangled. Here is a finite test, using a tap that sees 9% of the bright beam. The effect is small. In one design it takes 50 million preparations in each of two settings and very low false counts.

A useful way to picture the proof is to imagine sampling each of two independent beams before they meet. If one exit will be empty, the samples can be chosen so that each gets an equal share of the occupied wave. The chance of both missing the wave is then the product of two equal chances. This is where the square root comes from. The samples are a calculation on a hypothetical product state. There are no additional beam taps in the experiment.

![A coherent mismatch produces a square-root error. The small ideal difference is sensitive to calibration of the tap.](halfsample.png)

## Statement

Use the local apparatus and notation of [83R](pairlabel.md). On direct launches let $u_j$ be the probability of label $j$ on $A$ and $p_j$ the probability of that label together with reference silence. On return launches let $\epsilon$ be the true probability that $c$ is nonempty and $T$ the observed probability that the dark detector and the bright tap are both silent. Assume independent, number-diagonal return responses, dark sensitivity at least $\eta$ for every nonvacuum number and tap no-click effect at most $(1-t)^{N_d}$. Suppose reference silence dominates $(1-f)(1-y)^{N_R}$, so a known upper sensitivity and false-positive limit suffice.

Choose $a=\alpha y,\ t=a/2$ and require $t\le s=1-\alpha$. Then every **separable original source**, with a signal-only channel independent of the source, satisfies

$$
T\le \sum_j\sqrt{u_j p_j/(1-f)}+3\sqrt{\epsilon}+(1-\eta)\epsilon .
$$

Larger effective tap sensitivity is safe for soundness with this same bound. It can seriously reduce power. At zero error and with exact response this reaches the [sharp separable ceiling](twoceilings.md). The finite correction is conservative. Nothing here requires that either beam have finite energy.

## Derivation without Gaussian stability

Write $G_R(v)=(1-v)^{N_R}$ and likewise for $B$. Let $D$ project onto $c$ vacuum. On the dark subspace, denote by $M(v)$ the observable with value $(1-v)^n$ at bright number $n$, extended by zero elsewhere. Binomial splitting gives

$$
D\,G_R(v)G_B(w)\,D=M(\alpha v+s w).
$$

Apply this identity to the positive contractions

$$
L=G_R(y/2),\qquad H=G_B(t/s),\qquad C=LH,\qquad G=G_R(y).
$$

We get $DLD=DHD=M(t)$ and $DCD=DGD=M(2t)$. The two hypothetical samples give the same response, and their combined sample gives the response of the original reference detector before noise.

First take a normalized product component of the returned $RB$ state, purified by independent local environments if necessary. Write it as $\psi$, put $\phi=D\psi$, $e=\|\psi-\phi\|^2$ and $Q=\langle\phi|L|\phi\rangle$. For any effect $V$,

$$
\langle\phi|V|\phi\rangle-\langle\psi|V|\psi\rangle\le\sqrt e .
$$

Indeed the normalized projection has trace distance $\sqrt e$ from the original pure state. Multiplying its probability by $1-e$ can only decrease it. The zero projection case is immediate. With expectations below taken in $\psi$,

$$
\begin{aligned}
Q&\le\min(\langle L\rangle,\langle H\rangle)+\sqrt e\\
 &\le\sqrt{\langle C\rangle}+\sqrt e\\
 &\le\|\sqrt C\phi\|+2\sqrt e\\
 &=\|\sqrt G\phi\|+2\sqrt e\\
 &\le\sqrt{\langle G\rangle}+3\sqrt e .
\end{aligned}
$$

The second line uses **independence** of $R,B$ within the product component. The two further errors are triangle inequalities on vectors, so no fourth root appears.

A separable preparation gives such a mixture of products with a classical distribution of labels on each component, since the device has no shared resources with it. Average within each label using Cauchy–Schwarz, and use $\mathbb E\sqrt e\le\sqrt\epsilon$ over all components. The nonempty part can add at most $(1-\eta)\epsilon$ to double silence. This gives the stated inequality, also for continuous mixtures. A product of nonclassical local factors is allowed. The [prior work](halfsample-protocol.md) on classical no-click correlations explains the exact coherent limit.

**Why this is a different test.** Under the common-record hypothesis alone, a constant label and exactly one bright photon with vacuum in $c$ give $T=1-a/2>\sqrt{1-a}$. The missing independence is crucial. The [explicit alternative](halfsample-fit.csv) for the worked example mixes dark number sectors separately for each label. It gives all the same direct frequencies and return frequencies as the ideal experimental target, and can use the same subsequent detector noise.

## A linear error allowance fails

Hold the real coherent reference amplitude at $\sqrt{\alpha\mu}$. Make the other real amplitude $\sqrt{s\mu}-h/\sqrt\alpha$ for $h>0$. Then $c$ has amplitude $h$, and $d$ has amplitude $\sqrt\mu-h\sqrt{s/\alpha}$. With ideal dark detection and a constant label,

$$
\epsilon=1-e^{-h^2},\qquad
T=e^{-h^2-t(\sqrt\mu-h\sqrt{s/\alpha})^2},\qquad
\sqrt{\langle G\rangle}=e^{-t\mu}.
$$

At $\mu=1/(2t)$ the excess divided by $\sqrt\epsilon$ tends to $\sqrt{ys/\mathrm e}$, where $\mathrm e$ is Euler's number. A correction proportional to the probability of failure alone can give false positives even on ordinary waves. The exponent is necessary for this statistic. The factor three is not proved optimal.

## An explicit finite comparison

Use $x=1/4$, $\alpha=0.20$, $y=0.90$, $t=0.09$, $\eta=0.90$, $f=10^{-8}$. Give each direct launch the score

$$
Z=\tfrac12\left(b_j+\frac{\mathbf1\{\text{reference silent}\}}{(1-f)b_j}\right),
\qquad(b_0,b_1)=(0.90,0.25).
$$

As in [83R](pairlabel.md), the arithmetic-geometric mean inequality ensures the whole square-root sum is bounded by its expectation. Label zero is a quiet signal counter in the example. Its efficiency does not enter the proof. Keep every launch and choose settings independently of the source. Use 50 million independent identical launches per setting. Reject separability only if both conditions hold.

1. The return sample has at most three dark hits.
2. The observed double-silence frequency minus the direct mean score is at least 0.00201.

The one-sided binomial endpoint for three hits at size 0.005 gives $\epsilon\le2.43944\times10^{-7}$ after division by 0.90. This contributes at most 0.001482. Hoeffding for the difference of means, with score width 2.00000002 and binary return width one, contributes 0.000515 at size 0.005. The sum is below the cut, giving total size at most 1% conditional on calibration.

Under the [usual source and device](pairlabel.md#power-failure-cases-and-controls) with direct sensitivities 0.90 and 0.14, false probability $10^{-8}$ at each counter and effective tap 0.09, the predicted difference is 0.00273087. The combined binomial and Hoeffding failure bound gives power above 99.82%. These are design probabilities. At actual reference sensitivity 0.895 the expected difference drops below the chosen cut. At a tap sensitivity of 0.0905 the lower bound on power falls to about 15%, which alone is inconclusive about actual power. The [sensitivity table](halfsample-trials.csv) is exploratory. Calibrate the full no-click envelopes, temporal overlap, leakage and splitter independently. Protect the reference and exclude the [hidden message](vacuumtap.md#ordinary-predictions-and-attempts-to-fool-the-test). The probabilities above do not include a budget for a wrong calibration.

The test rejects separable explanations for the specified apparatus. It cannot show that the actual channel and binary measurement are compatible. It shows by construction that these records need not exclude compatibility.

## Independent checks and decision

Run `python3 -B LocalExchange/halfsample.py` with the [recorded environment](README.md#replay), seed 8319. Matrix exponentials propagate the products and are compared with binomial amplitudes and direct number-diagonal measurements. A displaced coherent family is evaluated independently by the closed forms above. Cutoff 48 meets $10^{-8}$ in all four ratios. The [large-number control](halfsample-tails.csv) keeps log probabilities through a million photons. No truncation is used in the proof.

The half-strength rule and its error scaling survive. The high launch count and sensitivity to loss make this a poor first experiment. A more useful comparison would concentrate on the reference conditioned by the rare label, keeping all trials in the statistics.
