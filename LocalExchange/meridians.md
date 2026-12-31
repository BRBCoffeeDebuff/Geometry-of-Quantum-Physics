# 68M · What a dark direction forces

[Index](README.md) · [Prior work and test design](meridians-protocol.md) · [Program](meridians.py) · [Data](meridians-data.csv) · [Transport](meridians-grid.csv) · [Winding](meridians-winding.csv) · [Trials](meridians-trials.csv) · [Replay](README.md#replay)

**A shortest path finally fixes a whole family of preparations.** Put two opposite inputs at the poles of the sphere of wave shapes. Suppose one direction accepted at the first pole has no overlap at all with what is accepted at the other. Carry it along a meridian. If the apparatus never enlarges angular changes, the carried direction has exactly enough room to turn through a right angle. It has to go straight.

Requiring this on *all* meridians gives the entire two-component wave in a fixed pair of output directions, possibly with phase reversed. This is a relation among preparations in state space. It does not describe a ray of light finding a short route through time, nor does it say that one photon is duplicated.

![Passive filtering enlarges angles near the first pole and the normalized transmission can exceed the geometric limit](meridians.png)

## What could be measured

An input is a normalized pair up to common phase. A device specifies an $r$-dimensional accepted subspace $E_x$ for each input shape $x$. Illuminate $E_x$ equally and incoherently, then measure the fraction passing the filter for $E_y$. With orthogonal projectors $P_x,P_y$ the result is
$$
 R(x,y)=\mathrm{tr}(P_xP_y)/r .
$$
The conventional calculation takes one line, either the Born expectation of $P_y$ on $P_x/r$ or the average squared projection of orthonormal classical inputs. In the proposed geometry the filters for different inputs cannot be chosen independently. Write $c=|\langle x,y\rangle|^2$. Under the angle condition below, if $h$ independent directions become completely dark at the opposite pole, then
$$
 c\ \le R(x,y)\ \le 1-(h/r)(1-c),\qquad h\ge|m|,
$$
where $m$ is the signed winding of the determinant of the latitude returns. A holomorphic dependence of the accepted subspaces on the input ray makes the upper bound an equality and gives $h=m$ with our sign convention. A winding measurement can be replaced by measuring dark directions if the angle hypothesis is justified.

**Example.** At rank four and winding two, a 70/30 input tested against the second pole has $c=.30$ and $R\le.65$. Two ordinary copies and two fixed directions attain .65. Allowing one of the fixed directions to move without winding gives .57946 in our example. A simple attenuator can give .81579 among surviving signals. Passivity does not imply nonexpansion of angles.

## Assumptions and classification

Use the full complex projective line with ray angle $d(x,y)=\arccos|\langle x,y\rangle|$. In coordinates
$$
 x=(\cos\theta,e^{-i\phi}\sin\theta),\quad 0\le\theta\le\pi/2
$$
the metric is $d\theta^2+\sin^2\theta\cos^2\theta\,d\phi^2$. Let $x\mapsto P_x$ be smooth, complex orthogonal, of constant rank in a fixed finite-dimensional Hermitian space. Require
$$
 \|dP_x(v)\|_{\rm op}\le |v|
$$
for every tangent vector in this metric. The norm is the largest instantaneous angular speed of the subspace. In particular a parallel unit vector $a$ satisfying $P\dot a=0$ has $\dot a=\dot P a$ and speed bounded by that of the input. Such vectors exist by the skew-Hermitian transport equation $\dot a=[\dot P,P]a$ since $P\dot P P=0$. The assumption can be checked for a designed family of filters. Individual samples do not establish it on the whole sphere.

**Forced part.** Denote the pole spaces by $A,B$ and set $V=A\cap B^\perp$, $W=B\cap A^\perp$. Their dimensions are equal to $h$ by rank equality of the projection $A\to B$ and its adjoint. For any unit $v\in V$ transport along a meridian from $A$ to $B$. The endpoint $w$ is orthogonal to $v$. On the real unit sphere of the ambient complex space the endpoints are distance $\pi/2$. The path has speed at most one for exactly $\pi/2$ units of parameter. Equality in the spherical distance bound forces the unique unit-speed short great-circle arc
$$
 a(\theta)=\cos\theta\,v+\sin\theta\,w .
$$
The derivative at zero is perpendicular to $A$ in the complex sense by parallel transport, so $w\in W$. Complex linearity and preservation of inner products make this endpoint map $L_\phi:V\to W$ unitary. For each intermediate subspace the derivatives of all these arcs lie in its orthogonal complement. The transported vectors and derivatives together span $V\oplus W$. Thus the remaining output directions are in the same fixed orthogonal complement for every meridian.

**Compatibility around the pole.** Differentiability at the north pole makes $L_\phi=dP(\partial_\theta)|_V$ real-linear in the unit tangent $(\cos\phi,\sin\phi)$ there. Therefore
$$
 L_\phi=L_0(\cos\phi\,I+\sin\phi\,J),\qquad J=L_0^\dagger L_{\pi/2}.
$$
Since $J$ is unitary and the sum is unitary at $\phi=\pi/4$, $J+J^\dagger=0$ and $J^2=-I$. In a fixed orthonormal eigenbasis of $J$, each arc is exactly
$$
 \cos\theta\,v_j+e^{\pm i\phi}\sin\theta\,L_0 v_j .
$$
Each uses its own mutually orthogonal two-plane. The two signs give opposite orientations of the same shape sphere. This use of a quarter turn follows from saturation along all meridians and smoothness at one pole. Sharing a quarter turn does not imply clock synchronization.

**Remainder and index.** The residual family still obeys the same speed bound by orthogonal decomposition. It has no dark direction between the original poles by construction. Nor can there be one from the north residual to any closer input, because a parallel vector could not turn through $\pi/2$ in less distance. Projection of every residual space onto the north residual is therefore invertible. Its inverse applied to a fixed basis supplies a global frame. The determinant degree of this part vanishes, by integrating the exterior derivative of the global trace connection. In fact no other antipodal pair can have a residual dark direction. Repeating the meridian argument there would give a copy dark also between the original poles. This proves that $h$ is independent of the poles. Each ordinary line contributes one turn as in [68I](twocaps.md), each conjugate minus one. Thus $|m|\le h$. The determinant degree alone can miss pairs of opposite signs.

For any two inputs each forced line contributes exactly $c$ to the projection trace. Each remaining direction contributes at most one. Parallel transport over distance $d$ gives overlap at least $\cos d$ with the original unit vector in absolute value, hence squared projection at least $c$. This proves the stated bounds.

**A single complex orientation.** In the local complex coordinate $\zeta=e^{-i\phi}\tan\theta$, holomorphic means that subspaces in a graph chart vary analytically with $\zeta$ alone. A conjugate line would have a nonzero derivative in $\bar\zeta$ and is excluded. The residual graph over its north space is global. Its entries are holomorphic scalar functions on a compact sphere, hence constant. Each active line is now the ordinary input in fixed coordinates, so its induced connection has unit curvature in the convention of [68L](capfield.md). The rest are flat. This supplies the local bound for this class of preparations and the stronger two-filter formula. It uses nonexpansion and orientation as assumptions.

## What fails in the laboratory model

An isometry acting on an incoming pair in a fixed auxiliary slot preserves angles. Orthogonal slots and fixed directions give immediate examples. The choice to discard light and then renormalize changes this. The passive amplitude filter $\mathrm{diag}(.5,1)$ sends $\tan\theta$ to $2\tan\theta$. The angular derivative tends to two at the first pole. At the held-out input the acceptance probability is $.25(.70)+.30=.475$. Transmission toward the second pole for a surviving active line is $.30/.475$. The filter is holomorphic and preserves winding. Conditioning alone breaks the speed limit. For a nonholomorphic alternative the line $(\cos(.8t),\sin(.8t))$ with $t=\sin^2\theta$ has speed at most .8, degree zero and a nonconstant projection. Conjugation preserves all angles and reverses the sign. These are distinct failures.

**Count every launch.** Use four equally weighted slots, two active and two constant. For the alternative use the above filter on both active inputs and match acceptance of the fixed slots to .475 at the test setting. Uniform attenuation to .475 gives a control on the angular-limit preparation. Independently calibrate slot weights, output projectors, first-stage throughput, detector losses, false counts and input share. Record first-stage success $S$ and subsequent pass $T\le S$ on each heralded trial, including failure of both. Collect both exits of the second filter to identify $S$. Use $Z=T-.65S$ and keep unresolved events as zero within a total bias allowance .015. This bounded score has range width one. Under the angular model with the specified rank and index, conditional equal illumination gives mean at most zero before error. Under the matched filter the mean is $.475(.815789\ldots-.65)=.07875$. Reject the first model above an average of .039375 on 6,400 independent trials. Hoeffding bounds each error by $\exp[-2(6400)(.039375-.015)^2]<.000498$. This tests the transfer rule and calibrations. It gives no test of quantum theory versus ordinary classical waves.

## Checks and decision

[3,000 random pairs per example](meridians-data.csv) verified the bounds and invariance under basis and frame phases at $10^{-9}$. The deliberately filtered pair exceeded its putative ceiling on 2,134 cases. [Products of projections](meridians-grid.csv) track a forced meridian to below $2\cdot10^{-13}$ after normalization. The survival probability rises from .92576 to .99880 on refinement from 32 to 2,048 intervals. The filtered path retains a .3382 maximum vector deviation. [Discrete determinant phases](meridians-winding.csv) recover the index, while maximum sampled phase error in turns falls below .000035 with 192 longitude steps. Winding requires a sampling bound or a known family to exclude [hidden turns](manyclocks.md). [Simulated trials](meridians-trials.csv), seed 68013, retain failures and test bias extremes.

**Keep the meridian argument.** A single dark direction and a speed bound explain a familiar copy of two-mode geometry without assuming a global minimization algorithm. The conventional one-line calculation is still shorter for a known filter. Neither result supplies the accepted subspaces, the incident mixture, a universal energy spacing or the event that leaves a record.
