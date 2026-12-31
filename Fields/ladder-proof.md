# 26L · What three families of splitter inputs determine

[Reader explanation](ladder.md) · [Prior results and comparisons](ladder-protocol.md) · [Research record](README.md)

One empty input lets us divide a wave into copies. It does not tell us how to add two different waves. A second illuminated port provides an addition law. The useful choice below creates two amplitude ratios whose powers never agree. This rules out a hidden oscillation in the logarithm of brightness as well as unwanted phase windings.

## 1. Premises and claim

Let $z\in\mathbb C$ be a calibrated classical control label for a pure ray $[\psi_z]$ in a complex Hilbert space. Assume continuous, nonconstant dependence, with $z=0$ the reference vacuum $\Omega$. Different labels need not be assumed distinguishable. A strongly continuous unitary group $U(t)=e^{-itG}$ leaves $\Omega$ fixed and carries $[\psi_z]$ to $[\psi_{e^{-it}z}]$. Subtract the vacuum generator eigenvalue in this convention. Initially take $G\ge0$, so the reference is a lowest state. We will distinguish this from a merely lower-bounded spectrum. Here $t$ is a phase angle. Identification with time at frequency $\omega$ is extra physics.

Assume independent copies are Hilbert tensor products. A single fixed isometry $B$ on the two-copy system has the ray action

$$
B[\psi_z\otimes\psi_w]
=\left[\psi_{(z+w)/\sqrt2}\otimes\psi_{(z-w)/\sqrt2}\right]
$$

on just the following families, each for **all complex** $z$,

$$
(z,0),\quad(0,z),\quad(z,\lambda z),\qquad
\lambda=(3+4i)/5=e^{2i\theta},\quad \theta=\arctan(1/2).
$$

This is stronger than a statement about two measured intensities. The product rays and same lossless device across inputs are essential to the proof. No general formula for $B$ on unrelated pairs, creation or annihilation operator, canonical commutator, Gaussian form, or analyticity in $z$ is assumed.

**Theorem.** Choose vacuum-positive phases as below. For some $\nu>0$ fixed by a single overlap,

$$
\boxed{\langle\psi_z|\psi_w\rangle
=\exp\left[-\tfrac{\nu}{2}(|z|^2+|w|^2)+\nu\bar z w\right].}
$$

On the closed span of the family, the generator has each level $0,1,2,\ldots$ once. State $\psi_z$ has Poisson weights of mean $\nu|z|^2$ with the assumed Hilbert probability rule. A lower bound on $G$ suffices for this full theorem. The claim concerns the prepared states and their clock. It does not determine an arbitrary unused sector or all of $B$.

## 2. Fixing phases and taking a logarithm

For the first family the modulus of the vacuum overlap satisfies $p(z)=p(z/\sqrt2)^2$. Iteration and continuity at zero rule out a zero at any finite $z$. Choose normalized representatives with $\langle\Omega|\psi_z\rangle=p(z)>0$ by projecting $\Omega$ onto each ray and normalizing. This choice is continuous. It makes $U(t)\psi_z=\psi_{e^{-it}z}$ exactly. Give $B$ the phase fixing the two-copy vacuum. Inner products with that vacuum force every specified product equality to hold exactly. Define

$$
v_z=\psi_z/p(z),\qquad K(z,w)=\langle v_z|v_w\rangle,\qquad L(z,w)=\log K(z,w).
$$

Now the normalized-to-vacuum vectors $v_z$ obey the same product equalities. The first family gives $K(z,w)=K(z/\sqrt2,w/\sqrt2)^2$, so $K$ never vanishes. The parameter space $\mathbb C^2$ is simply connected. Use the continuous logarithm with $L(0,0)=0$. Product identities become sums without branch corrections, by continuity. Hermitian symmetry and rotation invariance carry over. $L(z,0)=0$ and $L(z,z)=-2\log p(z)$.

**Positivity of the logarithm.** For any finite list of points and $m=2^j$ the entrywise kernel

