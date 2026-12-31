# 62X · The first time two different gaps can look identical

[Index](README.md) · [Prior work and test design](meridian-protocol.md) · [Program](meridian.py) · [Data](meridian-data.csv) · [Path checks](meridian-tests.csv) · [Refinement](meridian-steps.csv) · [Quadrature](meridian-angles.csv) · [Replay](README.md#replay)

Two candidate frequencies would turn a detector in slightly different directions. Could an unobserved interaction make them look the same? Draw the two ideal answers on the rim of a disk. The disturbance has limited speed. It can take a shortcut inward and return some of the way toward the rim. The first question is how much time it needs to bring both answers to a common direction.

For the [two example frequencies](disk.md), the first positive time at which they can give the **same complete spin state** is $2\pi/17$, about 0.3696. At time 0.3 a single analyzer still separates the possible **mean** readings. Repeating at a longer time can lose this guarantee. This is a comparison of sets of allowed models. Each frequency is allowed its own unknown transverse interaction.

![Shortest rotating-frame paths meet inside the disk. The second panel shows when the available length first matches the minimum](meridian.png)

The left plot starts the curves at the two would-be final free directions. It rotates each entire disturbance path into that common final coordinate system. Those starting dots are not two different input preparations. The spin starts along positive $X$ in both laboratory runs.

## The shortest path to an angle

Use [62W](disk.md) in the frame of one candidate. Let $r=\cos\theta$ be the radius, $\theta\in[0,\pi/2]$ and $\varphi$ the polar angle. The available length is $L=2gT$ for interaction norm at most $g$ in angular frequency units. From the point $(1,0)$ on the rim to a ray at angle $0\le a\le\pi/2$, including its origin, the [known metric and extremals](meridian-protocol.md) give
$$
d\ell^2=d\theta^2+\cot^2\theta\,d\varphi^2,\qquad
\ell_*(a)=\sqrt{a(\pi-a)} .
$$

Here is a direct global proof. A path through the center already costs at least $\pi/2$. Otherwise let $\theta_*$ be the maximum latitude and put $p=\cot\theta_*$. A path remaining on the rim cannot move. At every other relevant point Cauchy–Schwarz gives
$$
d\ell\ge\sqrt{1-p^2\tan^2\theta}\,|d\theta|+p|d\varphi|.
$$
The first term integrates to at least its integral to $\theta_*$ and total angular variation is at least $a$. Substitution $p\tan\theta=\sin v$ gives the lower bound
$$
\ell\ge\frac\pi2(\sqrt{1+p^2}-p)+pa.
$$
Minimizing this expression over $p\ge0$ gives the stated $\ell_*$ at $p=(\pi/2-a)/\ell_*$. Use limits for the zero angle. The inequality also holds on portions touching the rim by absolute continuity and zero angular velocity there.

For attainment, write $m=\sqrt{1+p^2}$, use length parameter $s$ and take
$$
w(s)=e^{-ips}\left(\cos(ms)+i\frac p m\sin(ms)\right),\qquad
z_b(s)=\frac{\sin(ms)}m .
$$
Here $w=x+iy$ and $z_b$ is the third component of a pure Bloch vector. Differentiation gives $w'=-z_b e^{-ips}$. Thus the metric speed is one for $0<s\le\pi/(2m)$. At that endpoint the angle is $\pi/2-p\pi/(2m)=a$ for $p>0$. For $p=0$ it reaches the pole. Replacing $p$ by $-p$ reflects the path and leaves $z_b$ unchanged.

## Two frequencies and one end reading

Let $\Delta>0$ be the angular frequency separation. Take half the **shorter** nominal separation,
$$
a=\tfrac12|\operatorname{Arg} e^{i\Delta T}| .
$$
The two possible sets of final local states overlap **if and only if**
$$
\boxed{2gT\ge\sqrt{a(\pi-a)}}.
$$
Any common point away from the pole must have traveled through an angle at least $a$ in one rotating frame. Reaching the pole costs at least as much. Conversely run the reflected paths above at equal speed, slowing them if necessary. The final angles, radii and third components agree. In the laboratory the required transverse coefficients obey
$$
u_x+i u_y=-i\,v\,e^{-i(\omega+2vp)t},\qquad v=\ell_*/(2T)\le g ,
$$
where $p$ takes the sign that compensates that candidate's turn. This follows by lifting $w'$ as in 62W. At $a=0$ no drive is needed. An auxiliary environment is unnecessary to exhibit the ambiguity. Equal final state means equal statistics even for complete local tomography of repeated preparations. Intermediate probes and other input states are outside this test.

Throughout the first relative turn, folding at $\pi$ leaves $a(\pi-a)=(\Delta T/2)(\pi-\Delta T/2)$. The first positive meeting is therefore
$$
T_*=\frac{2\pi\Delta}{16g^2+\Delta^2}.
$$
For $g=0$ this reduces to a whole relative turn. For large separations there may be later intervals of separation after a wrap. Apply the boxed criterion anew. For $2gT\ge\pi/2$ a common pole always suffices.

## An observable lower bound and tests

In the separated regime each angle can move by at most $\Phi=\pi/2-\sqrt{(\pi/2)^2-L^2}$ and each radius is at least $\cos L$. Measure the spin component perpendicular to the shorter-arc midpoint. The two means have opposite signs, each of magnitude at least $\cos L\sin(a-\Phi)$. This uses $a\le\pi/2$. It combines two separate bounds, which need not be simultaneously tight.

At $g=\Delta=1,T=0.3$ this gives 0.025493. For 27,308 independent signed trials, with combined systematic bias at most 0.003 on the signed mean, the sign rule has one-sided risk below 0.001 for each alternative by Hoeffding. Leave a zero mean undecided. Calibrate the rotating reference, preparation, time, transverse strength and readout independently. The design does not assume that the unknown drives agree. A longitudinal change of frequency can make the two models exactly equal at any time, so this restriction is essential.

Run **python3 -B meridian.py** here. [Quadrature and scalar minimization](meridian-angles.csv) check the global lower bound. [Two-component propagation](meridian-tests.csv) solves the laboratory Schrödinger equation for four separations including wraps, at the pole budget and at first contact. At the primary meeting the two pure-state trace distance is below $4\times10^{-13}$. For separated cases the table gives example distances, without minimizing them. [Independent midpoint exponentials](meridian-steps.csv) needed more than 8,192 steps for the strict $10^{-8}$ error target in some cases. The program also checks a constant rotating-frame field and a forbidden longitudinal cancellation. The exact threshold is conditional control geometry inside ordinary quantum dynamics. It gives no spacetime route for light.
