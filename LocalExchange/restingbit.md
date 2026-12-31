# 65V · Three resting readings reveal a hidden preparation cost

[Index](README.md) · [Prior work and test design](restingbit-protocol.md) · [Program](restingbit.py) · [Data](restingbit-data.csv) · [Mesh](restingbit-grid.csv) · [Checks](restingbit-check.csv) · [Trials](restingbit-trials.csv) · [Replay](README.md#replay)

A recorded zero can look exactly right while the hardware behind it is still moving. Can we find out how far from rest it was, without seeing inside?

Watch a resting detector three times, equally spaced. When the middle reading is zero, count how often one neighbor is different, and how often **both** are different. Then write a definite zero in fresh experiments and see how often it changes over the same interval.

In a worked example the change rate rises from 25% at rest to 56.25% after writing. Those two rates alone require at least **.22034** units of hidden free energy in units of $k_BT$. The third reading raises the minimum to **.35688**. An explicit three-state model attains it. This is a cost of preparing a distribution, conditional on the model. It is neither a fixed packet of action nor the energy lost as heat in a single trial.

![The third resting reading sharpens the cost. Independent reversible examples give a lower bound, often well below the actual cost.](restingbit.png)

## What the resting record measures

Take an equilibrium distribution $\pi$ on the internal states of the detector. Let one observation interval have a transition matrix $P$ satisfying $\pi_iP_{ij}=\pi_jP_{ji}$. Include all memory in the state. Assume passive readings of a binary function of that state and the same dynamics after writing. No equilibrium assumption is imposed on the actual written distribution. This removes the preparation restriction of [65U](keptbit.md).

Let $A$ mean the states displaying zero and $q=\pi(A)\in(0,1)$. On $A$ write $p=\pi(\cdot\mid A)$ and let $H_i=P_i(A^c)$, the chance to change over one delay. Given the full middle state of an equilibrium triple, the past and future are independent. By reversibility each neighboring bit differs with probability $H_i$. Thus the one-sided and joint change frequencies conditioned on a central zero are
$$
 \mu=E_p H,\qquad b=E_p H^2,\qquad v=b-\mu^2.
$$
The difference $v$ measures variation in change probabilities across invisible states. A reciprocal check is equality of left and right change frequencies. A negative population value of $v$ refutes the assumptions even before writing.

Let $w$ be the initial distribution after reliably writing zero. The next change probability is $m=E_w H$. If the equilibrium law is Gibbs at temperature $T$ for the same fixed energies, the free energy of $w$ above equilibrium conditional on zero is $k_BT D(w\|p)$, with natural logarithms. This follows by expanding $F=E-TS$ on $A$. Relative to unconstrained equilibrium the dimensionless excess is $D(w\|p)-\log q$. To turn this into an average work bound requires equilibrium starting resources, a single bath, restored controls and accounting for all auxiliary records and correlations. A precharged auxiliary could supply it.

## Sharp result for a reversible step

Use $d(u\|z)=u\log(u/z)+(1-u)\log((1-u)/(1-z))$. First take $m>\mu$, $0<v\le\mu(1-\mu)$. Define
$$
 a=\mu-\frac{v}{1-\mu},\qquad
 r=\frac{\mu-a}{1-a},\qquad s=\frac{m-a}{1-a}.
$$
Then
$$
 \boxed{D(w\|p)\ge d(s\|r)\ge d(m\|\mu).} \tag{1}
$$
If $m<\mu$, replace $H$ by $1-H$, so the two means are complemented and $v$ stays the same. If $m=\mu$ the least possible cost is zero. At zero variance any different $m$ requires support outside the equilibrium law and hence infinite relative entropy. The same applies to deterministic equilibrium changes. At maximum variance $a=0$ and the two bounds coincide.

**Proof.** For $\lambda>0$, majorize $\exp(\lambda x)$ on $[0,1]$ by the quadratic matching its value and derivative at $a$ and value at 1. The interpolation remainder has sign $(x-a)^2(x-1)$ because the third derivative is positive. Thus $E_p e^{\lambda H}$ is at most $(1-r)e^{\lambda a}+re^\lambda$, the value for a variable supported on $a,1$ with the same first two moments. Nonnegativity of relative entropy with respect to the exponentially tilted law gives
$$
 D(w\|p)\ge \lambda m-\log E_p e^{\lambda H}.
$$
Optimization gives the first inequality, with $\lambda(1-a)=\log[s(1-r)/(r(1-s))]$ and a limit for $s=1$. Passing the binary latent variable through a flip with probabilities $a,1$ gives the second by data processing. With only the two means that latter bound is attainable by hazards 0 and 1. This calculation combines [known moment and entropy bounds](restingbit-protocol.md).

**Attainment with dynamics.** Use two hidden states displaying zero with hazards $h_1,h_2$ and conditional masses $p_1,p_2$ as above, reversing the transformation for $m<\mu$. Put all remaining equilibrium probability in one state displaying one. From zero state $i$ jump to one with probability $h_i$ and otherwise stay. From one return to $i$ with probability $q p_i h_i/(1-q)$ and otherwise stay. The row fits whenever $q\mu\le1-q$, necessary by stationary flow. This is reversible. Writing the two zero states with the corresponding tilted weights attains (1). Degenerate states of zero mass can be removed. The bound is sharp for the summaries specified here. Extra observations, such as variation among states displaying one, can add constraints.

### A worked example and a limitation

In order zero, zero, one take
$$
 P=\begin{pmatrix}7/8&0&1/8\\0&0&1\\3/28&1/7&3/4\end{pmatrix},
 \qquad \pi=(3/7,1/14,1/2),\qquad w=(1/2,1/2,0).
$$
Then $\mu=1/4$, $b=5/32$, $m=9/16$. At rest a seventh of central zeros are certain to change. Half of the written zeros are of that type. The hidden cost is $d(1/2\|1/7)=\tfrac12\log(49/24)$. A model using only the visible bit and identical post-write dynamics would require $m=\mu$.

This example works as a **discrete** detailed-balance step. It cannot be $e^{\tau Q}$ for a finite continuous-time rate generator. State two has zero chance of remaining in place, whereas no jump has positive probability at finite rates. In fact this matrix has a negative eigenvalue. The bound remains valid for continuous time. Its sharpness in that narrower class needs a separate argument.

## An all-launch test

For each index use an independent equilibrium triple and an independent written pair. Let $I$ indicate a central zero, $L,R$ the two indicators of a different neighbor and $Y$ a change after writing. Use the [fixed score](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/06e25ae17d8aea448de11aef9e691b66e631f087) with $a=1/8$, $\theta=(8/7)\log 6$, $M=12/7$, $A_*=(5-\theta(1-a))/(1-a)^2$ and
$$
 B=1+\theta((L+R)/2-a)+A_*(LR-a(L+R)+a^2),
 \qquad
 Z=I[\theta(Y-a)-\log M+1-.25-B/M].
$$
The conditional mean of $B$ is the mean quadratic majorant for $e^{\theta(H-a)}$. The tangent inequality $\log x\le\log M+x/M-1$ gives $E Z\le q[D(w\|p)-.25]$. This handles an unknown $q$ without dividing by a noisy bin count. At the design point the inequality is tight and $E Z=.0534416$.

Use two million independent indices and reject hidden cost at most .25 for $\bar Z>.026$. Score unresolved attempts at the most adverse valid value, retain every index and log invalid writes separately. Independently limit the aggregate shift from losses, failed zeros, probe backaction, delays, incomplete equilibration and drift to .01. The score range is below 5.076. The one-sided sampling risks are bounded by $\exp[-2(2\,000\,000)(.016)^2/5.076^2]<e^{-39.74}$ under the null and $e^{-47.21}$ for missing the target under those allowances, plus calibration risk. Successive triples from a single long run need a separate dependence calculation.

**Failure case.** Prepare the bit in the equilibrium zero mixture, then have the first verification read secretly reset its two subgroups to equal weights. The observed data match the costly preparation exactly. The writer alone now supplied zero hidden excess. Varying the verifier and skipping it in independent blocks is essential. A purely thermal explanation already produces the data. The corresponding diagonal quantum channel has the same probabilities.

## Reproduction

Run **python3 -B restingbit.py**, seed 65022. The program enumerates full three-time paths, checks both directions over 161 means, tests [250 random reversible chains](restingbit-check.csv) and compares probabilities and entropies to $10^{-10}$. An independent [linear optimization](restingbit-grid.csv) over unknown hazards at each trial tilt overestimates the lower bound by .00203 on 11 points and by less than $10^{-6}$ on 1,001 points. The latter mesh contains the actual support. Coarse discretization could falsely exclude a cheap model. The [simulated scores](restingbit-trials.csv) were .05283 for the target and .05288 with the disruptive verifier. No real detector was tested.
