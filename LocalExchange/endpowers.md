# 77C · What can happen between two perfect exchanges?

[Index](README.md) · [Prior work and test design](endpowers-protocol.md) · [Program](endpowers.py) · [Data](endpowers-data.csv) · [Checks](endpowers-checks.csv) · [Grids](endpowers-grids.csv) · [Turns](endpowers-turns.csv) · [Controls](endpowers-controls.csv) · [Trials](endpowers-trials.csv) · [Replay](README.md#replay)

**Test a weak pulse and a stronger pulse. Can the device go badly wrong in between?** Yes, even if it exchanges the two waves perfectly at both settings. But now also measure how much the device changes at each end, using [pairs of waves](wrappedprobes.md). For one simple fixed interaction, this limits how wrong the transfer can be anywhere in between.

The proposed measurements, if they pass with the stated calibrations, bound the discrepancy by **2.36% of the total action**, for every split and relative phase from total 1.2 to 1.8. This is a bound on a hypothetical device. No device has passed these tests in a laboratory.

![The midpoint error approaches a sharp limit for the fixed contact. Changing the interaction during a pulse or missing one speed permits essentially complete failure.](endpowers.png)

The essential picture is a straight segment of arrows. Their directions give rotation axes and their lengths say how far to rotate, **including** any full turns. Two good exchanges put the endpoint arrows near horizontal, with lengths near odd multiples of a half-turn. Small responses at both ends force the same multiple. The straight segment cannot dip very far inside the sphere of that radius. Switching between different interactions during the pulse destroys this argument.

## Fixed device, measured quantities

Use $N=\|v\|^2$, $Nn=v^\dagger\boldsymbol\sigma v$ as in [77B](wrappedprobes.md). Assume the time independent classical Hamiltonian
$$
 H=(A+NB)\cdot(Nn)/2+f(N)
$$
in units of one interaction duration. Its reduced rotation vector is $L=A+NB$, affine in total. $B$ is in inverse action units. The scalar $f$ supplies only a common phase. This excludes general quartic deformations of the sphere, uncontrolled modes and pulse shaping. The norm is conserved. The angular velocity in physical time at fixed total is $L$ in these units. The speed **with respect to total action** is a different quantity, denoted by $S$.

Let $r=|L|$, $z=L_z$. The reduced spinor matrix is $U=\exp(-iL\cdot\boldsymbol\sigma/2)$. For input action in the first mode and received action in the second, maximize their absolute difference divided by total over all inputs. This gives
$$
 E=\|U^\dagger P_2 U-P_1\|=|U_{11}|,\qquad
 E^2=\cos^2(r/2)+(z/r)^2\sin^2(r/2).
$$
Here $P_i$ are coordinate projectors. The two eigenvalues of their traceless difference after rotation are opposite with magnitude $|U_{11}|$. All ratios at zero are by continuity, giving $E=1$ there.

The [known local generator formula](endpowers-protocol.md) is
$$
 S^2=(r')^2+\left(\frac{\sin(r/2)}{r/2}\right)^2(|B|^2-(r')^2),\qquad r'=\widehat L\cdot B .
$$
Indeed the derivative in the rotating frame integrates copies of $B$ rotated about $L$ for fractions of a unit time. The parallel part is unchanged and the transverse part averages over a circular arc. At $r=0$ take $S=|B|$. In particular $|r'|\le S$ at the nonzero endpoints.

## Two settings suffice under this premise

Write the endpoints $L_0,L_1$, $D=L_1-L_0$, total interval width $\Delta$, $s\in[0,1]$ the fraction across it. Suppose
$$
 E_j\le e\le .2,\qquad \Delta S_j\le d\le 1,\qquad j=0,1.
$$
Put $a=\arcsin e$, $m=\pi-2a-d/2$. A uniform bound is
$$
 \boxed{E(s)\le(1+d/m)(\tan a+d/8).}
$$
No upper bound on either $|A|$ or $|B|$ appears in this mathematical implication.

1. The norm $r(s)=|L_0+sD|$ is convex. Its two endpoint slopes in $s$ have magnitude at most $d$. Thus $r$ is $d$-Lipschitz, including across a possible corner. Each endpoint radius lies within $2a$ of a positive odd multiple of $\pi$. Since $d+4a<2\pi$, both multiples are the same, say $\rho$. The nearer endpoint gives $r(s)\ge m>0$.
2. Set $c=(1-s)r_0+s r_1$. Since $|L_j\cdot D|\le d r_j$, subtracting gives $|D|^2\le d(r_0+r_1)$. The exact squared norm on a line gives
$$
 0\le c-r=\frac{s(1-s)(|D|^2-(r_1-r_0)^2)}{c+r}
 \le \frac d4(1+d/m).
$$
For the last inequality both $r_j$ lie within $d$ of both $c$ and $r$, and $c,r\ge m$.
3. Write $u_j=(r_j-\rho)/2$. The endpoint error is $\sin^2 u_j+(z_j/r_j)^2\cos^2 u_j$ under the square root. Since $|\sin u|\ge|u|\cos a$ on $[-a,a]$, the two-vectors $(u_j,z_j/r_j)$ have length at most $\tan a$. Replacing $r_j$ in the second coordinate by the **same** interior $r$ inflates these lengths by at most $1+d/m$. Their convex combination is $((c-\rho)/2,z/r)$. Replacing $c$ by $r$ costs at most half the preceding chord bound. Finally $E(s)$ is at most the resulting vector length because $|\sin u|\le |u|$ and $|\cos u|\le1$.

