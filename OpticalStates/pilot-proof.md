# 39P · An exact integer threshold for measuring one amplitude

[Reader](pilot.md) · [Prior work](pilot-protocol.md) · [Numerical certificate](pilot_cert.py) · [Checks](pilot-check.md)

## 1. State, target and resource

In the coordinates of [39N](encode-proof.md) set $f(a)=+1$ on age $0<a<1/2$ and $-1$ on the older half. The input history is $tf$ for unknown $-1\le t\le1$. The optimum is $t w_f$ and the cost of any real zero-mean response $w$ above that optimum is
$$
\ell(t,w)=\|w-tw_f\|_A^2,\qquad
A=H+I/8,\qquad w_f=-A^{-1}Cf,\qquad K=\|w_f\|_A^2 .
$$
With the scalar report $c=\langle w,w_f\rangle_A/K$ we always have $\ell(t,w)\ge K(c-t)^2$. Equality holds for $w=cw_f$. The receiver may clip the scalar to $[-1,1]$ when proving a lower bound. Hence a lower bound for a bounded real estimate applies to every waveform decoder.

The source provides $m$ coherent states $|t\rangle^{\otimes m}$ of a known mode, where annihilation amplitude is real relative to a given phase standard. These are freshly prepared states. Splitting one pulse into $m$ parts at fixed energy does not do this. A unitary mixing on the copies gives one $|\sqrt m\,t\rangle$ and vacua. The mean received signal occupation is $mt^2$. Common known transformations, ancillas independent of $t$, and arbitrary joint measurements ending in a classical decision are allowed. The detector cannot access a separate record of the input. The criterion is
$$
\sup_{|t|\le1}\mathbb E_t\ell(t,w)\le 10^{-4}.
$$
It differs from the [strict classical guarantee](message.md). If the protocol could instead guarantee the cost on every trial, the disjoint balls of radius 0.01 about $\pm w_f$ would give an error-free sign test. Their corresponding coherent states have overlap $e^{-2m}>0$ at finite $m$. Such a test is impossible. The [binary note](pilot-sign.md) gives the quantitative failure probability.

**Units and interpretation.** The optical input can encode a classical task label. Alternatively let the coherent displacement be the signed power-normalized step itself, with its shape and timing known. Its action at $t=1$ is $\log(2)/\pi$ in energy-cap times duration units by integrating the log kernel on the two halves. Setting that product to $\pi\hbar/\log 2$ gives one mean signal photon under the usual free-field convention $\overline n=\mathcal A/\hbar$. This imports $\hbar$ and the coherent-state model. An apparatus seeing only a local piece of this physical field is a restriction of the joint measurement for the **lower** bound. Access to the complete mode for the **upper** bound is an extra grant. The objective scores the classical label and reply. It is not an energy balance for measuring and then regenerating the incident field.

## 2. Enclose the response without assuming a grid optimum

Use the [stored trial return](pilot-template.csv) $y$ of 1,024 steps with orthonormal cell coordinates divided by $10^{10}$. The return field heights are 32 times those coordinates. Put $b=\|y\|_A^2$, $q=-\langle y,Cf\rangle$. Then
$$
K\ge 2q-b,\qquad
\ell(t,cy)=b(c-t)^2+2t(c-t)(b-q)+t^2\|y-w_f\|_A^2.
$$
Using [the cell bounds of 39O](message-proof.md), with $n=1024,\ \epsilon=4n^2\,10^{-18}$, the checker finds $2q-b>0.00466,\ b<0.004665,\ |b-q|<10^{-9}$. It computes the coordinates of the half-gradient $P_n(A_n y+C_n f)$ with the rounded kernels. Their norm is below $10^{-8}$ and the matrix error adds at most $2\epsilon$. The energy $\|y\|^2$ is below 0.05. No past structure is omitted here. Thus by the Hilbert transform and cell Poincaré argument
$$
\|y-w_f\|_A^2\le8[(10^{-8}+2\epsilon)^2+(1+\|y\|^2)/(9n^2)]<9\,10^{-7}.
$$
In particular $0.00466<K<0.004666$. The integer checks and [data](pilot-bounds.csv) include the mismatch of the rounded trial function.

## 3. Ten fail even with unlimited reply choices

For orientation, apply [van Trees](pilot-protocol.md) with density $\cos^2(\pi t/2)$ on $[-1,1]$. It vanishes at the endpoints and has prior Fisher information $\pi^2$. The state derivative has squared norm $m$ and zero inner product with the state by differentiation of $\langle s|t\rangle^m=e^{-m(s-t)^2/2}$. The Fisher information of any measurement is at most $4m$ by Cauchy–Schwarz on each effect. Integrating the joint score against the estimation error gives one by parts, so the mean squared error is at least $1/(4m+\pi^2)$. This excludes nine copies but leaves ten open.

