# 30B · The cost of settling each pulse immediately

[Example and test](sequence.md) · [Originality screen](sequence-protocol.md) · [One step](deposit-proof.md)

## Definitions

Use k independent equiprobable signs indexed by $s\in\{0,1\}^k$. In the frequency basis $b\in\{0,1\}^k$ the state has coefficients $(-1)^{s\cdot b}/\sqrt D$ with $D=2^k$. Write $h(b)=\sum b_j$. Subtract the fixed carrier energy kE from totals and take $\Delta$ as unit. The clock has levels $0,\ldots,N$ and coherently aligned amplitudes $z_i=\sqrt{p_i}$, zero outside. Arbitrary phases can be aligned within energy levels. Purification gives upper bounds for mixtures. The initial clock is independent of the message.

The required gains are $E+r_j\Delta$, $r_j\in\{0,1\}$ fixed before the message. A valid record identifies a sign in each slot, empties the signal and makes all prescribed deposits. No extra energy store, no future inputs in an immediate step and no further use of settled meter energies. Degenerate auxiliary memory and controlled operations based on past reports are allowed. Every operation conserves energy and final readout respects energy sectors. Timing and switching that would supply coherence or energy are excluded. A collective reader can access the whole input at once and is constrained only at completion.

## Correct records when errors are allowed

Starting at level i, a frequency word b contributes to a final clock level

$$
y=i+h(b)-\sum_j r_j .
$$

For an immediate record also require $0\le i+\sum_{j\le l}(b_j-r_j)\le N$ after every prefix l. Define $P_{yi}$ as the number of allowed words from i to y divided by D. The sharp whole-record score at fixed z is $\|Pz\|^2$. Optimizing gives $\|P\|_2^2$ since P is nonnegative.

**Upper bound.** Fix y. This fixes the total and hence at most one i for each b. Purify the instrument. Let $v_{s,b}$ be the vector in the report-s subspace produced by that input column. It vanishes on a forbidden path by prefix energy conservation and permanence of earlier deposits. For each b, $\sum_s\|v_{s,b}\|^2\le1$ by contraction. In the direct sum of report spaces the contribution to the average correct probability is

$$
D^{-2}\left\|\sum_b z_{i(b)}
       \bigoplus_s (-1)^{s\cdot b}v_{s,b}\right\|^2
\ \le\ D^{-2}\left(\sum_{\rm allowed\ b} z_{i(b)}\right)^2 .
$$

Sum over orthogonal y. This argument allows arbitrary correlations, energy degeneracies and more general effects than the real filters used to attain equality.

**Construction.** Within a collective sector send each allowed column to its Walsh vector over the D report labels, at the required remaining energy. These vectors are orthonormal. Send disallowed columns to blanks and extend the isometry within total energies. Immediately, perform [the two-report rotation](deposit-proof.md) with full eligible acceptance at each step. On the branch in which the label is correct, either color contributes a factor $1/2$ with common sign. A forbidden step removes the path. Iteration gives exactly P on that branch with no access to the correct key. Reporting an answer does not reveal whether the answer is right.

Let S raise the reference by one, annihilating its top level, and $A=(I+S)/2$. Immediate P is the ordered product of A for low and $A^\dagger$ for high, earliest factor on the right. Collective P has entries $2^{-k}\binom{k}{y-i+\sum r_j}$ with out-of-range entries zero. It depends only on the total price. For constant low or high, paths are monotone and both readers agree. For mixed orders the finite shifts fail to commute at the endpoints.

By submultiplicativity and [the one-step singular value](deposit-proof.md), no immediate sequence beats $\cos^{2k}(\pi/(2N+3))$. Alternation attains it by following a top right singular vector into the corresponding left one and back. A fresh optimal clock on each trial would attain this score for **any** order. For $N=1$ and low, low, high, high, $P=16^{-1}\left(\begin{smallmatrix}5&2\\2&1\end{smallmatrix}\right)$ with norm $(3+2\sqrt2)/16$. The collective matrix has diagonal $6/16$ and off-diagonal $4/16$. Its norm is $10/16$. Square both to obtain the proposed comparison. For a clock with no energy span the whole-record scores can still be positive because guessing is allowed.

## No incorrect full strings

A wrong label on a completed string is now forbidden for every input. For a given total x the D subnormalized columns are the Walsh matrix (normalized) multiplied on the left by $\mathrm{diag}(z_{x-h(b)})$, with unavailable rows zero. The [geometrically uniform discrimination theorem](sequence-protocol.md) gives the smallest squared singular value. Directly, average any error-free strategy over sign flips and corresponding report permutations. This preserves energy and the average success. With equal success c in that sector, the input Gram matrix must dominate $cI$ since successful outputs for different signs are orthogonal. Thus $c\le\min_{0\le h\le k}p_{x-h}$. This also covers rank deficiency. A common attenuation to the minimum followed by the Walsh transform attains equality. When all inputs are available $k\le x\le N$, the residual $x-\sum r_j$ is always in range.

For immediate readings apply the error-free filter to the surviving clock at each step. The new unnormalized probabilities are $p'_y=\min(p_{y+r_j},p_{y+r_j-1})$, common to either sign, with all unavailable entries zero. This identity extends to y outside the clock since one index there is outside. Iteration produces exactly the collective minimum over a sliding window. These immediate reports are individually unambiguous too.

For any fixed p the optimum is $\sum_{x=k}^N\min_{0\le h\le k}p_{x-h}$. Integrate the number of complete windows above threshold u over $u\ge0$. Among m levels with $p_i>u$ at most $(m-k)_+$ consecutive windows fit, by grouping the runs. Since $m\le N+1$, this is bounded by $m(1-k/(N+1))_+$. The integral of m is one. A uniform clock attains

$$
P_{0,*}^{(k)}=\max(0,1-k/(N+1)).
$$

On that preparation each success shortens the surviving uniform ladder by one. This is a statement about independent strings and a bounded clock. It does not bound the number of guesses, partially decoded messages or runs with fresh resources.

## Numerical challenges

[Solver](sequence.py) enumerates every prefix of every frequency word for [882 schedules and clock sizes](sequence-data.csv), separately multiplies the two shifts and checks the extremal and monotone orders. [252 direct checks](sequence-check.csv) evolve the incident sign, pointer and clock through explicit energy-preserving rotations on all surviving prefixes. They also propagate the collective Walsh isometry, including its blank norm. The worst discrepancy is below $2.8\,10^{-15}$. Failure columns in this diagnostic classify the first departure from a fully correct prefix, using the simulated key.

[Controls](sequence-control.csv) dephase the input clock, supply new clocks or restrict the key. For two equal signs at N = 1 and payments 0,1 in offset units, the two eligible total sectors 1 and 2 each give a two-column Gram matrix with diagonal $3/8$ and off-diagonal of magnitude $1/8$. The reciprocal measurement gives $1/4$ in each, hence $1/2$ overall. All four independent signs instead have zero unambiguous completion probability. [Versions and seeds](README.md).
