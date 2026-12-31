# 68K · One measurement halfway through

[Index](README.md) · [Prior work and test design](midfringe-protocol.md) · [Program](midfringe.py) · [Data](midfringe-data.csv) · [Refinement](midfringe-grid.csv) · [Attacks](midfringe-attacks.csv) · [Trials](midfringe-trials.csv) · [Replay](README.md#replay)

**Look halfway through the sweep.** Imagine some clock hands have to finish one full turn ahead of the others. If all turn at steady rates, the two groups are opposite halfway through. They can agree better at the halfway mark by postponing some motion until later. We can calculate exactly how much that costs.

For a mean of half a turn the least possible integrated variance of rates is .25. Allow .30, and the largest possible halfway visibility is about .6461. Allow .50 and the clocks can still agree perfectly halfway through. This is variation between clocks, measured in turns on a fixed unit interval. The physical cost of changing a control remains separate.

![Optimal halfway interference for several winding fractions and example schedules that attain the bound](midfringe.png)

Under the same independent calibrations as [68J](manyclocks.md), we can replace a scan of 65 settings and 520,000 validation readings with **one setting and 600 readings**. Verifying the calibrations may be harder than running either test.

## Precise result

Use any finite rank $r$, absolutely continuous unitary $U(t)$ with $U(0)=U(1)=I$, cap fraction $t$, Hermitian generator $H=U^\dagger U'/(2\pi i)$ and equal input weights. Write $h=\mathrm{tr}(H)/r$, $K=\int_0^1\mathrm{tr}[(H-hI)^2]/r\,dt$, $f$ for the fractional part of $\int h$, and $q=f(1-f)$. The determinant implies $rf$ is integral. Define $V=|\mathrm{tr}\,U(1/2)|/r$.

A budget $K\le B$ is possible exactly when $B\ge q$. The minimum follows also from the [known length inequality](midfringe-protocol.md). For $q>0$ the **exact maximum at halfway** is
$$
 V_{\max}(f,B)=
 \begin{cases}
 \sqrt{1-4q\cos^2\!\left(\dfrac{\pi}{2}\sqrt{(B-q)/q}\right)}
       &q\le B\le2q,\\
 1&B\ge2q .
 \end{cases}
$$
If $f=0$, a scalar path gives visibility one for any nonnegative allowance. The formula concerns a family of return matrices. It does not require a microscopic model that produces the family. Smooth controls can round corners of the witnesses, so their limiting visibility is the same. The budget is an upper bound.

## Proof

**1. Changing eigenvectors cannot buy extra visibility.** Multiply the path by $\exp(2\pi i\int_0^t(f-h))$ so the instantaneous mean is $f$. This preserves closure, visibility and $K$. Take absolutely continuous eigenvalue arguments in turns $\theta_j$ starting at zero. One justification is to use a cut avoiding the finite spectrum on each of finitely many short intervals. The local Hermitian log is absolutely continuous, as are its ordered eigenvalues by the Hermitian perturbation bound. Relabel at joins and add integers for continuity. At almost every $t$,
$$
 \frac1r\sum_j(\theta'_j-f)^2\le \frac1r\mathrm{tr}[(H-fI)^2].
$$
To see it, match spectra of $U(t)$ and $e^{-2\pi i f s}U(t+s)$ by [Hoffman–Wielandt](midfringe-protocol.md) and divide squared chord distances by $(2\pi s)^2$. Small increments match within the clusters at $t$ because distinct eigenvalues there have positive separation. Within a coincident cluster all starting values are identical. The limit gives the displayed inequality even through persistent degeneracies. The generator here is in the adjusted frame.

**2. Endpoints and halfway errors spend the same budget.** Average uniformly over labels, denoted by $\mathbb E$. The integers $n_j=\theta_j(1)$ have mean $f$ by the determinant. Write $x_j=\theta_j(1/2)-n_j/2$. Jensen's inequality on each half gives a lower bound on the cost, attained for scalar phase paths with constant rates $n_j+2x_j$ and $n_j-2x_j$ there. Thus
$$
 B\ge K\ge \mathbb E(n-f)^2+4\mathbb E x^2
 =q+D+4\mathbb E x^2,\qquad D=\mathbb E[n(n-1)]\ge0 .
$$
Negative and distant positive integers both cost extra. Write $p=\Pr(n\ \mathrm{odd})$, $s=p(1-p)$. Since $|n-\mathbf1_{\rm odd}(n)|\le n(n-1)$ pointwise, $|p-f|\le D$ and $s\ge q-D$. If $B<2q$ then $D<q$ and both parity groups occur. For $B\ge2q$ the trivial ceiling one will be attained below.

**3. Pair the two parity groups.** Draw independent errors $X,Y$ from the even and odd groups respectively. The halfway complex fringe is the mean of $(1-p)e^{2\pi iX}-p e^{2\pi iY}$. The squared norm of its mean cannot exceed the mean squared norm, so
$$
 V^2\le 1-4s\,\mathbb E\cos^2(\pi(X-Y)),\qquad
 s\,\mathbb E(X-Y)^2\le\mathbb E x^2.
$$
The last inequality follows by subtracting the left side from the right to get the expectation of $((1-p)X+pY)^2$. Define $g(u)=\cos^2(\pi\sqrt u/2)$ on $[0,1]$ and zero above. This decreasing function is convex. Its derivative is $-(\pi^2/4)\sin(\pi\sqrt u)/(\pi\sqrt u)$ up to one and then zero. Since $\cos^2(\pi z)\ge g(4z^2)$, Jensen yields
$$
 1-V^2\ge4s\,g((B-q-D)/s).
$$

**4. No distant integer can improve the result.** For fixed $e\ge0$, $s g(e/s)$ is increasing in $s$. Replace $s$ by $q-D$ in the lower bound. With $u=(B-q-D)/(q-D)$, the derivative of $(q-D)g(u)$ in $D$ is $-g(u)-(1-u)g'(u)\ge0$, by the tangent inequality at 1 where $g(1)=0$. Its minimum is at zero. This proves the ceiling.

**5. Attainment.** Take fraction $f$ of the labels with $n=1$, the others with $n=0$. Put $y=\min(1,\sqrt{(B-q)/q})$ and
$$
 \theta_j(t)=n_j t-(n_j-f)y\min(t,1-t).
$$
Diagonal unitary phases $e^{2\pi i\theta_j}$ close exactly. The variance cost is $q(1+y^2)$, the relative turn at halfway is $(1-y)/2$, and the trace attains the bound. For smooth approximants replace the tent by a smooth rounded tent vanishing at both endpoints with absolute slope at most one. Common scalar motion is free. The scalar weighted proof also covers arbitrary fixed weights for **diagonal paths** if the mean and cost use those same weights. Unequal weights in a rotating eigenbasis are outside this theorem.

## Fixed comparison and attempts to break it

Use [the same equipment and eligibility rules](manyclocks.md#calibration-and-failure-cases). The ordinary controlled quantum prediction is the normalized trace, exactly as for averaging complex classical returns from the individual inputs. A unit scalar aligned with the reference has signed response one. If $f\in[.49,.51]$ and $B=.30$, the largest ceiling is at either endpoint, since increasing $q$ increases both the prefactor and $g(B/q-1)$ in the loss. The bound is .646937 rounded up.

At the equator choose one signed control quadrature using independent reference calibration. Use **600** independent readings in $[-1,1]$, include missed readings as zero, and require total unconditional bias at most .015, including cap placement. Reject this fractional family if the sample mean exceeds .824. A quadrature is at most the modulus. Hoeffding bounds false rejection by $\exp[-300(.824-.015-.646937)^2]<.000379$ and miss against an aligned unit by $\exp[-300(.985-.824)^2]<.000420$. This replaces the scan for this benchmark. Do not run both as primary tests. This accounts for measurement noise conditional on certified bounds. It cannot exclude an alternative whose mean turn or rate budget is unknown.

* [Dense matrix propagation](midfringe-data.csv) multiplies exponentials for two halves after random changes of basis and additional common motion. Ranks up to 100 reach the ceiling. At $f=.5,B=.25$ the initially inferred cost .25000000000000006 predicted $2.34\cdot10^{-8}$ instead of zero. The square root at the boundary amplifies roundoff. The program checks visibility at the specified input and **squared** visibility at the reconstructed cost, both to $10^{-9}$, retaining both predictions. An experimental upper error bar on cost must be applied before taking the square root.
* [Grid refinement](midfringe-grid.csv) uses projected matrix increments. A basis rotating through angle $b\sin(2\pi t)$ for two groups adds a cost obtained by integrating $2b^2\cos^2(2\pi t)(1-\cos(2\pi[t-y\min(t,1-t)]))$. The last errors are below $10^{-6}$ at 4,096 intervals. [50,000 random tests](midfringe-attacks.csv) include nonadjacent integers, unequal diagonal weights and common motion. None exceeded its own ceiling. Cases where the ceiling is one are counted separately by subtraction.
* [30,000 simulated experiments per condition](midfringe-trials.csv) with seed 68011 passed the five-standard-error checks on grouped means. Using area .125 in place of .5 on the steady balanced path gives visibility .924. Delaying all relative motion until after halfway gives one but costs .50. Both can produce a false conclusion if calibration is skipped. The simulation counts provide no hardware validation.

**Decision.** One setting suffices under an independently justified rate budget. The geometry of whole turns and their halfway separation earns a sharp prediction. The hypothesis about the budget still needs a cause. Ask what follows if a local phase response is bounded by that of one ordinary wave in every direction.
