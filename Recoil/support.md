# 28F · When can an entire sequence be explained by independent preparations?

[Plan](../RESEARCH_PLAN.md) · [Prior work](support-protocol.md) · [General proof including zeros](support-proof.md) · [Exact tests](support.py) · [Identical pulses](identical.py) · [Weak pulses](weak.py)

Imagine a row of identical sources. Each has one step to give. Send them, one by one, through the same receivers. Store each source with its output and keep the alternatives coherent. Could we have prepared these outputs separately if we were allowed to coordinate them beforehand by drawing common instructions at random?

For this model there is a simple answer. **Look at the amplitude for leaving without transferring.** It has both a size and a phase. As each additional step is stored, this amplitude must be multiplied by exactly the same complex number, whose magnitude is at most one. When all transfer histories are possible and the pulses are identical, that rule is necessary and sufficient. With forbidden histories there is a [more general test](support-proof.md).

Here is an example. Suppose the survival amplitudes for zero, one and two extra steps already stored are $1/2,1/3,2/9$. The multiplier is always $2/3$. Independent preparations with shared randomness suffice for three launches. Change only the last amplitude to $-2/9$. **Every time and port count has the same probability** under the ordinary recorded protocol. The coherent triple is now entangled. An instrument that erases the timing distinctions in a controlled basis can reveal this. Actually measuring and keeping the timing record removes the interference in the output registers.

![The first transfer probabilities of resonant and exponential survival models are similar for weak pulses. The ideal determinant detecting entanglement approaches zero as the sixteenth power of the pulse area.](support.png)

## A useful failure of a simple approximation

With two empty oscillators let every pulse have resonant area $A=1/4$ radians in the [28C convention](urn.md). The first transfer has probability .061209. An exponential survival approximation gives .060587. Both formulas predict that the second transfer is more likely after a first success. They agree about the separability of the **first pair**. They disagree about the coherent triple.

The reason is that multiplication of the survival amplitudes has to agree *exactly* across occupations. It does in the exponential model. It fails for the resonant pulse, however weak, on the first positive branch. The [three-register determinant](train.md) is about $-1.03\times 10^{-13}$ in this example. A tiny determinant is a poor target for a direct measurement. Its sign is useful for reasoning about the ideal model. The stronger [three-pulse design](train.md) remains the better prospective test.

## Short theorem for identical pulses

Use [the train model](train.md) with $L\ge2$, m equivalent ports and fixed initial receiver total K. The apparatus phases and the basis convention for the receiver operators are fixed throughout. The output registers include their respective sources. They are called **fully separable** when their density matrix is a probability mixture of tensor products of individual register states. This permits arbitrary classical correlations. No measurement of transfer times is made before the final test.

Write $f_j,g_j$ for survival and transfer amplitudes at total $K+j$, with $|f_j|^2+|g_j|^2=1$. Assume both are nonzero for $j=0,\ldots,L-1$. Every launch implements this same rule. Then the whole output is fully separable if and only if

$$
f_j=f_0 z^j\quad(0\le j<L),\qquad |z|\le1.
$$

This concerns full separability. Failure need not mean genuine L-party entanglement. For two launches it recovers [28D](when.md).

**Why the ratio must be constant.** The [general proof](support-proof.md) removes the unresolved port directions exactly. For full support, at a given total s every history amplitude must have the form $c_s\prod_{i\in S} r_i$, where S is the set of successful times and the site weights are common to all s. Fix neighboring times $L-1,L$. Swapping 10 with 01 after j earlier successes gives amplitude ratio $g_j f_{j+1}/(f_j g_j)=f_{j+1}/f_j$. Product weights require the same $r_{L-1}/r_L$ for every $j=0,\ldots,L-2$. A fully separable train also has a separable first pair. By [28D](when.md) this requires $|f_1|\le|f_0|$.

**Why it suffices.** If the ratio is constant, take $r_i=z^{L-i}$. Each success supplies one extra factor z to every *later survival*. Removing the later successes from that total gives

$$
A_S=\left(f_0^{L-s} z^{-s(s-1)/2}\prod_{j=0}^{s-1}g_j\right)\prod_{i\in S} r_i .
$$

