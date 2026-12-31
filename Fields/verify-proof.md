# 26U · Verification, degeneracy and the width of a majority test

[Start with the example](verify.md) · [Prior results and frozen comparisons](verify-protocol.md)

## When verification suffices

Fix the test and all future readout conventions. A general probabilistic state is identified operationally by the probabilities of the allowed future tests. The face on which a verification effect is one must be a singleton for verification alone to identify the state. If only a subset of readouts is needed, their probabilities need only be constant on the face. This follows directly by considering two states in that face. See [Wilce and the state–effect duality theorem](verify-protocol.md#priority-screen) for established formulations.

For a trusted two-dimensional quantum system with pass projector $P=|u\rangle\langle u|$, $\operatorname{tr}[(I-P)\rho]=0$ implies $\|(I-P)\sqrt{\rho}\|_2^2=0$, using the Hilbert–Schmidt norm. Thus $\rho=P$. If the rejection probability is at most $\epsilon$, the event probability of any effect can differ from that at $P$ by at most $\sqrt{\epsilon}$. Indeed in the pass basis write $\rho_{22}=a\le\epsilon$, $|\rho_{12}|^2\le a(1-a)$. Half the trace norm of $\rho-P$ is $\sqrt{a^2+|\rho_{12}|^2}$. Two imperfect passers may therefore differ by at most $2\sqrt{\epsilon}$, capped at one. The sole inference for a general projector at zero error is support inside its range. A detector with inaccessible extra degrees of freedom requires an argument that future effects also ignore them.

## A counterexample with no distant signal

Use [26T's pair, bases and cyclic frame](steering-proof.md#source-and-conventional-prediction). Denote the four right directions by $u_{js}$, the analyzer by $v$, and $p_{js}=(1+v\cdot u_{js})/2$. These are dimensionless Bloch coordinates. A physical linear polarization angle has the usual factor of two in its Bloch rotation. Use three distinct right rails or spins, each a qubit. Keep all three and use ideal binary measurements along the same $v$. On the tagged source the first is the right member of the original pair. The other two form the independent singlet $(|01\rangle-|10\rangle)/\sqrt2$. Test before joining logs. A tag is a measurement outcome, never an input to the right control.

Let $b_i=0$ denote A on rail $i$ and 1 denote B. The singlet is invariant under the common rotations because an antisymmetric product picks up the determinant. The standard quantum joint law before deleting any outcomes is

$$
P(s,b_1,b_2,b_3\mid j,v)=
\tfrac14\,\mathbf 1_{b_2\ne b_3}
\,p_{js}^{1-b_1}(1-p_{js})^{b_1}.
$$

First sum over all right bits. Both tag masses equal $1/2$ for every $v$. Then sum over the tag sign. The result is a fair opposite pair and a first-bit A probability $(1+h v_x)/2$, independent of $j$. This establishes both marginal checks also for the refined right readout. Clock and miss fields can be identical constants. The model has no dynamics for physical delays. Normalization is explicit and reversal $v\mapsto -v$ complements the majority.

For the **direct** source choose the known direction $u=u_{js}$ at preparation and independently prepare $|u\rangle^{\otimes3}$. There is no cloning operation. Given $p=(1+v\cdot u)/2$, a particular pattern with $k$ B results has probability $p^{3-k}(1-p)^k$. A classical sampler with independent Bernoulli draws for the direct source and a fair opposite pair plus one Bernoulli draw for a specified tagged subset gives identical conditional tables. The remote joint formula can be sampled centrally. This is not a Bell-local construction.

The fixed majority effect passes for $k=0,1$. Its right-space rank is four. The tagged and direct probabilities are $p$ and $p^3+3p^2(1-p)$ respectively. Both states are invariant as density matrices under rotations about $u$ and reach 1 at $p=1$ and 0 at $p=0$. Their difference is

$$
d=p(1-p)(2p-1),\qquad \max |d|=1/(6\sqrt3)
$$

by differentiation, attained at $(1\pm1/\sqrt3)/2$. The conditional identification of 26T therefore fails within ordinary quantum mechanics when only the coarse verification is trusted. With the full eight-pattern test, observing three equal votes at alignment distinguishes these preparations directly. A trusted single-qubit preparation would exclude the extra degrees of freedom by hypothesis.

## What is the largest ambiguity in this test?

Fix the old axis at north and set $c=\sqrt p$, $s=\sqrt{1-p}$ for the new spinor. Let $P$ project onto the old majority pass space and $P'$ onto the new one. The output range on all perfect passers is the spectral interval of $PP'P$ **on the range of $P$** by the Rayleigh principle. Its eigenvalues are squared cosines of the principal angles of the two subspaces. Rotations about the old axis make the azimuth irrelevant for this range.

Collective rotations preserve the symmetric spin-$3/2$ sector and the two spin-$1/2$ copies. In each copy majority means positive spin projection and the compressed effect is the scalar $p$. One can see the two copies by coupling any two qubits to a singlet and varying which pair, taking two independent combinations. On the symmetric pass space use $|000\rangle$ and $(|001\rangle+|010\rangle+|100\rangle)/\sqrt3$. The overlap with the corresponding turned vectors, up to a choice of rotation sign, is

$$
K=\begin{pmatrix}
c^3&-\sqrt3\,c^2s\\
\sqrt3\,c^2s&c(3p-2)
\end{pmatrix}.
$$

Expanding the three tensor factors gives these entries. The diagonal of $K^\dagger K$ is $(p+d,p-3d)$ with signs of the off-diagonal immaterial. Its determinant is $p^4$. With $x=p(1-p)$ the eigenvalues are

$$
p-d\pm 2x\sqrt{1-x}.
$$

These enclose $p$ since $|d|\le x$. The **largest possible difference** is $4x\sqrt{1-x}$, increasing on $[0,1/4]$, with maximum $\sqrt3/2$ at $p=1/2$. The bound is attained by the two eigenvectors of the compressed operator. Their dependence on the chosen new direction is allowed for this worst-case diameter.

Now demand invariance of each preparation under all rotations around the verified direction. The density matrix has no coherences between different total spin projections on that axis. One can dephase the compressed operator instead. Within the symmetric block only the diagonal remains. The other blocks were already scalar and there were no cross-sector terms. Hence the interval spans $p+d,p-3d,p$ with diameter $4|d|$, at most $2/(3\sqrt3)$. The corresponding symmetric weight states attain the extremes. The direct source versus singlet example uses only $|d|$. This difference between the three bounds is why equality at $p=1/2$ is a useful control but a poor universal certificate.

## Numerical and instrument checks

Use the [pinned environment](README.md#reproduction) from the root.

~~~sh
python3 -B Fields/verify.py
python3 -B Fields/verify_plot.py
~~~

* The [solver](verify.py) diagonalizes oriented Pauli matrices, then constructs the complete 16-amplitude and eight-amplitude outputs. Independent counting formulas check the two marginals and every joint cell for 512 Haar rotations (seed 262100) and all matched and reversed axes at three heights. [Largest absolute residuals](verify-checks.csv) are below $4\times10^{-15}$ against a $10^{-10}$ tolerance. A direct compression in the eight-dimensional tensor basis checks both spectral intervals in grids of 40, 160 and 640 subdivisions. Estimates for the example's largest gap are 0.096, 0.096223 and 0.096225. [Final grid](verify-angles.csv) · [Plot code](verify_plot.py).
* For the primary check choose $j=1$, $u=u_{1+}$ and $v=(2p-1)u+2\sqrt{p(1-p)}e_z$, fixed in advance at $p=0.8$. Draw 20,000 independent launches per source at each setting, seed 262101. Report $C=P(+)P_{\rm direct}(A)-P(+,A)$. Equality of the conditional law implies $C=0$. Expected control $d/2=0.048$. The [counts](verify-counts.csv) give $0.0485428$ with conservative simultaneous radius $0.044848$. The negative controls at $0,1/2,1$ do not reject. [Every raw pattern](verify-patterns.csv) is retained. In each row the direct probability is unconditional on the direct source and the other columns are joint probabilities on the tagged source.
* The band is for 12 scalar estimates, including all four planned settings. With assumed per-rate bias 0.001 use $b=\sqrt{\log(2400)/(2N)}+0.001$ by a two-sided union bound. Since the factors are in $[0,1]$, product error is at most $2b$ and contrast error at most $3b$. Reject equality only if $|\widehat C|>3b$. The realized primary sample passes this criterion narrowly. A sufficient count to guarantee separation on the coverage event at the assumed gap is 79,421 per source per setting, solving $6b<0.048$. The smaller sample is not a guarantee of power. Raw pattern comparisons are diagnostic, with no additional detection claims.
* In a three-spin emulator calibrate individual rotations, state purity and readout errors separately. Fix the number of excitations or rails and check collective action by separate readout of all three systems. Count all launches, log missing, ambiguous and late readings, and include their worst-case effect on each estimated rate. The band is conditional on meeting the bias allowance. An unknown mode, drift in the common angle, readout cross-talk or a preparation-dependent timing error can spoil it. Rejection addresses equality of the two response laws in that apparatus only. The model predicts neither delays nor dark or multiphoton count rates for a photon counter.

**Status.** The unique-face criterion and angular subspace calculation are applications of known results. The explicit receiver is a counterexample to an attempted simplification of 26T. It adds no new fundamental interaction and no measured evidence.
