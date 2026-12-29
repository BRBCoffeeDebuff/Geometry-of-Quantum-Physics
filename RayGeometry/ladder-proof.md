# 34F · Recovering links and a counterexample with repeated levels

[Read the physical question](ladder.md) · [Literature and stated scope](ladder-protocol.md) · [Numerical implementation](ladder.py)

## 1. Setup

Let $N$ be the free clock with eigenspaces $\mathcal H_n$ at integers $n\ge0$, $\dim\mathcal H_0=1$. Here $N$ counts free energy units. It is unrelated to the freely adjustable intermediary action of Note 12. Write
$$
H(z)=N-z B-\bar z B^\dagger,\qquad B:\mathcal H_n\longrightarrow\mathcal H_{n+1},
\qquad \|B|_{\mathcal H_n}\|\le C\sqrt{n+1}.
$$
Then $\|Bv\|\le C\|(N+1)^{1/2}v\|$ and the adjoint has the analogous $N^{1/2}$ estimate. The perturbation is infinitesimally form bounded with respect to $N$. Use the closed lower bounded form on $\operatorname{Dom}\sqrt N$. With finite-dimensional levels the embedding of this domain with the form norm into the Hilbert space is compact, so the ground is attained and an isolated simple ground has a positive, possibly small, gap. Time advance conjugates $H(z)$ to $H(e^{-it}z)$. Suppose the lowest energy is $-u$ for $u=|z|^2$ throughout a disk about zero. By [34E §1](force-proof.md#1-a-finite-change-of-force), the free mean in any minimizing state is $u$, and the sudden excess between any pair in the disk is $|x-y|^2$.

## 2. Simple levels force the oscillator

Assume every level has dimension one. Choose phases with $B|n\rangle=w_n|n+1\rangle$, $w_n\ge0$. Put $z=r>0$ real. Let $T_j$ be the restriction in the sense of forms of $H(r)+uI$ to levels $j$ and above, $j\ge1$. For small $r$ all these tails are strictly positive. Indeed $\|(N+1)^{1/2}v\|\le\sqrt2\|N^{1/2}v\|$ and $\|v\|\le\|N^{1/2}v\|$ there. The relative size of the perturbation of $N$ is at most $2\sqrt2 Cr+u$. This also shows, by inverting the bounded relative perturbation, that
$$
m_j(u)=\langle j|T_j^{-1}|j\rangle\longrightarrow1/j.
$$

Minimizing over the tail with a fixed first coordinate (the [Schur complement](ladder-protocol.md)) gives
$$
m_j^{-1}=j+u-u w_j^2 m_{j+1}.
$$
The vacuum complement must vanish because the full form has a zero eigenvalue while the tail is strictly positive. Thus $0=u-u w_0^2m_1$. Letting $u\downarrow0$ gives $w_0^2=1$, hence $m_1=1$ identically near zero. If $m_j=1/j$, the recurrence gives $w_j^2m_{j+1}=1$. The limit forces $w_j^2=j+1$, and then $m_{j+1}=1/(j+1)$. This is an induction at fixed positive radius small enough for all tails. No assumed lowering eigenvector was used. Now
$$
\langle v,(H(z)+u)v\rangle=\sum_{n\ge0}|\sqrt{n+1}\,v_{n+1}-zv_n|^2
$$
forces the familiar coefficients $z^n/\sqrt{n!}$ times a common factor. The gauge with positive vacuum component gives the [34A kernel](clock-proof.md). A finite ladder cannot have this response on any open disk, since its last link vanishes.

A link at index $j$ enters the vacuum complement through $j+1$ factors of $u$. Changing just that link cannot affect any lower-order term. More explicitly, at energy $-u$ perturbing $w_j^2$ by $\delta$ away from $j+1$ changes the vacuum complement by $-\delta u^{j+1}/(j+1)!+O(u^{j+2})$, since each preceding inverse contributes its two limiting denominators and an intervening squared link. The complement has derivative $-1$ in the trial energy at $u=0$. Thus the ground energy error has the same leading term. Resolvent series converge for small $r$ by the relative norm bound, and parity gives even powers. Finitely many susceptibility coefficients never verify the whole infinite ladder.

## 3. A connected source with repeated levels

Use coordinates $(v_0,a,c,b_1,b_2,\ldots)$ of energies $0,1,2,1,2,\ldots$. Take the form
$$
\begin{aligned}
Q_z(v)={}&|a-zv_0|^2+|\sqrt2 c-za|^2+|b_1-\bar z c|^2\\
&+\sum_{n\ge1}|\sqrt{n+1}\,b_{n+1}-z b_n|^2.
\end{aligned}
$$
Expansion gives exactly $Q_z=H(z)+uI$ as forms. Here $B$ raises $0$ to $a$ with weight 1, $a$ to $c$ with weight $\sqrt2$, $b_1$ to $c$ with weight 1 and $b_n$ to $b_{n+1}$ with weight $\sqrt{n+1}$. The conjugate inside the third square is essential for these signs. The links obey the growth bound. Starting from the vacuum and applying $B$ and $B^\dagger$ reaches $a$, then $c$, then the combination $\sqrt2 a+b_1$ and hence $b_1$ and the entire chain. Even cyclicity for the algebra of both links does not rescue the inference.

Each square vanishes for, and only for, a multiple of
$$
f(z)=\left(1,z,z^2/\sqrt2,\left(\frac{u z^n}{\sqrt{2n!}}\right)_{n\ge1}\right).
$$
This vector is in the common form domain at every finite force. Thus the simple ground energy is exactly $-u$ everywhere. Its squared norm is
$$
F(u)=1+u+\tfrac12u^2e^u.
$$
The vacuum law is $1/F(u)$ instead of $e^{-u}$. For all $u>0$, $F(u)>e^u$, since the coefficient of $u^k$ for $k\ge3$ is $k(k-1)/(2k!)>1/k!$. At fixed $u$, the free energy has weight $1$ at zero, $u$ at $a$, $u^2/2$ at $c$ and $u^2u^n/(2n!)$ at $b_n$, all divided by $F$. Summation gives mean $u$ and variance $u-u^3/F(u)$.

For $t=\bar x y$ the vacuum-gauge kernel is
$$
K(x,y)=\frac{1+t+t^2/2+|t|^2(e^t-1)/2}{\sqrt{F(|x|^2)F(|y|^2)}}.
$$
An initial implementation used $|t|^2/2$ for the $c$ term. It passed real collinear checks and failed the independent quarter-turn test. The squared phase at level two fixes the term to $t^2/2$. The loop phase for $0,x,y,0$ is $\arg K(x,y)$, since both vacuum factors are positive. These differences cannot be removed by basis changes or phase choices.

## 4. An exact local violation

At a positive real radius $r$, a component is proportional to $r^m$ before normalization. The normalized radial derivative has squared norm $\operatorname{Var}(m)/u$ and is orthogonal to the state. This is the limiting squared chord divided by $(dr)^2$. Here $m=N+2I_b$ on the list of components, where $I_b$ indicates the second arm and has probability $p_b=u^2(e^u-1)/(2F)$. Direct summation gives $\operatorname{Cov}(N,I_b)=u^3/(2F)$. Hence
$$
\lim_{h\to0}\frac{1-|K(r,r+h)|^2}{h^2}
=1+\frac{u^2}{F}+\frac{4p_b(1-p_b)}{u}>1 .
$$
Using the [spectral bound](force-proof.md) in reverse order with the final force fixed at $r$ shows its gap must be **strictly below one** at every such $r$. The model respects the bound when the true gap is used. The free phase variance falls below the coherent value at the same time as radial sensitivity rises above it.

## 5. Independent checks

[Direct eigensolutions](ladder-data.csv) build the raising matrix from links and never use the analytic state in the Hamiltonian. At radius 0.5 the new gap is about 0.648607. Changing the ordinary third link to $0.8\sqrt3$ shifts the energy by 0.00208845 there, while preserving clock covariance. This control fails exact response. [Dimension refinement](ladder-cutoff.csv) records the maximum of the energy, mean, variance and vacuum errors against the specified analytical values. For the faulty control the reference is the ordinary oscillator. At radius 2 the second source misses $10^{-8}$ at cutoff 24 and passes at 32. All exact cases at cutoff 48 pass. Finite truncations themselves break the premise.

[Overlap checks](ladder-pairs.csv) include a signed reversal, a small radial step, the withheld 0.3 and complex shifts. Evolution for time 0.41 is checked separately against a new diagonalization at the rotated input. The 0.3 quarter turn gives probability 0.834919 and phase 0.090485 for the second source. [Trial counts](ladder-test.csv) use the gap of probabilities $\Delta$, bias $\Delta/4$ and $\lceil8\log(100)/\Delta^2\rceil$ independent preparations. These are prospective costs. Numerical scans provide no sample of physical trials.
