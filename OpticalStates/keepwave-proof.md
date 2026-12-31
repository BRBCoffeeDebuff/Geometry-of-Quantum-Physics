# A return that determines the occupied branch

[Guide](keepwave.md) · [Prior results](keepwave-protocol.md) · [Numerical checks and decision](keepwave-check.md)

## What the wave data supply

Calibrate amplitudes in units such that $\|f\|^2$ is the [minimum action for the time trace](clock-proof.md) divided by the positive action scale. In the conventional optical comparison use normalized coherent rays $|f\rangle$ with the vacuum gauge
$$
 k(g,f)=\langle g|f\rangle
 =e^{-(\|g\|^2+\|f\|^2)/2+g^\dagger f}.
$$
Then $|k(g,f)|^2=e^{-\|g-f\|^2}$. The imaginary part of $g^\dagger f$ is an oriented area in phase space in these units. Fixing $k(0,f)>0$ makes the remaining phase the phase of a triangle through the blank. The full complex Gram data fix the rays on their span by linear extension, once a complex amplitude representation is granted. The real Gaussian probability alone does not assume that extension.

Let $\Omega=|0\rangle$, $P=|\Omega\rangle\langle\Omega|$, $Q=I-P$, $p_f=|k(0,f)|^2$, $q_f=1-p_f$. All flag and return quantities below are probabilities per original launch. A projection onto $Q$ followed by a test for $g$ gives
$$
 J(g,f)=|k(g,f)-k(g,0)k(0,f)|^2
 =p_g p_f\, |e^{g^\dagger f}-1|^2 .
$$
This is [the familiar ideal filter](keepwave-protocol.md), not yet a consequence of the input calibration. It gives $J(f,f)=q_f^2$. Modes at complex right angles give zero. On the same shape with $g=-f$, $J=p_f^2 q_f^2$. At weak input $f=\epsilon v$ with unit shape, $J(g,f)/q_f\to p_g |g^\dagger v|^2$ as in [37P](quarter-proof.md). The probability of obtaining such a flag tends to zero.

## What reciprocity does not supply

For any orthogonal resolution $Q=\sum_i Q_i$ define the occupied branch by $\rho\mapsto\sum_i Q_i\rho Q_i$ and the other by $\rho\mapsto P\rho P$. These are completely positive, mass nonincreasing, idempotent and self-adjoint for the trace pairing. They give the same probabilities for the binary answer on every input, and repeated occupied answers are certain after success. Every joint match $\sum_i|\langle g|Q_i|f\rangle|^2$ is symmetric under $f,g$ exchange. None of this changes any preparation phase.

Take first the single block $Q$. Next use positive even numbers and odd numbers as two blocks. The parity operator sends $|f\rangle$ to $|-f\rangle$. Expanding the two squares gives $[J(g,f)+J(g,-f)]/2$. A third instrument resolves every occupation separately. In one mode its result is $p_f p_g\sum_{n\ge1} |g^* f|^{2n}/(n!)^2$. Thus the flag statistics, phase calibration and reciprocity allow inequivalent outputs. The extra records produce mixed conditional outputs on generic coherent inputs. They cannot arise as the pure limiting branches of [45Y](twodimmers-proof.md) with all its hypotheses. Resolving a finer label that could be coherently erased before testing would describe a different instrument.

## One input, no assumption of a linear process

For the occupied result on a fixed $f$ assume only that its wave tests have a common positive operator representative $\rho$ with trace $h$ equal to the observed flag probability. This can be assumed in standard optics or obtained for an allowed conditional preparation under the [36M circuit and marginal assumptions](silent-proof.md). This is additional physics. No Kraus description, purity, or model of the operation on other inputs is required. Put
$$
 b=\langle\Omega|\rho|\Omega\rangle,\qquad d=\langle f|\rho|f\rangle .
$$

First suppose $b=0$. Positivity implies $\rho\Omega=0$ since $\|\sqrt\rho\Omega\|^2=0$. For $q_f>0$ put $v=Q|f\rangle/\sqrt{q_f}$. Then $d=q_f\langle v|\rho|v\rangle\le h q_f$. If $h>0$, equality forces $\rho=h|v\rangle\langle v|$. The complementary diagonal has zero trace and positivity eliminates its off-diagonals. Consequently **all** joint returns are $h J(g,f)/q_f$, agreeing with the ideal projection when $h=q_f$. An ideal pure self-adjoint idempotent record map with unit normalized return gives $d=\|Q_{\rm record}x\|^2=h^2$ in the [45W geometry](branchreturn-proof.md). If its flag is calibrated to $q_f$ and the positive scan and blank assumptions hold, this is exactly the required ceiling. An infinite-dimensional optical system is not automatically covered by the finite-dimensional 45Y theorem.

For $q_g>0$ put $w=Q|g\rangle/\sqrt{q_g}$,
$$
 u=\frac{d}{h q_f},\qquad r=|\langle w|v\rangle|^2=\frac{J(g,f)}{q_g q_f}.
$$
Let $a=\sqrt{ur}$ and $c=\sqrt{(1-u)(1-r)}$. The sharp range at this input is
$$
 (a-c)_+^2\le \frac{\langle g|\rho|g\rangle}{h q_g}\le (a+c)^2 ,
$$
where $l_+=\max(l,0)$. Indeed split $w$ along $v$ and a perpendicular unit vector. The two terms after applying $\sqrt{\rho/h}$ have lengths $a$ and at most $c$, since the entire perpendicular trace is $1-u$. Use the triangle and reverse triangle inequalities. For the upper end take a unit vector with components $\sqrt u,\sqrt{1-u}$ in that plane, choosing phases aligned with $w$. For the lower end oppose the phases and use only as much of the second component as needed, putting any remaining squared norm in a third orthogonal direction. This uses at least three occupied dimensions. Mixtures fill the interval. At $r=1$ the answer is fixed and at $r=0$ it ranges from zero to $1-u$. At $q_g=0$ the joint return is zero. This is the [three-overlap argument](keepwave-protocol.md) on the occupied subspace.

## Leaking blank

If $b>0$ then
$$
 \sqrt d\le\sqrt{p_f b}+\sqrt{q_f\langle v|\rho|v\rangle},\qquad
 L=\frac{(\sqrt d-\sqrt{p_f b})_+^2}{q_f}\le\langle v|\rho|v\rangle\le h-b .
$$
For any unit verifier $g$ the error relative to the pure target is bounded by
$$
 \left|\langle g|\rho|g\rangle-h|\langle g|v\rangle|^2\right|\le \sqrt{h(h-L)} .
$$
For one pure state this follows by diagonalizing the difference of the two rank-one projectors on their span. Its extreme eigenvalues are plus and minus the square root of one minus their squared overlap. Apply convexity of the error and concavity of the square root to a spectral mixture of $\rho/h$. The bound can be loose. The $\sqrt b$ term is real interference, so subtracting a background probability alone can fail. For $h=0$ all joint returns vanish. A blank input $q_f=0$ defines no target.

The measured return fixes the represented output on tested inputs. Inferring an operation on unprobed inputs requires further structure such as bounded linearity and coherent process tomography. This calculation does not explain why the lamp takes one value or why a given amount of action is recorded.
