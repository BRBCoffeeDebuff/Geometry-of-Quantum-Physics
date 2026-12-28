# 28B · When a full receiver attracts the next step

[Research index](../README.md) · [Original comparison](README.md) · [Prior work and protocol](bright-protocol.md) · [Program](bright.py) · [Data](bright-data.csv)

Imagine two identical receivers. One already stores a single excitation, the other is empty. An ideal step mechanism can add to either equally well. **An ordinary oscillator is twice as likely to gain the next excitation on the occupied side** if a transfer takes place. Its transition amplitude is larger by $\sqrt 2$. Squaring gives the two-to-one odds. A detector preference can come from the detector's own history.

Now distribute that first excitation coherently between the two receivers. By symmetry, each side has half the chance of taking the next one. Can we tune the links until the two devices behave alike? We can match how much leaves the source, even at every pulse duration for this preparation. Change the phase of one output and bring the two alternatives back together. The return probability can change by nearly 50 percentage points for equal steps. For the oscillator it can change by **at most 33⅓ points**. No common adjustment to the drive repairs that difference.

![One calibrated stored excitation gives a smaller phase swing for the oscillator. Changing storage also spoils the calibration of the transfer on a short pulse.](bright.png)

## What a counter would see

Use the one-step source, two identical links and the balanced coherent receiver of [28A](README.md). When the left port is populated at the turn, the probabilities of finding 0, 1 or 2 total steps on the left are now $(0,1/3,2/3)$. For the right port they are reversed. The common outcome still leaves both explanations possible. Guessing from the final numbers succeeds **5 times in 6** given a transfer. A coherent reader can reach $(1+\sqrt{8/9})/2$, about **97.1%**. The two normalized conditional vectors are $(0,1,\sqrt2)/\sqrt3$ and $(\sqrt2,1,0)/\sqrt3$. Their overlap is $1/3$. Diagonalizing the difference of their projectors gives the coherent result.

For clarity, the [old control](sweep.csv) reports the *equal-step reference* in both distinguishability columns. The [new first row](bright-data.csv) uses the actual conditional states. The original simulated returns are correct. No baseline data were replaced.

| Duration 32, one stored step | Source transfer | Return at 0 | Return at π |
|---|---:|---:|---:|
| Equal steps | .993002 | .739588 | .246562 |
| Ordinary oscillator | .995071 | .658773 | .329404 |
| Oscillator after forward calibration | .993002 | .657417 | .328733 |

At duration 8 the same calibration gives transfer .996945 with one stored step and .486298 with six. Longer pulses can conceal this failure. For duration 128 both transfer more than .99999. Even that near certainty leaves the different phase responses intact. With two stored steps a balanced oscillator can imitate the half swing of an ideal one-step preparation. Knowing the initial total matters.

## Calculation for any number of tied ports

Use $m$ equal couplings, degenerate branch energies, common pulse shape $c(s)=0.40\sin^2(\pi s)$ and the center chirp from [Note 12](../PhaseRouting/README.md). Free receiver and source energies sum to a common constant in this sector. Start the source full, column central, with any receiver state $\rho$ of exactly $K$ bosons. A forward transition to column $i$ empties the source and creates one excitation by $a_i^\dagger$. Its scalar link is $gc(s)/\sqrt m$. Include the adjoint. A separate reset acts on columns only.

Define the following map from receiver states with the full source to active columns with the empty source, suppressing the two source labels.

$$
B=\frac{\sum_i|i\rangle\otimes a_i^\dagger}{\sqrt{K+m}},\qquad
B^\dagger B=\frac{\sum_i(1+n_i)}{K+m}=I.
$$

The image is a copy of the starting space. Every input vector couples just to its image since the branch energies are identical and the reverse map brings it straight back. The effective coupling is $gc(s)\sqrt{(K+m)/m}$. This is the [known stimulated-emission reduction](bright-protocol.md). Let $b$ be the resulting two-level transfer probability and $r$ the corresponding bare transfer used to design the inverse on the columns. Both depend on duration. Choosing $g=\sqrt{m/(K+m)}$ gives $b=r$ identically at this K. Different K cannot share this exact all-duration calibration. The leading short-duration transfer is $T^2g^2(K+m)(\int_0^1 c(s)ds)^2/m$.

Trace out receivers and source. The column state has center weight $1-b$ and active block $bW$ where

$$
W_{ij}=\frac{\operatorname{tr}(\rho\,a_j a_i^\dagger)}{K+m}
=\frac{\delta_{ij}+M_{ij}}{K+m},\qquad
M_{ij}=\operatorname{tr}(\rho\,a_i^\dagger a_j).
$$

