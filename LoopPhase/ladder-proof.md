# 29Y · A sharp partial-exchange bound for an arbitrary energy interval

[Physical picture](ladder.md) · [Screen and predeclared comparisons](ladder-protocol.md) · [Histogram lemma](translate-proof.md)

## 1. Reduction to a finite problem

Use the [29X](translate.md) two-frequency signal with energy gap $\Delta>0$, a common independent apparatus and exact conservation of the total energy distribution under one joint unitary. The signal remains in the two-dimensional space. Let W bound the width of a **single interval** containing both final apparatus energy distributions on the two frequency inputs. The spectra, auxiliary multiplicities, normal initial state and implementation are otherwise free. Define $N=\lfloor W/\Delta\rfloor$, the mean flip probability f on the two frequency inputs, the mean wrong-sign probability e on the two time inputs, and $H=1-2e$. No report is demanded. These are ensemble quantities in the same device.

Subtract the lower endpoint of the interval from the apparatus energies. Coarsen by $k=\lfloor E/\Delta\rfloor$, retaining the upper endpoint in its own bin if needed. A change by one gap shifts this index by exactly one. Even the **initial** apparatus distribution must lie in the interval. On a low signal input the apparatus can only keep or lose energy, excluding initial energies below the lower endpoint. On a high input it can only keep or gain, excluding energies above the upper endpoint. This uses identical initial states and conservation of every total-energy projection. No density of states is assumed.

Write $w_k$ for the initial masses, $u_k$ for mass flipped from the lower input starting at k and $v_k$ for mass flipped from the higher input starting at k. These are sector probabilities, not a prescription to measure the reference before launch. Thus

$$
\sum w_k=1,\quad 0\le u_k,v_k\le w_k,\quad u_0=v_N=0,\qquad
2f=\sum_k(u_k+v_k).
$$

