# What geometry has to supply before an outcome can be chosen

Research note 04 · 26 December 2026 · Exploratory mathematics and numerical checks

Kadri's rule takes a list of forward weights and selects a record [1]. Assume that part works. **Where do the weights come from, and what information disappears when we keep only the weights?**

One answer starts with real vectors, ordinary orthogonal projection and a symmetry requirement. In the smallest model the symmetry fixes the angular probability curve. The same construction leaves a rotation that acts like multiplication by the imaginary unit. Combining two copies of the model then poses a separate problem with an observable consequence.

| Question | Conditional result |
|---|---|
| How many real coordinates does this model need? | Four suffice. Fewer cannot realize its full sphere of settings. |
| Can a larger space fit the assumptions and disagree? | Yes. At 60° a specific larger model gives 56.25% where the minimal model gives 75%. |
| Can two paths agree in every transmission and still be distinguished? | Two reversed polarization loops return 1/8 of the incident intensity each and differ by a quarter cycle. |
| Can two copies be combined independently with the ordinary real tensor product? | Under the preparation and readout rules below, an ideal four-label test has a minimum error of 1/6. Identifying the two phase operations permits zero. |

These are internal coordinates. None is a measured extra direction in spacetime. All numerical results here are from [matrix calculations](check.py). The research question concerns geometry upstream of the sampler, so the code never draws a boundary or reruns Kadri's race.

## 1. A projection model with the probability curve left unknown

An ideal binary setting is a unit direction $n$ on a sphere. The opposite setting reverses its output labels. For light these directions label polarization states on the Poincaré sphere. A 60° separation on this sphere corresponds to 30° between two linear polarizers.

Assume the following.

1. A direction $n$ corresponds to a real linear subspace $V_n$ of dimension $r$. Its opposite is the orthogonal complement, of the same dimension. The ambient space has $2r$ real coordinates. Write $P_n$ for orthogonal projection onto $V_n$.
2. A preparation along $m$ is represented by any unit vector $u$ in $V_m$. The normalized forward weight of the positive output is the squared length $\|P_nu\|^2$. The other weight is $\|(I-P_n)u\|^2$. These sum to one. The projected vector is the nearest point in the subspace. The weight also equals the squared distance to the opposite subspace.
3. For a fixed pair of directions every unit vector in the preparation subspace gives the same weight. It is a continuous function $f(n\cdot m)$, common to all rotations. This is a strong symmetry assumption, called isoclinicity for a pair of equal-dimensional subspaces [2].

The resulting weights can be supplied to Kadri’s rule before sampling any hidden shares. We have assumed orthogonal energy splitting and the use of that energy as a forward weight. We have left the shape of $f$ open. An outcome may still be random. Deterministically picking the closer of the two subspaces would give a different rule.

### Why four coordinates and why this curve?

Put $R_n=2P_n-I$ and $F(t)=2f(t)-1$. Each $R_n$ is a symmetric reflection. Complementarity makes $F$ odd, with $F(1)=1$. Assumption 3, applied to the quadratic form on $V_n$, gives $P_n R_m P_n=F(n\cdot m)P_n$. On its complement the sign reverses. Multiplying in these two blocks cancels the off-diagonal terms and gives

$$
R_nR_m+R_mR_n=2F(n\cdot m)I.
$$

Fix a unit vector $u$ in $V_z$. The three vectors $R_xu,R_yu,R_zu$ are orthonormal because the three directions are perpendicular and $F(0)=0$. For any $n$, the projection of $R_nu$ back onto $V_z$ is $F(n_z)u$. Thus all these vectors lie in the space spanned by $u$ and $V_{-z}$, of dimension $1+r$. This needs at least three dimensions, so $r\ge2$.

For $r=2$ the three orthonormal vectors fill that space. Taking the components of $R_nu$ along them and using unit length gives

$$
F(n_x)^2+F(n_y)^2+F(n_z)^2=1.
$$

Define $h(t)=F(\sqrt t)^2$ for $0\le t\le1$. For $a,b\ge0$ with $a+b\le1$, compare the squared-coordinate triples $(a,b,1-a-b)$ and $(a+b,0,1-a-b)$. This gives $h(a)+h(b)=h(a+b)$. Continuity and $h(1)=1$ imply $h(t)=t$. Continuity fixes the positive sign of $F$ above zero and oddness fixes it below zero. Hence

$$
f(n\cdot m)=\frac{1+n\cdot m}{2}=\cos^2(\theta/2).
$$

This determines a two-outcome transition curve in a chosen class of models. It does not derive the use of squared lengths from geometry alone.

### A real construction and a counterexample

