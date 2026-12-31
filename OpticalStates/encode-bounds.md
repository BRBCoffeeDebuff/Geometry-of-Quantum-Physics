# 39N · Certifying one failure and two sufficient readings

[Reader](encode.md) · [Operator definitions](encode-proof.md) · [Certificate checker](encode_cert.py) · [Integer arrays](encode-rational.csv) · [Results](encode-proof.csv)

The following bounds include all square-integrable inputs of norm at most one and zero mean, for price $1/8$. They require no assertion about the accuracy of a singular-value algorithm. It only suggests the vectors to check.

## Cell representation

For $n$ equal bins use orthonormal coordinates $\sqrt n\,\mathbf1_j$, where $\mathbf1_j$ is the indicator of bin $j$. Thus coordinates are **not** the heights of the steps. The past index increases with age. Let $Q$ take bin averages, $P$ remove the mean, and $P_n$ denote the matrix subtracting the average coordinate. Use $A_n,C_n$ for the self kernel plus $I/8$ and the cross kernel in the full bin basis, respectively, before applying $P_n$. Between the opposite sides of the cut the kernel uses the **sum** of the coordinates. Within one side it uses the **difference**.

Each row of the [integer arrays](encode-rational.csv) divided by $10^9$ specifies a row of a two-column sensing matrix $U$ and a two-column response matrix $W$. Their columns sum to zero. In both checks $\|U\|_F<2$ and $\|W\|_F<1/5$, where the subscript denotes the square root of the sum of squared entries.

Matrix entries are $n$ times a corner difference of the primitive from [39M, §4](afford-proof.md). When $f_j=f(j/n)$ there, the cross entries are $n(2f_{i+j+1}-f_{i+j}-f_{i+j+2})$. For the self interaction use $n(2f_{|i-j|}-f_{|i-j+1|}-f_{|i-j-1|})$ plus the diagonal price. Compute these using the same 55-digit logarithms and truncation to units $10^{-21}$. Even for $n=512$, $|\log d|<7$ on the nonzero distances and the conservative corner bound $10^{-18}$ still applies. The resulting matrices $\widehat A,\widehat C$ each differ from the exact matrices by at most $\epsilon=4n^2\,10^{-18}$ in Frobenius norm. All subsequent certificate calculations use integers and rational arithmetic. The proof arrays and checker can be used without the numerical solver.

## One number fails

Take $n=32$. For a coefficient vector $z\in\mathbb R^2$, use past $Uz$ and trial response $Wz$. Its gain over silence is $z^\mathsf{T}Gz$, where
$$
G=-W^\mathsf{T}C_n U-U^\mathsf{T}C_n^\mathsf{T}W-W^\mathsf{T}A_n W .
$$
The two input vectors are independent by the positive determinant of $U^\mathsf{T}U$. At the approximate matrices the smaller diagonal entry of $\widehat G-0.00015 U^\mathsf{T}U$ exceeds the absolute off-diagonal entry by more than $2.16\times10^{-5}$. Matrix errors change its operator norm by at most $(2\|U\|_F\|W\|_F+\|W\|_F^2)\epsilon<3\epsilon$. The exact difference is therefore positive definite. On every unit past in this plane the **optimal** gain over silence is greater than 0.00015, since it must do at least as well as the trial response.

For any single continuous reading there is a unit antipodal pair in this plane producing the same reading. By the [cost identity](encode-proof.md), the average excess for a common output on that pair is at least the gain over silence on either member. This already proves failure at tolerance 0.0001. The 32-bin plane is a subset of the full continuum input ball.

## Two numbers suffice

Take $n=512$, $h=1/n$. Let $x$ be the coordinates of $Q f$ and play back $w$ with coordinates $W U^\mathsf{T}x$. Its norm is less than one. The half-gradient of the objective on zero-mean returns is $r=Aw+Cf$. The gap above the exact optimum is $\langle r,A^{-1}r\rangle\le\|r\|^2/\lambda$.

On cell inputs the cell residual matrix is $R=P_n(C_n+A_n W U^\mathsf{T})P_n$. Double centering in the checker subtracts row and column sums and restores the grand mean. With the approximate entries it gives $\|\widehat R\|_F^2<0.0016^2$. Thus $\|R\|\le0.0016+2\epsilon$.

Two sources of unresolved structure remain. All norms below are $L^2$ or induced operator norms.

1. The contribution from $f-Q f$ to $Qr$ has norm at most $(h/\pi)\|f-Q f\|$. Indeed the adjoint of the cross potential maps into functions whose derivative has norm at most the norm of its input by the [full-line Hilbert transform argument](afford-proof.md). Apply cell Poincaré on the past side and duality. Hence by the two-term Cauchy–Schwarz inequality
   $$
   \|Qr\|^2\le\big(\|R\|\|Qf\|+(h/\pi)\|f-Qf\|\big)^2
   \le\|R\|^2+h^2/\pi^2.
   $$
2. Since the return is a step function, the within-cell residual is the within-cell part of the complete log potential. Its derivative norm is at most $\sqrt{\|f\|^2+\|w\|^2}\le\sqrt2$. Thus $\|(I-Q)r\|^2\le2h^2/\pi^2$.

The two residuals are orthogonal. With $9<\pi^2$ the excess satisfies
$$
J_f(w)-J_f(w_f)
\le 8\left[(0.0016+2\epsilon)^2+\frac{3}{9n^2}\right]
<0.000031 .
$$
This is a guarantee for the explicit two-number controller, not just an existence theorem.

## Reading the numerical refinement table

The [grid table](encode-grid.csv) also reports a general estimate at other prices for the ideal cell singular vectors. Restricting input and output to cells gives a lower bound $\sigma_{k+1,n}^2$ by the antipodal argument, since the gain over silence cannot decrease when the full response space is allowed. For the upper bound use the cell optimum for the **actual** past, including its unresolved part, as an intermediate orthogonal projection in the $A$ norm. Its norm is at most $\|C\|/\lambda$. The exact cross kernel satisfies
$$
\|C\|^2\le\pi^{-2}\int_0^1\int_0^1 \log^2(a+x)\,da\,dx
\le\pi^{-2}(1/4+\log^2(2)/2)<1/(2\pi^2).
$$
The within-cell estimate of 39M therefore bounds the squared error of this projection by $h^2(1+1/(2\pi^2\lambda^2))/(\pi^2\lambda)$. In the cell space the omitted input contributes at most $h\|(I-Q)f\|/(\pi\sqrt\lambda)$ in the $A$ norm by the adjoint bound above. The discarded modes on $Qf$ contribute at most $\sigma_{k+1,n}\|Qf\|$. Square their sum by Cauchy–Schwarz and add the orthogonal projection error. The resulting allowance is exactly the remainder column of the table. The floating-point values there are numerical estimates. The primary two decisions above have independent rational checks.
