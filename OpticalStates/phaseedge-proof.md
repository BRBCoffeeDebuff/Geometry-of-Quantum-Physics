# 43Q · A quantitative two-port bound, and the failure of length alone

[Guide](phaseedge.md) · [Screen](phaseedge-protocol.md) · [Tests](phaseedge-check.md)

## 1. A continuous coherent register

Let $\psi(t)$ be a periodic unit vector of class $H^1$ in a complex Hilbert space, $0\le t\le2\pi$. The angle $t$ indexes branches of one controlled preparation, all fed with the same amplitude. Denote their normalized average by an overbar. Use Fourier modes $e^{-ikt}$ and report label $k$ (physical rotor shift $-k$ in [43P](phasebill-proof.md)). The controller implements the specified **vector** phases. The ordinary Fourier measurement gives
$$
 p_k=\|\psi_k\|^2,\quad A=i\langle\psi,\psi'\rangle,\quad
 v^2=\|\psi'\|^2-A^2,\quad \mu=\bar A=m+\beta,\quad m=\lfloor\mu\rfloor,\quad0\le\beta<1 .
$$
Here $A$ is real, $v$ is Fubini–Study speed, and $2\pi\beta$ is the geometric phase modulo a turn in the indicated convention. A change $\psi\mapsto e^{i\chi}\psi$ subtracts $\chi'$ from $A$. One can make the connection constant, with the same mean, by integrating $A-\mu$. Realizing that change is an experimental operation on the control paths.

