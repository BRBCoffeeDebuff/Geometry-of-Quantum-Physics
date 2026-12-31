# 35A · Exact cost of phase correction for a vacuum and three coherent records

[Physical picture and proposed instrument](silence.md) · [Published precedents](silence-protocol.md) · [Later four-label result](silence-search.md)

## From the light wave to the receiver

The incident path state is unknown. Assume a controlled isometry $|j\rangle\mapsto|j\rangle|u_j\rangle$ with no further inaccessible systems. Fix phases by the controlled operation. The pointer Gram matrix is $G_{jk}=\langle u_j|u_k\rangle$. Tracing the light multiplies the path density entry $jk$ by $G_{kj}$. Access to a pure pointer, a phase reference, arbitrary measurements of the pointer and phase corrections on the paths are allowed. Access to a coherent inverse on the joint system is excluded.

Let $1-c$ be the common conditional probability of a correct unambiguous report. Refining the measurement into rows gives an array $B$ of outcome amplitudes with $B^\dagger B=G$. A conclusive row has support on just one column, so such rows contribute $(1-c)I$. Conversely any factorization defines an isometry from the span of the four pointer states to the four corresponding columns of $B$, because it preserves all inner products and null relations. Enlarge the readout space if necessary and measure its coordinate. With no further restriction the largest success is $\lambda_{\min}(G)$ by positivity of the remainder. This is the known equal-efficiency result.

On any inconclusive message, exact restoration of **every** input by phase corrections means that the corresponding amplitudes have the same modulus on all labels. This follows even for an initially coarse message. After correction every Kraus summand must take every pure vector into its own ray, hence each corrected Kraus operator is scalar by linearity. Thus the additional requirement is exactly

$$
 G-(1-c)I=\sum_\ell w_\ell v_\ell^\dagger v_\ell,\qquad
 w_\ell\ge0,\quad \sum_\ell w_\ell=c,\quad |v_{\ell j}|=1. \tag{1}
$$

Here $v_\ell$ is a row. The silent message $\ell$ carries no path information. Apply the conjugate phases to the paths. This works also for paths entangled with another system. The decomposition criterion is the established phase-mixture condition for the residual Schur channel. Classical random phases can also account for the diagonal term alone by independent uniform phases. Thus if (1) fails at $c=1$ it must fail at all smaller physical $c$.

## The exact answer

