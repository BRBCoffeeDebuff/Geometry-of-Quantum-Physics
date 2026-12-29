# 38Z · One periodic harmonic, continuous momentum

[Reader](unwrapped.md) · [Prior work and scope](unwrapped-protocol.md) · [Numerical checks](unwrapped-check.md)

## What repeats

Use [38U](debit-proof.md) units. Momentum is in $\hbar$, energy in $E_0=\hbar^2/(2I)$ and time in $\hbar/E_0$. Put $P=-i\partial_\theta$ on the line with optical annihilator $a$ and number operator $N=a^\dagger a$. During a rectangular pulse take

$$
H=P^2+N-g(a e^{i\theta}+a^\dagger e^{-i\theta}),\qquad
0<g\le 1/8,\qquad T=\alpha/g,\quad \alpha=\pi/2 .
$$

The initial photon number is one. The initial momentum amplitude is supported on $B=[-1/4,1/4]$. First work at a given momentum $q$ in that band. The conserved $P+N$ gives the basis $(q+k,1-k)$, $k\in\mathbb Z$, $k\le1$, ordered by increasing momentum. The exchange to the next site is $-g\sqrt{1-k}$. Subtract the common energy $1+q^2$ to get the diagonal

$$
D_q(k)=k(k-1)+2qk.
$$

Hence every event with final photon number zero has momentum $q+1\in[3/4,5/4]$. This is a statement about support and the calibrated initial packet. It needs no sharp initial measurement of momentum. The kinetic energy gain for this component is $1+2q$. There is an energy mismatch $2q$ relative to the light. With a sudden on and off, the **mean** external work over all records is $\langle D_q\rangle_T$, the negative of the final interaction energy just before switching off. Individual energy changes are defined using initial and final bare energies. Within the starting band an initial resolution of $q$ leaves these energy statistics unchanged. A second harmonic would change the exchange rule.

Translation by $2\pi$ on the line acts in momentum space by $e^{\pm 2\pi iP}$. Split momentum uniquely into $k+q$, $q\in[-1/2,1/2)$. Regrouping the norm gives the direct integral of integer ladders with measure $dq$. In each ladder the compact rotor has kinetic momentum $-i\partial_\varphi+q$ on periodic states. Any bounded operator commuting with the translation commutes with all its spectral projections and acts separately at each $q$. The evolution above has this property. So do products of such operations, including the Kraus operators of a record-by-record protocol when each commutes. Taking the final squared norms integrates sector probabilities with weight $|\psi(q)|^2dq$. The same distributions follow from preparing compact rotors with these classical offsets held fixed throughout a run. The meter must read **kinetic** momentum $k+q$ in both models. Reading the bare integer, coupling different offsets, or sensing position on the line changes the experiment. This proof uses the usual quasimomentum decomposition and makes no universal identification of the two spaces.

## Uniform control of the signed ladder

Write $H'=D_q-gB_1$ for the shifted Hamiltonian, $z(0)=|0\rangle$ and $Y=\|D_qz(t)\|$. The two weighted shifts in $B_1$ have combined norm on any unit vector at most $2\sqrt{2+Y}$ since $-k\le |D_q(k)|$. This gives relative bound zero, so $H'$ is self-adjoint on the diagonal domain. The evolution preserves this domain and $\|H'z(t)\|=\sqrt3g$. Consequently

$$
Y\le g(\sqrt3+2\sqrt{2+Y})\quad\Longrightarrow\quad Y\le6g .
$$

At $Y=6g$ the right hand side is smaller and its slope is below one. For $k\le-1$ the diagonal is at least $3/2$. Thus the norm outside the pair $k=0,1$ is at most $4g$. Also $2|q||z_1|\le6g$. In particular the success probability $p_g(q)$ satisfies the all-time bound $\min(1,9g^2/q^2)$ with value one used as the bound at zero.

On the pair the matrix has diagonal $0,2q$ and off-diagonal $-g$. Its coupling to the complement has norm $\sqrt2 g$. Variation of constants bounds the pair amplitude error at $T$ by $4\sqrt2\alpha g$. The full norm error including the complement is at most $Cg$ with $C=4\sqrt{1+2\alpha^2}$. Diagonalizing just this pair gives the ideal probability

$$
h(u)=\frac{\sin^2(\alpha\sqrt{1+u^2})}{1+u^2},\qquad u=q/g.
$$

Both success and failure **square roots** differ from their pair values by at most $Cg$, also after averaging probabilities over an arbitrary offset law $\mu$ by the triangle inequality in $L^2(\mu)$. The estimate is intended for small $g$.

## What survives in the limit

Let $P_g=\int p_g\,d\mu$. For fixed $\mu$, dominated convergence gives $P_g\to\mu(\{0\})$. An ordinary normalizable line state has no atom there. A half-weight atom is possible in a classical ensemble of offset rotors. For a bounded density $f$ continuous at zero, rescale $q=gu$. Domination by $\|f\|_\infty\min(1,9/u^2)$ gives

$$
P_g/g\ \longrightarrow\ f(0)\int_{\mathbb R}h(u)\,du
\ \simeq\ 2.11668938535 f(0).
$$

Allow the preparation to depend on $g$. Then $P_g\to1$ **if and only if** $q/g\to0$ in probability. Sufficiency uses bounded continuity of $h$, necessity uses $1-h(u)\ge u^2/(1+u^2)$. This is concentration in a shrinking band. A small fraction of outliers can spoil a variance-based converse.

## The price in length

For a pure line packet of finite phase variance let $\sigma_\theta$ be the standard deviation of $\theta=i\partial_q$ and define $R=g\sigma_\theta$ (local notation only). Finite variance means the extended amplitude is in $H^1(\mathbb R)$ and vanishes at the two band edges. Set $E=\langle u^2/(1+u^2)\rangle$. Apply the ordinary uncertainty inequality to $\theta$ and $F(q)=q/(1+u^2)$. Integration by parts gives the same result. We have $\langle F^2\rangle\le g^2 E$ and

$$
F'=\frac{1-u^2}{(1+u^2)^2}\ge1-\frac{3u^2}{1+u^2}.
$$

Thus $2R\sqrt E\ge1-3E$. Solve the quadratic and use the failure amplitude estimate to obtain

$$
\sqrt{1-P_g}\ \ge\ \frac{1}{\sqrt{R^2+3}+R}-Cg.
$$

In particular unit success in the limit forces $R\to\infty$. In the regime $gR\to0$, any such family satisfies $\liminf R\sqrt{1-P_g}\ge 1/2$. No claim of this constant outside that regime follows here.

The leading constant is attainable. On $B$ take $\psi_g(q)$ proportional to $\cos(2\pi q)\exp[-q^2/(4g^3)]$, zero elsewhere. Changing variable to $q/g^{3/2}$ gives a limiting unit normal density with all moments converging by Gaussian domination. Differentiation gives $\sigma_\theta\sim1/(2g^{3/2})$ from the Gaussian term, with the differentiated cosine lower order. Since $1-h(u)=u^2+O(u^4)$ and the scaled fourth moment is bounded, ideal failure is asymptotic to $g$. The $O(g)$ amplitude error is smaller than $\sqrt g$. Hence $R\sqrt{1-P_g}\to1/2$ for the full ladder.

This cost pertains to a specified pulse family. It cannot settle the cost of arbitrary controls. All arguments use quantum kinematics, an input number state and a given interaction.
