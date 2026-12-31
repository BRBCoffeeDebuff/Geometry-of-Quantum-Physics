# 28H · Exact information and its loss under pair measurements

[Physical comparison and records](boundary.md) · [Reference and protocol](boundary-protocol.md) · [Joint operator](robust-proof.md)

## Amplitude geometry without purity assumptions

Purify any input of the three registers. Group the active labels in chronological order within each occupation pattern and append the purifying system, if any. Let $U_i$ denote its vector for one transfer at i, $V_i$ the vector for two transfers missing i. The U vectors have one active label and the V vectors have two. Their squared norms are the probabilities of those strings. Use $(x,y)=\operatorname{Re}\langle x|y\rangle$ and let F interchange the two internal labels, leaving any purifying system alone. The quantities below require no knowledge of the purification. They also apply if there are coherences between different total numbers, since the readings commute with total number.

Let $D_{ij}$ be the probability of different occupation bits in the pair. Let $z_{ij}$ be the real part of the coherence between $|k0\rangle$ and $|0k\rangle$ summed over active labels k in the two-site marginal. Tracing out the spectator gives

$$
z_{12}=(U_1,U_2)+(V_2,V_1),\quad
z_{23}=(U_2,U_3)+(V_3,V_2),\quad
z_{13}=(U_1,U_3)+(V_3,FV_1).
$$

Only the last move passes an active spectator. Define $Q=(D_{13}+D_{23}-D_{12})/2=\|U_3\|^2+\|V_3\|^2$, since just 001 and 110 contribute. Expanding the [score matrices](robust-proof.md) with $x=1/4$ gives

$$
S=B+\frac{\sqrt3}{2} L,\qquad B=-\frac12-\frac14 D_{12}+\frac14Q+\frac12 z_{12},\qquad
L=(U_1+U_2,U_3)-(V_3,V_1+V_2).
$$

These identities are statements about observable means. They assign no definite history to an individual trial.

## Reconstruction and stability

Choose a real positive r different from one, and let $\kappa=(r+1)/(r-1)$. A phase convention aligning the early alternatives is fixed before measurement. Measure the weight e of $(|k0\rangle-r|0k\rangle)/\sqrt{1+r^2}$ summed over k on pair 1,2, and the antisymmetric weights $a_{12},a_{23}$ of the two-active label spaces of those pairs. All are unconditional. In particular

$$
E=(1+r^2)e=\|U_1-rU_2\|^2+\|V_2-rV_1\|^2
=P_{10}^{12}+r^2 P_{01}^{12}-2r z_{12}.
$$

The alignment error can thus also be calculated from ideal pair data. A dedicated dark output is useful for its finite-sample precision. Set $A=U_1-rU_2$ and $C=V_2-rV_1$. Direct expansion yields

$$
L-\kappa(z_{13}-z_{23})=(1-\kappa)[(A,U_3)-(V_3,C)]-\kappa(V_3,(F-I)V_1).
$$

The first bracket is bounded by $\sqrt{EQ}$. Write $P_-=(I-F)/2$. Since $\|P_- V_3\|^2\le a_{12}$ and $\|P_- V_1\|^2\le a_{23}$, the last inner product has modulus at most $2\sqrt{a_{12}a_{23}}$. Triple-transfer contributions to the measured weights are nonnegative. Hence

$$
\boxed{\quad |S-\widehat S|\le\frac{\sqrt3}{2}
\left(|1-\kappa|\sqrt{EQ}+2|\kappa|\sqrt{a_{12}a_{23}}\right),\quad
\widehat S=B+\frac{\sqrt3}{2}\kappa(z_{13}-z_{23}).\quad}
$$

If only the first exchange check is available, substitute $P^{23}_{11}$ for $a_{23}$. At $e=a_{12}=0$ even that estimate is exact. In the one-label model the exchange error is identically zero. The chosen ideal pulses have $r=1.5597898\ldots$ by the early amplitude ratio in [28E](train.md). Each V vector carries a symmetric label tensor. The recipe therefore works on that state.

The simple geometry behind the denominator is a two-by-two linear system. With exact checks put $u=(U_2,U_3)$ and $v=(V_3,V_1)$. Then $z_{13}=ru+v$ and $z_{23}=u+rv$. Their sum fixes $u+v$, while their difference scales $u-v$ by $r-1$. The desired interference uses $(1+r)(u-v)$. At equal early weights that direction is lost.

## Full compatible interval for the recorded example

