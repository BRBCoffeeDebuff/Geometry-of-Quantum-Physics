# 41D · No exact single quantum in a specified density mode

[Reader](resolved.md) · [Scope and literature](resolved-protocol.md) · [Checks](resolved-check.md)

## Claim

Start with finitely many free complex chiral channels, reference $|0\rangle$ filling $j<0$, empty $j\ge0$, and $z=e^{-i\theta}$. Use the output state $|\Psi\rangle$ of a smooth unitary multiplication $U(z)$ on the sea, in particular any smooth $SU(m)$ mixer. Let $b$ be a single normalized density annihilator. In the ring convention
$$
 b=\sum_{a,n\ge1} f_{a,-n}\sum_j c^\dagger_{a,j}c_{a,j+n},
 \qquad \sum_{a,n\ge1} n|f_{a,-n}|^2=1.
$$
Here $a=1,\ldots,m$, and $f_a(z)=\sum_{n\ge1}f_{a,-n}z^{-n}$ are smooth on the circle. The commutator $[b,b^\dagger]=1$ uses the filled reference, as in [32P](../Receivers/ripples-proof.md). All quantities are dimensionless. **The probability of $b^\dagger b=1$ is strictly below one.** Other modes and channel charges can carry unrestricted excitations. There is no energy bound on the mixer and no estimate here of a uniform probability deficit.

