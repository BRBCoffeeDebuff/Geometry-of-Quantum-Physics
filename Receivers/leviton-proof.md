# 32O · Why the boundary counts

[Picture and physical interpretation](leviton.md) · [Literature and fixed comparison](leviton-protocol.md)

## Define a channel before counting

Take a free chiral channel, a sharp zero-temperature Fermi edge and no spin multiplicity. Use a circle coordinate $\theta=\Omega t$, $z=e^{-i\theta}$. Basis functions $z^j$ have relative energies $(j+1/2)\hbar\Omega$, $j\in\mathbb Z$, after stripping the common half-step phase. Fill all $j<0$ once, with projector $P$. This is a linearized sea with a reservoir convention. A discrete circle can be modeled on a chiral ring by applying the prescribed spatial phase around it, or as one ladder of a periodic scattering problem. An open conductor has a continuum of quasienergies. Average over the fractional offset to recover the midpoint energy per period. No one-period number measurement follows from that average.

Impose a smooth unit phase $S=e^{-i\phi}=\sum s_k z^k$, with $\partial_\theta\phi=eV/(\hbar\Omega)$ and $e>0$ in our orientation. $w=\Delta\phi/(2\pi)$ is an integer, the degree with respect to $z$. Reversal of voltage interchanges particles and holes. An extra electron carries electric charge $-e$. The drive supplies the work. It costs $\int V\,dt=w h/e$ in signed voltage area. The constants are already in the model.

Multiplication by $S$ is unitary, $U_{ij}=s_{i-j}$. The output Slater state has occupation projector $Q=UPU^\dagger$. Each positive shift $k$ takes exactly $k$ levels across the edge. Missing occupations use $1-Q=U(1-P)U^\dagger$. Thus

$$
N_e=\sum_{k>0} k|s_k|^2,\qquad
N_h=\sum_{k<0}(-k)|s_k|^2,\qquad
N_e-N_h=\sum_k k|s_k|^2=w.
$$

The last equality integrates $i\bar S\partial_\theta S$. These $N$'s are mean counts, unrelated to the classical intermediary action in Note 12. Summing $1/2,3/2,\ldots,|k|-1/2$ for particles or vacancies gives the positive mean energy above the original ground state

$$
E/(\hbar\Omega)=\tfrac12\sum k^2|s_k|^2
=\tfrac12\langle(\partial_\theta\phi)^2\rangle.
$$

A net count is sharper than these means. For clarity, the positive block $A=Q_{++}$ and negative hole block $H=1-Q_{--}$ are positive trace class by the two finite sums. Put $C=Q_{+-}$. Projector identities give $AC=CH$, $CC^\dagger=A-A^2$, $C^\dagger C=H-H^2$. Thus each eigenvalue $0<\lambda<1$ occurs in both blocks with matching multiplicity. In the paired basis the projector is rank one on each two-level block with occupied vector $(\sqrt\lambda,\sqrt{1-\lambda})$, after selecting phases. The pair contributes either one electron and one hole together or neither. Distinct blocks factor in the Slater state. Eigenvalue one gives unpaired certain particles or holes. Only finitely many excitations occur almost surely since the expected total is finite. Hence the relative net is $w$ on every run of this ideal count. This proof uses exclusion and a filled reference sea. A classical field covariance transforms by the same matrix but supplies no binary occupation law.

## Two geometric quantities from one boundary

Extend the boundary map harmonically to the unit disk, $F(\rho e^{i\alpha})=\sum s_k\rho^{|k|}e^{ik\alpha}$. Angular orthogonality and $\int_0^1\rho^{2k-1}d\rho=1/(2k)$ for $k>0$ give

$$
\frac1\pi\int_D |F_z|^2\,dA=N_e,\qquad
\frac1\pi\int_D |F_{\bar z}|^2\,dA=N_h.
$$

Their difference is signed area divided by $\pi$ by the planar Jacobian formula. Their sum is $\int_D|\nabla F|^2dA/(2\pi)$, the Dirichlet cost. The **excess cost** over degree for $w>0$ equals twice the mean holes. This is neither the heat nor the absolute Jacobian. The auxiliary radius organizes Fourier scales. It carries no physical propagation time.

For $w=1$, no holes iff $F_{\bar z}=0$, hence $F$ is analytic. The argument principle gives exactly one zero $a$ in the disk with multiplicity. Divide by $B_a(z)=(z-a)/(1-\bar a z)$. The quotient and its inverse are analytic with unit boundary modulus, so both have modulus at most one throughout. The quotient is constant. Conversely every such rotation of $B_a$ has no holes. Its phase rate is the Poisson kernel $(1-|a|^2)/|z-a|^2$. This periodic Lorentzian result belongs to the minimal-excitation literature. The classification is particularly short in the disk.

## Same work, different contents

Set $a=r$ real by a time shift, $0\le r<1$. Compare $S_A=B_r$ and $S_B=z^2\overline{B_r}$ on the boundary. The dimensionless voltages are $P_r=1+2\sum_{k\ge1}r^k\cos k\theta$ and $2-P_r$. All voltage powers agree. The common mean energy in spacing units is $(1+r^2)/[2(1-r^2)]$. The single electron in A has orbital $\psi_j=\sqrt{1-r^2}\,r^j$ on $j\ge0$ from the factorized crossing block. Its energy has a distribution for $r>0$, even though its count is sharp.

Expand $B_r=-r+(1-r^2)\sum_{k\ge1}r^{k-1}z^k$. The hole crossing matrix of B has entries $s_{-1-i-j}=(1-r^2)r^{i+j+2}$ for $i,j\ge0$. It has rank at most one with squared singular value $r^4$. Hence B has one certain electron and a pair with probability $r^4$. The hole lies in the top $L$ levels with unconditional probability $r^4(1-r^{2L})$. At $r=0$ the drives coincide. For $0<r<1/3$ **both voltages are strictly positive** since $\max P_r=(1+r)/(1-r)$. A reversal of phase speed is unnecessary. As $r$ approaches one, the required bandwidth and energy diverge.

An empty input stays empty. Fill only $-M,\ldots,-1$ on the same bilateral ladder, retaining empty levels below. A still has a rank-one upward block, now with probability $1-r^{2M}$, and exactly this mean deficit within the strip. At $r=0$ the missing state is precisely the bottom level. For finite $M$, unitarity preserves total electron number, so excess over **all** levels vanishes for either pulse. This is a finite occupation control, not a microscopic band with a hard spectral wall. Projecting the multiplier onto such a wall generally loses unitarity and needs new dynamics. A reservoir or another edge must account for compensation in a physical realization.
