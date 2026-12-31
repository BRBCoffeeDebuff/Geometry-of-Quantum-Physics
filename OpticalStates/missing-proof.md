# 36R · A sufficient condition stated in threshold events

[Reader's picture](missing.md) · [Screen](missing-protocol.md) · [Finite costs](missing-check.md)

## Claim

Use [36M, premises 1 and 2](silent-proof.md#premises-and-claim) with the entire family of circuits there, ordinary waves and vacuum. For several unknown modes replace premise 3 by independent copies of **one** single-mode preparation at a displacement at which

1. the chance of silence $p_0$ is less than one, and
2. on splitting a power fraction $b$ to a tap, the probability of tap click with main silence is $o(b)$ as $b\downarrow0$.

Then the unique positive optical state and all the threshold predictions of 36M follow. Neither a zero of the quiet scan nor an actual measurement of photon number is needed. The same conclusion holds if a source has some missing occupation with positive weight above that gap in the inferred one-mode table. Number symbols here denote coefficients of the one-mode representation. They do not assume a microscopic mechanism or an amount of action.

## From an absent slope to a reference

First reconstruct the one-mode table $H$ of the extra preparation by [36M](silent-proof.md#a-weak-tap-gives-the-local-inequality) using ordinary references alone. This uses only factorization of univariate polynomials. Move the chosen displacement to zero. Write $p_n=H_{nn}$ and $G(t)=\sum_n p_n t^n$. With vacuum on the other input the probability that the main output is blank is $G(b)$ by the passive rotation and the marginal law. Requiring both blank gives $p_0$. Thus the slope of the observed difference at zero is exactly $p_1$. The error in estimating the slope by a secant is at most $b$ since $\sum p_n=1$.

Let $k\ge2$ be the least index above 1 with $p_k>0$. Then $p_{k-1}=0$. More generally take the first occupied index after any gap. Necessarily $k\ge1$. Positivity of the one-mode table kills every entry in the row or column indexed by $k-1$.

Route a power fraction $t$ to a retained arm, $u$ to each of $k-1$ auxiliary arms and the balance to a guard, with $u>0$ fixed and $t+(k-1)u\le1$ for all sufficiently small $t$. Require silence at the guard, a first mark at each auxiliary output, and use the retained arm in the desired test. As in [36M](silent-proof.md#where-the-extra-input-comes-from) take the weak tap limits implementing these first marks at fixed $t$ inside the full joint inequality. There is no actual division by the frequency of a forbidden event.

The unnormalized retained coefficient with indices $i,j$ is
$$
u^{k-1} t^{(i+j)/2}
\sqrt{\frac{(i+k-1)!(j+k-1)!}{i!j!}}\ H_{i+k-1,j+k-1}.
$$
Each incoming occupation must supply exactly one in every auxiliary arm and none to the guard. This gives the factorials directly from the multinomial. An index zero makes the expression vanish. After division by $u^{k-1}t\,k!\,p_k>0$ the limit as $t\downarrow0$ is the table supported on $(1,1)$ with entry one. This works for $k=1$ with no auxiliary arms. For any finite test on the unknown signal, smooth that signal alone as in [36L](screen-proof.md#remove-the-analytic-hypothesis), extract first marks, then take the filter limit. At zero settings the final polynomial involves finitely many coefficients. The indicated limit is therefore sufficient inside the joint sign test even if the original source had unbounded support. Use independent copies for the slots in [36L, Eq. 4](screen-proof.md#first-suppose-the-kernel-is-entire) and finish its proof.

An actual zero of the quiet function gives a gap at index zero, recovering the earlier condition. A squeezed vacuum with nonzero squeezing has $p_0<1$, $p_1=0$ and a strictly positive Gaussian quiet function. It meets the new condition even though no displacement of that pulse has a quiet zero. Conversely a vacuum alone has zero slope and cannot supply a reference. The requirement $p_0<1$ is essential.

## Every pure noncoherent one-mode pulse works

A normalized one-mode table has a continuous quiet function tending to zero at infinity. Indeed finite number cutoffs give polynomials times the decaying Gaussian, and the response error is uniformly bounded by the trace-norm error of the cutoff. Its positive maximum is attained. Translate that point to zero. The vanishing gradient forces $H_{01}=0$ from the linear term of $e^{|z|^2}Q(z)$. A rank-one table has $p_0p_1=|H_{01}|^2$, hence $p_1=0$. If $p_0=1$, positivity and trace one force the translated vacuum, exactly a coherent wave before translation. Otherwise both conditions hold.

This argument also explains what fails for a general mixed state. A vanishing linear amplitude $H_{01}$ need not remove the diagonal weight $p_1$. A thermal input is a counterexample. Conversely the phase-randomized squeezed pulse has the same diagonal as the pure squeezed pulse and qualifies, despite being mixed. Under the stipulated controls a nonnegative mixture of ordinary waves has $p_1=\int e^{-|w|^2}|w|^2\,d\nu(w)$ at the translated origin. A zero forces the translated vacuum. Some resource beyond ordinary waves is still required for this route.

## Can the first relative term alone recognize purity?

Take two independent copies of a normalized one-mode table $\rho$. After a balanced splitter **discard the sum port**, and use the same small-tap slope on the relative mode. Its value $p^-_1$ is zero if and only if $\rho$ is rank one. This is about a different pulse from the single-input test above.

To prove this, write $\rho=\sum_j w_j|f_j\rangle\langle f_j|$ in its spectral representation, with positive weights and normalized entire functions in the occupation basis. For inputs $f,g$, balanced mixing gives $f((z+y)/\sqrt2)g((z-y)/\sqrt2)$. Its coefficient of the first power in $y$ is
$$
\frac{f'(z/\sqrt2)g(z/\sqrt2)-f(z/\sqrt2)g'(z/\sqrt2)}{\sqrt2}.
$$
The squared norm of this entire function of $z$ is the relative first probability, bounded by one because mixing is unitary on this pair of known inputs. No finite mean is needed. The classical mixture sums these norms squared with weights $w_iw_j$. A vanishing sum requires every numerator to vanish identically. Where $g$ is nonzero, $(f/g)'=0$. Analytic continuation gives proportional entire functions, excluding two orthogonal eigenvectors. The converse follows by setting $f=g$. This uses the ordinary two-input representation for independently reconstructed one-mode states, obtained simply by multiplying their quiet scans and rotating them.

For comparison all odd relative occupations sum to $(1-\mathrm{Tr}\rho^2)/2$ by [the known swap identity](parity-protocol.md). The single coefficient can be arbitrarily less informative at finite precision. Take the equal mixture of coherent waves at $\pm a$ with $a$ real. The relative output is vacuum half the time and has intensity $2a^2$ otherwise. Thus
$$
p^-_1=a^2e^{-2a^2},\qquad
\mathrm{Tr}\rho^2=(1+e^{-4a^2})/2 .
$$
As $a$ grows the first probability goes to zero while purity goes to one half. A pair sharing the same random choice would also give $p^-_1=0$ exactly without being independent. These are separate failures of a practical purity claim.

## Finite filter bound for the first available pair

Put power $b$ on the herald tap, $t$ on the retained port and $1-b-t$ on the guard. Require tap click and guard silence. For any one-mode table the acceptance probability is $G(t+b)-G(t)$. The weight of exactly one retained excitation and acceptance is $t[G'(b)-G'(0)]$. These equalities follow by multinomial expansion. For $t\le1/2$, $b+t\le .55$ the conditional probability, when defined, obeys
$$
\Pr(1\mid\mathrm{accept})\ \ge\
\frac{2p_2 t}{p_1+2p_2 t+3t^2+2b}.
$$
The desired joint weight is at least $2p_2tb$. In the denominator the contribution of exactly one tap excitation is $bG'(t)$, where $n t^{n-1}\le3t^2$ for $n\ge3$. For two or more tap excitations use the Taylor remainder $b^2\sup_{v\in[t,t+b]}G''(v)/2$. At $v\le .55$, $\binom n2 v^{n-2}\le 2$ for every $n\ge2$. Check $n=2,3,4$, then bound the successive ratio by $5(.55)/3<1$. This proves the claimed denominator.

An initial bound of $b^2$ on the remainder ignored binomial multiplicity. A three-excitation input gives $3tb^2+b^3$ and violates it at $t=1/2$. The bound above uses $2b^2$ and the stated domain. With $p_1=0$, $p_2>0$ and $b=o(t)$, the lower bound tends to one. With a fixed $p_1>0$, the exact weak-tap probability $2p_2t/G'(t)$ tends to zero as $t$ decreases. Loss before the filter can therefore reverse the benefit of stronger filtering.
