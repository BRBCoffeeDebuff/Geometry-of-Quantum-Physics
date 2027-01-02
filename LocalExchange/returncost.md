# 80L · What one return rate fixes

[Index](README.md) · [Prior work and test design](returncost-protocol.md) · [Program](returncost.py) · [Data](returncost-data.csv) · [Menu](returncost-trials.csv) · [Spinors](returncost-quantum.csv) · [Optimization](returncost-grid.csv) · [Design](returncost-risk.csv) · [Replay](README.md#replay)

**Prepare a randomly oriented qubit, let the device act and ask whether the original direction still passes.** An intervening projective reading along a fixed axis, with its answer ignored, gives a return probability of two thirds. In a particular hidden-arrow account that same number fixes the average squared length of the straight chord between the old and new arrows. It forces at least **52.71°** of mean angular movement on a unit sphere.

One number cannot tell us which movement occurred. Three rules in the figure have exactly the same ideal return rate. The cheapest has the wrong repeatability. Two orange points on the left show what happens when assumptions fail.

![Failure rate and inferred movement agree for isolated arrows under uniform preparations. Three updates give the same rate at different average angular costs.](returncost.png)

## What an instrument could report

Draw $s$ uniformly on the Bloch sphere, prepare that pure state, intervene, then analyze along the stored $s$. The intervention has fixed controls independent of $s$, and must finish without access to the preparation or analyzer label. A separate controller can restore the analyzer direction at the end. Record the first result if present but keep both branches. Use a calibrated nondestructive measurement or an outcome-dependent preparation for this channel comparison. The observable $F$ is the probability of a positive **last** result.

Write $a$ for the fixed intermediate axis. Ordinary quantum mechanics gives

$$
 F(s)=\sum_{y=\pm1}[(1+y\,s\cdot a)/2]^2
 =\tfrac12[1+(s\cdot a)^2],\qquad F=2/3.
$$

For the identity $F=1$. For an ordinary rotation by $\phi$, $F=(2+\cos\phi)/3$ by averaging the squared overlap. These are [standard average fidelities](returncost-protocol.md). A transition of a classical arrow is an extra hypothesis.

## The useful symmetry

Use probability area $\sigma$ and the [cosine input law](../Receivers/hemisphere-proof.md) $\mu_s(dx)=4(s\cdot x)_+d\sigma(x)$. Allow **any** stochastic change from $x$ to $x'$ conditional on $x$ alone, including the result of averaging over unreported internal choices. The final sign is $Z=\operatorname{sgn}(s\cdot x')$. We impose no first sign or repeatability assumption.

The joint weight of $(s,x)$ is symmetric. Hence $x$ is uniform and, given $x$, the unknown preparation has law $\mu_x$. Even after learning $x'$, this stays true because of the assumed conditional independence. The ordinary hemisphere integral then gives

$$
 E[Z\mid x,x']=\int\operatorname{sgn}(s\cdot x')\,\mu_x(ds)=x\cdot x'.
$$