$$
m[\exp(L(z,w)/m)-1]
=m\langle v_{z/\sqrt m}-\Omega\,|\, v_{w/\sqrt m}-\Omega\rangle
$$

is positive semidefinite. Its limit $L$ is positive semidefinite. This is the discrete division argument underlying the familiar exponential-vector construction. Taking the cross overlap of the two empty-port families also gives
$$
L(z,w)+L(z,-w)=0.
$$
Indeed before the splitter the vacuum-normalized cross overlap is one, and the two output arguments can range freely after rescaling.

## 3. The additional phase ratio

Put $c=1+\lambda$, $d=1-\lambda$. Compare the third family with the first, then with the second. The two log identities, using the halving rule and oddness, give

$$
L(w,cz)=L(w,z)+L(w,\lambda z),\quad
L(w,dz)=L(w,z)-L(w,\lambda z).
$$

These equations follow from comparisons between distinct preparations, which would be unavailable from single-port powers. For fixed $w$ let $g_k(r)$ denote the $k$th Fourier coefficient of $\phi\mapsto L(w,re^{i\phi})$ with basis $e^{ik\phi}$. Only odd $k$ occur. Write $a=4/\sqrt5$, $b=2/\sqrt5$. Since $c=a e^{i\theta}$ and $d=b e^{i(\theta-\pi/2)}$,

$$
g_k(ar)=2\cos(k\theta)g_k(r),\qquad
g_k(br)=2(-1)^{(k-1)/2}\sin(k\theta)g_k(r).
$$

**Dilation lemma.** If a continuous function $g$ on $[0,\infty)$ vanishes at zero, is not identically zero and satisfies $g(ar)=A g(r),\ g(br)=D g(r)$ here for real $A,D$, then $g(r)=g(1)r^\gamma$ with $\gamma>0$. Neither multiplier can vanish. The ratio $\log a/\log b$ is irrational since $a^p b^q=1$ for integers implies $2^{4p+2q}=5^{p+q}$, hence $p=q=0$. The subgroup of positive dilations $a^p b^q$ is dense. At a point $r_0$ with $g(r_0)\ne0$, $g(sr_0)/g(r_0)$ extends the real multiplicative character $A^p D^q$ continuously from that subgroup. By density it is multiplicative everywhere and never zero by inversion. It is positive by taking squares, hence a power by the continuous additive equation on taking logs. Vanishing at zero requires $\gamma>0$.

For a surviving harmonic $a^{2\gamma}+b^{2\gamma}=4$. The left side is strictly increasing for $\gamma\ge0$ because its derivative at zero is $2\log(ab)>0$ and its second derivative is positive. Its value at 1 is 4. Thus $\gamma=1$. Now $\cos(k\theta)=\cos\theta$ forces $k=\pm1$ since $\theta/\pi$ is irrational. Indeed if $\lambda$ were a root of unity, $\lambda+\bar\lambda=6/5$ would be a rational algebraic integer. Fourier uniqueness gives real linearity of $L(w,z)$ in $z$. Hermitian symmetry gives real linearity in $w$ as well. Rotation invariance removes the two terms of nonzero total phase. Positivity gives

$$
L(z,w)=\nu\bar z w+\xi z\bar w,\qquad \nu,\xi\ge0
$$

by testing the two angular Fourier coefficients on the unit circle.

**Why a lower spectral bound matters.** The characteristic function of the phase rotation in $\psi_r$ is

$$
\langle\psi_r|U(t)\psi_r\rangle=
\exp\big[r^2\{\nu(e^{-it}-1)+\xi(e^{it}-1)\}\big].
$$

If $\xi>0$, arbitrarily negative integer harmonics have positive weight by expanding the exponential, even when $\nu>0$. This contradicts any lower bound on $G$. Hence $\xi=0$, and $\nu>0$ by nonconstancy. Without the spectral assumption, ordinary two-mode coherent states labelled by $(\sqrt\nu z,\sqrt\xi\bar z)$, with opposite clock directions, realize the alternative exactly.

## 4. Reconstructing the prepared space

