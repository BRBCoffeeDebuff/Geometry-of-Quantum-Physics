# 43D · A mixed commutator on the vacuum has one possible shape

[Reader](mixedprobe.md) · [Prior results](mixedprobe-protocol.md) · [Test and controls](mixedprobe-check.md)

## 1. Statement

Take finitely many centered Hermitian chiral fields $J_i$ in the setting of [43B](meanpower-proof.md), with mutual disjoint-support locality, unique invariant vacuum $\Omega$ cyclic for the joint polynomial algebra, and all the domain, temperateness and positive translation assumptions there. Impose the bound
$$
 \sum_i\int|\langle J_i(t)\rangle_\psi|^2dt\le a\langle P\rangle_\psi
$$
on all unit superpositions of vacuum words of length at most two, including mixed words, smeared with compact-frequency Schwartz tests. No other energy bounds are assumed. Let $Q=I-|\Omega\rangle\langle\Omega|$. For real compact smooth $f,g$ there exist a positive semidefinite matrix $\Gamma$ with $4\Gamma\le a I$ and nonnegative constants $b_{ij}$ such that
$$
\begin{split}
 \langle[J_i(f),J_j(g)]\rangle_\Omega&=2i\Gamma_{ij}\int f g',\\
 \|Q[J_i(f),J_j(g)]\Omega\|^2&=b_{ij} A(fg),\\
 A(h)&=\int_{\mathbb R} |p|\,|\widehat h(p)|^2\frac{dp}{2\pi}. \tag{1}
\end{split}
$$
Here $b_{ij}=b_{ji}$ and $b_{ii}=0$. Equation (1) concerns the ordinary pointwise **product of the two profiles**, not their separate costs. In particular this is the [same half-plane minimum](../ActionScale/boundary-proof.md), now with a different boundary.

For every unordered pair choose any one profile pair with $fg\ne0$. If each projected norm vanishes exactly then all ordered joint vacuum moments are Gaussian with two-point density $\Gamma_{ij}p/\pi$ on $p>0$. Conversely this joint Wick law suffices. Coordinates with diagonal $\Gamma$ then give independent free currents. Cross covariance still has to be checked. This is a sufficient number of exact tests. We do not assert minimality over general multicomponent instruments.

## 2. What one axis already fixes

Apply [43B §§2–3](meanpower-proof.md) to each real constant linear combination $J_v=\sum v_i J_i$ using the common domain. Restriction to its cyclic sector gives a scalar commutator on the vacuum. The same identity on the **joint** polynomial domain follows by the [local separating argument](shortcomm-proof.md) using joint words in an exterior interval. Thus $[J_v(f),J_v(g)]=2i\gamma(v)\int f g'\,I$ with $0\le4\gamma(v)\le a|v|^2$. The left side is quadratic in $v$. Hence $\gamma(v)=v^t\Gamma v$ for a real symmetric matrix as claimed.

For fixed $i,j$ form the vector distribution
$$
 D(f,g)=\frac{1}{i}[J_i(f),J_j(g)]\Omega-2\Gamma_{ij}\int f g'\,\Omega .
$$
Polarizing in the component label gives $D(f,g)=D(g,f)$, and interchanging the component labels reverses the sign. The norm is uniformly bounded when $f,g$ are replaced simultaneously by $D_r f,D_r g$ at **all** $r>0$. Indeed the word estimate in 43B allows the first and second letters to be different since it uses only the common bound on superpositions. The subtracted scalar is scale invariant.

## 3. The only remaining contact

In midpoint and separation variables $u=(x+y)/2,\ s=x-y$, locality and evenness give
$$
 D(u,s)=\sum_{j\ {\rm even}}K_j(u)\delta^{(j)}(s)
$$
with finitely many terms, by [42Z §2](shortcomm-proof.md). To see the highest coefficient, take the same nonzero real test $h$ in both slots. The coefficient of the $j$th term after shrinking is $r^{-j}K_j(D_r H_j)$ where
$$
 \int H_j=\int h^{(j)}h=(-1)^{j/2}\|h^{(j/2)}\|_2^2\ne0 .
