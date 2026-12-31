# 42P · A non-Gaussian boundary law with positive derivative reflection

[Guide](chords.md) · [Literature](chords-protocol.md) · [Calculations](chords-check.md)

## 1. An invariant Poisson process on pairs

Use the normalization in [42M](reflection-proof.md) with unit covariance coefficient. For real smooth compact tests,
$$
 A(h)=\frac1\pi\int_{x<y}\frac{(h(x)-h(y))^2}{(x-y)^2}\,dx\,dy .
$$
Fix $a>0$. Put Poisson points on unordered pairs with intensity $dx\,dy/[\pi a^2(x-y)^2]$ on $x<y$. Give each an independent fair sign $\epsilon$. A point contributes $a\epsilon(h(x)-h(y))$. Define $Y_a(h)$ by the mean-square limit of sums on finite-intensity exhaustions. The sums are centered with total variance $A(h)$, so the limit exists independently of the exhaustion. As in [42N](bulknoise-proof.md), variance continuity gives a distribution-valued process. Its characteristic functional is
$$
 \begin{aligned}
 \log\chi_a(h)
 &=\frac1{\pi a^2}\int_{x<y}
 \frac{\cos(a(h(x)-h(y)))-1}{(x-y)^2}\,dx\,dy\\
 &=-\frac{A(\sin(ah))+A(1-\cos(ah))}{2a^2}.
 \end{aligned} \tag{1}
$$
The second line is the squared chord identity on a circle. Compare the [known compact dissipative action](chords-protocol.md). The nonlinearity here is in the **test** of a linear random distribution. The rule differs from independently sampling the slopes in each patch of the filling.

Invariance of $dx\,dy/(x-y)^2$ under Möbius transformations on the compactified line follows by the Jacobian. A change in the order of endpoints is absorbed by the fair mark. Constants in a test make no contribution. All finite joint laws are invariant. Two bounded families of compactly supported tests moved far apart depend on disjoint Poisson sets except for pairs joining the two support sets. Their expected number is $O(d^{-2})$ at large distance $d$. Removing that shared set gives independent readings, with probability of any change tending to zero. This proves translation clustering.

The fourth cumulant at a single nonzero test is
$$
 \kappa_4(Y_a(h))=\frac{a^2}{\pi}\int_{x<y}\frac{(h(x)-h(y))^4}{(x-y)^2}\,dx\,dy>0 .
$$
All moments exist since each jump of a fixed test is bounded and its squared size is integrable. As $a\downarrow0$ the joint laws approach those of the Gaussian by dominated convergence in (1). No nonzero $a$ is picked by covariance.

## 2. Full reflection positivity

Use $\theta h(t)=-h(-t)$. For positive-time tests write $E_h=e^{iY_a(h)}/\chi_a(h)$. Its reflected inner product with $E_g$ is $\chi_a(g-\theta h)/(\chi_a(h)\chi_a(g))$. Only crossing pairs survive in the logarithm. For $x,y>0$ the difference of cosines in the integrand is
$$
 \cos(a h(x)-a g(y))-\cos(a h(x))-\cos(a g(y))+1 .
