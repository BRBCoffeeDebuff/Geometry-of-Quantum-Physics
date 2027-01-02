# 85A · Every eligible mode can go dark on schedule

[Index](README.md) · [Prior work and test design](allzeros-protocol.md) · [Program](allzeros.py) · [Data](allzeros-data.csv) · [Direct checks](allzeros-checks.csv) · [Phase errors](allzeros-phase.csv) · [Trials](allzeros-trials.csv) · [Replay](README.md#replay)

The [shortest arc](fastface.md) required the answer before the motion began. We can remove that step. Give every eligible channel a time at which its amplitude will cancel. One rotation keeps the whole wave normalized and meets **all** those appointments if allowed to continue. The first channel to go dark wins.

In the left panel the two dark times are about .464 and .886. Nothing in the rotation compares them. The price is that the apparatus already knows the initial amplitudes, their phases and the gains. Someone still has to notice and remember a zero.

![The left panel shows two scheduled zeroes in a single rotation. The right panel shows how the powers left at the first contact can expose a change of preparation.](allzeros.png)

The right panel shows the problem with calling this the complete record of a single quantum measurement. The first label and time can be consistent. The remaining power in just **one** channel can reveal more information than an exact measurement with that label permits.

## A construction with no pairwise score comparisons

Start with a normalized complex vector $z$, shares $X_i=|z_i|^2$ and strictly positive normalized gains $p_i$. Work with positive shares and $X\ne p$, which hold almost surely. Assign one group $D$ by $X_i<p_i$ and let $B=\sum_{i\notin D}X_i$. For $i\in D$ set $a_i=\sqrt{p_i-X_i}$, and put

$$
 L=\sum_{i\in D}a_i^2,\qquad c=\frac{\sum_{i\in D}|z_i|a_i}{B},\qquad
 d=\sqrt{(1-L)/B-c^2}.
$$

Here $B>0$, $L\le B$ by conservation of the two totals, and Cauchy–Schwarz gives $c^2 B^2\le (1-B)L$. Thus $d$ is real. Use the velocity

$$
 v_i=\begin{cases}
 -a_i z_i/|z_i|,&i\in D,\\
 (c+i\,d) z_i,&i\notin D .
 \end{cases}
 \qquad z(s)=z\cos s+v\sin s.
$$

In this formula the imaginary unit in the second branch denotes the quarter turn. We have $\operatorname{Re}\langle z,v\rangle=0$, $\|v\|=1$, so the norm is constant and the ray speed is at most one. It is one unitary motion for this prepared draw. The vectors $z+i v$ and $z-i v$ are orthogonal. Take $H$ to be the difference of their normalized projectors, positive for the first and negative for the second. Then $Hz=i v$ and $Hv=-i z$, so $i z'=Hz$. Hermiticity and norm conservation are explicit. Reusing $H$ on a different draw generally fails.

Each eligible component vanishes once in $0<s<\pi/2$ at

$$
 \tan s_i=\frac{\sqrt{X_i}}{\sqrt{p_i-X_i}},\qquad
 \sin^2 s_i=X_i/p_i.
$$

The other components never vanish there because the real part of their common multiplier stays positive. Thus the first zero gives the known label and the [optimal common clock](fastface.md). For $p=(.4,.35,.25)$ and $X=(.08,.21,.71)$ the first two squared sines are .2 and .6. An equality of two eligible winning scores gives two simultaneous zeros. Prepared $X=p$ gives no eligible arm, and initial zeros need an immediate-contact convention. These exceptional inputs are outside the almost-sure claim.

This rotation is a direct wave construction. It uses a separate test of $X_i<p_i$ and a shared normalization. It is sensitive to phase calibration and is not a fixed linear transformation of an unknown photon. In particular the map from prepared data to controller is not smooth across every threshold. [The zero-avoidance argument](emptyface.md) for a single common regular flow does not apply.

## Why a full visible record fails, regardless of the rotation

Here is a finite test for **any** motion meeting the following conditions. The first contact has the original winner and time. Every other arm with $X_j<p_j$ would reach zero at its scheduled time if the same wave continued. Its normalized ray speed stays at most one until then. All norm is in the three observed modes. At first contact the powers are readable along with the sharp label and time.

Choose $p_1=.24$, and either $(p_2,p_3)=(.75,.01)$ or $(.01,.75)$. Consider the joint event

* port 1 wins,
* $R=\sin^2 T>.55$,
* measured power in port 2 at that instant exceeds .5.

Keep **all** trials as the denominator. The first two conditions have joint probability $q=.24(.45)^2=.0486$. Conditional on these conditions, use [84X](outward.md) only as a coordinate change of the **initial draw**,
$$
 X=Rp+(1-R)Y,\qquad Y_1=0,\quad Y_2\ \text{uniform on }[0,1],\quad Y_3=1-Y_2.
$$

This $Y$ need not be the wave's actual exit state. The high-gain losing arm $j$ is eligible with probability .75, since $X_j<p_j$ precisely when $Y_j<p_j$. On that event the wave must still be able to get from the first contact to a zero of arm $j$ by the end of the quarter turn. With $Q_j=|z_j(T)|^2$ the [angle inequality](fastface.md) gives

$$
 \arcsin\sqrt{Q_j}\le s_j-T\le\pi/2-T,\qquad Q_j\le 1-R<.45 .
$$

When the high-gain loser is 2, this precludes a reading above .5 even with .04 absolute meter error. When the high-gain loser is 3 it forces $Q_2>.55$, since $Q_1=0$ and nothing is stored elsewhere. Therefore the joint event has probability **at most .01215** in the first preparation and **at least .03645** in the second.

Any refined fixed quantum measurement of the same exact basis label has equal joint probabilities in the two preparations. The event effect lies below $|1\rangle\langle1|$ and hence is a fixed multiple of it. Both preparations have the same $p_1$. This proof needs no exact calculation of the losing fields or assumption that the other powers are uniform. It tests only the joint visible record. In a binary system the other power is necessarily one, so this particular witness disappears.

The result extends to arbitrary $m\ge3$ when all the remaining powers are available. Keep $p_i$ fixed and choose $R>1-1/(m-1)$. Some losing power must be at least $1/(m-1)$. Such a port cannot be eligible. For fixed $i$, the probability that $j$ is ineligible conditional on this late group is $(1-p_j)^{m-2}$, by uniform face geometry. A common conditional record for all gains would require the probability of power at least $1/(m-1)$ for each specific $j$ to be at most $p_i^{m-2}$, by taking $p_j$ up to $1-p_i$. Choosing $p_i$ sufficiently small violates the union bound. The restriction on additional storage matters. An unobserved mode can break the sum argument. Changing the motion after learning the label is also a distinct premise if the continuation no longer exists with its promised speed and schedule.

## Reproduction and proposed readout

The [checks](allzeros-checks.csv) use direct complex Hamiltonian time stepping with an event on the first signed projection, plus independent matrix exponentials at all eligible deadlines. Across 240 tests including exact and perturbed equality the largest first-time error was below $7\times10^{-16}$ and the largest scheduled residual amplitude below $6\times10^{-16}$. Perturbing launch phases with the controller held fixed gave median [scheduled winning power](allzeros-phase.csv) $3.96\times10^{-6}$ for .01 radian standard deviation. An exact dark time is an especially fragile sign of interference.

[Independent ensembles](allzeros-data.csv) with 262,144 launches per design gave joint fractions .01218 and .03609. The [winner-only planner](fastface.md) gives .02430 for both and the observed values .02416 and .02428. It drops the promise of later scheduled zeros. [Replay](README.md#replay), seed 8501.

For a single planned comparison with the specified power tolerance, sharp time cutoff and independent reset trials, use the second minus first joint fraction. A midpoint .01215 separates equality from the lower gap .02430. With 93,587 per preparation, the one-sided Hoeffding bound for each model is at most .001. [Synthetic checks](allzeros-trials.csv) use 20,000 repetitions. Independently calibrate speed, hidden leakage, transducer error, timing resolution near .55 and phase. Treat lost launches and ambiguous decisions with lower and upper counts, and require the uncertainty bracket to clear the cut. A device that can merely approximate the scheduled zeros needs a relaxed angle bound. This is a proposed analog test. No conversion into photon clicks is implied.

**Decision.** The fastest label and clock can be achieved by a prepared rotation without sorting the scores. The simultaneous appointments are incompatible with displaying all contact powers as a fixed sharp quantum record. The original question of a lasting mark and a universal amount is still open. Next ask what a physically independent record can retain when those other powers are hidden.
