# From two averaged probabilities to fixed-time control

[Reader](randomdial.md) · [Checks](randomdial-check.md) · [Literature and protocol](randomdial-protocol.md)

## Model

Let $U_i(t)=e^{itH_i}$ be three strongly continuous unitary groups on a common Hilbert space, acting on a unit $\psi$ that can include a purification. No common eigenbasis, bounded generators or period is required. Physical duration is $t/\Omega$ for calibrated reference angular frequency $\Omega$. The sign is fixed by convention and reference. Use uniform $t,s$ in $[0,2\pi]$, independently unless specified. Set $A_i(t)=U_i(t)-I$, $w(t)=e^{it}-1$.

* Coherently compare the three alternatives at the **same** $t$ with reference branches $-2I,-e^{it}I$. Weights $1,1,1,2,1$ divided by six, with signs and phase on recombination, give the selected amplitude $d(t)/6$, where $d(t)=(\sum_i A_i(t)-w(t)I)\psi$. Measure $Z=E\|d(t)\|^2/36$.
* Measure the two-minus probability $p_{ij}=E\|A_j(s)A_i(t)\psi\|^2/16$ with fresh plus qubits controlling distinct arms $i$ then $j$. Choose the order uniformly over all six. Write $M=\sum_{i\ne j}p_{ij}/6$.
* On fresh launches each of three plus qubits controls its arm at $\pi$ once, in any fixed order. Read in the plus/minus basis and let $q$ count anything other than one minus.

Then

$$
\boxed{\sqrt q\le36\sqrt Z+42\sqrt M.}
$$

The zero case fixes the entire sequential response on the generated input space. Unlike [55P](steporder-proof.md), the tests specify a positive orientation and require a clock law. Negative times are not used in the apparatus.

## Extracting the three pieces

Let $D=6\sqrt Z$, use root mean square norms over the displayed time variable, and define

$$
B_i=\tfrac12 E_s\,\overline{w(s)} A_i(s),\quad
v_i=B_i\psi,\quad c_{ji}=2\sqrt{2p_{ij}} .
$$

These strong integrals of bounded operators require no generator domains. Since $E|w|^2=2$, Cauchy–Schwarz gives $\|B_i\|\le\sqrt2$ and

$$
z=\|\psi-\sum v_i\|\le D/\sqrt2,\qquad
\|A_j(t)v_i\|_{L^2_t}\le c_{ji}\quad (j\ne i).
$$

The first estimate integrates the reference residual against the same weight. The second integrates the first step of a pair. For the matching arm use only that $B_j$ commutes with its own group. Then

$$
(U_j(t)-e^{it}I)v_j=B_j d(t)-\sum_{i\ne j} B_j A_i(t)\psi .
$$

The root mean square norm is at most $\sqrt2 D+\sum_{i\ne j}c_{ji}$ by integrating the **second** step of a pair. No interchange of different arm operations is made.

## From average to any one duration

For a unitary group and real $a$, at $|\tau|\le2\pi$,

$$
\|(U(\tau)-e^{ia\tau}I)v\|^2\le
3 E_t\|(U(t)-e^{iat}I)v\|^2 .
$$

Indeed at spectral frequency $x$ put $y=2\pi |x-a|$. If $y\le\pi$, concavity of sine over the half-angle gives $1-\cos(uy)\ge u^2(1-\cos y)$ for $0\le u\le1$. Integrating yields the factor three by monotonicity. If $y\ge\pi$, $1-\sin(y)/y\ge1-1/\pi>2/3$ while the left cosine difference is at most two. Integrate over the spectral measure. The constant three is approached near zero detuning at a full cycle.

## The prediction

At zero error each $v_i$ follows its own phase and is fixed by both other groups for the entire interval, hence for all real times by composition. The pieces are orthogonal by their different eigenphases. They sum to $\psi$ and span exactly the cyclic subspace since $v_i=(I-U_i(\pi))\psi/2$. Arbitrary sequential settings there give $\sum_i e^{it_i}v_i$ for accumulated times $t_i$. The three marks have respective probabilities $\|v_i\|^2$. Their weights are not fixed by the nulls. If a common reader also perfectly distinguishes the three phase gradients of [55K](lateword.md), orthogonality forces the three weights to equal $1/3$ and the Fourier projections on this space follow.

For errors set $L_j=\sqrt2 D+2\sum_{i\ne j}c_{ji}$. For a single use of each arm, replace the input by the three pieces at cost $z$ and compare each update against rotating just its own piece. The other pieces carry only scalar phases in the comparison. Unitarity and the fixed-duration estimate bound the output vector distance to $\sum_i e^{it_i}v_i$ by

$$
z+\sqrt3\sum_j L_j\le
6(1/\sqrt2+3\sqrt6)\sqrt Z+24\sqrt6\sqrt M
$$

for all three durations in the interval. This compares vectors even if the comparison vector has imperfect normalization. With a separate plus control each update is applied in only half of the computational branches. Its error in the whole state is therefore bounded by $\sqrt{3/2}L_j$. At $\pi$ the comparison wave lies in the one-minus sector. Projection off that sector gives

$$
\sqrt q\le z+\sqrt{3/2}\sum_j L_j
\le 6(1/\sqrt2+3\sqrt3)\sqrt Z+24\sqrt3\sqrt M .
$$

This proves the rounded claim. No simultaneous drive or dimension-independent estimate on inaccessible inputs follows.

## Missing premises

For a dial of $n$ equal settings, rates $1+kn$ pass exactly for every integer $k$. For a continuous rate-one model with disjoint arm projectors $P_i$, replace $U_i(t)$ by $\exp(if(t)P_i)$ with $f(t)=t+\pi b((t-\pi)/h)$ and $b(y)=\exp(1-1/(1-y^2))$ on $|y|<1$, zero elsewhere. For $0<h<\pi$, $M=0$, $Z\le h/(9\pi)$ and $q=1$. This smooth drive violates composition. It disproves a fixed-time conclusion from averages if the time law is dropped.
