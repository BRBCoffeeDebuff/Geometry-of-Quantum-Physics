# Affine gain reports and preservation of a local mean

[Reader](gainlaw.md) · [Checks](gainlaw-check.md) · [Literature and protocol](gainlaw-protocol.md)

## The converse

Let the instrument report one of $k$ known distinct positive squared row gains $\lambda_y$. As in [58I](fairplane-proof.md) its updated reading is
$$
 r_y(q)=\frac{\lambda_y q}{D_y(q)},\qquad D_y(q)=1-q+\lambda_y q .
$$
Assume the report law depends only on $q$ and agrees with the law on a randomized endpoint input at equal mean,
$$
 \pi_y(q)=(1-q)a_y+q b_y ,
$$
where $a,b$ are normalized nonnegative vectors. This is weaker than imposing such an equality for the entire subsequent operation. It is an extra physical premise for a nonlinear controller. Set $d_y=\lambda_y a_y-b_y$. The observed mean bias is
$$
 \Delta(q)=\sum_y \pi_y(q)r_y(q)-q
 =q(1-q)\sum_y \frac{d_y}{D_y(q)}.
$$
In particular, if $\Delta$ vanishes at **any $k$ distinct interior points**, then $d=0$. Multiply the last sum by $\prod_y D_y$ to get a polynomial of degree at most $k-1$. It has too many roots. Evaluate at the distinct roots of each nonconstant denominator to kill all terms but one. A possible unit gain gives the sole remaining constant term. Thus
$$
 b_y=\lambda_y a_y,\qquad \pi_y(q)=a_yD_y(q).
$$
Conversely these laws preserve the mean. The readout after label $y$ is precisely the posterior probability of full occupancy in the endpoint experiment. In the usual quantum language the diagonal probe has amplitudes $\sqrt{a_y},\sqrt{b_y}$ on empty and full. Their squares sum over outcomes to one on each component. The data do not determine any extra phase kick. Repeated gain values determine only their grouped weights by this argument.

For arbitrary finite gains of both signs of $\lambda-1$, $k$ interior mean checks are necessary in the worst case when only those mean checks are used. Here is a construction for **any** $k-1$ test points. Start from strictly positive $a^0$ with $\lambda\cdot a^0=1$, possible since the gains straddle one. Choose a nonzero vector $u$ annihilated by the $k-1$ rows $(1/D_y(q))_y$. There exists $v$ with $\sum v=0$ and $\lambda\cdot v=\sum u$ by using two different gains. Set $a=a^0+t v$ and $b_y=\lambda_y a_y-t u_y$. Both are normalized and positive for sufficiently small nonzero $t$. Then $d=t u$ passes just those checks and cannot pass another distinct one by the converse. Separately measured endpoint frequencies convey more information than these checks.

## A better calibration observable

Retain the joint contribution $J_y(q)=\pi_y(q)r_y(q)-q b_y$. The first term is measured on the interior preparation by recording zero for other labels. The second uses the full endpoint. Then
$$
 J_y(q)=q(1-q)d_y/D_y(q),\qquad
 J_y(1/2)=d_y/[2(1+\lambda_y)] .
$$
Thus one interior setting plus the endpoint calibration suffices when labels can be resolved. For every $q$,
$$
 |\Delta(q)|\le 2\sum_y |J_y(1/2)|
$$
since $q(1-q)(1+\lambda_y)\le D_y(q)$. No inverse gain separation enters. The inequality also holds for a distribution of recorded positive gains by integrating the absolute signed residual measure. For projected-plane dynamics it bounds the bias term per step in [58I](fairplane-proof.md). This concerns the change of the unconditioned meter. A controller could still report a false fine label hidden inside one unresolved bin.

## Three failures

1. Take $\lambda=(1/4,1,4)$, $a=(0.5,0.33,0.17)$ and $b=(0.034,0.65,0.316)$. Both endpoint laws are positive. The bias vanishes at $1/4$ and $3/4$, but $\Delta(1/2)=-9/1250$ and $J_{\rm unit}(1/2)=-2/25$.
2. For $\lambda=(1-\delta,1+\delta)$ with $0<\delta<1$, take $a=(0.5,0.5)$, $b=(0.8,0.2)$. Then $d=(-c,c)$, $c=0.3+\delta/2$. The bias is $-2c\delta q^2(1-q)/(1-\delta^2 q^2)$, uniformly small as $\delta\to0$. The joint residuals at half power approach opposite values of magnitude 0.075. In that limit the inconsistency concerns a recorded label with a large dependence on preparation but vanishing physical effect.
3. Drop the affine report premise. Use the valid three-gain probe with $a=(0.64,0.2,0.16)$ and $b_y=\lambda_y a_y$ with chance $1-3q(1-q)$. Otherwise always use unit gain. The mean is preserved everywhere, yet the neutral frequency is 0.8 at the midpoint and 0.2 at the endpoints. No fixed diagonal probe of this kind realizes that law. Fairness alone supports the terminal result of 58I without fixing the intervening outcomes.
