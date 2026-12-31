# Optimal overlap for two alternative cancellations

[Reader](twonulls.md) · [Checks](twonulls-check.md) · [Literature and protocol](twonulls-protocol.md)

Let one classical record have laws $P_0,P_1$ for the two preparations, independent of the later setting. Include all accessible side information. A reader uses its setting, that record and private randomness. Write $A(P,Q)=\int\sqrt{dP\,dQ}$ using any common dominating measure. For coherent amplitudes $0,h$ in one normalized mode, the usual expansion in number states gives $|\langle0|h\rangle|=e^{-h^2/2}$. Test the additional premise $A(P_0,P_1)\ge e^{-h^2/2}$. This would prevent the intermediate record from separating the preparations more than their angle allows. It need not hold for hidden variables.

For efficiency $0\le\eta\le1$ and independent background probability $d$, an ideal displacement by $-b$ leaves the coherent amplitude $a-b$. Thinning a Poisson number of mean $|a-b|^2$ gives a click with probability $1-(1-d)e^{-\eta|a-b|^2}$. The vacuum projection gives the same formula after loss. A classical Poisson receiver driven by the residual intensity agrees. Assign probabilities $(d,p)$ in the first setting and $(p,d)$ in the second, in input order, where $p=1-(1-d)e^{-\eta h^2}$.

### Exact solution

Construct two potential binary answers from the same record by using separate random coins. This mathematical coupling is always available for classical response kernels. No joint detector run or physical independence of two measured outputs is required. Passing to answers can only increase $A$, by Cauchy–Schwarz on each output. Average the two joint laws with their image under simultaneous exchange of preparations and settings. Joint concavity of the geometric mean ensures the affinity cannot decrease. In the resulting pair the intersection probability $z$ of two yes answers is common. The laws on $(10,01,00,11)$ are

$$
(d-z,p-z,1-d-p+z,z),\quad (p-z,d-z,1-d-p+z,z).
$$

Their affinity is $1-(\sqrt{p-z}-\sqrt{d-z})^2$. The subtracted square increases weakly with $z$, since the numerator of the rationalized difference is fixed and the denominator decreases. Hence the largest possible common affinity is

$$
A_* =1-(\sqrt{p-z_*}-\sqrt{d-z_*})^2,\qquad z_*=\max(0,p+d-1).
$$

These laws themselves are an attaining record. Read the requested bit. This is the two-test instance of the binary experiment join in the [screen](twonulls-protocol.md). A single test instead has maximum $\sqrt{dp}+\sqrt{(1-d)(1-p)}$ by the same data processing argument. For $d=0$, $A_*=e^{-\eta h^2}$ and the joint test rules out the extra premise exactly when $\eta>1/2$ and $h\ne0$. Identical inputs or zero sensitivity give one.

### Asymmetric uncertainty

Suppose both small rates are at most $x$, both large ones at least $y$, with $0\le x<y\le1$. Any observed pair $l\le x<y\le u$ can be randomized into $x,y$ by a click response $r(t)=x+(y-x)(t-l)/(u-l)$, $t=0,1$. Its slope lies in $[0,1]$, $r(0)\ge x-l\ge0$ and $r(1)\le y+1-u\le1$. Apply this separately to the two settings. The same record must answer the weakened tests, so $A_*(x,y)$ is a conservative upper bound. No equality of observed backgrounds is required.

If choosing the setting also changes the preparation, or further input information reaches the detector outside the record, these two kernels no longer describe the apparatus. The claim is about the pair of preparations and the two stated tests only.
