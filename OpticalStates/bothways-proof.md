# A uniform square-root estimate with both signs of the local phase

[Picture](bothways.md) · [Literature](bothways-protocol.md) · [Numerics](bothways-check.md)

## 1. The four observations

Use the [46L setup](threechecks-proof.md) with $0\le X\le1$ the fraction of a known total energy stored on one body. On a pure dilation of arbitrary fixed capture write $A,B$ for the two orthonormal inputs, $P=(A+B)/\sqrt2$, $D=(A-B)/\sqrt2$ and $U=\exp(i\pi X/2)$. Let $P_\pm=U^{\pm1}P$. A fixed common retrieval isometry $W$ includes all unobserved records, and only the optical factor is read. The four measured target rays for $A,P,P_+,P_-$ are respectively
$$
 y_A=|0\rangle,\qquad y_P=(|0\rangle+|1\rangle)/\sqrt2,\qquad
 y_\pm=(|0\rangle\pm i|1\rangle)/\sqrt2 .
$$
Each unconditional failure probability is at most $e$. If the entire complement has fraction $I-X$, a positive rotation on that complement equals $iU^\dagger$ on this energy shell. Its global phase is unobservable. This equivalence fails if another variable amount remains unrotated. The common channel and absence of setting leakage matter throughout.

**Result.** The hidden energy law for input $\alpha A+\beta B$ lies within $O(\sqrt e)$ in mean transport distance of $|\alpha|^2\delta_0+|\beta|^2\delta_1$, uniformly in the input and hidden dimension. The order is sharp. The following explicit constants favor simple estimates over best possible values.

## 2. Two compressed moments

Put $s=\sqrt e$, $C=\cos(\pi X/2)$, $S=\sin(\pi X/2)$, $M=C-S$, $K=C+S-I$. Write $T_{vw}=\langle v|T|w\rangle$. Since $y_+,y_-$ are orthogonal, the overlap of the stored states is bounded by
$$
 |z_2|=|\langle P_-|P_+\rangle|=|\langle P|U^2|P\rangle|\le 2s .
$$
Indeed project $WP_+$ onto its target factor and its complement. The first part overlaps $WP_-$ by at most $s$ and the remainder has norm at most $s$. Thus $(CS)_{PP}=\Im z_2/2\le s$. In particular
$$
 \Pr_P(\delta\le X\le1-\delta)\le \frac{2s}{\sin(\pi\delta)},\qquad 0<\delta\le1/2 .
$$
There is no assumed discrete spectrum here.

We also need the **complex** matrix element $G=M_{DP}$. The sign of the errors matters. Define
$$
 \eta=\sqrt2 s+e,\quad r=\sqrt2\,\eta,\quad
 B_*=(1+2\sqrt2)r+4\eta .
$$
We claim
$$
 |G-1-K_{PP}|\le B_* . \tag{1}
$$

For $v=A,P,P_+,P_-$ write $Wv=y_v f_v+h_v$, with $f_v$ the unnormalized success environment vector, $\|h_v\|\le s$, and $h_v$ orthogonal to the target optical factor. Denote $\langle f_v|f_w\rangle$ by $E_{vw}$. For any two targets of overlap modulus $1/\sqrt2$,
$$
 \langle v|w\rangle=\langle y_v|y_w\rangle E_{vw}+\xi_{vw},\qquad |\xi_{vw}|\le\eta .
$$
Each success-failure cross term is at most $s/\sqrt2$ by optical projection and the double failure term costs $e$. We have $|1-E_{AP}|\le r$ since $\langle A|P\rangle=1/\sqrt2$. Let $c_\pm=(1\pm i)/2$. The quarter-arc bound $\Re(\langle P|P_\pm\rangle/c_\pm)\ge1$ gives $1-\Re E_{P,\pm}\le r$. The hidden vectors have norms at most one, so
$$
 E_{A,\pm}=E_{AP}+E_{P,\pm}-1+\rho_\pm,\qquad |\rho_\pm|\le2r.
$$
The remainder is $\langle f_A-f_P|f_\pm-f_P\rangle+1-\|f_P\|^2$. For clarity, one must also pay for the norm defect. With $l=1-\|f_P\|^2$, each squared difference is at most $2r-l$. Cauchy–Schwarz then gives $(2r-l)+l=2r$.

