# 80N · How memory trades against a shorter turn

[Index](README.md) · [Prior work and test design](memoryangle-protocol.md) · [Program](memoryangle.py) · [Data](memoryangle-data.csv) · [Curve](memoryangle-curve.csv) · [Sampling](memoryangle-trials.csv) · [Finite optimizer](memoryangle-grid.csv) · [Design](memoryangle-risk.csv) · [Replay](README.md#replay)

**How much can a device save by remembering the preparation?** Ask the [one return question](returncost.md) after an intervention. In the ideal example one trial in three gives a negative answer. An arrow that can turn at most 45° and knows nothing extra about the input can manage only 14.64%. If it knows the preparation it can manage 50%. The exact minimum extra information needed to reach one third is about **.231 bit per trial** in a specific statistical sense.

This is an average dependence between variables. A memory chip with two possible states is a different restriction. The calculation below does not assign a heat cost, communication rate or physical storage device to the arrow.

![Maximum fraction of negative results with and without knowledge of the preparation. The exact information needed for a one-third negative rate falls as the allowed motion grows.](memoryangle.png)

## The part geometry decides

Draw a uniform pure direction $s$, then an arrow $x$ from density $4(s\cdot x)_+$ relative to uniform probability area. Allow **any** conditional law for $x'$ given $s,x$. Require angular separation at most $L\in[0,\pi/2]$. The final negative event is $B=\{s\cdot x'<0\}$. Exact ties count positive. For an ideal ignored projection along a fixed axis $a$, ordinary quantum theory gives $\Pr(B\mid s)=[1-(a\cdot s)^2]/2$, hence overall $f=1/3$.

Condition on the incoming arrow and make it north. The height $t=s\cdot x$ has density $2t$ and the preparation azimuth is uniform, by the symmetry in [80L](returncost.md). It costs at least $\arcsin t$ just to reach the decision boundary. Even unlimited memory gives at most $\sin^2 L$ negatives. This limit is attainable by turning away from the preparation's transverse component whenever reachable. Thus **35.264° is necessary even with complete knowledge**.

For a proposed displacement of angle $d$ in a fixed azimuth, the fraction of preparation azimuths at height $t$ that yield a negative sign is

$$
 p_d(t)=
 \begin{cases}
 \pi^{-1}\arccos\left(\dfrac{t\cos d}{\sqrt{1-t^2}\sin d}\right)&0<t<\sin d,\\
 0& t\ge\sin d.
 \end{cases}
$$

Take $p_0=0$ and ignore measure-zero heights. Indeed the new dot product is $t\cos d+\sqrt{1-t^2}\sin d\cos\phi$ with relative azimuth $\phi$. The negative arc grows with $d$. Its average at the cap is $E p_L(t)=(1-\cos L)/2$ by the cosine sign formula. This is exactly the maximum without preparation information beyond $x$. It reaches one third only at **70.529°**.

## The exact information between the two limits

