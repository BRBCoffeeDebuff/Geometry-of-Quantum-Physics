# From three signed settings to a coherent path and one mark

[Reader](threephases.md) · [Checks](threephases-check.md) · [Literature and protocol](threephases-protocol.md)

## Assumptions and observable claim

Use an arbitrary prepared state, purified to a vector $\psi$ if necessary. On its Hilbert space suppose the calibrated simultaneous settings act as

$$
U(\theta)=\exp(i\sum_{j=0}^2\theta_j A_j),\qquad A_j\ge0,\qquad \sum_j A_j=I.
$$

The operators act trivially on a purifying spectator. Individual $2\pi$ periodicity, integer occupation and commutativity are **not** assumed. The normalization applies to operators, including their phases, not just to the prepared ray. For noncommuting controls the sum in one exponential is essential. Use the [late word](lateword-proof.md) with $s_j=(b+jh)\bmod3$ represented by $-1,0,1$, and angles $\theta_j=2\pi s_j/3$. Choose $h,b$ independently uniformly, with no other message. Let $p$ be the unconditional error probability of any one fixed measurement guessing $h$.

On independent launches prepare three blank qubits in equal plus states. In control branch $b\in\{0,1\}^3$ apply $U(\pi b)$ to the same preparation, coherently and without changing the branch phase convention. Here $b$ is a binary string, distinct from the earlier trit. Read the qubits in their plus/minus bases. Let $q$ be the probability of **other than one minus**. With the same operators in the two tests,

$$
\boxed{q\le \Delta=\sum_i\langle A_i-A_i^2\rangle_\psi\le\frac{\sqrt{408p}}9.}
$$

Cap probability bounds at one. At $p=0$ the prepared state generates precisely a balanced three-dimensional orbit under these controls. All further phases, including arbitrary sequential ones on that orbit, have the usual single-excitation response. The result says nothing about subspaces never reached by this experiment.

## Why the edges matter

Write $\alpha=2\pi/3$ and $D=A_i-A_j$ for each cyclic pair. $-I\le D\le I$. The three words of slope zero prepare $\psi$ up to phase. The other six prepare $e^{\pm i\alpha D}\psi$ over the three choices of pair. For a fixed pair these three states have different labels. At zero error they must be mutually orthogonal. Thus with $x=\cos(\alpha D)$ the moments satisfy $\langle x\rangle=0$, $\langle x^2\rangle=1/2$ by the double-angle identity. On $[-1/2,1]$, $(1-x)(x+1/2)\ge0$ and its expectation is zero. Only the endpoints occur. Hence $D$ on this preparation has spectral support $-1,0,1$, equally weighted by the complex overlap at the first step. This is the three-state [bandwidth result](threephases-scope.md), with an elementary proof.

For a robust version use the scalar inequality

$$
t^2\ge\tfrac49(1-\cos(\alpha t))^2\qquad (|t|\le1).
$$

Indeed $(1-\cos z)/z$ increases up to $\alpha$ since $\tan(z/2)\le z$ there, by convexity of tangent and $\tan(\pi/3)=\sqrt3<\alpha$. Functional calculus gives

$$
\langle D^2\rangle\ge\tfrac23-\tfrac89 \operatorname{Re}\langle e^{i\alpha D}\rangle
+\tfrac29\operatorname{Re}\langle e^{2i\alpha D}\rangle .
$$

Let $e_0,e_+,e_-$ be the mean error within each of the three labels and put $u=\sqrt{e_0}$ and $v=(\sqrt{e_+}+\sqrt{e_-})/2$. The absolute overlap of any two states with different labels is at most the sum of their individual square-root errors. Insert the effect for the first label and its complement, then use Cauchy–Schwarz. The mean absolute first-step overlap over the three pairs is at most $u+v$ by averaging the two signs. The mean absolute second-step overlap is at most $2v$. Since $u^2+2v^2\le3p$ and

$$
\sum_{\rm cyclic}(A_i-A_j)^2=3\sum_i A_i^2-I,
$$

averaging the scalar inequality gives $\Delta\le(8u+12v)/9\le\sqrt{408p}/9$. The operator identity retains both cross orders. It needs no joint spectrum.

## Recovering all further phases at zero error

Since each $A_i(I-A_i)$ is positive, at $\Delta=0$ we have $A_i^2\psi=A_i\psi$. The vectors $v_i=A_i\psi$ sum to $\psi$ and each satisfies $A_i v_i=v_i$. Positivity and normalization imply $A_j v_i=0$ for $j\ne i$. Thus the $v_i$ are mutually orthogonal, and all controls act on their span as three distinct coordinate projections. Orthogonality to a nonconstant word requires the convex sum of the three cube roots of unity with weights $\|v_i\|^2$ to vanish. The weights are all $1/3$.

Consequently $U(\theta)\psi=\sum_i e^{i\theta_i}v_i$. The calibration states for the three labels form an orthonormal Fourier basis of this span. Each measurement effect is identity on its successful basis direction and annihilates the other two. Thus the **same unknown reader** for any fresh phase vector has probabilities

$$
P(h\mid\theta)=\left|\frac13\sum_{j=0}^2 e^{i(\theta_j-2\pi hj/3)}\right|^2 .
$$

For a mixed signal this is a statement on the purified cyclic span with a spectator. It does not bound the physical dimension of the device by three.

## A genuinely different measurement

The eight branches before reading the marks are the vector-valued function $F(b)=U(\pi b)\psi$ with uniform binary measure. The amplitudes after the final Hadamard rotations are its Walsh coefficients. Compare $Y(b)=\sum_j(-1)^{b_j}A_j\psi$, whose only coefficients are singletons. Orthogonal projection and Parseval give $q\le E_b\|F(b)-Y(b)\|^2$. The all-zero and all-one settings agree exactly. For a string containing only bit $j$ and for its complement the squared error is

$$
\left\|[e^{i\pi A_j}-(I-2A_j)]\psi\right\|^2\le4\langle A_j(I-A_j)\rangle.
$$

Indeed on $0\le t\le1$, $(1-2t)\cos(\pi t)\ge(1-2t)^2$ by the chord inequality on either half. Expand the norm pointwise. Each such cost occurs twice among eight controls. This proves $q\le\Delta$. At zero error each singleton has probability $1/3$.

## Controls that break the conclusion

Let $P_i$ be the usual arm projectors. $A_i=I+P_i$ adds a common phase to **every** setting and so preserves every uncontrolled phase-reading probability, even away from the nine words. But the binary control adds $(-1)^{\sum b_i}$ and complements the marks. Two now report. This fails the total calibration. With $A_i=P_i+3(P_{i+1}-P_{i-1})$ and indices modulo three, the sum is still identity but positivity fails. All signed thirds of a turn look the same as before, while the odd integer orders give three reports. Conversely a dephased mixture of arm eigenstates has no phase information, though it can give one mark. A fixed classical wave with the three complex amplitudes has the same Fourier intensity ratios. The conversion to one binary record used a specific coherent quantum instrument.
