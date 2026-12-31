# 41Z · Exact two-rate classification under a trace calibration

[Picture](tworates.md) · [Protocol](tworates-protocol.md) · [Checks](tworates-check.md)

In [41Y's positive-frequency model](rankrow-proof.md) call the two positive amplitude decays $b\le B$. With equal input traces and an exact continuous pitch row at each setting, a pure source is determined against all positive competitors for every input **if and only if $B=2b$**.

Sufficiency is the $r=1$ equal-trace case of 41Y. Repetition gives just one row, which fails already for two pure states by [41X](widths-proof.md). For necessity rescale the frequency by $b$, obtaining $1,c=B/b$ with $c>1$. The unitary map $f(x)\mapsto\sqrt b\,f(bx)$ preserves the storage fractions when both pitch and decay are divided by $b$.

## A common construction

Write $u=x-2,v=y-2,d=u-v$, $A=4c,K=2(1+c)$ and

$$
 P(d)=(2-id)(2c-id)=A-iKd-d^2.
$$

Let $h(x)=P_4(u/w)$ on $|u|\le w$, zero elsewhere, with $P_4$ the Legendre polynomial and $0<w<1$. Use $s=\int u^2 h^2/\int h^2=39w^2/77$, by the Legendre recurrence. Seek a Hermitian kernel $D(x,y)=h(x)h(y)P(d)B(u,v)$.

For a polynomial of degree at most four in each variable, the [41X division argument](widths-proof.md) reduces each row to evaluation of the polynomial at $u=a-2-i\beta$, $v=a-2+i\beta$, times a nonnegative factor. Hence the rates $\beta=1,c$ are blind. In each construction $B(u,u)$ integrates to zero against $h^2$, giving equal traces. Inertia is determined by the coefficient matrix in monomials because the weighted monomials are independent. One negative and three positive eigenvalues give the desired pure state and orthogonal mixture by splitting into signs and normalizing by the common trace.

We use elementary Hermitian elimination. A null coordinate with nonzero pairing to another coordinate splits off one positive and one negative direction. The remaining form is its orthogonal complement modulo that null coordinate. This follows by using the paired coordinate to cancel the coupling and subtracting a multiple of the null coordinate to make the partner null too.

## Rates closer than a factor of two

For $1<c<2$ take

$$
 B=(u+v)^2+i\eta (u-v)-4s,\qquad \eta=K/9 .
$$

The highest-degree part is $-u^4+2u^2v^2-v^4$. The quartic coordinate pairs only with the constant and has zero diagonal. Remove that pair. The cubic coordinate then vanishes. On the linear and quadratic coordinates the remaining matrix is

$$
 \begin{pmatrix}2A-2K\eta-8s&i(K-3\eta)\\-i(K-3\eta)&2\end{pmatrix}.
$$

Its determinant is $4A-8K^2/9-16s=(16/9)(2-c)(2c-1)-16s$. Choose $w$ small enough for positivity. This gives inertia $(3,1)$ with one null direction. For $c\ge2$ this attempted construction fails.

## Rates farther apart

For $c>2$ use the [41Y example](rankrow-proof.md) with variable parameter

$$
 B=uv-it(u-v)-s,\qquad t=4(1+c)/9.
$$

After the cubic null coordinate and its partner are removed the remaining quadratic coefficient is 2. The determinant on the evaluation row $u=-it$ and the quadratic coefficient row is

$$
 (t^2+s)\big[8(t-1)(c-t)-t^2-s\big]
 =(t^2+s)\big[(8/9)(2c-1)(c-2)-s\big].
$$

It is positive at sufficiently small $w$. For $c\le2$ this form fails instead. In the two successful ranges $w^2=.01\min(1,|c-2|)$ works throughout. Both families at $c=2$ give two positive and two negative eigenvalues, consistent with the pure-state theorem.

## Meaning of the exceptional ratio

The two sources can be perfectly separated by another measurement at **every** nonexceptional ratio. Thus an arbitrarily small uncertainty interval about two that contains a different ratio admits a worst-case trace-distance-one ambiguity. This conclusion permits the sources to depend on the actual calibration. It does not bound rates for a fixed class of pulses of prescribed bandwidth, and it does not establish stable recovery even at exactly two. The [time translation obstruction](polescan-proof.md) persists.
