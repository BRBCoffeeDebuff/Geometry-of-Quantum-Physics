# 38B · When the two test signals have finite physical energy

[Reader note](partner.md) · [Literature](partner-protocol.md) · [Reproduction](partner-check.md)

## 1. Which pair must we realize?

Fix $|c|<1$, $p=1/2+i\eta$, $\eta=\operatorname{atanh}(c)/\pi$, and take the reference age and cutoff time to be 1 in chosen units. Use the complex extension of [37Z](spiral-proof.md) to package two real experiments. A field $V=v_1+i v_2$ has output
$$
h(t)=\frac1{\sqrt\pi}\int_0^t(t-s)^{p-1} V(s)\,ds .
$$
The field vanishes before 0. Its squared magnitude integrates to the sum of the two physical field energies. By [38A](earliest-proof.md) the integrated squared output is the two-signal cost, with units of action. For equality the output must vanish for all $t>1$ in the almost-everywhere sense. Through 1 the field is a specified bounded real $v$, so the second input is silent. Therefore the desired $h$ is fixed on the whole line.

Laplace transformation on the right half-plane gives the unique inverse
$$
V(t)=\frac{\sqrt\pi}{\Gamma(p)\Gamma(1-p)}
\frac{d}{dt}\int_0^t(t-r)^{-p} h(r)\,dr .
$$
Equivalently substitute the original convolution and apply the beta identity before differentiating. This gives $v$ on the past. Put $C=1/[\Gamma(p)\Gamma(1-p)]=\cosh(\pi\eta)/\pi$. At $x=t-1>0$ interchange the integrals to obtain
$$
\boxed{V(1+x)=-C x^{-p}\int_0^1\frac{u^p v(1-u)}{x+u}\,du.} \tag{1}
$$
Indeed the inner integral of $(r-s)^{p-1}(t-r)^{-p-1}$ from $s$ to 1 is $[(1-s)/(t-1)]^p/[p(t-s)]$. The derivative provides the factor $-p$. Interchanges are absolute for fixed $x>0$. There is no impulse at the join since the inverse's undifferentiated fractional integral of bounded $h$ is continuous there.

## 2. An endpoint criterion and a nonzero example

Let
$$
m=\int_0^1 u^{p-1}v(1-u)\,du=\sqrt\pi\,h(1-).
$$
The integral in (1) differs from $m$ by at most $\|v\|_\infty x\int_0^1 u^{-1/2}/(u+x)\,du=O(\sqrt x)$. Thus $V(1+x)=-C m x^{-p}+O(1)$, and
$$
\int_\epsilon^1 |V(1+x)|^2dx=C^2|m|^2\log(1/\epsilon)+O(1).
$$
At infinity (1) gives $O(x^{-3/2})$. Hence **finite field energy is equivalent to the simultaneous vanishing of both components of $h(1-)$**. The inverse always lies in $L^1$, and its Laplace transform $\sqrt\pi\,s^p\widehat h_L(s)/\Gamma(p)$ tends to zero at $s\downarrow0$. Thus each field has zero integral. In the finite-energy case both have finite action as well, since the output is square integrable and the squared transfer is bounded below by $(1-|c|)/|\omega|$. For nonzero $m$ uniqueness precludes a finite-energy attaining pair. Smoothing the desired output just beyond 1 with a short linear taper from $h(1-)$ to zero gives approximating pairs. Its extra cost is $|h(1-)|^2\epsilon/3$ for width $\epsilon$. To check finite energy, the added fractional derivative cancels the jump term and adds a bounded multiple of $x^{1-p}/\epsilon$ on $0<x<\epsilon$. At the taper end there is no jump, and the compact output gives the same integrable tail. This generalizes the scalar [33H](../ActionScale/credit-proof.md) mechanism.

For $v=1$ the moment $1/p$ is nonzero. Instead choose
$$
v(t)=1-4t+\tfrac12(25/4+\eta^2)t^2,\qquad 0<t<1.
$$
Indeed for a real quadratic with $v(0)=1$, multiplying $\int_0^1 u^{z-1}v(1-u)du$ by $z(z+1)(z+2)$ gives a real monic quadratic. Roots $p,\bar p$ force $(z-1/2)^2+\eta^2$ if $\eta\ne0$. Equating coefficients gives exactly the drive above. This also explains why a real affine drive cannot meet both conditions for nonzero winding. At zero winding only one moment is required. Our example works there too, without uniqueness. Reversing the winding conjugates the continuation. Adding a constant $\delta$ to the past changes $m$ by $\delta/p$ and restores the logarithmic divergence for any $\delta\ne0$ if one insists on perfect matching.

## 3. Exact finite duration is impossible

If both $V$ and $h$ had compact support, their Laplace transforms would be entire with
$$
\widehat V_L(s)=\sqrt\pi\,s^p\widehat h_L(s)/\Gamma(p).
$$
Along the positive axis a nonzero entire $\widehat h_L$ has integer order $j\ge0$ at zero. The modulus of the right side has order $j+1/2$, impossible for a nonzero entire left side. Hence only the zero experiment has both a finite start and finish and exact equality. This says nothing about merely making the displayed number zero at a single instant.

## 4. A balanced finite replacement

For the attaining drive of §2 retain $V$ up to $R\ge2$ and replace the rest by the constant $R^{-1}\int_R^\infty V$ on $[R,2R]$, zero thereafter. The integral is also minus the already applied signed integral. This works separately for the two real drives. The replacement has amplitude $O(R^{-3/2})$ and preserves zero total. Simply cutting the signal at $R$ instead gives infinite action whenever the remaining signed integral is nonzero, due to the $1/|\omega|$ weight at zero.

Write $d_R$ for the balanced drive minus the exact one. It vanishes up to $R$, has integral zero and $|d_R(t)|\le C_1 t^{-3/2}$ thereafter with a constant independent of $R$. Consequently $\|d_R\|_2^2=O(R^{-2})$. To bound action, subtract the value at frequency zero and use $|e^{-i\omega t}-1|\le\min(2,|\omega|t)$. This gives $|\widehat d_R|\le C_2\sqrt{|\omega|}$. On $|\omega|\le1/R$ the action is $O(R^{-1})$ by integration. Outside that interval it is at most $R\|d_R\|_2^2$, also $O(R^{-1})$.

The weighted complex output has at most $1+|c|$ times this action. By causality the error starts only at $R$, and the ideal paired output is zero after 1. The excess over the exact deadline bound is therefore a nonnegative $O(R^{-1})$ with no cross term. A finite preparation can approach the optimum arbitrarily well while retaining exact charge balance in the sense of zero integrated fields. No electric charge measurement is assumed.
