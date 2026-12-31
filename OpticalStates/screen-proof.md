# 36L · A passive-circuit criterion on ordinary probability measures

[Start with the failed cloud](screen.md) · [Priority screen](screen-protocol.md) · [Numerical challenges](screen-check.md)

## Statement

Use $D<\infty$ complex coordinates in calibrated units and $d\lambda_D(z)=d^{2D}z/\pi^D$. The object under test is a Borel probability measure $\mu$ of reference readings. The following are apparatus assumptions.

1. Independent preparations give product measures. A passive network of any finite size with unitary matrix $U$ pushes the measure forward by $x\mapsto Ux$. The independent reference inputs available include waves of density $e^{-|z-w|^2}$ with respect to $\lambda_1$, including vacuum $w=0$. For $D>1$ allow independent copies of one extra source of density $|z|^2e^{-|z|^2}$. No claim of minimality for this extra resource.
2. After each such circuit, choose any subset $S$ of output coordinates. Require a first mark in those coordinates and a blank in every remaining one. At adjustable complex displacements $z$ the joint response obeys the same local rule in each port. With $L_j=1+\partial_{z_j}\partial_{\bar z_j}=1+\Delta_j/4$ and smooth output density $Q$, it is
   $$p_S(z)=\left(\prod_{j\in S} L_j\right) Q(z). \tag{1}$$
   Only **nonnegativity** of the right side is used to reconstruct the state. For arbitrary measures require for all smooth nonnegative compactly supported weights $g$
   $$\int \left(\prod_{j\in S}L_j\right)g(z)\,d\mu_{\rm out}(z)\ \ge 0. \tag{2}$$
   An operational equality to $\int p_S g\,d\lambda$ supplies this inequality by integration by parts. In particular a bounded physical blank response implies absolute continuity already. The sign condition (2) by itself can be tested on a measure without assuming a density. All coordinates of the displaced measurement are controlled. The complement of the specified events need not be resolved into counts.

**Conclusion.** These inequalities for every allowed circuit hold if and only if there is a unique positive trace-one operator $\rho$ on the occupation space $\ell^2(\mathbb N_0^D)$ with
$$
d\mu(z)=Q_\rho(z)\,d\lambda_D(z),\qquad
Q_\rho(z)=e^{-|z|^2}\sum_{\alpha,\beta}\rho_{\alpha\beta}
\frac{\bar z^\alpha z^\beta}{\sqrt{\alpha!\beta!}}. \tag{3}
$$
Here $|z|^2=\sum_j |z_j|^2$ and multi-index factorials are products. Where the response equality is imposed it agrees with the conventional displaced zero/one projections almost everywhere, everywhere for continuous responses. Additional outcomes visible only to an uncalibrated instrument are unconstrained. No common Gram space of arbitrary labels or physical probability interpretation of parity is used. Neither the origin of (1) nor the size of one mark is proved here.

## Forward calculation

For standard coherent readout $\pi^{-D}\langle z|\rho|z\rangle$ is the density in ordinary Lebesgue units. Coherent states transform by the same $U$ under passive optics. At zero, applying $L_j$ removes the quadratic part of the Gaussian in mode $j$ and extracts the coefficient of $\bar z_j z_j$ in the series after removing the Gaussian. Thus the joint pattern is precisely the corresponding number diagonal, nonnegative. At an offset, replace the state by its displaced version, which translates the coherent reading density. This proves necessity. It also illustrates how much physical structure enters (1). A wave with offset power $t$ gives blank probability $e^{-t}$ and first-mark probability $te^{-t}$, but those two wave examples alone do not prove (1) for every preparation.