Define $I=I(s;x'\mid x)$ in bits. It is the expected relative entropy between what the new direction tells us about $s$ at fixed $x$ and the original conditional distribution of $s$ there. If an auxiliary record $R$ provides all extra knowledge, so that $s\to R\to x'$ is a Markov chain given $x$, then $I(s;R\mid x)\ge I$. Count all correlated resources in $R$. Independent private randomness is free.

Write $p=p_L(t)$ and let $E$ average with density $2t$ on $[0,1]$. For $E p<f<\sin^2 L$ choose $\lambda>0$ so that

$$
 q(t)=\frac{p e^\lambda}{1-p+p e^\lambda},\qquad E q=f.
$$

The solution is unique by strict increase on the reachable heights. The exact minimum to attain at least $f$ is

$$
 \boxed{I_{\min}=E\,D_2(\mathrm{Bern}(q)\Vert\mathrm{Bern}(p))
 =\frac{\lambda f-E\ln(1-p+p e^\lambda)}{\ln 2}.}
$$

Here $D_2$ uses logarithms to base two. Below the unassisted maximum zero bits suffice. Above the reachability maximum no rule works. At the reachability maximum take $q=1$ on the reachable heights and zero elsewhere. The logarithmic endpoint singularity of $-\ln p$ is integrable. If $L=0$ only zero failures are possible.

**Lower bound.** Given $x$, compare the actual joint distribution to the product of its two marginals for $s$ and $x'$. These have identical marginals for $t$ and for $x'$, though the joint law of $(t,x')$ may differ. Apply the chain rule for relative entropy, conditioning first on $(t,x')$ and dropping the nonnegative information in their dependence. Under the product reference the conditional azimuth is uniform, so its negative probability is $p_d(t)$ with $d=d(x,x')$. For each conditional azimuth distribution the elementary exponential inequality for relative entropy in nats gives

$$
 D\ge\lambda\,\Pr(B\mid x,t,x')-\ln(1-p_d(t)+p_d(t)e^\lambda).
$$

This follows by subtracting the relative entropy to the reference reweighted by $e^{\lambda 1_B}$ and normalized. Because $d\le L$ and $\lambda\ge0$, replacing $p_d$ by $p_L$ weakens the bound. Averaging gives the display. Singular distributions with infinite information cannot improve it.

**Attainment.** Always turn by $L$. Relative to the preparation azimuth choose the negative arc with probability $q(t)$, using a uniform azimuth within it, otherwise sample its complement uniformly. If the arc is empty use the whole circle. After averaging the uniform preparation azimuth, the new azimuth is uniform at every height. There is no information about height alone. The density ratio on the two arcs is exactly $q/p$ or $(1-q)/(1-p)$ on events of positive probability. This attains the lower bound, including the endpoint by the same construction. For an exact smaller target without information choose the appropriate smaller fixed turn.

**What this leaves out.** The attaining rule is rotationally symmetric, so its negative probability is the same for every $s$. A projective device gives zero for $s=a$ and one half when $s\perp a$. Thus the optimum for the average fails a simple conditional check. Even the reachability bound for each separate $s$ already requires at least 45° to pass the perpendicular test. A simpler, weaker information bound that discards height gives $D_2(\mathrm{Bern}(f)\Vert\mathrm{Bern}(E p))$, only .158 bit at 45° versus .231.

## Checks and possible falsification

Run `python3 -B LocalExchange/memoryangle.py` in the [replay environment](README.md#replay), seed 80014. Gauss integration uses $t^2=\sin^2L(1-z^2)$ with 320 nodes. At 45° direct sampling of 260,000 arrangements gave .333773 negative and .22937 bit with standard error .00160. The held-out 51° gave .12036 versus .11917 bit. The finite optimization used six allowed turn sizes, counting actual sign changes over a grid of relative azimuths and optimizing the output weights. Cyclic averaging preserves the finite problem and cannot increase mutual information. The optimizer put all mass on the largest ring. Refining 12 to 384 azimuths took the absolute error from .00312 to .0000112 bit, nonmonotonically. The numerical checks support the independent proof.

At a 45° hard cap and .05 bit budget the sharp maximum negative rate is about .232027. Use a uniform preparation list randomized afresh each launch, an ignored projective measurement and the final matched test. Under .01 total probability error reject this combined cap and information constraint at 2,700 or more negative records in 9,000 independent launches. Misses and indeterminate records stay in the denominator and are separately counted. Binomial false rejection is below $3\times10^{-36}$ and the missed rejection probability under the calibrated projective prediction below $9.1\times10^{-7}$. These are hypothetical risks. Calibration would require independent evidence for the caps, generator, geometric preparation law, readout, isolation, losses and setting dependence. A bound on menu error derived under conditional independence cannot simply be reused for a label-aware device. A finite list could be recognized.

**Assessment.** This is a conditional information calculation for an engineered arrow model. It cannot establish a physical information flow from the return rate alone. Ordinary projectors give the observed average immediately. The next test limits the number of extra states available in each trial.
