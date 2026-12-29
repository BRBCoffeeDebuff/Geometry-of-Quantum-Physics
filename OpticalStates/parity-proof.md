# 36K · From two probability histograms to a fully wave-accessible Gram kernel

[Picture](parity.md) · [Precedents](parity-protocol.md) · [Numerical tests and limits](parity-check.md)

## Operational hypotheses

Fix $D$ complex wave modes identified with $\mathbb R^{2D}$ using the [action calibration](clock-proof.md). All coordinates are dimensionless. Every preparation $X$ has a probability distribution $\mu_X$ of continuous reference readings. For ordinary waves $z$ use $\mu_z(dx)=\pi^{-D}e^{-|x-z|^2}dx$. Arbitrary independent inputs $X,Y$ have a separate balanced comparison with a count $N\in\mathbb N_0$ of total marks in the difference outputs. Include every launch. Write $p_n(X,Y)$ for its law and $G_{XY}(r)=\sum_{n\ge0}p_n(X,Y)r^n$.

The one consistency condition is that for independent $x\sim\mu_X$, $y\sim\mu_Y$, $R=|x-y|^2/2$ has density
$$
\sum_n p_n(X,Y)\frac{e^{-R}R^{D+n-1}}{(D+n-1)!}.
$$
Equivalently, for $0<r<1$,
$$
G_{XY}(r)=r^{-D}\mathbb E\,e^{-(1-r)R/r}. \tag{1}
$$
This follows by the Laplace transform of each gamma density and uniqueness. Both sides are real analytic on that open interval, so an exact open subinterval suffices. Counts need no finite mean. The comparison need only satisfy (1) as a statistical law. The two instruments never act on the same specimen in one launch.

**Conclusion.** $K(X,Y)=G_{XY}(-1)$ is a real positive semidefinite kernel with $0\le K(X,X)\le1$. Its vectors are all in the closed real span of the calibrated waves. Each distribution has a continuous density $Q_X$ with $K(X,z)=\pi^D Q_X(z)$, and $K(z,w)=e^{-|z-w|^2}$. If a family of operational comparisons has pass probabilities **equal to** $K$, then it has exactly this shared geometry, including the accessibility condition. If self-passage is certain then its vector has unit norm. The equality with pass rates is an additional physical proposition. In particular positive semidefinite does not mean entrywise nonnegative.

## Why the extrapolation is legal

Define $\phi_X(k)=\int e^{ik\cdot x}\mu_X(dx)$. The Gaussian Fourier integral in (1), with $u=-r/(1-r)$, gives for real $u<0$
$$
F_{XY}(u):=(1-u)^{-D}G_{XY}\!\left(\frac{-u}{1-u}\right)
=\frac1{(2\pi)^D}\int_{\mathbb R^{2D}}
e^{u|k|^2/2}\overline{\phi_X(k)}\phi_Y(k)\,dk . \tag{2}
$$
Indeed the Fourier transform of $e^{-(1-r)|x|^2/(2r)}$ contributes $(2\pi r/(1-r))^D$. The left side is analytic throughout $\operatorname{Re}u<1/2$, as the generating argument has modulus below one there. The right side must be justified anew for positive $u$.

First take $X=Y$. At negative $u$ the $j$th derivative under the integral inserts $(|k|^2/2)^j$. Let $u\uparrow0$. Monotone convergence and analyticity give finite moments equal to the derivatives at zero. Sum the nonnegative Taylor series of the integrand at any $0\le u<1/2$. By monotone convergence and the Taylor series for the left side, (2) holds there too. At the endpoint $u\uparrow1/2$ the count polynomial tends to $\sum_n(-1)^n p_n$ by domination by the probabilities. Thus the diagonal integral is finite even at the endpoint. For $X,Y$ the two diagonal bounds give an integrable majorant by Cauchy–Schwarz. Analytic continuation in the open half-plane followed by dominated convergence proves
$$
K(X,Y)=\frac1{(4\pi)^D}\int e^{|k|^2/4}\overline{\phi_X(k)}\phi_Y(k)\,dk. \tag{3}
$$
This is the inner product of $(4\pi)^{-D/2}e^{|k|^2/8}\phi_X(k)$ and its counterpart for $Y$. Reflection $k\mapsto-k$ conjugates each feature, so the inner product is real, including on real signed combinations. This derives the map without postulating wave functions, a quantum count formula or an invertible deconvolution on arbitrary noisy data.

