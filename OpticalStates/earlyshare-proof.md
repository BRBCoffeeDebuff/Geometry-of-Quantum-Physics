# 40S · A past bound and a spectral threshold are incompatible

[Reader](earlyshare.md) · [Screen](earlyshare-protocol.md) · [Measurements](earlyshare-check.md)

## Model and two distinct readings

Use dimensionless angular frequencies in units of $\Omega$ and times in $1/\Omega$. Let $f(E)$ be a scalar input in $L^2((a,b),dE)$ for $0\le a<b\le\infty$. As in [40R](chirplimit-proof.md) a fixed linear isometry preserves spectral projections of the total frequency. It maps the input to two output axes with an empty arm and a possible pair amplitude $A_f(x,y)$ for positive frequencies $x,y$ on separate factors. In that sector $E=x+y$. Start with packets supported within compact subintervals. Allow the full linear span, with no restriction on relative phases. No scale invariance, rank or smoothness bound is needed.

Use $\mathcal F$ with kernel $e^{-iEt}/\sqrt{2\pi}$ and zero extension. For $j=0,1$ write
$$
I_j(f)=\int_{-\infty}^{t_i}\left|\mathcal F(E^{j/2} f)(t)\right|^2dt .
$$
For $j=0$ this is the unconditional early canonical arrival probability on a normalized single input. For $j=1$ it is an early mean travelling energy in units of the chosen action times $\Omega$. The latter assumes the free chiral field intensity prescription with amplitude weight $\sqrt E$. It integrates to $\int E|f|^2dE$. No reweighting by the number of **detected** events is allowed.

For the first output in the pair sector define
$$
O_{j,c}(f)=\int_{y>c}\int_{-\infty}^{t_o}
\left| \mathcal F_x (x^{j/2} A_f)(t,y)\right|^2 dt\,dy .
$$
The spectator stays unmeasured. Its spectral subsets contribute additively since the observable acts as identity there. Thus $O_{j,c}$ is bounded by the full first-port reading and by any total including that reading with other nonnegative terms. No postselection is required. For energies of a free travelling mode with at most one excitation per arm the normally ordered quadratic intensity reduces to the indicated positive form. The terms changing the occupation by two have zero expectation. A more general field state, interference of different channels at a local meter or interaction energy can defeat this decomposition.

## Theorem

Suppose a finite $C$ and prescribed finite cuts $t_i,t_o$ give
$$
O_{j,0}(f)\le C I_j(f)
$$
for **all** packets just specified at either fixed choice of $j$. A bound on the full reading implies this hypothesis. Then the pair has no component with $y>a$. In particular for $a=0$ the pair sector vanishes. If the same bound holds on both arms when $a>0$, any pairs satisfy $x,y\le a$, so conversion to a pair is impossible above total $2a$. The finite lower edge matters. A detector sensitive only to an exact subband also changes which terms can be excluded.

### Density lemma

On any past half-line the restrictions of Fourier transforms of spectra supported in any nonempty bounded open interval $J$ are dense in the complex $L^2$ of that past. Indeed an orthogonal vector extended by zero to the future has inverse transform vanishing on $J$. After moving the cut to zero, this is a Hardy boundary value by half-line support. Vanishing on an open interval forces it to be zero.

For the last step one can use the Cauchy integral of the boundary value. In its own half-plane it recovers the Hardy function up to orientation, and on the other side it is zero by the half-line Fourier support. Because the boundary value vanishes on $J$, the integral extends through each smaller interval. Cauchy–Schwarz controls the tails and there is no nearby pole. Analytic continuation from the zero side makes the original function zero. This also proves the dual assertion that a one-sided spectrum with vanishing waveform on an open time interval is zero. See the [support theorem in the literature screen](earlyshare-protocol.md).

### Apply the lemma

Take $a<c<b$ and choose $J$ with closure inside $(a,c)$. For any target $f$ choose $h_n$ supported on $J$ so that $I_j(f+h_n)\to0$. Multiplication by $E^{j/2}$ is invertible with bounded inverse there. Every $h_n$ is unable to populate $y>c$, since that would require $E>c$. Thus
$$
O_{j,c}(f)=O_{j,c}(f+h_n)\le C I_j(f+h_n)\longrightarrow 0 .
$$
For almost all $y>c$ the weighted first-arm waveform is zero on the past half-line. Its frequencies are positive. The dual uniqueness assertion forces that entire slice to vanish. Countably many $c\downarrow a$ prove the result. Extend the zero projected amplitude by continuity of the isometry to all allowed inputs. The argument tolerates fixed delays and unequal fixed cuts. It even works if the output is integrated on just a nonempty open time gate, provided the inequality is uniform.

The cancelling packets may have arbitrarily large full norm. The comparison for unit input extends to them by homogeneity. After normalization both early probabilities may be tiny. The proof gives an unbounded **ratio** for a nonzero thresholded branch, with no universal minimum absolute surplus. An additive allowance proportional to the full norm is a different question.

## What would supply the inequality?

* A passive causal linear filter on the **full** time line with gain bound one satisfies the cumulative norm inequality at equal retarded cuts. Truncate the input after the cut, use causality on the past and contractivity on the whole line. The truncated signal need not have positive spectrum. Causality of an extension to all such signals is a substantive premise.
* A device with an energy ledger $S(t)=S(-\infty)+I_1(t)-O_{\mathrm{total},1}(t)$, $S(-\infty)=0$ and $S(t)\ge0$ gives the needed comparison for the specified energies. This requires a common retarded cut, all supplies included, and positive additive output readings. Final energy conservation only fixes the ledger at the end. Neither relativistic no-signaling nor positive **total** Hamiltonian establishes that a vacuum-subtracted local storage term is nonnegative throughout.
* With both outputs empty or singly occupied, the result is compatible with an ordinary lossless beam splitter on one photon. Its output $b_0 f\otimes|0\rangle+b_1 |0\rangle\otimes f$ satisfies the total energy comparison with equality for constant coefficients satisfying $|b_0|^2+|b_1|^2=1$. If one also requires [all-scale covariance](fraction-proof.md), no other frequency dependence is available on the axes in this simple multiplicity. The weights remain free. A classical meter can split a single history into two scaled amplitudes with arbitrary mean fractions and satisfy the same energy ledger. That is a different map of states and readings.
* Quantizing the receiver can produce other states and other readouts. Working inside a narrow envelope band, adding a classical drive, measuring a covariant time other than the stated one, allowing negative local contributions or storing a positive reserve all require revised arguments. No selection of one enduring result follows from the support theorem.