Now $MP=c_+P_++c_-P_-$, $D=\sqrt2 A-P$. Write $z_\pm=\langle P|P_\pm\rangle=c_\pm E_{P,\pm}+\xi_{P,\pm}$. Expanding,
$$
 \begin{aligned}
 G&=\sum_\pm c_\pm (\sqrt2\langle A|P_\pm\rangle-z_\pm)\\
 &= E_{AP}-1+\sum_\pm\bar c_\pm z_\pm
 +\sum_\pm (c_\pm\rho_\pm+\sqrt2 c_\pm\xi_{A,\pm}-\xi_{P,\pm}).
 \end{aligned}
$$
The middle sum is $(C+S)_{PP}=1+K_{PP}$. This proves (1). The product of two differences of environment vectors, instead of either difference separately, is what allows linear dependence on $s$.

## 3. From two moments to the entire energy law

Let $m=1-\Re G$. Then $0\le m\le B_*$ since $\|M\|\le1$ and $K\ge0$. Also $|\Im G|\le B_*$. Using $M_{AA}-M_{BB}=2\Re G$ gives
$$
 X_{AA}+(I-X)_{BB}\le \frac4\pi m\le 2h,\qquad h=2B_*/\pi .
$$
Indeed $t\le1-\cos t+\sin t$ for $0\le t\le\pi/2$ by differentiation, and the reflected inequality also holds.

Take any real 1-Lipschitz function $f$. Subtract the ideal diagonal matrix $\mathrm{diag}(f(0),f(1))$ from the compression of $f(X)$ to the $A,B$ plane. Call this error matrix $H$. The absolute diagonal errors sum to at most $2h$. Thus its half trace and half diagonal difference are each bounded by $h$.

For the real off-diagonal part note $H_{PP}=\mathrm{Tr}(H)/2+\Re H_{AB}$. Approximate $f(x)$ by the endpoint average with weights $(1\pm\cos\pi x)/2$ at 0 and 1. Its error is at most
$$
 [1+(2x-1)\cos\pi x]/2\le \sin(\pi x)/2.
$$
For $y=|2x-1|$ this follows from $\tan(\pi y/4)\le y$ by convexity on $[0,1]$. Therefore $|H_{PP}|\le (|\Re z_2|+\Im z_2)/2\le\sqrt2 s$. This bounds $|\Re H_{AB}|\le h+\sqrt2 s$.

For the imaginary part use $\Im H_{AB}=\Im H_{DP}$. In the same endpoint interpolation replace $\cos\pi X$ by $M$. The remainder operator $R$ satisfies
$$
 |R|\le CS+\tfrac12|M|K\le \tfrac32 CS,
$$
since $\cos\pi X=M(I+K)$ and $0\le K=2CS/(1+C+S)\le CS$. Also
$$
 (CS)_{DD}=(1-\|MD\|^2)/2\le(1-|G|^2)/2\le m .
$$
The interpolation term contributes at most $|\Im G|/2$, and the remainder is bounded by Cauchy–Schwarz with $|R|$. Hence $|\Im H_{AB}|\le J=B_*/2+(3/2)\sqrt{s B_*}$.

The two eigenvalues of $H$ and the [one-dimensional transport duality in 46K](twoecho-proof.md) now give
$$
 W_1\le \min\{1,\ h+\sqrt{h^2+(h+\sqrt2 s)^2+J^2}\}.
$$
These constants are conservative. All energies are normalized by the incoming budget and the bounds are dimensionless.

## 4. Why the power is right and input changes can fail

Take the two-level example from [46L](threechecks-proof.md) with $w=t e^{i\varphi}$, $t=\sin v$. Both baselines pass. The projector for the full deposit differs from the desired one in norm by $t$. Projection onto the wrong optical ray under the two signed operations gives failure probabilities, as an unordered pair,
$$
 t^2[1\pm(1-t^2)\sin(2\varphi)] .
$$
This follows by inserting $I+(\pm i-1)R$ with $R$ the projector on $(w,\cos v)$. For $\varphi=-\pi/4$ the forward error is $t^4$ and the reverse error $2t^2-t^4$. Swapping both the input and its target to their orthogonal rays at the same forward phase keeps the forward failure unchanged, since a two-by-two unitary has equal squared diagonal entries. This particular substitute fails. No impossibility is claimed for arbitrary extra inputs. For a real tilt both signs fail with probability exactly $t^2$. The worst mean error remains $t$, ruling out a uniform $o(\sqrt e)$ result with these four tests.

A classical phase plate can simulate the four optical intensity patterns. A controller reading the setting can simulate them without a meter. The proof presumes the quantum projection rule, a genuine local clock operation unaided by setting leakage, and independently calibrated preparations. It neither creates an energy quantum nor explains a particular irreversible outcome.