Use the vacuum and three labels $\alpha_j=\sqrt{A}\exp(2\pi i(j-1)/3)$ for $j=1,2,3$ in one normalized mode. The positive-wave space may have more modes. Under [34J's hypotheses](../RayGeometry/budget-proof.md) or conventional coherent-state preparation the pointer overlap is

$$
 G_{jk}=\exp[-\|\alpha_j-\alpha_k\|^2/2+i\,\operatorname{Im}\langle\alpha_j,\alpha_k\rangle].
$$

Here $A$ is action divided by the chosen action unit. For a single frequency $\omega$ the mean energy above vacuum is $A\hbar\omega$ when that unit is $\hbar$. The controlled source supplies it. The difference norm is the [minimum sheet cost](../ActionScale/boundary.md) in the corresponding normalization. The phase is signed and cannot be recovered from that norm alone by definition.

Write the three equal spoke entries $G_{0j}=a$ and the three directed ring entries $G_{12}=G_{23}=G_{31}=x+iy$. Then

$$
 a=e^{-A/2},\quad x+iy=e^{-3A/2+i\sqrt3 A/2},\qquad d=a-x .
$$

For $A>0$ set

$$
 c_0=\max\{\sqrt{x^2+3a^2}-x,\ x+\sqrt3|y|\},\qquad
 c_1=a+\tfrac12(d+y^2/d),\qquad c_*=\max(c_0,c_1). \tag{2}
$$

**Result.** Reporting alone requires at least silent fraction $c_0$. Reporting with exact recovery requires at least $c_*$ and achieves it when $c_*\le1$. If $c_*>1$ no such reader exists. At $A=0$ the wave is undisturbed, $c_*=c_0=1$. The result also applies to arbitrary pointer sets with this Gram symmetry, $a>0$, $d>0$, and $|y|\le\sqrt3 d$. The coherent triple satisfies the last condition since

$$
 \cos(\sqrt3 A/2)+|\sin(\sqrt3 A/2)|/\sqrt3\le 1+A/2\le e^A .
$$

On the two nonconstant Fourier components of the outer triple the residual eigenvalues are $c-x\pm\sqrt3 y$. The central and constant components give a two-by-two block with diagonal $c,c+2x$ and coupling $\sqrt3a$. This proves the condition $c\ge c_0$.

## A bound on a single set of phase instructions

For now take a single row $(1,z_1,z_2,z_3)$ of unit moduli after removing its overall phase. Put

$$
 u=\operatorname{Re}(z_1+z_2+z_3)/3,\quad
 r=|z_1+z_2+z_3|/3,\quad
 X+iY=(\bar z_1z_2+\bar z_2z_3+\bar z_3z_1)/3 .
$$

Then $u\le r$, $X=(3r^2-1)/2$. We need the following area bound,

$$
 Y^2\le(r-X)(2+X-3r)
      =\tfrac34(1-r)^3(1+3r). \tag{3}
$$

To prove it write the three phase increments as angles summing to zero modulo $2\pi$. At fixed sum of cosines, maximize or minimize the sum of sines on this compact torus. At a regular extremum all three angles solve the same equation $\cos\theta+\lambda\sin\theta=\mu$, with at most two distinct solutions modulo a turn. At a constraint singularity the three sines are equal, again giving at most two distinct angles. Two increments thus coincide. Call them $\theta,\theta$, with third $-2\theta$. Then $r=|1+2\cos\theta|/3$ and $Y=2\sin\theta(1-\cos\theta)/3$. Substitution gives equality on the positive branch of $1+2\cos\theta$. The other branch replaces $r$ by $-r$ on the right, reducing the bound by $12r^3$. This proves (3), including the degenerate endpoints.

For any $|t|\le\sqrt3$,

$$
 \frac{3-t^2}{2}u+\frac{t^2-1}{2}X+tY\le1. \tag{4}
$$

Replace $u$ by $r$, which has nonnegative coefficient. Twice the slack becomes $(2+X-3r)+(r-X)t^2-2tY$, nonnegative by (3) since both constant and quadratic coefficients are nonnegative. The case $t=1$ is [the published cut](silence-protocol.md) up to conjugation. Sum (4) with the weights in (1) and choose $t=y/d$. This proves $c\ge c_1$. It is stronger than the earlier $a+|y|$ by $(d-|y|)^2/(2d)$.

## An explicit matching instrument

Set $c=c_*$. The pair $a,d$ is positive. We have

$$
 a+d/2\le c\le a+2d .
$$

The first bound follows from $c_1$, the second from $|y|\le\sqrt3d$ for $c_1$ and the ring bound. For the central block use $\sqrt{x^2+3a^2}\le3a-x$ since $x\le a$. Define

$$
 k=\frac{d}{c-a}-1,\quad \theta=\arccos k,\quad
 r=\frac{1+2k}{3},\quad q=\frac{c-a}{1-r}.
$$

Thus $-1/2\le k\le1$. The case $k=1$ would give $c=a+d/2$ and $c^2+2cx-3a^2=-3d^2/4<0$, impossible. We have $0<q\le c$ since $c^2+2cx\ge3a^2$. Use a constant row of weight $c-q$. Use the three cyclic permutations of the last three entries in

$$
 (1,e^{-i\theta},1,e^{i\theta})
$$

and their conjugates for the rest. Split weight $q$ between orientations in proportions $(1\pm y/[(c-a)\sin\theta])/2$, uniform within each orientation. These are admissible since $(c-a)^2\sin^2\theta=2(c-a)d-d^2\ge y^2$.

The spoke average is $c-q+qr=a$. For the triplet the real ring average is $X=(3r^2-1)/2$ and $r-X=(1-r)(1+k)$. Hence the mixed real ring is $a-q(1-r)(1+k)=x$. The imaginary ring of the positive triplet is $(1-r)\sin\theta$, giving the desired $y$ after mixing. This constructs (1), with at most seven silent messages. We do not claim minimal message count. [A recent general manuscript](silence-search.md) states that four suffice. The direct construction requires no result from that manuscript.

## Checks and physical limitations

[Solver](silence.py) · [Cases](silence-data.csv) · [Plot](silence_plot.py) · [Scan](silence-curve.csv) · [Crossings](silence-crossings.csv) · [Design](silence-test.csv)

* [Number-basis propagation](silence-grid.csv) constructs coherent columns recursively through 96 levels and tests the plus analyzers directly. The wavevectors in the two alternatives at detector plus add as $(u_j+u_k)/2$ on spokes and $(u_j-i u_k)/2$ on rings. The average is $P_+=1/2+(a+y)/4$. The $t=1$ bound gives $P_+\le.75$ for a recoverable model. The primary effect is .00753490. For independent binary trials use $\exp[-2n(.00753490/2-.001)^2]$ with the unrounded gap in the code. All six pairs enter a single randomized score.
* [Explicit silent rows](silence-reader.csv) give weights and angles in radians. Each conclusive amplitude is $\sqrt{1-c}$ on its own input. A full-rank inverse failed on the zero-action control because all states coincide. The corrected solver works on the occupied singular subspace, checks the isometry, and tests 32 random inputs per feasible setting. It also displaces the whole constellation and undoes the induced phases. The action scan reconstructs the diagonal-adjusted Gram matrix at 2,401 settings to $10^{-10}$, including formal matrices with $c>1$ which cannot be physical readers.
* [Random phase search](silence-search.csv) tests 100,000 rows at eight coefficients and exact contacts, seed 350011 shared with the receiver checks. [Independent minor criterion](silence-independent.csv) from the later search agrees on all 88 regular comparisons. These are tests of formulas, not experimental trials.
* [Controls](silence-controls.csv) remove vacuum from the list. Fourier diagonalization of the ring gives a mixture of phase rows after subtracting the minimum eigenvalue. Any three-path dephasing with unit diagonal permits such feedback by existing results. For real collinear labels the original matrix itself is the average of phase rows with entries $\exp(iZ\alpha_j)$ for one real standard normal $Z$. Gaussian quadrature checks recovery with no path reports. Reversing the ring order changes $y$ to $-y$ and leaves (2) invariant.
* At small positive action $c_1=1+3A/8+O(A^2)$. At large action both lower bounds vanish. The displayed numerical crossings are roots within the listed brackets, without any global root-count claim. A calibrated joint unitary on path and light could always undo their interaction. The proof restricts the direction and type of communication from the reader. It yields neither an absolute irreversibility law nor a theory of individual outcomes.
