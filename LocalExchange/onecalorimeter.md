# 71U · A single calorimeter and four fresh launches

[Index](README.md) · [Prior work and test design](onecalorimeter-protocol.md) · [Program](onecalorimeter.py) · [Data](onecalorimeter-data.csv) · [Occupation sum](onecalorimeter-counts.csv) · [Trials](onecalorimeter-trials.csv) · [Replay](README.md#replay)

**Use a single energy meter four times.** Pick an energy $E_*>0$. Make a blank launch and a double-dose launch. Add the two meter readings. Then make two separate single-dose launches and add their readings. Give each sum y the score $E_*/(E_*+y)$. Subtract the second score from the first. A double dose means multiplying the drive amplitude by $\sqrt2$, with spectrum unchanged.

With fresh preparations the mean difference is zero for a fixed conditional signal distribution. Under the model below, any change in that distribution makes the mean positive. This includes changes for which a test using just one exponential score gives precisely zero.

![A hidden change at a single transform argument and the four-reading comparison](onecalorimeter.png)

There is a price. The test also reacts to ordinary fluctuations in the brightness of the source. A positive answer by itself cannot establish a change of the quantum of action.

## What the instrument must do

Independently reset the source and detector before each launch, sample the same distribution of hidden conditions Z regardless of assigned dose and randomize the order. In a given condition let S have the nonnegative single-dose signal law. The double-dose signal has the law of a sum of **two independent copies conditional on that same Z**. Take finite nonnegative additive background B with a dose-independent conditional distribution, independent of the signal given Z. The background may track the gain. Each launch includes its own background. Retain all launch records.

Let $L_z(s)=\mathbb E[e^{-s S}\mid Z=z]$ and $b_z(s)=\mathbb E[e^{-s B}\mid Z=z]$. The three recorded Laplace transforms are $M_j(s)=\mathbb E[b_Z(s)L_Z(s)^j]$ for $j=0,1,2$. Independence of the four launches gives the contrast at a single argument
$$
M_0 M_2-M_1^2=(\mathbb E b_Z)^2\,\mathrm{Var}_{s}(L_Z).
$$
The weighted probability in this variance has density $b_Z/\mathbb E b_Z$. It has the same null sets as the original law since the background is finite. Equivalently the contrast is one half the mean of $b_Z b_{Z'}(L_Z-L_{Z'})^2$ over two independent hidden conditions.

## Why one reciprocal score is enough

Use the elementary identity
$$
\frac{1}{1+y/E_*}=\int_0^\infty e^{-x}e^{-xy/E_*}\,dx .
$$
The mean four-launch difference is the integral of the preceding nonnegative contrasts with $s=x/E_*$. Boundedness justifies integration. If zero, continuity forces the contrast to vanish for every positive argument. On the intersection of the probability-one sets for positive rational s, all the conditional Laplace transforms therefore agree everywhere by continuity. Laplace uniqueness gives identical signal laws. One elementary proof takes moments of $e^{-S/E_*}$ in $[0,1]$ and uses uniform polynomial approximation. Conversely a common conditional law makes every contrast vanish.

This combines the [blank-pair variance](blankcurve.md) with a [known kernel for probability laws](onecalorimeter-protocol.md). No independent count measurement is needed. The test assumes the convolution law within a condition. Many laws obey it.

## When does this test an action scale?

For the current alone in [71T](workdrive.md) starting in the vacuum, take conditional total mean energy D and energy fractions $p_j$ at fixed angular frequencies $\omega_j>0$ with $\sum p_j=1$. In a sector with action J the displaced modes have independent Poisson occupations with means $D p_j/(J\omega_j)$ and one-mode energy step $J\omega_j$. This is the conventional coherent-state result applied to the conditional oscillator. The Laplace transform is
$$
L(s)=\exp\left[-D\sum_j p_j\frac{1-e^{-sJ\omega_j}}{J\omega_j}\right].
$$
An integral over a fixed finite band works as well for the corresponding coherent wave. A doubled squared amplitude doubles D in a fixed sector. The mean is D and variance $DJ\sum p_j\omega_j$. Thus with fixed spectral fractions and positive D, equality of conditional signal laws forces both D and J constant, even if initially correlated. A silent source leaves J untested. Without knowledge of the spectrum one can change J and inversely rescale the frequencies. Without the coherent energy law this is just a test of response stability.

At fixed D even a single positive Laplace argument is strictly monotone in J by $1+y<e^y$ for $y>0$. With D free, choosing $D=J/(1-e^{-J/E_*})$ at frequency one gives $L(1/E_*)=e^{-1}$ for every J. The reciprocal score still gives .01090 for the simulated two values. It is positive but below the primary finite-sample threshold.

## Numerical and physical checks

* With $E_*=.2$, $D=.6$, $\omega=1$ and independent exponential background mean .01, compare constant $J=1$ with equally likely .10 and 1.90, redrawn before every launch. The expected contrasts are zero and .0606732. [Adaptive integration and Gauss–Laguerre quadrature](onecalorimeter-data.csv) agree within $10^{-8}$ at 320 nodes. [Direct Poisson summation](onecalorimeter-counts.csv) gives .03006 at only 12 levels and agrees within $10^{-14}$ at 80. Simulation uses direct counts and random backgrounds, seed 71021.
* [The primary design](onecalorimeter-protocol.md) uses 60,000 independent four-launch blocks, 240,000 meter readings. Each block lies in $[-1,1]$. Given .004 total absolute bias, reject a common response above .025. Hoeffding gives false rejection below $1.80\times10^{-6}$ and a miss below $8.51\times10^{-14}$ for the stated change. [Simulated values](onecalorimeter-trials.csv) are .00094 and .06288. The 6,000-block check lacks that guarantee.
* A drifting D of .2 or 1 at fixed J gives .03738, enough to trigger rejection. Holding the same hidden J across a whole block gives zero because both sums now share the conditional setting. Driving at 2.45 instead of twice the dose makes the sign negative in the fixed-scale example. A common two-color spectrum still gives a positive result. These additional settings are diagnostic.
* Verify the conditional dose law, reset, correlated backgrounds, spectrum, energy standard, unsaturated response, losses and missed-shot bias. A signed noise-subtracted signal is outside the bounded proof. A fixed response under this test is compatible with ordinary quantum mechanics and with a classical random delivery model. Neither approach explains the existence of discrete events here.

**Decision.** Keep the four-launch score for stability of an energy distribution. It needs fewer observables than the previous comparison. A distinction between source drift and changes of energy per quantum still needs additional information.
