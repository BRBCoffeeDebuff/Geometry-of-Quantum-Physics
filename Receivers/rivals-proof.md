# 32I · A deficit bound independent of the coherence amplitude

[Reader's note](rivals.md) · [Screen](rivals-protocol.md) · [Design](rivals-design.md) · [Independent propagation](rivals.py)

## Normalize a possible hidden matrix

Use [the same classical model](mixed-proof.md). Each launch has a positive trace-one coherency matrix $G$ and a single unit to be assigned to a largest diagonal entry after an independent lossless analyzer. The choice among largest entries may depend on the entire analyzer. For a photon entering in A the measured probabilities before detection losses are the moduli squared of the first column.

In an exact representation of all those probabilities the transverse restriction of $D=G-I/3$ must be negative semidefinite almost surely, by the open forbidden-win argument in [32H](mixed-proof.md#why-the-restriction-matters). Thus $a=D_{AA}\ge0$. If $a=0$, only the A-to-transverse links can remain. A nonzero link would yield a strict win of the weak output in a suitable two-mode rotation for any small positive amplitude. More precisely, after an independent uniform choice of the transverse direction the real part of its link is positive with probability half, the other active score is its negative and the third is zero. An atom of mass $w$ on this class therefore gives at least $w/2$ weak wins at every small amplitude. This is incompatible with a probability tending to zero. The zero matrix $D$ itself allows arbitrary programming and is excluded explicitly.

Divide by $a>0$. In the random transverse frame write
$$
H=\frac{D}{a}=\begin{pmatrix}1&\bar d_B&\bar d_C\\ d_B&-k&-z\\d_C&-\bar z&-(1-k)\end{pmatrix},
\qquad K=\begin{pmatrix}k&z\\\bar z&1-k\end{pmatrix}.
$$

Assume $K\ge\kappa I$ for $0<\kappa\le1/2$, so $k\in[\kappa,1-\kappa]$ and $2|z|\le1-2\kappa$. The optical score error per exit in units of $a$ is at most $\epsilon$. This means a normalized physical energy error at most $a\epsilon$. There is no imposed upper bound on $R=\sqrt{|d_B|^2+|d_C|^2}$. The proof works on a pulse-by-pulse admitted set without assuming any dark-port data on the other pulses.

## Two optical choices

Both groups draw a Haar frame in the two-dimensional complex transverse plane. The weak target amplitude is $h\in(0,1/\sqrt2)$, $g=\sqrt{1-h^2}$. Its output is $hA+gB$ and score
$$
m=h^2-g^2 k+2hg\operatorname{Re}d_B .
$$
The pair $gA-hB,C$ then undergoes an independent Haar two-mode mixer. In the binary group use input amplitude $\sqrt q$ with $0<q<1/2$, omit the second mixer, and use the same distribution of first frames. Define
$$
L=\frac{g^2\kappa-h^2-[4\epsilon+h(1-2\kappa)]/3}{2hg},\qquad
B_0=\frac{(1-2q)(2-\kappa)+2\epsilon}{4\sqrt{q(1-q)}} .
$$

**Claim.** If $L\ge B_0>0$, the probability $t$ of a possible weak win is at most $3h$ times the probability $b$ of a forced binary win. The claim needs a common pre-switch distribution, plus the stated independence, optical transformation, energy comparison and error bounds. It does not require measurements of two settings on one pulse.

*Binary test.* The marked score minus its mixed competitor is
$4\sqrt{q(1-q)}\operatorname{Re}d_B-(1-2q)(1+k)$.
If $\operatorname{Re}d_B>B_0$ the lead exceeds $2\epsilon$. Their sum is $1-k>0$, and the unused score is $-(1-k)$. To guarantee a lead exceeding $2\epsilon$ over that score too, it suffices that $\epsilon<3\kappa/2$, assumed here and in the numerical test. Indeed the marked score then exceeds $(1-k)/2+\epsilon$.

*Rival mixer.* Let $\Delta$ be the eigenvalue gap of the two remaining scores before mixing, meaning the gap of the corresponding compressed Hermitian matrix. Its trace is $-m$. By the uniform complex two-mode intensity law, the larger rival has score $(-m+\Delta V)/2$ with $V$ uniform on $[0,1]$. A win requires $3m+4\epsilon\ge\Delta V$. The off-diagonal entry gives $\Delta\ge2g|d_C|-h(1-2\kappa)$. Since $V\le1$, even the most favorable error still requires
$$
2g|d_C|V\le6hg(\operatorname{Re}d_B-L).
$$
This avoids dividing by a possibly vanishing spectral gap. If $R=0$ the condition cannot hold. For $R>0$ the event $|d_C|=0$ has probability zero under the random frame.

*Average over the frame.* Write $u=L/R$ and $x=\operatorname{Re}d_B/R$. If $u\ge1$ the target event has zero probability. Otherwise the four real components of the normalized link are uniform on the unit three-sphere. The density of $x$ is $2\sqrt{1-x^2}/\pi$. Conditional on $x$, the remaining three components lie uniformly on a two-sphere of radius $\sqrt{1-x^2}$. Integrating the reciprocal of the length of two components gives
$$
E[R/|d_C|\mid x]=\frac{1}{2\sqrt{1-x^2}}\int_{-1}^1\frac{ds}{\sqrt{1-s^2}}
=\frac{\pi}{2\sqrt{1-x^2}} .
$$
The conditional arc bound may exceed one but is integrable. No independence of $K$ and the link in the new frame is needed. Multiplication cancels the square roots, giving
$$
t(H)\le3h\int_u^1(x-u)\,dx=\tfrac32h(1-u)^2 .
$$
The forced binary probability is at least
$$
M(u)=\int_u^1\frac2\pi\sqrt{1-x^2}\,dx
=\frac{\arccos u-u\sqrt{1-u^2}}\pi\ge\frac12(1-u)^2.
$$
For the last inequality substitute $x=u+(1-u)y$ and use $1-x^2\ge(1-u)^2(1-y^2)$. Therefore $t(H)\le3h b(H)$ and integration proves the claim. Orthogonal changes of coordinates applied to both wave and optical axes preserve these predictions. A setting-dependent distribution breaks the common averaging step.

## Consequences and ways to fail

**Any fixed positive deficit.** Set $\epsilon=0$ and solve $B_0=L$ for $q$. As $h\downarrow0$, $q\sim[(2-\kappa)h/(2\kappa)]^2$. Hence exact photon rates $t=h^2,b=q$ are impossible for sufficiently small $h$, since $3hq=O(h^3)$. Strictly, selected rates obey $t_{\rm selected}\le t$ and $b\le b_{\rm selected}$, so the same comparison holds with selected rates including ties.

If the deficit premise fails on mass $w$, use the trivial upper bound one there. Exact photon rates require
$$
w\ge(h^2-3hq)_+.
$$
The [illustrative scale scan](rivals-scale.csv) takes $h=\kappa^2/4$ with the ideal binary threshold. At $\kappa=.35$ it forces at least .000455 of the ensemble outside that bound. As $\kappa\downarrow0$ this choice gives an asymptotic lower bound equivalent to $\kappa^4/64$. This does **not** force positive mass exactly at zero.

**A separate necessary tail.** In the ideal all-settings problem with no fully isotropic pulses, $0\le k\le1$. For a binary setting choose $(1-2q)/(4\sqrt{q(1-q)})=s>0$, giving $q(s)=(1-2s/\sqrt{1+4s^2})/2$. A selected win requires $R\ge s$, while $R\ge4s$ forces a win for at least the frame fraction $M(1/2)$, apart from null equalities. Thus
$$
M(1/2)\Pr(R\ge4s)\le q(s)\le\Pr(R\ge s).
$$
The tail is bounded above and below by constants times $s^{-2}$ for large $s$. No finite ensemble of nonisotropic matrices works. This ratio can diverge through $a\to0$, with physically bounded energies. It is not a divergent optical signal. The square of this ratio has infinite expectation.

**Zero deficit control.** For $H=\operatorname{diag}(1,0,-1)$ all binary settings with $q<1/2$ lose at the marked port. The weak score is $m=h^2-g^2 x$ with $x$ uniform on $[0,1]$. The remaining compression has determinant $-g^2(1-x)$ and gap $\sqrt{(2+m)^2-8h^2}$. For $0<h\le.25$ the ideal target probability is
$$
\frac3{g^2}\int_0^{h^2}\frac{m\,dm}{\sqrt{(2+m)^2-8h^2}}
\sim\frac34h^4 .
$$
For the stated range the integrand before averaging gives a probability below one. The [closed integral and quadrature](rivals-edge.csv) agree to $10^{-12}$. At .04 direct random propagation found zero ideal wins at both resolutions. The integral is positive. The example proves that the fixed-ratio conclusion can fail at the edge. It cannot reproduce the photon rates.

## One calibrated count comparison

At $\kappa=.35,\epsilon=.001,h=.04,q=.01$, $L=4.28476>B_0=4.06789$. Thus $t\le.12 b$ compared with photon rates .0016 and .01. With independent ready gates, the unconditional sole-hit rates at the marked counters must obey
$$
p_T\le .000020+.12p_B/.95
$$
if the total propagated allowance is .000020 and the conditional sole registration probability on **each** forced binary win is at least .95. The [design](rivals-design.md) specifies one conjunction with independent launch counts. Split the null at $p_T=.00135$. Below it use the target upper binomial tail at 5,977. Above it use the binary lower tail at 10,695 with $p_B\ge(.00135-.000020).95/.12$. The larger [bound](rivals-size.csv) is .000454. At the registered alternative the sum of miss probabilities is below .000049. These are conditional on certified assumptions. Reserve remaining size below .01 for calibration failure.

Independently characterize preparations, unconditional losses, number contamination, recovery, gate width, arm phases, dark events, leakage, modes and pulse-specific contrast as in [32H](mixed-proof.md#detection-and-numerical-checks). The tolerance in score units can be more stringent than an ordinary intensity calibration. Draw continuous angles from audited random numbers or propagate a coupling from ideal Haar orientations to actual settings, requiring all corresponding score changes within tolerance except a bounded fraction. A bound on the error in an average matrix will not suffice. Include exceptional launches and false reports, with binary misses beyond the conditional guarantee multiplied by $.12/.95$, in the .000020 allowance. For perspective, zero false events in 500,000 representative blank trials gives upper probability below .000014 at one-sided failure .001. That alone cannot certify the whole allowance. No actual certification is claimed.

[Propagation](rivals-data.csv) diagonalizes positive optical matrices into incoherent modes and sums output intensities. A second calculation compresses to two dimensions and integrates over rival frames. It tests energy agreement to $10^{-9}$ and uses simultaneous Hoeffding radii over two resolutions, seven cases and four bounded checks, including rival sampling conditional on the first frame. The [cap integration](rivals-cap.csv) is independent quadrature. For [photon patterns](rivals-counts.csv) use the [32G readout](third-proof.md#statistical-comparison). The rival split is uniform given the fixed marked amplitude. Two-point Gauss integration is exact for each pattern probability through two incident photons. Simulated multinomials are checked against simultaneous 99% binomial prediction bands over the four models, two settings and eight patterns. [Counts](rivals-test.csv) check the declared decision. They are not physical measurements.
