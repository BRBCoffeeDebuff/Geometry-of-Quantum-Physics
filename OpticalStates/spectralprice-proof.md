# Two-sided spectra, a positive ladder and a uniform error test

[Reader](spectralprice.md) · [Checks](spectralprice-check.md) · [Literature and protocol](spectralprice-protocol.md)

### What is being measured

Let $\Omega=2\pi/\tau$, $\theta=\Omega t$. Write the **column** of an instantaneous periodic unitary $U$ as $x=Ue_1=\sum x_k e^{-ik\theta}$. This fixes the Fourier sign so that positive $k$ raises frequency. A flat input at $L\Omega$ has ideal outgoing amplitudes $a_n=x_{n-L}$ in the signed envelope model $n\in\mathbb Z$. This is a single Fourier mode in periodic quantization. A finite observation of a travelling pulse needs separate linewidth and edge control. Sum over all output paths. With probabilities $\|a_n\|^2$ and $K=n-L$,
$$
\mathbb E|K|=E(x),\qquad \mathbb E K^2=D(x),\qquad
\mathbb E K=\int i x^\dagger x'\,dm .
$$
The first equality is the [disk formula](cheaploop-proof.md). The other two are Parseval. These are prior Fourier and sideband identities. An energy reader would scale $K$ by $\hbar\Omega$ **if** a one-photon interpretation is supplied. Flux-normalized waves give the same fractions. Energy-resolving power meters must divide by output frequency to compare photon flux at distinct positive frequencies. We use no physical negative-energy photon.

Reversing a phase ramp preserves both absolute cost and squared speed while reversing the signed shift. A real rotation has zero signed shift on the signed ladder. A time-dependent phase on an untouched input column can leave this entire experiment invariant while changing what happens for other inputs. The same optical action can also coexist with extra dissipation in the drive. Thus the disk does not compute net heat, require a fixed exchange per trial or account for the whole device.

### A unitary positive-frequency example

Simple compression of the multiplier to $n\ge1$ cannot be unitary unless $U$ is constant. If it is an isometry, then projection after multiplication loses no norm. Applying this to every input at $n=1$ forces $U_k=0$ for $k<0$. Unitarity requires the adjoint compression to be an isometry too, killing the opposite coefficients. This does not exclude a reversible apparatus with other modes, memory or operations that depend on absolute frequency.

Use an **even** $U$ for a concrete completion. The real rotations of [53M](onehump-proof.md), including the unique optimal angle and the trial, admit this choice. Map positive mode $n$ to $\sqrt2\sin(n\theta)$ on $(0,\pi)$ with measure $d\theta/\pi$. These sine waves are a complete orthonormal basis. Multiplication there by $U(\theta)$ is an exact unitary, with output
$$
y_n=x_{n-L}-x_{n+L},\quad n\ge1,
$$
by the sine product identity and evenness. Set other $y_n$ to zero. This generalizes the [known sinusoidal correction](spectralprice-protocol.md) using the sine basis. The transform coordinate is used for construction. To read the physical time gate use the ordinary **complex** temporal amplitudes $\sum y_n e^{-in\theta}$. In particular no standing-wave intensity at the sine coordinate is being measured.

### What survives at a large carrier

Use the same signed space to compare both outputs. With $D=D(x)$,
$$
\|y-a\|^2=\sum_{j\le-L}\|x_j\|^2+\sum_{j>L}\|x_j\|^2\le D/L^2 .
$$
For any one fixed effect $0\le F\le I$ the change of its expectation is at most $\|y-a\|$. This follows by using $F-I/2$ in the difference of two quadratic forms. In particular the [gate bounds](switchgate-proof.md) enlarge by at most $B/L$, at most .0005 for $L\ge1000$ with $B=.5$. This assumes the **original** envelope constraints. The positive-ladder wave need not itself have the same pointwise intensity sum or achieve the same transfer.

For the diagonal multiplier $K=n-L$, $\|Ky\|^2\le2D$. Indeed bound the squared difference by twice the sum of squares and use $|n-L|\le n+L$ on the image terms. The two coefficient ranges have combined weighted sum at most $D$ since $x_{-j}=x_j$ and the second range accounts for the omitted negative tail. Thus for either $A=K$ or $A=|K|$,
$$
|\langle y,Ay\rangle-\langle a,Aa\rangle|
\le(\|Ky\|+\|Ka\|)\|y-a\|\le (1+\sqrt2)D/L.
$$
The disk cost remains an operational estimate of a first absolute moment for this completion. The constants are sufficient. No optimality of the completion is assumed.

### Failure at the second moment

For each fixed column, $\|K(y-a)\|^2\le\sum_{|j|\ge L}j^2\|x_j\|^2\to0$. Uniform convergence on the speed ball fails. Use the pinned real rotation
$$
f_L(\theta)=\frac{\cos(L\theta)-1}{\sqrt2 L}.
$$
Here $D=1/4$. The first-order redirected amplitude has only a constant and the modes $\pm L$, each of the latter having coefficient $1/(2\sqrt2 L)$. The lower moves to the excluded mode zero. The upper at $2L$ remains, giving limiting squared shift $1/8$. To bound all remainders, subtract $(1,f_L)$ from $(\cos f_L,\sin f_L)$. The remainder derivative has norm $O(\|f_L\|_\infty\|f_L'\|_2)=O(1/L)$. The image inequality for $\|Ky\|$ applies linearly to that remainder whether normalized or not. This proves the limiting value. The example changes the control with $L$ and tests the speed ball, with no claim that a fixed optimizer behaves this way.
