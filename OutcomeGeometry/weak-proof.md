# 35E · A number source and the weak-transfer limit

[Reader explanation](weak.md) · [Originality screen](weak-protocol.md)

## The joint amplitude

For any finite set of dimensionless complex labels $z_j$ and $L>\max |z_j|^2$, use an empty side mode and a passive path-controlled two-mode rotation. The incident creation operator maps to the normalized combination with coefficients

$$
 v_j=(r_j,z_j/\sqrt L),\qquad r_j=\sqrt{1-|z_j|^2/L}.
$$

Both modes have frequency $\Omega$, so this conserves total number and the energy $\hbar\Omega N$. A unitary completion exists for each column. The phases of the controls are fixed. The apparatus and work for controlling the rotation are not explained. Equality at the endpoint $r=0$ is allowed in the finite formulas.

At incident number $n$ the joint output is

$$
 |u_{jn}\rangle=\sum_{k=0}^n\sqrt{\binom nk}\,
 r_j^{n-k}(z_j/\sqrt L)^k |n-k\rangle_{\rm retained}|k\rangle_{\rm tap}.
$$

Hence $\langle u_{in}|u_{jn}\rangle=s_{ij}^n$ where $s_{ij}=r_ir_j+\bar z_i z_j/L$. For an arbitrary incident state the multiplier of the path element $ji$ after ignoring both beams is $G_{ij}=\mathbb E s_{ij}^{N}$. This uses orthogonality of different total numbers. Coherences of the incident number state do not enter that multiplier. They can enter the field that a reader receives. This is the complex-amplitude form of the [known beam-splitter overlap](weak-protocol.md).

## Limit and failure

On any fixed bounded collection of labels,

$$
 s_{ij}=1+\frac{b_{ij}}L+O(L^{-2}),\qquad
 b_{ij}=\bar z_i z_j-(|z_i|^2+|z_j|^2)/2 .
$$

If $N/L\to1$ in probability then $N\log s_{ij}\to b_{ij}$ using the branch near 1. Since $|s_{ij}|\le1$, bounded convergence in probability gives $G_{ij}\to e^{b_{ij}}$. This is the **full complex** coherent-state Gram matrix, including the oriented phase of [35B](delays-proof.md). Exactly $L$ photons and Poisson mean $L$ give $s^L$ and $\exp[L(s-1)]$, each with $O(1/L)$ error. The same algebra applies to separate identically coupled input slots, using their total number. Different occupation vectors have orthogonal joint outputs since each slot conserves its own total. Independent identical occupations of mean one suffice by the law of large numbers. They are not necessary.

If independent slots are empty or doubly occupied with equal chances the expression is $[(1+s^2)/2]^L$. If all slots share **one** coin, the expression is $(1+s^{2L})/2$, converging instead to $(1+e^{2b})/2$. For a vacuum comparison with any nonzero label this differs from $e^b$ by $(1-e^b)^2/2$. The mean alone is insufficient. There is no claim of universal convergence for correlated sources.

## Who can read the phase?

For definite input $N=L$ tracing out the retained mode kills all $k\ne k'$ terms. The resulting binomial probabilities are $\binom Lk (A/L)^k(1-A/L)^{L-k}$ where $A=|z_j|^2$. They converge to Poisson mean $A$, yet are independent of the phase of $z_j$ **at every size**. Two equal-radius labels give the identical state on the tap. A separate reference state tensoring the same state in both cases leaves equality intact. With access to both beams the two pure states have the standard equal-prior success $(1+\sqrt{1-|s_{ij}|^{2L}})/2$. This difference concerns access, not loss of total action.

For a coherent input of amplitude $\sqrt L$ the outputs are the product of coherent vectors with labels $\sqrt L r_j,z_j$. The tap has exactly the desired coherent label. The retained mode generally has a residual path dependence through $r_j$, so a perfect receiver designed for a pure tap with no other marks cannot be inferred for unequal radii at finite $L$. For an equal-radius pair separated by a third turn the chord length is $\sqrt{3A}$. The optimal binary accuracy on the tap is $(1+\sqrt{1-e^{-3A}})/2$. In the quadrature along the chord the two real means are $\pm\sqrt{3A/2}$ and the variance is $1/2$ in the convention $X=(a+a^\dagger)/\sqrt2$. The sign rule gives $\Phi(\sqrt{3A})$ with $\Phi$ the standard normal distribution function.

Randomize the coherent input phase uniformly and forget it relative to all outside references. The input is diagonal Poisson. The path matrix and both marginal count laws stay **exactly** as before, but equal-radius tap states become identical. This exact control is stronger than convergence alone. The same controlled process can give a pure conditional tap when the phase is known or an unreadable one when it is not. Neither fact explains selection of an individual outcome.

## Checks

[Solver](weak.py) · [Data](weak-data.csv) · [Quadrature integrals](weak-homodyne.csv) · [Curve](weak-curve.csv) · [Plot](weak_plot.py) · [Trial design](weak-test.csv)

The number solver repeatedly applies the two-mode creation operator with the normalization at each step. The independent answer uses the binomial inner product. A coherent calculation separately generates the through and side number columns and multiplies their overlaps. The finite grid through $L=256$ agrees to $10^{-10}$. At $A=.25,L=64$ the total variation distance of the tapped binomial count law to Poisson is .000668 and the largest path overlap error is .001010. The six-pair plus comparison uses direct superposition of the joint number amplitudes. Photon truncation in the coherent checks is at 80 levels for the tap and $3L+128$ for the retained mode. For a Poisson variable of mean $\lambda$ the omitted probability from $n>\lambda$ onward is bounded by $e^{-\lambda}(e\lambda/n)^n$ using its moment generating function.

For the primary reader, integrate quadrature probabilities from normalized Hermite functions on each half interval out to 14 and retain 65 tapped number terms. Both sign probabilities agree with the Gaussian or symmetry result within $10^{-11}$. The widths and the reference strength are experimental assumptions. The deterministic calculations are distinct from the binary sampling design. It uses the directional bound $\exp[-n(\Delta/2-.01)^2]$ with $n$ per source for the difference in accuracy, $\Delta=\Phi(\sqrt{.75})-.5$. The coherent and exact-number cases have the same incident energy **on average**. Sending $L$ to infinity at fixed $A$ requires unbounded incident energy unless additional recycling is supplied.
