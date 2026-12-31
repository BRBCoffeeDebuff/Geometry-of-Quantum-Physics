# 37T · Two readings of an inverse-square response

[Plain explanation](turning.md) · [Prior work](turning-protocol.md) · [Checks](turning-check.md)

## 1. The target is an established current

For a real compact smooth primitive $f$ use the transforms of [33G](../ActionScale/boundary-proof.md). Let translations be $g_d(t)=g(t-d)$, $\hat g(k)=\int g(t)e^{-ikt}dt$. Define

$$
H(f,g)=\frac1\pi\int_0^\infty k\,\overline{\hat f(k)}\hat g(k)\,dk.
$$

This is a positive Hermitian form on the complexified inputs, conjugate linear in the first variable. For real data

$$
\operatorname{Re}H(f,g)=B(f,g),\qquad
\operatorname{Im}H(f,g)=-\int f g'\,dt=-\sigma(f,g),\qquad
H(f,f)=\mathcal A(f). \tag{1}
$$

These follow by combining the two Fourier signs in Parseval's identity. With the [previous quarter turn](seam-protocol.md) of multiplier $-i\,\mathrm{sgn}(k)$, $H(f,Jg)=-iH(f,g)$, consistent with $\sigma(f,Jg)=B(f,g)$. Frequencies have dimensions of inverse time. The form has dimensions of action. This is the known [one-particle form of the chiral current](https://arxiv.org/pdf/1806.04967#page=12), up to conventions. The task is to understand what part of this structure follows from the cut.

## 2. If the gap is a Euclidean coordinate

The positive form across the cut has point kernel

$$
F(r)=\frac1{\pi r^2}=\frac1\pi\int_0^\infty k e^{-kr}\,dk,\qquad r>0.
$$

