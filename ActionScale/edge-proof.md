# 33A · The coefficient that a boundary movie cannot measure

[Picture](edge.md) · [Literature and protocol](edge-protocol.md) · [Related oscillator assumptions](../LoopPhase/loop-proof.md)

## Classical counterexample

Use position $x$ modulo circumference $L$, time $t$, and a real lifted phase $\phi(x+L,t)=\phi(x,t)+2\pi w$. Identify constant phase shifts. Choose a charge convention $q>0$ per winding, so $\rho=q\,\partial_x\phi/(2\pi)$ has units of charge per length and $Q=\int\rho\,dx=qw$. A nonzero winding may require a reservoir or bulk sector. Here each such sector is prepared separately.

Let $c>0$ be uniform capacitance per length, $G>0$ the directed conductance and $V$ voltage. Use the lossless first-order constitutive model of [Hashisaka et al., Eqs. (1)–(2)](edge-protocol.md). This is a chiral line with one local storage term. A two-way cable with independently stored magnetic energy has a different model.

$$
V=\rho/c,\qquad I=G V,\qquad
\partial_t\rho=-\partial_x I,\qquad
E=\int_0^L\frac{\rho^2}{2c}\,dx .
$$

Hence $\rho(x,t)=\rho(x-vt,0)$ with $v=G/c$, $\Omega=2\pi v/L$. Charge is conserved and the energy current is $G V^2/2$ since $\partial_t(\rho^2/(2c))=-\partial_x(GV^2/2)$. Reversing the direction reverses the propagation and energy flux while the stored energy remains positive. The source's entire $IV$ power must not be counted as transported energy of the chosen branch.

For $u_m=q^{-1}\int_0^L\rho(x)e^{-2\pi i m x/L}\,dx$, $u_0=w$, $u_{-m}=u_m^*$. Parseval gives

$$
E/\Omega=S\left(\frac{w^2}{2}+\sum_{m>0}|u_m|^2\right),\qquad
S=\frac{q^2}{2\pi G},\qquad \dot u_m=-i m\Omega u_m .
$$

$S$ has dimensions charge squared times resistance, or energy times time. $E/\Omega$ weights harmonic $m$ by $m$ relative to its own action $E_m/(m\Omega)$. Subtract the uniform term when discussing neutral waves. Finite energy means square summability and a smooth movie suffices throughout.

For any $a>0$, $(G,c)\mapsto(aG,ac)$ preserves all charge and current histories and phase differences at fixed initial profile. Both action and energy scale by $1/a$. This proves nonidentifiability even with the complete time history. Separately $q\mapsto 2q$ at fixed phase and response doubles the current and quadruples the energy. Measuring $q$ removes that ambiguity alone. At $w=0$ an arbitrary small cosine is allowed, so compactness has left all neutral amplitudes continuous. At $w=1$ the minimum energy occurs at the uniform state by positivity. A minimum has selected a shape once the charge sector was supplied.

## The exact step where the oscillator appears

The classical Poisson bracket
$\{\rho(x),\rho(y)\}=-G\partial_x\delta_L(x-y)$
reproduces the continuity equation with this Hamiltonian. It is constant and antisymmetric on periodic test functions. Total charge is a Casimir. Fourier transformation gives
$\{u_m,u_n\}=-i(m/S)\delta_{m+n,0}$,
so even an algebra with a central term can be classical. The periodic kernel and sign can be checked by recovering $\dot u_m$ above.

**Additional input.** Introduce an action $\alpha>0$ in the rule $[\hat u_m,\hat u_n]=i\alpha\widehat{\{u_m,u_n\}}$ for these linear modes. Choose a positive-energy oscillator vacuum and normal order the energy. For $m>0$,

$$
a_m=\sqrt{S/(m\alpha)}\,\hat u_m,\qquad
[a_m,a_n^\dagger]=\delta_{mn},\qquad
\hat H=\Omega\left(Sw^2/2+\alpha\sum_{m>0}m\,a_m^\dagger a_m\right).
$$

