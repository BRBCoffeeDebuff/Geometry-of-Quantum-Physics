# 33Z · A smooth curved response with the full time and scale symmetry

[Reader note](bend.md) · [Literature and comparison](bend-protocol.md) · [Code](bend.py)

## 1. A counterexample

Use $x\in L^2(\mathbb R;\mathbb R)$ in action-normalized coordinates. The physical time translation is $R_hx(t)=x(t+h)$. The Doppler action on this label is $B_ax(t)=\sqrt a\,x(at)$, $a>0$. For example, applying a Fourier multiplier of degree $-1/2$ to the field $v_a(t)=av(at)$ gives exactly this transformation. We test this collinear symmetry. We do not assert general spacetime covariance or locality of a preparation.

Let $A=|D|$ and form the weighted depth derivative of the harmonic sheet
$$
Wx(t,s)=2s^{3/2}Ae^{-sA}x(t),\qquad d\mu=dt\,ds/s^2,\quad s>0.
$$
This is a continuous wavelet transform. The following identities follow by Fourier transformation:
$$
\|Wx\|_{L^2(\mu)}^2=\|x\|^2,\qquad
\|Wx\|_\infty\le\|x\|/\sqrt\pi,\qquad
W B_ax(t,s)=Wx(at,as).
$$
Indeed $4\int_0^\infty s\omega^2e^{-2s|\omega|}ds=1$ for $\omega\ne0$. At fixed depth the squared convolution kernel norm is $4s^3\int\omega^2e^{-2s|\omega|}d\omega/(2\pi)=1/\pi$. Translation acts on the first coordinate. Both actions preserve $\mu$.

Use a fixed dimensionless $K=2\pi$ and encode by
$$
Y(x)=f(Wx),\qquad f(q)=\frac1{\sqrt2}\left(q,\frac{\sin Kq}{K},\frac{\cos Kq-1}{K}\right).
$$
This differs crucially from applying $f$ directly to the time trace as in [33T](pulse-proof.md). The coefficient $Wx(t,s)$ has no units of time and stays uniformly small at small input norm. The sinusoidal terms give convergent power series as maps into $L^2(\mu)$ since $\|(Wx)^n\|_2\le\|Wx\|_\infty^{n-1}\|Wx\|_2$. Thus the map is real analytic, and
$$
\|DY_x h\|_2=\|f'(Wx)Wh\|_2=\|h\|.
$$
The derivative is an isometry for **each** base waveform. The chord depends only on the difference of inputs:
$$
F(h)=\|Y(x+h)-Y(x)\|^2=\int c(Wh)\,d\mu,\qquad
c(q)=q^2/2+(1-\cos Kq)/K^2 .
$$
For nonzero $h$, $\|h\|^2/2\le F(h)<\|h\|^2$, with
$$
0\le\|h\|^2-F(h)\le K^2\int(Wh)^4d\mu/24
\le K^2\|h\|^4/(24\pi).
$$
Taylor's remainder bound holds globally. Thus the local calibration is uniform even for compressed weak inputs. The strict inequality holds at every nonzero separation because the circle chord is strictly shorter there on a set of positive measure. No quadratic form has both this tangent and this finite response.

## 2. A single translating ground state