The proof also allows constants in the symbols if each $f_a$ is analytic in $1/z$ including at infinity, smooth up to the boundary, and every identically constant channel has value zero. A constant Fourier coefficient acts on the channel charge and commutes with every oscillator. Within each charge sector this just displaces the oscillator. For example, on the open line use [41A's Hardy chart](onepole-proof.md) and a smooth compactifiable pure lowering symbol vanishing at time infinity. It has only nonpositive harmonics after the chart change, and any identically constant channel vanishes. The line has no fictitious energy gap. This statement does not cover arbitrary singular mode profiles.

## 1. Exact counting forces one replacement

Write $b$ as the sea-normal-ordered one-body operator with multiplier $\operatorname{diag}f$. Pull it back through the implementing unitary. The result is
$$
 \gamma I+d\Gamma_P(F),\qquad
 F=U^\dagger\operatorname{diag}(f_a)U,\qquad
 F=\begin{pmatrix}A&D\\ C&B\end{pmatrix}
$$
in occupied, empty order, $P=P_-$. The difference from normal ordering the conjugated multiplier is a scalar by the commutators with creation and annihilation operators. Its value is the output mean of $b$. The off-diagonal blocks are Hilbert–Schmidt by Fourier summability. All sector computations below are legitimate on the vacuum and its one-pair images. For instance the diagonal blocks on a pair act by bounded left and right multiplication and the two-pair creation norm is bounded by a constant times the product of the two crossing norms. Finite level cutoffs thus suffice for these matrix elements.

Suppose $b^\dagger b\Psi=\Psi$. Then $\langle b\rangle=0$, $\|b\Psi\|=1$ and $b^2\Psi=0$ by the oscillator relations. Thus $\gamma=0$, and $b\Psi$ pulled back is the one particle-hole pair with coefficient matrix $C$, of Hilbert–Schmidt norm one. In the two-pair part of $b^2\Psi$ each amplitude equals, up to sign, twice the corresponding two-row two-column minor of $C$ by antisymmetry. They all vanish. Consequently
$$
 C=xy^\dagger,\qquad \|x\|=\|y\|=1.
$$
The one-pair parts of $b^2\Psi$ and $b^\dagger b\Psi$ give, respectively,
$$
 BC-CA=0,\qquad B^\dagger C-CA^\dagger=0.
$$
The minus sign is the missing occupied orbital. Project on $x,y$ and their orthogonal complements. There is a scalar $\alpha$ such that
$$
 Bx=\alpha x,\quad B^\dagger x=\bar\alpha x,\quad
 Ay=\alpha y,\quad A^\dagger y=\bar\alpha y .
$$

## 2. A clock, then a circle

The block $C$ has entries $F_{1+i+j}$ for $i,j\ge0$. Rank one forces $F_n=a^{n-1}F_1$ for $n\ge1$, $|a|<1$, since shifting its block rows preserves its one-dimensional range. In the new coordinate $(z-\bar a)/(1-az)$ the term $zF_1/(1-az)$ becomes affine and the rest stays analytic on the exterior. The unitary coordinate change includes the Hardy half-density, preserving the two frequency spaces. This follows by the basis change in [41A](onepole-proof.md) or by multiplying composition by the normalized analytic square root of its Jacobian. The scalar Dirichlet sums are conformally invariant. Rename the coordinate $z$.

Now $x=u$ at level zero, $y=z^{-1}v$ with $u,v$ unit channel vectors and $F_1=uv^\dagger$, $F_{n>1}=0$. Since $\operatorname{tr}F=\sum f_a$ has no positive powers, $v^\dagger u=0$. With $G=F-\alpha I$ the four block equations give pointwise
$$
 Gv=zu,\qquad G^\dagger u=z^{-1}v,\qquad
 G^\dagger Gv=v,\qquad v^\dagger Fv=\alpha .
$$
The first two follow by applying $F$ to $z^{-1}v$ and $F^\dagger$ to $u$, including their crossing blocks. Thus with $w_a=|(Uv)_a|^2$,
$$
 w_a>0\quad\Rightarrow\quad |f_a-\alpha|=1,
 \qquad \sum_a w_a f_a=\alpha,\qquad \sum_a w_a=1.
$$

We need the first equality on the **whole** circle. Group channels with identical functions into classes, adding their weights. Distinct functions differ on a dense open set by analytic uniqueness. For each class use one representative and form
$$
 L_a=z^{-(s-1)}\prod_{b\ne a}(F-f_b I)v
$$
where $s$ is the number of distinct functions. The components are analytic on the exterior including infinity because $F$ has at most a first-order pole there. On the dense open set of separation this is the projected vector for class $a$ times a nonzero scalar. If the weight ever becomes positive, continuity makes it positive on an arc, so $L_a$ is nonzero somewhere. Its boundary zeros have empty interior by reflection across any zero arc and analytic uniqueness. Thus each contributing class has positive weight on a dense open set. Continuity extends its circle condition everywhere.

## 3. The normalization runs out

For a contributing nonconstant channel $g=f_a-\alpha$, the boundary modulus is one and the powers are nonpositive. Its Dirichlet sum is
$$
 \sum_{n\ge1} n|f_{a,-n}|^2=
 \frac{1}{2\pi i}\int_0^{2\pi}\overline{g(e^{-i\theta})}\,\partial_\theta g(e^{-i\theta})\,d\theta .
$$
This is the integer winding in increasing $\theta$, strictly positive by the left side. With total sum one, at most a single nonconstant channel can contribute, including multiplicities. There must be one, since constant channels vanish and $Fv=\alpha v+zu$ cannot be zero.

It follows that $w_a f_a=\alpha$ for this one channel, with $w_a>0$ on a dense open set. If $\alpha=0$, continuity forces $f_a=0$. Otherwise $f_a/\alpha$ has real boundary values, and its one-sided Fourier series forces it to be constant. Both contradict the required nonconstant channel.

## 4. What breaks the proof

Swap the occupied $j=-1$ and empty $j=0$ orbitals of a single channel. This one-body unitary gives $c^\dagger_0 c_{-1}|0\rangle=b_1^\dagger|0\rangle$ for that channel's first harmonic. Its action distinguishes adjacent energies and fails the time-multiplication hypothesis. Merely assuming a Slater state cannot prove the claim.

A single quantum spread across two observed modes and correlated with two orthogonal unobserved labels can give a mixed state in every resolved mode while its total number is exactly one. The single-mode proof therefore leaves that question open. A uniform pure loss channel with efficiency $0<\eta<1$ cannot restore guaranteed success, since conditional on finite input occupation $n$ it gives a blank with probability $(1-\eta)^n$. Heralding, active feedback, nonlinear transduction and charge counters require their own analysis.
