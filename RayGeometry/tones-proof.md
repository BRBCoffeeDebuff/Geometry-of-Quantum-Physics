# 34I · One spectral clock, many links

[Physical picture](tones.md) · [Prior work](tones-protocol.md) · [Solver](tones.py) · [Integer verifier](tones_certificate.py)

## 1. What is given

Use a nonnegative self-adjoint free generator $H_0$ with unique vacuum $\Omega$. For a finite list of positive angular frequencies $\omega_j$, let $B_j$ raise free energy by $\omega_j$ in fixed action units. Require the shift covariance and form-domain bounds of [34G §2](dark-proof.md), with $H_0$ in place of $N$. Write $\lambda_j=\|B_j\Omega\|^2>0$ and
$$
H(x)=H_0-\sum_j\omega_j(x_j B_j+\bar x_j B_j^\dagger).
$$
Here the force coordinate absorbs a factor of inverse frequency. Suppose that at **one** $z$ with every $z_j\ne0$ the normalized simple ground $\psi$ has nonzero vacuum overlap and
$$
\|(1-|\psi\rangle\langle\psi|)B_j^\dagger\psi\|=0
\quad\text{for every }j .
$$
These are separate spectral conditions at a single preparation. No independent commuting clocks or tensor decomposition is given. Assume nonresonance, meaning $E_n=\sum_j n_j\omega_j$ are distinct for distinct multi-indices $n\in\mathbb N_0^m$.

## 2. Recover the family

Write $B_j^\dagger\psi=b_j\psi$. Projection of the stationary equation on the vacuum gives $e(z)=-\sum_j\omega_j\bar z_j b_j$, hence
$$
H_0\psi=\sum_j \omega_j z_j B_j\psi. \tag{1}
$$
The spectral support lies on the sums $E_n$. Indeed outside these sums, consider successive half-open intervals of width $\min_j\omega_j$. On the first interval the right side vanishes. Each shifted contribution to the next interval outside the sums comes from outside the sums in earlier intervals, so it also vanishes. This uses the spectral shift rule, not a discrete spectrum hypothesis.

Let $a=\langle\Omega,\psi\rangle$ and write the component at $E_n$ as $a z^n f_n$, with $z^n=\prod_j z_j^{n_j}$. Put $f_0=\Omega$ and $f_n=0$ if any entry is negative. For $n\ne0$, (1) gives
$$
E_n f_n=\sum_j\omega_j B_j f_{n-e_j}.
\tag{2}
$$
Here $e_j$ denotes a unit multi-index. Project the lowering relation on $E_n-\omega_j$ to get $B_j^\dagger f_n=(b_j/z_j)f_{n-e_j}$. If $n_j=0$ and that energy is nonnegative it cannot be any $E_k$, by nonresonance. The image therefore vanishes. At $n=e_j$, (2) gives $f_{e_j}=B_j\Omega$, so $b_j/z_j=\lambda_j$.

The vectors at distinct sums are orthogonal. Pairing (2) with $f_n$ now gives
$$
E_n\|f_n\|^2=\sum_j\omega_j\lambda_j\|f_{n-e_j}\|^2,\qquad
\|f_n\|^2=\prod_j\frac{\lambda_j^{n_j}}{n_j!}. \tag{3}
$$
The second formula follows by induction since its $j$th contribution to the sum is $\omega_j n_j$ times the proposed squared norm. All components are nonzero. This also shows that an exact finite-dimensional model with all the stated assumptions is impossible.

For **any** $x$ the series $F(x)=\sum_n x^n f_n$ converges in $\operatorname{Dom}H_0$ with graph norm by (3) and the finite second moments of the exponential series. All link operations below are justified by the form-domain bounds. Equations (2) and the lowering relations give
$$
B_j^\dagger F(x)=\lambda_j x_j F(x),\quad
H(x)F(x)=-\sum_j\omega_j\lambda_j|x_j|^2 F(x).
$$
Thus there is a global eigenfamily. It supplies the ground wherever a norm-continuous simple ground branch connects to the tested point or the vacuum. Indeed the overlap squared of the normalized constructed eigenvector and such a ground must be zero or one, by orthogonality of different eigenvalues and simplicity. Continuity fixes that choice. Without isolation or a continuity assumption one cannot infer an open ground neighborhood merely from simplicity.

Normalization and orthogonality give
$$
K(x,y)=\exp\sum_j\lambda_j\left(\bar x_j y_j-\frac{|x_j|^2+|y_j|^2}{2}\right).
$$
The resolved energy probabilities factor into Poisson laws of means $\lambda_j|x_j|^2$. The closed span of $F(x)$ for an open neighborhood of zero equals the closed span of the $f_n$, by power series differentiation. It is isometric to the usual multimode Fock space. No inference about separate laboratories, local detector couplings or all higher-energy degrees of freedom follows. If a bias component is zero its links are not constrained in this way. A separate two-level source at zero drive already gives a counterexample for that component.

## 3. The operators can still be different

Use two ordinary oscillators of frequencies $1,\omega=\sqrt2$ and add an orthogonal state $h$ at energy $1+\omega$. Extend the usual raising links by zero on $h$ and add
$$
\Delta B_1=.4|h\rangle\langle0,1|,\qquad
\Delta B_2=-.4\,\omega^{-1}|h\rangle\langle1,0|.
$$
The shifts are exact. The added lowering terms vanish on the ordinary family. In the total raising term the two components into $h$ are proportional to $x_1x_2-x_2x_1$, so they cancel for every input. The ordinary family remains an eigenfamily. The perturbation norm is $.4\sqrt{|x_1|^2+|x_2|^2}$. Where this is less than 1 the ordinary simple ground remains lowest since the orthogonal complement originally costs at least one and the perturbation annihilates that ground. But $[B_1,B_2]\Omega=.4(1+1/\omega)h$. Probing successive raising operations can distinguish these devices. Equations (2–3) establish the state geometry without proving canonical commutators on the entire apparatus.