$$
Write $s_h=\sin(ah)/a$, $c_h=(1-\cos(ah))/a$ and let $L$ be the Laplace map in [42M §2](reflection-proof.md#2-which-reflection-gives-positive-lengths), with range dense in $\mathcal H=L^2(\mathbb R_+,k\,dk/\pi)$. The crossing kernel is $1/[\pi(x+y)^2]$. The normalized reflected matrix is exactly
$$
 \langle E_h,E_g\rangle_{\rm ref}
 =\exp\big(\langle Ls_h,Ls_g\rangle+\langle Lc_h,Lc_g\rangle\big). \tag{2}
$$
This is positive by the series of symmetric tensor powers. There is no restriction to small amplitudes. Linear combinations of exponentials are dense in positive-time $L^2$ by Fourier uniqueness on every finite collection of readings, followed by cylinder approximation. Reflection preserves the underlying law, so ordinary Cauchy–Schwarz bounds the reflected form. It extends to the entire positive-time space. This verifies a stronger property than positivity on linear or quadratic tests alone.

With the scalar reflection the sign in front of the sine term reverses. The reflected norm squared of $E_h-1$ is then negative for small nonzero test amplitude. The cosine contribution starts at fourth order whereas the sine contribution starts at second order.

## 3. Which state vectors occur?

Let $\operatorname{Exp}(v)=\bigoplus_{n\ge0}v^{\otimes n}/\sqrt{n!}$. Formula (2) sends the reflected classes of $E_h$ isometrically to $\operatorname{Exp}(Ls_h,Lc_h)$ in symmetric Fock space over $\mathcal H\oplus\mathcal H$. Positive-time shifts multiply either component by $e^{-bk}$ for delay $b$. In fact their closed linear span is the whole doubled Fock space for any $a>0$.

Here is the density step. On a finite union of bounded intervals strictly inside the positive axis the Laplace map on $L^2$ is compact, since its squared kernel integrates to $\int dt/(4\pi t^2)<\infty$. The possible point values $(s_h,c_h)$ lie on a circle of radius $1/a$ around $(0,1/a)$. On each member of a disjoint interval partition choose any point inside that disk. Take a periodic fine alternation of finitely many phase values producing the chosen average on each interval. Smooth on a set of vanishing length and set the phase to zero off those intervals. The bounded pairs converge weakly in $L^2$ to the vector step function by testing against continuous functions and then density. Compactness gives strong convergence of both Laplace images. The exponential vectors converge as well. This is a limit of separately normalized classes. The normalization factors for rapidly varying tests need not stay bounded.

For any fixed finite collection of disjoint intervals, a vector orthogonal to all these exponentials gives an entire function of the complex coefficients of the two images of each indicator, zero on a real open product of disks. Repeated one-variable uniqueness makes it zero for all complex coefficients. Refining partitions and using density of the Laplace images gives all exponential vectors. Their span is dense by the tensor power series. This proves the assertion.

## 4. Separated insertions lose a whole component

Every joint cumulant of order at least three on pairwise disjoint supports vanishes. A single pair of endpoints cannot touch all of them. The cumulant formula is the integral against the intensity of the product of all the marked differences. Absolute convergence follows by Cauchy–Schwarz on two factors and boundedness of the others. All distinct-time moments therefore agree with the Gaussian Wick rule. As distributions the differences can live on partial diagonals, where some arguments coincide. They do survive for several powers of one smeared reading.

There is a useful exact vector version. Take the mixed derivative once in each coefficient of $E_{\sum t_j h_j}$ for mutually disjoint positive-time test supports. For these tests the two component functions add pointwise across $j$. Only their first derivatives in each parameter enter the mixed derivative of the exponential vector in (2). The sine derivative is $h_j$ and the cosine derivative vanishes. This gives symmetric products solely in the first copy of $\mathcal H$. Normalization removes internal pair contractions, with all remaining distinct-support cumulants already zero above order two. Derivatives are legitimate in ordinary $L^2$ by finite moments. For any fixed open positive-time interval the Laplace images of its tests are dense by analyticity as in [42M](reflection-proof.md). Choose one disjoint interval per factor. The separated products therefore generate exactly the Fock space on the first copy, tensored with vacuum on the second.

Consequently identifying all the positive-time random variables, including their local contact prescriptions, with the algebra generated by the separated reconstructed field would be an extra step. The random law is a counterexample to **stochastic uniqueness**. It gives no modified separated Wightman correlators of the linear current.

## 5. A stronger local quantum comparator

For the conventional chiral calculation one can work in a unitary nonnegatively integer-graded vertex algebra with one-dimensional degree zero, vacuum, translation, local field products and the usual adjoints. These are substantial additional field assumptions. A single Hermitian weight-one current $J$ has $J_{(n)}J=0$ for $n\ge2$ by degree. Its product $J_{(1)}J$ is scalar vacuum. Skew symmetry gives $2J_{(0)}J$ equal to the derivative of that scalar, zero. Thus [the mode commutator](chords-protocol.md) reduces to
$$
 [J_m,J_n]=m k\,\delta_{m+n,0}\,I ,
$$
where the two-point normalization fixes $k>0$. Nonnegative modes kill vacuum. Commuting annihilation modes to the right gives exactly Gaussian vacuum pairings for this current on its cyclic subspace. The self-adjoint linear smeared current has Gaussian moments, which determine its distribution by the Gaussian moment bound. Other fields in the theory need not be Gaussian. Möbius invariance of a random distribution alone supplies neither this local product law nor the identification of an auxiliary smeared reading with a real-time quantum observable.

## 6. The endpoint count fails as a detector

A sharp indicator $h=1_{(0,T)}$ has infinite $A(h)$ from the logarithmic divergence of $\int_0^\epsilon\int_0^\epsilon (s+t)^{-2}ds\,dt$ at either end. With a small-distance cutoff, the count is an integer difference times $a$ with growing variance. More strongly the two signs give independent Poisson counts with means tending to infinity. For any fixed integer their difference probability is bounded by the maximum point mass of one count, which goes to zero by Stirling's formula. The law is not tight at fixed $a$. Smoothing the test gives finite variance but individual crossing contributions vary continuously. A finite sharp detector step would need additional apparatus physics.
