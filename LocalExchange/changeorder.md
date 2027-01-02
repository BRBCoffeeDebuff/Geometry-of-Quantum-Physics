# 77D · Mix the waves before or after the device?

[Index](README.md) · [Prior work and test design](changeorder-protocol.md) · [Program](changeorder.py) · [Data](changeorder-data.csv) · [Kerr screen](changeorder-quantum.md) · [Kerr](changeorder-kerr.csv) · [Checks](changeorder-checks.csv) · [Trials](changeorder-trials.csv) · [Replay](README.md#replay)

**Mix two waves, then send them through identical devices. Now reverse that order.** If each device uses ordinary complex linear optics, the two circuits agree. Interfere their outputs pair by pair. The difference ports should be dark.

What if we see almost no light there? On random inputs that one number limits how well a single linear unitary can describe the device, even if its dynamics are unknown. We no longer need [one fixed affine generator](endpowers.md). What we learn is an average over a particular family of pulses. A rare large error can escape.

![A repeating phase law is invisible with one blank wave. Two random waves reveal it. A quantized Kerr interaction differs from a classical phase law on coherent pulses.](changeorder.png)

**The second input matters.** Imagine a phase shift that repeats every time the intensity doubles. Splitting a pulse equally leaves that shift unchanged, so the one-blank test sees nothing wrong. Two independent waves in the simulation put about 21% of the incident energy in the difference ports.

There is an important distinction for quantum physics. A single excitation in a superposition of paths passes both circuits without experiencing a two-photon interaction. A coherent source includes higher occupancies. At the chosen strength, a deterministic classical phase law predicts **5.25%**, the quantized Kerr model with coherent pulses **11.63%**, and one excitation **zero** in the difference ports. These are specified models and preparations. They are not rival deductions from the same geometry.

## What the instrument reads

Prepare known vectors $x,y$ in $d$ complex modes per path at one carrier frequency. Match their amplitudes and references in both circuits. One circuit applies the path mixer $H(x,y)=((x+y)/\sqrt2,(x-y)/\sqrt2)$ followed by two copies of $F$. The other applies two copies of $F$ followed by $H$. Write their outputs as $u,v$. The notation $F\oplus F$ means local evaluation on two classical waves, with no interaction between copies. It is not a tensor product assumption about two independent quantum systems. Preparing known fields does not require cloning an unknown state.

Assume $F$ is deterministic, preserves norm and commutes with common phase, and preserves the isotropic Gaussian covariance. More precisely, for a circular complex Gaussian $x$ with $\mathbb E xx^\dagger=I$, require $\mathbb E F(x)F(x)^\dagger=I$. These hold for [a norm preserving canonical diffeomorphism](twoderivatives.md) by phase covariance, Liouville volume and the radial density. No further smoothness is needed. Units set the mean action per input mode to one.

First take $x,y$ independent with this Gaussian law, and $C=\|x\|^2+\|y\|^2$. The difference outputs carry $\|u-v\|^2/2$ out of combined action $2C$. The ratio of means is
$$
 \mu=\frac{\mathbb E\|u-v\|^2}{8d}.
$$
For bounded readings sample $C$ instead from a gamma law of shape $2d+1$, scale one, and directions uniformly on the joint complex sphere. This multiplies the old density by $C/(2d)$. Now the score $\|u-v\|^2/(4C)$ lies in $[0,1]$ and has mean $\mu$. The reweighted inputs are no longer independent within each pair. The proof below uses the original Gaussian law.

## What it implies for a deterministic device

Let $R$ and $B$ be the minimum of $\mathbb E\|F(x)-Mx\|^2/d$ over all complex matrices and over unitaries, respectively. Then
$$
 \boxed{2\mu\le R\le4\mu,\qquad 2\mu\le B\le8\mu.}
$$
This is an application of [standard Gaussian noise stability and linear regression](changeorder-protocol.md).

Expand the components of $F$ in orthonormal Hermite polynomials of the real and imaginary parts standardized to variance one. Write $w_k$ for the total squared coefficients of degree $k$ divided by $d$. They sum to one. Only odd degrees occur since $F(-x)=-F(x)$. The degree-one projection has the form $Ax$, with $A=\mathbb E F(x)x^\dagger$, because phase covariance kills any conjugate-linear term. Thus $R=1-w_1$.

For $z=(x+y)/\sqrt2$, the normalized mean inner product of $F(z)$ and $F(x)$ is $\sum_k 2^{-k/2}w_k$. This is the Gaussian correlation identity with correlation $1/\sqrt2$. Expanding the squared disagreement in both output rows, using the same calculation for $-y$, gives
$$
 4\mu=2\sum_{k\ {\rm odd}}\left(1-2^{(1-k)/2}\right)w_k .
$$
The coefficient is zero at degree one and between one and two thereafter, including the leading factor two. This proves the first bounds. The output covariance makes every singular value $s_j$ of $A$ at most one by regression. The polar factor maximizes $\operatorname{Re}\operatorname{tr}(M^\dagger A)$ over unitaries. Hence
$$
 R=d^{-1}\sum_j(1-s_j^2),\qquad B=2d^{-1}\sum_j(1-s_j).
$$
This gives $R\le B\le2R$. The mean dark fraction is zero exactly for one unitary almost everywhere. With continuity and full support this holds everywhere. No unknown matrix needs to be fitted to measure the bound.

## What the premises exclude

* $F(x)=e^{i\sin(2\pi\log_2\|x\|^2)}x$ with $F(0)=0$ preserves norm, phase symmetry and volume. Its dyadic repetition defeats a blank input. It lacks a derivative at zero.
* Complex conjugation commutes with this real mixer and has $B=2$. It violates phase covariance. A separate quarter-turn reference can check the sign of phase.
* In two modes send all the action to the first mode with its input phase. This preserves norm and common phase away from a null set but collapses angular volume. The only nonzero regression singular value is $4/3$ since the first fraction is uniform. Then $R=1/9$ and $B=2/3>8\mu$, using $4\mu\le2R$. This breaks the unitary bound without the covariance premise.
* A phase flip confined to $\|x\|^2>12$ has a small mean mismatch but reverses the field on every such launch. The step can be smoothed. Also a common phase drift $\delta$ between the two circuits gives a spurious $\sin^2(\delta/2)$ even for a perfectly linear device.

## Three predictions at the same coupler setting

Take $d=2$ and mode one only. The classical phase map is $a\mapsto a e^{-i\kappa|a|^2}$. The [quantum comparator and prior work](changeorder-quantum.md) use $\exp[-i\kappa n(n-1)/2]$ in photon units. Its coherent output mean is $a\exp[(e^{-i\kappa}-1)|a|^2]$ by summing adjacent number amplitudes. For both laws the mean output energy in that mode is still $|a|^2$. The quantum state generally ceases to be coherent. Across independent circuits conditioned on known amplitudes the interference cross term factors into the two means. This step requires the tensor product of the prepared circuits and isolated devices.

For correlated unit complex Gaussians $a,b$ with real correlation $r=1/\sqrt2$, set $m(a)=a e^{\lambda |a|^2}$. Completing the two-dimensional complex Gaussian integral gives
$$
 \mathbb E[\overline{m(a)}m(b)]=
 \frac r{[1-2\operatorname{Re}\lambda+(1-r^2)|\lambda|^2]^2}.
$$
Indeed the tilted Gaussian normalization is the inverse of the bracket, and its off-diagonal covariance is $r$ divided by that bracket. Taking $\lambda=-i\kappa$ and $\lambda=e^{-i\kappa}-1$ respectively gives
$$
 \mu_{\rm wave}=\frac{1-(1+\kappa^2/2)^{-2}}{2d},
 \qquad
 \mu_{\rm coherent}=\frac{1-[1+3(1-\cos\kappa)]^{-2}}{2d}.
$$
For a single excitation coherently split between the two orders in matched paths, every mode has $n=0$ or $1$ and the Kerr gate acts identically. At $2\pi$ even the multiphoton gate returns to identity. The deterministic phase map still acts at continuously varying intensities. In a quantum experiment one would pool difference counts and total counts with a detector model. The classical bounded-score rule below does not apply to those random counts. The near-dark result above concerns deterministic wave maps. Extending it to whole quantum devices needs another argument.

## Registered classical comparison and replay

For $\kappa=.5$ the optimal one-mode regression coefficient is $(1+i\kappa)^{-2}$, giving $R=.18$, $B=.20$ over both modes. For the [registered test](changeorder-protocol.md) convert each calibrated score to a binary observation by comparing it with a fresh independent uniform number, scoring one when the number is smaller. Keep missed or out-of-range readings as zero. With reweighted total outside $[.2,16]$ the lost probability is below .000403. Allocate it within the .002 total mean bias, including source calibration, copy mismatch, losses, phase drift and linearity, verified independently with joint failure risk .001.

For 2,000 independent identically prepared trials reject the ideal matched linear prediction at **12 or more** ones. The adverse binomial tail is .000902 before calibration failure. At the specified classical nonlinearity the conditional miss chance is below $5.6\times10^{-31}$. A low result challenges that calibrated interaction. A high result can also mean unmatched apparatus. This is one test of a classical circuit, with no claim about fundamental nonlinearity.

Run **python3 LocalExchange/changeorder.py** under [Replay](README.md#replay), seed 77004. [Independent fit and test](changeorder-data.csv) use up to 262,144 pairs per ensemble. The blank column uses the ordinary single populated input and the other fractions are reweighted. [Number basis convergence](changeorder-checks.csv) checks the first moment. [Intensity predictions](changeorder-kerr.csv) match sampled conditional means to .01. [Batch simulations](changeorder-trials.csv) use 100,000 synthetic experiments. No experimental data. The common action calibration, quantum state space and individual measurement rule remain inputs.
