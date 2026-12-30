# Retained contrast, readable thermal records and energy

[Picture](copyheat.md) · [Screen](copyheat-protocol.md) · [Checks](copyheat-check.md)

## Independent modes

Consider equal branch priors, $\Theta>0$, $b=\hbar$, and the product Gibbs preparation of [47D §1](warmstrip-proof.md). Each receiver has its own modes. For angular frequency $\omega_k>0$ put $z_k=b\omega_k/(2k_{\rm B}\Theta)$. The two alternatives displace a mode by $\pm\alpha_k/2$. This minimizes the mean excess energy at fixed difference since an extra common displacement adds its own energy. The conditional field energy unit is $k_{\rm B}\Theta$. No credit for later recovery, no electronics or phase reference costs. Define
$$
 R_k=|\alpha_k|^2\tanh z_k,\qquad D_k=|\alpha_k|^2\coth z_k,\qquad
 w_k=z_k|\alpha_k|^2/2.
$$
$R_i^{\rm loc}=\sum_{k\in i}R_k$ is minus twice log root fidelity in receiver $i$. The matched quadrature success is $\Phi(\sqrt{R_i^{\rm loc}})$. For a general receiver to attain error $\epsilon<1/2$, $R_i^{\rm loc}\ge-\log(4\epsilon(1-\epsilon))$ is only necessary. Fringe visibility is $\exp(-\sum_kD_k/2)$ including all conditional displacements. Uncollected modes only make the budget tighter.

Require $R_i^{\rm loc}\ge r_i>0$, $r=\sum_i r_i$, and $\sum_kD_k\le D_*$. For finite positive frequencies one needs $D_*>r$. Then the sharp minimum for freely chosen oscillator frequencies is
$$
 \boxed{\frac{W}{k_{\rm B}\Theta}=\sum_kw_k\ \ge\ r f(D_*/r)},\qquad
 f(y)=\frac{\sqrt y}{2}\operatorname{atanh}(1/\sqrt y).
$$

Indeed with $y_k=\coth^2z_k>1$ we have $D_k=R_k y_k$, $w_k=R_k f(y_k)$. The series $2f(y)=\sum_{\ell\ge0}y^{-\ell}/(2\ell+1)$ shows strict convexity and strict decrease. Average with weights proportional to $R_k$. Jensen gives $W/(k_{\rm B}\Theta)\ge R f(D_*/R)\ge r f(D_*/r)$ for $R=\sum_k R_k$. The proof covers integrals too. Equality requires exactly the local targets and the single value $z_k=\operatorname{atanh}\sqrt{r/D_*}$ on every used mode. Taking one such mode per receiver and $|\alpha_i|^2=r_i\sqrt{D_*/r}$ realizes it.

As $D_*\downarrow r$ the price diverges. Dropping the fringe constraint gives infimum $r/2$, approached with vanishing frequency and vanishing visibility. At exactly zero temperature $R_k=D_k=|\alpha_k|^2$ and a fixed record can be arbitrarily cheap in physical energy with freely chosen low frequencies. At fixed duration in the wave model, use $W=E_\Delta/4$ and [47D](warmstrip-proof.md). For channels obeying its common time and moment constraints one also needs $W/(k_{\rm B}\Theta)\ge ar/(2\max R_a)$ with maximum over unit waveforms. A nonzero time-limited continuum pulse cannot concentrate its spectrum at a single frequency. This strictness alone gives no numerical gap.

## Two locally identical preparations

Take $r_1=r_2=1$, $D_*=4$, $z=\operatorname{atanh}(1/2)$, $\alpha_1=\alpha_2=\sqrt2$. The product of two thermal modes of mean occupation $1/2$ gives $D=8$. Instead mix vacuum in the symmetric mode and a thermal state of mean one in the antisymmetric mode on a balanced mixer. Each local state is still thermal at mean $1/2$. The displacement difference in the collective basis is $(2,0)$, so $D=4$. Reverse the second sign and $D=12$. The equal-sign correlated example meets the target at $W/(k_{\rm B}\Theta)=\log 3$ below the product bound.

Preparing this seed from the product state under isothermal control costs at least its free energy increase. The energy is unchanged, so in thermal units this is the mutual information $2g(1/2)-g(1)=0.523248$, with $g(n)=(n+1)\log(n+1)-n\log n$ and $g(0)=0$. Even the lower price for this seed plus signal exceeds 1.24645. Exact vacuum can require limiting control. The example leaves open other correlations. This accounting assumes fresh seeds and excludes extracting work from the finished record.

## When the receiver can instead be a memory bit

For orientation compare the [work versus information literature](copyheat-protocol.md). Start with degenerate fair memory bits at equilibrium, a classical sign retained unchanged, cyclic memory Hamiltonians and a bath. Per bit, reversible bias to error $\epsilon$ via a gap $k_{\rm B}\Theta\log((1-\epsilon)/\epsilon)$ followed by a sudden return to degeneracy and a sign-controlled flip costs $k_{\rm B}\Theta[\log 2-h(\epsilon)]$. The reversible raise costs $\log[2(1-\epsilon)]$ in thermal units and the quench recovers $\epsilon\log[(1-\epsilon)/\epsilon]$. Here $h$ is binary entropy in nats. For this classical task, the conditional free energy increase bounds the work below by the same amount per bit. Indeed conditional relative entropy to the blank product dominates the sum of the local conditional relative entropies by subadditivity. Each dominates local mutual information by the chain rule, at least $\log 2-h(\epsilon)$ by decoding and Fano. At $\epsilon=\Phi(-1)$ this is about 0.256 per bit. This comparison has no residual fringe guarantee or oscillator constraint. Extending the oscillator price to arbitrary records would be unjustified.
