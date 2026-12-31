# 70Z · When every local field reading is fixed

[Index](README.md) · [Prior work and test design](sharpcriterion-protocol.md) · [Program](sharpcriterion.py) · [Data](sharpcriterion-data.csv) · [Trials](sharpcriterion-trials.csv) · [Replay](README.md#replay)

**An occasional large pulse need not cause measurement ambiguity.** An exponential distribution of squared gains permits arbitrarily large pulses and still gives a unique set of sharp local field measurements. What matters is whether polynomials can approximate gain selections even after many field factors have amplified the rare pulses.

This closes the converse in [70Y](sharpfields.md). It also separates uniqueness of a sharp observable from uniqueness of the vacuum scale itself. A fluctuating scale can be measured unambiguously.

![A field-domain approximation can improve in the relevant average and get worse far out in the tail](sharpcriterion.png)

## Criterion

Within [70W](onecenter.md), the following are equivalent.

1. The real compact smears have a simultaneous translation-covariant choice of self-adjoint extensions on the same polynomial-cyclic Hilbert space, with strongly commuting measurements at spacelike separation.
2. For a representing probability $\mu$ on $[0,\infty)$ of the central moments, every measure
$$
 d\mu_k(v)=v^k\,d\mu(v),\quad k=0,1,2,\ldots
$$
is determinate in the Hamburger moment problem.

Under these conditions **each real smear is essentially self-adjoint already on the polynomial domain**. In particular there is only one such family. The test at $k=0$ already ensures there is no choice of representing probability left. A null field smear is simply the zero operator. No claim about unrelated self-adjoint extensions outside the simultaneous local problem is required.

### Necessity

In step 3 of [70Y](sharpfields.md) project onto the $(k+4)$-particle component of the unit packet instead of four particles. Every contributing word has length $k+4+2j$, $j\ge0$. Bounded central selection of $X^{k+4}\Omega$ gives an arbitrary bounded multiple of $v^{(k+4)/2}$ on that component, up to the nonzero factorial factor. Taking the truncated reciprocal as before implies
$$
 v\in\overline{v^2\mathbb C[v]}^{\,L^2(\mu_k)} .
$$
For an indeterminate measure the derivative at zero is continuous on polynomials in this norm, an impossibility. This is the same [kernel argument](sharpfields-protocol.md) for every k, including odd k. Finite support is immediate.

### Sufficiency

Use the free positive-frequency Fock space for W at every $v>0$, with fields $\sqrt v\,F_{\rm free}(f)$, and just one vacuum line with zero field if $\mu$ has mass at zero. Integrate these spaces with measure $\mu$. The field polynomial inner products are exactly those of 70W. Hence the given cyclic space embeds isometrically as the closure of this polynomial orbit. Translations act fiberwise. On each positive fiber the real field is a Segal field with its standard self-adjoint closure. Indeed repeated application to a vector with at most n particles has norm bounded at step j by a constant to the jth power times $\sqrt{(n+j)!/n!}$ times the original norm. The analytic-vector theorem applies there. The fiberwise spectral measures commute for spacelike supports by the free Weyl relations with zero symplectic pairing.

It remains to show that the embedding fills the required space and is a **graph core** for each field. In the n-particle part the polynomial orbit contains
$$
 v^{n/2}p(v)\,\xi_n,
$$
where $\xi_n$ ranges over a dense span of symmetric tensors of smeared free packets. Remove lower particle components by free Wick subtraction, multiplying each scalar contraction by V, itself a polynomial bracket. Further powers of V give arbitrary p. At $n=0$ include the constant polynomial at zero as usual.

By the [Riesz density theorem](sharpcriterion-protocol.md) for $\mu_n$, the polynomials are dense in $L^2((1+v^2)d\mu_n)$, equivalently $(v-i)$ times polynomials are dense in $L^2(\mu_n)$. They are also dense in $L^2((1+v)d\mu_n)$ by truncation and domination. Multiplying by $v^{n/2}$ thus approximates arbitrary n-particle coefficients in the latter graph weight relative to $\mu$, omitting the nonexistent excited fiber at zero. On each fixed n the squared graph norm of a scaled field is bounded above by a constant times the norm squared with weight $1+v$, from the creation and annihilation estimates. This proves both ordinary density and approximation of finite-particle simple sections of bounded scale support in graph norm.

For completeness these simple sections form a core for the fiberwise self-adjoint field. Test a vector orthogonal to their images under the field plus or minus i against each finite-particle tensor from a countable dense family, multiplied by arbitrary measurable indicators of bounded scale support. Almost everywhere it is orthogonal to the corresponding fiber ranges. Those ranges are dense by the free analytic-vector argument and fixed-particle norm bounds. Thus the vector vanishes. This gives both dense ranges and proves essential self-adjointness on the original domain. There is no assumption of a common exponential tail in this argument.

## Examples and a numerical challenge

* Finite support including zero works by interpolation. For equal weights at 0 and 2 the sharp readout has a half-probability atom at zero and an ordinary normal of variance 2 in the remaining half. Polynomial locality never excluded atoms.
* $\mu(dv)=e^{-v}dv$ on the positive half-line works since every weighted law has exponential integrability near the origin. It has no finite maximum gain.
* The [lognormal example](sharpfields.md) fails already at $k=0$. Adding a larger measurement space changes the problem.

[Exact rational projections](sharpcriterion-data.csv) approximate $e^{-v}$ with weight $(1+v)v^ke^{-v}$. Independent 120-node Gauss–Laguerre checks meet the registered tolerance. At degree 14, $k=0$, relative squared error is $5.23\times10^{-9}$ while pointwise error at $v=120$ exceeds $10^{12}$. Graph convergence gives no uniform control at extreme gain.

A [calibrated wave comparison](sharpcriterion-trials.csv) uses $\cos(2Q)$. Its mean is $e^{-2}$ at fixed scale and $1/3$ under exponential mixing. In 5,000 independent gain preparations assign the exponential alternative above .235. With absolute bias .01 including misses scored as zero, both Hoeffding bounds are below $3.38\times10^{-9}$. Direct simulated readings at two sample sizes pass the five-error check, seed 70026. Common drift must be independently excluded. The experiment tests a stipulated gain distribution. Both standard quantum oscillators and classical Gaussian waves predict it.

**Decision.** Within this domain the extension question reduces to weighted scalar moments. Assuming ideal spectral measurements remains stronger than the operational requirement of a local physical meter. This classification is conditional mathematics, with no evidence for a particular gain law or action quantum.