## Why waves see the whole map

For a wave $\phi_z(k)=e^{ik\cdot z-|k|^2/4}$. Every $\phi_X$ is integrable by Cauchy–Schwarz with the Gaussian weight in (3), so Fourier inversion gives $K(X,z)=\pi^D Q_X(z)$ with continuous density $Q_X$. In particular ordinary waves have the required Gaussian kernel. If a real vector in the feature space is orthogonal to every wave, its product with $e^{-|k|^2/8}$ is integrable with Fourier transform identically zero. The conjugate reflection symmetry makes real orthogonality sufficient. Uniqueness and strict positivity of the Gaussian factor force that vector to vanish. This proves density. The same conclusion holds in any minimal Gram representation by the isometry on finite sums. Product distributions factor their features, and mixing preparation procedures mixes the vectors linearly when it mixes their reading distributions.

Consequently one can use [the Hilbert–Schmidt representation](../OutcomeGeometry/passive-proof.md#a-computational-representation-of-the-kernel). A visible Hermitian table is available. Neither its positivity nor the existence of a physical test for every vector follows from (3). The proof of [36A](rays-proof.md) needs additional circuit and reference hypotheses.

## Prior quantum calculation and the cost of reversing it

In conventional optics on $D$ modes, the coherent reference density is $\pi^{-D}\langle z|\rho|z\rangle$. A passive mixer sends the two independent readings to the corresponding sum and difference coordinates. Integrating the difference reading over all angles removes unequal occupations. On a number pattern of total $n$ each squared coordinate is gamma with shape one plus its occupation, independently, hence the sum has shape $D+n$. This gives (1). Exchange flips the sign of every difference mode. Its expectation in $\rho\otimes\sigma$ is $\mathrm{Tr}(\rho\sigma)$, giving (3)'s left side directly. See [the overlap and loss literature](parity-protocol.md). The shorter quantum proof starts with the state and count model. The converse trades the shared geometry assumption for an entire calibration across devices.

An efficiency $T$ independently thinning each mark sends the average parity to $G(1-2T)$. If only these readings are known exactly on an open interval of $T$, analyticity determines ideal parity by taking a boundary limit. No finite-precision guarantee follows. At fixed $T<1$ the measured average generally differs from ideal parity.

## Two failure cases

**Remove the identification of the match with parity.** Two distinct preparations can give the identical vacuum Gaussian and identical comparison counts against every preparation. An extra tag outside the readers can still separate them perfectly. For example take ordinary wave labels and add two copies of the blank with unobserved binary tags. Compute both histograms ignoring the tags. A separate test reading the tag disagrees with $K=1$ between the two copies. Nothing in (1) restricts such a test.

**Keep the calibration but require only valid histograms.** In one mode use the usual waves, a one-excitation label and an extra label $H$. Use the signed coefficients
$$
(h_0,h_1,h_2,h_3)=(12,-1,10,9)/30
$$
in place of a diagonal number distribution. This is a mathematical construction of tables. It is not a physical density matrix. Its reading density is $\pi^{-1} e^{-t}(12-t+5t^2+1.5t^3)/30$, $t=|z|^2$. It is normalized and positive because $12-t+5t^2$ is strictly positive. Form all balanced count tables by linear extension of the usual number-input rule in each entry. Equation (1) holds by bilinearity. The [explicit table](parity-signed.csv) gives nonnegative, normalized counts for $H,H$ and $H,1$. Against vacuum the difference mode is diagonal with probabilities $(.504166\ldots,.2625,.195833\ldots,.0375)$ from half-thinning. Against any wave the same positive mixture is simply displaced, so all count probabilities remain valid. The other pairs are ordinary quantum pairs.

Yet $K(H,1)=-1/30$. Thus this restricted set of perfectly legal pair histograms does not force all entries to be probabilities. Here $K(H,H)<1$ and closure under larger optical circuits was never assumed. This counterexample leaves open stronger hypotheses involving only sharp preparations or arbitrary joint circuits. It also explains why treating signed averages as probabilities by definition would hide a necessary step.
