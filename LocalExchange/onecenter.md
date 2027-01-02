# 70W · One hidden scale for the whole field

[Index](README.md) · [Prior work and test design](onecenter-protocol.md) · [Program](onecenter.py) · [Data](onecenter-data.csv) · [Contacts](onecenter-contacts.csv) · [Trials](onecenter-trials.csv) · [Replay](README.md#replay)

**A hidden gain can survive. Within this model it must affect the entire field together.** Imagine two probes so far apart that the ordinary field fluctuations at one tell you almost nothing about the other. If both see the same hidden change of scale, the *squares* of their readings remain correlated. That correlation directly measures the variance of the hidden scale. Even one probe and its distant copy suffice.

This statement concerns all polynomial moments of **one source-free Maxwell field** under the operator assumptions below. It gives no common calibration between light and matter. A pair of independent free fields can have two different scales.

![Fourth moments for common and separate gains, and a failed directional mixture](onecenter.png)

## Conditional result

Keep [70V](twovacua.md) without uniqueness of the invariant vector. Retain operator locality, local cyclicity, a positive metric, tempered products and the forward spectrum. Use the full [70U](travelfrequency.md) matrix W with $a>0$, no zero atom and units $c=1$. Work on the invariant polynomial domain. For every ordered product of $2n$ fields the expectation equals the Wick pairing sum for W multiplied by $m_n$. Odd moments vanish. The $m_n$ are moments of a **single** nonnegative variable V with $m_0=m_1=1$. This is a moment representation. We need neither uniqueness of its representing measure nor a decomposition theorem for unbounded fields.

### 1. Central brackets live in a finite-dimensional space

Through the first sentence of step 4 of 70V, each compactly smeared bracket applied to $\Omega$ is invariant under simultaneous translation. Subtract its translate as an operator. The difference is localized in a bounded region and annihilates $\Omega$, hence is zero by local cyclicity. Translate the bracket spacelike away from any other compactly smeared field. It then commutes with that field, so the original bracket is central on the domain.

The vector distribution $[F_i(x),F_j(y)]\Omega$ depends only on $z=x-y$, solves the wave equation and has causal support. It is tempered in Hilbert norm by the four-point bound obtained by squaring smeared norms. The two Cauchy data are vector distributions supported at the spatial origin. To see the traces, spatial Fourier transformation gives the usual cosine and $\sin(rt)/r$ solutions with distribution coefficients. Equivalently the inverse wave evolution matrix applied to the pair of solution and time derivative has zero time derivative, hence is constant. These multipliers are smooth at zero and polynomially bounded with derivatives on bounded time intervals. Causal support gives point support for both traces. Finite distribution order on a compact neighborhood then gives finite sums of derivatives of delta with vector coefficients, by Taylor subtraction. There are only six components and finitely many pairs.

Consequently the bracket vectors span a finite-dimensional space. The map $T\mapsto T\Omega$ on the span of compact brackets is injective by local cyclicity. Their **operator** span S is therefore finite dimensional. Choose a basis of actual smeared brackets. All distributional identities in this basis extend to Schwartz smears by continuity of matrix elements. This is the finite-order input. It does not presume the same derivative order separately in every sector.

### 2. The mean controls the whole space

Let $\mathcal Z$ be the unital star algebra of central bracket polynomials and $D_0=\mathcal Z\Omega$. These vectors are invariant. For $v=Z\Omega$ let $W_v$ be the positive two-point measure in v, without normalizing. It has no zero atom. In fact invariant projection of $F(f)Z\Omega$ is zero. Average translations over growing spacetime boxes, commute Z past the translated field and move it onto any domain test vector as $Z^\dagger$. The remaining average of $F(f)\Omega$ tends to zero in norm by the spectral theorem. Domain density proves the claim. Polarization gives the same support statement for cross terms.

At strictly positive energy the Fourier transform of the bracket expectation in v is exactly $W_v$, since the reversed product has negative energy there. Thus every nonnegative smooth matrix test away from zero on the positive shell gives a T in S with
$$
 \langle v,Tv\rangle=W_v(\mathrm{test})\ge0\qquad(v\in D_0).
$$
Use a smooth compact extension to positive energy and contract indices in positive trace order. The bracket depends only on separation, so the mean coordinate can be smeared with an arbitrary unit-integral function. T is Hermitian on $D_0$ by polarization, and on the field domain by injectivity applied to $T-T^\dagger$.

Here is the useful compactness step. The cone of elements in S positive on $D_0$ is closed. On this cone $\langle\Omega,T\Omega\rangle=0$ forces $T\Omega=0$ by form Cauchy–Schwarz against $D_0$, which contains $T\Omega$. Hence T is zero. On the unit sphere of the cone the vacuum functional therefore has a strictly positive minimum. For each fixed v, boundedness of its linear functional on that sphere yields a finite constant $b_v$ with
$$
 0\le W_v\le b_v W .
$$
This holds for every spectral test and extends by measure approximation. We did not divide pointwise by a mean density in some hypothetical individual sector.

### 3. Directional freedom disappears

Domination gives absolutely continuous traveling weights on the light shell with matrix norm $O_v(r)$ at both ends, $r=|k|$. Their ranges obey transversality and the same E,B relation as W by positivity on its null space. All equal-time bracket coefficients are polynomial in k by locality, with traces justified by this growth. They are homogeneous linear by the bound. As in [70S](curlcontact.md), transversality on both indices forces complete antisymmetry of the three-index coefficient. Thus each is proportional to $C=i k\times$. Exchange symmetry makes the BB bracket zero as in 70U. The EB bracket is $i a_v C$ for a real constant. With $E=iCB/r$ and coincident opposite BB weights it is also $2iC W_{v,BB}/r$. Invert C on the transverse plane to get
$$
 W_{v,BB}=a_v r\Pi/2,\qquad W_v=(a_v/a) W,\qquad a_v\ge0 .
$$

Choose one positive test normalized to $W(\mathrm{test})=1$ and call the corresponding central operator V. All brackets now equal their vacuum scalar value times V. Indeed the diagonal forms agree on $D_0$ by the last formula and the absence of zero atoms. Polarize, apply to $\Omega$ and use injectivity. V is positive on $D_0$ and has mean one there in $\Omega$.

### 4. From brackets to moments

Apply the adjacent-exchange induction of 70V in **all** matrix elements between u,v in $D_0$. Each exchange brings down V, which can be absorbed in v. For even length the coefficient of the ordinary Wick sum is $\langle u,V^n v\rangle$. The symmetric residual vanishes by the same first and last spectral argument since there are no one-field zero atoms in these vectors. This includes odd lengths. Restrict V to the polynomial orbit of $\Omega$ under V alone, dense in its own closure. Its positive symmetric restriction has a nonnegative Friedrichs extension. The spectral measure in $\Omega$ gives the claimed moments since the extension agrees on every polynomial vector. No joint spectral theorem for the original unbounded fields was used.

## A single clustering check

For a real compact smear X of unit variance and a spatial translate Y at spacelike separation let $\rho=\langle XY\rangle$. Then
$$
 \langle X^2Y^2\rangle-1=(m_2-1)+2m_2\rho^2 .
$$
Spatial decay of $\rho$ follows from the integrable smeared Maxwell density. Vanishing of the left side at large separation gives $\|(V-1)\Omega\|^2=0$. Centrality then gives V equal to identity on the field polynomial orbit. Even at **finite** separation exact equality to $1+2\rho^2$ for the product moment suffices. No assumption of a unique invariant vector was needed. Choosing a null probe would make this check empty.

## What fails and what can be measured

Take two positive spectra multiplying W by $1\pm(3\hat k_z^2-1)/4$. Their mean is exact, but either sector makes the mixed contact nonpolynomial. [Linear fits](onecenter-contacts.csv) with 5,000 held-out directions have relative errors .169 in each sector and below $10^{-14}$ for the mean. Mean locality alone would miss this failure.

[Direct Gaussian pairs](onecenter-data.csv), seed 70023, at 25,000 and 400,000 trials meet the registered five-error checks. Separate scales on orthogonal modes can mimic the marginal histograms but give a different rate for both readings landing within half a nominal RMS unit. [Exact worst binomial risks](onecenter-trials.csv) are below $4.24\times10^{-7}$ and $1.41\times10^{-14}$ at 7,620 hits out of 30,000 with bias .003. Randomize gains per preparation, characterize common drift and loss independently and keep every attempt. This checks an analogue with deliberately controlled gains. A fixed superselection sector need not resample between experiments.

**Assessment.** One scalar moment sequence replaces hypothetical direction-dependent noise under strong quantum and local assumptions. The free Gaussian description with a fixed scale is still shorter. The proof uses the [causal bracket structure](onecenter-protocol.md) and gives no numerical value of a. A finite experimental bound on one fourth moment need not control arbitrarily high moments.
