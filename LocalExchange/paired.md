# 60P · The best pair of directions

[Index](README.md) · [Prior work and test design](paired-protocol.md) · [Program](paired.py) · [Data](paired-data.csv) · [Controls](paired-tests.csv) · [Replay](README.md#replay)

Two laboratories each receive a pair of possible paths. There are two ways to supply a matched signal. If the paths keep a steady phase relation, mixing them equally at both ends lets the alternatives reinforce one another. Erase the relation and the reinforcement averages away. Turning both hands of either laboratory's local clock together has no effect. A stable relation between the **two paths** still matters.

![Probability of two clicks on all trials with both mixers balanced](paired.png)

With the settings in the [design](paired-protocol.md), two clicks occur on 4.6125% of pumps for aligned coherent pairs versus 2.4519% after complete dephasing. Each counter on its own has exactly the same statistics in both preparations. Looking at just one of the original paths on either side erases the distinction.

## What the instrument records

Unlike [60O](idler.md), route one selected output of a passive two-mode mixer on each side to one binary counter. Leave its other output unobserved. Record neither, B only, A only or both on **every** scheduled pump. The model assumes isolated pulses, known source brightness, no extra modes or afterpulsing, trials separated by the recovery time, independent loss and dark events in the same fixed gate. Check with blocked pumps, single-arm attenuation, calibrated inputs in each port and separate interference runs locking the relative phase. Drift of that phase or unequal modal overlap reduces the distinction.

For one prespecified test use the both-click frequency on 100,000 fresh independent pulses. Reject complete dephasing above 0.03532 if the joint calibration and missing-data allowance is at most 0.001 absolute. Conditional on these bounds the chance of a false rejection is below $e^{-2(100000)(0.03532-0.024519-0.001)^2}<5\times10^{-9}$ by Hoeffding. The lower tail under the aligned model is comparably small. Calibration failure needs a separate probability budget. A near-zero distinction could reflect loss of phase stability. Even perfect rejection excludes just this matched alternative. Other preparations, including classical fields with correlated phases, can produce fringes.

## Proof for the two specified sources

Take the two equal independent squeezed pairs of 60O with mean $\mu$ per mode and $z=\mu/(1+\mu)$. Local number conserving optics and counting commute with an arbitrary common phase shift in each lab. We may therefore average over these shifts. In each total $n$ the unnormalized source vector is

$$
(1-z)z^{n/2}\sum_{j=0}^n e^{ij\gamma}|j,n-j\rangle_A |j,n-j\rangle_B .
$$

Here $\gamma$ is the relative pair phase. Removing the cross terms gives the separable competitor, equivalently a uniform average of $\gamma$. All sector probabilities $(n+1)(1-z)^2z^n$ are unchanged. There is no appeal to a shared absolute optical phase.

Let $P,Q$ project on the analyzed modes, absorbing the source phase into the second analyzer. With a choice of phase sign the squared conjugate overlap is

$$
\rho=\operatorname{tr}(P Q^T)=|\cos u\cos v+e^{i\phi}\sin u\sin v|^2,\quad 0\le u,v\le\pi/2 .
$$

$\phi$ combines the relative source phase and both local phases. Let $a,b$ be efficiencies, $x,y$ dark probabilities, $g=(1-x)(1-y)$. The no-click effect before dark events multiplies a component containing $j$ analyzed photons by $(1-a)^j$. Thus it acts by the symmetric tensor power of $I-aP$ on each sector. Contracting the matching indices in the source gives the trace of that power of $M=(I-aP)(I-bQ)^T$. Summing the traces with weights $z^n$ gives $1/\det(I-zM)$ by triangularizing $M$ and summing two geometric series. Convergence follows from $\|M\|\le1,z<1$.

Joint silence hence has probability

$$
p=\frac{g(1-z)^2}{\det(I-zM)}
=\frac{g}{(1+\mu a)(1+\mu b)-c\rho}
=\frac{g}{h+k\sin^2(\phi/2)}
$$

where $c=\mu(1+\mu)ab$, $d=1+\mu(a+b-ab)$, $h=d+c\sin^2(u-v)$ and $k=c\sin(2u)\sin(2v)$. Its uniform phase average is $q=g/\sqrt{h(h+k)}$ by substituting $\tan(\phi/2)$. Single silences $A=(1-x)/(1+\mu a)$ and $B=(1-y)/(1+\mu b)$ are fixed by the thermal marginals. Thus the full table is $(p,A-p,B-p,1-A-B+p)$, with $q$ replacing $p$ after dephasing.

Total variation is $2|p-q|$. The phase average is the geometric mean of the endpoint probabilities, hence at most their arithmetic mean. The larger deviation is at alignment. It equals

$$
\frac{g}{h}\left(1-(1+k/h)^{-1/2}\right)
$$

before doubling. It decreases with $h$ and increases with $k$. Balanced analyzers $u=v=\pi/4$ attain $h=d,k=c$ simultaneously. This proves the optimum for one specified pair of counters. Vacuum, complete loss in one lab or a continuously firing counter give zero distinction.

## Independent checks and cost

[Controls](paired-tests.csv) exponentiate the two local rotation generators in each photon sector, square the amplitudes or sum separate probabilities and apply binomial losses. Seed 29611 changes both absolute phases. The largest omitted probability at cutoff $L$ is bounded by $z^{L+1}[L+2-(L+1)z]$. Cutoffs 5, 15 and 32 separate that tail from rounding. All final cell errors are below $10^{-9}$ including $\mu=0.37$ with efficiencies 0.54 and 0.93. Phase averaging uses 2 to 64 points and angular scans use 19 to 83 per axis. These are quadratures. Pulses are only proposed.

The conventional two-mode determinant gives the probabilities directly. The geometric gain is the short explanation of which conjugate directions maximize their difference. It needs the same two mode pairs, one brightness, two efficiencies, two dark probabilities, two mixing angles and a relative phase. The four cells contain only one adjustable number once the marginals are set. Neither the Born rule nor the source quanta follow from the angle.
