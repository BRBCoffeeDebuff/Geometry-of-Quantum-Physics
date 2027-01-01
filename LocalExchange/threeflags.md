# 75S · A slower return needs a faster clock

[Index](README.md) · [Prior work and test design](threeflags-protocol.md) · [Program](threeflags.py) · [Data](threeflags-data.csv) · [Inequality](threeflags-curve.csv) · [Generator](threeflags-generator.csv) · [Mesh](threeflags-fits.csv) · [Controls](threeflags-controls.csv) · [Trials](threeflags-trials.csv) · [Replay](README.md#replay)

Let a wave change arms, then come back. Give it **25% more time to return**. If you can slow the drive down after the outward trip, this is easy. If one steady drive has to do both jobs, even with an unseen clock, there is a price in frequency spread.

| Operation | At time 0 | At time 1 | At time 2.25 | Required spread |
|---|---|---|---|---:|
| Change speed once | Arm 0 | Arm 1 | Arm 0 | At most 1.571 |
| Best steady drive | Arm 0 | Arm 1 | Arm 0 | At least 2.005 |
| Keep the original two-mode speed | Arm 0 | Arm 1 | Arm 0 with probability .85355 | 1.571 |

Use a fresh launch at each interruption. Timing is measured in units of the first interval. Spread is the standard deviation of angular frequency times that interval. For a quantum generator multiply the frequency spread by $\hbar$ to obtain the energy spread. No absolute unit of action is derived.

![Three motions and the power of the new test compared with four observations](threeflags.png)

At 200 errors per million launches the proposed three-time test succeeded about 92% of the time in simulation. It takes 196,608 launches in total. The earlier [four-time test](finiteclock.md) needed eight million launches and failed frequently even at one error per million. Both target a steady device with independently calibrated spread at most 1.8. The new test demands a different timing schedule.

## Why the outward and return times matter

Opposite arms are orthogonal. With one fixed generator, the match of a wave with its past depends only on the elapsed time. A complete trip to the other arm in one time unit therefore forces zero match at lag one. A complete trip back in 1.25 units forces a second zero at lag 1.25. The wave can hide in as many other components as it likes. The same distribution of frequencies must produce both cancellations.

If both legs last one unit, a steady two-mode rotation at frequency $\pi/2$ works. If the second lasts 1.25, the same rotation returns too early. A controlled two-mode rotation $U=\exp(-iY\theta)$ with $Y$ the Pauli matrix uses $\dot\theta=\pi/2$ on the first interval and $\dot\theta=\pi/(2\times1.25)$ on the second. It meets all three targets. Programming the speed change is an extra resource. The comparison does not count the energy of a controller outside the wave.

## Exact minimum for a steady drive

The constant joint generator may include any partner. Allow an arbitrary mixture of preparations and generators with a common law independent of the interruption. Let $\sigma^2$ be the mean variance within each launch, as in [75R](finiteclock.md). The visible arm measurement must be the same at all three times. Use

$$
 r=5/4,\qquad z=\frac{2\pi}{1+r}=\frac{8\pi}9,\qquad
 K=\frac{z^2}{1-\cos z}=4.0203307797\ldots .
$$

**Claim.** The least possible $\sigma$ for the three exact labels is $\sqrt K=2.00507625\ldots$.

**Attainment.** Occupy three frequencies $0,z,-z$ with probabilities $1-q,q/2,q/2$ where $q=1/(1-\cos z)$. The survival amplitude is $1-q+q\cos(zt)$. It vanishes at 1 and $r$, and returns to one at $1+r$. Map the initial vector $v$ and the state $v_1$ at time one to the two arms by one isometry. The final state is exactly $v$. The remaining basis direction can be assigned to the first arm with an orthogonal partner. The variance is $qz^2=K$. The [four by four matrix](threeflags-generator.csv) acts on arm then partner with input $(1,0,0,0)$.

**Lower bound.** Shift each launch's mean frequency to zero and average its spectral probabilities. The resulting random frequency $x$ has $\mathbb E x^2=\sigma^2$. The arm constraints imply $\mathbb E\cos x=\mathbb E\cos(rx)=0$ by the lag argument, also for mixed inputs after purification with an idle reference. Define

$$
 B=\frac{2z/\sin z-K}{1+r},\qquad A=K+B .
$$

It suffices to prove, for every real $x$,

$$
 F(x)=x^2-A(1-\cos x)+B(1-\cos(rx))\ge0.
$$

Taking the expectation then gives $\sigma^2\ge A-B=K$. The coefficients are chosen for contact at the proposed optimal frequencies. Here is a sign proof over the whole line.

1. $F$ is even. At both $0$ and $z$ it and its first derivative vanish since $rz=2\pi-z$. We have $9.49<A<9.50$, $5.47<B<5.48$, $0<A-r^2B<2$ and $r^4B>A$. Thus $F''(0)>0$ and $F''(z)=2-(A-r^2B)\cos z>0$. The decimal brackets follow by using $3.14159265358<\pi<3.14159265360$ and the alternating sine and cosine series at $\pi/9$ through orders 11 and 12 with the first omitted terms.
2. On $0<x<\pi/r$, the ratio $\sin(rx)/\sin x$ decreases strictly from $r$ to zero. Its logarithmic derivative is negative because $u\cot u$ decreases on $(0,\pi)$, as seen by differentiation. Hence $F^{(3)}(x)=A\sin x-r^3B\sin(rx)$ changes sign once from negative to positive. It stays positive up to $\pi$.
3. Therefore $F''$ first decreases and then increases on $(0,\pi)$. It is negative somewhere between 0 and $z$ since $\int_0^z F''=0$ and both endpoint values are positive. Thus $F'$ first rises, then falls, then rises back to zero at $z$ and continues upward to $\pi$. On $(0,z)$ it changes sign just once, from positive to negative. This gives $F\ge0$ through $\pi$.
4. For $\pi\le x\le\sqrt{2A}$ we have $x\le rx<2\pi$ and $\cos x<0$. Consequently $F''(x)\ge2-(A-r^2B)\cos x>0$. For larger $x$ the bound $F(x)\ge x^2-2A$ suffices.

This proves the exact cost, independently of a search grid. Removing any one reading allows a two-mode constant realization if the remaining input is free. Removing just the last reading is enough even with the fixed input.

## Errors and a registered test

Write $p_0,p_1,p_2$ for the true wrong-arm probabilities at the three times. Orthogonal decomposition into the two arms and Cauchy–Schwarz give the bounds $\sqrt{p_0}+\sqrt{p_1}$ and $\sqrt{p_1}+\sqrt{p_2}$ on the absolute spectral means of the two cosines. This works on the ensemble, including after the frequency shifts. Hence with $p=\max_j p_j$,

$$
 \sigma^2\ge K-A\sqrt{p_0}-(A+B)\sqrt{p_1}-B\sqrt{p_2}
 \ge K-2(A+B)\sqrt p.
$$

For $\sigma\le1.8$ at least one time has error probability at least $[(K-3.24)/(2(A+B))]^2=.0006800229\ldots$. This noise allowance is sufficient. We do not claim sharpness for imperfect labels.

The [initial plan](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f6d33230) fixed the time ratio and target before derivation. The [registered design](threeflags-protocol.md) then set a single test. Use 65,536 independent samples per time, with the choice randomly interleaved and concealed from the preparation. Record the arm, launch time, interruption time and loss flag. Count every wrong or missing answer as an error.

* Independently bound the spread of the **entire** fixed device, including any internal clock. A measured second moment around one common reference gives a sufficient bound. Unbounded unseen tails remain a loophole. Validate the time unit, interruption, arm assignment and readout. Allow at most .00003 downward bias in any error fraction in expectation. For example a maximum interruption displacement $\xi$ contributes at most $1.8\xi$ to the probability bias under the null by the usual speed inequality and Cauchy–Schwarz. A missed launch coded as an error cannot lower the rate.
* Reject the stated steady model only if **each of the three groups has at most 20 errors**. Under the null at least one group has expected count at least $\mu=65536\times.00065=42.5984$. Its probability of 20 or fewer is at most $\exp[-\mu+20+20\log(\mu/20)]<.00057$ by the lower-tail Chernoff bound. All three groups must pass, so this already bounds the entire risk. The calibration assumptions have to be established separately.
* For seed 75019, in 20,000 simulations a relaxed null with one group at .00065 and two perfect groups rejected once. At .0002 errors per launch in all groups, 18,402 rejected, consistent with exact binomial power .9213. At .0004, only 44 did. At .002 misses none did. The exact steady solution **above** budget always rejected too. These are prospective apparatus checks. No one has measured the proposed effect here.

## Independent tests and failures

A separate minimization over symmetric frequency grids up to $3\pi$ approached 2.005076845 with 2,048 subdivisions, compared to 2.005076253 analytically. The grid only supplies feasible upper estimates. Equal spacings approached 1.5708 and a ratio of 1.5 approached 1.86861. These two controls were exploratory. The initial numerical attempt to obtain the third basis vector by subtracting the initial state from the final state failed because the final state is exactly the initial one. The code uses the orthogonal complement of the first two vectors instead. Matrix exponentials and spectral phases agree to $10^{-8}$.

**Decision.** Prefer three unequal stops for this calibrated comparison. One additional timing requirement has a calculable price. Quantum mechanics and classical coherent waves give the same arm fractions. The test cannot establish why a detector registers one persistent event, why its scale is universal, or why light should select a shortest path in another time dimension.
