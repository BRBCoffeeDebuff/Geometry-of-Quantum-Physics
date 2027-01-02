# A quantitative cost of encoding a local fraction

[Reader](shortmark.md) · [Checks](shortmark-check.md) · [Literature and protocol](shortmark-protocol.md)

## Setting and claim

Choose a uniform triple $S$ from $m\ge4$ sites, independently of a fixed shared detector state $\chi$ (purify with a spectator if needed). Conditioned on $S$, assign classical $X_i\ge0$ summing to one over $S$. The distribution of $X_i$ given $S\ni i$ depends only on $i$. The memory is independent of the division. No independence among the fractions is required. Subtracting the mean sums on two triples with the same two partners shows that every marginal mean is $1/3$.

The input conditional on the division is $\chi$ times the product of normalized local marks $\phi_i(X_i)$. A fixed local binary projector $P_i$ reads mark and local memory. Include fixed ancillary systems for a general binary effect. There is no other input or communication. Let $N$ count positive answers on the triple and define

$$
\epsilon=E(N-1)^2,\quad Q=E\sum_{i\in S}X_i^2,\quad R=(3Q-1)/2,\quad \gamma=(m-3)/(m-1).
$$

Here $N$ counts flags, and $R$ is a contrast. Neither symbol refers to the action or race of Note 12. The full amount is $A>0$. Suppose each mark has ray distance $\arccos|\langle\phi_i(x),\phi_i(y)\rangle|\le s\pi |x-y|/2$ for all $x,y\in[0,1]$. A speed bound $V$ per physical action gives $s=2AV/\pi$. Then

$$
\boxed{\displaystyle s^2 R+\left(\tfrac12+\tfrac{3}{2\gamma}\right)\epsilon+3\sqrt{3\epsilon}\ \ge\ 1.}
$$

The zero-error boundary is sharp. No optimality is claimed for the error coefficients.

## One report imposes local sharpness

Write $E_{i,x}=\langle\phi_i(x)|P_i|\phi_i(x)\rangle$ for the compressed operator on memory. Suppress the site for local formulas. Put $u_x=E_x\chi$, $r_x=2u_x-\chi$ and $\ell_x=1-\|r_x\|^2=4(\langle\chi,u_x\rangle-\|u_x\|^2)\ge0$. The conditional second moment of $N-1$ is

$$
\left\|\sum_{i\in S}u_{i,X_i}-\chi\right\|^2+\tfrac14\sum_{i\in S}\ell_{i,X_i}.
$$

Indeed the cross terms use the product of two effects on the common memory, while each flag squared is itself. Let a bar denote uniform site average, $E_i$ marginal expectation, $\mu_i=E_i u_{i,X}$, $\ell=\overline{E_i\ell_{i,X}}$, $B=\overline{\|\mu_i-\chi/3\|^2}$. Jensen conditional on the triple gives

$$
\epsilon\ge9\|\bar\mu-\chi/3\|^2+3\gamma\overline{\|\mu_i-\bar\mu\|^2}+3\ell/4
\ge 3\gamma B+3\ell/4 .
$$

In the middle term every pair of distinct centered vectors has mean inner product equal to minus the mean squared norm divided by $m-1$. This accounts for sampling without replacement.

For independent $X,Y$ from the **same** site's marginal, let $D=\overline{E_i\|u_X-u_Y\|^2}$ and $t=EN/3$. Expanding twice the variance and using $|N-1|\le(N-1)^2$ on integer counts gives

$$
D=4/9+(2/3)(t-1/3)-\ell/2-2B
\ge 4/9-\left(2/9+2/(3\gamma)\right)\epsilon .
$$

Here $\ell/2+2B\le2\epsilon/(3\gamma)$ uses the joint bound above.

## How much can one mark change a response?

Reflect $\phi(x)\otimes\chi$ by the unitary $2P-I$. Its component along the mark is $\phi(x)\otimes r_x$ and the orthogonal remainder has norm $\sqrt{\ell_x}$. The reflected inner product is unchanged. Replacing its two vectors one at a time by these components gives, with $\alpha=|\langle\phi(x),\phi(y)\rangle|$,

$$
\alpha|1-\langle r_x,r_y\rangle|\le\sqrt{\ell_x}+\sqrt{\ell_y},
\qquad \alpha\|u_x-u_y\|^2\le(\sqrt{\ell_x}+\sqrt{\ell_y})/2.
$$

The second step uses $\|r_x\|,\|r_y\|\le1$. Put $d=s|x-y|$. Concavity of cosine on the quarter-circle gives $\alpha\ge(1-d)_+$. Since $1-d^2\le2\alpha$ and $\|u_x-u_y\|\le1$, splitting the square with coefficients $d^2$ and $1-d^2$ gives

$$
\|u_x-u_y\|^2\le d^2+\sqrt{\ell_x}+\sqrt{\ell_y}.
$$

Averaging uses $\overline{E_i(X-Y)^2}=2(Q/3-1/9)=4R/9$ and $2\sqrt{\ell}\le4\sqrt{\epsilon/3}$. Comparison with the lower bound on $D$ proves the claim.

## Equality, identity and failure cases

$1/3\le Q\le1$, so perfect reporting requires $s\ge1$. At $s=1$ equality forces $Q=1$. Each launch then has one unit fraction. Each site receives it with probability $1/3$. Since $B=\ell=0$, we have $2u_0+u_1=\chi$ and $\|u_b\|^2=\langle\chi,u_b\rangle$ for both endpoints. Thus $\|u_1\|^2=\|\chi-2u_0\|^2=1$, giving $u_1=\chi$ and $u_0=0$. Only the recipient reports. The reflection inequality forces orthogonal endpoints. The speed bound on every subinterval and the triangle inequality force a shortest ray arc at constant speed. The choice among such arcs remains free.

For every $s\ge1$, put $v=1/s$, $h=(1+2v)/3$, $l=(1-v)/3$. Randomly permute $(h,l,l)$, use the real qubit $(\cos\theta,\sin\theta)$ with $\theta=s\pi(x-l)/2$ and read the second coordinate by projection. Exactly one report occurs and $R=v^2$. Clamping $\theta$ between zero and $\pi/2$ leaves these records unchanged. Thus a bound only on integrated path length also allows a split. Access to the unencoded scalar or a label of the favored site evades the mark premise. Three fixed sites alone can preassign a single lamp. A coherent one-photon superposition need not have any classical division with product marks.

For a calibrated peak $V$ perfect records require $A\ge\pi/(2V)$. Changing $A$ and inversely scaling $V$ leaves every test here invariant. The result supplies neither an absolute action quantum nor a reason why a particular outcome occurs.
