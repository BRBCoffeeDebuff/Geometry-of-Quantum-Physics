# 29W · Sharp interval costs under actual blank inspections

[Read the physical account](survival.md) · [Prior work and prospective comparison](survival-protocol.md) · [Computation](survival.py)

## 1. What changes when a read is repeated?

Let $0=s_0<\cdots<s_m=S$ be inspection times in dimensionless exposure. At each check require the **unconditional** wave from launch to have the [29U](speed-proof.md) cyclic Schur channel $K_i$ with Fourier probabilities $p_{il}$ on a uniform input. Require that a fraction $R_i$ of uniformly sampled named launches have a correct label by that time, that mistakes never occur, and that any visible label remains readable thereafter. Set $R_0=0$. Write $d_i=1-R_i$ for the unresolved fraction. Take $d_i>0$ for clarity, as in the finite exponential examples. A certain last report can be handled at the last endpoint.

Supply a fixed initially blank auxiliary system, independent of the input. Purify if necessary. Between checks charge the integrated half spectral width of the joint generator, in radians. At a check perform the fixed orthogonal measurement with one blank subspace and distinct report spaces, preserving coherences inside the blank subspace. Unresolved branches are left there, with no uncharged conditioning operation. The meter may be stopped on a report provided its label and wave output are retained. We price coherent controls, including any conditional gates, on the unresolved run. Separate costs of the projection, storage hardware, physical clock and resetting for another launch are excluded. This is a lower limit on such a controlled implementation, not a thermodynamic price.

**First bound, without a wave constraint.** Even with incorrect labels, if the angle in interval i is at most $a_i$, the probability of a first report in that interval conditional on no earlier report is at most $\sin^2(\min(a_i,\pi/2))$. This follows by projecting the unit vector of the surviving joint branch onto blank and nonblank and using the [two-block speed bound](speed-proof.md). No statistical independence across intervals is needed. Consequently
$$
\Pr(\text{any report by } S)\le
1-\prod_{i=1}^m\cos^2(\min(a_i,\pi/2)).
$$
With a common peak cap g set $a_i=g(s_i-s_{i-1})$. On a uniform mesh this bound is $g^2S^2/m+O(m^{-2})$ for fixed g and S. For any **one** device with integrable speed, $\sum a_i^2\le(\max a_i)\sum a_i\to0$ on refining partitions by absolute continuity. Even an integrable initial spike cannot prevent this repeated-check Zeno limit. This reasoning fails for a sequence of devices which concentrates a finite turn in a shrinking final interval.

## 2. Cost including residual interference

Define the nonnegative vector
$$
x_{il}=\sqrt{p_{il}-R_i/n},\qquad \|x_i\|^2=d_i.
$$
We claim feasibility exactly when $R_i$ is nondecreasing and $R_i\le n\min_l p_{il}$ at every check. Under those conditions the least possible total rotation and least peak are attained by the same schedule. They are

$$
\boxed{\alpha_i=\arccos\frac{x_{i-1}\cdot x_i}{d_{i-1}},\quad
 A_*=\sum_i\alpha_i,\quad g_*=\max_i\frac{\alpha_i}{s_i-s_{i-1}}.}
$$

The denominator is the **previous** survival probability. Normalizing both vectors separately would discard the cost of a fresh report.

**Necessity.** Named inputs emerge as the same pure wave at each inspection. Thus every nonzero branch on named input j has that same wave factor. A prior perfect report eliminates all other input columns in its history. At a later check, all reported histories together contribute only the diagonal Schur entries $R_{ij}$, where this individual success probability may depend on j. Distinct histories are summed as alternatives after actual inspections. The remaining blank Gram matrix is $K_i-\operatorname{diag}(R_{ij})$. Its Fourier diagonal divided by n is $p_{il}-R_i/n$ since $R_i$ is the uniform average of the $R_{ij}$. This proves the ceiling even without symmetric individual reports.

Launch the uniform superposition as a separate probe. The prior all-blank branch has total squared norm $d_{i-1}$ and squared Fourier components $x_{i-1,l}^2$. Evolve it through interval i, before the next inspection. It has blank components of squared norms $x_{il}^2$ and a new orthogonal report block of squared norm $R_i-R_{i-1}$. Both statements follow by projecting the global wave onto the Fourier modes and using the remaining Gram matrix. The absolute overlap of this normalized joint state with the previous one is at most $x_{i-1}\cdot x_i/d_{i-1}$ by Cauchy–Schwarz within the fixed blank blocks. Any unitary path therefore needs at least $\alpha_i$. This argument permits arbitrary auxiliary dimension and uses no cyclic symmetry of the controller.

**Sufficiency.** Take n orthonormal blank vectors $f_l$ and orthogonal fresh vectors $e_{ij}$ for every check i and label j. Group the latter by j for the fixed pointer. Use the unnormalized blank vectors
$$
w_{ij}=\sum_l e^{2\pi i jl/n} x_{il} f_l.
$$
Their Gram matrix is $K_i-R_i I$ (the example is real and symmetric). Initially every vector is $f_0$. In each named wave sector j rotate
$$
\frac{w_{i-1,j}}{\sqrt{d_{i-1}}}
\quad\longrightarrow\quad
\frac{w_{ij}+\sqrt{R_i-R_{i-1}}\,e_{ij}}{\sqrt{d_{i-1}}}
$$
in their two-dimensional plane at constant speed, with identity on the orthogonal complement. Their overlap is the same real cosine in every sector. Use the direct sum over j. The extreme generator eigenvalues are $\pm\alpha_i/(s_i-s_{i-1})$ when the angle is positive. Zero angle needs no rotation. Older reports are orthogonal to the new plane and remain unchanged. Adding reported branches restores exactly $K_i$. No measurement feedback is required. The construction works even if all planned reads are deferred, because the distinct records remain in separate subspaces. It uses at most $n(1+m)$ auxiliary dimensions, with no minimal dimension claim. A literal orthogonal time stamp per positive increment and per label requires that many distinct report directions for those labels. A pointer externally monitored at each step need not store all times internally.

