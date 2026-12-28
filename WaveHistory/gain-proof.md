# 27R · Equality in a calibration bound

[Reader first](gain.md) · [Literature and frozen tests](gain-protocol.md) · [Data and comparison](gain-test.md)

## One parameter, one real reading

Let $I$ be a nonempty open real interval. For each $y\in I$ let $P_y$ be a probability measure on the line. Require the mean to equal $y$, the variance to be at most one and the affinity to satisfy

$$
A(y,z)=\int \sqrt{dP_y\,dP_z}\ \ge\ e^{-(z-y)^2/8}.
\tag{1}
$$

The integral is taken using densities against any common dominating measure. All trials have a defined real reading. Discarding a missing label to obtain this hypothesis is disallowed. If an instrument encodes missing as a fixed real sentinel, the result will rule out positive mass there.

**Theorem.** These hypotheses force $P_y=\mathcal N(y,1)$ for every $y\in I$. Conversely this family satisfies all three conditions with equality. There is no initial assumption of densities against Lebesgue measure, common support, a shift model, differentiability, linear measurement operators or even an input Hilbert space in this theorem. The Gaussian efficiency principle is established prior work. The following argument derives all needed regularity from finite comparisons.

For general units with physical displacement $a$, overlap $\exp[-(a-b)^2/(8s^2)]$, calibrated mean $c+ka$ and $k\ne0$, put $y=a/s$, $x=(X_{\rm raw}-c)/(ks)$. The variance ceiling on the raw reading is $k^2s^2$. A zero slope or an unmeasured scale gives no such inference. In the [splitter theorem](../Fields/ladder-proof.md#1-premises-and-claim) the real control label $a$ gives $y=2\sqrt{\nu}\,a$. The input overlap scale $\nu$ is an independent geometric requirement, potentially difficult to certify without already assuming probabilities.

## Finite differences force the score

Total variation is at most $\sqrt{1-A^2}$ by factoring the difference of two squares and applying Cauchy–Schwarz. Hence the family is continuous in total variation. A countable dense list of parameters with strictly positive summable mixing weights gives a single dominating measure $\mu$ by this continuity. Write

$$
r_y=\sqrt{dP_y/d\mu},\qquad q_y=(x-y)r_y,\qquad D=(r_z-r_y)/d,\qquad d=z-y\ne0 .
$$

All vectors are in the same real $L^2(\mu)$ and $\|q_y\|\le1$. With $A=A(y,z)$, (1) and the two mean identities give

$$
\|D\|^2=2(1-A)/d^2\le1/4,\qquad
\langle D,q_y+q_z\rangle=A .
\tag{2}
$$

Indeed the two diagonal terms vanish. The cross terms have factor $(x-y)-(x-z)=d$. Thus $2A\le\|q_y+q_z\|\le\|q_y\|+1$. Taking $z\to y$ gives $\|q_y\|=1$ at every point. Equivalently the variance ceiling is attained. The parallelogram law gives

$$
\|q_y-q_z\|^2\le4(1-A^2)\le d^2.
$$

Next expand the square using (2),

$$
\left\|D-\frac{q_y+q_z}{4}\right\|^2
\le\frac{1-A}{2}\le\frac{d^2}{16},\qquad
\left\|D-\frac{q_y}2\right\|\le\frac{|d|}{2}.
\tag{3}
$$

So $r_y$ is continuously differentiable in this Hilbert space with $r'_y=(x-y)r_y/2$. No exchange of differentiation and an unbounded moment integral was used. [Nishiyama's Eq. (8)](https://arxiv.org/pdf/2010.13548#page=2) already bounds the sum of the two standard deviations from below by $|d|/\sqrt{e^{d^2/4}-1}$ here. A single pair does not enforce the family identity.

## Normalize the resulting exponential tilt

First restrict the equation to $|x|\le M$, where multiplication by $x$ is bounded. The integrating factor gives the unique solution there by the product rule in $L^2$. Exhaust the line by integer $M$, then square for each fixed pair,

$$
dP_z(x)=\exp\{d(x-y)-d^2/2\}\,dP_y(x).
$$

Since the left side integrates to one for $d$ in a neighborhood of zero, the moment generating function of $x-y$ is $e^{d^2/2}$ there. Uniqueness of moment generating functions proves the theorem. Conversely the two Gaussians give (1) by completing a square. For each distinct pair equality holds in (1), while the upper bounds on the secant norm in (2) and on its residual in (3) need not be attained at a finite separation.

## From one interval of readings to a mode

This step needs **additional assumptions**. Suppose the normalized input vectors have Gram matrix $e^{-(z-y)^2/8}$ for $y,z\in I$, with consistent phases. Their closed complex span is unitarily represented by the translates

$$
g_y(x)=(2\pi)^{-1/4}e^{-(x-y)^2/4}.
$$

The Gram identity gives an isometry on finite linear combinations. Its image is dense even when $I$ is very short. For $F\in L^2$ orthogonal to these translates, $\int\overline F(x)g_z(x)\,dx$ is entire in complex $z$ by Cauchy–Schwarz and Gaussian bounds on compact sets, also for differentiated kernels. It vanishes on $I$, hence on the entire real line. The Fourier transform of $g_0$ is nowhere zero, so $F=0$. The same argument gives density of the real span in real $L^2$. This identifies a coordinate representation on the prepared mode. Extra sectors of the physical system are unrestricted.

Keep [27Q's angle inequality for all rays and its two mixture comparisons](intersect-proof.md#precise-premises), restricting the cone there to centers in $I$. The theorem gives the required $g_y^2$ calibration on $I$. The arc proof now covers all positive sums. In the common-background proof a distant center is unnecessary. For a finite list $Y\subset I$ choose $z\in I$ outside
$$
Y\ \cup\ \{i+j-k:i,j,k\in Y\}\ \cup\ \{(i+j)/2:i,j\in Y\}.
$$
Then all products involving the new center have distinct exponential rates from the old ones, and $2z$ differs from $z+i$. The [intersection proof](intersect-proof.md#3-moving-a-shared-background-makes-the-intersection-one-dimensional) applies verbatim. Density and [the real-to-complex argument](narrow-proof.md#narrow-widths-suffice) finish the proof. We conclude
$$
P_f(dx)=\frac{|f(x)|^2}{\|f\|^2}\,dx
$$
on this mode, with the inferred weights of 27Q. The sensitivity of analytic continuation and near-coincident exponents precludes treating this proof as an error estimate. Only the first theorem uses just the calibrating pulses.

## A small variance error with exact translation covariance

Add the premise that all laws are exact translates by $y$ of a single centered law $P$. Keep (1) and relax the variance to $1+\epsilon$ or less. The distance to the unit normal is at most $\sqrt{\epsilon}/2$ in total variation.

Indeed (1) bounds the distance in total variation between $P$ and its translate by $|d|/2$ for small $d$ since $I-I$ contains a neighborhood of zero. Convolution with smooth compactly supported approximate identities therefore converges in total variation. The limit is absolutely continuous. Put $r=\sqrt{dP/dx}$. Translation differences satisfy $\|r(\cdot+d)-r\|_2\le |d|/2$. Fourier transformation and Fatou's lemma at $d=0$ show $r\in H^1$ with $\|r'\|_2\le1/2$. By integration by parts,

$$
\|r'+xr/2\|_2^2=\|r'\|_2^2+\|xr\|_2^2/4-1/2\le\epsilon/4.
$$

One can first insert a smooth cutoff at radius $M$ and send $M$ to infinity. The derivative term of the cutoff is bounded after multiplication by $x$ and is supported in the tails. Apply the unit Gaussian Poincaré inequality to $r/g_0$ against $g_0^2dx$. Its second moment is one, mean is $A(P,\mathcal N(0,1))$ and derivative energy is the left side above. This gives $1-A^2\le\epsilon/4$, proving the assertion. This standard spectral gap estimate controls the calibration pulses only. It does not bound every extrapolation in 27Q.

## Failure with an arbitrarily small variance error and no shift premise

Use the ordinary squared law on **all** inputs, followed by the same stochastic channel. For $x=h(k+t)$ with $k\in\mathbb Z$ and $0\le t<1$, return $hk$ or $h(k+1)$ with probabilities $1-t,t$. The conditional mean is $x$ and added variance $h^2t(1-t)\le h^2/4$. Affinity cannot decrease under a common channel by Cauchy–Schwarz at each output. All 27Q mixture identities persist with the ordinary weights. Yet total variation from any continuous calibration law is one. The lattice breaks translation covariance, which cannot be assumed just from unit gain.

For continuous densities convolve this output with independent uniform noise on $[-h^3,h^3]$. The added variance is at most $h^2/4+h^6/3$. All output lies within $h^3$ of the grid. Inside any bounded interval the total length of this set is $O(h^2)$, and outside it normal tail mass is arbitrarily small as the interval grows. Thus the total variation distance still tends to one. A fixed coarse binning or bounded smooth statistic need not see this. For example the change in $\mathbb E\cos X$ is bounded by $h^2/8+h^6/6$ from Taylor's formula conditional on the original reading. In contrast the cosine at frequency $2\pi/h$ has expectation $\sin(2\pi h^2)/(2\pi h^2)$ with jitter and one without. For a normal reading it is $e^{-2\pi^2/h^2}\cos(2\pi y/h)$. Finer grids require finer measurement.

## Failure of extrapolation even from finitely many perfect curves

For any nonempty finite list of centers let $V$ be their span and $U=2\Pi_V-I$ the unitary reflection. Measure $Uf$ by the ordinary coordinate meter. This preserves all calibration laws on $V$, never expands the statistical angle beyond the ray angle, and obeys (1) of [27Q](intersect-proof.md#precise-premises) with the usual weights on every pair. But for a nonzero real $v\in V^\perp$, the laws on $g_y+v$ before and after the reflection differ wherever $g_yv\ne0$, for any tested center $y$. The readings on extra untested states can change.

For centers $\pm b$ the projection of the unit first excitation $f=xg_0$ is $c\,o$, where
$$
o=\frac{g_b-g_{-b}}{\sqrt{2(1-e^{-b^2/2})}},\qquad
c=\sqrt{\frac{b^2/4}{\sinh(b^2/4)}}.
$$
Parity removes the even part and $\langle f,g_b\rangle=(b/2)e^{-b^2/8}$ gives the coefficient. The reflected input is $2co-f$. This counterexample needs no modification of quantum theory. It changes the apparatus on the unconstrained subspace.
