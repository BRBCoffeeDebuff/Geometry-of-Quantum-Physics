# 63E · A cap on temporary erasure imposes a minimum time

[Index](README.md) · [Prior work and test design](peak-protocol.md) · [Program](peak.py) · [Data](peak-data.csv) · [Finite rotations](peak-finite.csv) · [Tests](peak-tests.csv) · [Time samples](peak-series.csv) · [Replay](README.md#replay)

A detector can have the same chance of losing its mark **at every observed time** in two ideal protocols, yet one gives perfect information about its energy and the other does not. There is a geometric speed limit even if we never observe the phase. There is no unique prediction of the final contrast from occupation data alone.

Suppose the chance of finding the mark absent can never exceed one quarter. In units where the proposed frequency difference is one, the shortest possible time for perfect discrimination is bounded below by **4.73906**. Ideal instantaneous changes of basis let us approach it. A naive fast but finite implementation fails this cap badly, even though the final read looks almost perfect.

![The peak condition strengthens the area and time bounds. A finite implementation produces a narrow forbidden spike in the last rotation](peak.png)

## Two intersecting disks

Use [63D](arc.md), with $s=\Delta t$, a common initial mark and an arbitrary common controller. Require $p_1,p_2\le\eta\le 1/2$ throughout. Instantaneous unitaries in the ideal comparison have only a before and after state. Define $c=\langle\psi_1,\psi_2\rangle$ and $a=\langle P\psi_1,P\psi_2\rangle$ with $P$ the projection on bit down. Since $c'=ia$, in a frame where $c$ is real and positive with radius $r$, the inward radial speed is the imaginary component of the similarly rotated $a$.

Write $w=(p_1+p_2)/2$. The possible rotated $a$ lie inside the disks with centers 0 and $r$ and radii $w$ and $1-w$. Upper bounds on radius and speed remain valid if we forget any other restrictions. The greatest height in their intersection is
$$
f_w(r)=
\begin{cases}
w,& r^2\le 1-2w,\\
\dfrac{\sqrt{(1-r^2)(r^2-(1-2w)^2)}}{2r},&r^2>1-2w.
\end{cases}
$$
In the first case the top of the smaller disk is inside the other. In the second, subtracting the circle equations gives the horizontal coordinate $(r^2+2w-1)/(2r)$ of their intersection. The height is nondecreasing with $w\le1/2$, so $|r'|\le f_\eta(r)$. For unequal observed histories one can tighten the construction by retaining radii $\sqrt{p_1p_2}$ and $\sqrt{(1-p_1)(1-p_2)}$ directly. The formula for the averaged radii is an upper bound.

Perfect discrimination requires $r$ to go from 1 to 0. Put $x=\sqrt{1-2\eta}$. Integrating $dr/f_\eta(r)$, counting any backtracking as extra time, gives
$$
\boxed{S\ge S_{\min}=\arccos\left(-\frac{\eta}{1-\eta}\right)+\frac{x}{\eta}.}
$$
Indeed for $1\ge r\ge x$ the free phase arc $c=1-\eta+\eta e^{is}$ has exactly this maximal speed. Its squared radius is $1-4\eta(1-\eta)\sin^2(s/2)$. It reaches $x$ at the displayed arccosine. Below $x$ the maximum speed is the constant $\eta$. A target contrast $D<1$ requires only the integral down to $\sqrt{1-D^2}$. The two endpoint cases are no signal for $\eta=0$ and time $\pi$ for $\eta=1/2$. For very small $\eta$ the required time behaves as $1/\eta+\pi/2-1+O(\eta)$.

One can also combine this with a true finite control bound. If the off-diagonal block coupling the two sectors has norm at most $\gamma$ in these units, the probability current gives $|p_j'|\le2\gamma\sqrt{p_j(1-p_j)}$. For a restored mark starting and ending up,
$$
w(s)\le\sin^2\!\min\{\arcsin\sqrt\eta,\gamma s,\gamma(S-s)\}.
$$
Integrating this envelope must at least cover the cost in 63D. These are necessary conditions. The next construction does not assume a finite $\gamma$.

## How to approach the limit

Use three directions, two marked and one down. Set the down probability to $\eta$ in a common initial state and follow the free phase arc above. From the switch onwards decrease the radius by $x/n$ on each of $n$ steps. Let
$$
h=2\arcsin(x/(2\eta n)),\qquad n\ge x/(2\eta).
$$
At a step beginning with overlap $c=r e^{i\theta}$ choose down amplitudes of modulus $\sqrt\eta$ with product $a=i\eta e^{i(\theta-h/2)}$ in the inner product convention. This leaves two marked components whose prescribed inner product $c-a$ satisfies
$$
|c-a|^2=r^2+\eta^2-2r\eta\sin(h/2)\le(1-\eta)^2.
$$
They exist in a two-dimensional marked space. Since both new vectors are normalized and their joint inner product is unchanged, a **single common unitary** takes the old pair to this pair. Extend the isometry of their spans to a basis. Everything is compiled before the trial, for the two possible models together.

Free evolution for $h$ changes the overlap by $(e^{ih}-1)a=-2\eta\sin(h/2)e^{i\theta}$. It leaves both populations fixed. After $n$ steps the vectors are orthogonal and one last common unitary puts them in different marked directions. The added time $nh$ approaches $x/\eta$ from above. The lower bound is therefore an infimum in the stated ideal control class. There is no measured feedback and no knowledge of the hidden gap in the apparatus.

## What fails in an instrument

Run **python3 -B peak.py** here. [The table](peak-data.csv) compares direct replay of the stored common matrices, quadrature of the radial bound, and numerical minimization over feasible free-arc switch radii. A first search included radii unreachable by the free arc and produced invalid inverse sines. Restricting to $1-2\eta\le r\le x$ fixes the domain. [256 random pairs](peak-tests.csv) at seed 630501 check the radial speed. Ideal comparisons agree within $10^{-8}$. At $\eta=1/4$, eight steps give duration 4.754003. The positive rates are 1 and 0. For the same duration skip the steering and finish with the best common binary read on that pair. The rates become 0.79975 and 0.20025. All down probabilities during the waits are still 0.25. Both final marks are restored.

[Finite implementation](peak-finite.csv) uses one constant generator from the principal unitary angles for each change of basis, with bare detuning active throughout. At duration 0.01 per rotation the higher-frequency population peaks near 0.268 during the first steering update and **0.730 in the final readout rotation**. At 0.001 the largest sampled value rises to 0.739 while the contrast reaches 0.999996. Narrowing the pulse does not remove this excursion. Grid refinement from 32 to 512 intervals per rotation checks its sampled size. One forbidden sample already disproves the proposed implementation. A grid maximum alone does not certify a passing design.

Use 10,000 independent runs for each of uniform-time absence, final absence and final positive rate under both alternatives and both designs. Calibrate the clock, pulses, initial mark and readout separately. Retain all trials with failed readings counted by a predetermined rule. With systematic allowance 0.005 reject the specified realization if any absolute rate error exceeds $0.005+\sqrt{\log(24000)/20000}$, about 0.02746, by a twelve-rate Hoeffding comparison at risk 0.001. Finite rotations require their own predicted rates. The uniform-time rate cannot exclude the observed narrow spike.

For a separate peak audit with $M$ total sampled rates across alternatives and times, grid spacing at most $b$ including both endpoints, $N$ independent trials each, bias bound $\epsilon$, and risk $\alpha$, add $\epsilon+\sqrt{\log(2M/\alpha)/(2N)}+\gamma b/2$ to the sample maximum. The last term follows from $|p'|\le\gamma$. An upper bound below the cap certifies it at that precision. A lower bound above the cap at even one point rejects it. Otherwise record an inconclusive result. Split the total risk if testing both claims as one family.

The same matrix propagation describes mode intensities in an engineered wave network. Occupation records can rule out a claim about rapid discrimination. They do not select the phase history or the outcome on a particular trial.
