# 75Z · Testing an energy for each spectral component

[Index](README.md) · [Prior work and test design](spectralmatch-protocol.md) · [Program](spectralmatch.py) · [Data](spectralmatch-data.csv) · [Quadrature](spectralmatch-mesh.csv) · [Nearby tones](spectralmatch-near.csv) · [Trials](spectralmatch-trials.csv) · [Replay](README.md#replay)

A pulse contains two tones. A detector combines them and leaves one intermediate energy. At one launch time, the two errors cancel exactly. Change the launch time and the tones turn through different angles. The cancellation disappears.

That suggests a test for a specified action per **frequency component**. Make three versions of the pulse by changing the brightness of each tone without changing its phase. Keep the full launch count, even when a filter blocks a pulse. Randomize the delay. Three averages of bounded energy scores then measure one squared distance.

![The incorrect intermediate payment passes at zero delay. A short scan of two nearby tones can conceal a large error.](spectralmatch.png)

In the left example an entire beat takes $\pi$ time units. The measured error rises from zero at the center to .05668 on average over a beat. A scan covering just a tenth of a beat averages .000928. At the tested precision it missed the error in all 20,000 simulations. **A long enough scan matters.** This is an adaptation of [established quantum measurement tests](spectralmatch-protocol.md) with losses and filters, and it assumes a proposed size for the action.

## A measurable squared distance

Use a normalized one-excitation input $\psi$, nonnegative angular frequency operator $\Omega$, and $\psi_t=e^{-it\Omega}\psi$. Let $V$ map inputs linearly into the successful output with all hidden modes retained. It is a contraction. A general quantum operation has such a representation by storing its Kraus label. Its success probability on $u$ is $\|Vu\|^2$. The mark and the stored energy $Q\ge0$ are read in one specified experiment, including any effect the first readout has on the second. Use a fixed instrument with no side information about preparation or delay. Its response need not be stationary.

Choose a trial action $a>0$ and an inverse energy $\beta>0$. Define $X=e^{-\beta a\Omega}$ and $Y=e^{-\beta Q}$. These are dimensionless positive contractions. Send three inputs with the following **amplitude** filters. Use calibrated complex transfer functions, correcting phase independently. An attenuated ket represents a subnormalized preparation. A blocked input, a miss or a failed launch contributes zero, with dark responses independently bounded.

| Input | Signed score on a mark |
|---|---|
| $\psi_t$ | $-Y(1-Y)$ |
| $X\psi_t$ | $1-Y$ |
| $(1-X)\psi_t$ | $Y$ |

Read the energy and evaluate the indicated function of its value. The table requires only the first two exponential moments and success rates. Thermal replicas as in [75X](localcopy.md) would require separate calibration and a different sampling analysis. The sum of the three per-launch means is

$$
 D(t)=\|(YV-VX)\psi_t\|^2 .
$$

Expand the last score. Its cross term is $-2\operatorname{Re}\langle V\psi_t,YVX\psi_t\rangle$ and the first two rows supply the remaining squares after cancellations. No joint measurement of a preexisting input frequency with the final record entered. A diagonal response gives the shorter classical expression, the average of $(e^{-\beta Q}-e^{-\beta a\omega})^2$ on successes, with zero on failures. With coherent detection this classical interpretation can fail at one particular delay.

## What an exact zero would imply

Let $B=YV-VX$ and average $D$ over any delay interval of positive length with a density positive almost everywhere there. Then **zero average** is equivalent to

$$
 {\bf1}_{S}(Q)V u=V {\bf1}_{S}(a\Omega)u
$$

for every Borel set $S$ and every input $u$ in the closed span of the time translates of $\psi$. This is the subspace actually illuminated, including the effect of inaccessible polarizations. In particular the success effect compressed to this subspace commutes with the input frequency projections. Success rates may depend arbitrarily on frequency and can vanish. No conclusion about action follows for a completely blind instrument.

**Proof.** Continuity gives $B\psi_t=0$ on the interval. Each scalar component of $B e^{-iz\Omega}\psi$ is bounded analytic in the lower half-plane and continuous up to the real line. Reflection across the zero interval and uniqueness give zero everywhere, the familiar positive-frequency argument. Density now gives $YV=VX$ on the closed translate span, a reducing subspace for $\Omega$. It holds for powers by iteration, then continuous functions by uniform approximation and bounded Borel functions by spectral calculus. The exponential is one-to-one on the nonnegative half-line. Its limiting value zero corresponds to no finite energy and carries no spectral mass. This proves the projection relation. The converse follows by integration. Taking adjoints in the compressed relation gives the assertion for the success effect.

With one scalar spectral channel, the translates span everything on the spectral support of $\psi$ up to null sets. A vector orthogonal to every translate gives a finite cross measure with identically vanishing Fourier transform. With polarization multiplicity a single input probes only one direction at each frequency. A second spanning preparation is then essential. The argument concerns the mark and energy records. It says nothing about a dephased state being the actual incident pulse.

A consequence is that exact matching on this span precludes learning launch time from any joint successful readout compatible with the energy. For an effect $F$ on the marked output commuting with $Q$, the relation gives $V\psi_t=e^{-itQ/a}V\psi$. Thus $\langle V\psi_t,FV\psi_t\rangle$ is constant. An external reference conveying the launch time changes the premise. An operation that erases the energy information need not commute. Compare [64W](paymentclock.md), which starts with a diagonal kernel.

## Finite precision and the failing cases

For a uniform delay interval centered at zero of width $T$ and finitely many distinct occupied frequencies define

$$
 F_{jk}=\operatorname{sinc}((\omega_j-\omega_k)T/2),\qquad
 R=\operatorname{diag}(\psi)\,F\,\operatorname{diag}(\psi)^\dagger ,
$$

with $\operatorname{sinc}(x)=\sin(x)/x$. The integrated score is $\bar D=\operatorname{Tr}(B R B^\dagger)$. Thus

$$
 \bar D\ge\lambda_{\min}(F)\sum_j|\psi_j|^2\|B e_j\|^2,\qquad
 \bar D\ge\lambda_{\min}(R)\|B\|_{\rm op}^2 .
$$

These inequalities are spectral bounds. The first constant is exact for arbitrary columns by a minimum eigenvector. Even the constrained mismatch can use a single row with output energy different from every input target. Divide its desired entries by $e^{-\beta Q}-e^{-\beta a\omega_j}$ and rescale to a contraction. For distinct lines $F$ is positive definite on every nonempty interval by linear independence of exponentials. One full period of an evenly spaced comb gives $F=I$. Then a wrong energy on line $j$ at distance at least $d$ from $a\omega_j$ contributes at least $e^{-2\beta a\omega_j}(1-e^{-\beta d})^2$ times its marked probability and line weight. A bound conditional on marking needs a lower limit on that mark probability.

* At $.25,2.25$ with equal amplitudes use $a=\beta=1$. Let $V=(1,1)/\sqrt2$ with a single energy chosen so $Y=(X_1+X_2)/2$. Then $D(t)=(X_1-X_2)^2\sin^2(t)/4$. Every energy reported is wrong for both lines. At zero delay the error is zero and the mark is certain.
* At $.25,.25+\delta$ send half the intensity to a correct diagonal detector. In the other half accept the antisymmetric combination and pay 2.25. As $\delta\to0$ the second channel becomes dark over a fixed scan, but responds to another available superposition. At $\delta=10^{-6}$, $T=1$, the measured average is about $8.1\times10^{-14}$ with mark probability .5. The worst squared mismatch is .227. No uniform finite precision conclusion on the whole span follows without a conditioning estimate.
* Missing input lines and orthogonal polarizations can hide large errors even in exact data. Zero coupling also passes. Track the unconditional success rate for every tested setting. Passing a scan alone never certifies that a detector works.

## Experimental design and checks

Compare the two-line coherent example over one beat to the zero-error model. In each of three independent batches of $n=2^{17}$ launches choose a fresh uniform delay. Require independent control of the input spectrum, filter amplitude **and phase**, timing jitter, common apparatus response, energy scale, backgrounds and missed records to .003 total absolute score bias. With score ranges $1/4,1,1$, reject the specified spectral law if the observed sum exceeds

$$
 .003+\sqrt{(2+1/16)\log(1000)/(2n)}=.0103722 .
$$

This is the one-sided Hoeffding bound at .001 for this single frozen comparison. It uses a fixed trial action, with no search over values. In 20,000 repetitions (seed 75026) the matched detector with efficiencies .9 and .6 gave zero rejections even at the adverse shift. The intermediate-energy response over the full beat and the swapped energies failed every time including adverse shifts. The short and zero-delay scans never rejected. Additional controls are exploratory. These are simulations of the ordinary quantum prediction.

The program computes the probabilities of all three preparations after diagonalizing the output observable. It checks them against the squared matrix difference from a direct exponential, including complex contractions with hidden modes. All agree within $10^{-9}$. Direct midpoint sampling from 2 to 2,048 delays independently checks integration to $10^{-8}$. Grid cells are not additional trials.

**Decision.** Three filters make a check of the spectral law possible without presupposing a diagonal response. The physical amount and the status of a single record remain inputs. Can a finite comparison between two launch times bound their timing information directly, without estimating the least eigenvalue over every possible pulse?
