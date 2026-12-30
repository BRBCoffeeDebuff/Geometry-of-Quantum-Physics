# Orientation from a quarter turn with arbitrary fixed channels

[Reader's version](threechecks.md) · [Closest results](threechecks-protocol.md) · [Checks](threechecks-check.md)

## 1. Exact result

The optical input plane has orthonormal paths $|0\rangle,|1\rangle$, with equal sharp energy $E$ and no vacuum component. Let $p=(|0\rangle+|1\rangle)/\sqrt2$ and $q=(|0\rangle+i|1\rangle)/\sqrt2$. Purify storage into an isometry $V$ and use one isometry $W$ for the fixed retrieval, with all unobserved systems included and arbitrary discarded states. The output projections are onto the specified optical rays only, counting extra outcomes as failures. Include any purifying reference in the unobserved system. The local operation on the stored state is exactly
$$
 U=\exp(i\pi X/2),\qquad X=H_M/E,\quad 0\le X\le I
$$
on the occupied spectral range. This requires calibration of the sign, energy zero, cap and relative clock. The setting acts only through $U$, without a setting label or a path around it that conveys the choice to retrieval. Storage and readout are otherwise unknown. The identity setting has the same timing. The hidden energy law is the spectral law of $X$ **before** this gate.

Put $A=V|0\rangle$, $B=V|1\rangle$, $P=Vp$. Unit success probabilities imply
$$
 WA=|0\rangle a,\qquad WP=p f,\qquad WUP=q g
$$
where juxtaposition with $a,f,g$ means tensor product with unit environment vectors. This follows by resolving the optical projection and its complement. Inner product preservation gives $\langle a|f\rangle=1$ since $\langle A|P\rangle=1/\sqrt2$. Thus $a=f$ and $WB=|1\rangle f$. This is the familiar nonorthogonal input argument of [Chefles et al. and Mayer–Knill](threechecks-protocol.md).

Next write $z=\langle P|U|P\rangle$. It is an average of points on the closed first quadrant of the unit circle. Consequently
$$
 \Re(e^{-i\pi/4} z)\ge1/\sqrt2,\qquad
 z=\frac{1+i}{2}\langle f|g\rangle.
$$
Equality is forced and $g=f$. Only the ends have the minimum projection onto this radial direction. Hence $P$ is supported on the endpoint energies, with equal weights since $z=(1+i)/2$. Injectivity of $W$ gives $UP=(A+iB)/\sqrt2$. On the two occupied energy sectors $U$ has eigenvalues $1,i$, so resolving $P$ and $UP$ gives $XA=0,\ XB=B$. The hidden energy law for every normalized input $\alpha|0\rangle+\beta|1\rangle$ is
$$
 |\alpha|^2\delta_0+|\beta|^2\delta_1.
$$
This uses the Born rule and the supplied energy-to-phase coupling. It imposes no nondegeneracy within the two sectors. For two bodies with no remaining energetic exits, energy conservation gives the opposite law for the complement. With more sinks it fixes only their combined gain.

For any fixed angle $0<\theta<\pi$ the argument works with $i$ replaced by $e^{i\theta}$ and $1/\sqrt2$ in the radial inequality by $\cos(\theta/2)$. At $\pi$ the output balanced states are orthogonal and give no constraint on $\langle f|g\rangle$. A swap of the energy assignments gives the same output rays. At angle zero there is no probe at all.

## 2. Uniform stability and its cost

Suppose all three failure probabilities are at most $e<1$. Put
$$
 h=\sqrt{2-2\sqrt{1-e}},\qquad D=\sqrt{4\sqrt2 h}.
$$
After projecting each of the three vectors onto its correct optical factor, normalize the environmental vector and retain its phase. Each full vector is within norm $h$ of its product approximation. The two inner products used above change by at most $2h$ from their product approximations by the triangle inequality. Thus
$$
 \Re\langle a|f\rangle,\ \Re\langle f|g\rangle\ge 1-2\sqrt2 h,\qquad
 \|a-f\|,\|g-f\|\le D.
$$
Also for the law $\mu_P$ of $P$,
$$
 \int[\cos(\pi(x-1/2)/2)-1/\sqrt2]d\mu_P(x)\le2h .
$$
The probability of a middle-half deposit is at most $2h/(\cos(\pi/8)-1/\sqrt2)$. The integrand equals $2\sin(\pi x/4)\sin(\pi(1-x)/4)\ge x(1-x)$ by the chord lower bound for sine on $[0,\pi/4]$.

Use two proxy vectors that would give the desired endpoint components in the exact case,
$$
 A_0=\sqrt2(iP-UP)/(i-1),\qquad B_0=\sqrt2(UP-P)/(i-1).
$$
In output space replace $WA,WP,WUP$ by $|0\rangle f,pf,qf$. Their respective errors are at most $D+h,h,D+h$. In the proxy formulas both coefficients have modulus one. Also $B=\sqrt2P-A$ and $A+B=A_0+B_0$. Therefore
$$
 \|A-A_0\|=\|B-B_0\|\le 2D+3h.
$$
By spectral integration
$$
 \|\sqrt X A_0\|^2=\int4x\sin^2(\pi(1-x)/4)\,d\mu_P\le(\pi/2)^2\,2h .
$$
The reflected estimate holds for $\sqrt{I-X}B_0$. With $k=2D+3h+(\pi/2)\sqrt{2h}$, each wrong mean $\langle X\rangle_A,\langle I-X\rangle_B$ is bounded by $k^2$.

For a real 1-Lipschitz function $F$ the diagonal errors against its assigned endpoints are at most $k^2$. Its off-diagonal element on $A,B$ is at most $k$ by subtracting $F(0)$ and using $(F(x)-F(0))^2\le x$. Thus the [mean transport distance](twoecho-proof.md) of the hidden law to the ideal binary law is uniformly bounded by
$$
 \min(1,k+k^2)=O(e^{1/4}).
$$
The constant is loose and this bound can be vacuous. There is no inference of exact atoms at finite error.

## 3. A sharp obstruction to better scaling

Use a two-dimensional memory with $X=\mathrm{diag}(0,1)$, $W=V^\dagger$ and
$$
 V=\begin{pmatrix}\cos v&-w\\\bar w&\cos v\end{pmatrix},\qquad
 w=e^{-i\pi/4}\sin v.
$$
The two baseline tests pass exactly. The full-deposit effect is the rank-one projector $R$ on $(w,\cos v)^T$. Its operator-norm distance from $|1\rangle\langle1|$ is $|\sin v|$. This is the worst error in mean energy fraction. But the third output is $[I+(i-1)R]p$. Its amplitude on $(|0\rangle-i|1\rangle)/\sqrt2$ is $i\sin^2 v$, since $w+i\bar w=0$. The failure probability is precisely $\sin^4 v$. Therefore no uniform bound $o(e^{1/4})$ on routing error can hold from these three scalars, even within two levels.

## 4. Scope of the assumptions

* An uncalibrated path-controlled gate can imitate the desired phase while $X=I/2$. Retrieval given the setting can apply a compensating optical rotation. Shifting the entire spectrum by .5 also leaves the readout rays unchanged without the cap. An independent bound at the energy origin matters.
* A field counter reporting only the probability of detecting **some** light cannot measure the two coherent projectors. A detector that discards failures invalidates the proof. Reading the stored energy irreversibly before applying the gate can remove coherence between the endpoints.
* An optical two-mode rotation determines the same output intensities for a classical field, where the two portions coexist. The energy distribution here is a statement in the quantum model. The test removes trusted recovery. It does not supply the quantum state space or predict collapse.
