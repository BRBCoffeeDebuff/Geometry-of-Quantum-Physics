# 76G · One clock log and a finite energy store

[Index](README.md) · [Prior work and test design](launchlog-protocol.md) · [Program](launchlog.py) · [Data](launchlog-data.csv) · [Enumeration](launchlog-exact.csv) · [Design](launchlog-design.csv) · [Trials](launchlog-trials.csv) · [Replay](README.md#replay)

At the start and after each of three groups, read the same energy meter. The increase should track the sum of the frequencies sent so far, apart from whatever the receiver can hold back. Does one conversion work throughout?

Imagine three groups with equal frequency sums of 12. The meter rises by 10, then 14, then 12. The overall conversion looks exactly right. But if the detector can borrow or store only one unit and each reading is accurate to .025, the first group demands at most .92084 energy units per frequency unit. The second demands at least 1.07916. **No choice of units makes the two agree.**

![Three intervals for the same conversion. Two contradict each other even with the allowed storage. Shorter blocks can reveal weak jitter.](launchlog.png)

This check [keeps one preparation schedule](bandspread.md). It catches some incorrect pairings of frequency with energy, even when the total histogram looks perfect. There is an exact blind spot. If the source sends the energy for the *preceding* label, the receiver can always look like a correct one with one pulse of delay.

**Prior work correction, following the calculation.** [64N](twobatches.md) already uses the range of the cumulative deficit, incompatible windows and the same one-store example in an earlier design. This closer reference was missed in the initial screen. The interval obstruction is established within this project. Retain this note for its full offset and endpoint error calculation, the test of 76F and the explicit indistinguishable delays.

## A finite test

Use sharp angular frequencies in fixed units. The label must describe the selected physical mode, not a nominal carrier for a short broadband pulse. Let $F_k$ be their cumulative sum up to stop $k$, starting at zero and increasing strictly. Let $M_k$ be the cumulative meter reading in independently calibrated energy units with arbitrary zero. Assume a common positive action $a$ so that each launched unit carries energy $a\omega$. Require full capture, one unmeasured energy inventory of known width $W$, no uncounted work, loss or reset, and simultaneous additive reading errors $|e_k|\le\epsilon$. Include controller and interaction energies in the inventory or close them at each stop.

The classical balance has the form

$$
 M_k=a F_k+c-H_k+e_k,\qquad 0\le H_k\le W .
$$

Take every pair of stops $i<j$. Form the interval

$$
 \left[\frac{M_j-M_i-B}{F_j-F_i},\ \frac{M_j-M_i+B}{F_j-F_i}\right],
 \qquad B=W+2\epsilon .
$$

Intersect them all with $(0,\infty)$. Reject if empty. This is a single simultaneous test. A nonpositive upper bound or a pair of disjoint intervals suffices to explain any rejection. A positive touching endpoint counts as feasible.

**Proof.** Differences remove the arbitrary zero. Conversely, at any allowed slope the range of $r_k=M_k-aF_k$ is at most $B$. Pick $c$ between $\max r_k-\epsilon$ and $\min r_k+W+\epsilon$. Clip $c-r_k$ to $[0,W]$ to get $H_k$ and put $e_k=r_k-c+H_k$. These choices work at every stop. This proves equivalence for the stated accounting model. It gives no dynamics. Discrete inventories, known initial charge, a meter constrained to increase monotonically, or a calibrated zero can add restrictions. In the numerical cases the gaps between successive readings exceed twice the error allowance.

**Quantum necessity.** At the two ends of any interval the additive energy is the sum of the retained meter and the remaining bounded apparatus, with the incident pulses on the input side. For exact sharp inputs and a conserved sum, a change in the true meter outside $a\Delta F\pm W$ would require a transition between disjoint total energy sectors. Its matrix element vanishes. Require stable, compatible energy records, including any intermediate readings, with no energy supplied by reading them. This argument applies to each interval on the recorded train. A finite union of impossible events remains impossible. No trajectory of simultaneously measured internal energies is required. Classical readout errors then give the same $B$. An open amplifier or an arbitrary pointer coupled to the meter need not obey this argument.

## Attempt to defeat it

Take an incoming energy $1+b_i$ with $b_i$ a bit and a receiver storing $b_{i-1}$. Exchange the two bits, send $1+b_{i-1}$ to the meter and keep $b_i$. The exchange commutes with the diagonal total energy $(1,2,2,3)$, so it also gives a unitary implementation on the two internal bits. A transfer from the output register to a fresh measured register of the same energies can then conserve energy. The measured sum differs from the correct one by $b_0-b_k$ at every stop. An upstream source with this delay and an immediate receiver gives precisely the same record. Reading at every pulse cannot locate the delay. Swapping adjacent energies also vanishes entirely at even boundaries, even for zero hidden capacity. A fixed fractional loss just rescales the fitted action.

## What the tests found

Use a randomly interleaved log of 128 labels, each 1 or 2 with equal probability, and read every eight pulses. Use $W=1$ and independent uniform errors in $[-.025,.025]$ for simulation only. The deterministic proof requires no noise distribution. Out of 20,000 trains per control, exact, rescaled, delayed, paired swaps and constant fractional loss gave zero rejections. Independent energies with correct histograms and the reversed assignment each gave 20,000. Independent extra energies of either sign and magnitude .1 gave 6,915, or 34.58% with simulation standard error .34 percentage points. Lost energy on a random subset gave 14,328 and an incorrect log gave 20,000. These last two are false attributions if interpreted as failures of the source alone.

[Linear programs](launchlog-data.csv) optimize the offset, slope, errors and inventories together for seven trains per control. The interval calculation agrees within $10^{-8}$. [Exhaustive words](launchlog-exact.csv) agree with independent binomial counts. The [design sweep](launchlog-design.csv) uses the first 2,500 draws for each setting. With weak errors and width one, reading every two pulses caught 56.08%, reading once at the end caught none. Variants share draws. They do not provide independent trials.

Run **python3 launchlog.py** here with the pinned environment, seed 76007. The implementation allows $10^{-11}$ slack on conflicting slopes for rounding. In an experiment, bound the actual inventory independently by its accessible energy range, check work, losses, mode labels and measurement calibration on held-out patterns and require the simultaneous bound to fail with probability below .001 for the entire primary train. If the frequency sums also have uncertainty, enlarge the compatible set before rejection. One incompatible train under this calibration suffices to reject the combined model at that risk. No correction per interval is needed under the joint guarantee. Scanning extra designs in real data requires a joint guarantee over those designs too.

**Assessment.** One logged mixture avoids assuming that a change of mixture leaves hidden preparations alone. It costs timing information, up to 17 cumulative readings and an externally certified bound. The conventional quantum prediction with $a=\hbar$ obeys the same conservation test. There is no derivation of a universal action, a photon count or an irreversible event here. Next, choose a pulse's destination only after it has left the source and ask whether a delay upstream of that choice can still hide.
