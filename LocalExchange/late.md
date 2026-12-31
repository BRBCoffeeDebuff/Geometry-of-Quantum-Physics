# 62D · Several turns can reach the exact optical limit

[Index](README.md) · [Prior work and test design](late-protocol.md) · [Program](late.py) · [Data](late-data.csv) · [Controls](late-tests.csv) · [Time samples](late-time.csv) · [Refinement](late-steps.csv) · [Replay](README.md#replay)

A first attempt with two unequal starting energies came close to the lowest possible cross talk. Was the small miss inevitable? **No. Even with the two energies held fixed, a constant contact can reach the exact optical limit.** It may have to run through many cycles, and the moment to read it is part of the design.

Think of two ways to enter a junction and a third path that takes the pulse to a receiver. Specify how much of each incoming wave should go to the receiver. Some amplitude must also go from one entrance to the other. In the example below the two transfer probabilities are 18.75% and 37.5%. The least possible probability of crossing between entrances is about 2.5472%. The short experiment in [62B](detuned.md) gave 2.6776%. The new contact reaches the smaller value without adding a connection between the entrances.

![The two rates reach their chosen values after several oscillations. The excess above the optical bound drops to zero at the same time.](late.png)

The right plot subtracts the optical limit for the **actual** pair of probabilities at each time. Other zeros alone would not solve the specified problem. The device keeps evolving after the chosen reading.

## Statement

Measure energy in units of the bare splitting $\delta>0$ and time in $\hbar/\delta$. For every $a,b>0$ with $a+b<1$ there exist finite $g,h>0$ and $t>0$ such that
$$
H=\begin{pmatrix}0&0&g\\0&1&h\\g&h&0\end{pmatrix},\quad U=e^{-itH},
\qquad
|U_{31}|^2=a,\quad |U_{32}|^2=b,\quad
|U_{12}|^2=\frac{ab}{(1+c)^2},\qquad c=\sqrt{1-a-b}.
$$
The last probability is the [known reciprocal minimum](failed-protocol.md). The statement is about its exact attainment by this restricted Hamiltonian. We impose no bound on duration or coupling. All quantities here are dimensionless. Multiplying the couplings by $\delta$ restores energy units.

### A family of commuting targets

Set $u=\sqrt a/(1+c)$, $v=\sqrt b/(1+c)$, $r=u^2+v^2=(1-c)/(1+c)<1$, $L=v^2/(1-r)$ and $w=(u,v,-1)^T$. Form the reflection
$$
S=I-2ww^T/(1+r).
$$
It has the desired squared entries because $2/(1+r)=1+c$. For a real parameter $s>0$ write $z_1=L+is$, $z_2=1+L+is$. Set
$$
g=u|z_1|,\quad h=v|z_2|,\qquad
D=\operatorname{diag}(\bar z_1/|z_1|,\bar z_2/|z_2|,1),\qquad V=DSD .
$$
Left and right phases preserve the probabilities. No additional phase gate is applied to the physical contact.

**Claim.** $H$ commutes with $V$. Put $D^\dagger H D=P+iQ$ with $P$ real symmetric and $Q$ real skew. Direct multiplication gives $Pw=-Lw$ using $L(1-r)=v^2$. Thus $P$ commutes with $S$. Also $Q=s(w e_3^T-e_3 w^T)$ exchanges the line along $w$ with its orthogonal complement, meaning its two diagonal blocks in that decomposition vanish. Thus $QS=-SQ$. Consequently $(P+iQ)S=S(P-iQ)$, which yields the claim after undoing the phases.

### Why there is an exact time

Write $\lambda_1<\lambda_2<\lambda_3$ for the eigenvalues of $H$. They are simple since this is an irreducible three-site path with nonzero couplings. In path order the first component and the eigenvalue determine every component by recurrence. The real eigenvectors thus diagonalize $V$ as well. On any compact interval of positive $s$ choose continuous arguments $-\theta_j$ of the eigenvalues of $V$ relative to the first, $j=2,3$. Such lifts exist because the interval has no closed cycle.

Put $d_j=\lambda_j-\lambda_1$ and $R=d_3/d_2$. The ratio is analytic and **nonconstant on every open interval**. At large $s$, $H/s$ approaches a zero-diagonal path with eigenvalues $-\sqrt r,0,\sqrt r$, so $R$ tends to two. If constant, the middle eigenvalue would have to be the mean $1/3$ everywhere. Yet
$$
\det(H-I/3)=2/27+(h^2-2g^2)/3 .
$$
The coefficient of $s^2$ vanishes only for $v^2=2u^2$. Then the remaining expression is strictly positive since $h^2-2g^2=v^2(1+2L)$. Thus this determinant cannot vanish identically.

Choose any two positive parameter values with distinct ratios. On the interval between them set
$$
t_n(s)=\frac{\theta_2(s)+2\pi n}{d_2(s)},\qquad
F_n(s)=\frac{d_3(s)t_n(s)-\theta_3(s)}{2\pi}.
$$
For sufficiently large positive integer $n$, time is positive throughout. The endpoint difference of $F_n$ is $n$ times the difference of the ratios plus a bounded term independent of $n$. Eventually it exceeds one in absolute value. Continuity gives an interior point where $F_n$ is an integer. Both relative phases then agree exactly and $e^{-it_n H}$ equals $V$ up to a scalar phase. This is an existence proof by changing the couplings. It does not say that a single given contact ever reaches the target.

## Examples and tests

For $a=3/16,b=3/8$, one solution has $s\simeq0.08582913$, $g\simeq0.04977710$, $h\simeq0.43262481$ and $t\simeq21.21881461$. For the code's phase convention, $n=1$ and $F_n-5$ has values about $-0.03918$ and $0.07838$ at 0.0798 and 0.0997. These numbers are numerical brackets. The proof of existence above is independent of their precision.

[Six designs](late-data.csv) give brackets and both integer counts. The reported designs are the first brackets found in the declared search order, with no claim of shortest time. [Code](late.py) uses the eigenphases to find a candidate, then compares a direct exponential with the entire target up to one global phase. The largest entry probability error is below $10^{-13}$, against a $10^{-9}$ tolerance. [Adaptive time integration](late-steps.csv) gives final matrix errors below $6\times10^{-11}$ at the finest tolerance. Run [62B](detuned.py) first for the short control.

[Timing controls](late-tests.csv) show a cost to the long path. For $a=0.35,b=0.649$ the design uses 63 and 126 turns in the chosen branches. Reading 0.1% late gives about 0.301 and 0.549. Its crossing angle $t\sqrt{g^2+h^2}$ is about 394 radians. In the primary case the angle is 9.24 radians. A minimum of cross talk can coexist with a long rotation. The [time samples](late-time.csv) are a deterministic curve.

In the primary design, use a launch from the first input and read the center only. At half the designed time the probability is 0.152995 instead of 0.187500. For 14,000 independent launches at one of these two named settings, use their midpoint 0.1702473 and allow 0.003 in total bias. A wrong directional decision has probability at most $\exp[-28000(0.01725-0.003)^2]<0.005$. Leave equality open. Calibrate energy splitting, couplings, timing jitter and loss on separate runs. This comparison tests the selected time. Resolving all three probabilities can check proximity to the limit within a specified tolerance. No finite sample proves equality. Conventional coherent evolution gives the same curves in wave intensity.

**Scope.** Repeating identical triples gives a common time if the accepted rows all have the same energy. A triple with its center at the other energy follows by energy reversal and exchange of the leaves, using swapped targets. At $a=b$ this gives a simultaneous solution too. At unequal $a,b$ the two constructed times generally differ, as the first two rows of the table illustrate. This proof does not synchronize them. The device still needs a prescribed observation time and reads a calibrated energy scale. The next question is whether a finite restriction on coupling strength changes the conclusion.
