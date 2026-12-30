# Sharp first-step probability at a calibrated weak exchange

[Guide](onemove.md) · [Screen](onemove-protocol.md) · [Checks](onemove-check.md)

## Claim

Two modes have fixed joint count $N\ge1$. Resolve the receiver count $k$ before a passive lossless mixer and $k'$ after it. The fraction of intensity coupled between the modes is $1/N$, including the swap at $N=1$. Then for every initial preparation

$$
\boxed{\Pr(k'=k+1)\le(1-1/N)^{N-1}}
$$

with value one at $N=1$. Equality requires all initial weight on $k=0,N-1$ and any such preparation achieves it. The upper bound tends to $e^{-1}$. It refers to a **net** increase. From $k=N-1$ the mean transfer is negative for $N>2$ even though this particular outcome ties for first. No fixed receiver gain is being imposed on that preparation.

The initial count reduces the test to a convex combination of definite input splits, even if a partner was present. The mixer cannot depend on the count result. Input and output phases have no effect. It suffices to treat a real rotation with one-particle matrix having rows $(c,-s),(s,c)$ in store-first order, $s^2=1/N,\ c^2=1-s^2$. The case $N=1$ is immediate. Below take $N\ge2$.

## 1 · Two coefficient identities

Put $u=s^2/c^2=1/(N-1)$, $L_k=(k+1)(N-k)/N$. Define

$$
g_k=\sum_{r\ge0}(-u)^r{ k\choose r}{N-k\choose r},\qquad
y_k=\frac{k+1}N\sum_{r\ge0}(-u)^r{k\choose r}{N-k\choose r+1}.
$$

Expanding the two creation-operator powers with normalized number states, the diagonal amplitude is $c^N g_k$ and the first upward amplitude is $s c^{N-1}\sqrt N\, y_k/\sqrt{L_k}$. The squared probability relative to the edge value is therefore $y_k^2/L_k$. The coefficient $(k+1){k\choose r}{N-k\choose r+1}$ equals $(r+1){k+1\choose r+1}{N-k\choose r+1}$, giving the reflection symmetry about $(N-1)/2$. The split $k=N$ has no upward step.

For $0\le k\le\lfloor(N-1)/2\rfloor$ write

$$
a_k=(N-2k)/N,\quad b_k=\frac{N-2k-1}{(N-1)L_k},\qquad
y_k=y_{k-1}+a_k g_k,\quad g_{k+1}=g_k-b_k y_k .
$$

Here $g_0=1,y_{-1}=0$, so $y_0=1,g_1=0$. For the first recursion subtract the two coefficients of $(-u)^r$ in $Ny_k$ and $Ny_{k-1}$ and cancel factorials to get $(N-2k){k\choose r}{N-k\choose r}$. For the second, the coefficient of $(-u)^{r+1}$ in $g_{k+1}-g_k$ is $(N-2k-1){k\choose r}{N-k\choose r+1}/(N-k)$. This proves both updates.

## 2 · All large sizes, no continuum approximation

Assume $N\ge256$. Work from $k=1$ to the last index $K$ satisfying $N-2K\ge10$. On this range

$$
r_k=b_k/a_k=\frac{N}{N-1}\frac{1-1/(N-2k)}{L_k}
$$

is decreasing and positive, and $r_1\le (256/255)^2/2<.505$. For a frozen pair of coefficients the two updates preserve a quadratic form. In particular the following expressions agree exactly,

$$
E_k=g_k^2+b_k g_k y_{k-1}+r_k y_{k-1}^2
=g_{k+1}^2+b_k g_{k+1}y_k+r_k y_k^2 .
$$

One can also write $E_k=g_k^2+r_k y_{k-1}y_k$. At $k=1$ it equals $r_1$. Completing the square, with $\ell=1-.505/4$, bounds both $g_{k+1}^2$ and $r_k y_k^2$ by $E_k/\ell$ since $b_k^2/r_k=a_k^2r_k\le.505$.

For $1\le k<K$ denote decreases by $\Delta r=r_k-r_{k+1}>0$ and $\Delta b=b_k-b_{k+1}$. Then

$$
E_{k+1}-E_k=-(\Delta b)g_{k+1}y_k-(\Delta r)y_k^2
\le \frac{(\Delta b)^2}{4\Delta r}\frac{E_k}{\ell}.
$$

Since $\Delta b=a_k\Delta r+(2/N)r_{k+1}$, the coefficient before $E_k/\ell$ is at most $\Delta r/2+2 r_{k+1}^2/(N^2\Delta r)$. The numerator factor in $r_k L_k$ decreases. Thus $\Delta r\ge r_{k+1}(L_{k+1}-L_k)/L_k$ and

$$
r_{k+1}^2/\Delta r\le \frac{N^2}{(N-1)(N-2k-2)} .
$$

Sum the coefficients, bounding the reciprocal sum by $1+\log N$. Using $1+x\le e^x$ and monotonicity of $(1+\log N)/(N-1)$,

$$
E_k\le .505\exp\left[(.505/2+2\cdot6.55/255)/\ell\right]<.717.
$$

As $r_k L_k\ge.9$, it follows that $|y_k|/\sqrt{L_k}\le\sqrt{.717/(.9\ell)}<1$ for every index through $K$.

There are at most five central steps left. Initially $|g_{K+1}|\le\sqrt{.717/\ell}<1$. To bound subsequent increments without assuming a bound on $g$, note that $c^N g_k$ is a diagonal entry of a unitary. A sharper short induction suffices here. While $|g_k|\le1$, each remaining increment of $y$ is at most $9/N$, and $|y_k|<\sqrt{L_k}$ follows from
$$
\sqrt{.717/(.9\ell)}+45/(256\sqrt{256/5})<.99
$$
since $L_k$ increases and is at least $N/5$ there. Each ensuing increment of $g$ is at most $9/[(N-1)\sqrt{N/5}]$. Even five of these added to $\sqrt{.717/\ell}$ keep $|g|<1$, closing the induction. Reflection finishes the large-size argument. Constants here are deliberately loose.

## 3 · Finite certificate

For $2\le N<256$ the remaining inequality is an integer comparison. Set $D=(N-1)^k$ and
$$
Y=(k+1)\sum_{r=0}^k(-1)^r(N-1)^{k-r}{k\choose r}{N-k\choose r+1}.
$$
Check $Y^2<N(k+1)(N-k)D^2$ for $1\le k\le\lfloor(N-1)/2\rfloor$. This is a finite computer-assisted part of the proof. [The certificate](onemove.py) forms the sum by Horner's rule, checks the recurrences against it with integer fractions and asserts the equivalent strict comparison at each split. No rounded table entries are used. It also checks beyond the cutoff. A minimal independent replay is

~~~python
from math import comb
for n in range(2, 256):
    for k in range(1, (n-1)//2+1):
        y = (k+1)*sum((-1)**r*(n-1)**(k-r)*comb(k,r)*comb(n-k,r+1)
                      for r in range(k+1))
        assert y*y < n*(k+1)*(n-k)*(n-1)**(2*k)
~~~

This proves the stated strictness and optimum. The count ladder entered in the number basis. Changing the mixing rule can invalidate the inequality, and a clock test without the first count can observe a different property.