## Exact endpoints and a sharp limit

For $e=0$ the best uniform bound at common scaled speed ceiling $d\le1$ is **$\sin(d/8)$**. Both endpoint arrows have length $\rho$ and zero vertical component. Put $x=|D|^2/(2\rho)$. Both endpoint radial slopes have magnitude $x\le d$ in the scaled variable, and
$$
 d^2\ge x^2+4(2\rho x-x^2)/\rho^2\ge x^2+4x/\rho .
$$
The greatest radial dip is $y=\rho(1-\sqrt{1-x/(2\rho)})$ at the midpoint. For $x>0$,
$$
 4y/x=2/(1+\sqrt{1-x/(2\rho)})\le 1+x/(2\rho).
$$
Squaring gives $(4y)^2\le x^2(1+2x/\rho)\le d^2$ since $x\le1$. The zero case is constant. Hence $E\le\sin(d/8)$. Conversely take odd radii tending to infinity and choose the horizontal chord so the first speed inequality is equality. The positive solution tends to $d$ for $d>0$, thus $4y\to d$. The endpoints can generate an arbitrarily large $|B|$. The [approaching family](endpowers-turns.csv) uses the common ceiling, which relaxes the unequal experimental ceilings. No sharpness is claimed for the noisy design.

## Three failures

* **No speed checks.** $L=(\pi+2\pi s)e_x$ passes at both ends and fails completely at the midpoint.
* **Just one small speed.** Let $L=\rho e_x+s\sqrt{8\pi\rho+16\pi^2}\,e_y$. Its end lengths are $\rho$ and $\rho+4\pi$. Both exchanges are exact. The initial scaled speed tends to zero as $\rho$ grows. The midpoint length approaches $\rho+\pi$ up to a vanishing error, so the error tends to one. An exactly zero speed at a perfect endpoint would force $B=0$.
* **Changing controls.** Write $R(P)=\exp(-iP\cdot\boldsymbol\sigma/2)$. Use $U=R(2\pi s e_y)$ and $V=R(2\pi s(e_y+e_z)/\sqrt2)$. Apply the product $R(\pi e_x)UVU^\dagger V^\dagger$. Every factor has an affine generator and can be given its canonical phase. At both ends $U,V$ are scalar, the commutator is the identity, and its derivative vanishes by the product rule. At the midpoint the two half-turn axes meet at 45 degrees. The commutator is a half-turn about the first axis $e_x$ up to sign, cancelling the exchange on the sphere. The error is exactly one. Thus even both perfect transfers and two zero speeds fail for a programmed sequence.

## Proposed comparison and numerical checks

Use equal carrier frequencies, fixed duration and total in calibrated action units. At each end use the [three high readings](threehigh.md) with distortion zero and the [32 independent phase pairs](wrappedprobes.md). The [registered margins](endpowers-protocol.md) give endpoint error bounds .017584 and .017943 rounded up. The speed ceilings are $.06\sqrt2/N$ per action unit. Taking the larger ceiling at both ends yields $d=.042427$ rounded up and the [unrounded bound](endpowers-data.csv) .02356815. Perfect endpoint transfer under the same common speed allowance would give at most .005304.

Require five highs in each of six sets of nine, and 29 qualifying phase comparisons in each set of 32. Missing readings fail. Independent calibration must bound preparation, total matching, threshold, angular sampling law, reference drift, loss and outliers as in the component protocols, jointly over both ends. The fixed affine generator is a **structural assumption**. The readings cannot validate it. With $B(n,p)$ binomial, a simultaneous false certificate costs at most
$$
 6\Pr[B(9,.02)\ge5]+2\Pr[B(32,.53)\ge29]<.000014
$$
plus .001 calibration risk. Under a perfect constant rotation the analogous union of failure tails gives power above .9926 before calibration failure. Failure is inconclusive. A certified bound and a larger reproducible intermediate error would challenge the combination of the model and calibration. Ordinary Hamiltonian optics with this same contact predicts the same measurements. A one-photon transfer probability alone does not provide the required analog threshold and phase observations.

Run **python3 LocalExchange/endpowers.py**, [environment](README.md#replay), seed 77003. The [matrix checks](endpowers-checks.csv) include the origin and a transverse derivative at a full turn. Direct matrix exponentials and a differenced generator agree within $5.4\times10^{-10}$ at the final step for the moderate cases. [Refined interior grids](endpowers-grids.csv) on 4,000 constructed segments test each segment against its own bound. The [failure cases](endpowers-controls.csv) and [50,000 simulated campaigns per scenario](endpowers-trials.csv) are diagnostics. The proof covers the full interval.

This trades a bound on the size of a coupling for a stricter shape of interaction and a coherent phase comparison. Direct analog transfer measurements would be simpler for a single input. The calculation helps check a whole range. It provides no discreteness or reason for a particular total action. The next question is whether coherent composition itself restricts the admissible dependence on total.
