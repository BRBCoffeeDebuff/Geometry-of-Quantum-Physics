# 65Z · What happens between the readings?

[Index](README.md) · [Prior work and test design](insidebit-protocol.md) · [Program](insidebit.py) · [Data](insidebit-data.csv) · [Jump paths](insidebit-paths.csv) · [Derivative](insidebit-step.csv) · [Trials](insidebit-trials.csv) · [Replay](README.md#replay)

Turn away from the detector for one tick. When you look back, its answer is the same on 75% of trials. How often did the bit stay put the entire time?

Two models agree on **every three-reading frequency** at the usual spacing. In the first, the bit never moves on about **62%** of intervals. In a faster example, it never moves on about **34%**. The rest of the apparent agreement includes switches that were subsequently undone. The total number of display changes per interval has a sharp lower bound in the model and can grow without limit for these data.

![As the thermal model approaches its fast limit, the expected number of changes rises and the probability of different endpoints stays fixed.](insidebit.png)

A practical check is to look one quarter of the way through on fresh trials. The same early data predict at least **11.58%** different endpoints by then. A gated apparatus that waits a quarter of a tick and then speeds up reproduces every ordinary reading while violating this prediction.

## The shortest argument

Use the equilibrium continuous reversible rate model in [65X](threebits.md) and the spectral probability law $\rho$ in [65Y](laterbit.md). For $0<s<1$ let $D_s$ be the probability the endpoints differ over $s$ sampling intervals. For $D_1>0$ put $u=D_2/D_1-1$ and $g_s(x)=(1-x^s)/(1-x)$. Then
$$
 D_s\ge D_1 g_s(u),\qquad
 E N_{\rm flip}\ge D_1\frac{-\log u}{1-u}. \tag{1}
$$
$N_{\rm flip}$ counts **all changes of the binary display** over one interval of length $\tau$. It ignores internal jumps that leave the display unchanged. The second quantity is an expected count, dimensionless. Divide by $\tau$ for a physical rate. Neither is energy or action.

**Proof.** The probability law proportional to $(1-x)d\rho$ has mean $u$. As in 65Y, $D_s/D_1$ is its expectation of $g_s$. The integral representation
$$
 g_s(x)=s\int_0^1(1-v+vx)^{s-1}\,dv
$$
is convex also for $0<s<1$ since the exponent is negative. Jensen proves the first bound. A finite generator has probability $O(s^2)$ of multiple jumps in the short interval. Stationarity therefore gives
$$
 \lim_{s\downarrow0}D_s/s
 =\tau\sum_i\pi_i\sum_{j:Y_j\ne Y_i}Q_{ij}
 =E N_{\rm flip}.
$$
Taking the limit proves the second bound. At zero flow both quantities vanish. For intermediate delays $1<s<2$ the integrand is concave and this Jensen inequality reverses.

The single active pair with any leftover states isolated in [65X](threebits.md) attains both bounds at once. Its only changing mode has eigenvalue $u$. A connected model approaches the bounds when a weak reset links the components. This uses the classical spectral and counting methods in the [prior-work screen](insidebit-protocol.md).

## No upper count from these readings

Let $V=q(1-q)$, $a=1-D_1/(2V)$, $b=1-D_2/(2V)$. When $b>a^2$ the connected family of 65Y has an eigenvalue $x$ tending to zero with spectral weight tending to $1-a^2/b>0$. The other eigenvalue tends to $b/a$. Since
$$
 E N_{\rm flip}=2V\int(-\log x)\,d\rho(x),
$$
the expected count is unbounded. Each model still has finite rates. The limit requires arbitrarily fast contacts. At $b=a^2$ the spectral measure is concentrated at $a$ and the expected count is fixed. One could still have many internal transitions that do not alter the display.

For the worked table $D_1=.25,D_2=.28125$, so $u=1/8$ and the minimum is .59412615. The first model has no-switch probability .62131, leaving .12869 probability for a positive even number of changes. At reset fraction $1-10^{-9}$ the corresponding probabilities are .33858 and .41142, with mean count 4.8628. These examples establish ambiguity in survival. No extremum of the survival probability itself is claimed. The horizontal scale in the figure is $-\log_{10}(1-f)$ where $f$ is the reset probability divided by its limiting value.

## Checks and possible experiment

Run **python3 -B insidebit.py**, seed 65026. For the simulations $Q$ is expressed per interval. Let $R$ retain only the entries of $Q$ that change the display, with zero diagonal. Then
$$
 F(z)=\pi^T\exp(Q+(z-1)R)\mathbf 1
$$
is the probability generating function of the count. Each visible jump contributes a factor $z$ in the path expansion. At zero this gives no switch. At $-1$ it gives one minus twice the probability of different endpoint bits. The derivative at one counts the expected switches. The program independently restricts the generator to each display group, retaining the original escape diagonals to calculate survival. The [finite difference](insidebit-step.csv) error for the fast control falls from .00174 to below $10^{-7}$ as the increment falls from .01 to $10^{-6}$.

The program also simulates independent exponential holding times and conditional jumps of the full hidden chain. A first attempt divided by the exit rate of a truly isolated state. Such paths remain fixed and now enter the averages with zero changes. The [path table](insidebit-paths.csv) reports nested samples up to 200,000 trajectories per example, with Monte Carlo standard errors. The fast path check uses reset fraction .999999, giving mean 3.37997 with standard error .00720 against exact 3.38257. The more extreme example plotted above uses the matrix calculation. The parity check holds on every simulated trajectory.

For the [registered test](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/26ab40e957af6efbaa6244287565f1b78dc8277d) let $\beta=g'_{1/4}(1/8)$, $\alpha=g_{1/4}(1/8)-(1+1/8)\beta$. The tangent bound makes $\alpha D_1+\beta D_2-D_{1/4}\le0$ for the whole homogeneous class. Compare the same equilibrium inputs under two controls. First run $Q$ throughout. Then hold it at zero for the first quarter of every interval and run $4Q/3$ for the rest. Both have the same equilibrium distribution and exactly the same whole-tick transition matrix, even on hidden states. The second control has a timing reference and violates homogeneity. Its population score is .11582755.

Use 100,000 independent launches per wait and reject the homogeneous continuous reversible model above .025. Retain all attempts, score invalid responses adversely according to the coefficient sign and bound the total adverse bias by .006. Calibrate delay, switching, probes, preparation, equilibration and bandwidth independently. The one-sided sampling bound is $\exp[-2(100000)(.019)^2/(1+\alpha^2+\beta^2)]<e^{-19.84}$. The missed rejection bound for the gated control is below $e^{-395}$ under these assumptions, plus calibration risks. The [simulations](insidebit-trials.csv) gave $-.02285$ for the connected model and .11615 for the gate. A separate continuously monitoring counter would have to demonstrate sufficient bandwidth and negligible disturbance. Missed fast switches are an established experimental problem.

Thermal jumps can occur at equilibrium without net dissipative current. No fixed heat cost per switch has been assumed or shown. Ordinary quantum population rate equations allow the same comparison. This account of memory dynamics leaves the original creation of the mark unresolved.