Take the [positive-energy coherent construction](pulse-proof.md#1-construction-on-the-time-axis) of 33T for the $t$ direction with three real components and additional multiplicity $L^2((0,\infty),ds/s^2)$. On the real space, restricting to negative temporal frequencies and multiplying by $\sqrt2$ is real isometric. In this convention $R_h$ acts by $e^{-i\omega h}$ on $\omega>0$. There is no energy-zero eigenvector on the one-particle space. All nonempty sectors have strictly positive summed frequencies almost everywhere. The vacuum is the only energy-zero ray. Smooth pure coherent vectors have pair probability $e^{-F(y-x)}$. Their ray metric is locally the ordinary $L^2$ metric by the expansion above.

The dilation $Z(t,s)\mapsto Z(at,as)$ is a real isometry preserving the sign of temporal frequencies. It therefore descends to a unitary on the one-particle space, and sectorwise on symmetric powers. Its composition with translations has the correct relation $R_h B_a=B_a R_{ah}$ on labels and outputs. This checks phase covariance as well as probabilities. Strong continuity follows first on smooth compactly supported functions, then by density. Restriction to the closed prepared span preserves the clock and vacuum statements.

## 3. The missing energy

For $x$ in the form domain of $A$, the clock mean is the integral of the time-direction fractional energies of the output traces. By the [difference formula](height-checks.md#1-a-pulse-with-no-frequency-cutoff),
$$
E_{\rm bend}=\int_0^\infty\!\frac{ds}{s^2}\frac1{2\pi}
\iint\frac{c(Wx(t,s)-Wx(t',s))}{(t-t')^2}\,dt\,dt'.
$$
Replacing $c(d)$ by $d^2$ gives $(x,Ax)$ since $W$ intertwines time translations isometrically. For each nonzero pulse the inequality is strict. Otherwise almost every scale would give an almost everywhere constant $L^2$ trace and hence zero. This is incompatible with the isometry. Nevertheless the two local speeds in [33U](height-proof.md) are exactly the same as those of the original pulse for all $H^1$ inputs. Both are norms of ordinary waveform derivatives preserved by $DY$. Even imposing the unique ground, all common offsets, the affine time group and analytic local distance matching leaves the energy equality independent.

## 4. Reproducible check on the full half-plane

Use $x(t)=r\,a/[\sqrt{\pi D}(t^2+a^2)]$ with $a=1/(2D)$ and Doppler ratio $D$. Its squared norm is $r^2$. Its wave energy is $Dr^2$ and its squared time and depth speeds are $2D^2r^2$. The transform is
$$
Wx(t,s)=\frac{2r s^{3/2}}{\sqrt{\pi D}}
\frac{(s+a)^2-t^2}{((s+a)^2+t^2)^2}.
$$
Substitute $u=s/(s+a)$ and $t=(s+a)\tan(\theta/2)$. Then
$$
Wx=r\sqrt{2/\pi}\,u^{3/2}\sqrt{1-u}\cos\theta(1+\cos\theta),
\quad
d\mu=\frac{du\,d\theta}{u^2(1-u)(1+\cos\theta)} .
$$
The change of variables removes $D$ in the cost. One quadrature uses the smooth product $(Wx)^2d\mu$ times $c(q)/q^2$. For an independent series expand the cosine through order 48. The $2j$th moment is
$$
(2r^2/\pi)^j\mathrm B(3j-1,j)\,2\pi
\sum_{k=0}^{j-1}{2j-1\choose 2k}{2j+2k\choose j+k}4^{-(j+k)}.
$$
The omitted cost is bounded by $r^2(Kr/\sqrt\pi)^{48}/50!$ using Taylor through degree 49 and the sup bound. This is below $10^{-20}$ for $r\le2$. The energy computation treats the angular trace at each $s$ by both Fourier coefficients and direct differences with the removable diagonal filled, following [33U](height-checks.md#2-two-nonperiodic-checks-and-a-periodic-control). The same scale quadrature is refined separately. The speed column integrates the wavelet time derivative by Parseval. Its depth counterpart uses the analytically identical norm. They are not two independent speed measurements.

[Refinement](bend-refine.csv) at 64 depths and 256 angles agrees to $10^{-8}$ for the independent cost and energy formulas. [Fixed windows](bend-window.csv) need care. At depths .1 to 2 the unit pulse has cost .51680. Rescale the limits inversely with frequency to reproduce it. The broken measure $dt\,ds/s$ instead divides its answer by three when frequencies triple, even with matching coverage. Reinstating all scales is essential to the full ruler.

The construction is a mathematical source model on a continuum of scale channels. It is expensive and employs ordinary coherent-state physics. Its role is to falsify a deduction about symmetry and weak calibration.
