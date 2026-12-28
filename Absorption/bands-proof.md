# 30D · Total-energy matching with a continuous pulse

[Example](bands.md) · [Originality and frozen comparison](bands-protocol.md) · [Earlier discrete version](deposit-proof.md)

## Which part can be captured?

Let e be signal energy with normalized absolutely continuous density f on the positive half-line. A pure clock starts independently with energy law R, possibly atomic. The two equal-prior inputs differ by a genuine time translation $\tau$ of the signal, multiplying its energy amplitude by $\exp(-ie\tau/\hbar)$. Choose units with $\hbar=1$ below. Translating the clock together with the signal would be a different comparison. Phase calibration is relative to the clock.

Assume an isometry U between asymptotic channels intertwines their **total** free time translations for every real time. Equivalently it intertwines all total spectral projections, by uniqueness of Fourier transforms of finite matrix-element measures. The stationary event projector P requires one time label, the stipulated gain and vacuum in the signal. Thus, for any Borel set B of totals, the accepted probability in B obeys

$$
\|P\Pi_{\rm out}(B)U\Psi\|^2
\le \|\Pi_{\rm in}(B)\Psi\|^2=\int_B h(s)\,ds,\qquad
h(s)=\int f(s-a)\,dR(a).
$$

The convolution is absolutely continuous even for a discrete clock. Any successful outgoing subspace supported on a null set therefore has zero probability. In particular a sharp Q plus only countably many possible residual energies cannot work. This applies also to dense countable sets. It is the measure class of the output that matters. [Janzing's partial shifts](bands-protocol.md) already contain this obstruction. No invocation of a time-energy uncertainty estimate is needed.

## How accurately can the time be read?

Assume that over a measurable set D of total energies the absolutely continuous output has one available orthogonal direction for each label almost everywhere, with none available elsewhere. Allow the incident sector to remain on a blank, arbitrary energy-diagonal control and an invariant readout. Outcomes must meet the same energy condition for either sign. The two input vectors at s have common squared norm $h(s)$ and mutual inner product

$$
z(s)=\int f(s-a)e^{-i(s-a)\tau}\,dR(a).
$$

Indeed represent the joint input by coordinates $(s,a)$ with measure $ds\,dR(a)$ and amplitudes given by the signal wavefunction at $s-a$ times the clock's normalized direction at a. This is a direct integral, not an assumed projective measurement resolving each real s in the lab. With a mixed clock the purified calculation is an upper bound.

The best correct score C with errors allowed, and the best success H with no wrong labels, are

$$
C=\tfrac12\int_D [h+\sqrt{h^2-|z|^2}]\,ds,\qquad
H=\int_D (h-|z|)\,ds .
$$

For C the two rank-one density matrices in the span have difference with eigenvalues $\pm\sqrt{h^2-|z|^2}$. Project on the positive and negative directions to attain the binary minimum error optimum. Rejecting an available outcome cannot improve the correct score. For H the failure vectors must retain inner product z since the two success directions are orthogonal. Their mean squared norm is at least $|z|$. Choose them parallel with that common squared norm and the required phase, giving the same two-vector Gram matrix as the input once the successful terms are included. This is an isometry on the input span. At zero weight skip the sector. Collinear inputs allow guessing but never unambiguous success.

The choices can be made measurably by two-vector Gram orthogonalization, using a fixed choice on degeneracies, and completed with blank directions within each total. No coupling between different totals is needed. This proves sharpness in the stated class of abstract instruments. A causal finite-time Hamiltonian implementing these rotations is **not** inferred.

## Two equal bands

Use gap units. Write $e=5+j+u$, $j=0,1$ equally likely, with the same uniform offset law $|u|\le b/2$, $0<b<1$. A half beat corresponds to $\tau=\pi$. The clock has equal coherent amplitudes at $1+i$ for $i=0,\ldots,N$. The active totals are $6+k+u$ where $k=i+j$. Consider two output designs, retaining the originally discrete levels as available where appropriate.

* Gain 5, residual continuum around $1+k$ of full width w.
* Residual level $1+k$, meter gain continuum around 5 of full width w.

Here $k=0,\ldots,N$ on success and $w<1$. For both, acceptance requires $|u|\le w/2$. The eligible fraction of a band is $F=\min(1,w/b)$. In either design the total $k=N+1$ is inaccessible. At $k=0$ just one color is available and its prior mass is $1/[2(N+1)]$. Each $k=1,\ldots,N$ has two equal components of combined mass $1/(N+1)$. Within a pair the delay phase at the lower color is common to both terms after extracting their relative phase. Thus $|z|/h=|\cos(\tau/2)|$ inside, and 1 at a single color. Direct substitution gives

$$
C=\frac{F}{N+1}\left[\frac N2(1+|\sin(\tau/2)|)+\frac14\right],
\quad H=\frac{FN}{N+1}(1-|\cos(\tau/2)|),
\quad t_{\rm full}=\frac{F(N+1/2)}{N+1}.
$$

At the maximum-acceptance implementation wrong and blank have probabilities $t_{\rm full}-C$ and $1-t_{\rm full}$. At $\tau=\pi$ the inputs are orthogonal on the full signal. The offset-dependent phases still differ from those of an ideal two-line source. At $2\pi$ a continuous pulse need not coincide with its original ray, but the clock no longer separates these arrivals. When $N=0$ there is no phase advantage. A dephased discrete clock loses the timing advantage too.

If both terminal widths are continuous bands of widths $w_1,w_2$, the sum interval has width $w_1+w_2$ with nonzero fiber multiplicity in its interior. Use their sum for w when it is below one. A meter that displays rounded energies without supplying additional states leaves the physical D unchanged. With no continuum the positive-b answer is zero, even as $b\downarrow0$. A line source at b = 0 has a different spectral type and matches the [30A ladder](deposit-proof.md) with $F=1$. Weak convergence of energy distributions does not imply convergence on a singleton.

## Continuous initial clock and independent tests

For a flat signal on $[5,6]$, an initially pure uniform clock on $[0,1]$ with that same allowed final interval, and gain 5.5, take $\tau=2\pi$. Write $x=s-5$. On the eligible range $[.5,1.5]$ the matched length is $l=1-|x-1|$. Then $h=l$, $|z|=\sin(\pi l)/\pi$, and $t_{\rm full}=.75$. Integrating gives $H=.75-2/\pi^2$ and $C\simeq.72866450$. A [separate discrete convolution](bands-clock.csv) at 1,024 cells per input differs from the integral by less than $1.6\,10^{-7}$. The cutoff takes half weight at endpoints. The grid is a quadrature rule only.

[Direct calculation](bands.py) builds the two signal columns with their actual time phases, diagonalizes the difference or uses reciprocal vectors for zero error, completes each contraction to a unitary and propagates density matrices. It checks normalization and energy conservation. [600 settings](bands-data.csv) include held-out widths, clock sizes, an off-phase comparison and null windows. Both physical designs agree with the formulas within $7\,10^{-16}$ in that run. [Controls](bands-control.csv) retain phase reversal and dephasing. In the [broken discretization](bands-grid.csv) the zero-width result falsely includes one grid point on every odd mesh, giving $13/(16m)$ for m cells. At a finite off-grid width the matched fraction differs from the exact value by at most $1/m$. These errors are deterministic. Only the [power calculation](bands-cost.csv) uses random trials. [Replay and environment](README.md).