Consider an auxiliary sequence space with orthonormal basis $e_n$. Define
$$
f_z=e^{-\nu|z|^2/2}\sum_{n\ge0}\frac{(\sqrt\nu z)^n}{\sqrt{n!}}e_n .
$$
The exponential series shows that this is a normalized family with exactly the derived kernel. Matching all inner products extends $\psi_z\mapsto f_z$ linearly to an isometry of the closed spans, including all linear relations. The $f_z$ span the space by Fourier extraction at any nonzero radius. Rotation of the label has generator $e_n\mapsto n e_n$. This establishes the every-integer and multiplicity statements on the cyclic span. A circle action alone allowed gaps in [Note 21](../TemporalPaths/action.md#a-frequency-and-a-quantum-ladder). Here a ladder and the transition $e_n\mapsto\sqrt n\,e_{n-1}$ can be represented after the reconstruction. No coupling has been shown to implement that transition.

Taking the modulus squared of the coefficients gives the Poisson law. The scale $\nu=-\log|\langle\Omega|\psi_1\rangle|^2$ is measured in inverse squared label units. To turn spacing 1 into energy spacing $\hbar\omega$ requires that the phase generator is physical time evolution at $\omega$ and the calibrated action conversion is $\hbar$. Neither follows from a dimensionless Gram matrix.

**Where completeness stops.** One may append orthogonal states on which nothing has been specified. Even on the two-mode Fock realization, the three specified input families span at most three directions per total degree. At total degree 3 the sector dimension is four. Precompose $B$ by a unitary changing just an orthogonal direction there. All three tests still pass but other input pairs can change. The theorem determines one-mode geometry. A full passive mixer needs more tests.

## 5. Which assumptions do the work?

**One vacuum splitter with a genuine weak-field tangent.** Suppose only $(z,0)\mapsto(\alpha z,\beta z)$ is specified with fixed positive $\alpha,\beta<1$, $\alpha^2+\beta^2=1$, in the same product-ray sense. The vacuum argument still works by iteration down a binary tree. All overlaps at the leaves approach one, so none can be zero higher up. The log satisfies $L(z,w)=L(\alpha z,\alpha w)+L(\beta z,\beta w)$. Add real Fréchet differentiability of the vacuum-normalized vector at zero, $v_z=\Omega+Mz+o(|z|)$, where $M$ is real-linear and $\langle\Omega|Mz\rangle=0$. Then for fixed labels
$$
L(tz,tw)=t^2\langle Mz|Mw\rangle+o(t^2)\quad (t\downarrow0).
$$
Iterate the splitting rule. The largest leaf scale tends to zero, while the sum of the squared scales is one at every depth. Thus $L(z,w)=\langle Mz|Mw\rangle$ exactly. Rotation symmetry and the lower bound finish as in §3. This proof needs neither the second empty port nor a two-active-input test. Its cost is the weak-field regularity assumption. The same iteration bounds a residual in the log equation of size at most $C t^{2+\epsilon}$ at all scales $0<t\le1$ by $C/(1-\alpha^{2+\epsilon}-\beta^{2+\epsilon})$ in the final kernel, for fixed labels and the stated tangent. A constant experimental tolerance does not imply this scale-dependent error.

**Full mixing law.** If all input pairs are specified, the cross identities in §3 hold with arbitrary second input $y$ replacing $\lambda z$. Then $L(w,z+y)=L(w,z)+L(w,y)$, so real linearity follows by continuity directly. This is the shortest proof but uses more input settings.

**Vacuum alone.** In an ordinary two-mode coherent model take a positive odd integer $k>1$, $0<f\le1$, and the preparation vector of amplitudes
$$
F(z)=\left(\sqrt{1-f}\ z,\sqrt f\ |z|e^{ik\arg z}\right),\qquad F(0)=0.
$$
Use a clock with generator $N_1+k N_2$ and a conventional balanced splitter between copies for each component. Both vacuum families work exactly because $F(tz)=t F(z)$ for real $t$. The vacuum return is $e^{-|z|^2}$ as a probability. For $0<f<1$ even the original labels remain distinguishable. The vector family has no real derivative at zero. Its clock distribution at intensity $\mu=|z|^2$ is $X+kY$ with $X,Y$ independent Poisson of means $(1-f)\mu,f\mu$. An exact test of the **magnitude** of the vacuum overlap cannot rule it out.

**One empty direction omitted.** With a tangent, one side already suffices. Without it, dropping $(0,z)$ from the reduced ratio comparison loses one of the two cross equations in §3. Even in the ordinary realization a pre-unitary can fix the tested input sectors and alter the omitted direction. At total degree 2 take the orthogonal complement of the two vectors proportional to $(1,0,0)$ and $(1,\sqrt2\lambda,\lambda^2)$, and apply a nontrivial phase on it. The omitted vector $(0,0,1)$ has components both inside and outside their span. This shows that the omitted **device law** is independent. It does not answer whether the one-mode kernel follows from those two families alone. That weaker premise remains open in this note.

**Independence and calibration.** Product preparation and product output vectors give the Gram product identity. Equality of marginal power readings instead is satisfied by ordinary continuous classical waves. In that example powers are $|(z\pm w)/\sqrt2|^2$, the sum is conserved, and there is no discrete event rule or Hilbert product comparison. In the quantum formulation a joint pure state with exactly the specified pure marginals must already factor by Schmidt decomposition. Dropping the word “product” but keeping these pure marginals changes nothing. For mixed marginals, two different Bell states have identical local states and orthogonal joint rays. The argument does not extend to marginal tests alone.

## 6. A fixed ratio is not robust to unlimited winding

Test the alternative $F$ on inputs $z,\lambda z$ with $\lambda=e^{i\varphi}$, $0\le\varphi\le\pi$. Call the actual output $A$ and the product of prescribed reference states $R$. Since the fundamental components agree, the squared amplitude-vector distance is
$$
D=8\mu f\sin^2\!\left(\frac{(k-\epsilon_k)\varphi}{4}\right),\qquad
\epsilon_k=\begin{cases}1&k\equiv1\bmod4,\\-1&k\equiv3\bmod4.\end{cases}
$$

To see this, rotate $z$ to the real axis. The two output directions have phases $\varphi/2$ and $\varphi/2-\pi/2$. On the $k$ component their extra rotation factors coincide for $k\equiv1$ and differ by a sign for $k\equiv3$. Undoing the real splitter on the reference gives the original amplitudes times a common phase in the first case and the exchanged amplitudes times that phase in the second. Comparing to $1,e^{ik\varphi}$ in units of $\sqrt{\mu f}$ yields the formula. The squared state overlap is $e^{-D}$, so a projection of the actual and reference copies on their antisymmetric subspace has probability $(1-e^{-D})/2$. This is an extra two-copy measurement. It must compare entire outputs, including any hidden modes.

For $\varphi=\pi/2$, $k=5$ does change the two-port output although it is indistinguishable in four samples of the **input** clock. The half-angle is decisive. $k=9$ hides in both tests. The [calculations](ladder-split.csv) retain that correction as an additional exploratory case. For any finite set of phases choose $k=1+4q$ and use simultaneous recurrence of the finitely many $e^{iq\varphi_j}$. This makes every discrepancy arbitrarily small at bounded intensity with $f$ fixed. The clock statistics can stay far from Poisson. For instance, at $f=\mu=1$, $k=1,343,497$ gives a [calculated antisymmetric probability](ladder-alias.csv) below $4.5\times10^{-9}$ at the primary ratio and zero at the three other specified phases. It has zero weight in the fundamental. This is a mathematical failure of uniform stability without a bound on clock frequency. Large windings can be physically conspicuous through energy or bandwidth.

## 7. A test against whole families of wrong clocks

Keep both empty-port families and a nonnegative generator. Fix $r=|z|$ and put $D_r(t)=\langle\psi_r|U(t)\psi_r\rangle$. The log kernel on this phase circle is positive definite by §2. Its Fourier coefficients are nonnegative, by integrating the kernel against single Fourier waves. Continuity and Fejér summation at zero give a finite sum of these coefficients. Even coefficients vanish by the opposite-port identity. No negative coefficients of frequency can occur in our convention $e^{-ijt}$ since the rescaled vacuum-subtracted kernels in §2 are matrix elements of the same nonnegative clock. More explicitly $U(2\pi)$ fixes the prepared vectors, so their spectral measures are on nonnegative integers. Thus
$$
D_r(t)=\exp\left[\sum_{j=1,3,\ldots} c_j(r)(e^{-ijt}-1)\right],\qquad
\ell=\sum c_j(r)=-\log p_0 .
$$
Here $p_0=|\langle\Omega|\psi_r\rangle|^2$ is also the zero-frequency weight. This is the usual compound Poisson formula. It describes a sum of independent Poisson variables multiplied by their harmonic indices. It follows here from binary splitting, with no full mixing or differentiability assumption. Allowing a generator merely bounded below yields the same exclusion of negative harmonics after exponentiation as in §3.

Let $p_1$ denote the first weight. Define $d=\ell-p_1/p_0$. Since the only way to total one is a single fundamental event, $p_1=p_0 c_1$ and $d=\sum_{j\ge3}c_j\ge0$. Compare the clock distribution $P$ with ordinary Poisson at the **same vacuum probability**. In a joint construction replace every jump size by one while keeping the same random counts. The two results agree whenever no higher jump occurs. The event of weight one gives the lower bound. Hence
$$
p_0 d\ \le\ \|P-\mathrm{Poisson}(\ell)\|_{\rm TV}\ \le\ 1-e^{-d}.
$$
An independent bound on the mean generator gives $2d\le\langle G\rangle-\ell$ when the mean exists. These estimates concern one radius and its clock, not the mutual phase of preparations at different radii.

Choose $t$ uniformly from a full circle and interfere the rotated state with a reference arm, including the known compensation $e^{it}$. The expectation of the signed binary output is then
$$
\frac1{2\pi}\int_0^{2\pi}\Re\left(e^{it}D_r(t)\right)\,dt=p_1.
$$
This assumes coherent control of the rotation, relative phase and readout. The ordinary intensity of one isolated arm cannot supply it. An $m$-point equally spaced grid yields $\sum_{j\equiv1\bmod m}p_j$, which includes aliased harmonics. Physical finite precision needs a bandwidth or timing error bound. For instance a joint angle error at most $\Delta$ in the rotation and compensation changes the expectation by at most $(1+\langle G\rangle)\Delta$. Continuous randomization is a mathematical idealization. Without resolving or bounding the clock no finite set of programmed settings certifies the full spectrum.

## 8. Independent checks

[Code](ladder.py) computes the mismatch directly on the complex labels and by the reduced sine expression. A separate calculation propagates the higher harmonic through a two-mode mixer at each fixed total degree using a matrix exponential of the real skew generator with adjacent entries $\sqrt{j(n+1-j)}$ at angle $\pi/4$, after a second-input sign. It compares to direct coherent expansion of the reference. The matching fundamental factor cancels. In each of the two states the omitted norm **squared** above degree $N$ is the Poisson survival probability with mean $2\mu f$. Their overlap error is at most this same tail by number conservation and Cauchy–Schwarz. Consequently the antisymmetric probability error is at most the tail. The worst observed errors at degrees 4, 10, 16 and 32 were about 0.00503, $2.97\times10^{-6}$, $2.43\times10^{-10}$ and $5\times10^{-16}$. Floating point dominates the last value.

The [weight solver](ladder-weights.csv) convolves two independent Poisson series through degree 144, comparing with the [clock grid](ladder-grid.csv) computed from the characteristic function. The largest possible omitted probability for these cases is bounded by $\Pr(\mathrm{Poisson}(2)\ge17)$ because every jump is at most 9. All grid identities agree within $10^{-10}$. The extreme winding example is separate. It uses an explicit harmonic label and high-precision trigonometry on successively improved discrepancies, without representing a million-dimensional space. These are deterministic consistency checks. They do not demonstrate that any actual apparatus prepares the hypothetical hidden winding.
