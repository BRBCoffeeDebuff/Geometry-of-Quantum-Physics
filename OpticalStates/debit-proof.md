# 38U · Resonant exchange with an unbounded rotor

[Picture](debit.md) · [Prior work and commitments](debit-protocol.md) · [Relative phase](debit-phase.md) · [Numerics and test](debit-check.md)

## Hypotheses and conclusion

Let $P=-i\partial_\theta$ on a periodic planar rotor, $S=e^{i\theta}$, and $a$ a bosonic mode with $N=a^\dagger a$. Use energy $E_0=\hbar^2/(2I)$, time $\hbar/E_0$ and momentum $\hbar$. Match the photon energy $\hbar\omega$ to $E_0$. With rotor initially at zero, apply
$$
H_\phi=P^2+N-g B_\phi,\qquad
B_\phi=e^{i\phi}aS+e^{-i\phi}a^\dagger S^\dagger
$$
for consecutive intervals with specified phases. Switch off before and after. This is an effective interaction with one handed mode. It assumes the linear coupling and ignores other modes, diamagnetic terms, decay and dispersion. It is not a derivation from a charged particle in a cavity.

For $K=3^s$, $s$ a positive integer, set $d=K^2$, $g=K^{-4}$ and $\alpha=\pi/(2\sqrt K)$. Each piece lasts $\tau=\alpha/g$. Start with the list $(0)$. Replace the whole list by three consecutive copies, adding $2\pi/3$ to every phase in the middle copy. Repeat $2s$ times. There are $d$ pieces, one coherent interaction and no intermediate measurement.

* For $1\le n\le K$ the probability of final $(P,N)=(1,n-1)$ tends to one uniformly as $K$ grows. On any successful number-input trial this joint relation is exact, at any strength. On vacuum the forward event is forbidden and the probability of any motion tends to zero.
* On **any fixed** input state the probability of $P=1$ tends to its initial nonvacuum weight. At finite mean number, both mean light energy lost and mean kinetic energy gained tend to that weight in rotor units. Net switch work and even the sum of absolute mean switch energies vanish. The total duration $T=d\alpha/g=(\pi/2)K^{11/2}$ diverges.
* At $n=4K$ the rotor instead returns to rest with probability tending to one. The sequence fails uniformly over unrestricted input numbers. [Even in the limit](debit-phase.md), one cannot replace this operation on superpositions by phase-preserving one-step lowering followed by a free delay.

## Where the payment comes from

Since $[P,S]=S$ and $[N,a]=-a$, $J=P+N$ commutes with every generator. In this note $J$ denotes a conserved angular momentum in rotor units, distinct from the real quarter-turn in earlier notes. On initial number $n$, the invariant basis is
$$
|k;n\rangle=|k\rangle_{\rm rotor}|n-k\rangle_{\rm light},\qquad -\infty<k\le n .
$$
The forward matrix element of $aS$ is $\sqrt{n-k}$. Subtracting the common energy $n$ leaves
$$
H_\phi-n=D-g B_\phi,\qquad D=P(P-1).
$$
Switches preserve $J$ exactly. At the end, the light has lost $k$ quanta if the rotor has momentum $k$. The extra free energy for that pair of final measurements is $k(k-1)$. Thus net mean work from the controls equals $\langle D\rangle\ge0$. This is the free energy difference for a known initial energy and a final projective readout, with no intermediate energy measurements. At detuned frequency ratio $v$ the cost becomes $k^2-vk$. Reversing the helicity replaces $S$ by $S^\dagger$ and reverses the rotor sign.

The sign of each switch follows from the unchanged state at a sudden jump. Turning on costs $-g\langle B_{\rm first}\rangle$, a phase change costs $g\langle B_{\rm old}-B_{\rm new}\rangle$ and turning off costs $g\langle B_{\rm last}\rangle$. A zero net amount can conceal large back-and-forth payments. We bound both below. No apparatus dynamics, peak power guarantee or reset is implied.

## First solve the resonant pair

