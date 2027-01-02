# 66N · How many times can the same link write?

[Index](README.md) · [Prior work and test design](tallmark-protocol.md) · [Program](tallmark.py) · [Data](tallmark-data.csv) · [Finite checks](tallmark-check.csv) · [Trials](tallmark-trials.csv) · [Replay](README.md#replay)

Imagine two indicators behind identical filters. The first can light once. The second is a counter with room for more steps. From an empty start every possible single photon, including the phase tests in [66M](sidepair.md), sees exactly the same receiver.

Now put two photons into the same pulse. At the tall counter **both steps fill on 36.00% of launches**. The one-step receiver can never do that. The difference follows from a conservation law at the link, even if the photons overlap completely.

![Two photons and coherent light of mean two give different deposit histograms. Two counters on the transmitted light test the capacity.](tallmark.png)

One need not open the receiver to test the claim. Send the lower-frequency light through a balanced splitter to two ordinary counters. Allow for missed signals and spontaneous clicks. With the calibration below the one-step receiver can light both counters on at most **1.59%** of launches to the displayed precision. The tall counter predicts **12.75%** for two photons and **15.48%** for a coherent pulse of the same mean number. All numbers are model predictions.

## Exact equivalence up to capacity

Keep the static field network, side states, gap $d$ and hopping of [66M](sidepair.md). Use boson operators $a_j$ for the field. All ordinary hops become $a_j^\dagger a_i$ times the one-body coefficient and its adjoint. The exceptional link is
$$
 -J(a_1^\dagger a_0 S_+ + a_0^\dagger a_1 S_-),\qquad
 S_+=\sum_{m=0}^{C-1}|m+1\rangle\langle m|,\quad S_-=S_+^\dagger .
$$
The store energy is $dM$ with $M|m\rangle=m|m\rangle$. The unit shift is an assumption. A material oscillator creation operator would have a different coefficient after the first step. Use $C=1$ or unlimited capacity. There is no reset or discharge other than a crossing back.

Total field number $N$ and $N_R-M$ commute with every term, where $N_R$ counts the right lead. Indeed each crossing changes $N_R$ and $M$ by the same integer. Start with no photon on the right and $M=0$. On every occupied configuration
$$
 M=N_R,\qquad d(N-N_R)+dM=dN.
$$
The second equality combines the carrier offset on the left, including its side sites, with the store. It prices the net transfer even if light crosses back. In the $n$-photon sector append the unique store state $|N_R\rangle$ to each field configuration with $N_R\le C$. This is an isometry. Within its range the Hamiltonian is the ordinary sum of $n$ identical one-body generators plus the constant $dn$, **compressed to configurations with at most $C$ on the right**. The matrix elements agree, including all bosonic square roots. A forbidden hop is deleted together with its reverse.

For $n\le C$ there is no compression. Thus all amplitudes, including their phases at intermediate times, agree for one photon in the specified preparation. For $n>C$ the blocked dynamics need not agree even on the probability that the store stays blank. Merely imposing a ceiling on the final reading of an unblocked evolution is generally wrong.

## Full count law for the tall store

For $n$ bosons in one normalized incident wave, one-body propagation sends each copy to orthogonal left and right components of squared lengths $1-p,p$. Expanding the symmetrized product gives a binomial law for $M$. For a coherent state of mean number $\lambda$, the orthogonal total-number sectors make the charge statistics a Poisson mixture, giving mean $\lambda p$ and Poisson counts. No independent arrival times are assumed. These are distributions of the charge. Tracing the store can remove coherences of the field between different $N_R$.

With $p=.5999780$ from 66M the [joint predictions](tallmark-data.csv) are

| Incident pulse | Blank | One step | At least two | Neither reader | A only | B only | Both |
|---|---:|---:|---:|---:|---:|---:|---:|
| One photon | .40002 | .59998 | 0 | .49963 | .24533 | .24533 | .00971 |
| Two photons | .16002 | .48001 | .35997 | .25982 | .30636 | .30636 | .12746 |
| Coherent, mean two | .30121 | .36144 | .33736 | .36789 | .23865 | .23865 | .15481 |

For the bit write $b=\Pr(M=1)$, so its distribution is $(1-b,b,0)$. For coherent input $e^{-\lambda}\lambda p\le b\le 1-e^{-\lambda}$ using just the zero and one sectors. We have **not** solved overlapping multiphoton scattering on the bit in this step. The following ceiling does not require $b$.

### Counting the red output

Let $G(s)=\mathbb E s^M$ and collect all outgoing right modes with the specified equal efficiency or absorb incomplete collection into its calibration. In one common collection window each counter of efficiency .8 latches until the next launch. The unused splitter input is vacuum. Independent Poisson dark attempts have mean .02 per detector per window. Write $q=e^{-.02}$. Including every trigger,
$$
 P_{00}=q^2G(.2),\quad P_{10}=P_{01}=qG(.6)-P_{00},
 \quad P_{11}=1-2qG(.6)+P_{00}.
$$
Each transmitted photon has probability .4 of being recorded by either named counter. The splitter is assumed balanced over all modes. For the bit, $G(s)=1-b+bs$. The largest coincidence probability is .01591948 at $b=1$. That row of the data is an upper control, without a claim that the bit attains it. The ceiling requires no independent photon approximation for bit dynamics. For incomplete escape it suffices that every counted quantum crosses the measured boundary once and cannot return. An already present field, stray paths, reentry, resetting during a trial or detector crosstalk can invalidate the inference.

## Independent checks and decision

Run **python3 -B tallmark.py**, seed 66014. An independent finite calculation uses four main sites, both side states, all field occupations up to three at fixed total number, and every store level, including the initially empty sectors. It diagonalizes the full joint Hamiltonian. The checks cover forbidden probabilities, energy, norm and one-photon amplitudes at 101 times to $10^{-9}$. The tall prediction agrees to $6\,10^{-14}$ in population in the tested sectors. In [the finite-volume control](tallmark-check.csv), halving the second hop preserves every single-photon result but changes the largest two-step probability in the time scan from .96865 to .55364. These are finite-box checks, separate from the continuum histogram. The program also recomputes 66M's one-body probability by two quadratures.

For each bright preparation use 4,000 independent launches. Keep zero, single, multiple and invalid records. Score a valid coincidence as one and all else zero. Reject the one-step bound for a mean above .07 in either comparison, requiring at most .01 further adverse mean bias. Independently check splitter, detector dead time, afterpulses, dark correlations, input purity including multiphoton contamination, the collection window and residual field between trials. For example, contamination of fraction $f$ changes a bounded mean by at most $f$. With the specified controls Hoeffding and a union bound give combined false rejection below $3.6\,10^{-7}$ and probability of missing either tall target below $1.5\,10^{-8}$ plus calibration risks. [Simulated coincidences](tallmark-trials.csv) numbered 520 and 691 for the two bright settings.

The general problem of hidden higher-sector interactions is [known](tallmark-protocol.md). Here the exact reduction identifies what was put in by hand. A common one-photon transfer law supplies neither the number of available steps nor their coupling strengths. Can temporal overlap affect even the first step?
