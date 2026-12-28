# 27Z · Sharp excursion and exposure bounds for a diagonal sign operation

[Picture](winding.md) · [Prior art](winding-protocol.md) · [Experimental conditions](winding-test.md)

## Domain and observables

Use the [four-level encoder of 27Y](ticker-proof.md) with known phases and weights $r_f$. The label is $s$, and $f$ indexes its four branches, each carried by three symbols $z_i=f\oplus U_i s$. At time $t\in[0,\tau]$ each output $i$ applies diagonal phases $e^{ih_i(z,t)}$. Take continuous real lifts starting at zero, so the row phase matrix is
$$
 \phi_{sf}(t)=\sum_i h_i(f\oplus U_i s,t).
$$
The convention here is the actual angle of the complex multiplier, with its sign included. For the clock in 27Y this is minus the integrated dimensionless frequency. There are no unobserved controls on $f$, mixing of symbols, recovery operations or changes of projector during a trial. Row sums and column sums all equal $\sum_{i,z}h_i(z,t)$. Factor out the common phase if desired.

Conversely every real matrix with common row and column sums is implementable. The constant and the three independent zero-mean functions of each of the three symbols give $1+3\cdot3=10$ mutually orthogonal directions using a sign basis. Every pair of symbols occurs once as $(s,f)$ varies. This space is contained in the constant plus the space of doubly centered $4\times4$ matrices, also of dimension $1+3^2=10$. The resulting right inverse is linear and preserves continuity. Thus the constructions below describe independent physical controls.

The required final operation is $-i\chi(s)$ up to one overall phase, where $\chi=(1,-1,1,-1)$. Only the endpoint is prescribed. Let $P=VV^\dagger$ denote the original four-dimensional encoded subspace in the lab frame. Each of its four columns has disjoint basis support. Hence for input $s$ the probability outside $P$ is exactly
$$
 L_s(t)=1-\left|\sum_f r_f e^{i\phi_{sf}(t)}\right|^2
       =4\sum_{f<g}r_f r_g\sin^2\!\frac{\phi_{sf}(t)-\phi_{sg}(t)}2 .
$$
The complete mixed logical input has loss $\sum_s L_s/4$. A coherent logical superposition also has loss equal to the population-weighted sum, so a label attains the worst case. The whole-space test is independent of the intended phase between labels at intermediate times.

Write $p_S=\sum_{f\in S}r_f$ and $w_k=\min_{|S|=k}p_S(1-p_S)$ for $k=1,2$. Define
$$
 K=\max_{s,t}L_s(t),\qquad
 \bar L=\frac{1}{4\tau}\sum_s\int_0^\tau L_s(t)\,dt.
$$
For the integral theorem assume absolute continuity and
$$
 |\dot\phi_{sf}-\dot\phi_{sg}|\le B
$$
almost everywhere for all $s,f,g$. This caps the relative angular speed *within each input* in radians per second. A bound on the sum of the three instantaneous local spectral widths divided by $\hbar$ suffices, but may be stricter. The optimizing paths need only meet the stated relative cap.

## The two sharp results

For continuous paths the minimum $K$ is $4w_1$. With the speed bound, for $B\tau\ge 2\pi$ the two separate optima are
$$
 \boxed{K_{\min}=4w_1,\qquad \bar L_{\min}=\frac{\pi}{B\tau}\min(4w_1,2w_2).}
$$
At full support no exact path exists for $B\tau<2\pi$. A missing weight removes the positive obstruction. There is no general claim for local Hamiltonians that mix the four modes. The diagonal restriction is essential to the argument.

### Why an entire turn appears

Take all weights positive. For each component at the endpoint,
$$
 \phi_{sf}(\tau)=\gamma-\frac{\pi}{2}\chi(s)+2\pi n_{sf},\qquad n_{sf}\in\mathbb Z.
$$
The four phase sums are equal as real numbers. Hence the integer row totals $N_s=\sum_f n_{sf}$ are the same within each sign group and differ by 2 between groups. They cannot all be multiples of 4. Some row must have at least two different integers. Its corresponding relative angle travels from 0 to a nonzero multiple of $2\pi$. This proves the speed requirement and forces an odd multiple of $\pi$ at an intermediate point even on nonmonotone paths.

