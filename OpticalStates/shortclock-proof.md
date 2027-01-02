# Absolute sidelobes, signed subtraction and a short-duration limit

[Reader](shortclock.md) · [Checks](shortclock-check.md) · [Literature and protocol](shortclock-protocol.md)

Use $a=Ld>0$, $x=L(\lambda-2)$, and $u=s/L\in[0,1]$. In [52S](clockwindow-proof.md) the normalized centered response was one. Now tolerate a known bound on the **absolute** response outside $|x|<a$. For any probability law on $u$ set $F(x)=\mathbb E\cos(xu)$. The minimum possible exterior supremum of $|F|$ is $b=1/\cosh a$. This is the [continuous Chebyshev pattern](shortclock-protocol.md). The one-sided and absolute optimization problems are distinct.

## Short proof and an executable sampler

Consider $G(z)=F(\sqrt{z^2+a^2})$. It is entire by evenness, of exponential type at most one since $|\sqrt{z^2+a^2}|\le |z|+a$, and bounded on the real axis by the exterior supremum $B$. The [Bernstein derivative inequality](shortclock-protocol.md) gives $|G^{(n)}(0)|\le B$. Expanding the even Taylor series at $ia$ yields $1=G(ia)\le B\cosh a$.

For equality take a particle moving at speed one for one unit of auxiliary time, reversing direction at Poisson rate $a$. Choose either initial direction equally and condition on an even number of flips. Use the absolute final displacement as $u$. This is only a method of choosing settings. The trace of the tilted two-state propagator retains exactly the trajectories returning to their original direction. Cancelling the common no-jump factor gives
$$F(x)=\frac{\mathrm{tr}\exp\begin{pmatrix}ix&a\\a&-ix\end{pmatrix}}{2\cosh a}
=\frac{\cosh\sqrt{a^2-x^2}}{\cosh a}.$$
The matrix squares to $(a^2-x^2)I$. Outside the interval the numerator becomes an ordinary cosine. Zero flips give an atom of mass $b$ at one. With $2k>0$ flips, uniform ordered event times give a uniform simplex of gaps. The fraction spent in the original direction has law $\mathrm{Beta}(k+1,k)$. Fold twice that fraction minus one to its absolute value. Summing the beta densities with weights $a^{2k}/((2k)!\cosh a)$ gives the interior density $ab I_1(a\sqrt{1-u^2})/\sqrt{1-u^2}$ by the power series of the modified Bessel function.

## What this guarantees

The joint relative and common reading now satisfies $3(P_+-1/2)\le w+b(1-w)$, where $w$ is the wanted interval weight. For a full-strength positive sampling law with $0<a\le\pi$ the response at the boundary is at least $\cos a$. Thus the best one-sided gap lies between $1-\mathrm{sech}\,a$ and $1-\cos a$. Both are $a^2/2+O(a^4)$ as $a\to0$. At larger angles the distinction matters. At $a=\pi$, [Logan](clockwindow-proof.md) attains exterior upper bound zero even though the absolute sidelobes cannot all vanish.

Alternatively keep the relative projector and choose the new sampler with probability $1/(1+b)$ or take zero common turn and reverse the bit with probability $b/(1+b)$. The effective response $(F-b)/(1+b)$ is nonpositive outside and has center $c=(1-b)/(1+b)=\tanh^2(a/2)$. For a signed law of total variation at most one, net center $c'\ge0$ and nonpositive exterior, its positive mass is at most $(1+c')/2$. Therefore $c'\le(1+c')(1-\cos a)/2$ at the edge when $0<a<\pi/2$. It follows that $c'\le\tan^2(a/2)$. Both bounds start at $a^2/4$. We have not determined either one-sided optimum at arbitrary positive $a$.
