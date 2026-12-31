# 28I · Why all pair measurements miss the phase

[Physical reading](hidden.md) · [Prior work](hidden-protocol.md) · [Sign verification](hidden_bounds.py) · [Enclosures](hidden-bounds.csv)

## Apparatus and claim

Take the [28E register model](train.md), two equal resonant links, two receiver oscillators initially empty, three independent excited sources and one fresh column per source. No loss or intermediate record. Work in the interaction picture. Each pulse area is the integral of the collective angular coupling, in radians. The coupling per link is smaller by $\sqrt2$. Each site records either its still-full source (0), or an active output with either of two labels. The receiver modes are discarded at the end. Apply a local phase $e^{i\delta}$ to both active labels of site 3, leaving 0 fixed.

**Claim.** There are finite positive pulse areas for which every two-register state and every population is independent of $\delta$. The state for $\delta=0$ is genuinely tripartite entangled. Randomizing between 0 and π with equal probabilities gives a state separable across $3|12$. This remains true when the two labels are kept. It proves the impossibility of deciding between these cases from pair density matrices alone, even supplemented with the full count-string law.

## Construct the cancellation

For a preceding total j the bright two-level rotation has angle $\lambda_j A$ for area A, with $\lambda_0=1,\lambda_1=\alpha=\sqrt{3/2},\lambda_2=\beta=\sqrt2$. This follows by normalizing the sum of creation operators with orthogonal output labels. The squared norm on the j sector is $(j+2)/2$ times the input squared norm. Each transfer contributes a factor $-i$ that is common within its final total. Different totals are incoherent after tracing the oscillators. Drop that common phase.

Write the three areas $A,B,C$. The four real amplitudes after the first two pulses, ordered as 00, 10, 01, 11, are

$$
u=\cos A\cos B,\quad w_1=\sin A\cos(\alpha B),\quad
w_2=\cos A\sin B,\quad v=\sin A\sin(\alpha B).
$$

Choose $(\cos A,\sin A)$ proportional to $(\cos(\alpha B),\sin B)$, allowing an overall minus to put A in $(0,\pi)$. Then $w_1=w_2=w$. With $D^2=\cos^2(\alpha B)+\sin^2 B$ we have $(u,w,v)=\pm(U,W,V)/D$, where

$$
U=\cos(\alpha B)\cos B,\quad W=\cos(\alpha B)\sin B,\quad
V=\sin B\sin(\alpha B).
$$

The third pulse gives the following binary history amplitudes before applying the local phase.

| Transfer count | Strings in order | Amplitudes |
|---|---|---|
| 0 | 000 | $e=u\cos C$ |
| 1 | 100, 010, 001 | $(x,x,a)=(w\cos(\alpha C),w\cos(\alpha C),u\sin C)$ |
| 2 | 011, 101, 110 | $(y,y,z)=(w\sin(\alpha C),w\sin(\alpha C),v\cos(\beta C))$ |
| 3 | 111 | $\ell=v\sin(\beta C)$ |

Only strings with last bit one acquire the phase. Form the density matrix as a sum of the four unnormalized projectors, one per row. Trace site 2. In pair 13 the element between 01 and 10 becomes $e^{i\delta}(xa+yz)$. These are the alternatives with the omitted site respectively 0 and 1. The same reasoning applies to pair 23. No other off-diagonal depending on that phase survives a pair trace, because the two strings must have equal total. Pair 12 is unchanged by any local trace-preserving operation on 3.

Thus it suffices to find a zero of

$$
F(C)= U\cos(\alpha C)\sin C+V\sin(\alpha C)\cos(\beta C),
\qquad xa+yz=WF(C)/D^2.
$$

Take $B=29\pi/16$. The [rational bounds](hidden-bounds.csv) give $D^2>.9028$. At $C/\pi=1.3636334502549$ and $1.3636334502550$, respectively, $10^{14}F$ is between 13.10 and 13.11, then between −14.21 and −14.20. Hence a root exists between those points. We choose **any** such root. No uniqueness or floating point zero is needed.

