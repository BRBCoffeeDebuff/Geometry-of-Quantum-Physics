# A family of exact substitutions and a rigidity result at zero strength

[Reader](shortmask.md) · [Screen](shortmask-protocol.md) · [Checks](shortmask-check.md)

## 1. Order of quantifiers

Use [46U's conserved-sector apparatus](anchorpaths-proof.md), two rows equal to the Cartesian coordinates of the unit quarter-circle columns $c_j$, both axes present and uniform mean $\frac1d\sum_j\mathbb E_j\lambda\le1$. The angle $q$ is the phase at a full setting for target energy $E$. It can be changed by varying the **strength** of the same perturbation over a fixed hold. For stationary storage one can instead vary duration. Require the same capture, unperturbed hold in normalized time, retrieval and local operators for every setting used to test one device.

We distinguish two statements.

* For $d=49$ and every single $0<q\le\pi/2$ there exists an allowed stationary device passing exactly with the wrong energy distribution.
* For any finite $d\ge2$ every fixed device, even with the motion in 46T, passing exactly on a sequence $q_n\downarrow0$ has the intended total and location almost everywhere.

## 2. One predetermined angle can be defeated

Let $c_j=(\cos j\Delta,\sin j\Delta)$ for $j=0,\ldots,48$, $\Delta=\pi/96$. Set
$$
 w=\arctan(3/4),\quad p=.8q\sin\Delta,\quad g=1-p/5-3ip/5,
$$
$$
 r=\frac{p(1-p)}{5+3p},\qquad u=\arctan\frac{.6p+r}{1-p/5}.
$$
Then $0<p<.042$, $r\le p/5$, and $0<u<.81p<q\sin\Delta$. Both profiles on a given storage level acquire the same extra phase $\xi$ relative to the target. For the two endpoint labels use phases $0,2\pi-w$ with probabilities $1-p,p$. For each interior label use $-u,\pi/2$ with probabilities $1-r,r$.

Both complex phase averages equal $g$. For the endpoints use $\cos w=.8$, $\sin w=.6$. For the interior use $|g-ir|=1-r$ and $\arg(g-ir)=-u$. As in [46U §2](anchorpaths-proof.md), store a coherent superposition of the two levels in each tagged sector. The original vector and its shifted version after removal of the ideal scalar have the same two-by-two Gram matrix for every path. The shifted version is also identical for either row inside each tag. One block-diagonal decoder maps these pairs to the label times the same environment pair. Thus all three observable channels are ideal. No setting enters the decoder.

For a positive $\xi$, add $\sqrt2\,\xi/q$ energy on the middle body with column $(1,1)/\sqrt2$ to a full deposit on the target. For $-u$ take $c_j-(u/q)(1,1)$ and decompose it along the target and the adjacent direction farther from the middle, choosing either side at the middle. This is feasible because $u/q<\sin\Delta$, by the adjacent determinant test. The cost is
$$
 1-\frac uq\left(C+S-|C-S|\tan(\Delta/2)\right),\quad (C,S)=c_j.
$$
The factor in parentheses is at least one. By symmetry its minimum on the interior arc is at $j=1$ or 47, where it equals $1+\tan(\Delta/2)$. The endpoint deposits require no negative shifts.

In units of phase, the two endpoints together cost an extra $2\sqrt2(2\pi-w)p<16p$. Each interior label saves at least
$$
 (1-r)u-r\pi/\sqrt2\ \ge\ .6p-(\pi/\sqrt2-1)r > .355p,
$$
using $(1-r)\sin u=.6p+r$. There are 47 such labels and $47(.355)>16$. Thus the mean is strictly below one for the entire stated range. Unmonitored constant spill could fill the slack. The largest energy grows like $1/q$ and its weight falls like $q$. On the second path the ordinary branch holds $1-u/(q\sin\Delta)$ on its own receiver, tending to .36 as $q\downarrow0$.

Each level is stationary and its local fractions commute. This construction permits coherent preparation and recovery across different energies and arbitrary equal-energy tags, as allowed for the unspecified capture and decoder. A known superselection rule or fixed energy content of those operations would require a new comparison.

## 3. A single device tested down to zero strength

For each label $j$ and row $r$ let $z_{rj}(q)$ be the unperturbed-to-perturbed overlap before retrieval. With $\lambda=H/E$, define the nonnegative response on the undisturbed input
$$
 y_{rj}=\mathbb E_j\left[\lambda\int_0^1\langle v|Y_r(s)|v\rangle\,ds\right],
$$
where $v$ is the normalized component in each sector. In each sector the first derivative of the ordered unitary at zero is $i\lambda\int Y_r(s)ds$. The difference quotient has norm at most $\lambda$ by Duhamel, so first moments give dominated convergence. Thus $z_{rj}'(0)=i y_{rj}$.

Perfect Choi tests imply $e^{-iq_n c_{rj}}z_{rj}(q_n)=g_r(q_n)$ independent of $j$ at each observed strength. Subtract 1 and divide by $i q_n$. Hence
$$
 y_{rj}=c_{rj}+v_r
$$
for constants $v_r$ independent of $j$. Each row has a zero path and therefore $v_r\ge0$. On the other hand the unit-column geometry gives
$$
 \mathbb E_j\lambda\ge c_j\cdot y_j=1+c_j\cdot v.
$$
Average over all inputs. The mean cap forces $v=0$ and equality for each path. Because each column strictly exposes itself among all columns and spill, all positive energy must remain on the named receiver almost everywhere in the undisturbed hold. This follows by integrating the nonnegative exposed-point gap times $\lambda$.

Consequently on each sector and path the shifted evolution acts as the scalar $e^{iq_n\lambda c_{rj}}$ on the initial component, even in the ordered case. On the zero path of each row the overlap is now 1, so $g_r(q_n)=1$. On any path choose a row with $c_{rj}>0$. Then $e^{iq_n(\lambda-1)c_{rj}}=1$ almost surely for every $n$, by equality in the disk. Intersect these countably many full-measure sets. No finite nonzero difference can give multiples of $2\pi$ for arbitrarily small positive $q_n$. Thus $\lambda=1$ almost surely.

## 4. What survives with errors

The overlap comparisons only require differences $o(q_n)$ to recover the first-order law for one fixed device. Choi failures $o(q_n^2)$ on each row, with exact baseline, suffice for that by the column estimate in [46N](arcaddress-proof.md). After the location conclusion, the zero path is unchanged. For a nonzero path the actual shifted vector after phase correction differs from its baseline vector by at most $2\sqrt{2de_n}$, comparing both columns to the common success environment. Its squared norm difference is $\mathbb E_j|e^{iq_n c_{rj}(\lambda-1)}-1|^2$. Divide by $q_n^2$ and apply Fatou to see $\mathbb E_j c_{rj}^2(\lambda-1)^2=0$, even without presupposing a second moment. A **fixed** probability tolerance does not satisfy this condition. A calibrated clock still supplies the scale of the derivative.
