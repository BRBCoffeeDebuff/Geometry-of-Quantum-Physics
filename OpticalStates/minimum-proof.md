# 36J · Certifying one squeezed state and testing the stronger inference

[Introduction](minimum.md) · [Prior results](minimum-protocol.md) · [Numerical checks](minimum-check.md)

## One output from three measurements

Use one calibrated bosonic mode $[a,a^\dagger]=1$. The target squeeze $U$ has $U^\dagger aU=d a+s a^\dagger$, $s=\sinh r\ge0$, $d=\cosh r$. Absorb known optical rotations in the definitions of input and output modes. In particular $(d+s)(d-s)=1$. This is a single squeeze direction in [36I](emission-proof.md). The value .24 is a chosen setting close to the leading singular value there.

Let $V$ be a Stinespring isometry for an arbitrary deterministic channel to this mode. The environment can include everything else. Put $\psi_j=V|j\rangle$. The relevant data are
$$
N=\|a\psi_0\|^2,\qquad
A=\langle\psi_0|a|\psi_1\rangle,\qquad
B=\langle\psi_1|a|\psi_0\rangle .
$$
Use finite occupations for these inputs. The field matrix elements can be obtained by [four phase preparations](emission-proof.md#a-finite-repair) using both opposite Fourier components of the measured mean. They are also the direct and conjugate derivatives on weak coherent signals under the regularity condition there. In particular each is a complex number when phase errors are allowed.

Project onto $\psi_1$ and write
$$
a\psi_0=B\psi_1+x,\quad a^\dagger\psi_0=\bar A\psi_1+y,\quad
\|x\|^2=N-|B|^2,\quad \|y\|^2=N+1-|A|^2
$$
where both residuals are orthogonal to $\psi_1$. The second norm uses the commutator. The mean number after undoing the target obeys
$$
N_{\rm undo}=\|(d a-s a^\dagger)\psi_0\|^2
\le W=|d B-s\bar A|^2+
\left(d\sqrt{N-|B|^2}+s\sqrt{N+1-|A|^2}\right)^2 .
$$

Any negative radicand for exact data rules out the stated measurement model. For uncertain data maximize over a joint confidence set intersected with the physical constraints. Let $\rho_0$ be the observed output on vacuum. The [known Gaussian fidelity witness](minimum-protocol.md) gives
$$
1-\langle0|U^\dagger\rho_0 U|0\rangle\le N_{\rm undo}\le W
$$
because occupation dominates the projector onto nonvacuum. Thus every event probability differs from the target by at most $\min(1,\sqrt W)$ by the pure-state trace distance bound. This certifies only the measured mode. A hidden system may carry unrelated information.

The ideal binary lit probability is $p=1-1/d$. A sharper interval follows by setting $\theta=\arcsin\sqrt p$ and $\eta=\arcsin\sqrt{\min(1,W)}$. The observed angle lies in $[\theta-\eta,\theta+\eta]$ intersected with $[0,\pi/2]$. Indeed the classical overlap of the two binary laws is the cosine of their angle difference, at least the square root of the quantum fidelity by monotonicity. Square the sine of each clipped endpoint.

At exact $A=d,B=s$ the bound is $W=e^{2r}(N-s^2)$. This coefficient for $N_{\rm undo}$ is sharp. Apply random imaginary displacements $\pm it$ with equal probabilities after the ideal squeeze. They leave both gains unchanged, add $t^2$ to $N$ and are amplified to $\pm i e^r t$ by the inverse. The state infidelity is $1-\exp(-e^{2r}t^2)$, also sharp to first order in the excess. An uncalibrated rotation of the output preserves $N$ but can change the target state.

At equality $N=s^2$ the squeezed vacuum is forced, including its count law
$$
P(2j)=\frac1d\binom{2j}{j}\left(\frac{s}{2d}\right)^{2j},\qquad P(2j+1)=0,
$$
as follows from the recurrence in [36I](emission-proof.md). This is a distributional conclusion under explicit quantum assumptions. It does not select one launch. Even perfect vacuum data and both derivatives cannot identify a device. A phase flip on levels two and above before $U$ preserves all three data and takes $(|0\rangle+|2\rangle)/\sqrt2$ to the opposite combination before squeezing.

## All coherent means and exact saturation do identify the channel

Now **add** the exact mean response $d z+s\bar z$ for every coherent input and locally bounded output number on coherent amplitudes. A neighborhood of zero is sufficient. Work after undoing the target, with isometry $W_0=(U^\dagger\otimes I)V$ and $\chi_j=W_0|j\rangle$. The inverse squeeze preserves local boundedness because $\|a^\dagger v\|^2=\|av\|^2+\|v\|^2$. The desired mean becomes $z$.

For clarity on domains, $F(z)=W_0\sum_j z^j|j\rangle/\sqrt{j!}$ is analytic. The vector $aF(z)$ is locally bounded by assumption and weakly analytic on the dense domain of the adjoint when paired against test vectors. By local boundedness this extends to all test vectors, so it is analytic in norm. Its coefficients are $a\chi_j/\sqrt{j!}$ by closedness, or by pairing with that same adjoint domain. Expand $\langle F(z),aF(z)\rangle=z e^{|z|^2}$ in $z,\bar z$. Coefficient uniqueness gives
$$
\langle\chi_m|a|\chi_n\rangle=\sqrt n\,\delta_{m,n-1}.
$$
In fact only the adjacent entries will be used.

Exact vacuum saturation already gives $\chi_0=|0\rangle e$ for a fixed unit environment vector $e$. If $\chi_{n-1}=|n-1\rangle e$, the required adjacent entry gives $\langle n,e|\chi_n\rangle=1$. Hence $\chi_n=|n\rangle e$. Induction and density identify the channel on arbitrary states and references. No claim is made about the internal implementation.

## Complete failure at input energy two for every positive tolerance

The following isometry is specified **after** the inverse squeeze. Let $M\ge4$ be an integer and $\delta=2/(M-1)$. Take orthonormal environment labels $a_0,b_0,c_0,d_0$. Define
$$
\begin{aligned}
\chi_0 &=\sqrt{1-\delta}\,|0,a_0\rangle+\sqrt\delta\,|1,b_0\rangle,\\
\chi_1 &=\frac{\sqrt{1-\delta}\,|1,a_0\rangle+\sqrt{2\delta}\,|2,b_0\rangle}{1+\delta}
+\sqrt{\frac{\delta}{1+\delta}}|M,c_0\rangle,\\
\chi_n &= |M+n-1\rangle e_n,\qquad n\ge2 .
\end{aligned}
$$
Choose $e_2=c_0$ and rotate $e_n$ in the $c_0,d_0$ plane by an angle with cosine $\sqrt{(n+1)/(M+n)}$ to get $e_{n+1}$. The columns have norm one and disjoint joint number and flag support. All forbidden matrix elements of $a$ vanish by the flags and levels. The first two required entries are
$$
\frac{1-\delta+2\delta}{1+\delta}=1,\qquad
\sqrt{(M+1)\delta/(1+\delta)}=\sqrt2 .
$$
For all higher entries the angle cancels the extra ladder factor. Every coherent mean is exact by summing the series. For each fixed device the output number grows at most as input number plus $M+1$, since the compressed number is diagonal on these columns.

Apply $U$ after this isometry and discard the environment. The vacuum output is the squeezed mixture with weights $1-\delta,\delta$ on the original levels zero and one. It has $N=s^2+(d^2+s^2)\delta$, target infidelity $\delta$ and lit probability $1-(1-\delta)/d$. All approach the ideal values. On two photons the undone output is always $M+1$, orthogonal to the required two. Hence even the input-energy-two trace distance, in the convention with maximum one, stays maximal. This is a family of energy-supplied quantum channels. It is not a passive implementation.

## What prevents the failure?

Suppose also that the **undone** output means $H_n=\|a\chi_n\|^2$ have known uniform upper bounds for each fixed $n$ across devices. Let each adjacent matrix element differ from $\sqrt n$ by at most $\eta_n\sqrt n$. Choose $e$ by projecting $\chi_0$ onto the vacuum sector and normalizing the environment component when nonzero. Define $u_n=\|\chi_n-|n,e\rangle\|$. The vacuum bound and a triangle inequality give
$$
u_0\le\sqrt{2\min(1,W)},\qquad
u_n^2\le 2\eta_n+2u_{n-1}\sqrt{H_n/n}.
$$
Indeed replacing $\chi_{n-1}$ in the measured transition by $|n-1,e\rangle$ costs at most $u_{n-1}\sqrt{H_n}$. Then take the real part. If the vacuum projection vanishes use any $e$. Each $u_n$ tends to zero at fixed $n$ when errors vanish, though repeated square roots make this bound weak.

For any joint pure input with mean signal number at most $E$, truncation above $K$ costs tail norm at most $\sqrt{E/(K+1)}$. On the retained part Cauchy–Schwarz bounds the norm difference of the two isometric outputs by $(\sum_{n=0}^K u_n^2)^{1/2}$. Each isometry has norm one on the tail, so the sum of this bound and $2\sqrt{E/(K+1)}$ bounds the trace distance after discarding the environment. Purification includes mixed inputs. First choose $K$, then reduce the calibration errors. This is a sufficient convergence condition. The counterexample violates it already at $H_2=M+1$. An upper limit on mean **input** energy alone cannot replace it.
