# 59P · A sharp sixth root for a mean order on the record

[Reader](ringarrival.md) · [Checks](ringarrival-check.md) · [Literature and protocol](ringarrival-protocol.md)

### Assumptions and geometry

Use a single period $0\le t<L$ with a fixed cut and uniform path prior. Require the [59L](firstlabel-proof.md) interruption constraint with exact first marks and balanced terminal masses $q/m$ per label. Let the marked subdensities be
$$
r_i(t)=\|\psi_i(t)\|^2,\qquad
\psi_i=L^{-1/2}\sum_{k\ge0} c_{ik}e^{2\pi i kt/L},\qquad
\sum_{ik}\|c_{ik}\|^2=q,\quad G=\sum_{ik}k\|c_{ik}\|^2<\infty .
$$
Vectors allow degeneracy and mixtures. Silence has probability $1-q$. Reversing all Fourier signs and conjugating is equivalent. This is a cyclic time coordinate, with no claim of a positive-frequency pulse vanishing outside a finite interval.

The harmonic extension of $\sqrt L\psi_i$ to the disk multiplies order $k$ by radius to power $k$. Integration of its squared gradient over the disk divided by $2\pi$ gives $k\|c_{ik}\|^2$ for each term by angular orthogonality. This filling minimizes the integral by orthogonality to zero-trace variations. The [51N inverse formula](edgeclock-proof.md) can already price a prescribed profile after dividing by its mass and restoring that factor at the end. In the conventional covariant model with energy spacing $2\pi\hbar/L$, $G$ multiplied by that spacing prices the marked amplitudes. Additional silent excitations and preparation work may cost more. A common carrier shift by $j$ adds $jq$ without changing a single time probability.

### Bound

Write $f_i=r_i-\sum_j r_j/m$, $V=\frac12\sum\|f_i\|_1$ and $\eta=L^{-1}\int_0^L e_U(t)\,dt$. The primitives from zero match at the seam. By [59M](timeblur-proof.md) their half-summed absolute integrals are at most $A\le L\sqrt\eta$. Average on the circle over $[-h,h]$. The averaged densities are differences of translated primitives divided by $2h$, giving discrepancy at most $A/h$ for any $h>0$ including wraps.

Let $\Delta_u$ denote a circular translation minus identity. Parseval and $|1-e^{ix}|^2\le 2|x|$ give $\sum\|\Delta_u\psi_i\|_2^2\le4\pi G|u|/L$. By Cauchy–Schwarz
$$
\tfrac12\sum\|\Delta_u f_i\|_1\le\sum\|\Delta_u r_i\|_1
\le 2\sqrt{q\sum\|\Delta_u\psi_i\|_2^2}.
$$
Average this cost and optimize with $x=h/L$ to obtain
$$
V\le\inf_{x>0}\{\sqrt\eta/x+(8/3)\sqrt{\pi qGx}\}
=3(4\sqrt{\pi qG}/3)^{2/3}\eta^{1/6}.
$$
Also $V\le q(1-1/m)$. The power bound can be loose at useful sample sizes. At zero budget, the balanced laws are constant and identical.

### Matching family and realizability

Set $m=2,\ L=1,\ 0<q<1$. Take $\psi_\pm=\sqrt{q/[2(1+a^2)]}(1\pm a e^{2\pi i nt})$, $v=2a/(1+a^2)$. Then
$$
G=qna^2/(1+a^2),\qquad r_\pm=\tfrac q2(1\pm v\cos 2\pi nt),\qquad V=qv/\pi .
$$
These densities are attainable by a causal diagonal monitor. On a definite path use survival $s_\pm=1-2\int_0^t r_\pm=S\mp d$, with $S=1-qt$ and $d=qv\sin(2\pi nt)/(2\pi n)$. The rate $2r_\pm/s_\pm$ is finite since $s_\pm\ge1-q$. Use aligned unresolved amplitudes $\sqrt{s_\pm}$, as in [59N](rotatingdrive-proof.md). The miss is
$$
e_U=\tfrac12(S-\sqrt{S^2-d^2}),\qquad
\frac{n^2\eta}{v^2}\longrightarrow \frac{-q\log(1-q)}{32\pi^2}
$$
by a uniform quadratic expansion and averaging $\sin^2$. For $a=n^{-1/2}$, $G\le q$, $\eta$ scales as $n^{-3}$ and $V$ as $n^{-1/2}$. No larger power of $\eta$ works uniformly in this class. Fixed nonzero $a$ instead gives growing $G$ and constant discrepancy. This proves sharpness for a constraint on the **law**. A physical realization charging only that amount for the entire monitor has not been shown.
