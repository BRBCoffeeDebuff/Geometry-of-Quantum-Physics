# 70C · A clock law from distances between times

[Index](README.md) · [Prior work and test design](clocklift-protocol.md) · [Program](clocklift.py) · [Data](clocklift-data.csv) · [Loops](clocklift-loops.csv) · [Rank](clocklift-rank.csv) · [Space](clocklift-space.csv) · [Trials](clocklift-trials.csv) · [Replay](README.md#replay)

**Can we recover a wave equation just by comparing times?** Prepare the same history many times. Compare its state now with its state one second later. Repeat at different starting times, then for every other delay. Suppose the match depends only on the delay. If the table of all these comparisons has finite rank, one fixed set of frequencies can generate the whole history, even if we never assumed a time evolution law.

There are two limits. The comparison already uses the ordinary pure-state rule for matching two waves. And even perfect knowledge of all the distances can leave **different** frequency assignments and phase loops. The result gives existence on one history. It does not reconstruct every interaction in nature.

![Three clocks agree that the pair match is independent of starting time. The oscillator example changes its loop phase while two different finite clocks give different fixed loop values](clocklift.png)

## What is a distance between times?

Let $P(t)$ be a continuous complex rank-one orthogonal projector for each time in an open interval I. A matched filter gives
$$
K(t,s)=\operatorname{tr}[P(t)P(s)]=\cos^2 d(t,s)
$$
with $d\in[0,\pi/2]$ the ray angle in radians. Assume $K(t,s)=k(t-s)$ and that the ranks of all finite tables of K have a common finite bound r. This is an exact mathematical hypothesis. Any one finite table has finite rank, so it cannot prove the premise.

**Conclusion.** For any $t_0\in I$ there is one time-independent Hermitian frequency matrix H on the span of the history such that
$$
P(t)=e^{-i(t-t_0)H}P(t_0)e^{i(t-t_0)H}.
$$
One can choose representatives obeying $i\dot\psi=H\psi$. In seconds H has units of inverse seconds. Adding a scalar to H changes no ray. The standard derivation goes forward in one line by cancelling equal pieces of unitary evolution. The question here is the converse.

## Proof on a time window

1. The real Hilbert–Schmidt span of the projectors has dimension at most r by their Gram matrices. Choose a basis of projectors at interior times. Their vector ranges span a space of dimension at most r containing every state, even if the ambient space is infinite.
2. For small h shift the basis times by h. Their Gram matrix is unchanged. This defines an orthogonal map $O_h$. For **any** allowed pair $t,t+h$, inner products with every shifted basis element show $P(t+h)=O_hP(t)$. On a smaller neighborhood of zero the group law follows on the basis. A continuous local one-parameter orthogonal group is an exponential $O_h=e^{hL}$ with L real skew. For example choose a small matrix logarithm near the identity. Commuting nearby maps make the logarithm locally additive and continuity makes it linear. Chaining small steps gives $P(t)=e^{(t-t_0)L}P(t_0)$ throughout I, with the exponential acting on the **real projector space**.
3. This formula extends to all real t as a finite sum of real-frequency exponentials. Hermiticity, trace one and $P^2=P$ persist by analyticity, hence it is still a pure projector. Every simultaneous shift preserves all pair values. This is a mathematical extension of the model and gives no guarantee about changes to a real apparatus outside I.
4. For any ordered tuple the cyclic trace of its shifted projectors has constant modulus and is a finite exponential sum in the shift. A nonzero such sum with constant modulus has one frequency, because the largest minus the smallest frequency could not cancel in its squared modulus. For coincident times the trace is one. The zero-frequency coefficient therefore stays nonzero near coincident tuples. Every other coefficient vanishes there, hence everywhere by analyticity in the tuple. The finite list of possible frequencies depends only on L and tuple length. This is the [70A argument](turnloops.md) without any periodicity assumption.
5. All cyclic traces are thus preserved. Connectedness and the path rephasing proof in [70A](turnloops.md) give a unique continuous projective unitary for each shift on the vector span. Lift this homomorphism from the simply connected real line through $SU(d)\to PU(d)$ for vector dimension $d>1$. The lift through the identity is multiplicative by uniqueness and equals $e^{-itH}$ with H Hermitian. The constant one-dimensional case uses zero H. This last step is what permits a wave equation on **vectors**.

A necessary and sufficient scalar test for a continuous finite-rank stationary candidate k with $k(0)=1$ to arise from a pure history is therefore
$$
k(h)=\left|\sum_a p_a e^{-i\omega_a h}\right|^2,\qquad p_a>0,\quad \sum_a p_a=1
$$
on the observed differences, for a finite list. Necessity uses the spectral theorem. Sufficiency follows by taking vector components $\sqrt{p_a}e^{-i\omega_a t}$. This existence criterion does not determine a unique list.

## How the picture fails

* **Positive kernels.** $k(h)=.6+.2\cos h+.2\cos 3h$ lies between .2 and 1 and is positive semidefinite of rank five by its Fourier coefficients. It cannot be a pure clock. All positive gaps in a finite frequency list would appear with positive weights. Three ordered frequencies require the sum of two positive gaps to be another gap. Nothing in $\{1,3\}$ allows this, and two frequencies give just one gap. Equality on an interval suffices by analyticity. Positivity of an ordinary Gram table is weaker than purity.
* **A fixed clock is not necessarily shortest.** In [60D](angles.md) weights $(.64,.32,.04)$ and $(.16,.68,.16)$ at $0,1,2$ have the same k and different loop phases. Each has constant speed $\sqrt{\operatorname{Var}H}=\sqrt{.32}$ from the small-delay expansion of the overlap. Over $2\pi$ the length is $2\pi\sqrt{.32}$, yet the end-to-end distance is zero. A wave can traverse a loop. Stationarity alone gives no global minimization.
* **Removing finite rank.** Use coherent oscillator displacements $\alpha(t)=(\cos t+i\cos 2t,\sin t,\sin 2t)/\sqrt8$. Mean occupation is $1/4$. The squared match is $\exp[(\cos h+\cos 2h-2)/4]$, independent of the start, with infinitely many harmonics. By [70B](cloudloop.md), the cyclic product for $0,\pi/2,\pi$ is $e^{-1-i/2}$. Moving all three times forward by $\pi$ gives $e^{-1+i/2}$. This rules out even an infinite-dimensional fixed unitary group generating **these rays**. The same k is achievable by different rays using separate real quadratures and a unitary rotation of each frequency pair. A time-dependent preparation is allowed in the counterexample.
* **Space.** If continuous pair matches depend only on straight-line separation in a Euclidean open ball of dimension at least two and have finite rank, they are constant. The basis argument in step 2 gives commuting local translations and simultaneous diagonalization, hence a finite sum of spatial exponentials. Exact rotations of the displacement locally preserve it. By uniqueness of finite exponential sums, the finite set of wave vectors is rotation invariant. A nonzero vector has infinitely many rotations. Only zero remains, giving $K=1$. This agrees with the [known radial kernel result](clocklift-protocol.md). Ordinary waves can use a continuum of directions or a directional source. A circular continuum in a plane gives $J_0(k|x-y|)^2$ by angular averaging. This argument concerns a proposed map from positions to states. It does not restrict the spatial dimension of a light ray.

## Numerical and instrument checks

The [program](clocklift.py) uses seed 70003. Fit shifts on the real span using complex coordinates for full projector matrices, **not** an inversion of pair counts into a unique H. Matrix logarithms at four steps recover projector evolution. Comparing against direct Hermitian exponentials at 100 held-out times per example gives worst Frobenius error below $1.6\times10^{-12}$ for commensurate and irrational gaps. Tiny steps increase roundoff. A warped clock $t+.19\sin 8t$ agrees on eight sampled times and fails between them. A fixed-radius angular sum with 16 plane waves has simulated directional spread only $7.85\times10^{-9}$ at $k|x-y|=4$. The numerical rank table uses $10^{-9}$ and misses very small oscillator harmonics. The first oscillator check caught a normalization error from counting three coordinates equally. The code now computes each displacement norm and verifies it against $1/4$.

**One proposed measurement.** Use the [controlled cyclic readout](cloudloop.md) with all components accessible. Randomly choose the original or shifted triple, and measure the imaginary part, reversing the sign for the original. At .8 joint efficiency count misses with independent unbiased signs. Any fixed unitary orbit gives zero mean. The oscillator gives $.8 e^{-1}\sin(.5)\simeq .14110$. Independently calibrate relative times, quadrature sign, product preparation, phase references, efficiency and missed and multiple responses to .01 total mean bias. Reject equal quadratures at 3,195 positives in 6,000 independent blocks. The [binomial risks](clocklift-trials.csv) are below .00001073 and .000000121 for the specified cases. A phase difference alone could indicate external driving, memory or drift. It cannot identify the oscillator mechanism uniquely.

**Decision.** A simple time geometry can imply a constant generator conditional on a finite-rank, stationary pure-state geometry. The Born overlap, common time calibration and the passage from frequencies to physical energies remain inputs. A unitary representation on one trajectory does not explain discrete single outcomes. Spatial homogeneity and isotropy actually exclude the nontrivial finite model on a region. No spacetime shortcut for light follows.
