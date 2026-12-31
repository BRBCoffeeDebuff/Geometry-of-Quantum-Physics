# 36X · Extending a device from dense preparations by randomization

[Plain-language account](mixing.md) · [References](mixing-protocol.md) · [Checks](mixing-check.md)

## Statement and assumptions

Assume [36V](latent-proof.md) and [36W](prepare-proof.md) at fixed $a>0$ for the input and output modes. Use their unique **pre-loss** coordinates. All optical state spaces below have a fixed finite number of modes. Let $N$ denote total occupation, a count in the representation, and work first with finite-mean prepared states. For fixed nonzero mode frequencies this is equivalent to finite mean oscillator energy up to constant factors and ground-state conventions.

A device assigns each available input a normalized positive output with all classical branches retained. Write it as a direct sum $\mathcal G(\rho)=\bigoplus_b G_b(\rho)$ of positive trace-class tables with $\sum_b\mathrm{Tr}\,G_b(\rho)=1$. There are finite or countably many branches. Include loss, no signal, late or failed events as appropriate, using explicit flags. The state spaces on the branches are fixed. The assignments are inferred by joint records of the device and the calibrated optical tests, including the probability of each branch. They need not initially be affine or continuous. Assume the following.

1. **Equal randomized inputs have equal randomized outputs.** Whenever two probability distributions on finite or countable lists of available preparations have the same averaged input scan and finite average delivered occupation, the corresponding mixtures of flagged outputs agree. This asserts both blindness to the hidden randomizer and substitution of preparations. It is enough to require the equality for the two recipes directly, without treating every such mixture as an independently accessible input to the device. By the injective linear scan representation for positive transmission, the equality is equivalent to equality of the input tables. For countable sums this follows by absolute trace-norm convergence and bounded detector effects.
2. **Local use.** The same first condition holds on the jointly available preparations with one auxiliary oscillator, with the device acting on the original input only. For independent products of available inputs the full output is $\mathcal G(\rho)\otimes\sigma$ for reference $\sigma$. Include any other tested finite collection of spectators in this assumption to identify the actual joint action there as well.

**Conclusion.** On every available finite-mean input the assignment agrees with a unique quantum instrument, a family of completely positive linear operations whose sum preserves trace. The extension is continuous on trace class. On the tested joint inputs it acts by the identity extension. Without the second condition the argument gives a positive trace-preserving map to flagged outputs. With countable tests unrestricted in mean it applies to all available inputs, including those with infinite mean. The finite-mean version alone says nothing about a device given an additional infinite-mean preparation directly.

