# 74O · What a receiver can learn without the gain label

[Index](README.md) · [Prior work and test design](localcopies-protocol.md) · [Program](localcopies.py) · [Data](localcopies-data.csv) · [Fit](localcopies-coefficients.csv) · [Held-out inputs](localcopies-holdout.csv) · [Blur](localcopies-blur.csv) · [Trials](localcopies-trials.csv) · [Replay](README.md#replay)

**There is a simpler way to test the problem with the sweep. We can stay in one laboratory.** Put two different source recipes behind a screen. Give the detector the wave, with no message identifying the recipe. For a single two-mode excitation the recipes below are indistinguishable by *any* fixed quantum meter. Yet the proposed deposit rule treats them very differently. Sending extra copies lets an ordinary meter imitate some of the rates. It still cannot deliver the entire family of analog records.

![The difference that any binary reading can attain grows with the number of copies. Common noise removes much of the visible distinction in the particular threshold event.](localcopies.png)

This clarifies which geometric information the controller was using. An oscillator programmed with the incoming **squared gains** has been given more information than a receiver facing an unknown quantum state. No distant preparation or faster-than-light argument is needed here.

## First use one bit

Let the source independently choose $p=.70$ or $.02$ as the experimental group, concealed from the instrument. Within each group draw $r=p$ or $1-p$ with equal probability, then prepare
$$
 |\psi\rangle=\sqrt r\,|L\rangle+e^{i\phi}\sqrt{1-r}\,|R\rangle
$$
with a uniform phase. On one launch all $k$ copies are of **this same draw**. Use the same detector, no correlated auxiliary signal and all launches. Ask only whether both readings reach .20. The target rates are those of [the programmed duration-32 sweep](gaincurve.md#a-certificate-that-does-not-need-exact-readings). Extra copies are a resource given to the comparison meter, not a claim that the sweep uses $k$ excitations.

For one copy, averaging gives the same $I_2/2$ in both groups, hence exactly the same distribution for any instrument. For $k$ copies expand the tensor power by the number $j$ of left factors. All words with count $j$ have identical amplitude. Their unit normalized sum is a single orthogonal vector $D_j$. Averaging the phase kills different-count coherences. It suffices to use $k+1$ equally spaced phases. The two group density operators are diagonal in this same basis, with weights
$$
 W_{p,j}=\tfrac12{ k\choose j}
 (p^j(1-p)^{k-j}+(1-p)^jp^{k-j}).
$$
Thus **every** fixed event has probability $\sum_j W_{p,j}h_j$ for some $0\le h_j\le1$. Conversely every such vector works by counting the arms and reporting the event with probability $h_j$. This is the commuting case of the [ordinary state discrimination theorem](localcopies-protocol.md). No further joint interference measurement can improve this test.

The maximum possible difference is the sum of the positive differences of the weights. At two copies this is $2(.70)(.30)-2(.02)(.98)=.3808$. The guarded target difference is at least
$$
 (2275-507)/4096-2(.02)=.391640625 .
$$
It exceeds even the two-copy optimum. The fractions include .01 worst-case error in each action meter. The additional .02 at each setting permits arbitrary corrupted launches on the sweep side. The quantum limit assumes the specified input ensembles exactly.

| Copies | Largest possible rate difference | Best maximum error at the two nominal rates |
|---:|---:|---:|
| 1 | 0 | .26270 |
| 2 | .3808 | .10726 |
| 3 | .5712 | 0 |
| 4 | .67417 | 0 |

The [fit](localcopies-coefficients.csv) targets the 1,024-node estimates .633789 and .108398, not every point in the certified intervals. With three copies answer yes with probability .054314 if all counts agree and .974116 otherwise. This gives the two nominal rates. On [held-out settings](localcopies-holdout.csv), the prediction at .17 is .443666 against .440430, and at .50 it is .744165 against .695313. The failure at .50 costs about 4.9 percentage points. These are grid comparisons. The fit does not prove a three-copy realization of the continuum model. If the group label is transmitted separately even a trivial receiver can attain unit contrast.

## The exact two readings are much more demanding

Fix any $0<T<\infty$. Let $\mu_p$ be the target distribution of the two exact normalized deposits from [74N](gaincurve.md), using a density for the hidden share. We can take the pure gain setting itself or the equally swapped mixture. Put $\mathrm{TV}(P,Q)=\sup_E|P(E)-Q(E)|$. For **any** fixed quantum measurement on a separable Hilbert space with arbitrary normal input states $\rho_p$, its output laws $M_p$ obey
$$
 \boxed{\mathrm{TV}(M_p,\mu_p)=1\quad\text{for all but at most countably many }p.}
$$
In particular the minimax error with the full continuum of gains is exactly one. This includes any fixed number of copies and an independent ancillary apparatus. It says nothing about practical resolution until we specify the readout. The distinguishing event can depend on $p$ and the candidate meter.

**Proof.** By [74N, steps 1–3](gaincurve.md#exact-result-at-every-positive-finite-duration), the analytic map $Q(x,p)$ from share and gain to two deposits has nontrivial Jacobian determinant. Choose an interior $x_*$ where the determinant is nonzero at some gain. At this fixed $x_*$ it can vanish at only countably many interior gains, since zeros of a nontrivial one-variable analytic function are isolated. At every remaining $p$ it is nontrivial in $x$, so only a zero-probability set of shares is critical. Remove the corresponding countable reflected exceptions for a swap.

The regular domain has a countable cover of open patches on which $Q$ is a diffeomorphism onto an open image. Within one patch, the images of the different fixed-$p$ slices are **disjoint Borel sets**. Any fixed probability measure $\nu$ can give positive weight to only countably many of them. Union over the patches. Outside a countable set of gains, $\mu_p$ is concentrated on a countable union of these $\nu$-null sets, also including the reflected gain for the swapped case. This holds for each fixed $\nu$. It does not require all the entire curves to be disjoint.

Take $\nu$ to be the output law for a faithful state, for instance a normalized sum of basis projectors with strictly positive summable weights. If $\nu(E)=0$, positivity makes every diagonal of the event effect zero, hence the effect is zero. Thus $M_p\ll\nu$ for every normal input. Different inputs need not have identical supports. They must have a **single dominating measure**. The slice argument gives mutual singularity and proves the statement. This strengthens the almost-everywhere conclusion of 74N for any particular comparison measure.

The result excludes a real-valued gain supplied as an exact external classical control. A continuum of distinct perfectly readable settings cannot be encoded by normal states on separable space. It also excludes no real oscillator experiment with a finite list of settings and a separate classical controller.

## Can enough ordinary noise repair the discrepancy?

**Exact agreement still fails for every fixed finite number of qubit copies**, even if the target readings are blurred by adding an arbitrary common independent random pair. The two noise components may be correlated. The output here includes the full resulting real pair without clipping or rounding.

1. For any finite selection of gains one can choose the next gain so its target law is singular to the average of the previous laws, by the patch argument. Thus there are arbitrarily large linearly independent sets of target measures. Restricting the gain to any open subinterval still works.
2. Convolution by a fixed probability law preserves this linear independence. A linear combination of the original measures has compact support. If its convolution vanishes then its Fourier transform vanishes near the origin because the noise transform is continuous and equals one at zero. Compact support gives a real analytic transform, so it vanishes everywhere. Uniqueness of Fourier transforms finishes the proof. The noise need not be Gaussian or have moments.
3. A measurement with inputs on a finite-dimensional space of dimension $d$ has output laws in the real linear span of at most $d^2$ measures, by linearity in the density matrix. For the averaged $k$-copy preparations the span even has dimension at most $k+1$. This contradicts steps 1–2. Attaching a fixed ancilla changes no input span.

This exact statement is **not a positive uniform error floor independent of noise**. For broad Gaussian noise a constant meter can approximate all the blurred laws arbitrarily well. For example, report pure isotropic Gaussian noise of width $\sigma$ on each axis. For a unit-or-smaller displacement $z$, integrating the absolute directional derivative of the normal density along the shift bounds TV by $\|z\|/(\sqrt{2\pi}\sigma)$. All deposit vectors satisfy $\|z\|\le1$, so averaging gives the same uniform upper bound. A constant one-bit report can erase the distinction exactly by discarding the signal.

The [Gaussian sweep](localcopies-blur.csv) retains the threshold but averages its response after additive noise. At width .10 the rate difference is about .443, above the two-copy bound. At .20 it is .286 and this difference alone no longer excludes two copies. The .01 deterministic guarantee above does not apply to an unbounded Gaussian. The signal laws still differ at the level of exact distributions. Detectability in a real finite sample is a separate question.

## Proposed local comparison

The conservative two-copy comparison is unusually sensitive to preparation leaks. Fit no parameters. Randomly interleave the two groups. Prepare two identical two-mode states with the common hidden sign of the swap and the same random phase, renewing them every trial. Verify swap frequencies, phase distribution, copy number, mode purity and all classical side information independently. A separate controller with access to the actual gains may generate emulator data for comparison. A physical candidate receiver must not get that controller input. Include losses, timeouts and unresolved readouts in the single binary record. No single-photon coincidence model is inferred.

Use the preassigned midpoint .3862203125 between the two limits. With 235,120 independent launches in each group and exact input calibration, a difference strictly above it rejects the two-copy upper bound. A difference strictly below it rejects the guarded sweep. The one-sided Hoeffding error in either direction is below .001 at its corresponding boundary. A tie makes neither decision. Of [20,000 simulated batches](localcopies-trials.csv) at this sample size none at the quantum boundary fell above it and one at the sweep boundary fell below it. A leak or state-preparation error changing each group rate by $\epsilon$ raises the quantum upper bound by up to $2\epsilon$. At $\epsilon=.005421$ even the guaranteed gap is gone. Recompute the design before using it with such uncertainties. The simpler one-copy comparison has much more margin.

**Independent checks.** Run `python3 -B LocalExchange/localcopies.py` in a disposable copy, seed 74015. Direct tensor density matrices and the sum of the positive eigenvalues agree with the count bound through six copies to $10^{-8}$. A constrained linear program minimizes maximum rate error. A separate product of midpoint matrix exponentials tests Gaussian blur on 1,024 and 4,096 inputs with 256 and 512 time steps. At width .10 the two finest time grids on 4,096 inputs give .442902 and .442916. The nominal rates for fitting come from the independent adaptive integrator in [74N](gaincurve-data.csv).

**Decision.** A fixed quantum receiver cannot implement the full analog rule on an unknown input. Coarsening can radically change that conclusion. The next issue is whether the simple operation of retaining the larger deposit would actually give the intended branch, and what it would cost to make that comparison.
