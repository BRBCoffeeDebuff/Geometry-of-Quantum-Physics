# Two turns and an averaged coincidence identity

[Reader](twoturnmatrix.md) · [Checks](twoturnmatrix-check.md) · [Literature and protocol](twoturnmatrix-protocol.md)

### Definitions and claim

Use [57R](oneturnmatrix-proof.md) with two channels, smooth $U(z)$, $z=e^{i\theta}$, determinant winding **two** and minimum filling cost $F=2$. Write $\langle\ \rangle$ for uniform angular average. Define
$$
 D=(\partial_\theta U)U^\dagger/i,\quad A=\langle D\rangle,\quad
 E=\tfrac12\langle\operatorname{tr}(D^2)\rangle,\quad
 J=\langle(\operatorname{tr}D)^2\rangle,\quad R=J/(2E).
$$
Here $J$ denotes a scalar clock integral within this note only. The two traces and squares occur in different orders. $D$ is Hermitian and $\operatorname{tr}D$ is the instantaneous determinant phase speed. In the equally spaced filled ladder with a half-step edge, $E$ is the mean excess energy in units of $\hbar\Omega$ by the [32O crossing sum](../Receivers/leviton-proof.md) and Parseval. The ratio $R$ requires no energy calibration.

In that ideal sea, exactly two excess particles and no holes occur. Let $p_j$ be the probability of measuring one particle in each channel along Pauli basis $j$. Count all temporal modes. Then
$$
 \boxed{\displaystyle \bar p=(p_x+p_y+p_z)/3=\frac{1+\det(A)R}{3}.}
$$
This equals the mean over a uniformly random constant output basis. If $A=I$, the drive separates into two orthogonal channel directions, one turn on each. A balanced analyzer **relative to those directions** gives $p_{\rm bal}=R/2$. Without knowing that alignment the latter need not describe a specified laboratory splitter.

### 1. All minima

The negative Fourier coefficients vanish since $F-\operatorname{tr}A=2\sum_{n<0}|n|\|U_n\|_F^2=0$. The analytic extension is unitary on the boundary. Its determinant has two interior zeros counting multiplicity. Choose a zero $a$ and a unit left null vector $v$ there. Set
$$
 B_a(z)=\frac{z-a}{1-\bar a z},\qquad L_{a,v}(z)=I+(B_a(z)-1)vv^\dagger .
$$
Left division by $L_{a,v}$ is analytic after removing the zero in the corresponding row. The new boundary is unitary and its determinant has one less zero. Repeat at $b$, leaving a constant unitary because an analytic unitary boundary at degree zero has zero cost. Therefore $U=L_{a,v}L_{b,w}C$ including repeated roots, in agreement with [known factorization](oneturnmatrix-protocol.md). Drop the constant input frame $C$ and take $v=e_1$, $w=c e_1+s e_2$ in suitable phases, $c^2=t$, $s^2=1-t$, $c,s\ge0$.

### 2. The two orbitals

Let $H_+$ be the nonnegative Fourier subspace and $k_a(z)=\sqrt{1-|a|^2}/(1-\bar a z)$ its normalized evaluation kernel. Multiplication by the analytic unitary maps $H_+$ into itself. Hence the original filled negative subspace stays filled, and the extra occupied subspace is $H_+\ominus U H_+$. For a scalar factor $B_a H_+$ is the kernel of evaluation at $a$ by division. Decompose the orthogonal complement successively for the two factors. The orbitals are
$$
 \psi_1=k_a e_1,\qquad \psi_2=k_b(c B_a e_1+s e_2).
$$
They are orthonormal even for equal roots. The state is the normalized exterior product because we supplied a free filled fermion reference. Write
$$
 L=|\langle k_a,k_b\rangle|^2=\frac{(1-|a|^2)(1-|b|^2)}{|1-\bar a b|^2}
 =1-|B_a(b)|^2 .
$$
This number lies in $(0,1]$ with one attained at coincident zeros. In disk geometry it is one minus the square of the pseudohyperbolic distance of the two clock parameters. No travel distance has been inferred.

### 3. What the boundary remembers

The scalar phase speeds are the Poisson kernels $P_a=|k_a|^2$, $P_b=|k_b|^2$. The product rule gives
$$
 D=P_a e_1e_1^\dagger+P_b q q^\dagger,\qquad q=(c B_a,s)^T .
$$
Averaging and using $\langle P_b B_a\rangle=B_a(b)$ gives
$$
 A=\begin{pmatrix}1+t&cs B_a(b)\\cs\overline{B_a(b)}&1-t\end{pmatrix},
 \qquad \det A=(1-t)(1+tL).
$$
In particular $A=I$ forces $t=0$. Knowing the means in every **constant** basis determines $A$ by polarization.

Put $E_0=(\langle P_a^2\rangle+\langle P_b^2\rangle)/2$. Multiplying the Poisson Fourier series yields
$$
 \langle P_a^2\rangle=\frac{1+|a|^2}{1-|a|^2},\qquad
 \langle P_a P_b\rangle=\frac{1-|a b|^2}{|1-\bar a b|^2}=E_0 L .
$$
Since $|e_1^\dagger q|^2=t$, the two speed readings give
$$
 E=E_0(1+tL),\qquad J=2E_0(1+L),\qquad
 \det A\,R=(1-t)(1+L).
$$
The clock parameterization affects the individual speed integrals. Their ratio here is determined by the overlap and channel geometry.

### 4. A quantum measurement to compare with the formula

In a first-quantized description the two particle slots each carry time and channel. Let $\Pi_-$ denote the antisymmetric channel projector alone. The part proportional to $c$ has both channels $e_1$ and is killed. The part proportional to $s$ projects onto the normalized channel singlet times the temporal vector $s(k_a\otimes k_b+k_b\otimes k_a)/2$. Its squared norm is $(1-t)(1+L)/2$.

The split projector in basis $j$ is $(I-\sigma_j\otimes\sigma_j)/2$. Since the channel swap is $(I+\sum_j\sigma_j\otimes\sigma_j)/2$, the three-setting average is $(I+2\Pi_-)/3$. Uniformly distributed axes give the same second moments. Substitution proves the boxed equation. For perpendicular channels the ordinary balanced-splitter exchange formula gives $(1+L)/2=R/2$. Symmetrizing instead gives $(1-L)/2$ for a separate pair of photons with product temporal inputs. Other hidden states can change the exchange inference, as in [25E](../Matter/exchange.md).

### 5. Why the extra measurement matters

Set $t=0$, $a=1/2$, and either $b=1/2$ or $b=-1/2$. Both give $A=I$, $F=2$, $E=5/3$. The overlaps are 1 and $9/25$. The electron split changes from 1 to $17/25$ in a balanced basis, and from 1 to $59/75$ in the three-setting mean. Thus all channel means and that energy are insufficient. Even adding $J$ cannot determine every fixed basis in general. Rotate the second apparatus by a constant output mixer. All these summaries stay fixed, but aligning the analyzer with the two preparation channels gives a certain split instead of $17/25$.

A continuous mixer with no specified occupancy or measurement law predicts the same speed integrals. It assigns no discrete two-body coincidence. The difference between the signs is already conventional exchange physics. No universal amount of action or bosonic rule has been derived from winding.
