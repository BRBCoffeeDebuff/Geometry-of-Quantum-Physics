# One collective coordinate and a sharp contrast bound

[Reader's guide](onenote.md) · [Screen](onenote-protocol.md) · [Checks](onenote-check.md)

## 1. Preparation and observables

Use the controlled displacements of [47F](softnoise-proof.md) on $N\ge 2$ equal-frequency modes with $[Q_j,P_k]=i\delta_{jk}$. A vacuum quadrature has variance $1/2$. Quote **twice** the variance below. The initial state is centered and jointly Gaussian. Each marginal is exactly thermal with both relative variances $x=\coth[b\omega/(2 k_{\rm B}\Theta)]>1$. Local phases are chosen so the displacement differences are real, $\alpha_j=\sqrt{rx}$. Local midpoint-normalized readings of $Q_j$ have unit variance and means $\pm\sqrt r$. Individual error is $\Phi(-\sqrt r)$, and local root fidelity $e^{-r/2}$.

Rotate both sets of axes by the same orthogonal matrix so the first mode is the normalized sum, denoted by $+$. Let $q,p$ be its relative position and momentum variances. Then
$$
 D=-2\log V=N r x p,
$$
because the path interference is the absolute expectation of $\exp(-i\sqrt{2Nrx}\,P_+)$. The trace of each variance block remains $Nx$. Off-diagonal covariances are unrestricted. This last formula for $D$ needs a Gaussian characteristic function.

## 2. The sharp bound

Each conjugate pair has product of relative variances at least one. Sum reciprocals of the momentum variances, using convexity on the remaining $N-1$ coordinates. Therefore
$$
 \frac1p+\frac{(N-1)^2}{Nx-p}\le Nx.
$$
Conversely, if this holds, set $q=1/p$ and choose the other $N-1$ independent collective modes with relative variances
$$
 u=(Nx-q)/(N-1),\qquad v=(Nx-p)/(N-1).
$$
They exist since $uv\ge1$. Take zero mixed position-momentum covariances. Rotating back gives exactly $xI_2$ in each local block. Thus the bound holds without assuming permutation symmetry and is sharp with it. At the lower endpoint the state is a familiar pure symmetric Gaussian state, see [prior work](onenote-protocol.md).

Write $c=Nxp=D/r$, $B=N^2(x^2-1)+2N$. The inequality becomes $c+N^2x^2/c\le B$. Hence
$$
 \boxed{D_{\min}=r\,c_N(x),\qquad
 c_N(x)=\frac{2N^2x^2}{B+\sqrt{B^2-4N^2x^2}}.}
$$
For $x=1$ the two roots coincide at $N$ and vacuum marginals require the product vacuum. For fixed $x>1$, $c_N\to x^2/(x^2-1)>1$. At $x=2,r=1$ the best contrast tends to $e^{-2/3}$. Choosing $c=4$ instead is feasible for every $N\ge2$ by substitution. It gives $p=2/N$, $q=N/2$ and $V=e^{-2}$. An independent local beam splitter admixture of fraction $\lambda$ from identical thermal baths **before** marking preserves every marginal but changes $D$ to $(1-\lambda)D+\lambda Nrx^2$. A fixed positive $\lambda$ destroys fixed visibility at large $N$. Loss after the interaction on the unobserved field cannot undo the source's reduced dephasing.

## 3. What joint evidence survives?

In this realization, only the uniform coordinate carries a mean change. Its normalized squared score is $Nrx/q=cr$. The other collective coordinates are independent of it and of the sign. The optimal rule on all position readings is to threshold their sum. Its error is $\Phi(-\sqrt{cr})$. Correlation of two different readings conditional on the sign is $(N/c-1)/(N-1)$, tending to $1/c$. In fact for any such Gaussian preparation with position covariance block $X$ in relative units, $e$ the unit diagonal direction, the optimal position score obeys
$$
 Nrx\, e^T X^{-1} e\ \le\ Nrx\, p =D.
$$
Apply the uncertainty relation to $a^T Q$ and $P_+$ for every real $a$, and maximize the squared commutator divided by $a^T X a$. In particular **any** unbiased linear estimate by averaging has irreducible noise when $D$ stays bounded.

For arbitrary joint quantum measurements the actual purification before tracing inaccessible systems gives overlap $V$. By pure-state discrimination even the best receiver has error at least $(1-\sqrt{1-e^{-D}})/2$. The construction attains this quantum bound as the displaced collective mode is pure and the others carry no information. This compares alternate experimental readouts. No classical path assignment on an interference run is required. At $D=4$ quantum error is about .00460 and position error .02275. No cloning of an unknown input wave is involved.

## 4. Cost for large arrays

For fixed $x>1$ and fixed $c=D_*/r\ge x^2/(x^2-1)$, the least reversible preparation work **per receiver**, in thermal units in the large array limit with $D\le D_*$, is
$$
 S(x)-S\big(x\sqrt{1-1/c}\big).
$$
Here $S$ is the oscillator entropy of 47F. Indeed $p\le c/(Nx)$ forces $q\ge Nx/c$. The first mode contributes at most $S(\sqrt{qp})\le S(\sqrt c)$ by the one-mode Gaussian entropy formula and $q\le Nx$. Each other mode contributes at most $S(\sqrt{q_i p_i})$. Their average is bounded by $S(\sqrt{\bar q\,\bar p})$ by concavity and monotonicity, with $\bar q\le Nx(1-1/c)/(N-1)$ and $\bar p\le Nx/(N-1)$. Subadditivity and fixed total energy give the claimed lower bound in the limit. The construction with $p=c/(Nx)$, $q=1/p$ is feasible for all sufficiently large $N$ and realizes the limiting entropy density.

Use reversible thermal preparation in collective coordinates followed by isolated squeezing and passive mixing. A squeezed thermal mode starts at relative isotropic variance $\sqrt{uv}$ and changes energy under the squeezing while keeping entropy. Include this work. In total the seed has unchanged energy and costs its entropy deficit in the ideal free energy accounting. Exact pure modes require a limiting preparation. For a strict visibility margin choose a slightly smaller $c$ in the interior and add sufficiently small thermal admixture to the collective pure mode while compensating the others. At the asymptotic threshold one can use finite-array slack. These limits impose no finite-time or bounded-control guarantee. Add signal work $rx A(x)/2$ per receiver. For $x=2,r=1,c=4$ the two terms tend to .160826 and .549306. No later extraction or apparatus overhead is included.
