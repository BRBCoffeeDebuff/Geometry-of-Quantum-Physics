# 38K · Retarded response and the binary instrument

[Reader](meter.md) · [Screen](meter-protocol.md) · [Resources and limiting errors](meter-cost.md) · [Tests](meter-check.md)

## 1. An endpoint model

Use the [26I line](../Fields/receiver-proof.md) with speed and impedance one, time unit $\tau$, action unit $\hbar$, energy unit $\hbar/\tau$. Write $\phi(x,t)=F(t+x)+G(t-x)$ on $x\ge0$. The physical incoming field in [38F units](memory-proof.md) has mean $\langle F'\rangle=D_+q$. The quadrature $X_f=2\int f F'$ for a real raw weight $f$ has label $u_f=D_-f$. In the displaced vacuum,
$$
m_i=2(u_i,q),\qquad R_{ij}=(u_i,u_j),\qquad
[X_i,X_j]=2i A_{ij}I,\qquad A_{ij}=(Ju_i,u_j)=\int f_i f_j'.
$$
Here $R$ is the symmetric covariance and $A$ is skew. The area formula follows from $\int(f_i f_j'-f_j f_i')/2=A_{ij}$ with vanishing endpoint weights. Unlike the area, $R$ uses both slopes in the [harmonic interior](windows-proof.md).

Start with finitely many compact real $H^1$ weights, smooth first, ending at $d_i$. Use independent canonical pairs $[Q_i,P_j]=i\delta_{ij}$ with their free dynamics suspended during coupling. Define $b(t)=\sum_j f_j(t)P_j$. Use the action
$$
\int dt\left(\sum_i P_i\dot Q_i+
\tfrac12\int_0^\infty(\phi_t^2-\phi_x^2)\,dx-b(t)\phi_t(0,t)\right).
$$
Varying the coordinates, momenta and field gives $\dot P_i=0$, $\dot Q_i=f_i\phi_t(0,t)$ and $\phi_x(0,t)=-\dot b$. The minus sign gives $G'=F'+\dot b$. In particular, the endpoint equations integrate to
$$
Q_i^{\rm out}=Q_i+X_i+\sum_j A_{ij}P_j,\qquad
P_i^{\rm out}=P_i,\qquad
G'=F'+\sum_j f'_jP_j. \tag{1}
$$
The response at time $t$ uses only the incident wave and drives through $t$. For sharp switch discontinuities these formulas need not have finite field energy. We use continuous weights with square-integrable derivatives.

An independent check is $[Q_i^{\rm out},Q_j^{\rm out}]=i(2A_{ij}+A_{ji}-A_{ij})=0$. Dropping the response to the other probes would leave $2iA_{ij}$. Also $2\int h G'=X_h+2\sum_j\int h f_j' P_j$ commutes with the final probe coordinates, since $\int h f_i'=-\int f_i h'$. Both checks matter for a legitimate quantum readout.

The corresponding scattering unitary, in the picture of free incoming modes, is
$$
U=\exp(-i\textstyle\sum_i P_i X_i).
$$
Define it fiberwise in the joint momentum representation by field Weyl unitaries. The commutator expansion for $U^\dagger Q_i U$ stops at the second commutator, giving (1). A scalar phase has no effect. This quantizes the completed linear transformation. A formal product of field distributions at a sharp time would not by itself justify time ordering. The following regularization checks it.

## 2. Resolve the contact before taking the limit

Use a nonnegative even profile $e$ of integral one supported in $[-\epsilon,\epsilon]$, and replace $\phi_t(0,t)$ by $\int_0^\infty l(x)\phi_t(x,t)dx$, $l(x)=2e(x)$ on the half-line. Use a smooth profile or a limit in $H^1$. The field momentum is $\Pi=\phi_t-bl$. The Hamiltonian has field term $\tfrac12\int[(\Pi+bl)^2+\phi_x^2]dx$. The $b^2$ term is essential. For each nonzero width this is a driven quadratic model with momenta commuting with the Hamiltonian. The shared probe across the profile is an effective finite-size apparatus. Exact relativistic locality within this region is not assumed.