The cross block vanishes because the two source levels are orthogonal. The expected addition to port $i$ is $q_i=bW_{ii}$, so the sum is precisely the source debit $b$ in steps of the assumed action unit. Separate the initial occupation from that increment. The center after a phase scan and bare reset has probability

$$
C=(1-b)(1-r)+br\,\xi^\dagger W\xi,\qquad
\xi_i=e^{-i\delta_i}/\sqrt m .
$$

This follows by contracting the central row of the bare inverse, whose active entries before the scan are equal with total squared norm $r$. The reset cannot make the full and empty source states interfere. A literal inverse acting on the entire joint system undoes transfer. Rephasing the receivers changes the entries of $M$ and the analyzer coordinates consistently.

For two ports and $br>0$ define the relative bias $z=(q_1-q_2)/b$ and the normalized swing $v=(C_{\max}-C_{\min})/(br)$. Since $M$ is positive with trace $K$,

$$
z^2+v^2=\frac{(M_{11}-M_{22})^2+4|M_{12}|^2}{(K+2)^2}
=\frac{K^2-4\det M}{(K+2)^2}\le\left(\frac K{K+2}\right)^2 .
$$

The disk is exact. Put every boson in the same one-particle mode for the boundary, and mix those states for its interior. For $K=0$ both are zero. Conversely diagonalizing any positive $M$ of trace K and mixing appropriately conjugated condensate directions realizes it for any m and positive K. The ordinary central experiment measures only first moments of occupation and coherence. It cannot reconstruct general many-body states. For example, two bosons all on one or the other side with equal classical probabilities, and one on each side, give the same $M=I$.

Even if the actual split is unknown, the **raw** difference at two opposite phases is bounded by $K/(K+2)$ for fixed K and the same pulses. This holds also at $br=0$. Detuning one branch or altering the ratio of the links breaks the single common two-level argument. Neither perturbation is a test of that theorem.

## Falsification and reproduction

For the [28A circuit](test.md) use $K=1$, balanced preparation and $T=128$, or $128/\Omega$ seconds for angular scale $\Omega$. Verify one full source, total receiver number, detunings, matched links, phase control, leakage and registration with separate basis and interferometric calibrations. On fresh launches randomize two equally sized groups. Rotate column 1 by 0 or $\pi$ before the same bare reset. Score one for a registered central return and zero for everything else, including missing records. Log missing and noncentral outcomes separately. Test only this difference. Keep the assignment independent of the prepared state and do not measure the port before recombination.

With registration .92, symmetric flip .02 and at most .005 additional absolute bias per arm including model and preparation drift, let $\eta=.92(1-2\cdot .02)=.8832$. The oscillator ceiling for the observed difference is $\eta/3+.01$. The equal-step target before extra bias is .441593. Two independent averages of n numbers in $[0,1]$ have a one-sided Hoeffding tail at most $\exp(-nt^2)$ for difference error t. Thus **929 launches per setting**, plus calibration, give size at most .01 and power at least .95 against the stated alternative. Reject above $\eta/3+.01+\sqrt{\log(100)/929}=.374807$ rounded. This uses $n=\lceil(\sqrt{\log100}+\sqrt{\log20})^2/(\eta(.499992464-1/3)-.02)^2\rceil$. Treat calibration bounds as externally certified. Unbounded phase-dependent loss or unknown extra occupation invalidates this cutoff. An excess rejects this constrained oscillator implementation. A small swing can also come from decoherence. Neither result tests the validity of quantum mechanics.

[Code](bright.py) integrates occupation amplitudes with DOP853 at relative tolerances $2\times10^{-8}$ and $2\times10^{-12}$, then contracts the reset on each source sector. A separate rotating-frame RK45 solution at $10^{-12}$ predicts the active block and three returns. Absolute tolerances are 5% of the relative settings. The [47 cases](bright-data.csv) give maximum symmetric-model error $3.93\times10^{-11}$ or less, normalization error below $6.5\times10^{-12}$ and refinement change below $7.6\times10^{-9}$. The detuned and unequal-link controls miss the symmetric prediction by .1563 and .0998 respectively. At zero forward coupling the bare reset alone can still move the column. At zero duration both are identity. Undefined normalized statistics are marked nan. No sampling noise. [Figure code](bright_plot.py).

**Assessment.** The two-level geometry saves a matrix integration, as in the standard bright-mode account. At fixed K the phase scan and port averages need only a positive matrix with at most $m^2-1$ real coordinates, plus two pulse probabilities. The detector number reader can depend on higher moments. Neither treatment explains why there are discrete levels or why the probabilities are squared amplitudes. This argument needs no new direction of time. It motivates a direct test of what repeated occupation-dependent transfers actually remember.
