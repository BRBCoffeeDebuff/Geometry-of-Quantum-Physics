# 73Z · Which part of the apparatus came back?

[Index](README.md) · [Prior work and test design](echoangle-protocol.md) · [Program](echoangle.py) · [Data](echoangle-data.csv) · [Sharp bounds](echoangle-bounds.csv) · [Angles](echoangle-angle.csv) · [Refinement](echoangle-refine.csv) · [Random cases](echoangle-random.csv) · [Power](echoangle-power.csv) · [Trials](echoangle-trials.csv) · [Replay](README.md#replay)

Tilt the first divider, reverse the preparation and check whether the **entire** initial state came back. A hidden register can turn even while the visible wave follows the intended path. Reversing only the visible wave may miss the extra turn.

In the [shared-sign example](ordertrace.md#what-the-memory-hid), the probability of failing the full return test rises from 11.38% to 16.79%. A single finite tilt, together with two independently calibrated measurements at balance, confines the squared error in the proposed direction of change to $[0,.0531]$ in the separate device and approximately $[.3642,.4352]$ in the shared device. This is an interval for a geometric error, not the probability that a pulse was misdirected.

![Bounds from one return at each angle separate a shared sign from separate controls. Reversing only the visible path misses a stored rotation.](echoangle.png)

A second example shows what the test leaves open. Two devices store exactly the same rotation. Just one uses it later. Every first-stage return agrees but the measured two-stage responses are 1 and 1.6. The sharpest test of that difference is still to operate both stages.

## What the return measures

Let $X$ denote one centered imbalance, for instance $A$ in [73Y](ordertrace.md), in a specified action unit. The entire prepared pure state is $\psi$. For this comparison assume the control is $\psi_h=\exp(-ihG)\psi$ for a fixed self-adjoint generator. Let $v$ be the component of the derivative orthogonal to $\psi$ at zero, so $\|v\|^2=\operatorname{Var}G$. The proposed calibration is $2v=X\psi$. Measure $b=\langle X^2\rangle$, the slope $d=\partial_h\langle X\rangle_0$ and the failure probability $q=1-|\langle\psi,\psi_h\rangle|^2$ for a nonzero setting. The first two are independent calibrations, not obtainable from this single return.

Expansion of the squared distance gives
$$
 \mathcal E=\|2v-X\psi\|^2=4\operatorname{Var}G+b-2d .
$$
Indeed $d=2\operatorname{Re}\langle v,X\psi\rangle$. This uses a full-state derivative, including any store entangled with the wave. A direct phase reference can generate $iX\psi$ if the generator assumption holds. Measuring its action by an intensity imbalance still needs a physical calibration.

## Sharp interval from a single return

Assume the occupied spectrum of $G$ lies in an interval of width at most $W>0$, with $0<hW\le\pi$. Write $s=\sqrt q$ and $z=hW/2$. Then

$$
 \frac{(\arcsin s)^2}{h^2}\ \le\ \operatorname{Var}G\
 \le\ \frac{W^2s^2}{4\sin^2 z},\qquad 0\le s\le\sin z. \tag{1}
$$

This interval is sharp **using the return and width alone**. Other data can narrow it. Multiply each endpoint by four, add $b-2d$ and intersect with the nonnegative axis for $\mathcal E$. An empty intersection falsifies part of the calibration.

* The distance between the endpoint rays is $\arccos|\langle\psi,\psi_h\rangle|=\arcsin s$. The path length is $h\sqrt{\operatorname{Var}G}$, giving the standard speed limit. The variance is at most $W^2/4$ by centering on the interval midpoint. Since $z\le\pi/2$ this also gives $s\le\sin z$.
* For two independent draws $g,g'$ from the spectral law of $G$ in $\psi$, $q=2\mathbb E\sin^2(h(g-g')/2)$. Since $\sin u/u$ decreases on $[0,\pi/2]$, this is at least $h^2(\sin z/z)^2\operatorname{Var}G$. The independent draws are an integral identity. There is no assumption that the optical stages act independently.
* The lower endpoint is attained by equal weights at $\pm\arcsin(s)/h$. For the upper take endpoints $\pm W/2$ with probabilities $p,1-p$ solving $4p(1-p)=q/\sin^2 z$. Varying the separation continuously between these choices while adjusting the weights attains the entire interval.