The [verifier](hidden_bounds.py) uses the [28E integer intervals](train_bounds.py). Machin's formula and alternating arctangent sums enclose π. Integer square roots bound the three radical scales. Every trigonometric argument is between zero and ten. Taylor polynomials through degrees 94 and 95 have remainder bounded by $10^{d+1}/(d+1)!$ for degree d. Over the entire bracket, enlarge each value at the left by twice the width in radians since all three scales are below two. Divide by the positive normalization interval with outward rounding. At no point is A rounded in the proof.

## Lifting to all physical labels

From [28C](urn.md) and [28E](train.md), the physical state is an average of the binary state embedded at all three sites using the **same** isometry $V_b$ taking 0 to 0 and 1 to the active direction $\bar b$ for a unit complex two-vector b. For vacuum the average is uniform on rays. Equivalently, for total s, the physical block in placement and ordered labels is the binary outer product tensored with the normalized symmetric projector on s labels. The oscillator contraction between ordered words with identical label counts is the corresponding product of factorials divided by $(s+1)!$. Different counts give zero. These are exactly the matrix entries of that projector divided by $s+1$.

Tracing a site commutes with the isometry average, which preserves normalization. Hence the **complete** physical pair matrices are fixed. They are also individually separable. For pairs 13 and 23 the embedded binary state is diagonal. For 12 the determinant criterion of [28D](when.md) gives

$$
(e^2+a^2)(\ell^2+z^2)-(x^2+y^2)^2 > .02186.
$$

After randomizing the last sign, the binary state is a sum over the last bit of a positive two-site operator times a last-site projector. Every common isometry maps each such term into a product across $3|12$. Averaging preserves separability across that cut. Merely observing block diagonality in an unresolved active subspace would not suffice for this step.

## What the joint apparatus recovers

From the two matrices in [28G](robust-proof.md) at $x_{\rm witness}=1/4$, the score for this preparation is

$$
S=S_0+H\cos\delta,\qquad
S_0=-\tfrac12(e^2+\ell^2)-x^2-y^2-\tfrac14(a^2+z^2),\qquad
H=\sqrt3(xa-yz).
$$

At cancellation $H=2\sqrt3\,xa$. The verified intervals give $.114982942515\le S(0)\le .114982942519$ and $S_0<-.37291$. The biseparable ceiling is zero. Every fixed phase gives the same entanglement class by local unitarity, even where this one witness is negative. For a random phase multiply the harmonic by the complex first moment before taking its real part.

For another observable let $L=\sum_{i=1}^2\sum_{j=0}^2(-1)^{[j\ne0]}|ij0\rangle\langle 0ji|$. The middle label stays put. The mean of $L+L^\dagger$ is $2(xa-yz)\cos\delta$, and that of $i(L^\dagger-L)$ is $2(xa-yz)\sin\delta$. The shared label direction in each isometric copy has unit norm. Omitting the sign on the middle bit would give zero. This operation reads phase and has no universal entanglement threshold stated here.

As a check, the trace distance from the zero-phase state equals $2\sqrt2(|xa|+|yz|)|\sin(\delta/2)|$. In each nontrivial count block the difference connects the normalized symmetric sum of the first two placements to the last. Its two nonzero eigenvalues are opposite, of magnitude $\sqrt2|xa||e^{i\delta}-1|$ or $\sqrt2|yz||e^{i\delta}-1|$. The tensor factor of trace one leaves the trace norm unchanged. For a random sign use 1 in place of $|e^{i\delta}-1|$.

## Two failures

1. If $0<A,B,C<\pi/(2\beta)$, all amplitudes in the table before the phase are positive, even without the balancing restriction. The two terms in either pair cannot cancel. A sign change is essential for this real resonant design.
2. The **literal** balanced binary example of [28H](boundary-proof.md) requires nonzero amplitudes for 001 and 110 but zero weight at both 000 and 111. This demands $\cos C=0$ and $\sin(\sqrt2 C)=0$ at the same time. The irrational frequency ratio forbids it. At least one additional total must occur. Our construction retains both. All runs enter the comparison.
