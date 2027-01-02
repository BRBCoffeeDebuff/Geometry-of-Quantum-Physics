# 62I · A source at the bottom of the band cannot stay empty

[Index](README.md) · [Prior work and test design](trapped-protocol.md) · [Program](trapped.py) · [Data](trapped-data.csv) · [Checks](trapped-tests.csv) · [Sharpness](trapped-sharp.csv) · [Random](trapped-random.csv) · [Chain](trapped-chain.csv) · [Replay](README.md#replay)

Two resonant modes can exchange a pulse perfectly. At one instant the source is empty. Wait again and the pulse comes back. Would infinitely many receiving modes make the departure permanent?

**No, if all the receiver energies are at or above the initial source mean.** A stationary component then carries at least half the initial spectral weight. One well-timed reading can still give zero, but there is a test that needs no carefully chosen time. Pick two times independently from the same uniform interval, wait their absolute difference and test the source once. The return probability averaged over this procedure is **at least one quarter**, however large the receiver and however long or short the interval.

![Instantaneous returns oscillate, while the average with randomized delays separates a one-sided receiver from a chain with a band on both sides](trapped.png)

This concerns one occupied direction and a fixed closed evolution. The receiver threshold is the bottom energy of the complement with its internal connections intact. It is measured relative to the starting mean. Ordinary positive physical energies can have either sign after this subtraction.

## The stationary part

Take the [62F model](spectrum.md#a-sharp-bound-for-one-initial-direction) with the source coordinate first. Shift the initial mean to zero and set $\hbar=1$ for the proof.
$$
H=\begin{pmatrix}0&g^\dagger\\g&B\end{pmatrix},
\quad B\ge\Delta I,\quad\Delta\ge0,\quad \|g\|=K>0.
$$
The initial unit vector is $e=(1,0)$. The coupling is bounded and $B$ may be unbounded and self-adjoint. Define $A(t)=\langle e,e^{-itH}e\rangle$ and $P(t)=|A(t)|^2$. The following is the scalar [known spectral rotation and bound-state result](trapped-protocol.md).

There is one simple eigenvalue $-\lambda<0$. Indeed
$$
\lambda=\langle g,(B+\lambda)^{-1}g\rangle
$$
has exactly one positive solution because the right side is positive decreasing to zero while the left side starts at zero and increases without bound. The Schur complement gives a resolvent at every other negative energy. An eigenvector before normalization is $(1,-(B+\lambda)^{-1}g)$. Its weight in the source obeys
$$
p=\frac{1}{1+\langle g,(B+\lambda)^{-2}g\rangle}
\ \ge\ \frac{\lambda+\Delta}{2\lambda+\Delta}
\ \ge\ p_*=\frac12\left(1+\frac{\Delta}{\sqrt{\Delta^2+4K^2}}\right).
$$
The first inequality uses $(B+\lambda)^{-2}\preceq (B+\lambda)^{-1}/(\Delta+\lambda)$. For the second use $\lambda(\Delta+\lambda)\le K^2$. Therefore $p\ge1/2$ even at threshold. For $K=0$ return is identically one.

At each individual time the remaining spectral mass $1-p$ can cancel at most that much of the amplitude, giving
$$
P(t)\ge(2p-1)^2\ge\frac{\Delta^2}{\Delta^2+4K^2}.
$$
A single receiving level at $\Delta$ attains the last bound at an odd half-period of relative phase. If $\Delta=0$ and complete departure occurs even once, equality in the resolvent estimate forces $g$ to lie in the zero eigenspace of $B$. The source then oscillates with one bright combination of receiving states. An infinite complement by itself cannot cure the return.

## An average that can be measured in finite time

Let $\rho$ be the full energy probability distribution in $e$. For $U,V$ independent uniform on $[0,S]$,
$$
\mathbb E P(|U-V|)
=\iint \operatorname{sinc}^2((x-y)S/2)\,d\rho(x)d\rho(y)
\ge \sum_{x}\rho(\{x\})^2\ge p_*^2,
$$
where $\operatorname{sinc} u=\sin(u)/u$ with value one at zero. Average the two phase factors for $U,V$ separately and use $P(-t)=P(t)$. Equivalently, this is the purity of the uniform time average of the source projector. The kernel is nonnegative everywhere. Simply averaging a single uniform delay has an oscillating kernel and this proof does not apply. The lower bound also holds for the difference of two independent draws from any common time law.

Dominated convergence gives the sum of squared atomic weights as $S\to\infty$. The ordinary uniform long-time average has the same limit by the identical argument with a single sinc kernel, a version of Wiener's theorem. Permanent departure, in the sense $P(t)\to0$, is therefore impossible. An atomless spectrum implies a zero long-time average. Pointwise decay needs a further argument, such as an integrable density.

### Can the universal average floor be raised?

No, if the duration range can grow. The lower number $p_*^2$ is an infimum over receivers and ranges, even at fixed $K,\Delta$. To see this, take any $p\in(p_*,1)$ and prescribe the **full source spectrum** to have one atom of mass $p$ at $-\lambda$ and a uniform band of total mass $1-p$ centered at $m$ with radius $h$. Set
$$
m=\sqrt{\frac p{1-p}\left(K^2-(1-p)h^2/3\right)},\qquad
\lambda=(1-p)m/p.
$$
Realize $H$ as multiplication by energy in $L^2(\rho)$ and $e$ as the constant one. Its mean is zero and variance is $K^2$. Every unit vector orthogonal to $e$ has weight at most $1-p$ in the atomic coordinate by projection. Hence its energy is at least $p(m-h)-(1-p)\lambda$. As $h\to0$ this tends to $K(2p-1)/\sqrt{p(1-p)}>\Delta$. Take $h>0$ small enough. This verifies the required compression bound, often missed when prescribing a spectrum.

For this fixed receiver the continuous contribution is $(1-p)e^{-imt}\operatorname{sinc}(ht)$, so even the instantaneous probability tends to $p^2$. Now let $p$ decrease to $p_*$. A finite grid with $n$ equally weighted band points leaves an extra $(1-p)^2/n$ in its long-time average. Taking the time limit in one finite device is different from irreversible escape. The [explicit approximants](trapped-sharp.csv) keep $K=1$ by using the actual discrete variance. The tested bound does not claim sharpness at a prescribed finite $KS$.

## Test and negative controls

Use independent fresh launches, $K=\hbar=1$ and $S=80$. Select each delay before measurement by the absolute difference rule. Keep all returns and misses in the denominator. With 2,000 launches, absolute bias allowance 0.02 and sampling radius 0.05, reject the one-sided static model if the measured return frequency is **below 0.18**. The one-sided sampling error is at most $e^{-10}<0.000046$ given calibration. Check the source state, losses, return projection, independence and timing electronics on separate runs. A small hardware offset added to every delay need not preserve the kernel. The exact 1/4 bound requires no estimate of $K$ or positive gap.

* At resonance the instantaneous return vanishes at $\pi/2$, while the randomized mean is 0.50008. Selecting a special time breaks the proposed test.
* The [62F half-line](spectrum.md#independent-continuous-spectrum-check) has receiving frequencies on both sides of the source. Its return is $[J_0(2t)+J_2(2t)]^2$ and tends to zero. Its randomized mean is **0.02106**. The missing lower modes would be a major calibration error.
* The [finite-chain controls](trapped-chain.csv) retain a nonzero long-time average. The 512-mode grids agree with the infinite chain within $10^{-9}$ at both tested long finite ranges. This does not establish the infinite-time limit from a simulation.

[Program](trapped.py) compares [direct time quadrature and spectral kernels](trapped-tests.csv) and [960 random matrix tests](trapped-random.csv) using scalar roots, diagonalization and direct exponentiation, seed 621109 and tolerance $10^{-9}$. The [plot samples](trapped-data.csv) are deterministic. An oscillator array gives the same normalized intensities. Interpreting them as single-launch probabilities uses the ordinary quantum rule.

**Decision.** The stationary component follows from established spectral geometry. A finite observation with randomized timing can expose a wrong threshold assumption. To let a single closed source decay completely we must at least allow receiving energies below the starting mean. It remains to see how the initial energy distribution reappears in whatever leaves.
