# 36E · From least action of a wave difference to a uniform probability bound

[Physical picture](phase.md) · [Instrument and controls](phase-check.md) · [Priority screen](phase-protocol.md)

## One periodic boundary and the physical input

Take one real propagating channel of period $\mathcal T$ with no DC component. As in [33G](../ActionScale/boundary-proof.md), $v(t)$ is in units of square root of power and $f'(t)=v(t)$ with periodic primitive of mean zero. Use $e^{ij\omega_0 t}$ and $\omega_0=2\pi/\mathcal T$. In the periodic half-cylinder extend the primitive of a **difference** of waveforms. For each $j\ne0$ the minimizer at depth $y$ has multiplier $e^{-|j|\omega_0 y}$. Completing the square in the depth derivative gives
$$
 \min \int_0^{\mathcal T}\!\!\int_0^\infty(|F_t|^2+|F_y|^2)\,dy\,dt
 =\mathcal T\sum_{j\ne0}\frac{|v_j^{\rm diff}|^2}{|j|\omega_0}.
$$
The left side has units of action. This is a Dirichlet minimum, with the boundary value prescribed. No assertion about a light ray minimizing transit time is used.

Suppose two stationary lossless linear devices have unimodular responses at the harmonics and act on one channel. Write their relative phase factor as $u_j$ and $d_j=|1-u_j|\le2$ for $j>0$. The real negative-frequency response is conjugate. For the single calibration wave define
$$
 x_j=\frac{2\mathcal T|v_j|^2}{a j\omega_0},\qquad
 \sum_{j\ge1}j x_j\le B,\qquad
 r^2=\frac{\text{minimum for the difference}}a=\sum_{j\ge1}x_j d_j^2 . \tag{1}
$$
Here $a$ is the calibrated action unit and $B$ is mean probe energy divided by $a\omega_0$. Quantum coherent input with these mean occupations has matched failure probability $f_{\rm miss}=1-e^{-r^2}$ by the Gaussian comparison. Its trace distance on the pair of outputs is $\sqrt{f_{\rm miss}}$. Measuring powers alone gives neither distance.

**Physical extension.** On any occupation list $\mathbf m$ the relative quantum unitary is diagonal with entry $\lambda_{\mathbf m}=\prod_j u_j^{m_j}$. This is ordinary number-preserving linear optics with vacuum fixed. It follows on each finite circuit in the [wave representation](../OutcomeGeometry/passive-proof.md#a-computational-representation-of-the-kernel). Use its oscillator completion as in [36D](boundary-proof.md). A classical transfer function alone would not impose this extension on unfamiliar signals. All results below assume it. Use $D_E$ for the largest output trace distance at mean signal energy at most $E$ in these units, allowing spectators.

## Sharp bound for the geometric distance

Choose $0<\theta<1/2$, $s=1/\theta$, $A=B/\zeta(s-1)$ and $x_j=A j^{-s}$ with $0<B<\infty$. Then
$$
 \boxed{D_E\le \min\{1,\ C_*\sqrt E\,r^\theta\},\qquad
 C_*=2^{1-\theta} A^{-\theta/2}.} \tag{2}
$$
Among single waves of this budget the constant is optimal, for a common bound at every $E>0$ and all allowed phase lists. The exponent range is sharp.

**Proof.** Purify any signal and spectator and put $q_{\mathbf m}$ equal to its occupation probabilities. The two output columns have inner product $z=\sum q_{\mathbf m}\lambda_{\mathbf m}$. This is the standard [unitary discrimination calculation](phase-protocol.md). Tracing out a register only reduces distance. Since phases multiply, telescoping their product gives
$$
 1-|z|^2\le 2(1-\mathrm{Re}\,z)
 \le 2\sum_{\mathbf m}q_{\mathbf m}\sum_j m_j d_j
 \le 2E\sup_j(d_j/j). \tag{3}
$$
A list has finite total energy, and the bound extends by convergence to arbitrary finite means. Equation (1) implies
$$
 d_j/j = d_j^{1-2\theta}(j^{-s} d_j^2)^\theta
 \le 2^{1-2\theta}(r^2/A)^\theta .
$$
Zero differences give zero directly. This proves (2), including when every phase agrees. For an actual match measurement replace $r^\theta$ by $[-\log(1-f_{\rm miss})]^{\theta/2}$.

**Necessity.** Reverse only harmonic $j$. On $\sqrt{1-E/j}|0\rangle+\sqrt{E/j}|1_j\rangle$, $0<E<j$, the distance is $2\sqrt{(E/j)(1-E/j)}$. Every calibration wave sees $r=2\sqrt{x_j}$. A bound with constant $C$ for every $E$ gives, on taking $E\downarrow0$,
$$
 x_j\ge (2^{1-\theta}/C)^{2/\theta}j^{-1/\theta}.
$$
Summing the energy shows that $C\ge C_*$ and rules out $\theta\ge1/2$ at finite $B$. A mode with zero weight precludes any vanishing guarantee on that mode. At a fixed positive $E$ the same divergent tail follows by taking $j$ large, so the exponent obstruction survives without taking $E$ to zero. For the stated wave and a high single reversal the ratio to the untruncated bound is $\sqrt{1-E/j}$.

## Even arbitrary reference states cannot reach the endpoint

For another probe with spectator, write $\delta$ for the trace distance of its two joint outputs. A reversal on $j$ acts by the parity of $m_j$. Let $p_j$ be the probability of odd occupation there. On a purification the distance is $2\sqrt{p_j(1-p_j)}\le2\sqrt{\langle m_j\rangle}$. Thus a common bound $D_E\le C\sqrt E\,\delta^\theta$ for any fixed reference forces the same occupation lower bounds and the same exponent obstruction. For the coherent design $r^2\le4B$, so $r/\delta\le\sqrt{4B/(1-e^{-4B})}$ by monotonicity. The coherent wave therefore also attains every admissible **exponent** in trace distance. Optimality of the constant in (2) concerns the geometric $r$, not the trace-distance constant. The distinction is visible at finite wave differences.

## Causality and a physical limitation

A diagonal unitary on the periodic frequency samples defines a stationary transformation on the circle. Arbitrary independent phases need not be a short causal impulse response in real time. For the lower bound it suffices to approximate each selected reversal by causal filters without a fixed upper bound on memory. Normalize frequency $x=\omega/\omega_0$ and use
$$
 H_{j,g}(x)=\prod_{b=\pm j}\frac{x-b+ig}{x-b-ig},\qquad g>0 .
$$
Its poles are at $\pm j+ig$ with our $e^{+i\omega t}$ synthesis convention. The response consists of a prompt term and causal decaying oscillations, is real in the time domain and has unit modulus. At fixed integer frequencies it tends to the reversal on $\pm j$ and to 1 elsewhere as $g\downarrow0$. Dominated convergence gives (1) in this limit. On any fixed quantum input the occupation phases converge pointwise, hence the output columns converge by bounded convergence, also on purifications. This justifies the obstruction for a class allowing arbitrarily narrow resonances after settling. The decay time in periods is $1/(2\pi g)$. A bound on observation time, memory or linewidth would change the comparison. A hard upper frequency retaining finitely many modes also removes the divergence of the harmonic sum.