For the [joined sheet](seam-proof.md#3-continuum-cross-term), $r=x+y$ on positive half-labels. Ideal data for all separated test functions determine this smooth kernel by localization. Under the additional rule that $r$ is an auxiliary Euclidean separation with a nonnegative spectrum of decays, the exact Laplace data on an open interval fix the spectral measure. Indeed the transform is holomorphic on the convergence half-plane. For measures converging at every positive argument, equality there follows by analytic uniqueness. Fix a positive real argument and invert the Fourier transform of the finite exponentially damped measure. This gives the unique rate density $k/\pi$.

**Further identification.** Let each rate $k$ be the positive frequency on the physical signal clock. Then

$$
\iint f(x)g(y)F(\epsilon-i(x-y))\,dx\,dy
=\frac1\pi\int_0^\infty k e^{-\epsilon k}\overline{\hat f(k)}\hat g(k)\,dk
\longrightarrow H(f,g) . \tag{2}
$$

Here $f,g$ are real. The equality follows for $\epsilon>0$ by absolute convergence and the limit follows by domination in Fourier space. The limiting distribution has real kernel $-1/[\pi(x-y)^2]$ off the diagonal and the imaginary part in (1) supported on the diagonal. Substituting zero directly into the divergent real-space integral is invalid. Choosing the opposite continuation conjugates the answer on real inputs. The Euclidean data alone do not orient the laboratory clock.

**Wrong operation.** If instead one translates a fixed prepared half-label in (37S.1) by $h$ and continues only $h$ to $id$, the resulting integral is

$$
\frac1\pi\int_0^\infty k e^{-ikd}\overline{\mathcal L f(k)}\mathcal Lg(k)\,dk.
$$

The labels still carry the Laplace weights. Already at $d=0$ the self-comparison is $C(f,f)$ rather than $\mathcal A(f)$. Equation (2) continues the **point kernel** before smearing in physical time. Neither continuation is an operation that an ordinary time delay performs on the sheet. This distinction also prevents identifying real-time evolution with exponential decay.

## 3. If we know only the separated real response in physical time

Now assume a translation-invariant Hermitian tempered distribution $K(x-y)$ for the pairing, and choose the positive spectral orientation $\operatorname{supp}\widehat K\subset[0,\infty)$. This is the positive-frequency choice for the difference $x-y$. Assume that for all real separated inputs the real response equals the off-diagonal value from (1). The input class includes both signs and arbitrary smooth localized supports. Add the following premise.

**Locality of the phase.** The imaginary response vanishes for disjoint supports. This holds for the chiral current. It is an additional condition on this traveling signal. It does not follow for arbitrary events separated in time at a single laboratory. If only a loop phase modulo $2\pi$ can be measured, a continuous range of weak scalings is needed to exclude wrapping.

Then the only pairing is (1). In fact $K-K_H$ vanishes away from zero. To see this, test against a pulse supported away from zero and an approximate identity at zero. Their supports are eventually disjoint. The difference distribution is therefore a finite sum of derivatives of a delta function. Its Fourier transform is a polynomial. It must vanish on the negative half-line by the chosen spectral support, hence identically. This is a direct application of the point-support theorem. Positivity is satisfied by the result and is not needed for uniqueness once the spectral support is prescribed.

There is an alternative using **dilation invariance of the real part**. Send both labels to $f(t/b),g(t/b)$ for every $b>0$. The real off-diagonal data leave only a real, even, point-supported ambiguity. A term $\delta^{(2n)}$ contributes a bilinear form scaling as $b^{1-2n}$. No finite combination can be invariant at every $b$ except zero. One-sided spectral support then fixes the imaginary part too. In detail, a purely imaginary Hermitian difference has odd spectral distribution, which cannot be one-sided except at zero. With positive-type tempered pairings their Fourier transforms are positive measures, so the remaining signed measure at zero is even and must vanish. **This version requires positivity** or exclusion of zero-frequency derivative distributions. One may equally impose the complete real sheet action, which fixes the real part by polarization immediately.

In the periodic case the difference at coincidence is a finite sum of periodic delta derivatives. Its Fourier coefficients are polynomial in the integer index. If the entire kernel is tested including the constant, vanishing on all negative indices suffices. For primitives modulo constants use the zero-mode-free representatives of the distributional kernels and local test pulses before quotienting. Testing only a finite Fourier band does not establish this assertion.

## 4. Broken premises and stability

**Retain only the real off-diagonal data.** For any $\ell>0$ of time dimension put

$$
H_\ell(f,g)=H(f,g)+\frac{\ell}{\pi}\int_0^\infty k^2\overline{\hat f(k)}\hat g(k)\,dk.
$$

This remains positive with the chosen one-sided spectrum. On real data its extra real part is $\ell\int f'g'$, zero across a gap. The cost of a single pulse increases by $\ell$ times its energy. Its additional point kernel is the limit of $2\ell/[\pi(\epsilon-i(x-y))^3]$. For $g$ to the right of $f$ its imaginary part contributes $2\ell/[\pi(y-x)^3]$. This violates phase locality and dilation invariance. It would also change the **Euclidean** decay in §2 by $2\ell/(\pi r^3)$. It is an ambiguity in the separated physical real measurements, never an ambiguity of an exact analytic continuation of the specified Euclidean function.

**Remove spectral orientation.** For real inputs a convex combination of $H$ and its conjugate has the same real part, is positive after complexification, and retains phase locality. The imaginary coefficient can range from minus one to one, including zero. If the spectrum is restricted to one side but that side is unspecified, there are two conjugate choices. Orientation therefore matters independently of the cost.

**Finite accuracy.** A perturbation with positive spectral density $\ell^2 k^3/\pi$ respects phase locality since its imaginary part is a third derivative contact term. Its extra real kernel at separation at least $r_0>0$ has magnitude at most $6\ell^2/(\pi r_0^4)$, also the bound on its extra Euclidean response. Against separated inputs multiply this bound by their two $L^1$ norms. Yet for $f(t)=\exp[-t^2/(2w^2)]$ of unit height in fixed units the action changes from 1 to $1+\ell^2/w^2$. At $w=\ell$ it doubles for arbitrarily small $\ell$. This shows lack of uniform stability on unrestricted input scales. Smooth compact approximants have the same limiting behavior. The perturbation violates exact dilation invariance. No instability for a known fixed spectral law or a fixed bandwidth has been inferred from this example.

## 5. What probability and phase require

If wave amplitudes are represented by unit coherent vectors for this inner product, their overlap is

$$
L(f,g)=\exp\{[-\mathcal A(f)-\mathcal A(g)+2H(f,g)]/(2a)\}.
$$

It has a positive Gram matrix by the exponential power series. Its modulus squared gives $P(f,g)$ of [36H](clock-proof.md) and its phase is $-\sigma(f,g)/a$. The modulus-squared rule and a physical way of controlling the phase have been stated separately. Nothing in (2) forces a laboratory to implement those vectors, select a single outcome or realize the joint [probability geometry of 37R](orthogonal.md). The full real action was already available before using continuation. What is clarified is how positive frequency and locality can supply the missing orientation-dependent pairing for that action.