Let $X$ interchange two coordinates, $Z=\operatorname{diag}(1,-1)$, and $L$ be a positive 90° planar rotation. Use these real matrices

$$
\Gamma_x=X\otimes I_2,\qquad \Gamma_y=L\otimes L,\qquad
\Gamma_z=Z\otimes I_2.
$$

Their squares are $I_4$ and different matrices anticommute. The projector $P_n=(I_4+\sum n_i\Gamma_i)/2$ realizes all three assumptions. In fact the linear form of the reflection follows in the minimal model, since $(R_n-\sum n_i R_{e_i})^2=0$ by the reflection identity and $F(t)=t$. A symmetric matrix whose square vanishes is zero.

Minimality matters. Replace $n$ by its symmetric tensor cube, a unit vector of ten coordinates whose dot product with the corresponding vector for $m$ is $(n\cdot m)^3$. Ten real symmetric anticommuting reflections can be built using strings of $Z$ before a single $X$ and identities after it. Using the ten new components in place of the original three, the same construction on 1,024 real coordinates gives $f(t)=(1+t^3)/2$. The larger dimension here is convenient for an explicit counterexample. No claim of minimal size is made for that counterexample.

## 2. A phase the outcome weights cannot see

For the minimal construction let $J=\Gamma_x\Gamma_y\Gamma_z$. Anticommutation gives $J^T=-J$, $J^2=-I$ and $JP_n=P_nJ$ for every direction. In our example $J=I_2\otimes L$. Each output plane has an internal quarter-turn. A rotation $u\mapsto u\cos\alpha+Ju\sin\alpha$ is invisible in every single-arm weight. This is exactly the algebraic role of complex phase.

A second physical assumption makes relative phase observable. Suppose a coherent filter transmits the nearest vector $P_nu$ with its orientation intact, without an intervening recorded measurement. Use the same $z$ input in two arms and reverse the order of the intermediate filters. On the input plane,

$$
P_z P_y P_x P_z=\tfrac14(I-J)P_z,\qquad
P_z P_x P_y P_z=\tfrac14(I+J)P_z.
$$

Both arms transmit the same intensity fraction $1/8$. Their output vectors differ by exactly $J$, a 90° phase difference. With equal reference phases and dynamical delays calibrated, a reference interference fringe shifts by a quarter cycle when the filter order is reversed. This is an instance of the established Pancharatnam phase [3]. Classical polarized waves exhibit it too. The phase calculation needs coherent transport, which a list of probabilities by itself does not specify.

## 3. A test of how two systems fit together

The [previous note](../PhaseGeometry.pdf) used a four-outcome station in an entanglement-swapping calculation. Here we ask what is required to build that station from two copies of the projection geometry. We test it directly on product preparations.

### Trial protocol and assumptions

- Choose one axis $i$ uniformly from $x,y,z$. Choose two signs $a,b$ independently and fairly. Prepare the two inputs along $a e_i$ and $b e_i$. The station receives no other information about the choices. Conditional on the choices the sources are independent.
- In each preparation plane take the uniform distribution of internal directions. Its second-moment matrix is $\rho_{i,a}=(I+a\Gamma_i)/(2r)$. The ordinary real product model uses $\rho_{i,a}\otimes\rho_{i,b}$.
- Use one fixed station. A report is a triple of signs $q=(q_x,q_y,q_z)$ with $q_xq_yq_z=-1$. These are the four Bell parity labels. For example, the singlet label is $(-1,-1,-1)$. A report is forbidden if $q_i\ne ab$. The ideal quantum station gives zero forbidden reports.
- In the ordinary model use positive, linear readout effects $E_q$ acting on the real product state, with probabilities $\operatorname{tr}(E_q\rho)$. Their sum is the identity for an always-reporting station. An inconclusive result may take the remaining effect when the sum is smaller. This includes fixed linear amplitude maps followed by squared norms with constant total gain. It excludes hidden side channels, adaptive access to the choices and unrestricted nonlinear readout.

### Why at least one sixth must fail

Define $S_i=\Gamma_i\otimes\Gamma_i$. All three commute because both factors change sign on exchanging axes. Their product $K=J\otimes J$ has eigenvalues $\pm1$ in equal proportions since $J$ is skew-symmetric and $\operatorname{tr}K=0$.

Average over the two sign pairs having a given $t=ab$. With $N=4r^2$, the state is $(I+tS_i)/N$. These states all commute. Any fixed station therefore acts as a randomized decoder of their common eigenvalues $s_x,s_y,s_z$. The sign $s_i$ always equals $t$ on the support of that averaged state. After averaging over $t$, the state is $I/N$ for each axis, so the decoder cannot infer which axis will be checked.

