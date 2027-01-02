# 68X · An odd number of states limits an exchange signal

[Index](README.md) · [Prior work and test design](oddlevels-protocol.md) · [Program](oddlevels.py) · [Data](oddlevels-data.csv) · [Controls](oddlevels-controls.csv) · [Temperature](oddlevels-temperature.csv) · [Grid](oddlevels-grid.csv) · [Trials](oddlevels-trials.csv) · [Replay](README.md#replay)

**Two equal pulses can reveal how many states share one energy.** Send both through the same memory, then measure the antisymmetric combination of their route labels. This checks the sign on exchanging the two pulses **within one train**, unlike [exchanging two trains](trainpurity.md). The minus result is impossible for a static classical phase. A two-state energy level can give it half the time. A three-state level cannot exceed three eighths.

The odd-even difference has a simple cause. We compare doing two rotations in opposite orders. To obtain the largest possible signal, the two results must differ by a minus sign everywhere. Multiplying all eigenvalues of the relative rotation has to give one. An odd number of minus signs gives minus one. On an odd-dimensional level the best solution shares a small phase correction among all the directions.

![Even-dimensional levels reach one half, while odd levels approach it from below. Temperature changes which levels contribute](oddlevels.png)

A moving phase can imitate the signal. This is a conditional test of the apparatus. It provides no evidence for a universally quantized transfer.

## What changes at equilibrium?

Let the Hamiltonian have distinct energies $E_j$ of multiplicities $r_j$ and Gibbs weights $p_j=r_j e^{-\beta E_j}/Z$, $\beta=1/(k_B T)$. Both routes have the same energy. On each use a pulse prepared on the two routes with equal positive amplitudes applies A on route 0 and B on route 1 to the memory. A and B are fixed unitaries commuting with the memory Hamiltonian. The contact preserves the route and uses no other storage. Include any free evolution over the fixed interval in the unitaries.

Every conditional route word leaves the Gibbs state exactly unchanged on the memory. **A reader of that memory alone has no information about the word.** The mean energy of the memory is constant and every occupied energy stays in its own sector. This ideal apparatus can change the outgoing interference without paying a detector or storing its route. Costs of preparing pulses, changing laboratory controls or operating the terminal detector have not been counted as zero.

Writing the outgoing state as $\rho_T=\sum_j p_j\rho_{T,j}$ gives
$$
 \operatorname{tr}\rho_T^2\ge\sum_j p_j^2\operatorname{tr}\rho_{T,j}^2
 \ge\sum_j p_j^2/r_j^2 .
$$
The cross terms are nonnegative. The last inequality uses [68W](trainpurity.md) inside each level. For distinct Gibbs eigenvalues in different sectors this agrees with the [known catalytic entropy of order two](oddlevels-protocol.md). At infinite temperature the energy restriction can distinguish blocks with identical Gibbs eigenvalues. No assertion of saturation for an arbitrary stationary binary device follows from that entropy bound.

## An exact two-pulse ceiling

In sector j the two histories 01 and 10 carry $BA/2$ and $AB/2$, respectively, with the sector restriction understood. Projection onto $(|01\rangle-|10\rangle)/\sqrt2$ gives the fraction
$$
 s_j=\frac{\|BA-AB\|_F^2}{8r_j}
 =\frac{1-\operatorname{Re}\operatorname{tr}((AB)^\dagger BA)/r_j}{4}.
$$
This is the conventional computation with controlled gates and a final two-qubit analyzer. A multimode wave simulator can propagate the same history amplitudes and sum their intensities. A static random phase gives a mixture of identical product states and hence zero. The [echo, matrix identity and trace bounds are established techniques](oddlevels-protocol.md).

The relative unitary has determinant one. Therefore
$$
 \boxed{s=\sum_jp_js_j\ \le\sum_j p_j L(r_j)},\qquad
 L(r)=\begin{cases}1/2&r\text{ even},\\
 (1+\cos(\pi/r))/4&r\text{ odd}.
 \end{cases}
$$
Here is a short proof of the trace extremum. At a minimum of the sum of cosines of r eigenphases with their sum fixed modulo $2\pi$, any pair of phases can be varied oppositely. All their sines must coincide. If both possible signs of the cosine occur, the sum is at least $-(r-2)$. For odd $r\ge3$ this exceeds $-r\cos(\pi/r)$ since $1-\cos(\pi/r)\le\pi^2/(2r^2)<2/r$. Otherwise the phases coincide modulo $2\pi$ and the best root of unity is the one closest to minus one. For even r the trivial minimum $-r$ works. For $r=1$ the relative unitary is one.

For attainability use cyclic shift A on basis indices $m=0,\ldots,r-1$ and $B|m\rangle=\exp(2\pi i\lfloor r/2\rfloor m/r)|m\rangle$. These are allowed independently within every energy level. Interchanging their order gives precisely the required root of unity. Each sector with $r>1$ gives the same completely mixed single pulse because the trace of the relative one-step shift vanishes. An arbitrary mixture of occupied sectors has weight in degenerate levels at least $2s$. The result $s>3/8$ excludes support limited to multiplicities one and three. It does not prove even dimension. Five states already allow .45225.

## Controls and a test

A fixed nondegenerate device gives zero. Fresh independent orthogonal tags give $I/4$ on the pair and a rate .25. A scalar phase changing by $\pi$ before the second launch gives .5. Randomizing the initial choice between 0 and $\pi$ makes even the single-pulse marginal match the doublet. The [control table](oddlevels-controls.csv) shows a diagnostic. This particular drifting device has $\langle X\otimes X\rangle=-1$ versus zero for the stated doublet, with X interchanging the routes. That check does not exclude arbitrary drift.

Independently calibrate energy multiplicities, occupied weights, isolation from other levels, timing, identical interactions, the incident phase and the singlet analyzer. Monitor timing and extra signals on all trials. On 1,700 independent two-pulse blocks, reject the specified single/triple model at 744 or more antisymmetric outcomes. All launches count. Include losses and wrong answers in an absolute frequency bias allowance of .015. The threshold .4375 leaves .0475 on each side after allowing bias, for a Hoeffding bound below .000467 in each direction against the ideal doublet. This is a single test. A null only constrains the specified strong doublet coupling. Other doublets can commute.

The simulator evolves a purification, traces it out and projects the pulses. It also computes the unitary trace, tests basis changes and 1,800 random unitary pairs, checks sector conservation at 61 temperatures and compares the seven-pulse purity bound. An independent determinant-one eigenphase grid on the triple reduces the maximum deficit from .00176 to .0000021. Algebra tolerance $10^{-9}$, seed 68024, 20,000 simulated batches per case, five standard errors. No experimental observations. The controls expose a reason to seek a stronger test against arbitrary correlated phases.