The [joint histogram inequality](translate-proof.md#3-two-frequencies-four-transition-histograms) gives
$$
H\le \mathcal H=
\sum_{k=0}^N\sqrt{(w_k-u_k)(w_k-v_k)}
+\sum_{k=0}^{N-2}\sqrt{v_k u_{k+2}}. \tag{1}
$$

Conversely the resolved ladder $0,\Delta,\ldots,N\Delta$ fits within W. Prepare amplitudes $\sqrt{w_k}$ and use the two disjoint rotations of 29X with probabilities $u_k/w_k,v_k/w_k$ wherever defined. It attains (1) exactly. Degenerate flags record change or stay, with no free-energy conclusion. Coarsening cannot improve the bound by hiding a continuous spectrum, because the coarsened optimum is itself realized using this finite spectrum.

For $N=0$ only $f=0$ is possible and $e_{\min}=0$. For $N=1$ the second sum is empty, $0\le f\le1/2$, and $\mathcal H_{\max}=\sqrt{1-2f}$ by Cauchy–Schwarz on the two outer edges. Equality uses $w_0=w_1=1/2$, $v_0=u_1=f$.

## 2. Answer for all $N\ge2$

Let $m=\lfloor N/2\rfloor$, $\theta_*=\pi/(m+1)$ and $0\le\theta\le\theta_*$. Define
$$
r=\cos\theta,\quad
\beta=
\begin{cases}
(\pi-m\theta)/2& N=2m \ \text{or}\ \theta\le\pi/(m+2),\\
\pi-(m+1)\theta& N=2m+1,\ \theta>\pi/(m+2),
\end{cases}
\qquad
c=\sin\theta\cot\beta,\quad q=\sqrt{1+c^2}.
$$

For odd N take limits at the singular upper endpoint. Then for $0\le f\le1$,
$$
\boxed{1-2e_{\min}(N,f)=\inf_\theta\left[(1-f)q+fr\right].} \tag{2}
$$

At $f=1$ use the limiting r only, so $e_{\min}=(1-\cos\theta_*)/2$. This agrees with [Karasawa and Ozawa Eqs. (26)–(27)](ladder-protocol.md) in the classically complete case. The task here is a mean error on the two signs and partial exchange. At $f=0$ take $\theta=0$. The formula does not assert that a device optimal for these two scores approximates an arbitrary channel equally well.

## 3. Upper bound on H

For each site choose a number $x_k$ with $|x_k|\le c$. The two weights $q+x_k$ and $q-x_k$ are nonnegative with product at least one. Consequently by the geometric mean inequality the stay term at k is at most
$$
\frac{(q+x_k)(w_k-u_k)+(q-x_k)(w_k-v_k)}2.
$$
Similarly majorize the link between k and $k+2$ by
$$
\frac{(r-x_k)v_k+(r+x_{k+2})u_{k+2}}2
$$
whenever the two weights are positive and their product is at least one. The unused terms $u_1$ and $v_{N-1}$ only need nonnegative coefficients $r+x_1$ and $r-x_{N-1}$. Summing cancels all x terms and gives $(1-f)q+fr$.

To see the weights exist, walk along each chain of indices two apart. Assign consecutive angles z spaced by $\theta$, and $x_k=-\sin\theta\cot z$. Each paired coefficient product is one since
$$
r-x_k=\frac{\sin(z+\theta)}{\sin z},
\qquad r+x_{k+2}=\frac{\sin z}{\sin(z+\theta)}.
$$
The condition $|x_k|\le c$ is simply $\beta\le z\le\pi-\beta$. A left unpaired u requires $z\ge\theta$, a right unpaired v requires $z\le\pi-\theta$.

* For $N=2m$, set $z_{2j}=\beta+j\theta$, $0\le j\le m$. For the odd sites use $z_{2j+1}=\beta+\theta/2+j\theta$, $0\le j<m$. The latter has two unpaired ends and meets the constraints because $(m+1)\theta\le\pi$.
* For $N=2m+1$, use the same even sites and reflect them by $z_{N-2j}=\pi-z_{2j}$. The even chain has an unpaired right end. It must finish by $\pi-\max(\beta,\theta)$. The chosen $\beta$ enforces precisely this. The reflected chain handles the left end.

At zero angle take all x zero. This proves the upper bound for every allowed $\theta$. No symmetry restriction has been placed on competing apparatus states.

## 4. Matching construction, including corners

We give equality examples that sweep all f. First work on the even sites $k=2j$, setting all other masses to zero. For $0<\theta<\theta_*$ put
$$
a_j=\sin^2(\beta+j\theta),\qquad
g=1-(q-c)^2=\frac{2c}{q+c}.
$$
Before normalizing, take $(w,u,v)=(a_j,a_j,a_j)$ at the interior sites. At $j=0$ take $(a_0/g,0,a_0)$. For the last site $j=m$ take
$$
(w,u,v)=
\begin{cases}
(a_m/g,a_m,0)&\text{first branch of }\beta,\\
(a_m,a_m,a_m)&\text{second branch}.
\end{cases}
$$
Divide all entries by $\sum w_k$. At the starting endpoint the ratio of the second stay mass to the first is $(q-c)^2$. At a first-branch ending endpoint it is reversed. Thus both stay inequalities are equalities. Interior stay terms vanish. Each link has $u_{2j+2}/v_{2j}=a_{j+1}/a_j=(r-x_{2j})^2$, giving equality. In the second branch the final v has no partner but has zero coefficient since its z is $\pi-\theta$. Any other unpaired term is zero.

An equally good construction reflects the sites and swaps u with v. The code averages these tables to equalize the two conditional flip rates. Averaging feasible solutions on a common supporting line keeps equality by concavity of (1) and the linear upper bound. It suffices to implement the resulting single table.

* As $\theta\downarrow0$, g tends to zero and the flip rate tends to zero. The first branch varies continuously.
* For even N the first branch reaches $\theta_*$ with finite q. At that same support angle put all mass on the odd sites $2j-1$, $1\le j\le m$, proportional to $\sin^2(j\theta_*)$, with $u=v=w$. This gives $f=1$ and $\mathcal H=\cos\theta_*$ by the sine addition formula, including the one-site case. Interpolate the two tables at the common supporting angle to fill the intervening rates.
* For odd N the two endpoint prescriptions at $\theta=\pi/(m+2)$ lie on the same support. Interpolate their tables. On the second branch as $\theta\uparrow\theta_*$ the starting weight vanishes and f tends to one. At one use the same fully flipping odd-site table as above.

Continuity with these interpolations supplies every f, without presuming a unique optimizer. At any such f the attained line value is the infimum in (2), since every line is an upper bound. Supporting slopes $r-q$ decrease as $\theta$ increases, so rates can be bracketed in order. For $N=2m$ and $2m+1$ the first branch is shared up to $\pi/(m+2)$. This proves an exact equal-performance interval. A larger support need not help.

## 5. Two gaps, a score bound and scaling

For $N=2$, $0\le r\le1$ and $c=1-r$. Minimizing $(1-f)\sqrt{1+(1-r)^2}+fr$ gives
$$
\mathcal H_{\max}=
\begin{cases}
f+\sqrt{1-2f}&0\le f\le\sqrt2-1,\\
\sqrt2(1-f)&\sqrt2-1\le f\le1 .
\end{cases}
$$
At $f=.4$ this recovers the 7.64% example in [29X](translate.md) as optimal even when the histograms are not specified. For the .8/.2 score, one supporting angle suffices. The desired tangent requires $q-r=1/2$. Solving gives $r=7/12$ and $q=13/12$, hence
$$
.8(1-e)+.2 f=.4(1+H)+.2 f\le5/6 .
$$
Equality at $f=5/18$ follows from the first branch. This is the score bound used in [the prospective design](ladder-cost.csv). Independently calibrate all support, device and readout assumptions in [29X](translate.md). The size and power comparison is for this one prespecified score, without testing both sample sizes on the same data.

At fixed positive f the earlier width bound gives order at least $N^{-2}$. For an upper bound mix the full swap table with doing nothing and use concavity of (1), giving $e_{\min}\le f(1-\cos\theta_*)/2=O(N^{-2})$. Thus the order is exact for fixed f. This concerns a width at fixed signal energy gap and says nothing about an isolated universal action step.

## 6. Independent verification

Use the [base environment](README.md) in a disposable checkout. The optional cone program is independent of the parity decomposition. Its TSV is separate from the CSV and figure byte checks.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B LoopPhase/ladder.py
python3 -B LoopPhase/ladder_plot.py
python3 -B LoopPhase/verify.py
python3 -m pip install cvxpy==1.7.5 clarabel==0.11.1
OPENBLAS_NUM_THREADS=1 python3 -B LoopPhase/ladder_cone.py
~~~

* [Solver](ladder.py) and [216 checks](ladder-data.csv) compare the constructive root search, an independent scalar minimization, the earlier relaxation and the full matrix evolution. The implementation uses $q-1=c^2/(q+1)$ to avoid loss of precision. A coarse scalar tolerance .03 misses by as much as .000227. At $10^{-12}$ the tests pass $10^{-8}$. The random rates use seed 2912701.
* [Independent cone optimization](ladder_cone.py) uses positive probability columns and two quadratic cone constraints per site for (1), with both inputs constrained to the same initial energy distribution. It reads only N and f before solving. The [216 results](ladder-cone.tsv) include five reduced-precision warnings, four at complete exchange. The maximum discrepancy $3.65\times10^{-8}$ and residual below $2.42\times10^{-8}$ pass the $10^{-6}$ threshold. Numerical agreement is a cross-check. The proof certifies the boundaries.
* [Designs](ladder-designs.csv) give unconditional sector masses, so divide up and down by w on occupied sites to obtain conditional probabilities. [Controls](ladder-control.csv) include the fixed profile and initial phase erasure, [noninteger widths](ladder-width.csv) test the binning on offset spectra and [scaling](ladder-scaling.csv) extends to 4,097 gaps. Trial simulations use 50,000 replications per case and seed 2912702.
