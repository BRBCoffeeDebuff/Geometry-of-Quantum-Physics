# 34R · Exchange on a saturated source subspace

[Physical picture](exchange.md) · [Protocol and antecedents](exchange-protocol.md) · [Numerical checks](exchange.py)

## 1. Setup

Take the assumptions of [34J](budget-proof.md) with $K=\mathbb C^m$, $A=I$, frequency and action units set to one, and saturation for every drive in an open ball about zero. Denote the positive source generator by $H$, its unique vacuum by $\Omega$, and the lowering maps by $W_j$. They remove one unit of energy and satisfy

$$
\sum_j\|W_j v\|^2\le\langle v,Hv\rangle .
$$

Let $\mathcal S$ be the closed span of the saturating vectors and $P$ its projection. By [34J §3](budget-proof.md#3-how-much-oscillator-physics-did-we-put-in), on this span the clock is the boson number operator, and $W_j$ act there as ordinary annihilators $a_j$. Here is the domain justification. Expand the vacuum-normalized coherent vector in its power series in the drive. Convergence holds also in the graph norm of $\sqrt H$, since the homogeneous term of degree $n$ has energy $n$. The bound permits coefficient comparison in $W_j\psi_x=x_j\psi_x$. This identifies $W_j$ on every finite sector, hence on the form domain in that span. In particular $W_j\mathcal S_n\subset\mathcal S_{n-1}$. **This inclusion need not hold in reverse for the adjoints.**

Supply a separate ordinary boson memory with annihilators $b_j$, number $N_b$ and vacuum $0_b$. With real couplings $g_j$ use the resonant interaction

$$
V_g=\sum_j g_j(b_j^\dagger W_j+W_j^\dagger b_j),\qquad H_0=H+N_b .
$$

Operators on distinct systems commute. Phase conventions of fixed links can be absorbed into the memory modes. The exchange preserves $H_0$ by covariance. On a fixed integer total $n$ all factors between neighboring subspaces are bounded, including the adjoints by the same bound at the next level. Thus the Hermitian block evolution is well defined even with additional multiplicities. The direct sum gives the unitary on all populated totals. Use the interaction picture and an overall switching envelope, so the pulse areas are the couplings integrated over physical time. Peak couplings can be made small by increasing duration. Indeed $|\langle V_g\rangle|\le\max|g_j|\langle H_0\rangle$ by Cauchy–Schwarz. At resonance the switched interaction commutes with the free generator throughout. The net work on the two systems between disconnected endpoints is zero. For a common envelope even the interaction generator's mean stays at its initial zero on an empty memory. Control hardware and reset are extra resources.

## 2. Equal couplings protect the whole transfer

For any finite vector $v$ in $\mathcal S$, the budget is saturated. The positive difference form has zero cross terms with $v$. Hence on that domain

$$
\sum_j W_j^\dagger W_j v=Hv,\qquad
\sum_j (I-P)W_j^\dagger a_jv=0. \tag{1}
$$

The ordinary equal-angle evolution on a normalized occupied direction $x$ starting in the source is

$$
\frac{(\cos\theta\,a^\dagger(x)-i\sin\theta\,b^\dagger(x))^n}{\sqrt{n!}}\,|\Omega,0_b\rangle ,
\qquad a^\dagger(x)=\sum_j x_j a_j^\dagger .
$$

Check that it solves the full evolution. On each term the lowering part acts inside $\mathcal S$. The only possible escape is through the reverse term on $k\ge1$ memory excitations and $r=n-k$ source excitations. Its source factor outside $\mathcal S$ is proportional to $\sum_j x_j(I-P)W_j^\dagger|r,x\rangle$. Apply (1) to $|r+1,x\rangle$, using $a_j|r+1,x\rangle=\sqrt{r+1}\,x_j |r,x\rangle$. The escape vanishes identically. The remaining projection of the generator is precisely the usual exchange. Uniqueness in the total block completes the check.

Pure powers span each symmetric tensor power by polarization. Thus the formula extends by linearity and continuity to every prepared superposition with empty memory, including states made from several different directions. At $\theta=\pi/2$ the source is vacuum and the memory holds the state up to the phase $(-i)^n$ per number sector. This is a coherent swap on the stated input subspace, with no assertion about arbitrary initial joint states. Already one excitation gives ordinary transfer with **arbitrary** links, since (1) on $\mathcal S_1$ implies $W_j^\dagger\Omega=a_j^\dagger\Omega$ for every $j$.

## 3. A single extra level suffices

For $m=2$ add one normalized vector $A_*$ of energy two orthogonal to the ordinary two-mode space. Keep every ordinary lowering action and set, for $0\le\lambda\le1$,

$$
W_1 A_*=\lambda|0,1\rangle,\qquad W_2 A_*=-\lambda|1,0\rangle .
$$

The stacked output is orthogonal to every ordinary stacked output. Only $|1,1\rangle$ could overlap, and its two terms cancel. Thus the budget slack is exactly $2(1-\lambda^2)|A_*\rangle\langle A_*|$. Even equality as an operator on the **whole source** is allowed at $\lambda=1$. The unique vacuum and lowering rule survive. All ordinary coherent vectors still reach the minimum $-\|x\|^2$ by completing the same square. Uniqueness follows from [34J](budget-proof.md). The extended lowering maps no longer commute on the full space, with $[W_1,W_2]A_*=-2\lambda\Omega$. There is a physical difference in the source dynamics, invisible in the static family.

Write $a,b$ for the integrated angles. Order the even memory states as initial $|1,1\rangle$, extra $A_*$ (both with empty memory), and completed transfer with source vacuum. The two odd states have just mode 1 or just mode 2 transferred. This is an invariant five-dimensional space. The integrated interaction is block off-diagonal with matrix from even to odd

$$
L=\begin{pmatrix}
a&\lambda a&b\\
b&-\lambda b&a
\end{pmatrix}.
$$

For the ordinary law $\lambda=0$, the transfer probabilities in the two modes are independently $\sin^2a,\sin^2b$. For $\lambda=1$ put $r=a^2+b^2$ and $v=(a,b)^T$. Then $LL^T=rI+vv^T$ and $L$ sends the initial unit vector to $v$. Consequently the odd component is $-i\sin(\sqrt{2r})v/\sqrt{2r}$, and the even component is the initial vector plus $(\cos(\sqrt{2r})-1)L^Tv/(2r)$. The observable law at $r>0$ is

$$
p_2=\frac{4a^2b^2}{r^2}\sin^4\sqrt{r/2},\qquad
p_1=\tfrac12\sin^2\sqrt{2r},\qquad p_0=1-p_1-p_2 .
$$

Use the continuous limit at zero. Equal links give the binomial probabilities. Closing either link forbids double transfer. At $(a,b)=(\pi/2,3\pi/2)$ this gives $p_2=.00620776$ and $\mathbb E N_b=.24055909$ instead of 1 and 2 respectively. A one-mode source has no such freedom on the prepared span since (1) and surjectivity of each finite-sector annihilation map then force the entire reverse link. Two modes, two excitations and one additional vector suffice here.

## 4. Precisely what would fix the reverse term?

Write $D_j=(I-P)W_j^\dagger P$ on finite levels. Requiring $D_j=0$ suffices for the ordinary result at every angle. It is also necessary if **every** finite prepared input, link choice and sufficiently short pulse gives the ordinary probability of finding the memory empty.

To see this, scale the angles as $t g_j$ and start with $u=\psi\otimes 0_b$ at fixed total. With $P_0$ the empty-memory projection, odd powers of $V_g$ have zero $P_0$ component on $u$. Thus

$$
\|P_0e^{-itV_g}u\|^2=1-t^2\|V_gu\|^2+
t^4\left(\frac14\|P_0V_g^2u\|^2+\frac1{12}\|V_g^2u\|^2\right)+O(t^6).
$$

The first step and the two-excitation output of the second step stay ordinary. The empty-memory component of the second step acquires exactly the extra orthogonal vector $\sum g_j^2 D_j a_j\psi$. Both squared norms at fourth order therefore increase by its squared length. The coefficient of the excess empty probability is

$$
\boxed{\ \tfrac13\left\|\sum_j g_j^2 D_j a_j\psi\right\|^2\ } .
$$

Choosing only link $j$ and varying the initial finite sector gives $D_j=0$, since $a_j$ maps each entire next sector onto the preceding one. Conversely those inclusions leave the prepared space invariant under both directions of the exchange. This criterion concerns all input states in the prepared span, including arbitrary superpositions. It is not established by agreement on finitely many trials. For the two-mode counterexample and initial $|1,1\rangle$ the excess coefficient is $\lambda^2(g_1^2-g_2^2)^2/3$ [as tested here](exchange-weak.csv). Interactions that never return an excitation to the source miss precisely this term.

A sufficient additional algebraic premise is $[W_i,W_j]=0$ on all finite source energy sectors. For completeness, repeated creation on the vacuum then stays in the prepared subspace. Induct on degree. For any multi-index of degree $n>0$, commutation of the adjoints on successive finite levels makes every ordering of the same creations on $\Omega$ identical. By induction the last $n-1$ factors give the ordinary unnormalized monomial $v_{\alpha-e_j}$. Equation (1) applied to $v_\alpha$ gives $\sum_j\alpha_j W_j^\dagger v_{\alpha-e_j}=n v_\alpha$. All the participating terms before multiplication by $\alpha_j$ coincide, proving each is $v_\alpha$. This closes the induction. Global commuting lowering operators are stronger than needed. Merely commuting on $\mathcal S$ is automatic and leaves the example untouched.

## 5. Checks, controls and errors

* [Static tests](exchange-static.csv) assemble both lowering matrices, the diagonal free clock and driven ground states at increasing total source cutoff, including a complex drive and a deliberately excessive $\lambda=1.1$. The last violates the bound by .42 even though the selected force checks converge. At cutoff 20 the retained models' energy minima agree within $10^{-9}$. Exact saturation on the infinite family comes from the proof.
* [Exchange table](exchange-data.csv) and [time scan](exchange-curve.csv) exponentiate the five-state matrix. [Independent integration](exchange-solver.csv) uses the full truncated product of seven source and six memory states, with both annihilation matrices assembled before restricting the initial condition. Conservation makes the total-two truncation exact. DOP853 at final relative tolerance $10^{-13}$ agrees to better than $10^{-9}$. A 1% short pulse gives double transfer .997535 versus .004239. Intermediate couplings, missing link and timing checks are diagnostic.
* For a saturated coherent label $(1,1)$ the model conserves each species total separately when the extra level counts as one of each. This is an extra property of this example. On sector $(i,j)$ expand on memory occupations $0\le k\le i,0\le l\le j$ plus the extra vector with memory $(i-1,j-1)$ if $i,j\ge1$. Source vacuum, memory number and hidden population all commute with the species totals. Weight the answers by $e^{-2}/(i!j!)$ without deleting initially empty launches. The $(1,1)$ sector alone implies failure to empty with probability at least $e^{-2}(1-p_2)=.134495$. [Summing through 17](exchange-coherent.csv) gives source vacuum .64951560 and memory mean 1.28069395. The omitted probability is below $6.2\times10^{-12}$ and omitted mean below $1.13\times10^{-10}$ by the Poisson tail identity. Ordinary full transfer gives vacuum 1, mean 2 and probability $e^{-2}$ of empty memory. The extra level gives empty memory .27726534.
* **Failed numerical variant.** Default Hermitian diagonalization in the $(4,6)$ sector for equal links at $\lambda=1$ produced a propagated norm squared of 1.000000008916 and eigenvector orthogonality residual .00172 in Frobenius norm. The norm assertion stopped the run. The retained solver uses the divide-and-conquer driver and independently checks every propagated vector against a matrix exponential within $10^{-9}$. No renormalization or removal of the failing sector.
* [Test design](exchange-test.csv) uses $n=\lceil\log(100)/(2m^2)\rceil$ with $m=(1-p_2)/2-.01$. The Hoeffding risk per law is below .009 for the single primary discrimination. All other settings, including the coherent variant, are controls. The precision budget for verifying the apparatus may dominate this sample size. The setup presupposes a prepared quantum number state and a joint endpoint measurement. It gives no rule selecting which of the stored energies becomes an irreversible report.

[Methods and versions](README.md#replay) · [Plot code](exchange_plot.py) · [Reader guide](exchange.md)
