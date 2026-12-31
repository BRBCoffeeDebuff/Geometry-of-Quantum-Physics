# 35Z · Positivity under passive composition fixes the record basis

[Read first](passive.md) · [Literature and design](passive-protocol.md) · [Cost, failures and checks](passive-check.md)

## Statement

Use one calibrated complex mode and any finite set of independent copies at compatible frequency. A wave coordinate satisfies $|z|^2=$ wave action divided by a calibrated action $a$. The assumptions are as follows.

1. Matched probabilities in each finite circuit have the [real Gram geometry](gram-proof.md). In particular every matched label has norm one. Wave comparisons are $\exp(-\|z-w\|^2)$. A passive lossless mixer on amplitudes acts by the specified unitary on waves. Preparations and tests in the following comparisons share the same representation in the corresponding wave coordinates.
2. A finite or countable set of mutually orthogonal sharp symbols $R_j$ has responses on waves summing to one. Each response is invariant under phase change of the wave. Each $R_j$ lies in the **closed real linear span** of waves. This last ideal tomography condition excludes [hidden directions](receiver-proof.md#an-extra-direction). It does not require positive mixtures of waves. At least one available sharp symbol has zero response to vacuum. A deterministic vacuum reading suffices if there is any other symbol.
3. Independent copies can actually be prepared, mixed and tested. On separate waves a product of matched tests has the product response. Similarly for product preparations against waves. All the joint events below have nonnegative probability, including ones involving matched sharp **inputs**, auxiliary vacuum tests, coherent references, and arbitrarily small positive splitter transmissions. Finite depth is enough in each experiment, with no universal bound on numbers of ports. No assumption about retaining a state on a failed trial is needed.

**Conclusion.** Up to one permutation $P(z,R_n)=e^{-t}t^n/n!$ for $t=|z|^2$. The record vectors are the phase-average directions of [35X](labels-proof.md). Independent records and a common wave geometry across rotated bases then give the ordinary passive interference probabilities. No measured number, positive operator for a record, reciprocal thermal comparison, equality of purities, or response linear at vacuum is assumed. The first two premises alone with no circuit extension are a separate question.

## A computational representation of the kernel

Use an auxiliary sequence space and the unit columns
$$
 v(z)_n=e^{-|z|^2/2}\frac{z^n}{\sqrt{n!}},\qquad F(z)=v(z)v(z)^\dagger .
$$
Give Hermitian Hilbert–Schmidt matrices the real inner product $\mathrm{Tr}(AB)$. The exponential series gives the required wave kernel exactly. This is a convenient isometric representation of **probabilities**. No record matrix is presumed positive or trace class. In fact these waves span the real Hilbert–Schmidt space densely. If all diagonal tests $v(z)^\dagger H v(z)$ vanish, multiply by $e^{|z|^2}$ and take the phase Fourier coefficients and then powers of the radius. Every entry vanishes. Cauchy–Schwarz against the exponential series justifies convergence on compact sets. The same argument works for finitely many modes, with one variable per mode.

The phase-invariant responses thus correspond to diagonal matrices
$$
 R_j=\sum_{l\ge0} r_{jl} E_l,\quad E_l=|l\rangle\langle l|,\quad
 \sum_l r_{il}r_{jl}=\delta_{ij},\quad
 P(z,R_j)=e^{-t}\sum_l r_{jl}\frac{t^l}{l!}. \tag{1}
$$
Accessibility eliminates perpendicular components. A tensor of accessible unit representatives has norm one and the measured product overlaps with all waves. Since the product label itself has norm one, the projection exhausts its norm. Thus this tensor formula follows on the specified products, also in rotated coordinates. No assumption that all mathematical tensors are preparable is used.

For computation use unnormalized columns $u(z)=e^{|z|^2/2}v(z)$. The matrix on columns sending $u(z)$ to $u(Uz)$ is unitary, since their inner products $e^{z^\dagger w}$ are preserved and $U^{-1}$ exists. Conjugation by this matrix represents the calibrated mixer on the full wave span by density. Its unnormalized generating function is $\exp(\bar w\cdot Uz)$. This derives the amplitude bookkeeping on the auxiliary space from the wave rule. It does not derive the physical wave rule.

## The short proof with a linear response

Keep power fraction $\tau$ at a splitter fed with an empty auxiliary port. Require the unused output to match vacuum. On a column $u(z)$ this partial matrix element sends it to $u(\sqrt\tau z)$, so on (1) the contracted event has coefficients $\tau^l r_{jl}$. The same filter can be used on an input or on a test by reversing the mixer. All contractions refer to joint rates with the vacuum successes included.

For a symbol dark on vacuum let $k$ be its first nonzero index. It exists by norm one. Then $k\ge1$ and $r_k>0$ by positivity at small $t$. Divide the filtered vector by $r_k\tau^k$ and let $\tau\downarrow0$. Its distance from $E_k$ is at most $\tau/r_k$ in Hilbert–Schmidt norm. It follows that **any fixed finite circuit inequality** may use $E_k$ in place of any finite number of these input and output slots. Indeed for positive transmissions the joint probability is nonnegative, division by the product of positive scalars preserves the sign, and finite tensor products and inner products are norm continuous. This does not make $E_k$ an available source of unit rate.

If $k=1$, use $n$ copies of $E_1$ at the outputs of a balanced splitter with one input $R_j$ and other inputs vacuum. Total degree is preserved. Only the term $E_n$ can reach this pattern. Expanding $(\sum_i U_{i1}z_i)^n$ gives
$$
 0\le \Pr_{\rm scaled}(1,\ldots,1\mid R_j)=\frac{n!}{n^n}\,r_{jn},\qquad n\ge1. \tag{2}
$$
Here the scaled quantity need only be nonnegative. For $n=0$ use the vacuum response. A useful equivalent description is to start with an arbitrary wave and multiply the separate output responses. Matching powers with (1) gives the same coefficient. The factorial factor is the [known bunching probability in reverse](passive-protocol.md).

## A simple zero removes the linear-response hypothesis

Suppose instead $k>1$. Use the extracted $E_k$ twice. With signal $z$ consider the following matrix and joint test

$$
 U=\begin{pmatrix}1/2&1/2&1/\sqrt2\\
 -1/\sqrt2&1/\sqrt2&0\\
 -1/2&-1/2&1/\sqrt2\end{pmatrix},
 \qquad
 (E_k,F(\beta),F(z))\ \longrightarrow\ (E_k,F(\gamma),F(0)).
$$

The rows are orthonormal. Compute the matrix element on the auxiliary columns, with $u(z)$ unnormalized. Introduce input variable $x$ and conjugate output variable $y$ for the first port. The coefficient $k![x^k y^k]$ of
$$
 \exp\!\left(y(x/2+\beta/2+z/\sqrt2)+\bar\gamma(\beta-x)/\sqrt2\right)
$$
times $e^{-(|\beta|^2+|\gamma|^2)/2}$ is
$$
 H(z)=2^{-k}\exp\!\left(-\tfrac12(|\beta|^2+|\gamma|^2)+
 \bar\gamma\beta/\sqrt2\right)
 L_k\!\left(\bar\gamma(\beta/\sqrt2+z)\right). \tag{3}
$$
To check the sign, the term linear in $x$ alone is $-\bar\gamma x/\sqrt2$. Choosing $k-l$ copies of $xy/2$ leaves the product of the two linear terms to power $l$. The sum is $L_k(u)=\sum_{l=0}^k\binom kl(-u)^l/l!$. This is the standard [optical catalysis identity](passive-protocol.md) in a three-port arrangement.

Take a positive simple root $\rho$ of $L_k$, $\gamma=\sqrt\rho$ and $\beta=\sqrt{2\rho}$. Such roots exist by orthogonality for the positive weight $e^{-u}$ on $[0,\infty)$. Then $H(0)=0$ and $H'(0)\ne0$. The event on waves has response $e^{-t}|H(z)|^2$. As a functional on the signal it is a rank-one matrix with diagonal $b_l=l!|[z^l]H(z)|^2$. Average over phase shifts on the signal line. The event becomes exactly $\sum_{l=1}^k b_l E_l$ with $b_1>0$. Even $k+1$ equally spaced phases suffice after the first limit, since $H$ has degree $k$. A phase shift is part of a passive network.

Use a further vacuum filter of fraction $\sigma$, rescale by $b_1\sigma$ and take $\sigma\downarrow0$. This yields $E_1$ in circuit inequalities. Use independent phase averages when several such slots occur. Rigorously, first send $\tau$ to zero for the reference filters at each **fixed** $\sigma>0$, then take the finite averages and the second limit. Every inequality follows from ordinary finite optical circuits. If a limiting value were strictly negative, some finite positive transmissions would give a negative probability. There is no appeal to a conditional probability at a zero-rate setting.

## From signs to unit columns

Equation (2) now gives all $r_{jn}\ge0$. Summing (1) over labels and using nonnegativity gives $\sum_j r_{jn}=1$ for every $n$ by the exponential series. Orthogonal nonnegative rows cannot both occupy the same column. Every column therefore contains a single 1 and every unit row exactly one 1. The numbering follows. In particular the supposed absence of a directly linear label could not hold in the full consistent family.

For independently read modes the product identification is immediate. More generally, a joint sharp test accessible to all multimode waves and invariant under **independent** phase rotations is diagonal in the multi-index. Use the calibrated single-mode resource just constructed on each arm separately. Applying (2) to each input, with vacuum tests for any index zero, forces every diagonal coefficient nonnegative. The column argument applies unchanged to an exhaustive joint family. A single common phase is insufficient to remove coherences within a fixed total degree. The transition between calibrated passive bases is then the [squared permanent formula](labels-proof.md#4-sharp-transitions-amounts-and-recipients), including the single-input squared gains and two-input coalescence.

This proof assumes one available dark matched input and test. It requires more operations than a measurement of one histogram. It establishes consistency of probabilities with the standard calculation. Definite calibrated energies, a fundamental value of $a$, access to all preparations and actual single outcomes remain separate issues.