Half of all inputs fall in the sector where the product of the three signs is positive. Every legal label has negative product and must differ on at least one of the three axes. The minimum error probability is therefore

$$
\frac12\times\frac13=\frac16.
$$

This bound is tight. Report the eigenvalue triple when legal. Otherwise flip one sign. The argument applies in any finite dimension with the stipulated anticommuting axes and full-plane product mixtures.

**Loss matters.** For an overall report probability $\eta$, accepting the negative sector first and then just enough of the positive sector is optimal. The largest report rate compatible with zero errors is 50%. The tight bounds are

$$
P(\mathrm{forbidden\ report})\ge\frac{\max(0,\eta-1/2)}3,\qquad
P(\mathrm{forbidden}\mid\mathrm{report})\ge\frac{\max(0,\eta-1/2)}{3\eta}\quad(\eta>0).
$$

For $\eta=0.90$ the second bound is about 14.81%. At or below 50% reporting the test has no separating power. The trial count must include inconclusive results. A practical experiment would also need bounds on source imperfections and side information.

### A different composition law permits zero

Require that applying the quarter-turn to the first or the second factor represents the same operation on the composite. This means $J\otimes I=I\otimes J$ on the allowed space, equivalently $K=-I$. Use $\Pi_-=(I-K)/2$ and define the normalized composite from the start by

$$
\rho_{xy}=2\Pi_-(\rho_x\otimes\rho_y)\Pi_-,\qquad \rho_x=P_x/r.
$$

Here $x,y$ denote arbitrary unit input directions. The normalization follows from $\operatorname{tr}(\rho_x J)=0$. On this space all eigenvalue triples are legal. For the minimal geometry the four spectral projectors give

$$
P(q\mid x,y)=\tfrac14(1+\sum_i q_i x_i y_i).
$$

To see this, use $E_q=\Pi_-(I+\sum_i q_i S_i)/4$ and $\operatorname{tr}(\rho_x J\Gamma_i)=0$. This recovers the previous station formula with $q_i=-Q_{ii}$, including zero forbidden results. The common operation identifies two ways of representing phase. It does not synchronize independently prepared optical phases. It changes the rule of composition, with no discarded trials.

## 4. What the comparison establishes

The strongest distinction in this model comes from **how spaces combine**. Adding more coordinates to either local system cannot evade the one-sixth bound while retaining the specified axes, independent full-plane products and linear readout. A shared phase operation changes the answer. The ideal quantum prediction alone cannot establish why nature uses that composition or how a particular outcome occurs.

The result is a restricted, trusted-preparation calculation. It is distinct from the network inequalities in [4] and their experimental tests [5]. Alternative real formulations using a changed composition law are already in the literature [6,7]. The calculations do not require or exclude a physical future boundary, explain the speed of light or establish a spacetime dimension. No claim of priority is made.

### Reproduce

Run `python3 ProjectionGeometry/check.py` from the repository root with NumPy installed. The script checks the projection identities, the larger countermodel, both coherent loops, a matrix bound valid for every positive station effect, optimal responses including inconclusive outcomes, and all four common-phase probabilities over 1,000 random directions. [Expected output](results.txt).

### Related work

1. [U. Kadri, *Fixing quantum measurement outcomes with a future boundary*](https://arxiv.org/abs/2612.10051), preprint. Outcome selection given forward weights.
2. [J. A. Wolf, *Geodesic Spheres in Grassmann Manifolds*](https://math.berkeley.edu/~jawolf/publications.pdf/paper_014.pdf), especially §9. Isoclinic subspaces and Clifford representations.
3. [T. van Dijk et al., *Geometric interpretation of the Pancharatnam connection and non-cyclic polarization changes*](https://pubmed.ncbi.nlm.nih.gov/20808404/). Optical phase and polarization geometry.
4. [M.-O. Renou et al., *Quantum theory based on real numbers can be experimentally falsified*](https://arxiv.org/abs/2101.10873). Independent-source networks under the ordinary composition rule.
5. [Z.-D. Li et al., *Testing real quantum theory in an optical quantum network*](https://arxiv.org/abs/2111.15128). Experimental test of a different inequality.
6. [*Quantum Mechanics Based on Real Numbers: A Consistent Description*](https://doi.org/10.1103/4k13-sdjh), Physical Review Letters **136**, 240202 (2026). Changing the composition rule.
7. [*Hidden Complex Structure in Quotient-Space Real Quantum Mechanics*](https://arxiv.org/abs/2607.05865), preprint. The common complex structure and the balanced tensor product.
