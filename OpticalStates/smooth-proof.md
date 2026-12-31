# 39D · The missing middle of the transfer

[Reader](smooth.md) · [Prior models and design](smooth-protocol.md) · [Tests](smooth-check.md)

## Match the Hamiltonian, change the kinematics

Use the calibration of [39B](chirp-proof.md), momentum in units of a chosen reference action, energy in $E_0$ and time in the action unit divided by $E_0$. Write $P$ for receiver momentum, $\theta$ for its coordinate and $a$ for the canonical complex field, with $i\dot a=\partial_{\bar a}H$. During the pulse take

$$
H=P^2+|a|^2-2g\operatorname{Re}(a e^{i(\theta-\phi(t))}),\qquad r(t)=\dot\phi(t)/2 .
$$

The constant $g>0$ is switched on and off at the endpoints. Initially $|a|^2=1$ and $P=q$. The quantum version has a one-photon mode and an initial momentum eigenstate, or an ensemble of offset rings. Here the action is continuous and the relative phase can have **any** distribution. This compares two laws under a common nominal calibration. It does not identify a classical wave with a photon number eigenstate.

Define $z=a e^{i(\theta-\phi)}=x+iy$, $k=P-q$ and $L(t)=1+2(r(t)-q)$. Hamilton's equations are

$$
i\dot a=a-g e^{-i(\theta-\phi)},\qquad
\dot\theta=2P,\qquad \dot P=-2g\,y.
$$

They conserve $P+|a|^2$. Thus $k=1-|z|^2\le1$ and
$$
\dot z=i[(2k-L)z+g],\qquad
\dot k=-2gy,\qquad
\dot x=-(2k-L)y.
$$
The complex variable is regular even when the light is fully depleted. On any finite time interval $|z|$ grows at most linearly at rate $g$. These equations are the [classical single-wave reduction](smooth-protocol.md) in a moving frame.

The change in bare energy is $k^2+(2q-1)k$. While the control runs $\partial_t H=2r\dot k$. Including switching, total work through the end is
$$
-2gx(0)+\int_0^T 2r\dot k\,dt+2gx(T).
$$
In the moving frame an equivalent identity, obtained by differentiation, is
$$
k^2-Lk-2gx=-2gx(0)-\int_0^t k\,dL .
$$
This last term matters even on an arbitrarily slow sweep. A static level curve alone would miss it.

## A bound that does not depend on duration

Suppose $L$ is absolutely continuous and nondecreasing. Choose $0<d<1$. If at some first time the receiver gains $d$, then $k\le d$ up to that point. At the first hit, rearrange the identity to get
$$
d(L(t)-d)=2g(x(0)-x(t))+\int_0^t k\,dL
\le 2g(1+\sqrt{1-d})+d(L(t)-L(0)).
$$
Consequently a necessary condition to reach $d$ is
$$
L(0)\le C_+(d,g)=d+\frac{2g(1+\sqrt{1-d})}{d}.
$$
Negative excursions cannot evade this inequality. For the first time $|k|=d$, use $|x(t)|\le\sqrt{1+d}$ and $\left|\int k\,dL\right|\le d(L(t)-L(0))$. The two-sided exclusion is
$$
L(0)>C_\pm(d,g)=d+\frac{2g(1+\sqrt{1+d})}{d}
\ \Longrightarrow\ |k(t)|<d\quad\text{throughout}.
$$
There is no assertion at equality and no adiabatic approximation. Decreasing pitch, varying amplitude, damping, a different initial action or another harmonic requires a new check.

For the matched ramp $r(0)=-1/4$ we have $L(0)=1/2-2q$. At $g=1/128$ and $d=1/8$, $C_\pm\simeq0.382583$. At $q=0$ **every** phase is confined. The same statement holds throughout $|q|\le1/20$ since the minimum initial $L$ there is 0.4. The readout threshold of one half is well outside that interval.

For $q$ uniform on $[-1/4,1/4]$, $L(0)$ is uniform on $[0,1]$. For any $d\le1/2$,
$$
\Pr(k(T)\ge1/2)\le\Pr(\sup_t k(t)\ge d)\le\min(1,C_+(d,g)).
$$
For $g\le1/16$ set $d=2\sqrt g$. The last bound is at most $4\sqrt g$. Thus the classical probability tends to zero even for a phase law chosen as a function of $q$. The argument allows a small region near $q=1/4$ to escape. It gives no useful restriction there. The quantum mean approaches $1/2$ for the specific 39B budget. This is a difference between two specified dynamics, not between the geometric calculation and standard quantum mechanics.

## A changed sweep that traverses the middle

Take $q=0$, $z(0)=-i$ and prescribe
$$
r(t)=-1/2+1-(1-gt)^2,\qquad 0\le t\le1/g .
$$
Then $z=-i(1-gt)$, $k=1-(1-gt)^2$ and $L=2k$ solve the equations exactly. The starting pitch has changed, giving $L(0)=0$. The endpoint has $k=1$, and the field is empty. There is no singularity in $z$ there. Switching work vanishes and $\int(2k-1)dk=0$ between the two endpoints. The controls exchange energy during the pulse. The integral of squared coupling is $g$, different from 39B. At an intermediate time the same solution realizes every fractional transfer from zero to one by switching off. Matching the initial relative phase is an extra condition.

The explanation fits on an energy graph. In the rotating frame the unperturbed mismatch relative to rest is $k^2-Lk$. A one-step resonance matches the **endpoints**, $L=1$. The local classical frequency at rest vanishes at **tangency**, $L=0$. The original pulse crosses the first condition while moving away from the second for a receiver at rest. The quantum harmonic connects the endpoints directly. An increment of arbitrary length $s$ would instead have a secant resonance at $L=s$. Nothing in this argument fixes $s$ in physical units.