Write $p=|f_0|^2$, $q=|z|^2$ here only, unrelated to the original gain and deposit notation. The squared common coefficients are

$$
h_s=p^{L-s} q^{-s(s-1)/2}\prod_{j=0}^{s-1}(1-pq^j).
$$

For $q=1$ these are the geometric moments $p^L[(1-p)/p]^s$. For $0<q<1$ they are a positive moment sequence. Indeed [Berg and Christiansen, Eqs. (11)–(12)](https://arxiv.org/abs/1102.2723) give a positive measure for $M_n=(p;q)_n q^{-(n+1)^2/2}$, with the finite product above denoted by $(p;q)_n$. Direct substitution gives $h_s=p^L q^{1/2}(q^{3/2}/p)^s M_s$. Rescale the measure and its coordinate accordingly.

For any such positive measure of a nonnegative variable x, average the projectors on

$$
\bigotimes_{i=1}^L \left(|0\rangle+e^{i\theta}\sqrt{x}\,r_i |1\rangle\right)
$$

over the measure and one uniform phase. Different totals cancel and the remaining blocks have the required weights. The vectors can be normalized by including their squared norms in the mixing weights. The final trace is one. Restore the shared port direction with the local isometries of [28E](train.md). This constructs a mixture of independent register preparations. Nothing here asserts a physical draw of the mixing variables inside the apparatus.

## What identical resonant pulses do

Let $\lambda_j=(K+m+j)/m$, $f_j=\cos(A\sqrt{\lambda_j})$, $g_j=-i\sin(A\sqrt{\lambda_j})$. For three launches assume $0<A\sqrt{\lambda_2}<\pi/2$. Then survival decreases, making the first pair separable. But the logarithm of the survival is strictly concave in $\lambda$. Its derivative is $-A^2\tan y/(2y)$ with $y=A\sqrt\lambda$, and $y\sec^2 y-\tan y>0$ because $y>\sin y\cos y$. Hence $f_1^2>f_0f_2$. The triple fails the ratio test. Any longer coherent train with this initial three-register marginal cannot be fully separable either. Later interactions acting only on receivers and fresh registers do not alter the marginal.

The exact first-cut determinant from [28E](train.md) becomes

$$
D=-m^{-2}|f_0|^2 |g_0|^6 |g_1|^2 |f_1|^4 |f_1^2-f_0f_2|^2.
$$

Expanding $\log\cos(A\sqrt{\lambda})=-A^2\lambda/2-A^4\lambda^2/12+O(A^6)$ gives $f_1^2-f_0f_2=A^4/(6m^2)+O(A^6)$ and

$$
D=-\frac{\lambda_0^3\lambda_1}{36m^6}A^{16}+O(A^{18}).
$$

In the comparison model take $\tilde f_j=e^{-A^2\lambda_j/2}$ and $\tilde g_j=-i\sqrt{1-\tilde f_j^2}$. This is a separate normalized coherent two-level control with the same leading transfer probability $A^2\lambda_j$ and multiplier $\exp[-A^2/(2m)]$. It is fully separable at any finite length from the theorem. At zero area neither transfers. The distinction between the two nonzero controls is a standard quantum prediction. No discontinuous experimental advantage follows from the exact classification.

**Checks and limits.** A direct [high-precision calculation](weak.py) enumerates the eight strings and expands the three-by-three determinant by permutations. The [78 rows](support-weak.csv) cover three preparations and areas $2^{-1}$ through $2^{-13}$, with 100 and 150 decimal digit calculations agreeing at the reported precision. Exact zero in the exponential case follows by proof and is checked within the arithmetic tolerance. The [25 identical-pulse fixtures](support-pulse.csv) include rotated phases and an increasing magnitude that fails separability. [Figure code](support_plot.py). These tests use no measured data.

**Accounting.** Instead of a full matrix of dimension $(m+1)^L$, this class needs the phases and magnitudes of L survival amplitudes under one shared control law. The general test can still require exponentially many input histories. The simplified criterion uses standard oscillator dynamics, coherent number steps and standard measurement probabilities. It sheds no light on the absolute action unit or a universal physical selection rule. The next challenge is to replace fragile exact symmetry assumptions in the three-party claim with measured error margins.
