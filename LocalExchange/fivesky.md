# 69Y · How flat can four hidden modes look?

[Index](README.md) · [Prior work and test design](fivesky-protocol.md) · [Program](fivesky.py) · [Data](fivesky-data.csv) · [Grids](fivesky-grid.csv) · [Nodes](fivesky-nodes.csv) · [Extrema](fivesky-opt.csv) · [Checks](fivesky-checks.csv) · [Trials](fivesky-trials.csv) · [Replay](README.md#replay)

**How evenly can a receiver reverse circular light if it has only four ways to carry the reversed output?** For a fixed set of dipole tensors the best possible pattern still has **5.513% root-mean-square variation** relative to its mean. Five amplitudes can do it perfectly. A device free to change its coupling with direction can do it with two.

Here a way means a mutually orthogonal amplitude contributing to the same visible report. It can label optical modes, states of the apparatus or a purification of classical randomness. It need not be a separately readable detector. The number five describes a span, with no implied five-valued outcome.

![The best four modes leave a visible ripple. Simply removing one of five modes does considerably worse](fivesky.png)

## The physical distinction

[69X](compassring.md) gives the reversed amplitude in each unresolved mode as $u^t C_h u$. In any real orthonormal basis of symmetric traceless matrices the tensor $u\otimes u$ has five complex components forming a unit vector v. The trace vanishes since $u^tu=0$. Collecting the rows gives $b(n)=A v(n)$ and the entire reversed wave is $\bar u(n)\otimes b(n)$. Changing the local phase of u by $\alpha$ multiplies b by $e^{2i\alpha}$, so the full field has the correct input phase.

The [input line](skyturn.md) has Chern number $-2$ and the reversed line $+2$. For nonvanishing reversed power, the hidden line must therefore have number $-4$ by addition of transition phases. One fixed hidden amplitude is impossible. But two suffice with other angular laws. In a northern frame put $c=\cos(\theta/2)$, $s=\sin(\theta/2)$ and normalize $(c^4,e^{4i\phi}s^4)$ to length one. Multiplication by $e^{-4i\phi}$ gives a regular southern frame. The varying normalization takes it outside the fixed-tensor model. Without that normalization the same two rows still work everywhere, at varying gain.

Within the model, exact uniform intensity $r(n)=\|b(n)\|^2=\mu>0$ forces $A^\dagger A=\mu I_5$ by [spin tomography](fivesky-protocol.md). Thus a fixed isometry takes the spin-two sphere to the hidden state. In particular its normalized overlap magnitude at separation $\beta$ is $\cos^4(\beta/2)$, the square of the incident one. This predicts a specific record of direction even when the only observed output is reversed light.

## A sharp tolerance for an imperfect scan

Use uniform spherical averages. Put $B=A^\dagger A/\mu$ for $\mu=\mathbb E r>0$, $D=B-I$ and $V_n=v(n)v(n)^\dagger$. Then $\operatorname{tr} B=5$ since $\mathbb E V_n=I/5$. With the Hilbert–Schmidt inner product define
$$
\mathcal F X=\mathbb E V_n\,\operatorname{tr}(V_n X),\qquad
\sigma^2=\mathbb E (r/\mu-1)^2=\langle D,\mathcal F D\rangle.
$$
The result is
$$
\boxed{\|B-I\|_{\rm op}\le\sqrt{329}\,\sigma,\qquad
\operatorname{rank} B<5\ \Longrightarrow\ \sigma\ge 1/\sqrt{329}.}
$$

**Frame.** The [known spectrum](fivesky-protocol.md) on the angular ranks $l=0,1,2,3,4$ is
$$
f_l=\frac{(4!)^2}{(4-l)!(5+l)!}=
(1/5,\ 2/15,\ 2/35,\ 1/70,\ 1/630)_l .
$$
To check it, the analysis map $X\mapsto\operatorname{tr}V_nX$ times its adjoint has kernel $[(1+n\cdot m)/2]^4$. Integrating this polynomial against each Legendre polynomial with measure $dz/2$ gives the displayed eigenvalues by integration by parts. The multiplicities $2l+1$ sum to 25. These are exactly the mutually inequivalent spin sectors of the conjugation action on spin-two matrices. The smallest eigenvalue alone and $\operatorname{tr}B^2\ge25/4$ for rank at most four would give only $1/\sqrt{504}$.

**Missing mode.** For any unit w put $P=ww^\dagger-I/5$. Cauchy–Schwarz gives
$$
|w^\dagger D w|^2\le \sigma^2\langle P,\mathcal F^{-1}P\rangle .
$$
The key is to bound the last factor on actual pure projectors. Let $a=|w^tw|^2$ in the real Cartesian tensor basis and $b=\sum_j|w^\dagger J_jw|^2$ with dimensionless spin-two generators. Let $p_l$ be the squared norm of the l component of $ww^\dagger$. Then
$$
p_0=1/5,\quad p_1=b/10,\quad p_1+p_3=(1-a)/2,\quad
p_2=(4a+b)/14,\qquad \sum p_l=1 .
$$
Indeed the generators span rank one with squared Frobenius norm $\operatorname{tr}J_j^2=10$. The antisymmetric part has squared norm $(1-a)/2$ and consists of odd ranks by the exchange parity $(-1)^{4-l}$ of two spin-two factors. Finally
$$
\sum_l l(l+1)p_l=\sum_j\|[J_j,ww^\dagger]\|_{\rm F}^2=12-2b
$$
by $\sum J_j^2=6I$. Solving yields the stated $p_2$. Substitution gives
$$
\langle P,\mathcal F^{-1}P\rangle=\sum_{l=1}^4 p_l/f_l
=224+105a-50b\le329 .
$$
Every real w attains 329 since the generators are imaginary antisymmetric. Taking the supremum proves the operator bound. A null mode has $w^\dagger D w=-1$.

**Equality.** For a real w choose $B=I-\mathcal F^{-1}P/329$. Trace is five. Pairing with any unit test projector and using Cauchy–Schwarz in the inverse frame shows that every expectation of the subtracted term is at most one. Thus B is positive with w in its kernel and $\sigma^2=1/329$. For missing spin component zero the diagonal weights in order $2,1,0,-1,-2$ are
$$
(80,155,0,155,80)/94 .
$$
They sum to five and can be checked with the five binomial probabilities $\binom4k c^{8-2k}s^{2k}$. This example fits within unit probability at mean .60 by the largest weight. The result is independent of the units of action.

## A finite experiment

Each intensity is a polynomial of degree at most four on the sphere since $V_n$ uses two circular projectors. Its squared difference from a constant has degree at most eight. Nine equal azimuths remove every nonconstant Fourier component and five Gauss–Legendre nodes integrate the remaining polar polynomial exactly. Use [these 45 directions and normalized weights](fivesky-nodes.csv). Eight poorly chosen directions admit a singular response with exactly flat samples.

At target $r_*=.60$ a singular model obeys
$$
\mathbb E(r-r_*)^2\ge(\mu-r_*)^2+\mu^2/329\ge r_*^2/330 .
$$
This also covers zero gain. At each node make 50,000 independent launches. Count every reversed report and include every miss in the denominator. Randomize order. Independently calibrate direction, flux, polarizer leakage, pointing, acceptance and dark reports so their joint effect is at most .003 per node. With simultaneous sampling error .012 the total rms error is at most .015. Reject the joint null of fixed tensors and at most four amplitudes if the observed rms distance to .60 is below .017. The null distance is at least .03302. A truly flat .60 response has zero distance. Either decision error is bounded by $90\exp[-2(50000)(.012)^2]<.000051$ by Hoeffding and a union bound. The cost is 2.25 million launches. Unknown drift invalidates this guarantee.

[Simulation](fivesky.py) used seed 69025. Independent spinor and Cartesian frames agree, 45 and 180 nodes reproduce the spectrum to $2\times10^{-16}$, and 2,400 test vectors verify the inverse identity within $5\times10^{-12}$. Eight direct optimizations over four arbitrary complex columns reached .055131784642. Simply dropping the middle mode gives .16366. An initial numerical rank check counted a $3.3\times10^{-15}$ rounding residue as nonzero. The recorded check uses the predeclared $10^{-9}$ tolerance. [20,000 simulated batches](fivesky-trials.csv) per case check sampling, with the probability guarantee coming from the bound.

**Decision.** The integer four in the phase winding, five amplitude coordinates and one visible report have different origins. The conditional record law and the finite tolerance survive. A topological derivation of five from flat intensity alone fails. Neither the need to keep a persistent record nor a minimum action per detection follows.
