# 60F · One launch in four at half time

[Index](README.md) · [Prior work and test design](early-protocol.md) · [Program](early.py) · [Data](early-data.csv) · [Controls](early-tests.csv) · [Search](early-search.csv) · [Replay](README.md#replay)

Halfway to the earliest possible complete crossing, at most **one launch in four** can have delivered more than one step. That is true even for devices that will never finish transferring. A faster fraction would tell us to check the frequency range, an unintended shortcut or the evolution model. A positive fraction alone says little about the origin of quantum mechanics.

![Early crossings for a rotation, spectral search, unrelated contact and a forbidden link](early.png)

## A sharp test for imperfect transfer

Let $P=\mathbf1_{Q>\Delta}$ and start with an empty receiver in the normalized pure state $v$. The full step condition from [60B](reach.md) can now be weakened to **just** $Pv=PHv=0$. Enclose the launch spectrum of the autonomous Hermitian generator in an interval of width $W>0$ centered at $c$. Then

$$
\|P e^{-itH}v\|^2\le \sin^4(Wt/4),\qquad 0\le Wt\le2\pi.
$$

The [three-site rotation](fastest.md) reaches equality for the entire interval. Achieving 99% requires at least $2\arcsin(0.99^{1/4})/\pi\simeq0.95489$ of the earliest full crossing time. The statement concerns energy strictly **above** the step. A reading exactly on the boundary does not count.

### Why a line bounds a wave

Put $X=2(H-cI)/W$ and $\theta=Wt/2$. The initial direction and its first change have zero projection into the target. We can subtract **any** straight line in frequency from $e^{-i\theta x}$ before looking there. Take

$$
M=\sin^2(\theta/2),\quad a=1-M,\quad b=\sin\theta,
\quad p(x)=a-ibx.
$$

For $|x|\le1$ the error in the complex plane is at most $M$. Indeed, by symmetry set $u=\theta x$ for $0<x\le1$ and $0<\theta<\pi$. The difference of squared radii is

$$
M^2-|e^{-iu}-p(x)|^2
=2bx\sin u-2a(1-\cos u)-b^2 x^2.
$$

Divide the two subtracted terms by the first positive one. Their ratios are $(a\theta/b)\tan(u/2)/u$ and $bu/(2\theta\sin u)$. Both increase to $1/2$ at $x=1$, since $\tan y/y$ and $y/\sin y$ increase in the relevant intervals by differentiation. This proves the error bound. At $x=0$ the error is exactly $M$, and the limiting times follow by continuity. Apply the spectral theorem on the launch orbit and contraction by $P$, then square.

**A single interior equality fixes the orbit.** For $0<\theta<\pi$ the pointwise error reaches $M$ only at $-1,0,1$. All spectral weight must be there. The residual vector must lie in the target, hence be orthogonal to $v,Xv$. Its values on the three nodes are $-M,M,-M$. The two orthogonality conditions fix weights $1/4,1/2,1/4$. The residual direction is independent of time, so the contact then attains the bound throughout. This argument also proves best uniform affine approximation, since an improvement would violate the attaining example. The two different receipts in [60A](fork.md) survive even this stronger time test.

## Sensitivity and a proposed experiment

If $Pv=0$ but $\|PXv\|\le\epsilon$, the same subtraction and the triangle inequality give the probability ceiling $\min(1,(M+\epsilon\sin\theta)^2)$. The leakage amplitude measures the direct matrix element from the launch to the entire target, in half-bandwidth units. Calibrate it separately by spectroscopy or a measured Hamiltonian, together with a bound on unmodeled occupied frequencies. The result is conditional on that bound. A tiny **undetected** spectral line outside the interval cannot simply be ignored.

Preselect nominal $Wt=\pi$. Allow $Wt\le\pi+0.02$, $\epsilon\le0.01$ and an absolute upward readout or preparation bias of 0.01. Calibrate the energy threshold on known levels, especially at $\Delta$. For 5,000 independent launches let $f$ be the number of definite crossings divided by **all** launches. Reject the calibrated contact assumptions if

$$
f>\left[\sin^2((\pi+0.02)/4)+0.01\right]^2
+0.01+\sqrt{\log(100)/10000}\simeq0.296685 .
$$

This means at least 1,484 definite crossings and at most 1% one-sided error conditional on the calibrations. Misses cannot increase $f$. This is a test of the implementation. Ordinary quantum mechanics predicts the same result. For a classical wave array the squared projection is a measured fraction of intensity. A classical intensity threshold needs its own calibration and noise model.

## Independent attempts to disprove it

[Matrix tests](early-tests.csv) use two propagators, 41 and 81 times and 201 then 1,001 arc points. [Spectral search](early-search.csv) uses seed 29643, three, five and eight frequencies with four starting points per stop. It optimizes the weighted distance to a fitted line directly. The formula does not drive the search. The best values agree within $1.2\,10^{-12}$, including the half-time case. No search proves a global optimum. Complex contacts through 13 levels obey the bound. Direct links of strengths 0.02 and 2 added before bandwidth normalization break the uncorrected ceiling by up to 0.000157 and 0.513 respectively and pass the leakage correction.

The time cutoff matters. An asymmetric three-site example at $Wt=4\pi$ gives a probability about 0.806 where the extrapolated fourth power is zero. The sine formula also needs fresh scrutiny at distances greater than two.
