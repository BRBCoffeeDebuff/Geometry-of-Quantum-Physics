# 65K · One subtraction preserves the next phase reading

[Index](README.md) · [Prior work and test design](balanceprobe-protocol.md) · [Program](balanceprobe.py) · [Data](balanceprobe-data.csv) · [Bin support](balanceprobe-bins.csv) · [Trials](balanceprobe-trials.csv) · [Replay](README.md#replay)

Imagine a counter with two buttons, add and subtract. Let the incoming pulse and clock move the counter up. After the receiver has answered, let the remaining clock move it down. **Only now look at the number.** It tells us how much energy left the pulse and clock together. Subtract whatever we saw escape to estimate what stayed in the detector.

Why wait? Looking halfway through can leave a record of which clock level supplied the energy. The next flash needs these alternatives to interfere. On the three flashes of [65H](nextsign.md) the single reading preserves **72.00%** accuracy on adjacent pairs. Two separate readings give **50%**. A computer can subtract two saved numbers but cannot undo the first observation.

![One difference preserves contrast. Two records remove it. Diverting energy into a hidden channel defeats the inferred interval.](balanceprobe.png)

The right panel has a warning. A detector that keeps a quarter unit can imitate one keeping a whole unit by heating an unseen part of the apparatus with the difference. A bound on this escape is an essential input.

## The physical comparison

Use the matched bands, blank receiver and deadline of [65J](missingheat.md). Measure energies in gap units $\hbar\Omega$ and write $T$ here for the total **energy** entering one interaction, unrelated to the sweep duration of Note 12. The continuing clock has energy $h=0,1$ at the end. Write $Q\ge0$ for the energy retained in a fresh store, $R\ge0$ for the energy reaching an independent outgoing calorimeter and $0\le H\le L$ for all other unobserved energy. Use free energies at the endpoints with interactions off. The initial ancillary energies are sharp and taken as zero. Include any known supplies in the total. For now there is no unknown work, initial heat or unmeasured binding energy. The outputs commute, the phase pointer is degenerate in energy and the outgoing systems are set aside permanently.

An isometry $U$ preserves the full energy,
$$
 U T=(h+B)U,\qquad B=Q+R+H.
$$
Here symbols for energies also denote their spectral observables. No energy value for an isolated incoming color is required. Use a fresh counter with degenerate levels, initialized to zero, and integer shift $S$. Assume ideal controlled shifts, free of other disturbances. Allow enough space to avoid wraparound in the measured range. At bin width $\Delta=.05$ a 64-position cyclic register suffices for totals up to 3.1 and differences from 0 to 3.1. The counter is an extra physical system. Its precision and the cost of its preparation, timing and reset have been supplied.

## Why one saved number works

Apply $S^{\lfloor T/\Delta\rfloor}$ before $U$ and $S^{-h/\Delta}$ after $U$. At the second operation all the values of $h/\Delta$ are integers. Energy conservation and the spectral calculus give the operator identity
$$
 S^{-h/\Delta}(U\otimes I) S^{\lfloor T/\Delta\rfloor}
 = S^{\lfloor B/\Delta\rfloor}(U\otimes I).
$$
Indeed, on an output with energies $h,B$ the net exponent is $\lfloor(h+B)/\Delta\rfloor-h/\Delta$. Thus the counter acts just as if it touched only the discarded outputs. Those systems need not be accessible jointly. This is a special use of [established energy difference probes](balanceprobe-protocol.md).

Reading that counter and the outgoing calorimeter, then ignoring these extra results, leaves exactly the original map for **every old pointer outcome** on the continuing clock. A trace-preserving operation confined to systems subsequently traced out cannot change the reduced state. This holds also with a reference entangled with the input. Iterate to preserve the entire old history and final memory. It assumes the control law does not react to the new readings. Conditioning on a particular new reading need not preserve the clock. Reusing the discarded systems would also invalidate the argument.

An ideal total-only measurement alone preserves a single invariant answer since its effect commutes with the total. Its back action can matter later. In the separate-readings control we also measure $h$ at the end of every slot. This removes all coherence between the two clock levels. With no fresh reference, the next relative sign score vanishes. Measuring the two incident energies separately can do even more damage by destroying coherence inside a fixed total.

## What is certified on one trial

Read $m=\lfloor B/\Delta\rfloor$ and $r=\lfloor R/\Delta\rfloor$. Form $D=\Delta(m-r)$. The two bin remainders lie in $[0,\Delta)$, so
$$
 \boxed{\max(0,D-\Delta-L)\ \le Q\ \le D+\Delta.}
$$
This is a spectral support statement. If a direct measurement of $Q$ is added, its result lies in the interval almost surely. There is no claim that a microscopic value was present before preparation. With no other restrictions, varying the two remainders oppositely and choosing heat zero or $L$ approaches either end whenever allowed by the available spectrum and positivity. Extra information about that spectrum can narrow the result.

For $L=.10$ a reading of 1.05 gives $[.90,1.10]$. A reading of .30 gives $[.15,.35]$. A bound $\epsilon$ on additional error in the difference widens each end by $\epsilon$. A tail probability instead of a hard bound turns the result into a coverage guarantee with a failure probability. A bound on **mean** missing heat cannot simply be inserted for $L$.

Take the [allocation example](missingheat.md) with $B=1+x+b$ and $0\le x\le .1$. Send $R=B-Q-x/2$ to the calorimeter. For $Q=1$ the displayed differences are 1 and 1.05 up to sets of measure zero. For $Q=.25$ they are .25 and .30. But choose $Q=.25$ and $H=.75+x/2$. Now $R$, $B$ and every original output have the same law as for $Q=1$, including the clock. Only the proposed heat bound fails. No number of trials on these visible outputs distinguishes that substitution.

## Checks and a deliberately misaligned probe

Run **python3 -B balanceprobe.py** here, seed 65011. The program builds columns for each incoming band and clock level, separately moves the counter up and down using integer ticks, groups amplitudes with the same physical outputs and propagates the resulting state maps. It checks conservation and isometry and keeps all 512 source, label and pointer histories. At 8, 32, 128 and 512 midpoint cells the trace distance from the unprobed histories including the final state is zero to $10^{-9}$ in all aligned single-record cases. The [bin table](balanceprobe-bins.csv) counts paths for support checks. These are neither measured probabilities nor independent trials.

With $\Delta=.08$, subtracting $\lfloor h/\Delta\rfloor$ leaves an extra count for the upper level whenever the fractional part of $B/\Delta$ is at least .5. Even with no numerical error the counter can now reveal a level. As an independent calculation, for the first slot $b=0$ and only $x$ between .04 and .08 retains both paths in the same bin. The next contrast is .4 times .477511. For writing the second slot the two old levels have equal weight, with matched fractions .4 and .6 respectively. The final contrast is half of .402575. Thus the mean tends to .196146, compared with .190177, .197638, .195773 and .196239 on the four grids. This variation comes from integrating a discontinuous function. There is no time stepping. The two-record control changes the complete state by trace distance .55407.

## A test within the stated receiver model

Calibrate gap, input spectrum, counter coherence and shifts, phase control, leaks, timing, zero input, reader work, calorimeter bins and heat collection independently. Confirm no feed of counter results to the continuing apparatus and independent resets between triples. Compare the stored energy directly on separate validation runs. Include missed, late or multiple records, scoring invalid places zero and charging subsequent disturbance to the bias budget.

Use 20,000 independent triples. Reject the aligned one-unit implementation if the block mean adjacent contrast is below .38 or the fraction with first $D>.65$ is below .85. Under the planned model these means are .440043 and 1. Allow .01 adverse bias in each. The sum of the two one-sided sampling risks is at most $e^{-25}+e^{-784}$, plus calibration risk. At the quarter-unit alternative respecting the heat bound, missing the energy rejection has probability at most $e^{-28224}$. For the separate-readings control missing the phase rejection has probability at most $e^{-1369}$. The [draws](balanceprobe-trials.csv) give .43525 with one reading, .00735 with two and .20435 with mismatched bins. The extra heat defeats both tests as predicted.

Ordinary quantum dynamics gives these same predictions. A wave network representing every joint mode gives the same normalized intensities. Neither computation derives one permanent outcome, the gap calibration or an absolute unit of action. The geometric simplification is the equality of two shifts along a common energy axis. A question remains when the missing heat cannot be bounded on every event.
