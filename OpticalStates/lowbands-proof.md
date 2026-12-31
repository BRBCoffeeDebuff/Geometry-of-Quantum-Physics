# 43H · All finite products from separate current laws

[Reader](lowbands.md) · [Literature and design](lowbands-protocol.md) · [Checks](lowbands-check.md)

## 1. Result and reduced premises

Let finitely many centered Hermitian fields $J_i$ act on the same chiral line with positive Hilbert metric, common invariant Wightman polynomial domain, tempered moments at all orders, translations $e^{itP}$ with $P\ge0$, unique invariant cyclic vacuum $\Omega$, and **mutual** disjoint-support locality as in [42Z](shortcomm-proof.md). Assume only the individual relations
$$
 [J_i(f),J_i(g)]=2i\gamma_i\int f g'\,I,\qquad \gamma_i\ge0 . \tag{1}
$$
They may be obtained separately from 42Z or [43B](meanpower-proof.md) on each component's own vacuum sector, then extended by joint local separation. In particular it suffices to impose 43B's energy inequality for each single component on superpositions through two insertions of **that component alone**. No joint oscillator realization, a priori mixed commutator or joint energy budget is required.

For every fixed finite word with Schwartz smears,
$$
 \sup_{r>0}\|J_{i_1}(D_r f_1)\cdots J_{i_l}(D_r f_l)\Omega\|<\infty ,
 \qquad D_r f(t)=f(t/r). \tag{2}
$$
The constant can depend on all the tests, the strengths and the length. It is not uniform in length. This suffices to remove the extra length-four assumption in [43G](maxpair-proof.md). Even the simultaneous two-letter bound of 43D follows, so that its entire argument and those of 43E–43G apply, apart from any reference to the value of a joint calibration constant.

## 2. Lowering in an interval of frequencies

Take a vacuum word $\xi$ whose Schwartz smears have compact Fourier support of summed radii at most $E$, or any finite sum of such words. With $\widehat h(p)=\int e^{-ipt}h(t)\,dt$ let $a=J_i(h)$ for a test supported **in Fourier space** in $[d,D]$, $d>0$. This is a lowering operator. Translating the entire word for $a^m\xi$ gives spectrum contained in $(-\infty,E-md]$ by the sum-of-frequencies argument in [43B §2](meanpower-proof.md). In detail, $h(t-s)$ contains the factor $e^{-ips}$ under Fourier synthesis, whereas the spectral action is $e^{isP}$. Each factor contributes its negative Fourier support. Thus $a^m\xi=0$ when $md>E$. No assumed spectral projection preserves the domain.

Write $a^*=J_i(\bar h)$ on the common domain. By (1),
$$
 [a,a^*]=cI,\qquad c=\frac{\gamma_i}{\pi}\int_d^D p\,|\widehat h(p)|^2dp .
$$
If $a^{m+1}\xi=0$, then $\|a\xi\|^2\le mc\|\xi\|^2$. Induct from $m=0$. Apply the preceding bound to $a\xi$ and use
$$
 \|a\xi\|^2=\langle\xi,a^*a\xi\rangle\le\|\xi\|\sqrt{\|a^2\xi\|^2+c\|a\xi\|^2}.
$$
This proves the induction, including $c=0$. Also $\|a^*\xi\|^2=\|a\xi\|^2+c\|\xi\|^2$. For a real shell $h+\bar h$ this yields
$$
 \|J_i(h+\bar h)\xi\|\le
 \sqrt c\left(\sqrt{\lfloor E/d\rfloor}+\sqrt{1+\lfloor E/d\rfloor}\right)\|\xi\|. \tag{3}
$$

## 3. Soft shells and the missing zero

Initially let $f$ be real Schwartz of Fourier radius $B>0$. Choose a monotone even smooth low pass $\chi$ equal to one at $|p|\le1$ and zero at $|p|\ge2$. In the following monotone means nonincreasing for $p\ge0$. Use shells with multipliers $\chi(p/(2d))-\chi(p/d)$ at $d=B2^{-j}$, $j=1,2,\ldots$. They telescope to one away from zero on the given band. Each shell lives at $d\le|p|\le4d$. On its positive part,
$$
 \sqrt c\le \sqrt{15\gamma_i/(2\pi)}\,d\,\|\widehat f\|_\infty .
$$
Since $\sum_j(d+\sqrt{Ed})$ converges, (3) gives absolute norm convergence on the fixed vector and, for a numerical $C$,
$$
 \|J_i(f)\xi\|\le C\sqrt{\gamma_i}\,\|\widehat f\|_\infty
 (B+\sqrt{EB})\|\xi\| . \tag{4}
