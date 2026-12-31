# Sector by sector, one photon obstructs exact compatibility

[Reader](paidref.md) · [Checks](paidref-check.md) · [Literature and protocol](paidref-protocol.md)

## A transmitted clock

Use the four [50T signals](areacost-proof.md) and a reference of amplitude $\sqrt L$. Multiply **all modes together** by a common independent uniform phase on each launch, with no other record of that phase. Let $B=n+L>0$, $r=n/B$, $h=m/n$ for $n>0$. The reference and both paths use the same frequency, for total mean action $\hbar B$ above vacuum. Assume ideal unrestricted measurements on this launch before the question and the same uniform score as [50S](pulsebits-proof.md).

The number expansion of a coherent state has terms proportional to $e^{ik\theta}$. Integration deletes terms connecting different total counts $k$. The weights are Poisson with mean $B$, independent of the symbol. Each sector is a pure symmetric power of the normalized three-mode amplitude. Compressing any measurement to these blocks leaves the score unchanged, and optimal block measurements combine by direct sum. This is the [known sector reduction](paidref-protocol.md).

For fixed $k$ the multinomial probabilities per photon are $1-r,r(1+h)/2,r(1-h)/2$. Let $p_j$ be the mass of the difference of signal occupations modulo four. The phase step is diagonal with eigenvalues $i^j$. Put
$$a_k=(1-r+ihr)^k,\qquad b_k=(1-2r)^k.$$
The generating function gives $p_0-p_2=\Re a_k$, $p_1-p_3=\Im a_k$, $E=p_0+p_2=(1+b_k)/2$, $O=1-E$. Apply 50S to these masses, then average. Early success in this sector is $(1+\sqrt{1-b_k^2})/2$.

## Exact classification at finite power

For $h=0$, all $a_k$ are real and $|a_k|\le E$ because no signal photons is one of the even events. The [equality criterion](pulsebits-proof.md) holds in every sector. For any $h\ne0$ and $n,L>0$ use just $k=1$. Then $p_0=1-r$, $p_2=0$, $p_{1,3}=r(1\pm h)/2$. The other sectors have nonnegative late penalties, so
$$P_{\rm early}-P_{\rm late}\ \ge\
e^{-B}\sqrt{nL}\left(1-\frac{\sqrt{1+h}+\sqrt{1-h}}{2}\right)>0$$
by strict concavity. Without signal or without reference opposite labels are identical after phase averaging. Either score is $1/2$ in these cases.

For $n=L>0$, $b_k=0$ when $k\ge1$. The equality test for $k\ge2$ is $4|a_k|^2\le1$, true since $|a_k|^2=((1+h^2)/4)^k\le2^{-k}$. Thus the displayed bound is exact. The common early score is $1-e^{-B}/2$.

## Which geometry survives?

The classical boundary distances before discarding phase are unchanged when adding the same clock. The squared quantum fidelity of adjacent **phase-averaged** states is now
$$\left(\sum_k e^{-B}\frac{B^k}{k!}|a_k|\right)^2
=\exp[2(\sqrt{L^2+m^2}-B)],$$
by taking the trace norm of the blockwise product of positive square roots. It depends on area. The [pure-state counterexample](areacost.md) concerned equal squared overlaps too. Do not use that stronger conclusion for these mixed states.

As $L\to\infty$ at fixed $n,h$, $k/B\to1$ in probability, $a_k\to e^{-n+im}$ and $b_k\to e^{-2n}$. Continuity and boundedness recover 50T. Increasing signal at fixed reference has a different meaning. With one active path, swapping signal and reference sends $j$ to $-j$ up to a common phase, so the roles of $L,n$ in the optimum are interchangeable. For fixed $|h|<1$ and $n\to\infty$, $|a_k|\to0$ and $|b_k|\to e^{-2L}$ in probability, so the limiting score for either timing is $(1+\sqrt{1-e^{-4L}})/2$.