Retain all eight string probabilities and the complex hopping fringes of the selected state, without checking exchange symmetry. Write the norms of the U vectors as $s_1,s_2,s_3$ and those of the V vectors as $d_1,d_2,d_3$. All are positive here. The observed early alignment enforces $U_1=rU_2,\ V_2=rV_1$. Introduce unit vectors by $U_1=s_1 u,\ U_2=s_2u,\ U_3=s_3 f,\ V_1=d_1w,\ V_2=d_2 w,\ V_3=d_3 g$.

For the original data the normalized real single overlap is 1 and both normalized double overlaps are −1. Any alternative must therefore satisfy

$$
(u,f)=1-\delta,\quad (g,w)=-1+\delta R_2,\quad (g,Fw)=-1+\delta R_1,
\qquad R_i=\frac{s_i s_3}{d_i d_3}.
$$

Cauchy–Schwarz gives $0\le\delta\le2/\max(1,R_1,R_2)$. This is also sufficient for at least two active labels. Use two orthogonal single-label vectors to realize $(u,f)$. Let $a=-1+\delta R_2$, $b=-1+\delta R_1$, $\alpha=(a+b)/2$, $\beta=(a-b)/2$. Choose two orthogonal real unit symmetric vectors $e_+,f_+$ and a unit antisymmetric vector $e_-$. Put $t=\sqrt{1-|\beta|}$ and

$$
w=t e_+ +\sqrt{|\beta|}\,e_-,\qquad
g=\frac{\alpha}{t} e_+
+\operatorname{sgn}(\beta)\sqrt{|\beta|}\,e_-+
\sqrt{t^2-\alpha^2/t^2}\, f_+ .
$$

Because $|\alpha|+|\beta|\le1$ this is well defined. If $t=0$ take the two vectors along the antisymmetric direction with the required relative sign. The construction is real, matching the zero imaginary parts of the measured fringes as well. Combine each sector coherently, then mix the sectors including the unchanged zero- and three-transfer probabilities. This produces a positive normalized state.

The resulting score is exactly

$$
S(\delta)=S(0)-\frac{\sqrt3}{2}\delta
\left[(s_1+s_2)s_3+R_2(d_1+d_2)d_3\right].
$$

This proves sharpness of the quoted range, with $R_1=1.957866,\ R_2=.804731$ rounded. At $\delta=1/2$ the score is negative despite the same complete count law and pair fringes. The alternatives are compatible states, not claimed outputs of a known symmetric Hamiltonian. Assuming that Hamiltonian would remove precisely the ambiguity being tested.

## A failure even with complete pair density matrices

Use one fixed active label. Take the equally weighted mixture of

$$
|\psi_1\rangle=(|100\rangle+|010\rangle+|001\rangle)/\sqrt3,\qquad
|\psi_2\rangle=(|011\rangle+|101\rangle-|110\rangle)/\sqrt3.
$$

On the third register dephase the off-diagonal by a real factor $c\in[-1,1]$, equivalently mix identity and a sign flip with probabilities $(1+c)/2$ and $(1-c)/2$. All pair matrices are independent of c. The entries joining the last site to an earlier site cancel between the two sectors. Pair 1,2 is unaffected by the local channel. The score is

$$
S(c)=-5/12+c/\sqrt3 .
$$

At $c=1$ the score is positive. At $c=0$ the state is block diagonal in the last bit, an explicit mixture product across $3|12$. Even measuring every pair observable on separate copies cannot universally certify which case holds. The compatible score range for these full marginal data is exactly this interval. The first pair forces $U_1=U_2$ and $V_1=V_2$, and its double-occupied part uses a fixed label. The remaining pair probabilities and no support on other labels reduce the problem to that one label. In detail, pair data leave the three single-string probabilities equal to a common p and the double-string probabilities equal to $1/3-p$ by the three pair difference constraints and diagonal marginals. Normalization forces the empty and triple weights to vanish, and then $p=1/6$. Each of the four relevant overlaps consequently has modulus at most $1/6$. The two endpoints attain the bounds.

Finally change the single and hole amplitudes to $(r,1,1)$ and $(1,r,-1)$ with common divisor $\sqrt{2r^2+4}$ before adding the two unnormalized projectors. The maximum change of any pair entry between $c=1$ and $c=0$ is $|r-1|/(2r^2+4)$ while the score changes by $\sqrt3(r+1)/(2r^2+4)$. This rules out a uniformly stable reconstruction across the balanced point. The calculation uses no hidden clocks, postselection or deletion of ties.