If speed is expressed in inverse seconds, $h$ is in seconds. Here it is a dimensionless control coordinate. The test is not an identification of travel time or frequency with a new spacetime coordinate. A width bound is essential for the upper endpoint. At $h=1$ and equally occupied frequencies $\pm\pi$ the return is perfect with variance $\pi^2$. Repeating whole turns makes this failure arbitrarily large. For $W=0$ the full speed and failure are both zero.

For a mixed preparation a trace overlap can be a different observable. The maximally mixed two-level state is unchanged by a diagonal generator with eigenvalues $\pm1$, so its normalized trace overlap is one at every setting despite generator variance one. One needs access to the coherent preparation and its inverse, or an operationally equivalent comparison with the specified purification.

## The shared sign

Use the two amounts and the stored fair sign $H$ in 73Y. With $t=.5$ of probability .75 and $t=1.5$ otherwise, put $\lambda=1/\sqrt2$ in the first sector only, or zero throughout in the separate control. A rotation at speed $(t+H\lambda)/2$ changes the first path sign. Every sector starts in the uniform four-path vector $f$. Both apparatuses have $b=d=.75$, but the full speed squared is $\mathbb E(t+H\lambda)^2/4$ and the squared error is $\mathbb E\lambda^2$. The latter is either zero or .375. Their occupied spectral widths are 1.5.

The full return probability is $(\mathbb E\cos(h(t+H\lambda)/2))^2$. Projecting only the path back onto $f$ gives $\mathbb E\cos^2(h(t+H\lambda)/2)$. It happens to detect extra speed in this example, since every additional first-order component changes the path. This coincidence fails in the next example.

## A register that can be used or ignored

Use the four orthogonal path directions $f,a,b_0,c$ of [73Y](ordertrace.md#two-changes-that-have-the-same-distance), here with $b_0=Bf$, and a second two-dimensional register. Write $a_j$ etc. for the same path with register $j$. Denote $J_{x,y}=|x\rangle\langle y|-|y\rangle\langle x|$ for orthogonal real directions. Start at $f_0$. Tilt the path from $f$ toward $a$ by $h/2$ while turning the register from 0 toward 1 by $th$. The two changes are in independent tensor factors. The first-stage tangent is $a_0/2+t f_1$.

The second-stage skew generator rotates $f_j$ toward $c_j$ and $a_j$ toward $b_j$ at speed $1/2$ for both registers. Add
$$
 g(J_{b_0,f_1}+J_{c_0,a_1}).
$$
This term commutes with the first path sign because that sign exchanges the two summands. It kills $f_0$, so the second tilt at balance is still $c_0/2$. Yet it maps $f_1$ into $g b_0$. Equation (2) of 73Y gives a mixed response $1+2tg$. The phase order signal stays zero.

The visible first-stage return is always $\cos^2(h/2)$, and the full return is $\cos^2(h/2)\cos^2(th)$. Choose $t=.4$. Whether $g=0$ or $.75$, these agree at all settings. The squared error is .64 in both. The first control indeed writes a record. The second controls whether that record affects the chosen observable. A bound from the first stage alone cannot exclude a large response error if the downstream coupling is unconstrained.

## Experimental and numerical checks

For the specified coherent source, prepare fresh replicas, tilt by $h=.8$, undo the common preparation and test the original complete input. Keep all triggers, recording lost returns as failures. Independently check the generator width, inverse error, calibration of the initial slope and second moment, and reference drift. Assuming $b=d=.75$ under a vanishing tangent error, (1) gives $q\le\sin^2(.8\sqrt{.75}/2)=.115276$. Include propagated calibration error in a .002 absolute failure-rate allowance. At $n=8192$ reject that null above $.115276+.002+\sqrt{\log(1000)/(2n)}$ or about .13781. This has one-sided size at most .001 and power at least .999 against .16793 for independent launches by Hoeffding. Simulation gave .11694 and .16980. The 512-run comparison is descriptive.

[Code](echoangle.py) checks endpoint laws, 125 independently exponentiated random Hermitian generators and directional derivatives. Seed 73026. A naive subtraction of two near-unit numbers lost precision in the smallest derivative check. Computing the norm of the component perpendicular to the starting state avoids that cancellation. Checks use $10^{-9}$ for identities and $10^{-6}$ for refined slopes. The figure shows separate population bounds at each angle. No confidence level is asserted for an entire scan.

**Decision.** A finite echo can bound full-state calibration for a controlled pure device. In an ordinary detector one cannot assume access to an environmental inverse. The known variance formula is shorter if the generator is known. Geometry helped by giving an interval when only its width was supplied. A remaining question is whether an interference experiment can bound just the part of the stored change that a later meter actually uses, without resetting the memory.