The wave and label requirements are imposed at the **specified times only**. Interpolated waves need not obey the exponential law within a step. This distinction makes the lower bound applicable to any device obeying the stronger continuous law, while equality has only been shown in the sampled problem.

## 3. What diverges, and what can stay finite?

The chord identity
$$
4\sin^2(\alpha_i/2)=
\frac{R_i-R_{i-1}+\|x_i-x_{i-1}\|^2}{d_{i-1}}
$$
separates the fresh report probability and the continuing wave. The first term alone implies $\alpha_i\ge\arcsin\sqrt{(R_i-R_{i-1})/d_{i-1}}$ by grouping the blank modes.

Take $R_i=R(s_i)$, where R is continuously differentiable, nondecreasing, $R(S)<1$, and x is absolutely continuous with integrable speed. These hypotheses hold on a finite interval for the [29T optimum](when-proof.md) $R(s)=n p_{\lfloor n/2\rfloor}(s)$ and its constant fractions. Each squared root argument is nonnegative and analytic, hence identically zero or with isolated finite-order zeros on the compact interval. Even a simple endpoint zero has integrable square-root derivative. On the equal mesh $\Delta=S/m$ the sharp cost has the limit
$$
\boxed{\sqrt\Delta\, A_*\longrightarrow
 \int_0^S\sqrt{\frac{R'(s)}{1-R(s)}}\,ds.}
$$

Indeed the scaled sum of $\sqrt{(R_i-R_{i-1})/d_{i-1}}$ converges by continuity and the mean value theorem. Adding the vector increments inside the chord changes that scaled sum by at most $\sqrt\Delta\int\|x'\|/\sqrt{d_m}$, which vanishes. Chord and angle have ratio tending uniformly to one as all increments vanish. The limit is positive for a nonconstant such R. The divergence concerns following the entire dated distribution as resolution increases. A smooth reparameterization with a nonconstant continuously differentiable report law still gives a positive coefficient. It cannot repair this cost by removing the initial singularity of the unread wave.

For n = 2 or 3 at the ideal rate, x has only its matched component and $d(s)=e^{-\gamma s}$ with $\gamma=1$ or $3/4$. Hence $\alpha_i=\arccos e^{-\gamma\Delta/2}$ for equal intervals. The detection bound in §1 is attained and $A_*\sim\sqrt{\gamma S m}$. The n = 8 coefficient on $[0,4]$ is 0.594145. At 4,096 steps the scaled cost is still 0.606360. The wave term is finite in total but matters at practical resolutions.

If R vanishes up to the last check and jumps only then, previous intervals approach the finite unread length. The last angle tends to $\arccos\sum_l\sqrt{p_l(S)(p_l(S)-R_m/n)}$ for fixed positive final success. Its peak divided by the interval duration therefore diverges as the interval shrinks. For a completely unread wave the total is finite but the initial peak also diverges under the original exposure law. These are separate effects.

## 4. Actual readings and replication

The [two-level control](survival-reuse.csv) reuses the same flag with prescribed angle $\arccos e^{-s/2}$ from blank. A blank read projects back to blank. The all-blank probability is the product of squared cosines of the **angle differences**. Uninspected rotation instead adds amplitudes coherently. Looking repeatedly changes both the any-answer and final-answer probabilities. The listed peak is the least interval peak for those sampled angles, with piecewise constant velocities. It does not bound the continuous exponential launch.

At n = 2, S = 1 and m = 16 with $g=2$, §1 gives $1-\cos^{32}(1/8)=.2217082$. The target is $1-e^{-1}=.6321206$. At the two worst rates .2267082 and .6271206, [the binomial calculation](survival-cost.csv) charges .005 **per launch across all checks**, including timing and calibration. In particular a per-check false report probability of .005 would be much too large. The simulation propagates a two-state rotation matrix, samples unresolved groups at each check and then adds adverse reporting bias. The 50,000 replications per model are a numerical check on binomial probabilities. No physical trials were run.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B LoopPhase/survival.py
python3 -B LoopPhase/survival_plot.py
python3 -B LoopPhase/verify.py
~~~

[Versions](README.md) · [Source](survival.py) · [Mesh data](survival-data.csv) · [Joint dynamics](survival-check.csv) · [Figure](survival_plot.py)

The mesh computation conditions on total step count. The limiting coefficient uses an independent folded Bessel calculation and adaptive quadrature, relative and absolute tolerance $10^{-12}$. For four inspections the full check evolves every arrival sector by matrix exponentials constructed from the old and new vectors. It reconstructs the unconditional channel, blank Gram and every dated success amplitude. It computes spectral width by diagonalization. The largest channel discrepancy is below $3\times10^{-15}$. Twenty-four random changes of surviving memory basis per interval did not shorten the required angle. These finite checks do not establish the optimum. Seeds 2912501 and 2912502 control the random rotations and replicated trials. Fresh coherent storage, projections and an external clock are still supplied. No argument here selects a single observed branch or fixes a universal action scale.
