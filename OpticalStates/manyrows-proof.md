# 42H · How many distinct exponential rows see every occupation?

[Guide](manyrows.md) · [Prior work](manyrows-protocol.md) · [Checks](manyrows-check.md)

## Exact scope and result

A single incident **channel** has the full one-body space $L^2(0,\infty)$ of positive angular frequencies. Use bosonic Fock space and the [42B receiver](randtime-proof.md). A storage row is the linear functional with kernel
$r_{t,z}(x)=i\sqrt{b/\pi}\,e^{-itx}/(x-z)$, $z=a-ib$ with $a,b>0$. Different passive arms get nonzero splitter amplitudes, with vacuum in unused inputs. Within a trial use at most $k$ distinct rows at at most $d$ different physical stop times. Repeated rows may be used in several arms, or a register may count several photons. For different rows at one time allow independent complex rates. For each group with its own clock allow a separate stop variable. Scan an open product of all continuous controls, independently of the common state. An exact pooled probability with full support on that product suffices by positivity.

For $n\ge2$, the least $k$ for which the experiment can guarantee that zero probability of storing at least $n$ excludes every incident sector of size at least $n$ is

$$
 \boxed{\ k_{\min}(n,d)=\max(\lceil n/2\rceil,\ n-d)\ },\qquad d\ge1.
$$

The common-stop case is $n-1$. Independent stops need only $\lceil n/2\rceil$. The intermediate trade is an [exploratory corollary](manyrows-protocol.md#follow-up-before-treating-a-partial-set-of-independent-stops). This counts distinct response functions per realization. It does not count launches, physical arms or independently populated input modes.

## Why these settings suffice

First consider a pure symmetric $n$-wave. For a group of $m\ge2$ photons at a common variable time, use one repeated row and $m-2$ independent single rows. If the amplitude is always zero, at **each fixed time and repeated row** the single rows in the remaining slots can be replaced by arbitrary bounded linear functionals by [41W totality](polescan-proof.md#why-any-open-patch-suffices-in-exact-arithmetic). Fix those functionals independently of time. The two slots left over hold a symmetric pair with zero repeated-row amplitude throughout the open time and rate ranges. By [42B](randtime-proof.md#two-intervals-suffice-even-with-the-labels-lost) that pair vanishes. Arbitrary contractions force the whole group tensor to vanish. A singleton needs only one row.

Take $r=\min(d,\lfloor n/2\rfloor)$ groups each of size at least two, summing to $n$. Each group of size $m$ needs $m-1$ rows. Totality on each symmetric group space gives totality of their products, including on the fully symmetric subspace. This uses $n-r$ rows. Passive splitting multiplies the chosen nonzero amplitude by nonzero weights and a positive combinatorial factor.

For an $N$-sector with $N>n$, vanishing of the corresponding $n$-fold coincidence means the product of those $n$ annihilators kills the state. Indeed its squared norm is the factorial moment of the registered occupations including repetitions. At fixed finite $N$ it is finite and zero when at least $n$ stored is impossible. Equivalently contract the other $N-n$ slots against arbitrary fixed tests, then apply the $n$-wave argument. Number-preserving propagation and counting see only diagonal number sectors. Nonnegative probabilities permit the proof sector by sector and pure component by pure component, without a bound on the moments of the entire source.

## One counterexample for every smaller bank

Assume $n\ge3$. Put $m=2n-3$ and choose a nonzero symmetric smooth compactly supported seed $\Phi$ in the interior of the positive orthant. Write

$$
 \Delta(x)=\prod_{i<j}(x_i-x_j),\qquad
 \Psi(x)=C\Delta(x)\prod_{i<j}(\partial_i-\partial_j)^m\Phi(x)
$$

with $C$ for unit norm. The derivative product is antisymmetric because $m$ is odd. $\Psi$ is symmetric. The product has nonzero polynomial Fourier multiplier off a finite union of hyperplanes, so it cannot kill a nonzero square-integrable compact seed. Multiplication by $\Delta$ preserves nonzeroness.

Assign the $n$ factors to $l\le k$ nonempty blocks of identical rows. In each block $G$ use the elementary partial fraction expansion

$$
 \prod_{i\in G}(x_i-z_G)^{-1}
 =\sum_{a\in G}(x_a-z_G)^{-1}
 \prod_{j\in G\setminus\{a\}}(x_j-x_a)^{-1}.
$$

For each term mark the chosen index $a$ of each block. Every difference in its denominator cancels a distinct factor of $\Delta$, so the apparent singularities at equal frequencies disappear before integration. Only marked coordinates occur in the remaining denominators.

There are $n-l$ unmarked coordinates. If $k<n-d$ they outnumber the distinct stops. If $k<\lceil n/2\rceil$ they outnumber the blocks. Either way choose two unmarked coordinates $i,j$ with the same stop. The product of all exponential phases is constant along $\partial_i-\partial_j$. In the residual polynomial at most $2n-5$ factors involve $i$ or $j$, since of the original $2n-3$ incident differences one edge to the marked index for each of $i,j$ has canceled. Integrate just $(\partial_i-\partial_j)^m$ by parts. It differentiates a polynomial of degree less than $m$ in this direction and gives zero. Compact support disposes of boundary terms. The same seed works for every assignment, pitch, width and time under the bound. At $n=2$ the excluded bank is empty.

Thus all $n$-fold storage amplitudes vanish. Multilinearity extends the cancellation to arbitrary **linear combinations of the rows already present in one trial**. Passive recombination, inefficiency, or classical processing of these registered counts cannot restore the missing signal. A direct tap of the continuum, additional storage modes in the environment or a time-dependent coupling can change the premises.

## Even the lower records can agree

Use $\tau_j$ equal to the normalized $j$-body reduction of $|\Psi\rangle\langle\Psi|$ for $0\le j\le n$, with $\tau_0$ vacuum. On one lamp choose $j$ with the parity of $n$, on the other choose the opposite parity, with probability $\binom nj/2^{n-1}$ within each parity. Send $\tau_j$. Exactly one lamp has an $n$ sector. For each $r<n$, their factorial correlation operators agree because each is $\tau_r$ times the expected falling factorial $(j)_r$. The alternating difference is zero by differentiating $(1-x)^n$ at one as in [Michael et al.](manyrows-protocol.md). The top correlation vanishes after projection to any insufficient bank by the counterexample. The output count generating polynomial has degree at most $n$. Its derivatives at all variables equal to one are those joint factorial moments. They fix every coefficient, so **every count pattern agrees**, including misses. The same reasoning after any passive mixing or fixed loss gives identical observed laws for the same subsequent dark noise and detector response.

The proof uses a multivariate wave with correlations. In a single known occupied mode an $n$-photon product already has nonzero overlap with some single row by one-body totality. A source occupying an unobserved spatial mode can evade even a large bank. These examples explain why the input channel and accessible modes matter.
