# 36Z · From one finite multimode return to a common transmission

[Reader's account](multi.md) · [Frozen comparison](multi-protocol.md) · [Numerical checks and experiment](multi-check.md)

## Domain and conclusion

Consider a fixed finite set of $m$ modes, in real coordinates ordered by cosine and sine pairs. Use [36M, premises 1 and 2](silent-proof.md#premises-and-claim) including continuous quiet functions, arbitrary passive controls, blank inputs, independently displaceable modes and the discard integral. In particular $Q_X(z)$ is the probability of all quiet against reference $z$, normalized relative to $d^{2m}z/\pi^m$. Write $G(z)=\exp(-|z|^2)$ for blank. Require conditioning on any recorded pattern of positive probability on some outputs to give valid remaining scans for local tests. Assume:

* The available repeatable device takes displacements of **any available input** to displacements by a fixed real nonpassive symplectic matrix. This is equality of the resulting scans for all settings, not a first-moment statement. By the [standard finite Bloch–Messiah reduction](multi-protocol.md), surround the device by passive controls to give a device $F$ with displacement matrix $D=\bigoplus_i S_i$, where $S_i=\mathrm{diag}(g_i,1/g_i)$ with $g_i\ge1$.
* Classical randomization averages the scans. Allow independent displacement lotteries distributed as measured scans, including blank. Equal scans substitute for each other under use in the device. The assumptions hold on repeated uses, with no finite bound on the length of a circuit. Every circuit used is finite.
* On blank, $FJF$ gives all quiet with certainty at zero setting. Here $J$ is the direct sum of positive quarter turns. This is a statement about the device **in its passive input and output bases**.

Then there is one scalar $a\in[0,1]$ such that for every word with wave matrix $L$ built from the device and passive controls, on every available input,

$$
\phi_{\mathrm{out}}(k)=\phi_X(L^T k)
 \exp\left[-\frac{2-a}{8}(|k|^2-|L^Tk|^2)\right],\qquad
\phi_X(k)=\int e^{ik^T z}Q_X(z)\frac{d^{2m}z}{\pi^m}. \tag{1}
$$

This gives the isolated single-mode drive of [36U](echo-proof.md) with identity on the other arms. For arbitrary external spectator modes assume the same shift and substitution rules on joint inputs with displacement matrix $D\oplus I$ and that the blank echo extends to joint blank. Then (1) also holds there, with the same $a$ and identity on those modes. A single test on a bare device does not verify these premises.

## 1. Why a single probability supplies the full return

The echo condition makes every single arm quiet with probability one at its zero setting. By the discard rule that probability is independent of any other displacement. Condition on any other arms being quiet at arbitrary settings of positive marginal probability. The arm in question is still quiet at zero with certainty. The **one-mode** conclusion of [36M](silent-proof.md#a-weak-tap-gives-the-local-inequality) makes its normalized conditional scan precisely $e^{-|z_i|^2}$. Indeed a positive unit-trace matrix with vacuum diagonal one has every other row zero. At zero marginal probability the entire slice vanishes by positivity of the records. Peel off one factor and repeat on the marginal. The echo scan is $G$. This step does not use a multimode state representation.

## 2. The shape of the drive

Write $f=Q_{F(0)}$. The [exchange of random displacements](reverse-proof.md#exchange-the-distributions) in $2m$ real dimensions gives

$$
Q_{F(X)}*(D_*G)= f*(D_*Q_X).
$$

Both original recipes have input scan $Q_X*G$. The equality at output follows by substitution and covariance of shifts. The Fourier transform of $G$ never vanishes. Insert $X=JF(0)$ to get

$$
f*((DJ)_* f)= G*(D_*G).
$$

The right side is Gaussian. Cramér's theorem on each real linear projection makes $f$ Gaussian, with zero mean since $(I+DJ)\mu=0$ and $(DJ)^2=-I$. Its covariance is nonsingular since it has a density. With $A=4\operatorname{Cov}(f)$ and $Y=A-2DD^T$, the update is

$$
\phi_{F(X)}(k)=\phi_X(D^T k)e^{-k^TYk/8}.
$$

The symmetric matrix $Y$ can be indefinite. The factor can exceed one by itself. The equality applies to actual available inputs. Passive steps have $Y=0$. Denote a circuit by $(L,Y_L)$ for now, allowing different values of $Y_L$ for different words with the same $L$. Composition of a second step after a first gives

$$
(L_2 L_1,\ Y_2 + L_2Y_1L_2^T).
$$

This is the standard Gaussian composition formula derived here on the measured domain. No Gaussian assumption on $X$ is used.

## 3. An amplitude loop cannot add hidden noise

The measured blank return and $DJD=J$ imply that $FJF$ agrees with $J$ on all available scans, since they have the same shift matrix and output on blank. Thus $J^{-1}FJ$ is a two-sided inverse of $F$ on scans. For the other order use $J^{-1}=-J$ and the commutation of $-I$ with the centered update. Every word therefore has an implementable inverse.

Any word with wave matrix $I$ adds some $Y_0$ to four times the scan covariance on blank. Repeat it $n$ times, or repeat its inverse $n$ times. Both $2I+nY_0$ and $2I-nY_0$ must be positive semidefinite for every positive integer $n$. Hence $Y_0=0$. Comparing two words by composing one with the inverse of the other proves uniqueness of $Y_L$.

A sign change in just one mode commutes with $D$ and is passive. Compare the two possible orders. The added matrix must be invariant under each sign change, killing every cross block of $Y$. This handles equal gains without choosing a unique basis in a degenerate subspace.

## 4. Why the scalar must be common

The marginal on an active mode now satisfies the one-mode return argument. In detail, set all other Fourier variables to zero. Its rule depends only on that marginal, and the intervening rotation can be varied in just that mode. [36U, steps 2 and 3](echo-proof.md#2-a-stationary-maximum-excludes-the-cross-term) give

$$
Y_i=(2-a_i)(I-S_i S_i^T),\qquad 0\le a_i\le1 .
$$

Stationarity of a probability one excludes a cosine–sine cross term and the independent weak-tap inequality gives the interval. For an inactive block $g_i=1$, the return gives trace two for $V=A_i-I$. The tap gives $\det V\ge1$, hence both eigenvalues are one and $Y_i=0$.

Take two uses of $F$. In every arm except $i$ put a quarter turn between them and undo that turn at the end. These blocks return exactly to identity on wave and scan. In arm $i$ use an intermediate angle $\theta$. The wave matrix $S_i O_\theta S_i$ has positive singular values $h,h^{-1}$ with $h\ge1$ and

$$
h-h^{-1}=(g_i^2-g_i^{-2})|\cos\theta| .
$$

This follows by taking the squared Frobenius norm and subtracting two. Two passive end rotations select the diagonal representative $S(h)$ since the determinant is one. Thus every $1<h\le g_i^2$ is attainable in two uses, and the block formula telescopes with coefficient $2-a_i$. By a passive swap we can put the block on any output arm.

For any two active arms choose $1<h\le\min(g_i^2,g_j^2)$. The two circuits implement exactly the same wave matrix. Step 3 forces equality of their added matrices. Since $I-S(h)S(h)^T\ne0$, $a_i=a_j$. With one active arm the conclusion is immediate. Telescoping now gives (1). One marginal blank probability after a single use determines $a$ by [36U, step 4](echo-proof.md#4-every-word-and-every-available-input). For any desired gain above this two-use range, concatenate sufficiently many smaller stretches.

For external spectators repeat step 2 jointly. Joint vacuum determines the noise matrix, and the spectator diagonal is passive. The same sign changes and local tests suffice. Restricting the joint experiment to its active marginal identifies the same $a$ provided that appending unused blanks does not change the original marginal. This consistency, or product independence of the device on blank spectators, is required. Passive controls within the original arms and local spectator rotations suffice in this extension.

## 5. Scope and failure cases

* Equation (1) needs no clean single-frequency actuator. It needs finite active symplectic control, passive access to the singular modes and exact repeatability. A measured near return cannot establish the exact theorem. [Rare displacements](multi-check.md) defeat bounds on mean energy and very long words.
* Taking $a=0$ yields ordinary random amplitudes with the same blank on readout. For $a>0$ the representation by standard quantum optics before common attenuation follows with the **additional** joint availability and conditioning hypotheses of [36V](latent-proof.md). Every $a$ has an ordinary realization. No lower bound on $a$ follows from a perfect return.
* If all gains are one, the argument gives a passive operation with no parameter to measure. If the only accessible rotations preserve two disconnected groups and swaps or common implementations are unavailable, two separate receivers with different losses can satisfy their own echo tests. The common scalar used access to the same target mode.
* A finite passive basis change may require calibrated frequency conversion and external power. An infinite-bandwidth clock has neither the finite list of ports nor the guaranteed scan action assumed here. [36Y](isolate-proof.md) concerns the real waveform space. Truncating the physical controller does not by itself put it in this theorem.