[Van Herstraeten and Chabaud, Eq. 7, Theorem 3 and App. E](https://arxiv.org/pdf/2609.29388#page=3) give the prior one-mode derivative reconstruction and differential-minor criterion with a jointly entire kernel. We use a family of optical quadratic tests instead of the determinant criterion. We give the regularization step explicitly.

## First suppose the kernel is entire

For now let $Q=e^{-|z|^2}F(\bar z,z)$ where $F$ is entire in the $2D$ independent complex variables. Define the Hermitian coefficient array $H$ by the expansion in (3). No sign, trace or operator bound has been assumed on this array. After any circuit the Gaussian factor stays the same, the kernels multiply and the input variables are replaced by $U^\dagger z$. At zero (1) is just the coefficient of the indicated product of $\bar z_j z_j$ in that new kernel. A strictly negative value would persist in a neighborhood and contradict (2).

We show that every finite column $\psi$ can be tested up to a strictly positive factor. Write the polynomial $P(x)=\sum_\alpha\bar\psi_\alpha x^\alpha/\sqrt{\alpha!}$ of degree $d$. For a constant use an all-blank test. Homogenize with $w$ to degree $d$.

* In **one mode** the homogeneous binary polynomial is a product of $d$ complex linear forms in $(x,w)$. Constants in $P$ are provided by a coherent auxiliary of amplitude one. No other source is needed except vacuum.
* For **several modes** use the polynomial identity of [Aralov et al., Theorem 1 and Lemma 1](rays-protocol.md). Write the homogenized form as a finite sum $\sum_{j=1}^r\ell_j(x,w)^d$. Powers span because any functional vanishing on all powers has zero coefficients as a polynomial in the entries of the linear form. The desired sum is
  $$[y^q]\prod_{j=1}^r(y^d+\ell_j^d),\qquad q=d(r-1).$$
  Each factor splits into linear forms. Replace $y$ by $(y_1+\cdots+y_q)/\sqrt q$ when $q>0$, and take the coefficient of $y_1\cdots y_q$. The result is $q!q^{-q/2}$ times the desired polynomial. This uses $q$ independent first-mark sources. For $q=0$ use the product for $r=1$ at $y=0$ with factor one.

Take the $L$ linear factors as rows of a matrix. Multiply all rows by $c>0$ small enough that the resulting block is a contraction. Stack a square root of its column deficit underneath and extend the isometric columns to a finite unitary $U$ as in [36A](rays-proof.md#step-2--an-optical-test-for-a-polynomial). Supply blank inputs on the new columns. Require first marks on the $L$ rows and blanks on all extra outputs.

For clarity, in the formal kernel the coherent reference contributes $e^{-1} e^{w+\bar w}$ and each extra source contributes $\bar y_j y_j$. On the barred output variables each input power is replaced by the corresponding column of $U$. The coefficient of one power in every designated row, from an input monomial $\bar x^\alpha/\sqrt{\alpha!}$, is
$$
\sqrt{\alpha!}\,[x^\alpha y_1\cdots y_q]\prod_{i=1}^L (U(x,1,y,0))_i .
$$
This follows by grouping assignments of the $L$ rows to input columns. The $\alpha!$ ways to order identical signal powers leave $\sqrt{\alpha!}$ after normalization. The coherent exponential cancels the ordering factorial of the reference powers. The unbarred half supplies the conjugate. Only finitely many coefficients can enter at this degree. Therefore the response at zero is exactly
$$
e^{-1} c^{2L} (q!)^2 q^{-q}\ \psi^\dagger H\psi , \tag{4}
$$
using the factor one at $q=0$, including direct one-mode factorization. It follows that every finite principal block is positive semidefinite. This uses a supply of circuits with no common size bound. It does not require any individual infinite experiment.

Average the entire series over the independent phases at fixed radii. Uniform convergence on compact sets leaves only $H_{\alpha\alpha}\ge0$. Radial integration and monotone convergence now give $\sum_\alpha H_{\alpha\alpha}=\int Q\,d\lambda_D=1$. The positive finite blocks define a bounded positive form of norm at most one on finite columns, since their traces are bounded by one. Completion gives a positive trace-class operator of trace one. The series determines it uniquely.

## Remove the analytic hypothesis

For $\epsilon>0$ convolve the unknown input measure with a circular complex Gaussian of variance $\epsilon$ in each mode. This operation is an average of translations. At the output of each fixed circuit, translating that input translates the joint reading by $U$ applied to the input shift padded with zeros. Every operator in (2) commutes with translations. Nonnegative averages preserve the inequalities. This is why a test only at one offset would leave a gap. No randomization of the other reference sources is required.

The resulting $Q_\epsilon(z)$ has a joint entire continuation by replacing each real coordinate in its Gaussian integral with an independent complex variable. On a compact set of complex arguments the modulus is bounded uniformly in the real variable being integrated by a constant times $e^{|\operatorname{Im} z_{\rm real}|^2/\epsilon}$, using the $2D$ real coordinate complexification. Linear change of variables gives independent $z,\bar z$ arguments. Multiplication by the inverse standard Gaussian preserves entire regularity. All output functions are now smooth, so the preceding proof gives a state $\rho_\epsilon$.

**Mass cannot escape to infinite occupation.** As $\epsilon\downarrow0$ the reading laws converge weakly to $\mu$ and are tight. For the ball of radius $R$ in reading space the probability is
$$
\sum_\alpha (\rho_\epsilon)_{\alpha\alpha}\Pr\{\mathrm{Gamma}(D+|\alpha|,1)\le R^2\}.
$$
This is direct angular integration of (3). At fixed $R$ the factor tends to zero with total occupation. Choose a common ball containing at least $1-\delta$ probability for all sufficiently small widths, then choose $K$ such that the factor is at most $1/2$ above $K$. At most $2\delta$ of the diagonal mass lies there. Projection $P_K$ onto the remaining finite block thus changes the operator by at most $2\sqrt{2\delta}$ in trace norm, by factoring the two discarded terms through $\sqrt{\rho_\epsilon}$ and using Hilbert–Schmidt Cauchy–Schwarz. Finite-dimensional compactness followed by diagonal extraction yields a trace-norm convergent subsequence with positive trace-one limit. The coherent densities converge against every compactly supported test function by the unit norm of each coherent ket. Their limit must be $\mu$. Uniqueness of the entire expansion removes any subsequence dependence.

This proves (3). Conversely an unphysical singular measure cannot pass (2) in all these circuits. The argument does not imply stable inversion at a fixed noisy resolution.

## Scope of the result

For the calibrated family, product states and passive unitary evolution now have their usual representations by uniqueness of the reading law. Where an independent count calibration is also supplied, comparing two states by difference parity gives $\mathrm{Tr}(\rho\sigma)\ge0$ by the established exchange identity. Certainty of even parity on identical copies then gives rank one. One still cannot assign the same probability to a different unspecified test, nor conclude that every possible matter preparation is determined by this optical screen. The hypothesis on joint responses in (1) is stronger than knowing two single-port calibration curves. [The example](screen-check.md) separates them.