Thus for $d=\arccos(x\cdot x')$,

$$
 \boxed{E\|x-x'\|^2=2-2E\cos d=4(1-F).}
$$

The corresponding squared chord is $4/3$ in the projective example, with range $[0,4]$ for arbitrary changes. This is an inferred ensemble mean in dimensionless units. Individual angles are unobserved. An actual path could wind before reaching the same endpoint.

## What the one number forces

Use the [Goemans–Williamson inequality](returncost-protocol.md) in radians. Let $d_*=2.33112237\ldots$ be the positive interior solution of $\tan(d_*/2)=d_*$, and $c=d_* /(1-\cos d_*)=1.38005014\ldots$. Differentiating $d/(1-\cos d)$ gives this unique minimum, since $\tan(d/2)-d$ first decreases then increases to infinity. Therefore

$$
 E d\ge 2c(1-F),\qquad \operatorname{ess\,sup} d\ge\arccos(2F-1).
$$

At $F=2/3$ the limits are 52.714° and 70.529°. **Each is sharp separately** for that single score. To attain the mean, turn by $d_*$ on a fraction $(2/3)/(1-\cos d_*)=.394674$ of trials, otherwise leave the arrow alone. To attain the smallest peak, always turn by $\arccos(1/3)$. Choose an independent uniform tangent direction for each turn.

If one also assigns a first sign along $a$, these two examples cross its equator about 29% and 39% of the time. A repeat test exposes them immediately. The [full projective table](mandatory.md) requires a cosine redraw, giving mean 67.5° here because $x$ is uniform. The three angles answer different questions.

## Two broken controls

* **Only six inputs.** Choose the six signed coordinate axes equally, and let $a$ be north. Return a new arrow at a fixed small angle $\epsilon=.1$ radian from the pole selected by the sign of $x_z$, uniformly in longitude. This gives perfect return on the poles and one half on each equatorial input, just like the projective channel. The six-state mean is exactly $2/3$. Yet the squared chord averages $2-2\cos\epsilon\, E|x_z|$, where $E|x_z|=2/9+8/(9\pi)$ from the two polar and four equatorial cosine preparations. This gives about .995. Under continuous uniform preparations the same kernel gives $F=1/2+\cos\epsilon/4$, close to .749. Six states work for linear qubit fidelity. The arbitrary arrow kernel need not induce a linear qubit map.
* **Preparation available.** Let $t=s\cdot x$ so $t^2$ is uniform. On the lowest third of $t^2$, move just past the equator perpendicular to $s$ by .01 radian, following the shortest meridian. Stay put otherwise. This returns exactly two thirds with mean squared chord about .0615. The posterior used in the proof is now wrong. A shared clock, control line or other memory correlated with the input beyond $x$ needs separate accounting.

## Checks and precision

Run `python3 -B LocalExchange/returncost.py` in the [replay environment](README.md#replay), seed 80012. With 280,000 samples per main rule the projected redraw gave $F=.666557$ and squared chord 1.332452. The withheld 1.21-radian rotation around $(1,5,-2)/\sqrt{30}$ gave .783929 versus .784340. For compliant rules all discrepancies in failure probability versus chord divided by four were below .0012. The independent complex-amplitude evaluation averaged .666821, with .668618 in direct two-shot sampling. Several controls share input draws. A linear program over 12 to 3,072 angular intervals reduced the discrepancy in the minimum mean from .000118 to below $5\times10^{-8}$ radian. Grid refinement is separate from sampling error.

As a single prospective contrast, take 15,000 independent launches. Reject a **45° mean cap under these model assumptions** at 4,640 or more observed negative final results. Count unresolved launches separately and outside this negative count. With an independent total probability bias bound .008, the largest null rate is $\pi/(8c)+.008=.292554$ and the smallest projective rate $1/3-.008=.325333$. The binomial false rejection bound is .00000365 and the miss bound .00001284. This requires independent calibration of preparation and axis generation, time gates, state survival, misses, dark signals, orientation and isolation of the two controllers. No such calibration has been measured.

For example, replacing a uniform $s$ by a menu representative within chord distance $\delta$ changes the input law in total variation by at most $\delta/2$. The positive density difference is supported where $(s-s_{\rm menu})\cdot x>0$, so the hemisphere formula gives that bound directly. Under the original input law the final sign can flip only for $|s\cdot x'|\le\delta$. Given $x,x'$ this band has $\mu_x$ mass at most $2\delta$ by antipodal pairing. Thus $2.5\delta$ is a conservative contribution for the two replacements together if the kernel stays fixed. Arbitrary six-state sampling does not have this precision.

**Decision.** The symmetry gives a short explanation of one average. It uses a particular preparation law, an inaccessible direction and an isolation assumption. The conventional projective prediction takes fewer steps. Next check whether a different last-axis distribution allows a genuinely finite preparation list.
