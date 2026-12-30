# Harmonic filling with a composition law for action increments

[Reader](equalsteps.md) · [Checks](equalsteps-check.md) · [Literature and protocol](equalsteps-protocol.md)

## Model and two predictions

Adopt the [55F random assignment](litshare-proof.md). A classical triple of nonnegative fractions summing to one is assigned by a uniform injection independently of the triple and the previously prepared meters, with at least four sites. No direct tag or communication. At site $l$ the only input operation is $U_l(t)=\exp(i\pi tG_l)$ before a fixed binary test. We explicitly assume a strongly continuous unitary circle representation, hence integer orders $G_l$ and a fixed phase reference. A fraction of one is half the period. A mere projective return could have a common offset. Equal increments on a line alone do not imply the period.

For the marginal $\rho_l$ of each meter let $w_k=E_l\operatorname{tr}(\rho_l\Pi_{l,k})$, using a uniformly sampled site and its order projections. The harmonic disk cost of $U_l(t)$ on a purification averaged over $l$, and the reference interference amplitude, are respectively

$$
B=\sum_k |k|w_k,\qquad C(t)=\sum_k w_k e^{i\pi kt}.
$$

Indeed the Fourier vectors are the orthogonal order components of that purification. This is the [usual disk identity](halfprice-proof.md) in the normalized convention, not a physical amount of action. Assume $B$ finite. Let $p$ be the probability of anything but one report on the active triple and $L$ the fraction at the reporting site, scored zero on failure. Put $R=p+\sqrt{6p(1-p)}$. Then

$$
\boxed{\quad 2B\ge1-R,\qquad E(1-L)^2\le 2B-1+2R,\qquad
1-B\le\operatorname{Re} C(1/2)\le B+R .\quad}
$$

At $p=0$, $B=1/2$ forces $L=1$ almost surely, $w_0=1/2$, $w_1+w_{-1}=1/2$, and $\operatorname{Re}C(t)=\cos^2(\pi t/2)$ at **every** setting. An equal superposition of orders zero and one with projection onto its full-input state attains the minimum on a uniformly assigned whole deposit.

## Reduction to a binary distinction with unknown inputs

Choose a uniform unused spare, conditional on assignment and division. Condition further on the original triple answers. Use $\beta$ and $m$ for the mean absolute order and the probability of nonzero order of that conditional spare. Averaging without selection gives $E\beta=B$, $Em=1-w_0$ by locality. For each slot $i$ let $e_i$ be the conditional failure probability when the spare replaces it. Each averages to $p$ by uniform assignment. See [55F](litshare-proof.md) for why the alternative tests can be evaluated without a simultaneous readout of incompatible observables.

On a unique report in slot $j$, take the closest other input $k$ and let $d=|x_j-x_k|$. With $r=\sqrt{e_j}+\sqrt{e_k}$ the two responses have conditional overlap $c(d)$ of magnitude at most $r$ by [55G](sparefringe-proof.md). Define $r=0$ on failure. Cauchy–Schwarz gives $Er\le\sqrt{6p(1-p)}$. On successes,

$$
1-r\le 1-\operatorname{Re}c(d)=\sum_n w^{\rm cond}_n(1-\cos(\pi nd))\le2m\le2\beta .
$$

Therefore $2(1-w_0)\ge1-R$. Equality at the minimum price allows no order of magnitude greater than one. At the half setting $1-\cos(\pi n/2)\le |n|$, giving the lower interference bound. Also $w_1+w_{-1}\ge2(1-w_0)-B$ by charging higher orders at least two. Their first-order contribution to the real overlap vanishes at $1/2$, so $\operatorname{Re}C(1/2)\le1-(w_1+w_{-1})\le R+B$.

## Why the amount follows

On any successful launch, for **each** integer $n$,

$$
[1+(1-L)^2]\,[1-\cos(\pi nd)]\le 2|n|.
$$

This is immediate at $n=0$ and for $|n|\ge2$. At $|n|=1$ and $d\le1/2$ each factor is at most two and one respectively. For $d>1/2$ both other amounts must be smaller, since two amounts above $1/2$ are impossible and one must be within $1/2$ of any small reporting amount. Thus $d\le L$. Now $(1+\cos(\pi d))/(1-\cos(\pi d))=\tan^2(\pi(1-d)/2)\ge(1-L)^2$. This proves the inequality.

Average first over the conditional spectrum. Then $2\beta\ge1+(1-L)^2-2r$ on success. Integrate and include the failures at $L=0$ to get the second boxed inequality. This uses only the original preparation's average price. Sharpness at positive error is open.

## Known two-input prices and the meaning of the period

For two equal dark inputs and one isolated reporting input at separation $d$, exact discrimination requires

$$
B\ge\left[\max_{n\ge1}\frac{1-\cos(\pi nd)}n\right]^{-1}.
$$

Indeed at zero error the two identical inputs cannot carry the unique flag. The overlap bound is then zero on every conditional state. This is the familiar two-phase resource calculation, see [prior work](equalsteps-protocol.md). Whenever a maximizing order has nonpositive cosine, put total weight $1/(1-\cos(\pi nd))$ equally at $\pm n$ and the rest at zero. The two states are orthogonal, so projection onto the isolated response suffices. For $d=.7$, $n=1$ wins because its benefit exceeds one and higher orders have benefit at most one. This gives $0.62980809$. At $d=.5$ one can even light an empty site on $(0,.5,.5)$ at cost one. This latter design fails a separate vacuum-dark test.

Remove the period and give the additive generator $H$ continuous real frequencies in radians per unit action. A full action $A$ produces $e^{iAH}$. The analogous dimensionless price $B'=A\,E_l\operatorname{tr}(\rho_l|H|)$ has no automatic disk interpretation. By [Chau's inequality](equalsteps-protocol.md), or the scalar bound $1-\cos u\le c|u|$ with $c=\max_{u>0}(1-\cos u)/u$, perfect reports require $1\le cd\,\beta'$ in each successful conditional sector. Here $c=0.72461135\ldots$, obtained at the first positive solution of $\tan(u/2)=u$ in $(0,\pi)$. The derivative changes sign there, and $2/\pi<c$ bounds all later lobes. Thus $B'\ge1/c$, with equality only at $d=1$ almost surely. Weights $1/[2(1-\cos u)]$ at each of $\pm u/A$ and the rest at zero attain it. This is a distinct cost and calibration. Rescaling $A$ and inversely rescaling $H$ leaves the responses unchanged. A scalar generator shift can change the price without changing isolated lamp probabilities.

## A full wave still leaves two possible meters

Take the same pure orbit in three dimensions for both devices,

$$
\psi(t)=(e^{-i\pi t}/2,\ 1/\sqrt2,\ e^{i\pi t}/2).
$$

The endpoint states are orthogonal. Both $P=|\psi(1)\rangle\langle\psi(1)|$ and $Q=I-|\psi(0)\rangle\langle\psi(0)|$ give exact empty and full flags. Their respective answers at $t$ have probabilities $\sin^4(\pi t/2)$ and $1-\cos^4(\pi t/2)$. They agree on the entire **premeasurement** wave and all coherent overlap measurements, but give $1/4$ and $3/4$ at half. This disproves a unique readout from the surface even with fixed phase and exact minimum. The ordinary projective rule gives both predictions immediately. It was used throughout the proof.
