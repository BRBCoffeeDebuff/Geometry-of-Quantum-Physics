# 36V · A representation on the input side of a common attenuation

[Reader's picture](latent.md) · [Literature and scope](latent-protocol.md) · [Finite violation and primary comparison](latent-check.md)

## Hypotheses

Take any finite number $m$ of complex modes, with two real coordinates per mode and $d\lambda_m(z)=d^{2m}z/\pi^m$. Work with the following *measured* laws.

1. The continuous displaced all-quiet scan $Q_X$ of every available preparation is a probability density relative to $d\lambda_m$. For an empty mode it is $e^{-|z|^2}$. Physical displacements translate it. Independent inputs multiply, classical mixtures average, passive unitaries rotate the arguments by the inverse and ignored ports are integrated out. Every joint threshold pattern has a nonnegative probability. Conditioning on a recorded local pattern of positive probability produces the corresponding normalized scan on the other arms, which may enter subsequent tests. These are the [36M measurement premises](silent-proof.md#premises-and-claim) without its special source. [36O](attenuate-proof.md) provides one route to the integral premise.
2. Use a repeatable centered drive with nontrivial amplitude gain $g>1$ obeying [36U](echo-proof.md#premises) on each selected mode with the **same** inferred $a$. Its action on a product with spectators preserves the product. Require the shift, mixture and substitution laws also on joints, with shift matrix $S\oplus I$ for the driven mode. This excludes memory of the preparation recipe. The single-mode experiment alone does not establish it. Equivalently for the proof one may directly require the joint action (1) below. Independent controls include the ordinary phase rotations.
3. Any finite number of modes and stages can be used, with no uniform upper gain or nonzero lower bound on the probability of accepted records. Fresh copies of the drive-generated references are permitted. All limits below are of nonnegative tests at finite settings. The measurement scale, standard blank response, occurrence of actual outcomes and availability of the drive are premises.

**Conclusion.** If $0<a\le1$ there is a unique positive trace-one operator $\rho_X$ on the $m$-mode occupation space for each available scan such that $Q_X$ is the ordinary quiet function of $\mathcal L_a^{\otimes m}(\rho_X)$, where $\mathcal L_a$ is vacuum attenuation of power transmission $a$. The represented states transform by the usual ideal stretches and passive transformations *before* attenuation, and the measured threshold patterns are those of the attenuated states. If $a=0$ there is instead a unique probability measure of ordinary wave labels with the classical linear transformations and conditional Poisson silence. This is a representation of all **available** scans and operations in the test family. It does not assert that every density operator can be prepared or that all conceivable instruments follow this rule.

## 1. An object that moves exactly with the wave

Write $\phi_X(k)=\int e^{ik\cdot z} Q_X(z)d\lambda_m(z)$ for real $k$. The exchange argument of [36U](echo-proof.md#1-determine-the-transformation-from-a-blank) works unchanged on a joint input. Displace the joint blank by its partner's scan, or that partner by the joint blank scan. For the first recipe the local drive acts on blank with blank spectators. For the second it transports the shift by the block matrix. Cancel the nonvanishing Gaussian transform. Thus for every allowed word with real matrix $L$,
$$
\phi_{\rm out}(k)=\phi_X(L^Tk)\exp[-(2-a)(|k|^2-|L^Tk|^2)/8]. \tag{1}
$$
Define the continuous function
$$
W_X(k)=e^{(2-a)|k|^2/8}\phi_X(k).
$$
It transforms by pullback by $L^T$, multiplies on independent inputs and satisfies $W_X(0)=1$. The blank has $W_0(k)=e^{-a|k|^2/8}$. This algebra alone gives no positivity for the deconvolved object.

Amplify a chosen real coordinate in each mode by $G=g^n$, contracting its conjugate. Evaluate the output characteristic function on these coordinates at $k/G$. Its restriction is
$$
W_X(k)e^{-(2-a)|k|^2/(8G^2)}
$$
on that real subspace. This is the characteristic function of a marginal of a rescaled positive scan. By continuity at zero and Lévy's continuity theorem, the restricted $W_X$ is a classical characteristic function. Independent phase rotations can align any specified single vector with such a subspace, so $|W_X(k)|\le1$ everywhere. This does not establish joint classical positivity on both components of the same mode.

## 2. A joint test and the classical endpoint

Mix $X$ with an independent $m$-mode reference $Y$ on balanced splitters. On the first output of each pair take the real difference, on the other the imaginary sum. They are different arms. Amplify the indicated coordinate on each arm as above. Undo the splitter normalization by multiplying the selected readouts by $\sqrt2/G$. With $K(k_x,k_y)=(-k_x,k_y)$ in each pair the limiting characteristic function is
$$
W_X(k) W_Y(Kk). \tag{2}
$$
At finite gain it has the additional factor $e^{-(2-a)|k|^2/(4G^2)}$. This is a mathematical use of positive distributions of **scan settings**. It does not require a second continuous-outcome detector or the ability to measure two conjugate sharp coordinates on one arm. This is the same geometry as the [eight-port observable](latent-protocol.md).

At $a=0$ the blank has $W_0=1$. Take $Y$ blank in (2). Thus $W_X$ is a joint classical characteristic function on the whole $2m$-dimensional space. Its unique measure $\mu_X$ gives $Q_X=G_m*\mu_X$, $G_m(z)=e^{-|z|^2}$. In particular the wave label transforms linearly and the threshold records follow by products, marginalization and inclusion–exclusion. This is the ordinary random-wave model of [36T](reverse-proof.md#a-continuum-of-counterexamples-to-inversion-alone). It is not the limit of observing only blank regardless of the input. Physical labels are held fixed in the measured coordinates.

## 3. A candidate optical scan for positive transmission

For $a>0$ put $\chi_X(k)=W_X(k/\sqrt a)$. This normalization gives $\chi_0(k)=e^{-|k|^2/8}$. With a blank reference, (2) shows that
$$
\widehat q_X(k)=\chi_X(k)e^{-|k|^2/8} \tag{3}
$$
is the characteristic function of a probability measure. Boundedness of $\chi_X$ and the Gaussian factor give a smooth density $q_X$ with respect to $d\lambda_m$. Fourier inversion also gives an entire continuation in the complexified real variables, since a Gaussian dominates all locally bounded exponential factors. The inverse relationship is
$$
\phi_X(k)=\chi_X(\sqrt a\,k)e^{-(2-a)|k|^2/8}. \tag{4}
$$
If $q_X$ is a genuine coherent-state scan, (4) is precisely loss followed by the measured blank test. Positivity of $q_X$ alone does not imply that claim.

In the conventional representation the symmetrically ordered characteristic function in our units is the expectation of $\exp[i\sum_j(k_{x,j}\hat x_j+k_{y,j}\hat y_j)/2]$, with vacuum variances one. The coherent scan adds the factor $e^{-|k|^2/8}$ from the blank port. Attenuation adds another $e^{-(1-a)|k|^2/8}$ and rescales the argument by $\sqrt a$. These facts follow from the splitter and the Gaussian blank, or by checking coherent projectors and their power series. We use this dictionary on known examples to build the tests below. No such representation for the unknown is assumed.

## 4. Generate the missing tests

**Weak pairs from one fixed drive.** Combining two stretches with an intervening rotation gives $L=S O_\theta S$. Its singular values are $e^{\pm r}$ with
$$
\sinh r=\tfrac12(g^2-g^{-2})|\cos\theta|.
$$
This follows from $\mathrm{tr}(LL^T)-2$ in [36U](echo-proof.md#4-every-word-and-every-available-input). Rotations before and after can select either stretch axis. Thus arbitrary small nonzero $r$ are possible even with fixed $g$. Apply opposite stretches to two blank inputs and mix equally. By (1)–(4), their measured joint scan is exactly the scan of a known ideal two-mode squeezed vacuum followed by common loss. Indeed their $\chi$ is the pullback of the product vacuum Gaussian by this real matrix. The standard comparator has that same Gaussian. The ideal joint vector is
$$
\sqrt{1-\lambda}\sum_{n\ge0}\lambda^{n/2}|n,n\rangle,\qquad \lambda=\tanh^2 r
$$
up to the known phase. This is the established pair-source calculation. It can also be checked by multiplying the two entire functions of [36S](ruler-proof.md#a-derivation-from-wave-comparisons) on opposite axes and rotating their arguments to give $\sqrt{1-\lambda}\exp(\sqrt\lambda\,xy)$.

**Condition only on a binary click.** Require a click in one partner and retain the other. The measured conditional scan is obtained by integrating the discarded coordinate and subtracting its quiet-at-zero slice, divided by success. Since the *known* joint scan agrees with the attenuated comparator, the retained scan is exactly that of attenuation applied to the diagonal weights
$$
w_n=\frac{(1-\lambda)\lambda^n[1-(1-a)^n]}{p_H},
\quad p_H=\frac{a\lambda}{1-(1-a)\lambda}.
$$
Here $w_0=0$, $w_1=(1-\lambda)[1-(1-a)\lambda]\to1$. The measured pulse still suffers the loss. The normalization by positive $p_H$ is at fixed $\lambda$, and (4) determines its $\chi$ uniquely. This construction imports neither an ideal source nor an actual herald of probability zero.

**First terms by relative measurements.** In (2) with the $1/\sqrt a$ coordinate normalization, use this independent heralded preparation in any subset $J$ of reference slots and blank elsewhere. At fixed positive $\lambda$ take the large-gain limit. Then take $\lambda\downarrow0$. The reference characteristic functions converge to those of the first excitation, $e^{-|k_j|^2/8}(1-|k_j|^2/4)$, in those slots. For instance its scan $|z_j|^2e^{-|z_j|^2}$ gives this by Fourier transformation using (3). Both blank and first functions are insensitive to the reflection $K$. The limiting function is
$$
\widehat q_X(k)\prod_{j\in J}(1-|k_j|^2/4).
$$
It is a classical characteristic function by continuity at zero and a limit of positive measures. Fourier inversion therefore gives the pointwise signs
$$
\prod_{j\in J}(1+\Delta_j/4)q_X(z)\ge0. \tag{5}
$$
This applies equally to $X$ after any passive circuit with extra ordinary waves and independent heralded inputs. At the output of such a circuit first let those extra inputs approach ideal first excitations in the $\chi$ coordinates. The characteristic functions converge by the product law and passive pullback. The Gaussian times the fixed polynomial in (5) is an integrable dominating function. Thus (5) holds on the exact auxiliary circuits as well. Every circuit has finitely many slots. No uniform lower bound on acceptance is used.

## 5. Finish positivity

Apply [36L, finite polynomial argument](screen-proof.md#first-suppose-the-kernel-is-entire) to (3) and (5). In brief, the entire expansion of $e^{|z|^2}q_X$ defines a Hermitian coefficient array. A finite column is represented by a polynomial. Homogenize it using a reference of amplitude one in the rescaled units, express it as a sum of powers, and extract that sum as a coefficient in a product of linear forms using the extra first inputs. The passive contraction and first-term tests give its quadratic form times a positive factor. Thus all finite blocks are positive. Phase averaging and the unit integral of $q_X$ give trace one, and uniqueness follows from the entire expansion. Ordinary reference amplitudes in the measured plane are multiplied by $\sqrt a$ to realize those used in this calculation.

Equation (4) now proves the required representation, including uniqueness at any fixed $a>0$. The transformed characteristic function gives the usual symplectic action on these states, and products and all calibrated threshold probabilities follow from the original rules. The converse examples are the [uniform final loss models](reverse-proof.md#a-continuum-of-counterexamples-to-inversion-alone). Neither additional unobserved variables nor an actual distribution of deposited action are inferred.

## Price of the inference

The proof uses strong operations on actual optical modes, arbitrary fresh copies and composable local tests. The [bounded passive-copy obstruction](copies-proof.md) had none of these strong drives. The zero endpoint differs discontinuously in representation from the positive case. In the rescaled joint test the finite-gain factor is $\exp[-(2-a)|k|^2/(4aG^2)]$. Uniform precision fails as $a$ decreases. The herald probability tends to zero as $a\lambda$. An arbitrarily small fixed dark probability can dominate a sufficiently weak real herald. A failure of local substitution on correlated inputs would break (1) before the inverse is attempted. The theorem gives no stable universal data inversion at finite resources.
