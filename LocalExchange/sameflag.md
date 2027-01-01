# 75T · A lasting mark can hide the amount it received

[Index](README.md) · [Prior work and test design](sameflag-protocol.md) · [Program](sameflag.py) · [Data](sameflag-data.csv) · [Histories](sameflag-records.csv) · [Phase check](sameflag-kick.csv) · [Mesh](sameflag-mesh.csv) · [Trials](sameflag-trials.csv) · [Replay](README.md#replay)

Two receivers give the same arm reading at every time. You can watch the wave return, change the input phase, even read the arm several times in succession. Nothing in these observations separates the receivers. Yet on a successful write one receiver puts half the incoming energy in the local store every time. The other puts in one quarter or three quarters with equal probabilities.

Both stores start empty. The remainder goes to a second, inaccessible part of the apparatus. Even the local **mean** energy as a function of time agrees. Closing the energy account for the entire receiver is essential if a mark is supposed to tell us how much was deposited in one part.

![Two identical write and return histories with different distributions of deposited energy](sameflag.png)

The label persists to high accuracy for a chosen interval. It eventually disappears. This example does not solve irreversibility or select a single quantum outcome. It strengthens the [programmed battery example](../OpticalStates/blankprice-proof.md) by removing both the timed write pulse and the initially charged battery. The input provides all the bare energy.

## Which information is available?

We condition on a prepared pulse with known bare input energy $E$ and one reference angular frequency $\omega$. Call the local energy $Q$ and the corresponding reported action $Q/\omega$. We use a standard Hilbert-space model with its usual probability rule. The relation between energy and frequency is not derived. Classical mode evolution also reproduces the single-time intensities. The action of the local store need not itself be an oscillator invariant.

The accessible variables are the signal and the register that says blank or names the arm. Local calorimetry, a phase operation depending on the stored energy, and access to the partner are **extra** operations. The meter whose deposit is in question includes the register and the local store. The register has degenerate energies. We explicitly allow an unmonitored energy destination, even when no outgoing light is seen.

## A steady receiver with tunable retention

Use time in units of the first successful write and energies in units of $\hbar$ divided by that duration. For each arm $i$ let $|0,i\rangle$ be the incoming signal with both stores empty and the register blank. For $j=1,\ldots,K-1$, write $|j,i,f\rangle$ for signal vacuum, register $i$, and local and other bare energies $fE$ and $(1-f)E$. There is room for the orthogonal index $j$ in a degenerate hidden memory. The same available fractions $f=1/4,1/2,3/4$ occur in both devices. Total bare energy restricted to this sector is $E I$.

For any probability list $p$ over the available fractions define the isometry

$$
 J_p|0\rangle=|0,i\rangle,\qquad
 J_p|j\rangle=\sum_f\sqrt{p_f}|j,i,f\rangle\quad(j>0).
$$

Apply the same construction on each orthogonal arm. In a single block take the time-independent Hamiltonian $H_p=EI+J_p VJ_p^\dagger$. Include uncoupled sectors, including a blank with no signal, with their original bare energies. The interaction preserves total bare energy and its expectation is zero at all times on the prepared evolution. Its fluctuations need not vanish. This is an active resonant interaction throughout. The initial signal is not a sharp eigenstate of the full interacting Hamiltonian. Local deposit here means a change in the specified bare observable. Switching costs of a physical calorimeter are outside the construction.

Choose the spectral measure of $V$ in $|0\rangle$ as the sum of four independent uniform frequencies $2\pi(l-(N-1)/2)/N$, $0\le l<N$, $N=24$. There are $K=4(N-1)+1=93$ distinct sums. A reflection placing the square roots of their probabilities in the first row constructs $V$. The full spectrum is independent of $p$. With $E=16$ the active Hamiltonian is positive as $4\pi(N-1)/N<16$.

The blank amplitude is the Fourier transform of this measure times a phase. Summing the geometric series gives

$$
 b(t)=e^{-iEt}\left(\frac{\sin(\pi t)}{N\sin(\pi t/N)}\right)^4 .
$$

Use continuous limits at removable zeros of the denominator. At $t=1$ the write is exact, and throughout $1\le t\le23$ the probability of blank is at most $[24\sin(\pi/24)]^{-8}<.000108$. An arm reading at 1 selects that arm without changing the internal state of its block. The same bound holds for **one** subsequent read in this interval. Multiple interventions can alter the survival law. At 24 the unobserved wave returns to the blank with certainty. Increasing $N$ extends the interval. Replacing four sums by more improves accuracy at the cost of spectral width.

For a closed semibounded generator, a blank probability initially positive cannot become identically zero on a time interval by [Hegerfeldt's Theorem 2](sameflag-protocol.md). A single perfect time, approximate retention and a durable macroscopic record are three different assertions. Exact permanent recording under other dynamics would require a different argument.

## Equality under all visible operations

A unitary on the two hidden stores rotates the fraction amplitudes $\sqrt{p_f}$ to $\sqrt{p'_f}$ separately in every $j$ block, leaves the empty stores fixed and commutes with their **sum** of energies. It is independent of $i$ and extends by identity elsewhere. Call it $R$. Then $H_{p'}=R H_p R^\dagger$ with identical local bare observables. This is a physical difference in couplings since $R$ need not commute with the local energy. The same conjugation holds for every time interval. Every visible operation commutes with it.

Apply this identity between all successive operations, including measurements written with separate Kraus operators for every record. The internal factors cancel, the initial one fixes the blank and the last one disappears under the partial trace. This proves equality of all visible histories, including adaptive choices, coherent reference inputs and entangled arm preparations. The argument is the ordinary unitary freedom of an inaccessible environment. The steady example realizes it with fixed energies and explicit long retention.

For a normalized input with arm coefficients $\alpha_i$, the one-read probabilities are $|b(t)|^2$ for blank and $|\alpha_i|^2(1-|b(t)|^2)$ for label $i$. Given a written arm the local fractions follow $p$ on an undisturbed launch. The same hidden rotation works for any finite set of allowed fractions. If nothing else can gain energy and the pulse is exhausted, conservation instead fixes $Q=E$. That conclusion uses the complete accounting premise. It does not quantize the input.

## Where the equivalence breaks

At time one apply a local phase $\exp(i\theta Q/E)$ and wait until time 24. In this ideal recurrence the blank return is $|\sum_f p_f e^{i\theta f}|^2$. The fixed half deposit gives one. The other gives zero at $2\pi$ and returns to one at $4\pi$. A calibrated phase coupling can help, but it adds access to the very operator that was hidden. A global phase on a fixed deposit alone cannot tell its size.

For a direct positive control on 128 independent launches, flag a recorded fraction more than .15 away from half at time one. Use all launches in the denominator. Retain timestamps, misses and flag failures. Under a true half deposit and at most .01 error in flag probability, reject above $.01+\sqrt{\log(1000)/(2\times128)}=.17427$ approximately, a one-sided Hoeffding rule of risk .001. This requires independent energy calibration including write timing and resolution. Among 20,000 synthetic tests at seed 75020 the adverse fixed case never rejected and the adverse fluctuating case always did. An uncontrolled .25 false flag rate caused 19,544 false rejections. Losing all true flags concealed the difference. **No sample count helps without the extra access.**

The program compares direct matrix exponentials, spectral propagation and the analytic law within $10^{-8}$. It enumerates reads at irregular times and checks coherent inputs. The finest grid found a maximum blank probability of .00000520 during retention. The analytic bound covers the gaps between samples. The narrower single-sum control reached .04775. These are engineered simulations.

**Decision.** A long-lived label plus the entire accessible evolution does not fix a local deposit. Try a physically different calibration that biases hidden energies without requiring a direct readout on each launch.
