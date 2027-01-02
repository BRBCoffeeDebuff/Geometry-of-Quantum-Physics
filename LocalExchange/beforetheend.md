# 90P · What has already entered before a pulse ends?

[Index](README.md) · [Prior work and test design](beforetheend-protocol.md) · [Program](beforetheend.py) · [Data](beforetheend-data.csv) · [Mesh](beforetheend-mesh.csv) · [Tails](beforetheend-tails.csv) · [Conditional steps](beforetheend-restart.csv) · [Curve](beforetheend-curve.csv) · [Control](beforetheend-control.csv) · [Power](beforetheend-power.csv) · [Replay](README.md#replay)

**What has gone into a passive store by the 40% mark must show up in the final account.** A receiver cannot already have taken more than the incident 40% on any run, either. If it eventually reports 0.8, the early contribution is at most 0.4. If it reports 0.1, the early contribution is at most 0.1. Cap every final reading at 0.4 and take the average. This bounds the earlier mean.

Suppose the measured mean uptake follows the short-pulse law $1-e^{-s}$ with $s$ the incident energy in capacity units. At 0.4 it gives 0.32968. At one it gives 0.63212. A full-or-zero final deposit matching that final mean would give only 0.25285 after clipping. **Those three facts cannot hold together** if each run has the specified incident profile and the captured energy never leaves the account. Hidden receiver memory does not help.

![The early mean exceeds the clipped binary prediction, and extremal final distributions for several independently fixed endpoints](beforetheend.png)

## A test with one early stop

Let $Y_s$ be captured energy in units of an independently calibrated capacity $Q$ after a prefix of energy $sQ$. The short pulse has negligible recovery, no entering auxiliary energy, no return of captured energy to the light, and no delayed loading from an uncounted buffer. For every realization
$$
 Y_0=0,\quad Y_s\le1,\qquad 0\le Y_t-Y_s\le t-s\quad(t\ge s).
$$
Assume each prefix is common to runs with different later stops, including the conditional distribution of receiver states. A later choice cannot affect energy already irrevocably taken. For a given endpoint $T$ and any $0<a<T$,
$$
 \boxed{\mathbb E Y_a\le\mathbb E\min(Y_T,a).}
$$
This only requires the corresponding early bound and monotonicity. The full incremental assumption is used below.

Randomly suppress or keep the late part of a pulse after the early part has passed the comparison plane. Absorb discarded light in a separate dump. Check timing, isolation, initial energy and thermal collection independently. The early measurement can be an ensemble mean. The final measurements must resolve individual energies. Never condition on whether a counter fired. If individual early measurements are already available, a reading above the available energy $aQ$ is the simpler direct challenge to this classical model.

### Ordinary quantum calculation for the same proposed gate

Take two separated, normalized temporal modes at one narrow carrier, a single photon with early and late weights 0.4 and 0.6, and $Q=\hbar\omega$. Choose the total absorption probabilities in the two windows to be
$$
 \eta_1=(1-e^{-0.4})/0.4,\qquad \eta_2=(e^{-0.4}-e^{-1})/0.6 .
$$
These are **programmed**, to make the mean comparison demanding. They can represent two calibrated path transmissions followed by collection. Control energy must not enter the measured store. With the late portion removed, unconditional full-energy probability is $0.4\eta_1$. With the whole pulse it is $0.4\eta_1+0.6\eta_2$. Otherwise the reading is zero. At most one quantum is available. There is no selection on surviving the shutter. The ideal margin above the classical inequality is 0.076832 in capacity units.

The classical comparator is a wave carrying those incident energy fractions on **each** launch. The quantum prediction has those fractions in expectation. A random ensemble sending all energy early on 40% of launches and all late otherwise can reproduce this test. It violates the fixed-profile premise. A mean intensity trace alone cannot establish that premise. With constant absorption probability in both windows the quantum margin vanishes. This negative control is important. The test probes temporal energy availability, with no predicted deviation from ordinary quantum mechanics.

### Precision and rejection

Use 4,000 independent attempts per arm and randomize their order. Clip calibrated early readings to $[0,1]$ and whole-pulse readings to $[0,0.4]$. Count missing early readings as zero and missing whole-pulse readings as 0.4 for a conservative test. Independently bound the total possible upward shift of the mean difference by 0.02, including source energy tails, shutter feedthrough, reversible storage, readout error, dark events, incomplete collection and unrecorded triggers. Check preparation purity including extra photons and empty launches, detector recovery and time-dependent response. With $n=4000$, reject the joint classical assumptions if the early sample mean minus the clipped whole-pulse mean exceeds
$$
 0.02+\sqrt{(1+0.4^2)\log(200)/(2n)}=0.0477174\ldots .
$$
Hoeffding's inequality bounds the one-sided risk by 0.005. This is a single proposed variant. The [binomial forecasts](beforetheend-power.csv) give power 0.99987 at nominal settings, 0.94431 with 5% early-arm erasures, 0.99687 with 10% empty launches in both arms and 0.07848 at half coupling. These are separate sensitivities. Power at a 0.02 decrease in early probability alone is 0.87497. A null result at reduced coupling cannot distinguish the proposed laws.

## The entire distribution from all stops

Write $m(s)=\mathbb E Y_s$, $r=m'$ almost everywhere. For a nonincreasing $0\le r\le1$, an endpoint law on $[0,\min(1,T)]$ with mean $m(T)$ is feasible exactly when
$$
 m(a)\le\mathbb E\min(Y_T,a)\quad(0\le a\le T).
$$
Necessity was the opening observation. For sufficiency apply [Lorentz's cross-section theorem](beforetheend-protocol.md) on the rectangle of times and uniformly ranked launches. Prescribe one set of section lengths to be $r(s)$ and the other the decreasing quantile $y(u)$ of the proposed final law. Equal areas give the mean condition and the theorem's inequalities are $\int_0^a r(s)\,ds\le\int_0^1\min(y(u),a)\,du$. Integrate the resulting zero-or-one filling rates along time for each launch. The endpoint cap and monotonicity imply the cap at all earlier times. This uses a fixed endpoint design prepared before the run.

If the rate is not decreasing the theorem uses its decreasing rearrangement. Rates 0.1 then 0.9 on equal halves pass the chronological inequalities for a half-full-probability binary law at $T=1$. Yet that law would require half the trials to take all early energy. The early mean is only 0.05. The top half of trials can collect at most 0.30 of mean energy, below the 0.50 required. The chronological inequalities alone are then insufficient.

### Largest possible spread at one specified endpoint

For $m(s)=1-e^{-s}$, any group of launches of probability $b$ can have total contribution to the mean at most
$$
 L_T(b)=\min\left(b,\int_0^T\min(b,e^{-s})\,ds\right).
$$
This bounds every upper quantile integral. One law attains all the bounds at once **for a fixed $T$** and hence maximizes expectations of convex costs. Indeed $\mathbb E(Y_T-c)_+$ is the maximum over $b$ of the upper quantile integral minus $bc$. Integrating twice the resulting bound in $c$ gives the second moment.

* For $T\le1$ choose $U$ uniform on $(0,1)$ and take energy at unit rate until $-\log U$, then stop. The endpoint $Y_T=\min(T,-\log U)$ attains the bound.
* For $T>1$ choose $\ell\in(0,1)$ solving $\ell e^{-\ell}=e^{-T}$ and $b_*=e^{-\ell}$. For $U\le b_*$ take at rate $\min(1,e^{-s}/b_*)$. The integral by $T$ is $\ell+1-e^{-T}/b_*=1$. The others take at unit rate until $-\log U$. The mean rate remains $e^{-s}$, and the sorted endpoint values integrate to $L_T(b)$.

At $T=1$ the largest variance is $1-2/e-e^{-2}=0.128906$. The binary law with the same mean needs $0.232544$. The smallest variance is zero, by taking $Y_s=m(s)$ deterministically.

### A stronger calibration removes every fluctuation

Suppose the **conditional** mean additional uptake given all past observations is $(1-e^{-d})(1-Y_s)$ over every further interval $d$. The law of total variance gives
$$
 \operatorname{Var}(Y_{s+d})\le e^{-2d}\operatorname{Var}(Y_s)+d^2/4
$$
because each increment lies in $[0,d]$. Divide a fixed interval into $n$ equal parts. The variance is at most $T^2/(4n)$ for every $n$, hence zero. Continuity extends the result from a countable dense set of times to all times. This premise is much stronger than knowing the mean from empty starts.

For the mesh control at $T=1$, write $p=1-e^{-d}$. The maximum conditional variance at step $j$ uses a jump of $d$ or zero with conditional mean $p(1-Y_{jd})$. The cap allows this on this mesh. Thus $V_{j+1}=(1-2p)V_j+z_j(d-z_j)$ with $z_j=p e^{-jd}$. These endpoint increments can be realized by full or zero rates inside the step. They obey the conditional law on that mesh alone. Refining the conditional test shrinks the maximum.

## Replay and decision

Run **python3 -B LocalExchange/beforetheend.py** in the [pinned environment](README.md#replay), seed 90016. Independent linear programs split each energy increment between a chosen group and its complement on 5 to 40 intervals. All discrete bounds agreed within $10^{-8}$. [Mesh discrepancies](beforetheend-mesh.csv) against continuous time are reported separately. Direct quantile integration checks the laws and 20,000 repetitions per scenario check exact binomial power.

**Decision.** Energy already taken puts a measurable limit on future variation, without a hidden-state model. Each fixed endpoint admits a maximally spread law. Whether one receiver can realize the different extremizers when the endpoint is selected later is a distinct question.