The boundary now has homogeneous Neumann condition and the doubled line has source $2e(x)\dot b(t)$ in the wave equation. With no incoming response to the drive, the retarded solution for $\phi_t$ adds
$$
\int_{\mathbb R} e(y)\dot b(t-|x-y|)\,dy.
$$
This follows by differentiating the one-dimensional light-cone integral. Outside the interaction zone the extra outgoing derivative is $(e*\dot b)(t-x)$. Averaging the incident and reflected free waves at the probe replaces $f_i$ by $g_i=e*f_i$. Averaging the driven term instead gives matrices
$$
C=e*e,\qquad
B_{ij}=2\int_0^\infty C(s)\,ds\int_{\mathbb R} f_i(t) f_j'(t-s)\,dt,\qquad
A^e_{ij}=\int g_i g_j'.
$$
Thus the actual probe output is $Q+X_g+BP$. The second integral in $B$ depends on $s$. Exchanging indices and integrating by parts changes $s$ to $-s$ with a minus sign. Hence $(B-B^T)/2=A^e$. Set $S=(B+B^T)/2$. The unitary for the final transformation is
$$
U_e=\exp\left[-i\sum P_i X_{g_i}-\tfrac i2 P^T S P\right]. \tag{2}
$$
For a finite width the retarded phase generally survives. The retarded equations fix it through the pointer positions. Equivalently at each momentum the quantized driven wave is displaced, with the residual phase derivative fixed by those same linear equations. Linear evolution requires no operator ordering correction to these Heisenberg coordinates. This argument uses the free scattering representation with vacuum zero subtracted. The contact Hamiltonian itself need not have a finite pointwise limit.

On shrinking the profile, $g_i\to f_i$ in $H^1$ and the positive half of $2C$ is a unit approximate identity. Thus $B\to A$ and $S\to0$. Dominated convergence of the Weyl actions in momentum space gives strong convergence of the terminal unitaries. There is no discarded divergent probe phase in (1). This is a limit of the specified action, with its contact term. Other couplings can give other phases.

**Deadlines.** A probe can be tested once its last coupling ends. In the finite model any subsequent evolution of the field and other probes acts trivially on the finished probe, so its projection can be deferred for computation, with all outcomes retained and no feedforward. Indeed $B_{ij}$ only uses $f'_j$ at times no later than $t$ in the support of $f_i$. The finite profile samples an incoming characteristic labeled at most $\epsilon$ beyond the nominal endpoint time. Advance the envelopes by $\epsilon$ if the latest accessible incoming label must be $d_i$. Allow a further positive guard for finite readout time. Translation is continuous in $H^1$, so vanishing guards preserve the limit. A terminal limit is not a claim that a finite device can project instantaneously or that partial unitaries at a point contact exist during a drive.

## 3. Which bit appears?

Assume the probes start in independent oscillator ground states with $Q,P$ variances $1/2$. Test each for return to that state versus its orthogonal complement. If $A=0$ at the endpoint, all $X_i$ strongly commute and $U$ factors into controlled displacements. At a spectral value $x_i$ the return amplitude is
$$
\langle 0|e^{-iP_i x_i}|0\rangle=e^{-x_i^2/4}.
$$
The blank effect is exactly $\exp(-X_i^2/2)$ with no intermediate sharp field reading. The joint effect of any bit string is the product of the corresponding effects or complements. This statement holds on arbitrary field inputs. On coherent inputs it gives independent bits if also $R=I$. The [38J clock](ticks-proof.md) has both properties on any finite subset of distinct ticks. When $A=0$ but $R\ne I$, commuting meters still see correlated noise.

For general $B$ compute the probe covariance in order $Q,P$,
$$
V=\begin{pmatrix}I/2+R+BB^T/2&B/2\\B^T/2&I/2\end{pmatrix},
\qquad \langle(Q,P)\rangle=(m,0).
$$
Here $R,m$ use the actual smeared weights. The expectation of a ground projector on a subset $D$ is the integral of the two Gaussian Wigner functions times $(2\pi)^{|D|}$. Completing the square gives the determinant of $V_D+I/2$ and a quadratic in the mean. Taking the Schur complement of the momentum block gives
$$
W_D=I+R_{DD}+\tfrac12(BB^T)_{DD}-\tfrac14 B_{DD}B_{DD}^T,\qquad
p_D=\frac{\exp(-m_D^T W_D^{-1}m_D/2)}{\sqrt{\det W_D}}. \tag{3}
$$
All other entries follow by inclusion and exclusion. A partial test retains the full $(BB^T)_{DD}$, including kicks by untested probes. In the commuting normalized case each coherent marginal is $e^{-m_i^2/4}/\sqrt2$. For two normalized endpoint probes at zero means the first rate is $(2+A_{12}^2/2)^{-1/2}$.

This probability calculation presumes the quantum measurement rule. The same linear equations hold for classical random inputs. Ground-state projection is a further physical specification. In Wigner units its one-mode test kernel $2e^{-Q^2-P^2}$ exceeds one near the origin, so this integral alone is not a classical conditional coin.
