# 77B · A whole turn can hide from three directions

[Index](README.md) · [Prior work and test design](wrappedprobes-protocol.md) · [Program](wrappedprobes.py) · [Data](wrappedprobes-data.csv) · [Checks](wrappedprobes-checks.csv) · [Trials](wrappedprobes-trials.csv) · [Replay](README.md#replay)

**A clock that has made ten full turns still points to twelve.** A phase meter has the same ambiguity. In [77A](twoderivatives.md) we took a derivative to avoid it. Here hold the separation between the two wave preparations fixed, and turn the pair together in random directions. A large hidden rotation rate cannot keep landing on whole turns for most orientations.

![Three fixed directions miss a rotation by whole turns while fresh random directions reveal it. A magnified plot shows the probability of falling within a small phase window.](wrappedprobes.png)

For example, a device can be a perfect exchanger at one setting yet vary rapidly with pulse energy. In our example three perpendicular probes give exactly zero phase difference after correction. Out of 262,144 simulated random pairs just **0.94%** land within .03 radian of zero. A genuine constant rotation gives 100% in the ideal experiment.

This tests one device at one energy, under a restrictive physical assumption. The relative wave state must rotate as a rigid sphere at each total action. The full map including its phase must preserve Hamiltonian geometry. Both assumptions can fail.

## What fixes the extra phase

Take the [canonical setup](twoderivatives.md) and let $n=v^\dagger\boldsymbol\sigma v/N$ be the unit vector of mode shares and relative phase, using the Pauli matrices. A smooth rotation of the sphere can be lifted along a total interval to a smooth unitary $U(N)$. Common phase covariance then gives
$$
 F(v)=e^{i\chi(N,n)}U(N)v,\qquad
 K=-iU^\dagger U'=k_0 I+k\cdot\boldsymbol\sigma .
$$
Primes mean differentiation per unit action. The speed $S$ of the sphere rotation, defined as the maximum speed of a unit vector under changing $N$, equals $2|k|$ by the Pauli commutator. Changing the scalar phase convention of $U$ changes only $k_0$.

For $\lambda=\operatorname{Im}v^\dagger dv$ one has $d\lambda=\omega$. Direct substitution gives
$$
 F^*\lambda-\lambda=N\,d\chi+N(k_0+k\cdot n)\,dN .
$$
Its exterior derivative is $dN\wedge(d\chi-N k\cdot dn)$. Closedness is exactly
$$
 \chi(N,n)=\chi_0(N)+N k\cdot n\pmod{2\pi}.
$$
This integrates on the connected sphere, or use local phase charts with equal exponentials on overlaps. A unitary rotation on each sphere with an arbitrary choice of output phase need not be canonical.

For two inputs $v,w$ at the same $N$, let the angle between their sphere vectors be $\pi/2$. Measure the two interference quadratures for their full outputs, then correct with the input overlap. The relative visibility magnitude before loss is $|v^\dagger w|/N=1/\sqrt2$. Thus
$$
 \Phi=\arg[(F(v)^\dagger F(w))(w^\dagger v)]
 =\operatorname{wrap}\big(N k\cdot(n_w-n_v)\big).
$$
Use matched devices in coherent arms or a common stable device with delay and no memory. The quantity in parentheses is an angle in radians. No derivative measurement is required. At $k=0$ even a very large common $N$-dependent phase cancels for equal totals.

## Why randomness helps, and when it fails

A uniform rotation of the pair makes its difference vector uniform in direction with length $\sqrt2$. Its projection along a fixed axis is uniform between the two extremes, by equal areas of horizontal strips. Before wrapping the angle is uniform on $[-t,t]$ where $t=NS/\sqrt2$. Hence the average cosine is the [standard isotropic pair factor](wrappedprobes-protocol.md) $\sin t/t$, with value one at zero.

For a good reading within .02 radian of zero and absolute circular error at most .01, the actual angle must be within $r=.03$. For $2r\le t\le\pi$ the probability is $r/t\le1/2$. For $t\ge\pi$ divide the interval into full periods plus a remainder. The probability is at most $r/\pi+r/t<.02$. This bound holds at **all** higher speeds. The same exclusion works conditionally for isotropic differences of length at least $\sqrt2$ with adequate visibility, using the longer length in the angle. Exclude near-orthogonal spinors by the preparation design.

* A fixed menu of directions has no such guarantee at unbounded speed. At $t=2\pi$ with $k$ on one axis, the three coordinate directions give zero modulo $2\pi$. For any finite list project along one axis and call the projections $d_j$ in units of the difference length. Place fractional parts of $\ell(d_1,\ldots,d_m)$ for $0\le\ell\le M^m$ into $M^m$ equal boxes. Two share a box. The difference gives a nonzero integer $q$ with $qd_j$ all within $1/M$ of integers. As $M$ increases, either the integers are unbounded or there is an exact period whose multiples work. Take $t=2\pi q$.
* This also applies to a preannounced random list when the device is allowed to adapt to it. A digital random generator with finite support by itself cannot meet a total variation bound against a continuous distribution. Use physical randomization with a justified law or a separate speed ceiling. With $t\le t_{\max}$ and direction error at most $\epsilon$ in chord length, add $t_{\max}\epsilon$ to the angle budget. Precision of **total matching** may separately require bounds on common phase drift.
* Setting $\chi=0$ by hand can make every comparison vanish for arbitrary speeds. [77A](twoderivatives.md) explains the lost canonical premise.
* Even with canonicity, the unit-time generator $H=\theta(N)X$ with $X=2\operatorname{Re}\bar a b$ and $\theta=(\pi/2)[1+\sin^2(10\pi(N-1.2))]$ exchanges perfectly at every tenth from 1.2 through 1.8, with zero speed there. At every midpoint it leaves the actions alone. A speed at a tested total cannot protect the interval by itself.

## Registered test and checks

At $N=1.5$ ask whether $S\ge .06\sqrt2/N=.05657$ per action unit. With the [specified budgets](wrappedprobes-protocol.md) any such fixed device qualifies on one independent pair with probability at most $.50+.01+.02=.53$. Require 29 of 32 qualifiers, counting missing pairs as unsuccessful. The [binomial tail](wrappedprobes-trials.csv) is below .00000583, plus .001 joint calibration risk. At zero speed the conditional pass probability is at least .99632. Independently verify orientation distribution, path and power matching, phase stability, visibility, linearity and loss, including their joint error on the compensated angle. The probability statement requires those premises. It is pointwise in a fixed device, with no simultaneous guarantee over devices chosen after looking. Failure to qualify can also be caused by dephasing or preparation error.

Run **python3 LocalExchange/wrappedprobes.py** under [Replay](README.md#replay), seed 77002. For $H=(A+NB)\cdot(Nn)/2$ with nonparallel $A,B$, [integration of both complex waves](wrappedprobes-checks.csv) agrees within $3.2\times10^{-8}$ radian at 128 steps with an independent matrix derivative. The [random orientation checks](wrappedprobes-data.csv) recombine exact outputs at $N=1.5$ under $H=[\pi/2+\beta(N-1.5)]X$ with $t=\sqrt2 N|\beta|$. All ten cosine and window estimates agree within .01 at the largest sample. The 100,000 simulated batches illustrate the exact tail calculation. No lab run.

This is a classical coherent phase test. Standard wave optics with the same nonlinear interaction gives the same answer. A single-photon ray or an intensity detector alone lacks this cross-path phase comparison. Neither the amount of an action quantum nor the emergence of a record follows. The next question is what restriction on a **single interaction** can make two local measurements informative about the entire interval.