Acting with $a_m^\dagger$ on a number state raises the energy by $\alpha m\Omega$. This calculation assumes the vacuum representation. Its accessible Fock subspace is sufficient. The time-dependent mode phase again runs at $m\Omega$ under $\exp(-it\hat H/\alpha)$. Level spacings are independent of $S$ because the mode normalization compensates the coefficient in the Hamiltonian. The original [fermion shifts](../Receivers/ripples-proof.md) obey the same commutator for $S=\alpha$ and use the filled sea as the vacuum. In ordinary units $\alpha=\hbar$.

In the one-component Laughlin theory with charge vector one and integer electron winding, the bulk level $k$ and the Hall relation $G=q^2/(2\pi k\alpha)$ give $S=k\alpha$. The electron is a local fermion for odd $k$ with spin structure. Fractional bulk sectors shift the edge charge and are excluded here. This is the spectrum in [Cappelli and Zemba, Eq. (2.1)](edge-protocol.md) with electron-sector label $n=kw$, dimension $n^2/(2k)=kw^2/2$, plus neutral descendants. Integer quantization applies to the dimensionless coefficient in the exponent of the quantum action. Even knowledge of $G,q$ fixes only $k\alpha$ absent knowledge of the level. If $k$ is known, extracting $\alpha$ this way is a calibration under the assumed bulk theory. In SI, $h$ and $e$ have fixed numerical definitions. An independent experimental consistency comparison must avoid using the same Hall value to calibrate both sides.

One observable cross-check is the ratio of the second charge difference $E(w+1)-2E(w)+E(w-1)$ in charged ground energies to the fundamental neutral gap. It is $S/\alpha=k$ here. Add the allowed global charging term $\gamma w^2/2$. The ratio becomes $k+\gamma/(\alpha\Omega)$. The neutral equations and spectrum do not change because $w$ is central in this algebra. Thus extracting a level from this ratio also requires excluding extra capacitances or sector offsets with nonzero curvature. This is the failed control in the [state table](edge-state.csv) with $\gamma=.7$ in gap units.

## Calculations and failures

In comparison units set $L=q=v=1$, $2\pi\alpha=1$ on the quantum branch. The dimensionless density of a shifted cosine is $w+A\cos(2\pi x)$ at time zero. Then $u_1=A/2$, $E=(w^2+A^2/2)/(2G)$. In the quantum coherent state with mean $\langle\hat u_1\rangle=A/2$ the mean occupation is $k A^2/4$. The Born distribution is Poisson in the oscillator energy basis by the displacement expansion. The [matrix calculation](edge.py) exponentiates a truncated generator and diagonalizes the oscillator Hamiltonian. At truncations 24 and 48 it recovers the predicted mean, amplitude and variance to $10^{-10}$ for $k=1,3,5$ including the held-out level. No classical count distribution was assumed.

The held-out waveform uses amplitudes .35, .42, .08 and phases .27, −1.2, .8 at modes 2, 5 and 11 on $w=-1$. Trapezoid samples integrate the Fourier polynomial and its square exactly up to roundoff even at 64 points. An independent [flux evolution](edge-propagate.csv) uses periodic Lax–Wendroff steps with Courant number .5 to time .375. The rms profile error falls from .12356 at 64 cells to .000233 at 2048, while charge stays fixed and a small numerical energy drift approaches zero. The first code run exposed a scalar in the uniform-wave control. Initializing the profile over the full grid fixed it. No sampling uncertainty enters these tests.

For the bounded [two-line design](edge-test.csv), under equality the expected measured difference has magnitude at most .04. The alternative lower bound is .46. The sum of squared ranges of the independent weighted records in the difference of means is $2/N$. Hoeffding therefore gives false rejection at most $2\exp(-N\cdot.21^2)$ and a miss at most $\exp(-N\cdot.21^2)$. At $N=1024$ the former is below $4.9\times10^{-20}$ conditional on bounded responses and demonstrated bias. These bounds exclude calibration failure. No physical data were used.