$$
To justify writing the full field on the left we must identify the norm limit. The Fourier remainder $\widehat f_\epsilon=\widehat f\,\chi(p/\epsilon)$ generally **does not** converge to zero in Schwartz topology if $\widehat f(0)\ne0$.

Write $\xi=A\Omega$ for a polynomial word. Move $J_i(f_\epsilon)$ through $A$ inside a matrix element against any fixed polynomial vector $\eta$. The last term is bounded in modulus by $\|A^*\eta\|\|J_i(f_\epsilon)\Omega\|=O(\epsilon)$ by the individual two-point law from (1), positivity and centering. In each remaining term the commutator with one letter is supported on the diagonal $t=u$ by mutual locality. Multiply the tests there by a fixed smooth compact cutoff $\theta(t-u)$ equal to one near zero. In the time domain $\|\partial^k f_\epsilon\|_\infty=O(\epsilon^{k+1})$. The product
$$
 f_\epsilon(t)\,\theta(t-u)\,g(u)
$$
tends to zero in Schwartz space on the two variables, since $g$ is Schwartz and $t-u$ stays bounded. The other tests are fixed. Temperateness kills every such matrix element. This reasoning does not require the mixed commutator to be either a scalar or a known local field.

Thus the remainder is weakly zero on a dense set of bras. The shell sum already converges in norm. Its difference from $J_i(f)\xi$ is consequently zero. This proves (4) and locates the use of mutual locality. Band-limited tests away from zero alone would miss an additive time-independent operator.

## 4. Scaling and general words

For $D_rf$ the radius is $B/r$ and the Fourier supremum is $r\|\widehat f\|_\infty$. If the preceding input word is also scaled its nominal cap is $E/r$. These three changes cancel in (4). Work from the rightmost letter to the left for arbitrary band-limited words. Complex letters follow by splitting into real and imaginary parts. No energy bound on a whole family of superpositions of different components was used.

For general Schwartz tests decompose each into a low pass and successive smooth differences at radii $2^n$, $n\ge1$. This time keep the whole low pass, including zero. The series converges in Schwartz topology. Iterating (4) costs only powers of the radii and their sums, while the higher pieces have Fourier suprema decreasing faster than any power. Absolute convergence of the vector sums uniformly in $r$ follows for fixed length. Tempered continuity identifies the sums with the required words at every fixed $r$. This proves (2).

## 5. Closure beyond the original components

There is a further structural consequence. Include, inductively, any finite set of fields $Z_{AB}$ obtained as in [43E §2](separated-proof.md) by extracting a mixed commutator of previous fields with a cutoff. At each stage these local fields have tempered moments by the partition argument there and are finite sums of original words on compact tests. Under simultaneous dilation use the **same dilated cutoffs** as in [43G §2](maxpair-proof.md). Thus (2) supplies all needed product bounds at the next stage. Each finite family admits 42Z on real combinations and [43D](mixedprobe-proof.md) on pairs. The centered fields, modulo zero fields, consequently have
$$
 \{A(f),B(g)\}= [A,B]_{\rm int}(fg)+2\,\Gamma(A,B)\int f g'\, I ,
$$
where $\{\, ,\,\}$ denotes the operator commutator divided by $i$. The internal bracket is alternating and bilinear. Equality of fields follows already from equality of their vacuum vectors on all tests by local separation.

The vacuum covariance coefficient $\Gamma$ is a positive definite real inner product after taking the quotient. Jacobi on three original or generated fields gives internal Jacobi by centering, and its scalar part gives
$$
 \Gamma([A,B]_{\rm int},C)\int fg h'
 +\Gamma([B,C]_{\rm int},A)\int gh f'
 +\Gamma([C,A]_{\rm int},B)\int hf g'=0 .
$$
Taking each profile in turn constant on the others' supports shows all three coefficients agree. Thus the metric is invariant. By the [43F bound](repeatline-proof.md),
$$
 \|[A,B]_{\rm int}\|_\Gamma^2
 \le 8\pi\big(\|A\|_\Gamma^2\|B\|_\Gamma^2-\Gamma(A,B)^2\big) .
$$
It follows that the internal bracket extends continuously to the real Hilbert completion, giving a Hilbert–Lie algebra. This last statement is about the metric algebra. It does not itself extend every field as a self-adjoint operator for every completed direction, integrate the algebra to a group, or classify the allowed embeddings of a measured pair. Once an algebra and its metric are given, cyclic vacuum moments of its original finite words are fixed by the adjacent exchanges and positive spectrum of 43G §3.

**Scope.** The one-field assumptions include either a current commutator for each component or the earlier premises that force it. The proof does not derive the common positive Hilbert space, the existence of local chiral fields, the value of an action unit, the choice of internal algebra, or a rule for a detector to make records.