At that instant the two opposite components contribute a vector of length $|r_f-r_g|$. Including the other two gives overlap at most $1-2\min(r_f,r_g)\le1-2r_{\min}$. The resulting loss is at least $4r_{\min}(1-r_{\min})=4w_1$. The last equality holds since each $r_f$ lies in $[r_{\min},1-r_{\min}]$. This recovers the equal-weight four-arrow value associated with [Khoury et al., Eq. (11)](https://arxiv.org/pdf/1711.01890#page=2) but uses the common row sums to force a relative turn across labels.

### Why random stopping has a floor

For a relative angle $x(t)$ ending at $2\pi m$,
$$
 B\int_0^\tau\sin^2(x/2)\,dt
 \ \ge\ \left|\int_0^\tau\sin^2(x/2)\dot x\,dt\right|
 \ =\pi|m|.
$$
The antiderivative is $(x-\sin x)/2$. For each integer row $n$ define
$$
 C(n)=\sum_{f<g}r_fr_g|n_f-n_g|.
$$
Subtract a common integer so $\min n=0$. Each level $j=1,\ldots,\max n$ contributes the weight $p_S(1-p_S)$ of the cut $S=\{f:n_f\ge j\}$, since each pair is separated at exactly $|n_f-n_g|$ levels. The sum of the cut sizes equals $\sum n_f$ after the shift. Its residue modulo 4 is unchanged. Therefore

| Total mod 4 | Least possible $C$ | Reason |
|---:|---:|---|
| 0 | 0 | Constant row |
| 1 or 3 | $w_1$ | At least one odd cut. A singleton or its complement suffices. |
| 2 | $\min(w_2,2w_1)$ | One pair cut or at least two odd cuts. The same singleton may occur twice. |

Two rows of each sign differ in total from those of the other sign by 2. If the residues are odd, $\sum_s C(n_s)\ge4w_1$. Otherwise two rows have residue 2 and $\sum_s C(n_s)\ge2\min(w_2,2w_1)$. Substitution in the loss formula gives the bound on $\bar L$. Rowwise optimization alone would omit consistency between the four inputs. The explicit paths below satisfy it.

### Exact controls and incompatible minima

Take a scalar ramp $u$ from 0 to 1 at speed $B/(2\pi)$ with the remaining time spent at the endpoints. Multiply either real matrix below by $u(t)$.

1. **One component against three.** Choose lightest component $k$. Use $\Phi_{sf}=-(\pi/2)\chi(s)(1-4\,1_{f=k})$. The row and column sums vanish. This implements the tick with $L_s=4w_1\sin^2(\pi u)$ for all inputs. It attains the peak bound and $\bar L=4\pi w_1/(B\tau)$. In the absence of a cap, any continuous ramp gives the same peak.
2. **Two components against two.** Choose a pair $S$ attaining $w_2$. Set $\Phi_{sf}=\pi b_s(2\,1_{f\in S}-1)$ with $b=(1,0,-1,0)$. Again the row and column sums vanish. The even rows end at multiplier $-1$, the odd at $+1$, which is the desired operation up to common phase. The two active rows have $L_s=4w_2\sin^2(\pi u)$ and the others zero. This gives $\bar L=2\pi w_2/(B\tau)$.

If a component is absent the first construction gives zero loss. One can also generate the desired diagonal phase by the joint operation of 27Y on two outputs at zero loss, bypassing the common-sum constraint.

For uniform weights $w_1=3/16$ and $w_2=1/4$. Every path minimizing $\bar L$ must realize the lower total $1/2$. Odd residues cost at least $3/4$ in total. The two residue-2 rows each need a single pair cut, with no other contribution. In either such row a zero integer difference must cost zero in the integral to attain equality. Its positive coefficient and continuity imply that the corresponding two phases stay identical modulo $2\pi$ throughout. Thus two equal-weight pairs must rotate relative to one another through a full turn. At opposition that row has loss 1. **No minimizer of the mean can attain the minimum peak $3/4$.** In contrast, when $4w_1\le2w_2$ the first construction minimizes both. This is not a classification of the entire frontier between them.

## Terminal error and sampling

Suppose there is a common phase $\gamma$ such that each lifted final angle differs from the specified expression with some integers by at most $\epsilon<\pi/4$. Pairwise comparison of row sums changes by at most $8\epsilon<2\pi$, so all the integer total differences above must be unchanged. Each nonzero relative turn still passes opposition. For its integral we have $x(\tau)=2\pi m+\delta$, $|\delta|\le2\epsilon$. The same antiderivative gives a lower bound of
$$
 |m|\big(\pi-\epsilon+\tfrac12\sin(2\epsilon)\big).
$$
For $m=0$ use zero. Replace $\pi$ in the mean lower bound by the parenthesis. We make no sharpness claim at nonzero error. The premise is component phase calibration. A correct logical sign on one probe alone does not verify it.

For a fixed midpoint grid of $M$ equal cells, $|\dot L_s|\le B(1-\sum r_f^2)$ by the cosine expression. Thus deterministic mean quadrature error is at most $B\tau(1-\sum r_f^2)/(4M)$. This says nothing about catching the exact maximum on a finite grid. Independent uniform interruption on fresh copies instead estimates $\bar L$ directly. Without a verified speed bound a vanishingly short transition can give arbitrarily small mean and defeat any fixed finite grid.
