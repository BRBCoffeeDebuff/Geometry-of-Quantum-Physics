# 82V · What the last photon changes

[Index](README.md) · [Prior work and test design](lastphoton-protocol.md) · [Program](lastphoton.py) · [Data](lastphoton-data.csv) · [Register](lastphoton-register.csv) · [Charge](lastphoton-charge.csv) · [Checks](lastphoton-checks.csv) · [Certificate](lastphoton-certificate.csv) · [Records](lastphoton-records.csv) · [Trials](lastphoton-trials.csv) · [Replay](README.md#replay)

Two photons arrive. There may be a third. The receiver must decide what to keep **before it learns which ending will occur**. If either ending is announced in advance, [one qubit with classical flags](onequbit.md) suffices for that particular three-dimensional measurement. If it must support both endings, there are cases where it must keep **three coherent levels**.

This matters for a [finite optical reference](referenceprice.md). The total number of photons is uncertain, even with both powers fixed. For a broad range of power ratios we can now construct a three-level receiver that achieves the joint minimum wrong-exclusion rate and prove a two-level receiver cannot attain it exactly. The proof even allows memory levels of different energies.

**The size of the detectable effect is a different question.** At signal mean 0.5 and reference mean 64, the totals two and three used in the impossibility proof together occur with probability about $4.55\times10^{-24}$. The proof gives no useful engineering penalty there. We therefore give a separate, deliberately prepared test of the two endings.

![Lower bounds on errors for two-level receivers. The left panel tests orthogonal inputs. The right tests the extra error on three phases for the prepared two-ending task.](lastphoton.png)

## Assumptions and domain

Use the pulse and reference of [82U](referenceprice.md) with powers $\mu,R>0$ in mean photon units. Split each in the same positive fractions $f,1-f$ between two times. Relative phase is fixed within each pair of rails. The absolute phase is uniformly unknown. Allow local operations covariant under common number rotations, neutral classical records, arbitrary fresh invariant auxiliaries and no hidden quantum connection across the cut. Count **all** coherent levels crossing it, including any delayed light. The final output names one of the three labels to exclude. Label priors are uniform and an error names the true one.

Exchange the two rails and conjugate the labels if needed so
$$
 p=\min(\mu,R)/(\mu+R)\le1/2,\qquad
 \rho=\sqrt{1-3p(1-p)}.
$$
For every $0<f<1$, three coherent levels suffice for the optimal wrong-exclusion rate for every $p$. They are necessary if
$$
 0<p\le p_*=\frac{1-\sqrt{1-4(1-2^{-2/3})/3}}{2}
 \simeq0.144116,\qquad\text{equivalently }\rho^3\ge1/2 .
$$
The result holds both for one common phase angle and for separately averaged common angles at the two times. It concerns **exact attainment** of the error optimum, without any claim that the optimal affinity meter is the same. At $p=1/2$ the first nonempty portion can exclude a label perfectly and vacuum forces a uniform guess. Ordinary data suffice. At zero signal fraction there is no information. If either time is empty all operations can take place at the other. The entire intermediate range has not been classified.

## Three levels really work

Conditioned on a portion containing $n$ photons, its label-$j$ state is the symmetric power of
$$
 \sqrt{1-p}\,|0\rangle+\sqrt p\,\omega^j|1\rangle,\qquad \omega=e^{2\pi i/3}.
$$
Here 0 and 1 are **rail labels** of a photon. Separate the terms of the expansion by signal count modulo three. The normalized groups are orthogonal. In that basis the column has entries $a_{nk}\omega^{jk}$, where $a_{nk}$ is the square root of the probability of residue $k$ under a binomial law with $n$ draws and probability $p$. Omit unoccupied groups.

Measure the first **total** $n$, preserve its group superposition in a three-level register and carry $n$ as a classical flag. The register can use three degenerate states. On each fixed-number input support an isometry can transfer the index while returning the same fixed-number waste state for each basis vector. It extends to a unitary within that number sector with enough local space. This requires substantial control, without an external phase standard.

After reading the late total $m$, multiply the two columns by tensor product. Group the pairs of residues by their sum modulo three. The squared lengths are the convolution of the two binomial residue laws, exactly the law at $n+m$. This matches the full-pulse Gram and implements its optimal exclusion measurement by an isometry. If the common phase was shared, resolving both local totals could have erased coherence between different temporal allocations. Here it costs nothing because **every allocation at the same total carries the same candidate Gram**. Thus the global optimum of 82U is achieved. Separate phase averaging gives the same optimum by the identical conditional calculation. The compression can be repeated for more portions.

## Why a qubit can fail

### First pin down the optimal answers

For two or three total photons and $p$ in the stated range, the three amplitudes $(a,b,c)=(a_{N0},a_{N1},a_{N2})$ are positive with $a\ge b+c$. This follows from $\rho^N\ge1/2$ and the [circulant identity](sharedtriple.md), with the first residue largest by the binomial formula. Define the signed Fourier vectors
$$
 u_j=(1,-\omega^j,-\omega^{2j})^{\mathsf T}/\sqrt3 .
$$
The unique three-answer optimal exclusion measurement on the occupied span projects onto these vectors.

To prove this, refine any measurement to amplitude rows $r_\ell$ and give each row its reported label $j_\ell$. Form unit columns $v_k=(r_{\ell k}\omega^{j_\ell k})_\ell$. They have unit norm by completeness. Three times the error is $\|av_0+bv_1+cv_2\|^2$. The lower bound $(a-b-c)^2$ is attained only for $v_1=v_2=-v_0$, including at equality $a=b+c$ by equality in the triangle inequality. Thus every row is proportional to $u_{j_\ell}^\dagger$, and completeness fixes the projections. With one photon the same argument uses only $v_1=-v_0$. Every refined row then has equal absolute entries in its two coordinates.

Consequently any early effect compressed onto the two- or three-photon input span, after summing later records, must be diagonal in the signed Fourier basis. In residue coordinates these Hermitian matrices have equal diagonals and cyclic entries $(01,12,20)$ of the form
$$
 (-z,z,-z),\qquad z\in\mathbb C.
 \tag{1}
$$

### Give the receiver two photons first

Take a fixed early count two and allow a late count zero or one. Let $A$ be any early effect refined to one Kraus operator. For the empty ending $A$ must have shape (1). For the other ending the residue coordinates of the three-photon state embed in the first three coordinates tensored with the last two by the isometry
$$
 \begin{aligned}
 V|0\rangle &=\alpha|00\rangle+\beta|21\rangle,\\
 V|1\rangle &=\sqrt{2/3}|10\rangle+\sqrt{1/3}|01\rangle,\\
 V|2\rangle &=\sqrt{1/3}|20\rangle+\sqrt{2/3}|11\rangle,
 \end{aligned}
 \qquad
 (\alpha,\beta)=\frac{((1-p)^{3/2},p^{3/2})}{\sqrt{(1-p)^3+p^3}}.
$$
These coefficients follow by separating the last Bernoulli draw. For cyclic entries $(x,y,z')$ of $A$, those of $V^\dagger(A\otimes I)V$ are
$$
 L\begin{pmatrix}x\\y\\z'\end{pmatrix},\qquad
 L=\begin{pmatrix}
 \sqrt{2/3}\alpha&0&\beta/\sqrt3\\
 \sqrt2/3&\sqrt2/3&0\\
 0&\sqrt{2/3}\beta&\alpha/\sqrt3
 \end{pmatrix}.
$$
In particular (1) becomes $(-hz,0,-lz)$, where $h=(\sqrt2\alpha+\beta)/\sqrt3$ and $l=(\alpha-\sqrt2\beta)/\sqrt3$ obey $h>l>0$. To satisfy (1) again requires $z=0$. Hence **every nonzero first effect is scalar on three levels**. A refined operator transmitting a qubit can have rank at most two. It cannot supply even one such nonzero effect. This already proves the lower bound for independent temporal phase averaging, since both endings at early count two have positive probability and both conditional optima are required.

### What if the memory carries coherence between different total numbers?

For a single common angle we cannot impose a preliminary local number measurement in a lower bound. Use instead the [definite charge shift refinement](lastphoton-protocol.md). Each early classical outcome is a covariant operation. Its positive Choi matrix commutes with the difference of output and input charges, so diagonalizing each block yields Kraus operators $K$ with a fixed charge shift. It suffices to restrict inputs to numbers 0 through 3 here. Revealing the Kraus index can only help. Thus $A=K^\dagger K$ is number block diagonal. Write $A_k$ for its compression to the occupied early residue span at number $k$. Distinct input numbers go to orthogonal output charges. For a two-level memory $\sum_{k=0}^3\mathrm{rank}(A_k)\le2$.

In a global total $N$, the weight for an early allocation $k$ is $\binom Nk f^k(1-f)^{N-k}$. It is independent of the label. Within each allocation the residue embedding is the same grouping by sums used above. Since $A$ is block diagonal, the compressed early effect on total $N$ is the **weighted sum** of the individual compressions. This follows directly by splitting both creation operators with the same temporal amplitudes. The weight is a probability even though the input is a coherent sum of allocations. The required shapes follow from optimality on each global total.

Suppose some refined branch has $A_2\ne0$.

* Total one forces $A_1$ to have equal diagonals, since $A_0$ contributes a scalar. In total two the allocation with one early photon thus contributes equal diagonals and cyclic entries proportional to $(u,u,0)$ where $u=(A_1)_{01}$. The factor before the allocation probability is $1/\sqrt2$. So $A_2$ has equal diagonals. If $A_1\ne0$, $A_2$ must have rank one. Its three off-diagonal magnitudes must coincide. Absorbing positive weights into the symbols, those entries have the form $(-z-v,z-v,-z)$ with $v$ proportional to $u$. Squaring and adding the first two magnitudes gives $2|z|^2+2|v|^2$. Thus $v=0$, making a nonzero $A_1$ scalar of rank two, impossible alongside $A_2$.
* Hence $A_1=0$ and $A_2$ itself has shape (1). Its $z$ is nonzero by the rank limit. In total three a scalar from $A_0$ cannot offset the entries $(-hz,0,-lz)$ from $A_2$, again absorbing the positive allocation weight. Thus $A_3$ must be nonzero, necessarily rank one. Its diagonal is constant because all other terms have constant diagonals. Its weighted cyclic entries must be $(-w+hz,w,-w+lz)$ for some $w$. Equal magnitudes require simultaneously $2\Re(\bar w z)=h|z|^2=l|z|^2$, impossible.

No branch can cover early number two, contradicting completeness. With continuous flags use positive Choi densities on the finite restriction relative to their trace measure. All equality conditions must hold almost everywhere. This rules out exact two-level attainment without assuming that the early apparatus erases the number coherence.

## A finite diagnostic with a bound on errors

For this **separate experiment**, always give the receiver two early photons. Choose the late number zero or one with equal probabilities, hidden from the early controller. Set $p=0.1$. In the early symmetric space send $u_j$ for the empty ending, or across both parts prepare $Vu_j$ for the other ending, with uniform hidden $j$. Ask for $j$. These orthogonal test columns are the eigenvectors of the optimal exclusion meters. They are different preparations from a laser with a random phase label. The second preparation generally requires entanglement between early and late inputs. It can be prepared in advance. Its label and ending cannot leak to the early apparatus through the preparation controls. A three-level register can store the first factor and finish exactly.

**Two-level bound.** For an early effect $A$ put $B=V^\dagger(A\otimes I)V$. Let $\mathcal D(A)$ collect the off-diagonals of $A$ and $B$ in their signed Fourier bases. Use the Frobenius norm counting both orientations, and let $\sigma$ be the smallest singular value of this real linear map on traceless Hermitian inputs. Scalar inputs are in its kernel on the full space. By the rank restriction and Cauchy–Schwarz, writing $\tau=\mathrm{tr}(A)$,
$$
 \|\mathcal D(A)\|^2\ge\sigma^2\|A-\tau I/3\|_F^2
 \ge \sigma^2\tau^2/6.
$$
On an individual refined final row in the test basis, let $l$ be the sum of squared entries away from the reported answer. Its outer product has squared off-diagonal norm at most $2l$ times the row's squared norm, by expanding the products. Sum rows at this early branch using the triangle inequality and Cauchy–Schwarz. If the total leakage sums for the two endings are $L_{2h},L_{3h}$, the two contributions are bounded by $2\tau L_{2h}$ and $2\mathrm{tr}(B)L_{3h}\le4\tau L_{3h}$. Divide by $4\tau$ on nonzero branches and sum, using $\sum_h\tau=3$. The mean error on the six equally likely inputs satisfies
$$
 \frac{L_2+L_3}{6}\ge\frac{\sigma^2}{48}.
$$

There is a small exact check of $\sigma$. Traceless diagonal directions already have unit gain on the first term and stay diagonal in residue coordinates under the compression. They are orthogonal to the cyclic contributions after taking the off-diagonal parts in the signed Fourier basis. On cyclic entries that off-diagonal projection removes just the direction $v=(-1,1,-1)^{\mathsf T}$ by (1). Thus with $Q=I-vv^{\mathsf T}/3$ the squared gain on this block is governed by $Q+L^{\mathsf T}QL$. At $p=0.1$ one has $(\alpha,\beta)=(27,1)/\sqrt{730}$. Subtract $0.066317I$. The [rational bounds](lastphoton-certificate.csv) on its three leading principal minors exceed $1.44,0.73,9.2\times10^{-7}$ respectively, proving $\sigma^2\ge0.066317$ by positive definiteness. The code brackets each square root with integer squares, then uses rational interval arithmetic. A separate eight-direction singular value computation gives 0.06631742.

So the error is at least **0.13816%**. Count missing reports as errors. At most one error in **4,873** independent randomized trials rejects two-level transmission, allowing absolute bias 0.000020 in each direction. The one-sided binomial size is at most 0.009995 and the ideal three-level power at least 0.99554. See [simulations and exact risks](lastphoton-trials.csv). Calibrate the source states including their relative signs and temporal entanglement by independent tomography, verify no preshared entanglement or side communication, isolate the receiver from the label and ending, and include drift and lost gates in the allowance. The label-averaged early quantum state can itself depend on the ending. This allowed information is already included in the bound. A failure to reject can indicate a bad measurement. This test constrains a dimension under the preparation and isolation assumptions, without certifying the laser receiver's average cost.

For comparison, also use the actual **phase** columns with the same fixed early number two and randomized late ending. The excess of three times the conditional exclusion error above its optimum equals
$$
 (a-b-c)\big[b\|v_1+v_0\|^2+c\|v_2+v_0\|^2\big]
 +\|b(v_1+v_0)+c(v_2+v_0)\|^2 .
$$
The sum of the two squared column deviations is at least $L_N$, since on each row choosing its first entry to set the scale of the desired signed Fourier row costs at least the orthogonal projection error. Thus the mean excess is at least $\min_{N=2,3}[(a-b-c)\min(b,c)]\sigma^2/48$, about 44.75 errors per million at $p=0.1$. This is the second plot. Neither of these two-ending bounds is an error floor for arbitrary Poisson arrivals.

## Reproduction and assessment

Run `python3 LocalExchange/lastphoton.py` in the [recorded environment](README.md#replay), seed 82022. Explicit binary tensor columns check the residue embeddings and the [one- and two-charge contributions](lastphoton-charge.csv) at unequal temporal divisions. [192,000 random positive effects](lastphoton-checks.csv) of ranks one and two probe the linear bound, including controls outside its application to unique measurements. [Separate count recursions](lastphoton-register.csv) through both portions reproduce the joint error for 21 cases to $10^{-9}$, with omitted mass below $2.1\times10^{-14}$. [Dephasing the stored early residue](lastphoton-records.csv) ruins the otherwise exact calibration. Negative roundoff on zero probabilities below $10^{-12}$ is checked then clipped. Tiny probabilities and the grid of possible signal fractions are calculated quantities. Only the trial column uses repeated experimental sampling.

The apparent change from [one qubit](onequbit.md) to three levels comes from knowing which subspace the final measurement must serve. The finite reference supplies many possible number sectors and the early apparatus cannot demand a future count. No future boundary condition is physically needed for the three-level construction. All these statements assume conventional quantum inputs, number symmetry and measurement probabilities. The next issue is whether a two-level receiver can come close in the sectors that actually dominate the optical error.
