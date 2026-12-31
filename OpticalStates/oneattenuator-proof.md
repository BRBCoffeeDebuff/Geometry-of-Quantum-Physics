# Bounding a positive readout after random phase and attenuation

[Reader](oneattenuator.md) · [Checks](oneattenuator-check.md) · [Literature and protocol](oneattenuator-protocol.md)

## Premises

Let $X\in\mathbb R^m$ be any record of a pulse, $m$ finite and even. Assume $E\|X\|^2\le P$. In coordinates with blank variance one, the retained output is
$$
 Y=\sqrt t\,U X+\sqrt{1-t}\,G,
$$
where $0<t<1$ is intensity transmission and $G$ is an independent standard Gaussian. Blank replaces $X$ by an independent standard Gaussian. The phase choice $U$ is independent of both inputs. Take either $U=\pm I$ with equal probability or $U=I\cos\delta+J\sin\delta$ with uniform $\delta$ and a shared orthogonal $J^2=-I$. This turns every pair through the same **applied change** of phase. Initial phases need not be equal. No hidden seed or information about the angle is available to a fixed positive reader $0\le w(Y)\le1$. Write $x$ for its blank rate or an upper bound and $y$ for its mean pulse rate.

## A bound with a short finite calculation

Set $s^2=1-t$, $\alpha=x s^{-m}$ and assume $\alpha<1$. Otherwise the bound is trivial. The density of $sG$ is at most $s^{-m}$ times that of $G$, so $E w(sG)\le\alpha$. This change of level is essential. The reference with no pulse displacement in a conditional calculation has less noise than the physical two-input blank.

Fix $X$ temporarily. Normalize the output by $s$. The push has length $\sqrt{2u}$ where $u=t\|X\|^2/(2(1-t))$. Its direction is uniform on two endpoints of a line ($k=1$) or a circle in the plane of $X,JX$ ($k=2$). The orthogonal noise has the same conditional law as in the reduced blank. The likelihood ratio is $e^{-u}$ times the directional average of $\exp(\sqrt{2u}\,z\cdot v)$ for unit directions $v$ on that orbit. The average is increasing in projected radius by pairing opposite directions and using monotonicity of the hyperbolic cosine. The zero-input case follows by continuity.

Even allowing a different optimal projection for each fixed $X$, the pulse rate is at most
$$
 F_k(u,\alpha)=\Pr(\chi^2_k(2u)\ge r),\quad \Pr(\chi^2_k\ge r)=\alpha .
$$
The reader itself need not know $X$. The [classical noncoherent detection curve and series](oneattenuator-protocol.md) have a useful representation. Conditional on $N\sim{\rm Pois}(u)$ use a central chi-squared variable of $k+2N$ degrees. Its mixture has the noncentral law, as follows by multiplying the central moment generating function by $\exp[u((1-2s')^{-1}-1)]$ at argument $s'<1/2$. Consequently
$$
 F_k(u,\alpha)=E A_N,\qquad
 A_j=\Pr(\chi^2_{k+2j}\ge r),\qquad A_0=\alpha.
$$
This Poisson variable is **an integration device**, with no assumed photon response. Set $B_k(\alpha)=\sup_{j\ge1}(A_j-\alpha)/j$. Checking terms through $M$ suffices once the largest value found exceeds $1/(M+1)$. Thus
$$
 y\le\min\!\left(1,\ \alpha+B_k(\alpha)\frac{tP}{2(1-t)}\right).
$$
The reader need not be smooth, the pulse need not be a Gaussian shift, and the calculation never uses a fixed mean direction. For $k=2$, $r=-2\log\alpha$ and $A_j$ is simply the cumulative Poisson probability through $j$ with mean $-\log\alpha$. The rate coefficient is an upper bound on the tangent slope of the optimal power envelope. It avoids solving that optimization.

## Calibrated numbers

With one complex mode in the proposed classical normalization, $m=2$, $t=1/8$, $x=0.01$ and $P=10$. This second moment equals two blank units plus four times the incident mean photon number two in a displaced Gaussian model. It can be bounded separately by averaging squared calibrated quadratures on different preparations under the assumption that those measurements sample the actual coordinates. It cannot be assigned to arbitrary hidden variables on the basis of optical power alone.

Here $\alpha=0.01142857$ and $E u\le5/7$. The largest coefficient is 0.139268 at $j=5$ for the circle, 0.172037 at $j=4$ for the sign. The resulting ceilings are 0.110906 and 0.134313 rounded up. For calibration bounds $x\le0.012$, $t\le0.13$, $P\le11$ one may simply use the common larger level $0.012/0.87$ and $E u\le0.13\cdot11/(2\cdot0.87)$ in the argument. They give ceilings 0.133058 and 0.161655.

## Boundary tests

As $t\to0$ at **fixed** incident second moment, the bound tends to $x$. At fixed coherent output strength the incident power must instead grow inversely with $t$. For $t\to1$ there is no useful blank smoothing. For $x=0$ absolute continuity at any $t<1$ forbids a positive pulse event. If $U$ is disclosed, the reader can undo it and the conditional radial argument fails. For $m=2,t=0.001,P=90,x=0.01$ a deterministic aligned input and one-sided threshold after undoing the angle give 0.02131, above the hidden-circle ceiling 0.01609. If the pulse and vacuum are correlated, conditioning on $X$ need not leave independent normal noise. If a source re-encodes the signal after the splitter, the model of the observation has changed.

The derivation is conditional on classical records. It does not imply simultaneous sharp quantum values for quadratures, or that a material photon counter implements a function of those values.
