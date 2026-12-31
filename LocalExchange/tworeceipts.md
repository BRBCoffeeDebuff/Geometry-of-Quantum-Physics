# 65E · The clock can help pay for a deposit

[Index](README.md) · [Prior work and test design](tworeceipts-protocol.md) · [Program](tworeceipts.py) · [Data](tworeceipts-data.csv) · [Unitary checks](tworeceipts-check.csv) · [Mesh](tworeceipts-mesh.csv) · [Joint law](tworeceipts-joint.csv) · [Trials](tworeceipts-trials.csv) · [Replay](README.md#replay)

A low-energy flash enters a receiver. Sometimes the meter ends up with **more** energy than the flash brought. Where did the extra energy come from? In this model it came from a small clock in the same box. For a higher-energy flash, energy can go the other way.

That exchange changes what the box can tell us about phase. Suppose separate tests of each color find the other energy on the meter one time in ten. The clock starts with equal amplitudes at three energy levels. Then at most **47.61% contrast** can survive in an opposite-phase test. We give a conserving receiver that reaches it.

![The three-level limit is below the separate bounds and exceeds the product guess. Randomizing clock phase destroys the signal.](tworeceipts.png)

The [earlier clock test](paymentclock.md) asked for an energy label and a time following every shift. This one asks for an actual retained energy and one beat component. We use an idealized quantum receiver to expose the accounting. It assumes a single excitation and the usual probability law.

## What the instrument reads

Use angular frequency gap $\Omega$, time unit $1/\Omega$, energy unit $\hbar\Omega$. Treat the action scale and the clock calibration as inputs. The signal bands have energies $1+x$ and $2+x$, $x$ uniform on $[0,.1]$, with matched spectral amplitudes. Write the normalized modes as $L,H$. A delay multiplies the higher band by an extra phase $e^{i\tau}$ relative to the lower at each $x$ for dimensionless delay $\tau$.

The independent clock has levels $0,\ldots,d-1$ with uniform populations. To attain the optimum prepare the coherent equal-amplitude state with known phases. The detector starts empty. Require complete absorption, one of the two bands for its stored energy, the original ladder for the remaining clock, and no other change of energy. The signed pointer $Y=\pm1$ has degenerate energies. Read it together with the final meter energy and clock energy. All readouts respect total energy and the interaction preserves it. There is no measurement of the initial clock energy on a phase trial. Such a measurement would erase the reference. The preparation energy, phase reference and cost of replacing the clock must be counted for further runs.

1. Send $L$ alone. Let $\alpha$ be the fraction with the high deposit.
2. Send $H$ alone. Let $\beta$ be the fraction with the low deposit.
3. Send $(L+S H)/\sqrt2$ with a secret uniform sign $S=\pm1$. Use the contrast $V=\mathbb E[SY]$. The chance of guessing the sign correctly is $(1+V)/2$.

The meter is independently calibrated by its change of energy. A port name cannot establish that change. A coherent superposition has no assumed definite incoming color. The exchanges in steps 1 and 2 refer to those preparations only.

## The two missing edges

Let $j=0,1$ stand for the incident band and $k$ for the initial clock level. At total $1+x+s$, $s=j+k$, the measured band $b=0,1$ forces the final clock to $s-b$. The fractional part $x$ is preserved because the ladder is integral and narrower than one gap in its level uncertainty, here taken to be zero. Totals at $s=0$ admit only a low input and a low deposit. At $s=d$ both are high. No phase comparison is possible at these edges. Each removes $1/d$ from one pure-input distribution.

Put $t=1-1/d$. The remaining masses, **per launch of the corresponding pure input**, are

| Interior only | Low deposit | High deposit |
|---|---:|---:|
| Low input | $t-\alpha$ | $\alpha$ |
| High input | $\beta$ | $t-\beta$ |

For $0\le\alpha,\beta\le t$ the sharp answer is
$$
 \boxed{|V|\le \sqrt{(t-\alpha)\beta}+\sqrt{\alpha(t-\beta)}.} \tag{1}
$$
The general sector description and the overlap argument are [prior work](tworeceipts-protocol.md). Here the two forbidden payments remove known masses **before** taking the overlap.

**Proof.** Purify a mixed clock for an upper bound, giving its extra register zero energy. Write the two output columns as $u,v$ for pure inputs. Sign averaging gives $V=\Re\langle u,Yv\rangle$ with $Y$ a contraction. It preserves total energy and the deposit bands. Project the two columns onto the interior with each deposit in turn. The edge cross terms vanish. The squared norms in each projection are the table entries. Cauchy–Schwarz on each pair proves (1), including arbitrary unobserved degeneracies.

**Attainment.** For $d>1$ let $x_L=\alpha/t$, $x_H=\beta/t$. In every interior sector, give the low column band amplitudes $(\sqrt{1-x_L},\sqrt{x_L})$ and the high column $(\sqrt{x_H},\sqrt{1-x_H})$. For each band use the required remaining clock energy and attach the symmetric pointer vector $(1,1)/\sqrt2$ for the low column, the antisymmetric one $(1,-1)/\sqrt2$ for the high. The pointer difference in the readout basis interchanges those vectors. The columns are orthonormal, with aligned contributions to the contrast in both bands. At each edge use its only possible band and the same pointer convention. These isometries extend to a unitary by completing each total-energy sector with unused channels. The prescription is constant across $x$ and hence measurable. It is a specification of a scattering map. No finite-duration absorber or permanent classical record has been derived. At $d=1$ only the two edges occur, $\alpha=\beta=V=0$.

The amplitude calculation gives a cosine as the phase is scanned. Randomizing the reference removes the oscillation even with the same population histogram. The contrast is zero at a quarter turn for this fixed pointer, though the whole fringe is merely shifted. With each color equally likely the mean clock gain is $(\beta-\alpha)/2$. At equal errors it is zero. The construction also preserves the uniform clock population distribution on this average. Neither fact guarantees that its phase can be used again.

## What failed

At $d=3,\alpha=\beta=.10$, the clock alone permits $2/3$ and the two full energy histograms permit .6. Their minimum leaves too much room. Multiplication gives .4 and **fails as an upper bound**. The same exchange controls both readings. The sharp contrast is .47609523 and the sign success is .73804761. There is no benefit from taking either energy exchange rate outside the interval allowed by the edges. With perfectly faithful deposits there is no beat. A balanced exchange of $t/2$ in each direction reaches the entire clock limit.

## Checks and one experimental decision

Run **python3 -B tworeceipts.py** here, seed 65005. The program exponentiates receipt rotations, builds the amplitude map and propagates the two signs. It checks the column Gram matrix and total energy, includes 120 unrelated random sector isometries and integrates the two full spectral phases at 8 through 512 cells. The common phase cancels at every offset. The mesh has no sampling error. At complete exchange the initial numerical check falsely gave a bound up to $3.95\times10^{-8}$ above zero because a subtraction residual entered a square root. The final test compares both calibration masses to the inputs and evaluates the bound on the exact intended masses, passing $10^{-9}$.

A conventional coherent network on the same joint mode space gives the same normalized intensity fractions. Interpreting them as probabilities of one joint outcome uses quantum measurement theory. Calibrate the input state, ladder endpoints and populations on separate preparations, phase stability, detector energy scale, loss, external work and recovery. Confirm vacuum in the outgoing signal. Log missed, multiple and out-of-band outcomes. Count an invalid phase trial as zero and count invalid pure trials in the respective exchange rates. Bound any effects of invalid records and departures from the model in the systematic budget. The alternative extends the clock to 30 levels while retaining the .10 calibrations. It violates the three-level assumption and can also be checked directly by energy spectroscopy.

Use 100,000 independent launches per family, interleaved and blinded. At $a=.10$, $v_*=2\sqrt{a(t-a)}$ and $g=(t-2a)/v_*$. By concavity, the tangent plane to (1) gives
$$
 V-g(\alpha+\beta)\le v_*-2ga=.2800560168\ldots .
$$
Reject for excess .06 allowing .015 adverse aggregate bias. The three single-trial ranges have lengths $2,g,g$. The sampling risk is at most $\exp[-2(100000)(.045)^2/(4+2g^2)]<2.1\times10^{-30}$ plus calibration risk. At the 30-level contrast .588784 the missed rejection bound replaces .045 by $.588784-v_*-.075$, giving less than $1.6\times10^{-21}$. The simulated excesses were .00176 and .11208. Only the extended clock was rejected. These are design calculations and synthetic data.

A remaining assumption is the uniform preparation. How much of the bound survives if the usable clock levels have unequal populations?
