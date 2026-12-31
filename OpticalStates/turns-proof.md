# 39I · A lattice, a power bound and two different fillings

[Reader](turns.md) · [Prior results](turns-protocol.md) · [Independent checks](turns-check.md)

## 1. What has been changed?

Let $f:[0,\tau]\to\mathbb R$ be an absolutely continuous lift of an angle of circumference $L>0$, with square-integrable $v=\dot f$. Assume closure of the angle. Define
$$
w=\frac1L\int_0^\tau v\,du\in\mathbb Z,\qquad
E=\int_0^\tau v^2\,du,\qquad E_*=\frac{L^2}{\tau}.
$$
In power normalization $v$ has units of square root of power, $L$ of square root of action, and $E_*$ of energy. This is the **integrated signal** made periodic in its value. It is different from optical carrier phase, polarization and the usual equivalence of quantum vectors up to a common phase.

The original [36H space](clock-proof.md) uses a real periodic primitive modulo additive constants. Every corresponding angle has $w=0$. Conversely every continuous degree-zero circle map has a periodic real lift, unique up to multiples of $L$. After quotient by constant angles the lifted history modulo constants is unique. Thus in this sector the measured derivative, mixer on lifts and quadratic comparison are unchanged. There are pulses of arbitrarily small positive energy as well as arbitrarily large ones here. Even counting all oscillations of a hand that moves back and forth requires a further rule.

## 2. Exact mixing

Let $M$ be a real linear matrix on signed inputs at fixed time. Its output integrals are $Mw$. For equal circumferences and independent windings including each basis vector, preservation of closure requires integer columns. Preservation of total energy for all inputs requires $M^\mathsf{T}M=I$. Each column is now an integer unit vector, and orthogonality makes a square $M$ a signed permutation. A continuous family containing the identity is therefore constant. Changing circumferences to a fixed diagonal matrix $D$ common to input and output changes the lattice condition to $D^{-1}MD$ integral. For a square orthogonal $M$, the induced lattice map is unimodular, and the group is still discrete. In particular the diagonal entries of the balanced sum-and-difference matrix remain irrational for every such $D$.

For $B=2^{-1/2}\left(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\right)$, no nonzero integer input pair even has integer output, since both the integer sum and difference would have to vanish. By contrast $\left(\begin{smallmatrix}3&4\\4&-3\end{smallmatrix}\right)/5$ sends $(5,0)$ to $(3,4)$ but fails on $(1,0)$. Restricting the input lattice changes the independence premise. The [compact interface results](turns-protocol.md) also distinguish allowed winding sectors from oscillator mixing.

## 3. Randomness and arbitrary output shapes

For an individual record write $x_i(t)=\tau v_i(\tau t)/L$ on $0\le t\le1$ and $e=\sum_i E_i/E_*$. Then
$$
e=\sum_i\left(w_i^2+\int_0^1(x_i-w_i)^2\,dt\right)\ge\sum_i w_i^2 .
$$
Thus the following lower limit holds over **all** joint output laws of integer windings and finite expected energy with prescribed means $\mu_i$. Set $k_i=\lfloor\mu_i\rfloor$ and $r_i=\mu_i-k_i$. Then
$$
\min\mathbb E e=\sum_i\big(\mu_i^2+r_i(1-r_i)\big).
$$
Indeed $(w_i-k_i)(w_i-k_i-1)\ge0$ on integers. Take expectations and expand. Equality is obtained with constant speeds and adjacent integer windings $k_i,k_i+1$ with probabilities $1-r_i,r_i$. Correlations can be arbitrary at fixed marginals. The formula is for a mean power budget. A strict per-launch limit can rule out some of these mixtures.

Use a steady one-turn pulse and a blank. The requested means $(1/\sqrt2,1/\sqrt2)$ require $\mathbb E e\ge\sqrt2$ against input $e=1$. Equality is possible with probability $\sqrt2-1$ on $(1,1)$ and $1-1/\sqrt2$ on each singleton. With no net energy supply and equal means, $\mathbb E e\le1$ and $w_i^2\ge w_i$ imply a maximum common mean of $1/2$, attained by fair singleton routing. Negative windings cannot help. Faster variations only add a nonnegative term. This argument does not require locality or a particular selection rule.

Ordinary linear mixing incurs no such cost on real histories. A different lossless map on compact histories does exist. Decompose the input into its constant average $w$ and zero-mean residual and use
$$
x_{\rm out}=w+B(x_{\rm in}-w).
$$
Orthogonality between constant and zero-mean parts gives exact power conservation. It preserves every winding unchanged, and it agrees with the ordinary mixer on every original optical history. It uses the full-period integral. This is a counterexample to the broader claim that no mixer on compact histories could fit the earlier measurements.

## 4. The holographic cost is a different functional

Use dimensionless polar angle $t$ and $y=-\log r$ on the annulus $e^{-Y}\le r\le1$. The auxiliary Dirichlet cost, in units $(L/2\pi)^2$ of **action**, is
$$
\int_0^Y\!\int_0^{2\pi}
  (|\partial_y F|^2+|\partial_t F|^2)\,dt\,dy .
$$
The conformal scale cancels. First require a circle target, a continuous filling with fixed winding and no added defects, and free inner boundary. An angular lift has $F=wt+h(t,y)$ with periodic $h$. The angular cross term integrates to zero on each circle. The minimum costs at least $2\pi w^2Y$, with equality for a uniform twist. On the whole disk continuous extension also implies degree zero by contraction. This logarithmic divergence is the standard vortex cost. A core, a change of topology or a discontinuity changes the problem.

For outer angle $wt+\beta\sin(3t)$ the minimizing periodic part is
$$
h=\beta\sin(3t)\frac{\cosh(3(Y-y))}{\cosh(3Y)} .
$$
It is harmonic with zero normal derivative at the free end. Integrating by parts kills its cross term with every admissible zero-outer-boundary variation, leaving the nonnegative squared gradient of the variation. The minimum is $2\pi w^2Y+3\pi\beta^2\tanh(3Y)$.

Allow instead a two-component plane target with unit outer values $e^{iwt}$. For $w\ne0$, the same argument gives the minimizer $e^{iwt}\cosh(|w|(Y-y))/\cosh(|w|Y)$, cost $2\pi |w|\tanh(|w|Y)$. In the disk limit its magnitude is $r^{|w|}$ with a zero at the origin. This is the finite planar construction related to [36H](clock-proof.md#how-far-can-the-symmetry-go). It requires a different target inside. Its limiting cost $L^2|w|/(2\pi)$ in action units does not fix $L$ or impose any coupling to a detector. A coherent trace, a topological winding, supplied control energy and an action deposit are four distinct observables.
