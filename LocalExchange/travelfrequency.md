# 70U · The split between traveling waves

[Index](README.md) · [Prior work and test design](travelfrequency-protocol.md) · [Program](travelfrequency.py) · [Data](travelfrequency-data.csv) · [Rank](travelfrequency-rank.csv) · [Spheres](travelfrequency-spheres.csv) · [Sampling](travelfrequency-sample.csv) · [Trials](travelfrequency-trials.csv) · [Replay](README.md#replay)

**The total strength of two oppositely traveling waves does not tell you how it is divided.** The cosine measurement could conceal a bias toward one direction. But for the vacuum correlations considered here, changing the split while keeping the sum fixed produces a contradiction with local field response. Each traveling direction has the standard weight and the two circular polarizations have equal strength.

This explains a feature of the two-point function under quantum assumptions. A light source is still free to send a beam one way or to prepare one circular polarization. No rule requiring individual pulses to be identical has appeared.

![A directional bias hides in the sum but creates a forbidden response between separated magnetic probes](travelfrequency.png)

## The split

Use [70S](curlcontact.md) and [70T](movingvacuum.md) with their ground-state spectral assumptions. Remove the disconnected zero mode. At nonzero k assume the moving-frame spectral condition on the **whole** connected two-point measure, so that there is no undetected static term. Suppress Fourier volume factors and let $r=|k|,\ C=i k\times,\ \Pi=I-kk^T/r^2$. Write $W(k)$ for the positive matrix multiplying $e^{-icrt}$ in the magnetic vacuum correlation $\langle B(t,k)B(0,-k)^T\rangle$. Then
$$
 cr[W(k)+W(-k)^T]=a r^2\Pi,\qquad
 D(k)=W(k)-W(-k)^T .
$$
The first equation is the cosine weight already proved. The second is the equal-time self commutator. Positivity bounds the operator norm of D by $ar/c$. In measure language both positive summands are dominated by the absolutely continuous sum, so there is no singular momentum sector away from zero.

By locality D is supported at spatial contact before Fourier transformation. It is therefore polynomial, and the norm bound makes it homogeneous linear. Transversality on both indices makes it a scalar multiple of C by the same antisymmetry argument as in 70S. However $D(-k)^T=-D(k)$ and $C(-k)^T=C(k)$. Only zero works. No derivative-order restriction on this **self** bracket was added. The mixed contact assumption is still required earlier.

Consequently the positive-frequency coefficients for both fields are
$$
 W_{BB}=\frac{ar}{2c}\Pi,\qquad W_{EE}=\frac{acr}{2}\Pi,\qquad
 W_{EB}=\frac{ia}{2}C,\qquad W_{BE}=W_{EB}^\dagger .
$$
The last three follow from $E=i(c/r)C B$ on a transition. The mixed commutator is $iaC$, checking the sign. On circular polarization $C e_h=h r e_h$ with $h=\pm1$, so the traveling amplitudes obey $E_h=i c h B_h$. There is a quarter-turn of opposite sign in the two polarizations. Absolute phases of the mode vectors are unobservable in these products. This is the familiar free-field two-point matrix up to a. Its derivation here has not assumed a transformation law under boosts for the field components, but it has assumed a common physical cone for responses and observer positivity.

## A false split one can calculate

In units $a=c=1$ take $W(k)=r(1+\eta k_z/r)\Pi/2$ for $|\eta|\le1$. This respects positivity and the cosine sum. The problem is $D(k)=\eta k_z\Pi$. Its trace is polynomial but its components are generally not. With inverse transform using $e^{ik\cdot x}$ and $d^3k/(2\pi)^3$, off the contact
$$
 D_{xx}(x)=-i\eta\,\partial_z\partial_x^2\frac1{4\pi |x|}.
$$
At displacement $(0,0,d)$ with positive d this is $-3i\eta/(4\pi d^4)$. Two nonoverlapping spherically symmetric probes, each normalized to unit integral, give the same result by the harmonic mean-value property applied successively. This violates the required commuting of separated fields. The calculation illustrates why the missing split cannot be reconstructed from a trace alone.

## Checks and interpretation

The [simulation](travelfrequency.py), seed 70021, forms complex circular amplitudes in 300 random directions and compares their joint covariance and commutators to the direct formulas within $10^{-9}$. Among 27 candidate linear coefficients transversality leaves one and adding the exchange identity leaves none. Two independent spherical integrations of radii .23 and .19 at separation one give imaginary part $-.095493$ for $\eta=.4$, in agreement with the derivative to better than $10^{-9}$ after refinement. Two sizes of random surface draws and the simulated count batches meet five-standard-error checks.

The [planned analogue](travelfrequency-protocol.md) sends opposite directions into calibrated arms. A directional change from .5 to .7 of total weight would shift worst detected rates from .41 to .55 at gain .8 and absolute bias .01. Reject equal input weights at 470 or more forward detections out of 1,000 independent launches retaining misses. Worst binomial risks are below .000072 and $1.69\times10^{-7}$. Independently check preparation, angular acceptance, polarization and losses. Such a wave test can expose an instrument imbalance. It cannot establish a vacuum commutator or a fundamental asymmetry.

**Assessment.** This is a conditional recovery of established Maxwell correlations. [Prior work](travelfrequency-protocol.md) obtains stronger free-field results under additional algebraic hypotheses. The conventional derivation uses two transverse oscillator modes and builds the same covariance directly. Our argument explains why an apparently free directional split fails. Scaling both fields rescales a. The proof already uses quantum positivity and commutators, so it cannot by itself explain their origin, fix an action unit or generate a detector event.
