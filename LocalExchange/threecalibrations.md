# 84G · Three tones can miss a large error

[Index](README.md) · [Prior work and test design](threecalibrations-protocol.md) · [Program](threecalibrations.py) · [Data](threecalibrations-data.csv) · [Approximate periods](threecalibrations-near.csv) · [Bumps](threecalibrations-cuts.csv) · [Probe](threecalibrations-trials.csv) · [Replay](README.md#replay)

**Play three tones in the ratio 1, 2, 3. Slide them together, keeping that ratio.** Suppose a switch acts on a transformed wave. A comparison between tones can miss an error in the transformation if the error repeats at all three. The orange curve shows an example that changes the wave amplitude by over a fifth in places. Every triple inside the shaded range reports perfect agreement.

![Narrow changes of scale hidden from all triples within an eightfold band. Widening to ninefold exposes a reversal error.](threecalibrations.png)

With exact measurements, a ninefold frequency range suffices. With any positive tolerance, even a continuous sweep can miss large errors. This distinction matters for experiments. Simply buying a better voltmeter gives no uniform guarantee over this class of responses.

## What the comparison assumes

Use [84F, Eq. 1](returnlines.md) with the same matched reciprocal lines, power convention, separate signed inputs and real gate. Measure complex amplitudes with two launch phases. Drop the power-law assumption. Let $H$ be any fixed continuous nonzero complex response on the dimensionless band $[1,R]$, $R\ge3$, normalized by the lowest positive frequency. Negative frequencies use conjugation. No causality or extension outside the band is imposed.

For each $1\le x\le R/3$ write $T_{a,b}$ for the transfer from signed frequency $bx$ to positive $ax$. A gate at fundamental $x$ can have different coefficients at each new setting. Require $C_0>0$, $C_1 C_2\ne0$ and stability over all the probes for that setting. With $Q_{a,b}=T_{a,b}/T_{b,a}$ for positive tones, test
$$
 |Q_{2,1}|=2,\quad |Q_{3,1}|=3,\quad
 \arg(Q_{3,2}/Q_{2,1})=0,\quad
 \arg P=\pi/2,
$$
$$
 P=T_{1,-1}\overline{T_{3,1}}T_{3,2}T_{1,2}\overline{T_{2,2}}.
$$
The last check uses a converted negative side of a real input. All angles are circular. The comparator is ordinary linear wave conversion on the [retarded half-integral](../ActionScale/credit-proof.md). A raw-field gate gives magnitudes 1 and 1 and zero angles. The positive sign uses synthesis $e^{i\omega t}$.

## Exact result

**For $R\ge9$ agreement on every triple is equivalent to**
$$
 H(x)=c\sqrt{x}\exp(i\pi/4+i\tau x),\qquad c\in\mathbb R\setminus\{0\},\quad\tau\in\mathbb R.
$$
The scale cancels. A linear phase shifts the unknown time origin of each gate. The statement characterizes the response within the assumed converter model.

Choose a continuous lift $\theta$ of the phase on the band. Substitution gives $|Q_{a,b}|=|H(ax)/H(bx)|^2$. The last two angles are respectively $2(\theta(3x)-2\theta(2x)+\theta(x))$ and $4\theta(x)-2\theta(2x)$. The adjacent comparison uses the same gate harmonic twice. Setting $\phi=\theta-\pi/4$ gives
$$
 \phi(2x)-2\phi(x)=m\pi,\qquad
 \phi(3x)-2\phi(2x)+\phi(x)=n\pi .
$$
Both integers are constant by continuity on the connected base interval. Set $\psi=\phi+m\pi$. Then $\psi(2x)=2\psi(x)$ and $\psi(3x)=3\psi(x)+n\pi$. Compare the two paths to 6 starting at 1. Both 2 and 3 are allowed bases, so $n=0$.

Put $p=\log 2$, $q=\log 3$, $r=q-p$, $I=[0,A]$ with $A=\log(R/3)$. For either
$$
 F(\log x)=\log |H(x)|-\tfrac12\log x,\qquad
 F(\log x)=\psi(x)/x
$$
the tests give $F(t)=F(t+p)=F(t+q)$ for $t\in I$. Within $I$ we have local periods $p$ and $r$, the latter by comparing $t+q$ with $(t+r)+p$. Since $A\ge p+r$, identify the ends of $[0,p]$. Rotation by $r$ preserves the function on this circle, using the interval out to $p+r$ whenever we wrap around. The rotation is irrational by unique prime factorization, hence has dense orbits. Continuity gives constancy on the circle, then on $I$ by period $p$, and on the entire band by the two copies. This is the continuous [Fine–Wilf argument](threecalibrations-protocol.md). Substitution proves the converse.

### Why nine is sharp here

If $A<p$ there is an untested open interval $(A,p)$ in log frequency. For $p\le A<q$, sharpness in Fine and Wilf, Theorem 3, supplies a nonconstant common restriction with local periods $p,r$ on $I$. Indeed two distinct continuous periodic functions of those periods can agree there, and a constant restriction of length at least both periods would make both constant. Copy the restriction to $I+p,I+q$. All overlaps agree by the local periods, with $I$ and $I+q$ disjoint. Multiply the target by $e^{F(\log x)}$. Even the full complex transfers within every tested triple are unchanged, since the same real factor cancels on every edge.

For the explicit eightfold example take the circle of length $p$. Only starting points outside the gap $(A-r,p)$ need agree with their rotations by $r$. Start in the middle of that gap. Place identical narrow bumps at each successive rotation through the first return into the gap, excluding the start. Only edges starting in the gap can break equality. [The five centers and width](threecalibrations-cuts.csv) keep the supports away from all cuts. Use the periodic function up to $A+p$, then the copy shifted by $q$ for the remainder, continuing that last copy unchanged to test the wider band. The plotted magnitude multiplier reaches $e^{0.2}=1.2214$.

## Failure at finite precision

* Deleting the adjacent test admits an extra phase $0.55x\sin(2\pi\log x/p)$. The signed product still passes.
* A grid of 65 equally log-spaced bases over $[1,3]$ misses $F(t)=0.2\sin(2\pi\,64t/q)\sin(2\pi\,64(t-p)/q)$ on **every** tone of its triples. Refinement exposes it.
* Even with every base measured, use $F(t)=0.2\sin(2\pi n t/p)$. The first magnitude check is exact. The second log error is bounded by $0.8|\sin(\pi n q/p)|$, arbitrarily small for selected integers $n$. Phase is unchanged. [At 53 cycles](threecalibrations-near.csv) the bound is 0.007572. Large slopes are allowed here. This is an instability of the specified tests.

## Instrument and check

Run the linked script with [the replay environment](README.md#replay), seed 8407. It builds transfers from independent gate phases and a dispersive reciprocal line and checks direct log and circular predictions within $10^{-9}$. From 64 to 32,768 intervals, the exact eightfold imitation passes on its band. At ninefold the maximum first log error tends numerically to 0.4. The [example probe](threecalibrations-trials.csv) at $x=2.684705$ was chosen on the **simulated alternative** using 4,096 intervals. Freeze it before new data. Its predicted log error is 0.39976. With independent calibration bounding total error by 0.01, reject exact nominal agreement there if the observed absolute error exceeds 0.01. Separation greater than 0.02 guarantees exclusion under that error budget. Grid scans require simultaneous bounds. The tables are deterministic calculations with randomized nuisance phases, no experimental trials.

Two unknown constants remain even in the exact theorem. Physical implementation, reciprocity and regularity between probes cost more assumptions. No test here assigns a quantum of action. Next vary the **spacing** within the band to avoid depending on an irrational rotation for accuracy.
