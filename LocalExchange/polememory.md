# 79Y · A rare output reveals a smooth memory

[Index](README.md) · [Prior work and test design](polememory-protocol.md) · [Program](polememory.py) · [Data](polememory-data.csv) · [Forward controls](polememory-control.csv) · [Histories](polememory-trials.csv) · [Replay](README.md#replay)

**A smooth wave can remember too much.** Imagine painting a quarter of a ball blue to mark the first outcome. Let the paint move with the surface, with no tears or overlaps. Now look through a little round window at the top. For the second outcome to be independent, one quarter of every window would have to be blue. As the window shrinks, it sees solid blue, no blue, or a smooth edge cutting it in half. None gives a quarter.

That argument rules out one attractive way of reusing a wave's relative phase between pulses. It concerns an isolated memory and a specific readout. A larger apparatus or a reset that acts differently on each record can behave differently.

![Three possible limits of the first label frequency among rare second outputs, and two missing histories for a six-sector example.](polememory.png)

## The physical question

Take a sequence of independent, freshly prepared one-excitation inputs. A lossless binary mixer and ideal detectors give A with probability $q$ on the first launch and $p$ on the second. The product state and local readouts give $\Pr(AA)=qp$. Fresh classical uniform thresholds give the same labels. A wave calculation alone gives two intensities. An extra rule must produce the records.

Could one **closed pair of modes** do the work of the changing private rank in [79X](rangecontrol.md)? Give it the threshold rule for free and put the energy transfers aside. Write its normalized complex amplitudes as $a,b$, with common phase unobservable. The two real coordinates left can be represented by the unit sphere

$$
 s=(2\operatorname{Re}(\bar a b),\,2\operatorname{Im}(\bar a b),\,|a|^2-|b|^2),
 \qquad r=|a|^2=(1+s_z)/2.
$$

Start with uniform area. Since normalized area is $dr\,d\phi/(2\pi)$ in relative angle $\phi$, choosing A when $r\ge1-q$ gives exactly the first probability. Between readings use a single $C^1$ diffeomorphism $F_q$ on this sphere. It can be nonlinear and can depend on the earlier setting and time. The later choice $p$ is free and made after the update. No fresh randomness, separate branch control, access to another phase reference or hidden external state is allowed. A smooth fixed-action Hamiltonian flow on the ray sphere is one example.

## One earlier cut

In terminal coordinates the first A occupies the closed patch $D=F_q\{s_z\ge1-2q\}$. Its boundary is an embedded regular circle for $0<q<1$. The last A selects the cap $C_p=\{s_z\ge1-2p\}$. Let $\mu$ be the pushed-forward probability. For a diffeomorphism it has a positive continuous area density. Thus

$$
 \lim_{p\downarrow0} \frac{\mu(D\cap C_p)}{\mu(C_p)}\ \in\ \{0,1/2,1\}.
$$

Interior and exterior follow from neighborhoods of the north pole. At a boundary point use normal coordinates centered there. The cap becomes a disk. Rescale to the unit disk. A regular defining function divided by the radius tends to a nonzero linear function, so its sign converges off one diameter. The density including the chart Jacobian tends uniformly to a positive constant. Bounded convergence gives one half. Ties have zero area. This proof also works with a positive continuous initial density if the desired marginals are imposed.

Independence would require this quotient to equal $q$ at every $p$. Its limiting distance from $q$ is at least $\min(q,|q-1/2|,1-q)$. For $q=.25$ the gap is at least .25. For example rotate the old cap so its unit normal has vertical component .5. Its edge goes through the pole. At $p=.01$ the first A fraction among last As is .487707, hence the **unconditional** joint rate is .004877 instead of .0025. The gap in the joint rate vanishes as the last cap shrinks. For $q=.5$ turn the old hemisphere vertical and every cap is exactly bisected. A fixed first setting at either endpoint has a constant answer.

## How many balanced readings work?

Prescribe $n$ balanced earlier settings and fixed smooth updates independent of the outcomes. Carry every earlier circle forward to the final sphere by its remaining composition. In the shrinking last cap every circle through the pole contributes a tangent line. All others give fixed signs. Apart from the at most $2n$ rays cut out on the circle of directions, each direction has one limiting word of earlier labels. Tangencies may lose sectors. The preceding convergence argument applied to all indicators gives at most $2n$ words of positive limiting probability for $n\ge1$.

The conditional distribution of those words given a final A consequently has limiting total variation distance at least $\max(0,1-2n/2^n)$ from uniform. This is the mass the uniform distribution places on missing words, using total variation as the maximum probability difference over events.

* With two earlier balanced readings a cyclic rotation of the three axes suffices. The two earlier signs occupy four equal quadrants in every last cap.
* With three earlier balanced readings the distance is at least .25. Three vertical cuts with normals 60 degrees apart attain this particular bound. Six equal sectors have probability $1/6$ each. This example already misses two unconditional histories. It does not claim sharpness subject to all earlier marginals and joint laws being ideal.
* The last threshold has to be variable for this proof. It does not exclude a specified finite menu of balanced tests.

## Ways to evade the argument

Unroll relative phase as $f=\phi/(2\pi)\in[0,1)$. With $t=1-q$ apply the piecewise area-preserving baker map

$$
 (r',f')=\begin{cases}
 (r/t,tf)&r<t,\\
 ((r-t)/q,t+qf)&r\ge t.
 \end{cases}
$$

The two pieces have determinant one and disjoint angular images. The map is invertible almost everywhere. On either label, $r'$ is uniform conditional on all the earlier labels and settings by induction. This works for arbitrary finite strings of independently selected settings and retains the past in increasingly fine angle intervals. The jump across $r=t$ and the angular seam prevent a smooth sphere update. A smooth swap with an additional independent sphere also supplies an independent second label. These are distinct changes of premise. Neither derives a detector or pays its energy bill.

## Independent checks and failed shortcut

Run `python3 -B LocalExchange/polememory.py` in the [replay environment](README.md#replay), seed 79025. The left panel uses 160,000 direct, conditionally uniform cap points per setting. For a rotated first normal of height $h$, compare with the azimuthal fraction at $s_z=1-2v$,

$$
 \pi^{-1}\arccos\!\left[\frac{1-2q-h+2hv}{2\sqrt{(1-h^2)v(1-v)}}\right]_{\text{argument clipped to }[-1,1]},
 \qquad v\ \text{uniform on }[0,p].
$$

The largest change between 16,384 and 131,072 midpoint values was $2.26\cdot10^{-7}$. The largest sampled discrepancy was .00249 for single cuts and .00275 or less for word cells. Shared samples across controls are dependent. These cap samples simulate conditional distributions directly. They cannot be counted as unselected laboratory trials.

An initial forward control failed. I treated the second, unequal threshold as independent of the first and last thresholds on a perpendicular axis. For settings $(.25,.7,.5,.17)$ the naive cyclic prediction for 1111 was .0595. The forward frequency in 400,000 unfiltered runs was .0691525. Signs are independent, magnitudes are constrained. Integrating the second azimuthal threshold over the allowed initial height band and using the third sign symmetry gives .068733. The original product and the corrected integral are both in [the table](polememory-control.csv). The piecewise control gave .0148275 versus independent .014875. Reversing its four steps recovered both coordinates within $1.1\cdot10^{-14}$.

**Decision.** Conditional impossibility for a specific two-coordinate memory. This explains why storing a continuous rank is a real physical assumption even with an unused phase. The product rule remains shorter. There is no apparatus-independent finite setting in this proof, no inference of a fundamental difference from quantum mechanics and no constraint on all holographic boundary states. The next test needs a calibrated bound on how fast the edge can bend.
