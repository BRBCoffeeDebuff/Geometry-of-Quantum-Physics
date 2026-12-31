# Sharp incident excitation density for an unknown pulse time

[Reader](onepacket.md) · [Prior art and comparison](onepacket-protocol.md) · [Numerical audit](onepacket-check.md)

## Statement

In the [47X one-output delay model](earlylate-proof.md), shift exactly one incident bin $j\in\{0,\ldots,M-1\}$ by real coherent amplitude $\pm a$, $a>0$ fixed, one use. A single preparation independent of the sign and bin has total mean incident excitation $n_M$, counting every occupied incident bin including padding. Allow arbitrary protected side information prepared jointly, arbitrarily long collection and any joint readout, without access to the discarded port. No interaction with the signal between shift and interferometer. Require the probability of a wrong sign to tend to zero as $M\to\infty$ for independent uniform sign and time. A miss counts as an error.

**The least possible asymptotic cost is**

$$
\liminf_{M\to\infty}\frac{n_M}{M}\ \ge\ \frac{\pi^2}{64a^2}.
$$

There is a sequence attaining equality as a limit, uniformly for all signs and times, using one prepared temporal mode and no retained partner. For Gaussian incident marginals the necessary and sufficient budget condition is instead $n_M/M\to\infty$. Here sufficiency means existence of a strategy within the cap. These are results for photon number before a prescribed shift, in a discrete common-carrier model.

## 1 · Converse for all readers

Divide possible arrivals into disjoint blocks of a fixed length $k$, dropping a final incomplete block. Let $v$ be the unit constant direction on one block. For any bin $j$ in it, the difference of the two hypotheses can be written

$$
2a{\bf e}_j = r+h,\qquad r=\frac{2a}{\sqrt{k}}v,\quad \sum_i h_i=0 .
$$

The discrepancy $h$ can be imitated through the unused port with a coherent amplitude $z$ of bounded cost independent of $M$. Indeed $z_i-z_{i-1}=h_i+h_{i-1}$ with zero initial constant. It returns to zero after the block. Each partial sum of $h$ has magnitude at most $2a$, so $\|z\|^2\le16a^2(k+1)=K_k$. In the actual collected input-output relation $C h=D z$.

Even if $j$ is disclosed **after preparation**, compare the two physical output states by substituting a displacement difference $r$ at the incident input and $z$ at the auxiliary input. The collected joint states including the partner are unchanged after adjusting a common displacement. Purify before the channel. Their squared overlap in this comparison is at least $e^{-K_k}|\chi_{\rm in}(r)|^2$. Hence the conditional fair sign error obeys

$$
p_j\ge \tfrac14 e^{-K_k}|\chi_{\rm in}(r)|^2.
$$

If $m_v$ is the mean population of the block mode, the uncertainty and orbit length argument of [47W §1](edgecost-proof.md) implies

$$
\arccos|\chi_{\rm in}(r)|\le (2a/\sqrt{k})(\sqrt{m_v+1}+\sqrt{m_v})
\le (2a/\sqrt{k})\sqrt{4m_v+2}.
$$

Suppose the average error tends to zero. For every fixed $k$ and $0<\epsilon<1$ the fraction of full blocks with $|\chi_{\rm in}(r)|>\epsilon$ tends to zero by the first bound, which applies to every site of such a block. Each remaining block must have $m_v\ge k(\arccos\epsilon)^2/(16a^2)-1/2$. The mode directions of disjoint blocks are orthogonal, so their populations sum to at most $n_M$. Let $M$ grow first, then $\epsilon$ decrease to zero, then $k$ grow. This proves the coefficient. Interchanging those limits without a rate is unsafe because the prefactor $e^{-K_k}$ may be extremely small.

**Gaussian inputs.** With $k=1$ there is no discrepancy. If $m_j$ is the incident occupation at $j$, the Gaussian characteristic function gives $p_j\ge e^{-4a^2(4m_j+2)}/4$, even with a general purification and measurement. Jensen's inequality gives the same bound with $n_M/M$ for the average. Reliable recognition needs unbounded budget density.

## 2 · A single temporal direction

Set the real output weight $w$ equal to one on indices $0,\ldots,M$. Use linear ramps to zero in $r_0$ steps at each end, $r_0\to\infty$ and $r_0/M\to0$. Here $r_0$ is a positive integer. The squared norm and the unused-port weight are

$$
S=\|w\|^2=M+\frac{2r_0}{3}+\frac{1}{3r_0},\qquad
\|D^*w\|^2=\frac{1}{2r_0}.
$$

Prepare only the incident mode $C^*w/\|C^*w\|$. Read the output mode $w/\sqrt S$. Its exact channel is pure attenuation of power $t=1-1/(2r_0 S)$ with an output displacement $\pm x$, $x=a/\sqrt S$, independent of arrival, since every candidate contributes two equal half copies on the plateau. Arbitrary components of the input shift orthogonal to this channel disappear on tracing the other outputs. This uses $M+2r_0-1$ output bins. Preparation and collection start earlier than the first possible signal.

A squeezed vacuum with budget $n_M$ has output position variance $[1-t+t/(\sqrt{n_M+1}+\sqrt{n_M})^2]/2$ and means $\pm\sqrt2 x$. Its standardized margin diverges for $n_M/M\to\infty$, proving Gaussian sufficiency.

## 3 · A phase measurement at finite density

Use the even superposition of coherent states with imaginary amplitudes $\pm iA$, normalized by $\sqrt{2(1+e^{-2A^2})}$. Its mean excitation is $A^2\tanh(A^2)$. Choose

$$
A=\frac{\pi}{8\sqrt t\,x}.
$$

Displace the output by $-x$, then declare plus on even photon number, minus on odd. With remaining displacement $q=0$ or $-2x$ the parity expectation is

$$
\Pi(q)=e^{-2q^2}
\frac{e^{-2tA^2}+e^{-2(1-t)A^2}\cos(4\sqrt t\,Aq)}
 {1+e^{-2A^2}} .
$$

To obtain this, split each coherent component at the effective beam splitter. Tracing the lost mode multiplies the off-diagonal terms by its overlap $e^{-2(1-t)A^2}$. Parity reflects a coherent amplitude through zero. The diagonal overlaps contribute $e^{-2(tA^2+q^2)}$ and the two cross overlaps acquire opposite phases $4\sqrt t A q$. This uses the [known cat rotation](onepacket-protocol.md).

The cosine is $+1$ for plus and $-1$ for minus. Now $A^2/M\to\pi^2/(64a^2)$, $x\to0$, and $(1-t)A^2\to0$ because the ramps grow. The two conditional errors $(1-\Pi(0))/2$ and $(1+\Pi(-2x))/2$ both vanish. Thus the arbitrary-reader bound is sharp. An exact cap at the limiting density times $M$ can also be met by trimming $A$ to the square root of that cap. Its relative change tends to zero so the phase still approaches the desired value.

**Controls.** Abrupt ends $r_0=1$ leave $(1-t)A^2$ bounded away from zero. Any further constant power loss after the mixer makes the interference term vanish in this design. More generally a fixed additional loss gives a strict error floor for any reader even at known location, by [47V](lostfield-proof.md) with transmission uniformly below one. The argument assumes coherent superposition, a phase reference, accurate mode preparation and a parity measurement. It neither produces the measurement law nor calibrates a universal action.
