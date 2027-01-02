# 85V · Two ordinary products test a finite sweep

[Index](README.md) · [Prior work and test design](turnmeters-protocol.md) · [Program](turnmeters.py) · [Data](turnmeters-data.csv) · [Adaptive solver](turnmeters-ode.csv) · [Mesh checks](turnmeters-trials.csv) · [Replay](README.md#replay)

**No extra phase meter is needed for the original sweep.** Read the two normalized deposits $q_1,q_2$ and the central remainder $q_0$ at the turn. Multiply the first reading by each of the other two before averaging. The sum tells us how far the first meter is from always taking everything or nothing. Only the first product $q_1q_2$ counts sharing between the two ports.

For the 70/30 device at duration eight, the measured mean in the simulation is .5114 in the first port. Together with the small center product it requires a mean port product of at least .02599 under the model, using the numerical moments as inputs. The simulated product is .23734. At duration sixteen this particular bound gives zero after correcting for the center, even though actual sharing is substantial.

![The measured products, the required sum and the three continuous readings at duration 32.](turnmeters.png)

The benefit over a near-tie argument is that neither equal links nor a specified successful transfer is needed. The price is a conservative bound and a measured first moment. [The original symmetric calculation](../PhaseRouting/FollowUp/deposits.md) gives more specific conclusions near ties.

## From the dynamics to a sensitivity bound

Let $X=|z_1|^2$ be uniform on $[0,1]$ as in [Note 12](../PhaseRouting/README.md). Write $u=\arcsin\sqrt X$, a ray distance from the second coordinate axis, hence 1-Lipschitz on the [85U sphere](twoturns.md). Only the branch frequencies $d_1=X/(X+p)$ and $d_2=(1-X)/(2-X-p)$ depend on the draw. Assume the phase-free state starts at the center and all other controls are independent of the draw. The spectral spread of the Hamiltonian derivative in $u$ is

$$
 L_p(X)=2\sqrt{X(1-X)}
 \left[\frac{p}{(X+p)^2}+\frac{1-p}{(2-X-p)^2}\right].
$$

Indeed the diagonal derivatives have opposite signs with zero between them. In the unit-duration equation multiply by the sweep duration $T$. Duhamel differentiation gives the local generator $iU^\dagger\partial_u U=T\int U(s)^\dagger(\partial_u h)U(s)\,ds$. Its spectral spread is at most $T L_p(X)$ by the extremal expectations. The output ray speed is the standard deviation of this generator, at most half its spread by subtracting the spectral midpoint. This is [standard metrology](turnmeters-protocol.md).

For any fixed effect $0\le P\le I$ let $Q=\langle P\rangle$ in the final state. The angle $\alpha=\arcsin\sqrt Q$ changes no faster than ray distance. For two states the overlap magnitude is bounded by $\sqrt{Q Q'}+\sqrt{(1-Q)(1-Q')}=\cos(\alpha-\alpha')$ by Cauchy–Schwarz on the two square-root effects. This includes exact zeros and ones. Integrating along $u$ shows that $x=2\alpha/\pi$ has sensitivity at most

$$
 K=\frac{T}{\pi}\sup_{0\le X\le1}L_p(X).
$$

The [program](turnmeters.py) bounds the supremum on 2,048 cells $[a,b]$, with an upper square root for $b(1-a)$ and the two denominators evaluated at $a$ and $b$, respectively. It uses rational operations before conversion to float. At $p=.7$ or $.3$ this gives $K<.41165 T$. The expression can deteriorate for tiny gains. It requires $0<p<1$.

## Apply the two-turn geometry to fractions

The two readings of [85U](twoturns.md) are now simply $Q$ and $4Q(1-Q)$ evaluated on each run, averaged afterward. Take $P$ to select port one. Then

$$
 \mathbb E(q_1q_2)\ge
 \frac14 D_K(\mathbb E q_1)-\mathbb E(q_1q_0).
$$

Also take the maximum with zero. One may swap the ports. As an exploratory third choice take $Q=q_1+q_0/2$, with the center weighted by one half in the effect. Then $Q(1-Q)=q_1q_2+q_0(2-q_0)/4$. The [data](turnmeters-data.csv) report the primary bound separately from the best of all three. For finite trials select one ahead of time or use joint error bounds. Every trial stays in the averages, including missed transfers. The identity requires normalized nonnegative fractions summing to one on each trial.

| Duration | First mean | Required sum | Center product | Port product | Primary port floor |
|---:|---:|---:|---:|---:|---:|
| 1 | .01968 | .01787 | .01891 | .00039 | 0 |
| 8 | .51139 | .03772 | .01173 | .23734 | .02599 |
| 16 | .58554 | .01867 | .05624 | .08553 | 0 |
| 32 | .62483 | .00919 | .00742 | .17416 | .00177 |
| 128 | .69513 | .00218 | .00000067 | .03726 | .00218 |

These are numerical evaluations of a proved inequality for population means. The grid itself does not give certified population means. The bound permits many more dynamics than the specified pulse, so the gap to its simulated value is expected.

## Controls and reproduction

At duration 32 with the second link reduced to 60%, the primary port floor is .00742 and the direct mean product .13107. With the second link disconnected the second deposit is identically zero. A positive floor on the sum remains and is covered entirely by the center. Ignoring that correction would claim a split with no physical route. Reflection of the gains and the residual interchanges the outputs. A discontinuous rule $q_1=\mathbf1_{X<\mathbb E q_1},q_2=1-q_1$ copies the first mean and gives both products zero, contradicting every positive sum floor. The jump violates the derived sensitivity bound.

The independent implementation takes midpoint diagonal half steps around an exact rotation between the center and the linked linear combination. Three symmetric substeps with weights $w,1-2w,w$, $w=(2-2^{1/3})^{-1}$, advance the clock as well as the wave. It uses $2(24+6T)$ steps on 600 equal-area midpoints. [Adaptive DOP853 at selected draws](turnmeters-ode.csv) differs by less than $4\times10^{-8}$ in population. [Halving the steps or using 200 share midpoints](turnmeters-trials.csv) changes the tabulated moment vector by less than $1.7\times10^{-7}$ and $6.4\times10^{-6}$ respectively. With $p=.7,n=3200$ in [the archived table](../PhaseRouting/FollowUp/joint.csv.gz), averaging $q_1,q_1q_2,q_1q_0$ separately by duration agrees within $5\times10^{-7}$. Neither solver uses the envelope to drive the evolution. No random trials enter.

## Held-out measurement rule

Use duration eight and the first meter only for the primary inequality. Require independent calibration $K\le3.30$, including duration, residual dependence and detuning slopes. At 100,000 independent launches take the mean of $q_1$ and of $q_1q_0,q_1q_2$. With joint 99% sampling coverage each absolute error is at most its range times $\sqrt{\log(600)/(200000)}$, about .00566 for the first and .00142 for each product. Allow separately verified systematic errors .002 on the mean and .001 per product, accounting for normalization and cross-talk. Count missed events conservatively. If the observed mean lies between .50 and .52 the true mean lies in [.49,.53]. The [closed formula](twoturns.md) gives a required sum above .037 there even using $K=3.30$. If the observed center product is below .013 and port product below .018, their upper sum is below .036. Reject the stated continuous model under those calibrations. A large observed sum by itself does not establish the proposed mechanism.

The dependence on $N$ disappears on normalization. A classical oscillator realization and the corresponding unitary propagation predict the same fractions. A single photon counter produces a different kind of record and cannot be substituted for these meters. This argument neither fixes $N$ nor derives individual clicks.