For ten use the nine values $t_j=(j-4)/4$ for $0\le j\le8$, with prior probabilities proportional to squares of
$$
v=(2,4,5,6,6,6,5,4,2).
$$
These weights are only a mathematical test of worst-case error. Let $V$ have columns $v_j|\sqrt{10}\, t_j\rangle/\|v\|$ and let $D=\operatorname{diag}(t_j)$. Their real Gram matrix is
$$
G_{ij}=(V^*V)_{ij}=v_i v_j e^{-5(i-j)^2/16}/\|v\|^2 .
$$

Let $E$ be the first moment of the reported scalar under any measurement. Its second moment operator is at least $E^2$, since the integral of $(cI-E)\,M(dc)\,(cI-E)$ is positive for a normalized positive operator valued measure $M$. Thus the prior mean squared error is at least $\|EV-VD\|_F^2$. For any real skew-symmetric matrix $B$, $VB$ is orthogonal to $EV$ in the real Hilbert–Schmidt inner product, since $V^*EV$ is Hermitian. Expanding the nonnegative square $\|VD-EV-VB\|_F^2$ gives
$$
\mathbb E(c-t)^2\ \ge\ 2\operatorname{tr}(B^T G D)-\operatorname{tr}(B^T G B).
$$
This is a dual form of the usual quadratic measurement bound. No finite photon cutoff enters.

An explicit $B$ is given by successive diagonals above the main diagonal in hundredths,

~~~text
13 16 18 18 18 18 16 13
-7 -7 -9 -8 -9 -7 -7
 4  5  5  5  5  4
-3 -3 -4 -3 -3
 2  2  2  2
-2 -1 -2
 1  1
-1
~~~

The [checker](pilot_cert.py) sandwiches each exponential by Taylor polynomials of degrees 119 and 120 at zero. For nonnegative arguments of $e^{-x}$ the remainder signs follow from Taylor's theorem. Substitution with rational interval endpoints yields a lower bound above 0.0218028. Using only 0.0217, for at least one of the nine states the mean excess exceeds
$$
0.00466(0.0217)=0.000101122>0.0001 .
$$
Extra copies can always be ignored, so fewer copies also fail. A finite reference or access deadline cannot improve this lower bound in the stated model.

## 4. Eleven suffice with 32 reports

Measure the real quadrature $X=(a+a^\dagger)/2$ of the concentrated state, whose mean is $\sqrt{11}\,t$ and variance $1/4$. Use $u=X/\sqrt{11}$. It is normal with variance $1/44$. Divide the real line by 31 thresholds $0.07j$ for $-15\le j\le15$. In the 16 nonnegative bins from the origin outward report the following values in thousandths, reflecting oddly on the negative half,

~~~text
34 100 165 232 299 366 429 494 562 627 687 746 813 881 936 981
~~~

The outer bins extend to infinity. Ties have zero Gaussian probability. Send the index in five bits and play $cy$. This is a possible decoder here. No claim is made that five bits are required on this one-dimensional subfamily.

Let $R(t)=\mathbb E_t(c-t)^2$. The [table](pilot-grid.csv) encloses its grid maximum near 0.020837. Here is the interpolation and arithmetic check.

* Evaluate the normal probabilities by differences of the CDF at offsets that are multiples of 0.001 with magnitude at most 2.05. Starting at CDF $1/2$, integrate $\sqrt{22/\pi}\exp(-22x^2)$ by composite Simpson quadrature with node spacing 0.0005. The absolute fourth derivative is below 50,000 using $\sqrt{22/\pi}\,44^2(3+12/e+16/e^2)$, by maximizing powers times the Gaussian. The composite error is below $2.05(0.0005)^4(50000)/180$. Correctly rounded 48-digit Decimal exponentials and square roots, the [enclosed digits of pi](afford-proof.md), and at most 2,050 positive panel sums contribute below $10^{-38}$ before truncating to $10^{-12}$. The CDF error is below $10^{-10}$, so the risk error is at most $32\cdot4\cdot2\cdot10^{-10}$.
* Differentiate under the integral, holding the decision bins fixed. The first and second derivatives of the shifted density have $L^1$ norms at most $\sqrt{44}$ and $2\cdot44$. Since $|c-t|\le2$, $|R''|\le2+8\sqrt{44}+8\cdot44<412$. Linear interpolation adds at most $412(0.001)^2/8$. Symmetry covers the negative half. The combined upper bound is below 0.021.

Consequently at every amplitude, including the endpoints,
$$
\mathbb E_t\ell(t,cy)<0.004665(0.021)+4\,10^{-9}+9\,10^{-7}=0.000098869.
$$
This settles the integer preparation count for the specified coherent model. The count need not be the same with a finite reference, a different accuracy criterion, a different input family, or a requirement to complete the response using only a local measurement.
