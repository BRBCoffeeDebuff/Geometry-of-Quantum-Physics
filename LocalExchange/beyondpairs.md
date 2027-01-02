# 86Z · What every pair can miss

[Index](README.md) · [Prior work and test design](beyondpairs-protocol.md) · [Program](beyondpairs.py) · [Data](beyondpairs-data.csv) · [Pairs](beyondpairs-pairs.csv) · [Triples](beyondpairs-trials.csv) · [Power](beyondpairs-power.csv) · [Replay](README.md#replay)

Take a stationary wave and turn it by a random rotation between readings. Each time, the setting selects a height on the polarization sphere. The label records which side of that height the wave occupies.

Here is a process in which **every pair of labels at any two prescribed times and any two gains** looks exactly like a fresh draw. Even the entire wave two steps later is independent of the starting wave. Yet there is a detectable pattern in three consecutive labels. This strengthens the [previous failed test](allthepairs.md), where comparing the first and third readings revealed the memory.

![Every pair agrees within sampling error but the three-label product departs from zero and changes sign as the first gain is varied](beyondpairs.png)

Set the first gain to 21.13%, the next two to 50%. Score +1 for the first port and −1 for the other. Multiply the three signs. Independent draws give a positive product half the time. This update gives **50.3007%**. The effect is small but exact. Pairwise independence without joint independence and nonuniform rotations whose products are uniform have [established precedents](beyondpairs-protocol.md). The useful point here is how to make the failure occur in the specified geometric readout.

## The construction

Use normalized uniform area on the unit sphere. At each gap draw a fresh proper rotation $R$ independently of the stored state, from density

$$
w(R)=1+\tfrac12 R_{31}+R_{13}R_{33}
$$

relative to normalized uniform rotation measure. Both extra terms have zero mean. The absolute value of the first perturbation is at most $1/2$ and the product has magnitude at most $(R_{13}^2+R_{33}^2)/2\le1/2$. Thus $0\le w\le2$. The operation preserves the uniform starting law. There is no choice conditioned on the setting or preceding results.

**Derive the transition.** Write the input and output directions as $u,v$. Under the unweighted rotation law, conditional on $Ru=v$, the remaining rotation around $v$ is uniform. Thus $\mathbb E[R\mid u,v]=vu^\mathsf T$. The last column has component $u_z$ along $v$ and uniform transverse direction of length $\sqrt{1-u_z^2}$. Its conditional second moment is
$$
u_z^2vv^\mathsf T+\tfrac12(1-u_z^2)(I-vv^\mathsf T).
$$
Consequently the transition density with respect to area is
$$
K(u,v)=1+\tfrac12 u_x v_z+P_2(u_z)v_x v_z,\qquad P_2(s)=(3s^2-1)/2 .
$$

**Why all pairs pass.** If only heights are recorded at adjacent times, averaging the two azimuths kills both perturbations. At separation two, $\int K(u,v)K(v,w)\,d\sigma(v)=1$. Each nonconstant cross term integrates to zero because the two lists $(v_z,v_x v_z)$ and $(v_x,P_2(v_z))$ are orthogonal term by term across the lists. At every greater separation the full transition remains uniform by composition. This establishes the claim for the entire continuum of cuts, not just a grid.

**What the middle reading preserves.** Let $S_t(u)=2{\bf1}\{u_z\le t\}-1$. It corresponds to gain $(1+t)/2$ in the original binary minimum rule. When $S_0(v)$ weights the middle integration it breaks the cancellation. After averaging the outside azimuths the only surviving term in the triple expectation is

$$
\begin{aligned}
\mathbb E[S_t(u)S_0(v)S_0(w)]
&=\tfrac12\,\mathbb E[S_t P_2(z)]\,\mathbb E[S_0 x^2 z]\,\mathbb E[S_0 z]\\
&=\tfrac12\frac{t^3-t}{2}\left(-\frac18\right)\left(-\frac12\right)
=\frac{t^3-t}{64}.
\end{aligned}
$$

Each factor on the right uses a separate uniform direction. For example $\mathbb E[x^2\mid z]=(1-z^2)/2$. At $t=-1/\sqrt3$ the product mean is $1/(96\sqrt3)=.0060141\ldots$. At three balanced cuts the effect vanishes. Reversing each rotation transposes the kernel and reverses the order of the useful cuts. Omitting either perturbation removes this effect. This update is not reversible, as required by the [reversible result](allthepairs.md).

## Checks and physical scope

* Run **python3 -B beyondpairs.py** in a disposable copy, seed 8626. [Numerical integration](beyondpairs-data.csv) uses Gauss–Legendre quadrature on separate vertical intervals and eight azimuths. It checks the constant two-step kernel and the triple polynomial to $10^{-9}$. Independent stochastic propagation draws uniform unit quaternions, converts to rotations and accepts with probability $w(R)/2$. This acceptance chooses commands before use. Every generated optical trial is retained.
* [45 marginal comparisons](beyondpairs-pairs.csv) through lag five pass a joint 99% Hoeffding check on two million independent starts. [Triple records](beyondpairs-trials.csv) give .005639 for the primary signed mean, −.000327 at three half cuts, and −.00531 with the first gain .70. Reversal, omission and fresh draws are controls. The 20 computed means pass a separate simultaneous 99% check. Multiple settings from the same trajectories are dependent.
* In an analogue, check command independence and rotation density, normalized power, gain thresholds, storage backaction, recovery and timing. Use independent equilibrium starts between triples. The primary rejection is only against independent labels at the specified gains. Include every trigger and assign incomplete triples the adverse product −1. Bound the entire systematic error budget including losses at .0005 on the mean product. This is a demanding proposed calibration. A standard lossless photon experiment with independent preparations has product mean zero. Uncontrolled blanks, dark records and afterpulsing would require an independently verified score range. Stored coherent waves with the prescribed operations reproduce the effect.
* With $n=2,000,000$ independent triples reject the fresh prediction if the mean exceeds $.0005+\sqrt{2\log(100)/n}=.002646$ using the unrounded value. The one-sided error is at most .01. The [power bound](beyondpairs-power.csv) reaches .99 by 1,500,000 independent triples under the stated error budget. A test with an invalid budget is inconclusive.

**Decision.** This is a counterexample to certification from pairs, not an observed deviation from quantum theory. The simple diagnostic is to include an asymmetric first cut and keep the full triples. The construction assumes a particular hidden update. Independence of nature's successive records still needs a physical premise or evidence.