Parseval gives $\mathbb E K=\mu$, $\mathbb E K^2=\overline{\|\psi'\|^2}$. Therefore
$$
 \boxed{\delta=\overline{v^2}+\operatorname{Var}_t A-\beta(1-\beta)
             =\sum_k(k-m)(k-m-1)p_k\ge0.} \tag{1}
$$
Each factor product on the right is nonnegative on integers. It is at least two outside $m,m+1$. With $b$ the law with masses $1-\beta,\beta$ there,
$$
 \Pr(K\notin\{m,m+1\})\le\delta/2,\qquad d_{\rm TV}(p,b)\le\delta. \tag{2}
$$
For the second bound write $j=k-m$. Each exterior mass contributes its own mass at $j$, minus $(1-j)$ times that mass at zero and minus $j$ times it at one, to the signed difference in shifted coordinates. Its half $\ell^1$ cost is $\max(j,1-j)$ per unit, at most $j(j-1)$. Sum by the triangle inequality. The constants are sharp. For $0<\beta<1$, use weights $(1-\beta+\epsilon,\beta-2\epsilon,\epsilon)$ on three orthogonal modes of indices $0,1,2$, with $0<\epsilon<\beta/2$. Then the two errors are $\epsilon,2\epsilon$ and $\delta=2\epsilon$.

Choosing the constant-connection lift proves $\overline{v^2}\ge\beta(1-\beta)$ for the rays alone. Parameterizing by constant speed gives the [known isoholonomic length inequality](phaseedge-protocol.md)
$$
 L\ge 2\pi\sqrt{\beta(1-\beta)}.
$$
For a rectifiable loop remove constant segments before arclength parameterization, with a constant loop treated separately. Equality of the **length** is insensitive to retiming. Equality of the squared-speed bound requires constant speed. Equality in (1) also requires the chosen reference to have constant $A$. In that case the vector has only two adjacent Fourier modes. Constancy of the norm forces their coefficient vectors to be orthogonal by the first Fourier coefficient of the norm squared. At $\beta=0$ only $m$ occurs. A full turn of scalar phase changes which integer is used.

## 2. Two minima fail to select the binary law

Set $z=e^{-it}$, $B_a(z)=(z-a)/(1-az)$ for $0\le a<1$ and
$$
 \psi_a=(\sqrt{1-\beta},\sqrt{\beta}B_a),\qquad 0<\beta<1/2.
$$
The clock $\phi$ defined by $B_a=e^{-i\phi}$ has positive speed $(1-a^2)/|1-az|^2$ with mean one and mean square $(1+a^2)/(1-a^2)$ by the Poisson series. Thus $A=\beta\phi'$, $v=\sqrt{\beta(1-\beta)}\,\phi'$. Every loop has the same shortest length. The harmonic cost $\mathcal D(\psi)=\mathbb E|K|$ of [43P](phasebill-proof.md) is at least $|\mu|$ for the specified mean, and at least $\beta$ even allowing other integer origins since $\beta<1/2$. Equality holds for every $\psi_a$ since no negative harmonics occur.

The expansion $B_a=-a+(1-a^2)\sum_{n\ge1}a^{n-1}z^n$ gives
$$
 p_0=1-\beta+\beta a^2,\quad p_n=\beta(1-a^2)^2 a^{2(n-1)}\ (n\ge1),
 \qquad \Pr(K\ge2)=\beta(1-a^2)a^2.
$$
For $a=.6,\beta=.30$ this gives .06912. The two terms $\overline{v^2},\operatorname{Var} A$ are .44625 and .10125. Compensation of the variable connection by $e^{i\beta(\phi-t)}$ leaves excess .23625 because the path speed still varies. Even at $a=0$, adding a scalar factor $e^{.7i\sin(2t)}$ leaves the **ray** motion untouched while adding .98 to the variance of the connection.

## 3. A finite meter using only adjacent comparisons

Use $d\ge3$ coherent equal paths with periodic labels and known unit vectors $\psi_j$ including their controlled phases. Let
$$
 Z=\frac1d\sum_j\langle\psi_j,\psi_{j+1}\rangle
   =\sum_k p_k e^{-2\pi i k/d},\qquad
 p_k=\left\|\frac1d\sum_j e^{2\pi i kj/d}\psi_j\right\|^2 .
$$
The identity follows by discrete orthogonality. This is the [regular polygon of roots](phaseedge-protocol.md). All labels now refer to residues. For $Z\ne0$ choose adjacent vertices bracketing its argument. Relabel their indices 0 and 1 by rotating $Z$ accordingly. Put $h=\pi/d$, $e^{ih}Z=|Z|e^{-i\theta}$, $-h\le\theta\le h$, and
$$
 G_d=\cos h-\cos(3h)>0,\quad
 \Delta=\cos h-|Z|\cos\theta,\quad q=\tfrac12(1+\tan\theta/\tan h).
$$
The angular ray meets that edge at the barycentric probabilities $(1-q,q)$. With $x_k=(2k-1)h$ reduced to $[-\pi,\pi]$,
$$
 \Delta=\sum_k p_k(\cos h-\cos x_k),\qquad
 \boxed{\Pr(K\notin\{0,1\})\le\Delta/G_d,\quad
 d_{\rm TV}(p,(1-q,q,0,\ldots))\le 2\Delta/G_d.} \tag{3}
$$
Indeed every outside term has $|x_k|\ge3h$. For the second bound put $w_k=(\sin x_k-\tan\theta\cos x_k+\sin h+\tan\theta\cos h)/(2\sin h)$. Then $\sum p_k w_k=q$, with $w_0=0,w_1=1$. An exterior unit contributes at most $\max(1,w_k,1-w_k)$ in total variation by the same argument as in (2). For $|x|\ge3h$,
$$
 \frac{|\sin x|+\sin h}{\cos h-\cos x}=\cot((|x|-h)/2)\le\cot h.
$$
Thus $|w_k|$ and $|1-w_k|$ are at most $(\cos h-\cos x_k)(\cot h+\tan h)/(2\sin h)=2(\cos h-\cos x_k)/G_d$, also at least one as an upper bound. This proves (3). Leakage is sharp for any exterior mass only at the neighboring exterior vertices. For the total variation constant, trying to approach vertex 0 with a small exterior mass at 2 can leave slack. For example at $d=8$ this gives $w_2\to 2\cos(2h)=\sqrt2$ as $\theta\to-h$.

To attain the factor two choose mass $\epsilon$ at 2 and the rest near **vertex 1**, choosing mass $2\epsilon$ at 0 and $1-3\epsilon$ at 1. The argument approaches vertex 1 from within the sector since the rotated imaginary part toward 0 is $\epsilon\sin(2h)>0$. Then $\theta\to h$, $w_2\to(\sin 3h+\sin h+\tan h\,G_d)/(2\sin h)=2$. The TV ratio tends to two. For $d=3$ use the same argument with $3h=\pi$. At $Z=0$ the angular selection fails. Direct projection onto any chosen edge normal still bounds leakage, possibly vacuously.

When all individual overlaps are nonzero, first measure their phases $\alpha_j$ and implement relative phase increments $-2\pi\beta_d/d-\alpha_j$, where $\beta_d=-\arg\prod\langle\psi_j,\psi_{j+1}\rangle/(2\pi)\bmod1$. They sum to a multiple of a full turn. This makes all edge arguments equal, so the measured loop phase and average edge magnitude determine $Z$. With no such adjustment the average complex overlap itself is needed. The polygon phase fraction generally differs from $q$ and from the continuous $\beta$. None of these claims identifies an individual integer within a residue.
