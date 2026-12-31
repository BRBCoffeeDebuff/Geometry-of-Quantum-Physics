# Relative closure, an empty reference and a sharp robust bound

[Reader](emptyarm.md) · [Checks](emptyarm-check.md) · [Literature and protocol](emptyarm-protocol.md)

Let $m\ge2$. Use the [registered assumptions](emptyarm-protocol.md). Path controls act by a strongly continuous unitary representation of the universal covering group of $U(m)$. A path of matrices starts at identity. Its endpoint together with its homotopy class relative to the endpoints specifies a control. The lifted diagonal rotations commute and have generators $Q_j$ in the convention $e^{\mathrm{i}\theta Q_j}$. This convention fixes the dimensionless order scale. The $Q_j$ strongly commute. Arbitrary single-arm periodicity has not been imposed.

### One common ambiguity

Rotate path $i$ by $2\pi$ and path $j$ by $-2\pi$ along the same ramp. This loop lies in the embedded $SU(2)$, homeomorphic to the simply connected three-sphere. It is contractible. Consequently
$$
e^{2\pi\mathrm{i} Q_i}=e^{2\pi\mathrm{i} Q_j}=Z.
$$
This is a common **central** unitary. For instance a continuous conjugation of a lifted loop stays in the discrete kernel of the covering and hence is constant. The joint spectral measure is supported on tuples whose differences are integers. In particular all fractional parts agree, even if the common fractional part has continuous spectrum.

If the prepared state is supported on $Q_b=0$ for one reference arm $b$, then $Z=I$ on its support. Centrality extends this equality to the closed span of all its passive transforms. By the spectral theorem every $Q_i$ on that subspace has only integer orders, nonnegative by hypothesis. More generally a known fixed blank shift gives the corresponding affine lattice. On a single input only the relative loop identity is needed. Extending to transformed inputs requires the centrality or a corresponding closure guarantee. If any old preparation can be embedded by appending a zero arm, with the old spectral laws unchanged and the extended controls satisfying the assumptions, every old preparation has integer orders. No tensor factorization of the entire state space is needed.

### Why the hypotheses matter

Take any conventional integer representation and multiply its action by $e^{\mathrm{i}f\Theta}$ where $\Theta$ is the unwrapped phase of the determinant along the path. Determinants multiply, so the unwrapped phases add under the group product. This adds $f\ge0$ to every order. Relative rotations and all isolated ray probabilities on a fixed $f$ sector remain unchanged. The new controls are genuine on the cover. A direct integral over $f\in[0,w]$ with constant normalized wavefunction produces continuous spectra. For a single controlled turn the bypass overlap is $e^{\mathrm{i}\pi w}\sin(\pi w)/(\pi w)$. The relative turn remains identity. A coherent bypass requires physical control of the phase convention. A projective identification on unrelated experiments does not supply it.

Thus the new input is the **relative** compact rotation law plus a calibrated zero. If only ray returns are specified, a phase in a comparison can be arbitrary. Unequal shifts on different paths preserve diagonal commutation but break covariance under swapping paths. A relative shift equal to an integer even passes the single-loop test despite failing permutation covariance. Integral orders alone do not reconstruct the whole group.

### Finite precision without assuming exact group closure

Keep just two commuting nonnegative phase generators on the preparation. Let $0<d\le1/4$, $p=\Pr(\operatorname{dist}(Q_i,\mathbb Z)\ge d)$, $a=\mathbb E\min(Q_b,d)$, and
$$
q=\mathbb E\sin^2\!\big(\pi(Q_i-Q_b)\big)
$$
be the dark probability for a coherently controlled relative loop versus bypass. For $p>0$,
$$
q\ge p\sin^2\!\big(\pi(d-a/p)_+\big).
$$
On the offending event, distance to an integer after subtraction is at least $d-\min(Q_b,d)$ by the triangle inequality. Squared sine increases on distances up to one half. It is convex on $[0,1/4]$. Conditional Jensen and the bound $a/p$ give the result. It is sharp with only these commuting assumptions. When $a\le pd$, place weight $p$ at $(Q_i,Q_b)=(n+d,a/p)$ with $n$ a nonnegative integer and the rest at $(0,0)$. When $a>pd$, use the first construction at equality $a=pd$ to saturate a **cap** on the blank mean. The inequality for an exact measured $a$ still holds. For exact relative closure it reduces to $p\le a/d$. An arbitrarily small common fractional shift on all launches excludes any inference of exact integer mass at finite precision.
