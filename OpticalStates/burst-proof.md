# 41H · A uniform gap for a fixed bank at a single harmonic

[Reader](burst.md) · [Screen](burst-protocol.md) · [Tests](burst-check.md)

Use [41G](fewpairs-proof.md) with the same $r$ orthonormal rows at one harmonic $h$ and a pure preparation. No bound on drive energy, grade or channel number is imposed. Write $p=\Pr(N=1)$, $q=\Pr(N\ge2)$, $\mu=\mathbb E N$, $F_j=\mathbb E[(N)_j]$ for descending factorials. These are number measurements before detector losses.

**For any $p_*\in(\sqrt L,1)$, $p\ge p_*$ forces $q$ above a strictly positive floor depending only on $r,h,p_*$ and our choice of a mathematical split $M>1$.** Here $L=r/[(r+1)h]$. In particular $\sup p<1$ for each fixed $r,h$. This conclusion includes arbitrary numbers of additional unobserved channels within the finite-channel model. It does not hold uniformly in $r$ at $h=1$ by [41E](several-check.md).

## 1. How costly is a further lowering?

Undo the mixer. A density annihilator has a scalar part $\gamma_i$, diagonal particle and vacancy actions, pair creation $C_i$ and pair annihilation from $D_i$. Use 41G's conventions. A state after $j$ annihilators on the transformed vacuum is supported in sectors with at most $j$ particle-hole pairs. This statement counts replacements in the pulled-back fermion sea. The total boson count before the operation can be much higher.

Define the nonnegative $(j+2)\times(j+1)$ matrix $A_j(x)$ by columns $k=0,\ldots,j$ with only the following entries
$$
 (A_j)_{k,k}=\sqrt x+2k/\sqrt h,\qquad
 (A_j)_{k+1,k}=\sqrt{(k+1)x},\qquad
 (A_j)_{k-1,k}=\sqrt{k(x+r)}\quad(k\ge1).
$$
Let $C^{(j)}(x)=\|A_j(x)\|_{\rm op}^2$. We claim
$$
 F_{j+1}\le C^{(j)}(\mu) F_j .
$$

For a state in sector $k$, collect all $r$ outputs of a further annihilation as a vector in a direct sum.

* The scalar action has norm $\|\gamma\|\le\sqrt\mu$. Each of the $k$ particles and $k$ holes contributes at most $1/\sqrt h$ in direct-sum norm. Indeed the symbols satisfy $\sum_i F_i^\dagger F_i=\sum_i F_i F_i^\dagger\le I/h$ pointwise because the columns of $Q$ have squared norm at most one. Here $F_i$ inside that symbol identity denotes the one-body multiplier of 41D. Compression preserves the inequalities and the hole transpose uses the second one. Sum the individual actions on antisymmetric tensors.
* A pair annihilator of Hilbert–Schmidt coefficient $D$ has norm at most $\sqrt{k}\|D\|_F$ on sector $k$. In singular bases it is a sum of scalar-weighted products of two annihilators. Cauchy–Schwarz leaves a sum of squared norms for removing matched pairs. Each is bounded by the occupation of its particle orbital and these sum to at most $k$ on unit vectors. Duality bounds pair creation by $\sqrt{k+1}\|C\|_F$. Truncation and continuity handle infinitely many singular values.
* Summed over the measured rows, $\sum\|C_i\|_F^2=s=\mu-\|\gamma\|^2$ and $\sum\|D_i\|_F^2=s+r$. The second equality follows by evaluating the oscillator commutators on the pulled-back vacuum. Replacing $s$ by $\mu$ weakens both estimates safely.

At each output sector use the triangle inequality, then take the Euclidean norm across sectors. This gives exactly the bound by $A_j$ acting on the vector of input sector norms. Sum squares over all ordered strings of $j$ annihilations. These sums are $F_j$ by the oscillator number algebra. Finite strings have finite norms by the estimates, so no unproved assumption on the bright tail enters.

## 2. Preventing the tail from escaping

At $p\ge p_*$ let $b>0$ solve
$$
 b=B_L(p_*^2-\sqrt b).
$$
There is exactly one solution by monotonicity and continuity of [41G's function](fewpairs-proof.md), since $p_*^2>L$. The count-only inequality there gives $F_2\ge b$. With an independently known bound $\|\gamma\|^2\le u$ one can also use $b=B_L(p_*-u)$ when positive.

If $\mu\le M$, form a probability law on $n\ge2$ by weighting each trial by $n(n-1)/F_2$. Its mean is $2+F_3/F_2\le2+C^{(2)}(M)$. The function $1/[n(n-1)]$ is convex and decreasing there. Jensen's inequality gives
$$
 q\ge\frac{b}{(1+C^{(2)}(M))(2+C^{(2)}(M))}=:q_{\rm low}.
$$
The monotonicity used here follows entrywise from the nonnegative matrices, testing their operator norms on nonnegative vectors.

If $\mu>M$, Cauchy–Schwarz gives $(\mu-p)^2\le q\,\mathbb E N^2$ and $\mathbb E N^2=\mu+F_2\le\mu(1+C^{(1)}(\mu))$. Thus
$$
 q\ge\frac{(M-1)^2}{M(1+C^{(1)}(M))}=:q_{\rm high}.
$$
Indeed $(1-1/\mu)^2$ increases and $(1+C^{(1)}(\mu))/\mu$ decreases for $\mu>1$, since every entry of $A_1(\mu)/\sqrt\mu$ is nonincreasing. This covers any **finite** mean, however large. Each smooth mixer has finite mean by the crossing formula.

Hence $q\ge\min(q_{\rm low},q_{\rm high})$ above the chosen split in single rate. In all cases
$$
 p\le \max\big\{p_*,1-\min(q_{\rm low},q_{\rm high})\big\}<1 .
$$
The split at $M$ is internal to the proof. It is neither fitted nor measured. The uniform upper bound on $p$ also survives classical mixtures by averaging at fixed $r,h$. The stronger implication from $p\ge p_*$ to a multiple floor was derived for a fixed pure preparation and is used that way in the proposed test.

## 3. A check on scale

For $r=2,h=1,p_*=.90,M=1.1$, take $b>.0067784$, $C^{(1)}(M)<16.39$, $C^{(2)}(M)<43.53$. Then $q>3.34\,10^{-6}$. The [numbers](burst-test.csv) are numerical evaluations. A coarser certificate independent of eigenvalue routines uses $b>.006$ by direct substitution, $C^{(1)}\le\|A_1\|_F^2<18$ and $C^{(2)}\le\|A_2\|_F^2<53$ at this split. This already gives $q>2\,10^{-6}$. There is no suggestion these constants are optimal. A nonlocal selective orbital swap has $p=1$ and violates the conclusion by changing the allowed source.
