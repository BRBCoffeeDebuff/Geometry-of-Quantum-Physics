# 34S · A protected exchange from harmonic smoothing

[Reader explanation and test](collect.md) · [Prior results](collect-protocol.md) · [Numerics](collect.py)

## 1. Assumptions and statement

Use the source of [34J](budget-proof.md) with positive generator $H$, one vacuum $\Omega$, label space $K$, positive frequency operator $A$ with trivial kernel, and lowering map $W$. Thus

$$
\|Wv\|^2\le\langle H\rangle_v,\qquad
W e^{-itH}=(e^{-itA}\otimes e^{-itH})W .
$$

Energies are in units of action times angular frequency. Interpret energy expectations of unnormalized vectors as quadratic forms. Require **one** normalized source state $\psi$ attaining the minimum for the control $a=\sqrt A x$ with $x$ supported on a band $0<\ell\le\omega\le h<\infty$. Other source states and frequencies may exist. Then $W\psi=a\otimes\psi$ and the energy inequality is saturated on $\psi$.

Supply a separate ordinary symmetric boson memory over the same label space with free generator $H_b=d\Gamma(A)$ and weighted lowering map $B$ as in [34J §3](budget-proof.md#3-how-much-oscillator-physics-did-we-put-in). On a normalized coherent vector $|y\rangle$, $B|y\rangle=\sqrt A y\otimes|y\rangle$. Use an initially empty memory. The prescribed interaction in the resonant interaction picture is the Hermitian form

$$
V(t)= B^\dagger k_t(A)W+W^\dagger k_t(A)B . \tag{1}
$$

The maps are lifted to the product, with the same label coordinate first. In the ordinary discrete case $W_j=\sqrt{\omega_j}a_j$, $B_j=\sqrt{\omega_j}b_j$, so the usual rotation speed is $g_j=\omega_j k_t(\omega_j)$. The constant of proportionality is part of the instrument model. We assume real controls of fixed port phases. For $u=u(t)$ increasing from zero use

$$
k_t(\omega)=\frac{\dot u}{\sqrt{e^{2\omega u}-1}}\quad(\ell\le\omega\le h),\qquad
k_t=0\quad\text{off the band}. \tag{2}
$$

Section 3 gives a bounded schedule including the endpoints. The shape is the single-mode amplitude-damping dilation of [Dive, Mintert and Burgarth, Eq. 17](https://doi.org/10.1103/PhysRevA.92.032111) per frequency with a common reparametrization. We address robustness to the unknown source representation.

**Claim.** With $S_u=e^{-uA}$, $F_u=(1-S_u^2)^{1/2}$ the entire trajectory in the interaction picture is

$$
\boxed{\displaystyle
\Psi(t)=\psi_u\otimes|-iF_u x\rangle,\qquad
\psi_u=\frac{e^{-uH}\psi}{\|e^{-uH}\psi\|} .
} \tag{3}
$$

The remaining source saturates the minimum at label $S_u x$. The common multiplier $S_u$ is exactly the harmonic extension of the signed boundary signal to depth $u$ on positive frequencies. The primitive and half-integral versions of [the sheet](../ActionScale/route.md) have the same extension multiplier. As $u\to\infty$, (3) tends to $\Omega\otimes|-ix\rangle$ in the vacuum-positive gauge. The free clock phase on returning to the laboratory frame is known. If a whole label ball in the band saturates, linearity and the coherent-span argument give the usual two-mode rotations on its entire closed span with empty memory. That includes number states. A single saturator by itself does not supply this last identification.

## 2. Proof without postulating source creation operators on the prepared span

The positive slack form $L=H-W^\dagger W$ annihilates $\psi$ in the form sense by Cauchy–Schwarz. Clock covariance implies the bounded operator representing $L$ after conjugation on both sides by $(1+H)^{-1/2}$ commutes with the spectral projections of $H$. Thus $L$ also annihilates $e^{-uH}\psi$. The same intertwining argument as in [34J §2](budget-proof.md#2-proof-in-three-operations) gives

$$
W\psi_u=S_u a\otimes\psi_u,\quad
W^\dagger(S_u a\otimes\psi_u)=H\psi_u,\quad
\langle H\rangle_{\psi_u}=\|S_u a\|^2 .
$$

The middle equality for $u>0$ is first a form identity and then an operator identity since $\psi_u\in\operatorname{Dom}H$. The crucial fact is that it specifies just one collective return direction. Separate adjoints need not act like ordinary creators.

Put $y=-iF_u x$. The control obeys $k_t F_u=\dot u S_u$ on the band and $\dot F_u=\dot u A S_u^2/F_u$ there. The return part of $-i V\Psi$ is therefore $-\dot u H\psi_u\otimes |y\rangle$. The forward part is $\psi_u\otimes b^\dagger(\dot y)|y\rangle$ by the weighted memory creation rule and $\dot y=-i\sqrt A k_t S_u a$. Direct differentiation gives

$$
\partial_t\psi_u=-\dot u(H-\|S_u a\|^2)\psi_u,\qquad
\partial_t|y\rangle=(b^\dagger(\dot y)-\operatorname{Re}\langle y,\dot y\rangle)|y\rangle .
$$

The two scalar corrections cancel because $\operatorname{Re}\langle y,\dot y\rangle=\dot u\|S_u a\|^2$. This proves (3). At infinite depth the nonzero vacuum overlap of [34J](budget-proof.md) fixes the endpoint.

**Continuous spectra and domains.** Conservation of free energy $H_0=H+H_b$ follows from intertwining and $[k_t(A),A]=0$ in the spectral sense. In particular (1) does not couple disjoint spectral intervals of $H_0$. For arbitrary form vectors,

$$
|\langle V(t)\rangle|\le2\|k_t\|_\infty\|Bv\|\,\|Wv\|
\le\|k_t\|_\infty\langle H_0\rangle .
$$

On every cutoff $H_0\le M$ the Hermitian generator is bounded by $M\|k_t\|_\infty$. A bounded strongly measurable schedule gives unique unitary solutions there by the integral equation. They agree under restriction and extend by density to the whole space. Project (3) onto any such interval, differentiate in the interior as above, and pass to the endpoints by norm continuity. This avoids a formal infinite sum of unbounded oscillators. The proof for an entire continuous band assumes access to the whole matching memory and a spectral multiplier as a control. Neither a finite collection of physical oscillators nor a spatially local coupler realizes that assumption automatically.

## 3. Duration, strength and the bottom of the band

Choose maximum relative rate $0<\eta\le1$ and define

$$
\cos(\eta\ell t)=e^{-\ell u(t)},\qquad 0\le t\le T=\frac{\pi}{2\eta\ell}.
$$

Then $k_t(\omega)=\eta\sqrt{(e^{2\ell u}-1)/(e^{2\omega u}-1)}$, extending at zero as $\eta\sqrt{\ell/\omega}$. All relative rates are bounded by $\eta$ and the actual initial peak rate is at most $\eta\sqrt{\ell h}$, by convexity of the exponential. At the end the low tone is still rotating and the higher rates tend to zero. A bounded step to disconnect is idealized here. The depth parameter diverges while the physical control stays bounded. The disconnected free energy is conserved, and the endpoint switching work on source plus memory is zero. The hardware, memory and choice of schedule have a cost not set by this equality.

The ordinary amplitude in each source mode is $\cos\theta_\omega=e^{-\omega u}$ with $\theta_\omega=\int g_\omega\,dt$. Hence every active link makes a quarter turn. With the same bound $|g_\omega|\le\eta\omega$ this is the shortest possible simultaneous swap **in the stated diagonal interaction class**, already by testing a single occupied ordinary mode at the band bottom, or taking a sequence approaching the infimum. If allowed frequencies accumulate at zero, no finite time suffices for all occupied modes under that bound. No universal claim about active converters or other Hamiltonians follows.

## 4. Why a common depth is necessary for protection along the path

Consider a finite set of frequencies. Require the ordinary exchange path for every initially prepared input and every admissible hidden extension at **all** times, with empty memory, real diagonal rates, and $0\le\theta_j<\pi/2$. This is stronger than a final transfer test. For any pair $i,j$ add just one internal state with energy $\omega_i+\omega_j$. On the ordinary part use $W_k=\sqrt{\omega_k}a_k$. On the extra state let only $W_i,W_j$ act, with outputs $\sqrt{\omega_j}|1_j\rangle,-\sqrt{\omega_i}|1_i\rangle$ respectively. As in [34R](exchange-proof.md), these stacked amplitudes are orthogonal to every ordinary output and use exactly the available energy. The entire original coherent family remains saturated.

Start with one of each. In the ordinary path the two single-transfer amplitudes are $-i\sin\theta_i\cos\theta_j$ and $-i\cos\theta_i\sin\theta_j$. The extra return coefficients in (1) are $g_i\sqrt{\omega_j/\omega_i}$ and $-g_j\sqrt{\omega_i/\omega_j}$. For the extra state to remain zero at every instant,

$$
\frac{g_i\tan\theta_i}{\omega_i}
=\frac{g_j\tan\theta_j}{\omega_j}
\quad\text{almost everywhere}.
$$

These are the derivatives of $-\log(\cos\theta_k)/\omega_k$. Starting from empty memory makes the initial constants zero. All pairs force one common depth and hence (2) for positive angles. On an initial interval with all angles zero the controls are zero almost everywhere. This proves necessity in this finite-mode, no-excursion problem. A source with ordinary creation rules has no such requirement. Other protocols could leave the target path and recover at the endpoint. No uniqueness theorem is asserted for that task.

## 5. What a finite band can guarantee

For the unit [34J pulse](budget.md) take $x=2\sqrt\omega e^{-\omega}$ and let $x_b$ be its band projection. The excluded number $Q$ and energy $E$ are

$$
\begin{aligned}
Q&=1-q(\ell)+q(h),& q(z)&=e^{-2z}(1+2z),\\
E&=1-e(\ell)+e(h),& e(z)&=e^{-2z}(1+2z+2z^2).
\end{aligned}
$$

To bound transfer of the **unfiltered input**, assume both $x$ and $x_b$ have saturated preparations. By [34J](budget-proof.md) their squared overlap is $e^{-Q}$. Apply exactly the same band-limited unitary to both with empty memory. It empties the restricted preparation perfectly by (3). The full input must therefore leave the source empty with probability at least $e^{-Q}$. Nothing populates out-of-band memory, since those ports are disconnected. Project the desired full target $\Omega\otimes|-ix\rangle$ onto their vacuum. This gives $e^{-Q/2}\Omega\otimes|-ix_b\rangle$. The squared overlap of the actual joint output with the full target is consequently exactly $e^{-2Q}$. A mean residual energy bound of $E$ for the unfiltered input does **not** follow for arbitrary extensions. For an ordinary oscillator source the excluded energy is simply left behind.

At $\ell=.05,h=12,\eta=1$, $Q=.00467884$, $E=.000154665$, $T=31.41593$. The full target fidelity is .99068596. At $\ell=.01$ the time rises to 157.07963 and the fidelity to .99960537. [Band checks](collect-bands.csv) integrate both spectral densities independently. No fixed minimum duration can be inferred without the control constraint.

## 6. What was compared

Use $r=\omega_2/\omega_1\in\{1,2,3,5\}$ and $\omega_1=1$. Multiply both extra-state links of §4 by $\lambda\in\{0,.5,1\}$. The five-state block of [34R](exchange-proof.md#3-a-single-extra-level-suffices) has off-diagonal map

$$
L(t)=\begin{pmatrix}
1&\lambda\sqrt r&v(t)\\
v(t)&-\lambda v(t)/\sqrt r&1
\end{pmatrix}.
$$

Start with the first even basis vector. For the protected schedule $v(t)=r\cos^{r-1}t/\sqrt{\sum_{j=0}^{r-1}\cos^{2j}t}$, with $0\le t\le\pi/2$. Compare $v=1$ and a perturbation of the protected schedule adding $.1\sin(4t)$. The latter has zero area, can reverse sign near the end and, at $r=1$, intentionally exceeds the primary relative rate limit. It is a broken control. The primary $r=3$ protected and constant schedules obey the same bound. Each ideal ordinary oscillator and classical amplitude rotates by the integrated angle, giving the same full transfer for all schedules. Quantized endpoint populations require quantum input and readout assumptions. Energy in the memory is $(1+r)p_{\rm both}+p_{\rm low\,only}+r p_{\rm high\,only}$.

* [Direct integration](collect-data.csv) uses DOP853 at relative tolerance $10^{-12}$ with no imposed target trajectory. [Time traces](collect-time.csv) keep 201 observation points for the primary extension. The label peak for the hidden state is the largest sampled value. The control areas are checked by adaptive integration. Constant rates are also checked by matrix exponentiation.
* [Unitary refinement](collect-step.csv) builds separate lowering matrices on source and memory, checks invariance of the reachable subspace, and exponentiates interval generators using exact differences of the angle functions. At 4,096 intervals the largest component discrepancy is below $2.7\times10^{-8}$ for the three primary schedules. A failure of the timing law can be hard to see at the very end. The ripple gives .997525 probability of storing both while its intermediate state-vector error reaches .04087 relative to the protected path.
* At $\lambda=1$ the [constant control](collect-data.csv) stores both with probabilities 1, .90884, .78571 and .60551 at ratios 1, 2, 3 and 5. With the protected control all four give 1 to numerical accuracy. The [fixed decision](collect-test.csv) uses $n=\lceil\log(100)/(2m^2)\rceil$ with $m=(1-.7857078172209)/2-.005$ for the primary test only. No measured counts entered the calculation. This design distinguishes two control predictions on the specified extension. Agreement with the protected prediction alone cannot identify that extension, since the ordinary system agrees there too.

[Replay and environment](README.md#replay) · [Plot](collect_plot.py) · [Physical scope](collect.md)
