# 28C · The random shares can be inferred from a growing record

[Project plan](../RESEARCH_PLAN.md) · [Prior work and test design](urn-protocol.md) · [Code](urn.py) · [All records](urn-data.csv) · [Summary](urn-summary.csv)

Put two empty oscillators side by side. Supply one excitation at a time. Whenever a transfer succeeds, leave it stored. An oscillator that has already received a step has better odds of receiving the next. The first label is a fair choice. If it was left, the next successful label has chance **two thirds** of being left. After three lefts and no rights, the chance is **four fifths**. Each failed attempt leaves the receivers unchanged in this model.

There is a shorter way to predict the labels in a fixed basis. Pick a bias uniformly between zero and one, once per run. Flip a coin with that bias for each transfer. Keep separate track of whether the source actually transferred. This predicts the same record as the growing oscillators. After three lefts the plausible biases cluster toward one, yet every open interval still has some weight.

![The probability density for the inferred share changes with repeated labels. Two-pulse label correlations change when the second measurement basis changes.](urn.png)

The coin picture needs one important addition for a device that can recombine ports. Draw a **direction with a relative phase**. To read it, measure the squared length of its projection along each analyzer axis. Keep the same direction even when the axes change. This works for every recorded history in the model below. A coin with the phase erased in a preferred basis fails.

## What this buys the original proposal

The original [minimum-adjustment rule](../PhaseRouting/README.md) starts with random shares $X_i$ independent of specified gains $p_i$ and chooses the least $X_i/p_i$. Here the same uniform distribution appears as a way to organize the evidence in an initially empty, symmetric apparatus. The [urn and cloning laws are established prior work](urn-protocol.md).

**The causal step still fails.** The measured label here is sampled with weight $X_i$ in the selected basis of the representation. It does not minimize $X_i/p_i$. For example, from vacuum the first binary transfer is 50/50 at a tie even when the old program was set using $p=.70$. Among two successes in the same basis the two labels disagree a third of the time. Repeatedly querying a fixed deterministic winner for one unchanged pair of shares and gains would always agree. Resampling the winner would change that hypothesis. Breaking symmetry to encode arbitrary gains also removes a premise of this calculation.

The direction is a mathematical description of the projected records. Detecting the labels gives evidence about this direction. The construction supplies no direct measurement of a pre-existing direction in vacuum. The original action quantum, initial vacuum, equal links, lack of loss, identical receivers and quantum measurement law are still inputs. No time coordinate, faster route or future boundary condition was derived.

## Why it works for a whole run

Use [the stimulated transfer of 28B](bright.md). Each fresh source starts full and each column starts central. The m receiver modes persist. Work in a frame removing common free phases. Assume an initial state $\rho$ of exactly K receiver excitations. At each launch read central versus active. If active, project the column on an orthonormal analyzer basis, with arbitrary history-dependent choice of basis and common pulse. Tracing a spent launch after making this record is allowed. Further interactions with it are excluded.

At current total n, define $b_n$ by the ordinary two-level evolution with enhanced coupling. A central outcome acts as a scalar with squared modulus $1-b_n$. An active label with basis vector $u$ acts up to a phase by

$$
\sqrt{\frac{b_n}{n+m}}\sum_i\bar u_i a_i^\dagger .
$$

For a whole ordered record define $L$ as the product of the actual $1-b_n$ and $b_n$ factors, advancing n only for an addition. Let $u_1,\ldots,u_s$ be the analyzer vectors for its successful readings. The common-ray prediction with normalized Haar measure on complex rays is

$$
P(\text{record})=L\int Q_K(z)\prod_{j=1}^s|\langle u_j|\bar z\rangle|^2\,d\mu(z),
\quad
Q_K(z)=D_K\langle z;K|\rho|z;K\rangle,\qquad
D_K=\binom{K+m-1}{K}.
$$

Here $|z;n\rangle$ places n bosons in normalized mode z. The complex conjugation is fixed by the paired emission convention. Interchanging both basis conventions has no effect. To verify the formula, phase integration sets different occupation monomials orthogonal. The squared integral for powers $r_i$ of total n is $(m-1)!\prod_i r_i!/(n+m-1)!$. With the multinomial normalization this gives $D_n\int |z;n\rangle\langle z;n|\,d\mu=I_n$. Also $\langle z;n+1|a_i^\dagger=\sqrt{n+1}\bar z_i\langle z;n|$. The factors cancel because $D_{n+1}(n+1)/(n+m)=D_n$. Thus each successful reading multiplies the unnormalized Q density by exactly its projected likelihood and pulse factor. A central reading multiplies only by its pulse factor. Induct on the particular history, so no independence of later settings from earlier readings is needed.

