# 27K · Bounding an unknown stationary response to translations

[Explanation](repeat.md) · [Literature](repeat-protocol.md) · [Instrument, sampling and failures](repeat-test.md)

## State and interventions

Let $z\in\mathbb C$ be the complete classical state available to the second device. A separately calibrated displacement $a$ adds $a$ to $z$ and a free rotation sends $z$ to $e^{i\phi}z$. Use units with displaced energy $D|a|^2$ from classical rest as in [27J](resonance-proof.md#what-resonance-fixes). The choice of $D$ is supplied. The measured labels are just categories. In particular the device can have an arbitrary measurable response $k_j(z)\in[0,1]$ to report $j$. Include all silent and invalid outcomes. The probabilities sum to one at each $z$. The response cannot also use a hidden record of which setting or first label occurred. A new independent random seed is permitted.

An initial reference has law $\nu$. A calibration records

$$
 P_j(a)=\int k_j(a+z)\,d\nu(z).
$$

A separate first instrument may output any label $A$ and any correlated post-measurement state $Z$. The fresh challenges are chosen after that interaction, independently of it. Neither energy conservation of the first instrument nor a particular classical disturbance rule is assumed. All quantitative claims refer to this one-coordinate model. The hidden state is two real numbers.

## Exact calibration on the whole plane

First allow **arbitrary** $\nu$. If the observed probabilities for every complex shift equal the ideal coherent probabilities at efficiency one,

$$
 P_0(a)=e^{-|a|^2},\qquad P_1(a)=|a|^2e^{-|a|^2},
$$

then $\nu$ must be a point mass and $\sup_z k_1(z)=1/e$. Here is why. By Tonelli, $\int k_0(a)\,d^2a=\pi$ so $k_0/\pi$ is a density. Take an independent random vector $Y$ with this density and $V$ with law $\nu$. The law of $Y-V$ has density $P_0/\pi$, a Gaussian of covariance $I/2$. Cramér's decomposition theorem applied to each linear projection implies both vectors are Gaussian, allowing degeneracy. The density of $Y$ excludes degeneracy for it, and its covariance obeys $0<\Sigma_Y\le I/2$. A planar Gaussian with this constraint peaks at $(2\pi\sqrt{\det\Sigma_Y})^{-1}\ge1/\pi$. Since $k_0\le1$, equality is forced. Thus $\Sigma_Y=I/2$ and $V$ is constant. The one-label law now fixes the response everywhere up to translation. Maximizing $u e^{-u}$ gives the [known coherent-state bound](repeat-protocol.md).

For any first meter and fresh second meter this gives $P(A=1,B=1)\le P(A=1)/e$. Exact calibration **almost everywhere** fixes $k_1$ only almost everywhere. An exceptional point can store a first label. Adding an independent absolutely continuous shift removes this loophole. Conversely, with only a finite undithered list of displacements one may take a point reference and change the response freely at untested points. This exact theorem is not a finite-data claim. With nonunit unknown efficiency the peak argument need not saturate.

## Two tests of the reference

For a finite protocol assume instead $\nu=G_v$ with unknown $v\ge0$, where $G_v$ is centered circular Gaussian noise of $\mathbb E|z|^2=v$. For $v>0$ its density is $(\pi v)^{-1}\exp(-|z|^2/v)$, and $G_0$ is a point. This is an additional premise. Independent identical circular reference preparations whose normalized sum has the same law and finite variance obey it by iteration and the central limit theorem. Equality of a few readings at the output of a splitter would not establish this hidden-state condition.

Require true zero-label probabilities $P_0(0)\ge0.9996$ and $P_0(0.30)\le0.925$. If $v>0$, among all responses of given acceptance probability at zero the one minimizing acceptance at positive real shift $a$ accepts the smallest real coordinates. Indeed the shifted density divided by the original is increasing in $\operatorname{Re}z$, so moving accepted mass left can only reduce the shifted integral. This is the Gaussian likelihood-ratio test. Since each real coordinate has variance $v/2$,

$$
 P_0(a)\ge\Phi\left(\Phi^{-1}(P_0(0))-a\sqrt{2/v}\right)
 \quad\Longrightarrow\quad
 v\le\frac{2(0.30)^2}{[\Phi^{-1}(0.9996)-\Phi^{-1}(0.925)]^2}
 <0.04918 .
$$

The zero-width case obeys the upper bound too. Use $v\le0.06$ conservatively. These two rates constrain width **within** the Gaussian family. A non-Gaussian reference could give a different answer.

## A finite covering of all small resets

For each radius $r=0,0.1,\ldots,3$, randomize the angle uniformly and add an independent $G_U$ push with $U=0.09$. The true one-label calibration curve is

$$
 h(r)=\mathbb E\, k_1(r e^{i\phi}+G_{v+U}).
$$

We use the symbol $G_b$ for a draw as well as its law. Covariance addition is for independent draws. The actual receiver need not be rotationally symmetric.

**Interpolation bound.** Convolution with a real two-dimensional Gaussian of variance $b/2$ per axis bounds the second directional derivative of a $[0,1]$ response by $4\varphi(1)/b$, where $\varphi$ is the unit normal density. Differentiating the kernel gives the mean of the response times $2(X^2-1)/b$ for standard normal $X$. Its maximum is obtained on $|X|>1$, with $\mathbb E(X^2-1)_+=2\varphi(1)$. The negative extremum has the same magnitude. Angular averaging preserves the bound. The linear interpolation error between radii a distance $d$ apart is at most $d^2\sup|h''|/8$, by the two-endpoint remainder. Taking $b\ge U$ gives **0.013443** at $d=0.1$. No regularity of the original meter has been assumed.

After the first apparatus, freely rotate $Z$ by a new uniform angle and add $G_W$ with $W=0.16$. Conditional on $Z=z$, write the nudge as a sum of independent $G_{W-U-v}$ and $G_{U+v}$. The first sum $e^{i\phi}z+G_{W-U-v}$ has isotropic direction conditional on its radius $r$, with a harmless convention at zero. The one-label probability is therefore a mixture of $h(r)$. This uses the full distribution of the added noise, not only its variance. For $|z|\le2$,

$$
 P(r>3)\le P(|G_{W-U-v}|>1)\le e^{-1/(W-U)}<6.25\times10^{-7}.
$$

It follows that the largest valid simultaneous upper confidence limit at the grid points, plus 0.013443 and the tail allowance, bounds the success of every such reset. Require this sum to be no more than $c=0.45$. This threshold was chosen before simulation. At $W<U+v$ the decomposition used here fails.

## A joint test with no heralded denominator

Let $A,B$ now denote **indicators** of a one at the first and second apparatus respectively. On any launch give the score $Y=A(B-c)$. If $A=0$ still include the launch. Let $q=P(A=1,|Z|>2)$ be an unconditional hidden population. Under the calibrated assumptions,

$$
 \mathbb E Y\le(1-c)q.
$$

On the interior the conditional mean contribution is nonpositive. Elsewhere $B-c\le1-c$. Thus a lower bound for the mean gives a lower bound on $q$ without assuming that it is small. To reject the narrower hypothesis $q\le0.01$ needs a separate upper bound on large excursions. This is a limit on what a single translated classical arrow can carry to a fresh meter.

## Quantum comparator

The first preparation is a coherent state of amplitude one. An ideal nondestructive number measurement gives $P(A=1)=1/e$ and leaves one excitation on that event. Let transmission be $t=0.95$ followed by a uniformly random phase and the challenge above. The final counter has efficiency $\eta=0.98$. Moving its ordinary loss before the displacement scales the displacement by $\sqrt\eta$. Thus the input before the effective displacement is a mixture of one and zero with weights $t\eta$ and $1-t\eta$, and displacement mean square $b=\eta W$.

For fixed squared displacement $u$, the chances to finish at one are $u e^{-u}$ from zero and $(1-u)^2 e^{-u}$ from one, by [the displacement matrix](resonance-proof.md#ordinary-comparison-on-the-same-drive). Average over exponential $u$ of mean $b$ to get

$$
 P(B=1\mid A=1)=t\eta\frac{1+b^2}{(1+b)^3}
 +(1-t\eta)\frac b{(1+b)^2}=0.62428734\ldots .
$$

The joint score mean is $(0.62428734\ldots-0.45)/e=0.0641167\ldots$. On the calibration arm the exact one-label probability is
$$
 h_{\rm qm}(r)=\frac{\eta e^{-\eta r^2/b_0}}{b_0}
 \left(\frac U{b_0}+\frac{r^2}{b_0^2}\right),\quad b_0=1+\eta U .
$$
This follows by differentiating the average zero-count probability $e^{-\eta r^2/b_0}/b_0$ with respect to efficiency and multiplying by $-\eta$. Neither this response function nor an assignment of physical energy to label one is used to calculate the classical ceiling. The ordinary quantum prediction **does** use conditional state preparation and the number measurement law.
