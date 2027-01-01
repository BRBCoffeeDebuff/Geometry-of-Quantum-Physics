# 74M · A moving analyzer can imitate the whole fringe

[Index](README.md) · [Prior work and test design](driftangle-protocol.md) · [Program](driftangle.py) · [Data](driftangle-data.csv) · [Fringe](driftangle-fringe.csv) · [Optimization](driftangle-checks.csv) · [Random checks](driftangle-random.csv) · [Trials](driftangle-trials.csv) · [Replay](README.md#replay)

**A perfect interference curve can be misleading if the analyzer knows about the switch.** Here are two devices. One sends a wave through both arms every time. The other uses one arm every time, but its return optics move with the setting. Both give exactly the same bright and dark fringes. Testing the source and the analyzer **separately** with every possible mean intensity measurement also gives identical answers.

A small change in the analyzer does much less damage. We can express both preparation error and analyzer error as angles. Subtract their sum from the margin left by the ideal geometry. This gives a sharp correction to [the previous inference](zeroreturn.md).

![Projectors following the setting mimic the entire fringe. A uniform error budget can still leave a substantial lower bound on sharing.](driftangle.png)

## What passes the calibration

Call the branch vectors $L,R$. The center can be included as an unused third axis. The phase switch applies opposite half angles $\pm\theta/2$ to the two branches. Draw a fair bit independently of the angle, with the same bit available to preparation and analyzer on a launch.

| Bit | Balanced preparation and analyzed ray | Single-arm preparation | Analyzed ray on single-arm device |
|---|---|---|---|
| 0 | $(L+R)/\sqrt2$ | $L$ | $L\cos(\theta/2)+R\sin(\theta/2)$ |
| 1 | $(L-R)/\sqrt2$ | $R$ | $-L\sin(\theta/2)+R\cos(\theta/2)$ |

Project the tagged signal onto the analyzed ray. All four conditional returns equal $\cos^2(\theta/2)$. Each column of this table is an orthonormal basis at every angle. Each separate average of the corresponding projectors is exactly half the identity on the two arms. The same holds after the phase switch on the prepared states. Thus **even complete separate state and detector tomography at every angle**, using the launch-averaged matrices, cannot distinguish the two. A random angle blocks advance choice of the bit but does not block a reset that sees the angle.

Ordinary optics implements all these projections. The same probabilities describe one excitation and a binary central return. This example neither rules out joint checks nor matches all analog statistics. With a fixed left input the variance of the ideal analog intensity at zero angle is 0 for the first analyzer and .25 for the second. A single binary readout per fresh random bit hides that difference. Directly measuring both analog branch intensities is decisive. The [sampled curves and variance control](driftangle-fringe.csv) preserve these distinctions.

## How much change can we allow?

Use [74L's normalization](zeroreturn.md#which-quantities-the-instrument-reads) and add a coordinate for missing norm, ignored by both effects. Let $\psi$ be the zero-setting unit vector and $\phi=D\psi$ the prescribed opposite-turn vector, with $D=\mathrm{diag}(1,i,-i,1)$ on the extended space. The actual second vector is $\chi$. For each hidden launch assume

* The ray angle $d(\phi,\chi)=\arccos|\langle\phi,\chi\rangle|$ is at most $\alpha$.
* The two effects $E,G$ obey $0\le E,G\le I$. With $u_E(v)=\arcsin\sqrt{\langle v,Ev\rangle}$ require $\sup_{\|v\|=1}|u_E(v)-u_G(v)|\le\beta$.

These angles are in radians. They must hold **within a hidden pair**, including possible preparation and measurement correlations. Use $\delta=\alpha+\beta$. Let $q_i=|\psi_i|^2$ denote the **zero-setting** branch fractions. At $0\le h<1/2$ define
$$
 m=\arcsin((1-2h)/\sqrt2),\qquad c_\delta=\sin^2\!\big(\max(0,m-\delta)\big).
$$
Let $P,Q$ be the two mean returns in preassigned high, low order, $a=1-P$ and $b=Q$. When $c_\delta>0$,
$$
 \boxed{\Pr\{\min(q_1,q_2)>h\}\ \ge\
 \max\left(0,1-\frac{a+b+2\sqrt{(1-c_\delta)ab}}{c_\delta}\right).}
$$
For $\delta\ge m$ the uniform lower bound is zero. An inference about both actual settings requires more if the switch changes the preparation.

**Proof.** On a failure, [74L](zeroreturn.md#the-sharp-bound-from-two-means) gives $d(\psi,\phi)\le\pi/2-m$. A common binary measurement contracts ray angle, since the cosine of the difference of the two response angles is the sum of the square roots of the two products of corresponding probabilities. Splitting the inner product with the two positive effects bounds that sum below by the ray overlap. Therefore
$$
 |u_E(\psi)-u_G(\chi)|\le d(\psi,\phi)+d(\phi,\chi)+\beta\le\pi/2-m+\delta.
$$
Taking cosines gives the 74L failure inequality with $c_\delta$ replacing $c$. The averaging proof is unchanged. In particular, this is a bound on the population of failures with unknown labels, not a substitution of average states into a nonlinear per-launch formula.

**Sharpness.** At failure take fractions $(1/2-h,1/2,h)$. The two ideal rays span a real plane after one constant phase adjustment. Their angle is $\pi/2-m$. Let the actual second ray turn farther from the first by $\alpha$, and rotate its analyzer back by $\beta$. Equivalently the same projector is now applied to rays separated by $\pi/2-m+\delta$. A real rotation through $\beta$ in this plane moves any probe ray by at most $\beta$ for $0\le\beta\le\pi/2$ (the real part of its overlap is at least $\cos\beta$). Thus the analyzer satisfies the stipulated uniform bound. Every boundary pair and mixture constructed in [74L](zeroreturn.md) is available with this effective overlap. Equality-pair controls can still use the center and successes can still use balanced arms. If the budget reaches $m$, spend just $m$ in total to make the effective rays orthogonal even on a failure. This sharpness is for arbitrary allowed errors. A specified mechanical error model could do better.

## What independent calibration can certify

For a **fixed** effect on three modes, inject each axis and both $(e_j+e_k)/\sqrt2$ and $(e_j+i e_k)/\sqrt2$ for each pair of distinct axes with $j<k$. Subtract the mean of the two corresponding axis responses from the last two intensities to obtain the real and negative imaginary parts of $E_{jk}$. Do this for each setting. If each of the 18 measured means has absolute error at most $\eta$, the operator norm of each reconstruction error is at most $\sqrt{51}\,\eta$ by the Frobenius norm. A conservative bound on the effect change is
$$
 d_0=\min\{1,\|\widehat E-\widehat G\|_{\rm op}+2\sqrt{51}\,\eta\}.
$$
For any probe the change of probability is at most $d_0$. For $s,t$ between zero and $\pi/2$, $|\sin^2s-\sin^2t|=\sin(s+t)|\sin(s-t)|\ge\sin^2(s-t)$. Hence $\beta\le\arcsin\sqrt{d_0}$. For two rank-one projectors, the ray triangle inequality instead gives $\beta\le\arcsin d_0$ because the norm of the projector difference is the sine of their angle.

A .03 radian measurement budget alone thus allows about .00090 in norm for generic effects by this sufficient test, or .030 for the projector test. For independent bounded calibration shots, use at least $\log(36/\gamma)/(2\eta_{\rm stat}^2)$ per mean for joint statistical error probability $\gamma$, adding systematic errors separately to $\eta$. Include independent phase and loss measurements to bound $\alpha$ on the actual inputs. A fixed device or conditional control of each programmable configuration is essential. A pooled test on the table above gives $d_0=0$ in the infinite-sample limit even though the analyzers can move through a right angle. A common unrecorded bit defeats this calibration. Errors in the probes themselves must also be budgeted.

## Independent checks and prospective test

The 256-point duration-8 design of [74L](zeroreturn-data.csv) has nominal $P=1,Q=.0058900840$. At $h=.20$ and independently guaranteed $\delta=.03$, the floor is .96261. Collect $2^{20}$ independent bounded readings per setting, retain every launch, and add $.001+\sqrt{\log(4000)/(2n)}$ to each observed deficit $1-\overline B,\overline A$, capping at one. Reject a sharing fraction at most .75 only if the resulting floor exceeds .75. The two Hoeffding tails sum to .0005 conditional on the calibration. Add any calibration failure probability. No second angle or threshold enters this decision.

The floor with twice the allowance against the ideal means is .78858. Of 20,000 [simulated experiments](driftangle-trials.csv) per case, all nominal and none of the boundary-null trials rejected with adverse and favorable bias respectively. The smaller 32,768-per-setting design had zero nominal rejections. When we **falsely** asserted the same small error budget for the single-arm control, all 20,000 at the largest sample gave false positives. More shots do not correct a bad assumption.

Run `python3 -B LocalExchange/driftangle.py` in a disposable copy, seed 74013. [Scalar minimizations](driftangle-checks.csv) rotate physical projectors to minimize $t(1-B)+(1-t)A$ without input from the bound. The predicted minimum $(1-\sqrt{1-4t(1-t)c_\delta})/2$ follows by minimizing that linear function over the ellipse boundary, or diagonalizing the weighted difference of the two effective ray projectors. The discrepancy was below $10^{-8}$. [Random checks](driftangle-random.csv) include 30,000 complex inputs with loss, nonprojective analyzers and mixture sizes 1, 3 and 50.

**Decision.** Keep the angular allowance when the apparatus justifies it. Reject the idea that all independent mean calibrations suffice for correlated devices. The example leaves a more basic question. If two decompositions of the same local quantum state could be chosen from far away, could a local record really reveal their different individual branch shares?