For $n>0$ project onto $R=\mathrm{span}\{|0;n\rangle,|1;n\rangle\}$. Its motion is a Jaynes–Cummings rotation. One piece has matrix
$$
U=\begin{pmatrix}x&-\bar b\\ b&x\end{pmatrix},
\qquad x=\cos(\alpha\sqrt n),\qquad b=i e^{i\phi}\sin(\alpha\sqrt n).
$$
Adding $\beta=2\pi/3$ to every angle conjugates a whole block by $\mathrm{diag}(1,e^{i\beta})$. If its initial diagonal $x$ is real, multiplication of the three copies gives
$$
x'=x^3,\qquad b'=b(x^2+e^{i\pi/3}).
$$
Indeed the cross term in the diagonal is $-x|b|^2(1+2\cos\beta)=0$. This is the [known error-cubing mechanism](debit-protocol.md). After $d$ pieces the rest amplitude is $x^d$, compared with $\cos(d\alpha\sqrt n)$ for a fixed phase. On $1\le n\le K$, $\cos t\le e^{-t^2/2}$ on $[0,\pi/2]$ by integrating $\tan t\ge t$. Thus
$$
|x|^d\le e^{-\pi^2K/8}.
$$
At $n=4K$ each piece instead gives $-I$. At $n=0$, $R$ consists only of momentum zero and the projected motion is stationary. This projection alone omits spontaneous creation of an extra photon and backward momentum under switching.

## Full-ladder control

On the sector $n$ put $Y=\|D\psi\|$ for a normalized state in the domain. Since $-k\le k(k-1)$,
$$
\|B_\phi\psi\|\le\sqrt{\langle N\rangle}+\sqrt{\langle N+1\rangle}
\le 2\sqrt{n+1+Y}.
$$
This inequality, by scaling and the elementary square-root bound, makes the perturbation infinitesimally $D$-bounded. Kato–Rellich gives a self-adjoint generator on the common domain in each sector, preserved by its unitary group. Equivalently take the orthogonal direct sum over conserved $J$. The full free generator $P^2+N$ also bounds the interaction with relative bound zero. Number sectors here are reached from the specified ready state.

During one constant piece conservation of $\|(D-gB_\phi)\psi\|$ gives, from starting value $Y_0$,
$$
Y-Y_0\le2g\left(\sqrt{n+1+Y}+\sqrt{n+1+Y_0}\right).
$$
Divide by the parenthesis. The square root can grow by at most $2g$ per piece. Starting from rest, even at intermediate times,
$$
Y\le Y_d:=4dg(\sqrt{n+1}+dg).
$$
With $Q=I-R$, $D\ge2Q$ and $\|Q\psi\|\le Y/2$. Hence
$$
0\le W_n=\langle D\rangle\le Y_d^2/2,\qquad
\sum_{\rm jumps}|\langle\Delta H\rangle|\le4dg(\sqrt{n+1}+2dg).
$$
The last inequality counts the two ends once and internal switches twice, using the bound on $B_\phi$. It concerns magnitudes of mean energies, without controlling the fluctuations of a microscopic actuator.

For a single piece starting on any unit vector of $R$ use $Y_1$ in place of $Y_d$. The two outward links have magnitudes at most $g\sqrt{n+1}$ and distinct endpoints. Variation of constants on $R$ bounds the projected error by $g\sqrt{n+1}\,\tau Y_1/2$. The complement has norm at most $Y_1/2$. These errors are orthogonal. Telescoping the propagator products with ideal factors on the right gives a state error bound
$$
\epsilon_n=2dg(\sqrt{n+1}+g)\sqrt{1+\alpha^2(n+1)} .
$$
This estimate compares normalized vectors with known free phase removed. It never projects the actual intermediate state. The probability of failure at $1\le n\le K$ is at most $(e^{-\pi^2K/8}+\epsilon_n)^2$. The error in state norm is $O(K^{-3/2})$ uniformly even through $4K$. For vacuum and $4K$ the probability outside rest is bounded by $\epsilon_n^2$. Truncate upper probability bounds at one.

## Limits and alternatives

At finite mean number the work bounds have integrable majorants independent of $K$ and tend to zero pointwise. For $k\ne0,1$, $|k|,k^2\le2k(k-1)$. Thus signed and squared means differ from the step probability by at most $2W_n$. All diagonal observations above mix number sectors by their initial weights since they commute with $J$. Dominated convergence proves the stated claims, including the probability limit without any moment condition. The Kraus amplitudes for the outgoing light need not be real. The phase calculation uses exactly that extra information.

For comparison, a classical complex wave with occupation $|a|^2$ and canonical rotor obeys $i\dot a=a-g e^{-i(\theta+\phi)}$, $\dot\theta=2P$, $\dot P=-2g\,\mathrm{Im}(a e^{i(\theta+\phi)})$. It conserves $P+|a|^2$ as well. The energy difference $P(P-1)$ now takes negative values between zero and one. The nonnegative gap used in the proof is lost. The classical equations give continuous records and do not define a photon number input, a projection, or the probabilities above. The short quantum derivation used one resonant pair per input. Both the input ladder and the rotor momentum lattice were assumptions.
