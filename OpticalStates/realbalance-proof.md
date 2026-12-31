# Comparing an uneven splitter with equal thirds

[Reader](realbalance.md) · [Checks](realbalance-check.md) · [Literature and protocol](realbalance-protocol.md)

## One geometric mean

Use [56M](fixedthree-proof.md), with a single occupied mode incident on a passive splitter feeding three fixed matched readers. Their click effects are arbitrary number functions, conditionally independent on this route. Let $u_i>0$ be the squared weights summing to one. Let $e_n(u)$ be the conditional mean squared count error at incident number $n$. Take any certified

$$
 0<r\le 3(u_1u_2u_3)^{1/3}\le1.
$$

For every allocation $(i,j,k)$ summing to $n$, the **response score conditional on the allocation** is nonnegative and permutation invariant. Average the multinomial probability over all permutations of the weights. The multinomial coefficient is constant. The geometric mean of the six products $u_{\pi(1)}^i u_{\pi(2)}^j u_{\pi(3)}^k$ is $(u_1u_2u_3)^{n/3}$. The arithmetic mean is at least this large. Summing against the response gives

$$
 e_n(u)\ge r^n e_n(1/3,1/3,1/3).
$$

This is a proof by symmetry. Permuting the physical ports does nothing to the observed error with identical readers.

For one photon the error $e_1$ is independent of $u$. Write $p=p_1$, $G(r)=E[r^N]$ for input photon number $N$ here, and let $H\le G(r)$ be a justified lower bound. By the equal-split theorem on the other occupations,

$$
 e\ge p e_1+\frac{H-rp}{6},\qquad
 p\ge W=\frac{H-6e}{r}.
$$

At $r=1$ use $H=1$. For $u=(1+\delta,1,1-\delta)/3$, the exact factor is $(1-\delta^2)^{1/3}$. The first-order change cancels. For a two-photon mean limit, $\delta=0.02$ and $e=0.01$, the result is $W=0.9398586$ approximately.

## Two ways to obtain the missing quantity

1. If $E N\le M$ independently, take $H=r^M$ by convexity of the exponential. A single narrowband mode of angular frequency $\omega$ has net energy $\hbar\omega E N$ in the usual theory, excluding the vacuum offset. A sample mean without tail control does not certify this constraint.
2. Randomly direct other identically prepared inputs to a trusted monitor with number-diagonal no-click probabilities $a_n\le r^n$. Its quiet probability $H$ suffices. Independent loss and threshold detection with efficiency at least $1-r$ obey this, as does added independent background. The response must hold on the full supported number range. Choose $r$ to respect both balance and monitor constraints. There is no conditioning of source or transfer runs on a quiet monitor.

If $W>0$ and $e/W<1/5$, then $e_1\le e/p<1/5$. As in [56L](onecurve-proof.md), $h=f(0)<0.1$, $\eta=f(1)>1/2$ and then $\eta\ge1-e_1>4/5$, $2h\le e_1$. Also

$$
p(1-2h)\ge p-p e_1\ge (1-r/6)p+H/6-e\ge W .
$$

Use $W$ in place of $1-7e$ in both transfer bounds for the phase-averaged input in 56L. For arbitrary input coherence, substitute $W$ for the lower bound on $p$ and $1-W$ for the upper bound on $1-p$ in [56M's triangle inequality](fixedthree-proof.md). If the conditions fail, report any valid source bound but withhold these channel conclusions.

## A method requiring neither a monitor nor a mean bound

Place independent passive transmissions $T_i$ after division, drawn independently of the source and readers. Suppose the law of $3u_iT_i$ at each site contains a common probability distribution $\nu$ on $[0,1]$ with respective weights $\alpha_i$. Thus it dominates $\alpha_i\nu$ as measures. The joint law contains $\nu^{\otimes3}$ with weight $\alpha=\prod\alpha_i$. On that component the same observed multinomial probabilities result from an equal splitter followed by independent transmissions drawn from $\nu$. This holds including loss since the three observed probabilities and their sum determine the fourth, unobserved probability.

The effective readers on this component have a common pre-loss response $f_*(j)=E_{T\sim\nu}E[f(\mathrm{Bin}(j,T))]$. In particular $f_*(0)=h$ and $f_*(1)=h+E_\nu T\,(\eta-h)$. The component error is at most $e/\alpha$ by nonnegativity. For $e/\alpha<1/6$ infer $p\ge1-6e/\alpha$. Also $f_*(1)>5/6$ and $h<1/12$, so $\eta\ge f_*(1)$. The [same transfer bounds](fixedthree-proof.md) apply with error $e/\alpha$ even though the extra attenuation is absent in the transfer route.

For $T_i$ uniform on $[1-d,1]$, take $\nu$ uniform on the intersection of the three scaled intervals with $[0,1]$. If this intersection has length $L>0$, $\alpha_i=L/(3d u_i)$. For $\delta=0.001$ and $d=0.01$, $\alpha=0.513923$ approximately. One photon and perfect readers give $e=d/2$ and hence a guaranteed weight of 0.9416. If $L=0$ this construction gives no bound. Generic finite settings can have mutually disjoint discrete supports even when the enclosing intervals overlap.
