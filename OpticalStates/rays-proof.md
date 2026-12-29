# 36A · From circuit positivity to the probability of any sharp optical match

[Physical picture](rays.md) · [Screen and assumptions](rays-protocol.md) · [Worked instrument](rays-check.md)

## Claim and inputs

Work on any fixed finite number $D$ of calibrated complex modes with arbitrarily high occupation allowed. Keep the [35Z hypotheses](../OutcomeGeometry/passive-proof.md#statement) and its consequence that a reference family of actual, independent, accessible sharp preparations and tests agrees with the number directions. We could instead assume that last calibration directly. Passive unitary mixers, vacuum comparisons, independent reference waves, and product preparations and tests are available in all the finite circuits below.

Introduce an extra preparation $A$ with a vector in the same real probability Gram representation. It need not be phase insensitive. Require three properties.

1. All its joint circuit rates with the reference resources are nonnegative. On separate wave probes the response of an independent product input factors. The output events considered here are fully specified products of the calibrated sharp tests, including empty auxiliary outputs.
2. The reference number measurement on $A$ is exhaustive. The sum of its probabilities over all finite occupation lists is one, counting vacuum. A physical apparatus with uncontrolled losses or extra outcomes requires a separate model.
3. For conclusions about **two additional sharp labels**, each has self-match one and is in the closed real linear span of waves. Property 3 is unnecessary for obtaining a density operator for the reference comparisons alone.

Then the wave-visible component of $A$ is a positive trace-one operator. With property 3 it is a rank-one projector. Two such labels have matched probability $|\langle\psi_A,\psi_B\rangle|^2$ including when the complex unit representatives describe entanglement among modes. The proof gives circuit inequalities. It does not assume arbitrary projectors can be directly measured with unit efficiency.

## Step 1 · The table read by the waves

In the [kernel representation](../OutcomeGeometry/passive-proof.md#a-computational-representation-of-the-kernel) let
$$
 \mathcal H=\ell^2(\mathbb N_0^D),\qquad
 u(z)=\sum_\alpha \frac{z^\alpha}{\sqrt{\alpha!}}|\alpha\rangle,\qquad
 F(z)=e^{-\|z\|^2}u(z)u(z)^\dagger .
$$
The multi-index factorial means $\alpha!=\prod_i\alpha_i!$. This is a real Hilbert–Schmidt representation of the Gaussian probability kernel. Wave vectors span the real Hermitian Hilbert–Schmidt space densely, as seen by reading off powers of $z,\bar z$. Thus the part of $A$ accessible to wave probes is a unique Hermitian Hilbert–Schmidt operator $H$. We know neither its sign nor initially its trace. On any product of this input with calibrated auxiliaries the projection onto the enlarged wave span is $H$ tensored with their representatives, by the product response and density. Every product event used here belongs entirely to that span, also after a passive mixer. Hidden components cannot change these rates.

## Step 2 · An optical test for a polynomial

Let $\psi$ be any finite-support unit column in $\mathcal H$. The desired test has polynomial
$$
 P(z)=\langle\psi,u(z)\rangle=\sum_\alpha \bar\psi_\alpha z^\alpha/\sqrt{\alpha!}.
$$
If it is constant, use the ordinary vacuum test. In one variable factor the polynomial into complex linear factors, using one coherent reference of amplitude one to supply constants. With several variables direct factorization fails. For example $1+z_1^2+z_2^2$ has homogenization $w^2+z_1^2+z_2^2$ of matrix rank three. A product of two linear forms has symmetric matrix rank at most two.

**Known construction.** Homogenize to degree $d>0$ with $w$, writing $P_h(z,w)=w^d P(z/w)$. Use [Aralov et al., Theorem 1 and Lemma 1](rays-protocol.md) to write
$$
 P_h=\sum_{j=1}^r \ell_j(z,w)^d
 =[y^q]\prod_{j=1}^r(y^d+\ell_j(z,w)^d),\qquad q=d(r-1).
$$
No optimal rank is needed. Powers span the homogeneous polynomials, since a functional vanishing on every power gives a zero polynomial in the coefficients of the linear form and hence vanishes on every monomial. In the product, precisely one factor must contribute its $\ell_j^d$. Each factor splits into $d$ linear forms $y-\xi\ell_j$ where $\xi^d=-1$. This identity and the possibility of optical synthesis are prior results.

**Use it as a test in the specified geometry.** Write the resulting $L=rd$ row forms in variables $(z,w,y)$ as a matrix $M$. Set $B=cM$ for any $c>0$ with $\|B\|_{\rm op}\le1$. Stack a square root of $I-B^\dagger B$ below it and complete the columns to a unitary. The extra inputs are vacuum. Require output number one on the first $L$ rows and zero on **every** extra row. On the reference input $w$ use the unit-amplitude coherent wave. On $y$ use the sharp reference $q$ already obtained in 35Z. Human control of the mixer, including the chosen phases, is part of the premise.

Use the exponential series for the column $u(z,w,y)$. The first-output amplitude for the specified pattern is the product of the $L$ row forms, with no extra factorials since each required occupation is one or zero. Extract $\sqrt{q!}[y^q]$, put $w=1$, and normalize the coherent reference. On unnormalized signal columns the amplitude is exactly
$$
 e^{-1/2}\sqrt{q!}\,c^L P(z).
$$
Consequently the effective event on the signal is
$$
 M_\psi=\kappa |\psi\rangle\langle\psi|,\qquad
 \kappa=e^{-1}q!c^{2L}>0. \tag{1}
$$
This follows either by matching every coefficient on signal columns or contracting the output column against the fixed ancillary input. Unitarity gives $\kappa\le1$ for normalized $\psi$. For an unnormalized polynomial multiply the scale by its squared coefficient norm $\sum_\alpha\alpha!|[z^\alpha]P|^2$. The arrangement uses only passive matrices, count comparisons, a coherent wave and empty ports. No invocation of arbitrary preparations or nonlinear creation gates is needed after the reference calibration. Reverse operation gives the same direction as a conditional amplitude. Interpreting it as a new freely reusable source requires a physical preparation and conditioning rule.

## Step 3 · A probability table must be positive

The actual joint rate for $A$ and this event is $\kappa\langle\psi,H\psi\rangle$. For every finite direction it is nonnegative. Since $H$ is Hilbert–Schmidt, it is bounded. Density extends the inequality to every vector. Thus $H\ge0$. Exhaustive number probabilities give
$$
 \sum_\alpha H_{\alpha\alpha}=1.
$$
Equivalently $H^{1/2}$ is Hilbert–Schmidt. This proves trace class and trace one without assuming a finite energy or interchanging signed diagonal series.

If the whole label lies in the wave span and has self-match one then $\mathrm{Tr}(H^2)=1$. Nonnegative eigenvalues of sum one and sum of squares one consist of a single 1 and zeros. Hence $H=|\psi_A\rangle\langle\psi_A|$ for a unit column unique up to phase. Taking the real Gram inner product of any two such matrices proves the stated rule. If an orthogonal set of such labels is exhaustive on waves, their unit columns form an orthonormal basis. Indeed the orthogonal complement has zero projection on each wave column by normalization and the columns span $\mathcal H$ densely.

## Exactly which failures are excluded?

* **Only separate probes.** Embed the two-level swap $V$ on $\{|0\rangle,|1\rangle\}^{\otimes2}$ and set $H=V/2$, zero elsewhere. It has trace and Hilbert–Schmidt norm one. On every product column $a\otimes b$ the expectation is half the squared inner product of the truncated columns. These tests are legal, even with arbitrary local phases. Yet the antisymmetric one-unit direction gives $-1/2$. Even a passive balanced mixer with one specified output excludes this particular witness. This is the [known swap example](rays-protocol.md).
* **Hidden information.** The [two records](../OutcomeGeometry/receiver-proof.md#an-extra-direction) give the same reduced $H=(E_1+E_2)/2$ while mutual matching has probability zero. The inaccessible parts change their mutual probabilities. This example concerns adding extra inputs to the calibrated apparatus, with products against accessible tests computed on the reduced operators. It makes no assertion of a full compositional extension on hidden systems.
* **Missing normalization.** For instance a diagonal operator with entries proportional to $1/(n+1)$ can have unit squared norm and nonnegative quadratic forms but infinite diagonal sum. It cannot be an input to an exhaustive number test. For an accessible unit label an upper bound of one on the diagonal sum already suffices.
* **Only a finite survey.** Every individual test has a scale $\kappa$. An absolute tolerance $\delta$ on a predicted joint rate only constrains a negative expectation down to $-\delta/\kappa$. For a Hermitian candidate with norm at most one, a direction approximated in vector norm by $\epsilon$ adds at most $2\epsilon$ for unit vectors. Neither a uniform scale nor a finite net for the full infinite-dimensional sphere is supplied. The theorem requires consistency of all finite setups.

The input Gaussian distance comparison contains substantial structure. The argument recovers probabilities for the supplied labels relative to this geometry. It establishes neither arbitrary dynamics nor the state after a reading. Existence of an actual event, its irreversibility, absolute scale and why the common geometry holds in nature all remain outside the theorem.