$$
Project to bounded spectral energy $[0,R]$. Translation covariance gives $E_R K_j(D_r H_j)=r\widehat H_j(-rP)v_{j,R}$. For the highest $j\ge2$ multiply by $r^{j-1}$ and take $r\downarrow0$. Boundedness on the left forces $v_{j,R}=0$ for every $R$. Descend to $j=0$. Consequently $D(f,g)=K(fg)$ for a single vector distribution $K$.

The kernel $\langle K(h),K(k)\rangle$ is real on disjoint real tests. Indeed represent $K(h)=D(h,\chi)$ with a real cutoff equal to one on the support of $h$. Choose disjoint neighborhoods for the two cutoffs. The symmetric commutators divided by $i$ and their scalar subtractions commute on the domain across neighborhoods. By the [positive-spectrum argument in 42Z §3](shortcomm-proof.md), the kernel has positive spectral measure consisting of a possible atom at zero plus the restriction of an odd polynomial density to $p>0$. This uses no assumption that $K$ is a field among the measured components.

Now $\|K(D_r h)\|=\|D(D_r h,D_r\chi)\|$ is bounded at every scale. For $h$ of nonzero integral a zero atom would grow as $r^2$ in squared norm at large $r$. A highest density power $p^d$ with $d>1$ would give squared norm of order $r^{1-d}$ at small $r$. Neither is possible. The density is exactly $b_{ij}p/\pi$ with $b_{ij}\ge0$. There is no vacuum component. This proves both identities in (1). The two-point density of the measured fields follows by positive support, centering and unique vacuum from their expectation commutator.

## 4. From a zero to every joint moment

On the line a nonzero compact smooth product has strictly positive $A$. A single exact zero of the projected norm therefore forces $b_{ij}=0$ for that pair. Apply local separation to the remaining scalar commutator identity on the vacuum, as in §2, to obtain it on the joint domain. Once this holds for every pair, [42Z §5](shortcomm-proof.md) works with labels carried along when swapping fields. The Wick remainder is fully symmetric under exchanging whole labeled slots. One-sided translation spectra and the absent centered zero atom then kill the remainder. Conversely, Wick contraction of the squared commutator norm leaves just its squared mean for a Gaussian family. In a basis of orthogonal channels the symmetric Fock space over the direct sum factors as the tensor product of the individual current spaces. Degenerate directions represent zero fields.

For a counterexample to dropping calibration take $J_1=j$ and $J_2=(j+k)/\sqrt2$ for independent equal-strength currents $j,k$, with the common upper bound enlarged to cover their largest covariance eigenvalue. Every projected norm vanishes but the channels are correlated. For the [spin pair](twodrives-proof.md), $b_{xy}=\gamma$ and the mean commutator vanishes identically. Disjoint pulses miss the entire effect.

## 5. Where an echo enters

Assume additionally that $A_1=J_i(f)$ and $A_2=J_j(g)$ admit accessible self-adjoint realizations agreeing on the common domain. Put $X_s=e^{is A_1}$ and $Y_s=e^{is A_2}$. For $W_s=Y_s X_s Y_s^\dagger X_s^\dagger$,
$$
 \lim_{s\to0}\frac{1-|\langle\Omega,W_s\Omega\rangle|^2}{s^4}
 =\|Q[A_1,A_2]\Omega\|^2 . \tag{2}
$$
Expand the rightmost factor on $\Omega$ through order two in norm by the spectral theorem. At each further factor use a second-order expansion on $\Omega$, first order on the single-letter vectors and strong continuity on the two-letter vectors. Unitarity controls previous remainders. The linear terms cancel and the quadratic vector is $[A_1,A_2]\Omega$. Since $1-p_{\rm blank}=\|QW_s\Omega\|^2$, this suffices. No differentiability of a transformed domain is needed. An overall phase is invisible to the test.

The limit requires a family of strengths. For fixed nonzero $s$ the spin example can hide a nonzero coefficient behind a full rotation on the support of the first profile. On the line choose the second profile smooth, equal to $2\pi/s$ on this support. Its conjugation fixes the first field even though $A(fg)>0$. On a circle a constant product also has zero cost. These are distinct failures. The compact-line criterion cannot be applied to a zero mode on a ring. Finite precision constrains a specified alternative. It cannot prove $b_{ij}=0$.
