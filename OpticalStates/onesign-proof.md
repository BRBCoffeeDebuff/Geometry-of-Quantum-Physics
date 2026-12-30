# From one signed return to a counting inequality

[Picture](onesign.md) · [Origin of the interference argument](onesign-protocol.md) · [Implementation](onesign-check.md)

## Premises for a single pair

Retain the route independence and common experiment of [45V](matchcost-proof.md). At each source label compare the hypothetical pair $x$ of full probes with the actual balanced pair $y$, including their common receiver memory. Use the same binary record “both click.” Let $p$ and $q$ be its probabilities on $x,y$, respectively. The mean of the full singles $r_\lambda$ satisfies $2r_\lambda-1\le p$ by the joint marginals. The conditional monitor probability is $m$. Assume the unfiltered probability of passing the verification for $y$ on input $x$ satisfies $K\ge1-m$. This last step still needs the [distance calibration and optical overlap law](matchcost-proof.md). Here $K$ is a probability, distinct from the exponent denoted by $K_\lambda$ there.

Use probabilities per initial trial, including losses. Let $A$ be the chance of passing a yes-only filter and then passing that verification, and $B$ the chance for a no-only filter in a separate run. Then $A\le p$ and $B\le1-p$. Require $A\le q$. A sufficient premise is reciprocity of this branch when switching preparation and verifier, since the reverse branch occurs with probability $q$. No bound from reversing the other branch is needed.

Choose **one** $t>0$, $a=\min(1,t)$, $b=\min(1,1/t)$ so $a/b=t$. Assume a relative half-turn and transmissions $a^2,b^2$ are possible before irreversible registration with joint pass and return
$$
 Z=a^2A+b^2B-ab(K-A-B)\ge0 .
$$
All parameters are dimensionless. A common sign change is immaterial. A reversal of only one branch changes the cross term. This is a substantial attenuation law. Positivity alone says nothing about how $Z$ is related to $A,B,K$.

In conventional theory use unit vectors $x,y$ of the extended preparation and a common projector $P$ on the extended experiment, $Q=I-P$. Include any purification and a reversible measurement coupling before the projectors. Then $A=|\langle y|P|x\rangle|^2$, $B=|\langle y|Q|x\rangle|^2$, $K=|\langle y|x\rangle|^2$. Expand $|\langle y|(aP-bQ)|x\rangle|^2$. The scalar premises follow at once. A mathematical dilation of a pair of effects need not be an accessible control.

## Finite setting

Division by $ab>0$ gives
$$
 K\le (1+t)A+(1+1/t)B\le(1+t)q+(1+1/t)(1-p).
$$
Hence
$$
 p\le\min\{1,tq+(1+tm)/(1+t)\}.
$$
This is exact in the scalar relaxation even with $B\le1-q$, $K=1-m$ and both limits $Z\le a^2s+b^2(1-s)$ for $s=p,q$. If the second bound on $p$ is active, take that value with $A=q,B=1-p$. It is at least $q$ since $t+1/(1+t)\ge1$ for $t<1$ and the case $t\ge1$ is immediate. If the cap at one is active, take $p=1,A=(1-m)/(1+t),B=0$. Both have $Z=0$. These assignments certify an optimization over numbers only. They need not extend to any physical system.

Average over the common label law. Write $r=\mathbb E r_\lambda,C=\mathbb E q,M=\mathbb E m$. The setting is independent of all unknown labels. We obtain
$$
 \boxed{r-\tfrac t2 C-\tfrac{t}{2(1+t)}M\le 1-\tfrac{t}{2(1+t)}} .
$$
At $t=3$ the right side is $.625$. If $A\le q+\eta$, the absolute error in the formula for $Z$ is at most $\delta$, and $K\ge1-m-\xi$, add at most
$$
 t\eta/2+t\delta/[2ab(1+t)]+t\xi/[2(1+t)] .
$$
At $t=3$ the three multipliers are $1.5,1.125,.375$. Average one-sided allowances suffice by linearity. This does not account for route leakage or absent common marginals.

## What additional controls buy

For all positive ratios the infimum over $t$ is $K\le(\sqrt A+\sqrt B)^2$, with a limiting ratio when one term vanishes. This interference argument is [prior work](onesign-protocol.md). With just the two weak ceilings it implies $K\le(\sqrt q+\sqrt{1-p})^2$. At $q=0$ even that weaker relation gives $p\le m$. For the averaged inequality at $C=0$ one can equivalently take $t$ to infinity.

A stronger return postulate recovers the entire binary angle relation. Suppose the verification extends to a symmetric bilinear pairing bounded by one on any two normalized states. Assume both branch maps are self-adjoint idempotents for this pairing, with positive outputs of masses $p,q$ and $1-p,1-q$. Then
$$
 A=K(y,Px)=K(Py,Px)\le pq,\qquad B\le(1-p)(1-q)
$$
by normalizing each nonzero output. Zero-mass branches are zero. Substitution gives the [squared binary affinity](matchcost-proof.md) without a positive semidefinite Gram assumption or pure conditional branches. Here the continuum of signed returns is doing work in place of [45W's assumptions](branchreturn-proof.md). An irreversible record or a device that stores more detailed path information may lack this family of controls.