For vacuum $Q_0=1$. Squared coordinates in any **one** orthonormal basis are uniform on the simplex. A number seed $\mathbf k$ weights the density by $\prod_i |z_i|^{2k_i}$, giving parameters $k_i+1$ of a Dirichlet distribution. With fixed basis aligned to that seed and $s_i$ successful labels, the next successful label has probability $(1+k_i+s_i)/(K+m+s)$ when the next pulse has nonzero chance of success. This also follows immediately from the oscillator matrix elements. From vacuum the count vectors at fixed number s of successes are equiprobable in a protocol with label-independent timing that supplies s successes. Conditioning on completion by a deadline with label-dependent pulses can bias that law. Keep the pulse factors.

**A resource limit.** After a finite record with positive probability in vacuum the density is strictly positive except on a finite union of projective hyperplanes of measure zero. Each open region in which a different port wins the old race has positive measure for strictly positive gains. No such record certifies a unique minimizing label. Infinitely many successes in a fixed basis recover the shares almost surely by conditional sampling, at the price of infinitely many stored quanta. A pulse with zero transfer at some occupation can stop the sequence there. The chirp duration is a programmed control, never a time of flight inferred from the ray.

## Two pulses that expose the missing phase

Change from the chirp to a resonant pulse for a simple test. Give each link integrated coupling $A/\sqrt m$ in angular units so $b_n=\sin^2(A\sqrt{(n+m)/m})$. Use $m=2$, $A=\pi/2$, from vacuum with fresh sources and **no reset between launches**. The first transfer is certain. The second succeeds with probability .880463. First read in the equal sum and difference basis X. On separate pairs read the second either in X or in the original port basis Z. In the first case successful labels agree with probability $2/3$. In the other, each first result has equal overlap with both second axes, so agreement is $1/2$. Total probabilities follow.

| Record in the pair | X then X | X then Z |
|---|---:|---:|
| Same labels | .586975 | .440232 |
| Opposite labels | .293488 | .440232 |
| At least one central | .119537 | .119537 |

Score +1 for same, −1 for opposite, 0 for any center or missing record. The difference of means in the stated order is .293488 ideally. Both a fresh isotropic direction at every launch and loss of all coherence between different receiver occupations after the first reading predict zero. The unit-shift control predicts .5 with these pulses. The full common-direction model and standard quantum optics agree.

Randomize analyzer settings on independent pairs with fresh vacuum each pair. Calibrate the pulse on vacuum and single-excitation inputs, degenerate modes, independent registration .92 per launch, active-label flips .02, separate center flags, phase alignment and storage lifetime. Test crosstalk using unrelated receiver pairs. Bound other mean biases by .005 per group including misidentified centers. At the nominal response the predicted contrast becomes $.29348771(.92\cdot .96)^2=.228933$. For n per setting, scores in $[-1,1]$ give a difference tail at most $\exp(-nt^2/4)$. Reject the zero-contrast models above $.010+2\sqrt{\log100/n}$. With **1,378 pairs per setting** the cutoff is .125619 and the worst-case power for the stated contrast exceeds .95 conditional on certified calibrations. This one prospective comparison cannot choose between the two descriptions that agree. Changing the detector basis before a second launch must not change the earlier *unconditional* recorded outcomes, including center and missing records. A difference there calls for a timing or instrument investigation first.

## Independent checks

The [occupation solver](urn.py) uses full matrix exponentials for resonant launches and direct pulsed propagation for the chirp. The second method multiplies polynomials, integrates their moments and uses the separate two-level clock. The [944 rows](urn-data.csv) are exhaustive histories on ten small trees, not trials. A digit 0 means center and 1 through m are the basis labels. Read the record column as text. The pulse column gives A except in motion where it gives T. The held-out ternary tree includes complex, adaptively chosen bases and a coherent seed. Maximum probability disagreement was below $1.8\times10^{-13}$ and normalization error below $1.6\times10^{-12}$. Independent binary Gauss–Legendre and phase grids with 2, 6 and 12 samples on each axis had worst errors .0734, .0000182 and below $3\times10^{-16}$ relative to the moment integral. The coarse rule fails. [Summary and broken controls](urn-summary.csv) · [Figure source](urn_plot.py).

**Simplicity.** Vacuum uses one direction with $2m-2$ real coordinates, a running integer and a transfer calibration per pulse and current total. The underlying quantum state can have $D_n$ amplitudes at step n. The sampling shortcut is real for these readings. Exact inference still costs a growing likelihood. The usual $1+n_i$ rule is shorter for a fixed basis. Once different times of emission are kept coherent, even the distinction between a missed launch and a successful one may be measured in a different basis. That is the next test.
