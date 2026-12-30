# The minimax sign measurement for a whole sphere

[Reader](allaxes.md) · [Checks](allaxes-check.md) · [Literature and protocol](allaxes-protocol.md)

Keep the [50X input](signspace-proof.md) $(R\pm u)/\sqrt2$ with a fair sign. Use $d$ signal modes with real directions ($D=d$) or arbitrary complex directions ($D=2d$), in either case a real unit sphere of dimension $D-1$. The sign is relative to $R$, so $u$ and $-u$ correspond to the same axis with reversed labels. Receiver measurements may be complex in both problems. Define
$$c_D=\mathbb E|x_1|=\frac{\Gamma(D/2)}{\sqrt\pi\,\Gamma((D+1)/2)}$$
for uniform unit $x\in\mathbb R^D$. This follows by the beta integral for $x_1^2$, with $c_1=1$ separately.

### Ceiling

For a measurement element block-decomposed as $\begin{pmatrix}a&z^\dagger\\ z&B\end{pmatrix}$ the difference in its probabilities for the two signs is $2\Re(z^\dagger u)$. Given $u$ after recording the outcome, choose the more likely sign. The full success is
$$P(u)=\tfrac12+\tfrac12\sum_{\rm outcomes}|\Re(z^\dagger u)|.$$
For continuous outcomes take the matrix density relative to the trace measure and integrate. The uniform-direction mean of each absolute term is at most $c_D\|z\|$, with $\Re z$ sufficient for real inputs. Positivity gives $\|z\|^2\le a\operatorname{Tr}B$. Completeness gives $\sum a=1,\sum\operatorname{Tr}B=d$. Thus Cauchy–Schwarz bounds the average, hence the worst direction, by
$$P_d=\tfrac12(1+\sqrt d\,c_D).$$

### Construction

Draw a real orthogonal or complex unitary Haar basis $v_j$ of the signal. Record the basis and the outcome $(j,b)$, $b=\pm1$, with measurement rows
$$\left(\langle R|/\sqrt d+b\langle v_j|\right)/\sqrt2.$$
They form an isometry. Split the reference equally and interfere each piece with one signal projection. Use $2d$ outputs and $d-1$ blank inputs in addition to the reference and signals. For a known basis, report $b\,\operatorname{sgn}\Re\langle v_j|u\rangle$, breaking zero ties arbitrarily. The success averaged over signs is
$$\tfrac12+\frac1{2\sqrt d}\sum_j|\Re\langle v_j|u\rangle|.$$
Each mean absolute projection is $c_D$ for every fixed $u$. Thus the ceiling is attained for the uniform prior and minimax task. Access to the setting record is assumed, with no claim that its continuous precision is free.

The infimum over **finite** direction priors of the optimum is also $P_d$. The strategy guarantees it. Approximate the uniform measure by a partition with maximum Euclidean radius $\delta$, replacing each cell by one representative of the same weight. For every fixed measurement the formula for $P(u)$ is Lipschitz with constant at most $\sqrt d/2$ by the same norm bound. Optimizing cannot increase the approximation error beyond $\sqrt d\,\delta/2$. For large $d$, the gamma ratio gives limiting scores $(1+\sqrt{2/\pi})/2$ and $(1+1/\sqrt\pi)/2$ respectively.

### Equally spaced real lines

For $m\ge2$ take uniform axes at angles $j\pi/m$. The largest norm of $d_s=\sum s_j u_j/m$ occurs by choosing signs of projections on some line. Indeed maximize over a common unit projection and signs in either order. The selected vectors form $m$ consecutive vertices of a regular $2m$-gon, with arbitrary choices at a perpendicular endpoint. The geometric sum gives radius $r_m=1/[m\sin(\pi/(2m))]$, the [known planar factor](allaxes-protocol.md). In 50X, $t\le\sqrt{2\operatorname{Tr}Q}\le\sqrt2\,r_m$. The full rotation orbit of a maximal sum has $Q=r_m^2 I/2$ and attains the bound. Hence $P=(1+\sqrt2\,r_m)/2$. The extra $\sqrt2$ comes from two real signal modes and a reference. The limit is $1/2+\sqrt2/\pi$. For a **single complex mode** over those phases, the trace factor is one and the limit is $1/2+1/\pi$.