The conclusion on the full theory is familiar from [Wilson and Ormrod, Theorem 2](https://arxiv.org/pdf/2305.20063#page=11). The purpose here is to bridge the actual approximate domain to such an extension without assuming the exact finite projectors used in [36B](device-proof.md).

## Weighted density of the actual finite-mean preparations

For $\epsilon>0$ use $B=(I+\epsilon N)^{1/2}$ and write $\|X\|_\epsilon=\|BXB\|_1$ whenever this congruence is trace class. Equivalently take operators $X=B^{-1}YB^{-1}$ with trace-class $Y$. On positive inputs this norm is the trace plus $\epsilon$ times the unnormalized mean occupation. It dominates trace norm.

Finite-occupation projections approximate the identity in this norm on its domain because they commute with $B$ and cut off a trace-class $Y$. For each finite target in [36W](prepare-proof.md#remote-preparation), the conditional approximations have the form $D E^T D$ before final normalization, with pair weights $D_{\alpha\alpha}=(1-r^2)^{m/2}r^{|\alpha|}$ and rescaled effects converging in operator norm. Since $BD$ is Hilbert–Schmidt,
$$
\|D(E-E')^T D\|_\epsilon\le \|BD\|_2^2\|E-E'\|.
$$
The limiting acceptance after known scale removal is positive for that fixed recipe. Normalization therefore preserves convergence in the weighted norm. All these retained signals have finite mean. This applies to mixtures and the larger joint system too. Consequently the operators $B\rho B/\mathrm{Tr}(B\rho B)$ of actually available finite-mean preparations are trace-norm dense in the whole set of density operators. For the last assertion first invert the weighting on finite blocks, approximate, then take larger blocks. This step cannot be inferred from ordinary trace-norm density alone.

## Why the device cannot expand distance

Use the standard residual construction for an [isometric quotient of absolutely summable sequences, Theorem 2.20](https://www.math.uh.edu/~bgb/Courses/Math7321S17/Math7321-20170126.pdf#page=4). Let $X$ be any Hermitian finite linear combination of available finite-mean states. Fix $0<\eta<1$. Take the positive and negative spectral parts of $BXB$. Approximate each nonzero normalized part in trace norm to within $\eta$ by the weighted representatives above, preserving its trace in the coefficient. Pull back with $B^{-1}$. This writes $X$ as a signed combination of at most two available states plus a residual of weighted norm at most $\eta\|X\|_\epsilon$. The weighted cost of these terms equals $\|X\|_\epsilon$. Repeating on the residual gives
$$
X=\sum_j c_j\rho_j,\qquad
\sum_j |c_j|(1+\epsilon\langle N\rangle_j)
\le\frac{\|X\|_\epsilon}{1-\eta}. \tag{1}
$$
Each residual is in the weighted space. No residual has to be physically preparable. This is an absolutely convergent series, and all coefficients are real.

For any two signed representations, subtract them and group positive coefficients on one side and negative on the other. The total masses of the two sides agree by taking the trace. Unless both vanish, divide by that mass. This gives two positive lotteries of equal input and finite mean occupation, exactly the setting of assumption 1. Their output averages therefore agree. In particular finite signed combinations define a real linear map $\Phi$ independent of representation. Comparing a finite combination to (1) gives
$$
\|\Phi(X)\|_1\le \sum_j |c_j|\le\|X\|_\epsilon/(1-\eta),
$$
because each normalized flagged output has trace norm one. Let $\eta\downarrow0$, then $\epsilon\downarrow0$. For a positive finite-mean $\rho$, $(B-I)\sqrt\rho$ tends to zero in Hilbert–Schmidt norm since $(\sqrt{1+\epsilon n}-1)^2\le\epsilon n$. Factor the two congruence terms to get $B\rho B\to\rho$ in trace norm. Finite linearity now gives
$$
\|\Phi(X)\|_1\le \|X\|_1 . \tag{2}
$$
If all countable ensembles are covered, the proof just uses $B=I$ and ordinary density. No energy weighting is necessary in that stronger version.

## Why the extension is a quantum instrument

The Hermitian span is dense by 36W. Equation (2) gives a unique real continuous extension, positive by density of the normalized available preparations in the positive base, trace preserving by continuity. Complexify using Hermitian real and imaginary parts. This gives a bounded complex linear map, without needing (2) on non-Hermitian elements for construction.

Apply the same proof on the joint system. The extended positive joint map agrees with the product formula on products by local use and continuity. Finite sums of products of Hermitian trace-class operators span all finite matrix blocks over the reals. This can be checked with tensor products of diagonal projectors and real and imaginary matrix-unit combinations. Thus on every finite-dimensional reference block the joint map is $\Phi\otimes I$, first on finite signal blocks, then by continuity. One oscillator contains reference blocks of all finite sizes. Positivity of that joint map proves complete positivity. Compressing to each classical flag gives a completely positive branch and the total trace condition makes an instrument. The extension on arbitrary finite-mode spectators where the hypotheses hold agrees by the same product density.

Only independence on **product** inputs was imposed for locality, but the mixture and output premises were imposed on **joint**, potentially entangled inputs. Equal unconditioned remote histograms alone do not imply this. Transposition is an immediate warning. It maps isolated density operators to density operators. Partial transposition of an entangled two-level pair can have a negative eigenvalue.

## Why finite lotteries alone can be too weak

Here is a counterexample to a general inference from density and finite affinity. On one oscillator consider the convex hull of all finite occupation matrices and the diagonal thermal table $H$ with entries $p_n=2^{-n-1}$, starting at zero. The set is dense even in each of the weighted senses used above for finite-mean states. For a member $X$ of this hull, its weight of $H$ is
$$
c(X)=\lim_{n\to\infty}2^{n+1}X_{nn}.
$$
This is affine for all finite mixtures and belongs to $[0,1]$. Let the device produce a classical bit with that probability. It lights with certainty on $H$ and never on a finite truncation. The normalized truncation to the first $M$ levels differs from $H$ by trace distance $2^{-M}$. Equation (2) fails arbitrarily badly. The countable identity $H=\sum p_n|n\rangle\langle n|$ with mean occupation one detects the failure.

This toy domain even permits a joint variant. Take the finite convex hull of all finite joint blocks and products of the specified signal family with finite-mean references. The subnormalized reference table on flag one is the limit of $2^{n+1}\langle n|X_{AR}|n\rangle$ in trace norm, positive since the finite block contributions eventually vanish. Flag zero is the remaining marginal, positive on this domain. Independent inputs obey product locality. This example is about dense abstract families. It is not asserted to be closed under every drive in 36V.

**Cost distinction.** In a different toy preparation budget charge one for the direct thermal source and $4^n$ for a preparation in a finite block with highest level $n$. The geometric mixture has finite delivered energy but infinite mean charge. If countable mixtures are admitted only at finite mean charge, then the diagonal remaining after the direct thermal contribution has finite $4^n$ moment. Multiplying those residual entries by $2^{n+1}$ still gives a sequence tending to zero. The same tail flag therefore respects all allowed equalities in this budget. This is a failure of replacing the hypothesis by a general finite-price promise. It is not a cost estimate for the real drives.

The signed expansion (1) can use at most two terms per stage and a geometrically bounded tail mass. Sampling a finite stage is almost sure. There is no corresponding bound on how many discarded launches a selected preparation needs. Rejecting the countable-recipe hypothesis leaves a genuine question about the concrete optical domain. Existing finite tests cannot establish the hypothesis by extrapolation.