## 4. Resonances hide changes of state

For equal frequencies rotate the force coordinates to $x_\pm=(x_1\pm x_2)/\sqrt2$. Use an ordinary oscillator on $+$ and a two-level truncation on $-$. The original two vacuum links are still orthonormal. At $x_1=x_2$ the second factor is in its vacuum, so both lowering probes have zero strength. At the reversed bias the two-level ground has [vacuum fraction](tones-equal.csv) $(1+1/\sqrt3)/2=0.788675$ instead of $e^{-1/2}$, by the [two-level formula](force-proof.md). A rotation of the control basis does not remove this difference.

For frequencies 1 and 2 start with ordinary links and define unit vectors
$$
v=\frac{\sqrt8|2,0\rangle-|0,1\rangle}{3},
\qquad
w=\frac{\sqrt{24}|3,0\rangle-|1,1\rangle}{5}.
$$
Their free energies are 2 and 3. Add $.4|w\rangle\langle v|$ to $B_1$ alone. Vacuum links are unchanged. The unnormalized ordinary state has components $x^i y^j/\sqrt{i!j!}$. At $(.5,.5)$ its projections on both $v$ and $w$ vanish. The perturbation and its adjoint annihilate it. This extends along the common free rotation, which preserves $y/x^2$. The operator perturbation to the Hamiltonian has norm $.4|x|=.2$ for all settings tested. At alignment the ordinary state therefore stays the unique ground and each lowering probe remains dark.

At $(.5,-.5)$ both projections are positive and the perturbation decreases the expectation in the ordinary state. It has support only on $v,w$, so the ordinary state, which also has a vacuum component, cannot remain an eigenvector. The eigenvalue shift already contradicts the unperturbed energy curve. A difference in the vacuum probability is checked below to rule out even a unitary change of the family that fixes the vacuum. The new driven gap stays at least $1-2(.2)=.6$ by the variational eigenvalue bounds. If $\omega=2.001$ while this link is held fixed, the initial state still passes the two probe tests, but the free shift rule fails. The [matrix check](tones-data.csv) measures that failure directly.

## 5. A certified infinite-dimensional difference

Use the [stored integer vector](tones-vector.csv) as an arbitrary trial vector $v_*$ in the infinite number basis at reversal. Components outside the list are zero. The [verifier](tones_certificate.py) uses exact integer arithmetic after reading it. Define $E_*=-0.75940804649$. Multiply $H-E_*$ by $10^{16}$ and round each off-diagonal element toward zero, using integer square roots. There are at most six links per row, four ordinary and two special. The unscaled error in operator norm is bounded by the maximum absolute row sum $6\cdot10^{-16}$ by symmetry. Include every edge incident on the support, including transitions out of it. The diagonal is exact at this scale.

The [sums of squares](tones-certificate.csv) verify that the normalized rounded residual is below $5\cdot10^{-10}$. The first excited energy is at least $-.75+1-.2=.05$ by the ordinary spectrum and bounded perturbation. The spectral theorem therefore bounds the norm of the component outside the true lowest ray by $(5\cdot10^{-10}+6\cdot10^{-16})/(.05-E_*)<10^{-9}$. This sine of the angle bounds the change in any event probability. The normalized trial vacuum fraction is bracketed by 0.5938804718 and 0.5938804720 using integer comparisons. Thus
$$
0.5938804708 < P_{\rm vacuum}<0.5938804730 .
$$
This argument is independent of the method that provided the candidate. The first trial at cutoff 14 missed the residual target. Increasing to 18 sufficed. Check only the supplied integers from the root with

~~~sh
python3 -B RayGeometry/tones_certificate.py --check-only
~~~

## 6. Resolution and checks

The [direct solver](tones.py) diagonalizes the full two-mode matrix in rectangular cutoffs. [Refinement](tones-cutoff.csv) compares levels 12 and 14 on each axis, with $10^{-8}$ tolerance for energy, gap, vacuum, both lowering strengths and phase. For ordinary and unchanged states it additionally compares vectors with analytical coefficients in the vacuum-positive gauge. At the withheld quarter turn the nonresonant model with extra state still gives loop phase 0.25 radians. The [resonant phase scan](tones-phase.csv) varies with the relative phase. The alternative at a quarter turn has loop phase 0.247446. The phase control and all numerical grids are diagnostics.

[Resolution estimates](tones-resolution.csv) take the closest two distinct combinations in the given box, including ties. For angular separation $\Delta$ a rectangular average of $e^{i\Delta t}$ has its first positive zero at $2\pi/|\Delta|$. For ratio $\sqrt2$ this takes about 88 time units through occupation 8 per mode and 515 through 64. This is an illustration for one averaging protocol, not a universal lower bound. No finite resolution check can establish irrationality. A finite population bound and an independent treatment of unresolved states are needed to turn the ideal conclusion into a robust measurement.

[Trial design](tones-test.csv) uses $n=\lceil8\log(100)/\Delta p^2\rceil$ with a nominal margin of one quarter the probability separation. With the [reported bias cap](tones.md), even the certified endpoint nearest the midpoint gives a Hoeffding bound below .01. A classical pair with potentials $\omega_j(|b_j|^2-2\operatorname{Re}\bar x_j b_j)$ has the same free rates and additive minimum, without a stochastic energy-bin law.
