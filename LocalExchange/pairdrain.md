# 90A · One receiver for many frequency sums

[Index](README.md) · [Prior work and test design](pairdrain-protocol.md) · [Program](pairdrain.py) · [Data](pairdrain-data.csv) · [Closed](pairdrain-closed.csv) · [Time scan](pairdrain-exposure.csv) · [Controls](pairdrain-controls.csv) · [Density matrices](pairdrain-trials.csv) · [Flux](pairdrain-flux.csv) · [Records](pairdrain-records.csv) · [Replay](README.md#replay)

A receiver can compare two ways of making the same color. For instance, a high frequency in the first arm and a low one in the second can feed the same output as the reverse arrangement. Equal signs reinforce. Opposite signs cancel. **There is a timing problem even in a perfectly resonant device.** The more ways to make an output, the faster the signal can oscillate back out of it.

With 64 lines per arm, one closed interaction followed by reading the output can guarantee only **11.7%** conversion in the worst aligned direction, even at the best time. Letting the output escape into a monitored channel instead gives at least **99.9983%** in every aligned direction in the ideal model. Both comparisons use the same coupling per microscopic pair.

![Output oscillation and accumulation on the left. On the right a small frequency mismatch makes a nominally silent pair register at late times.](pairdrain.png)

The price is visible on the right. Small errors in frequency matching can make waiting longer **worse** for this measurement. We calculate an optical test of coherence, conditional on a model for the input, reservoir and counter. No device was built.

## What the instrument measures

Take the [89T pair](pairarrival.md) already stored in a cavity, one photon per distinguishable input, with $d$ equally spaced lines and common spacing. Each total label $s$ has $n_s$ ordered input splits, $1\le n_s\le d$. Call their uniform unit vector $B_s$. Assume one empty output mode $C_s$ at the sum frequency per total. All $n_s$ couplings to it are the same real angular rate $g>0$. In the resonant rotating frame the generator in units of inverse time is

$$
G=\sum_s g\sqrt{n_s}\big(|C_s\rangle\langle B_s|+|B_s\rangle\langle C_s|\big).
$$

Every vector perpendicular to $B_s$ in that sum is dark. The factor $\sqrt{n_s}$ follows by adding equal amplitudes with normalized input. This is the [known sum-frequency measurement geometry](pairdrain-protocol.md). It requires indistinguishability of all paths feeding a given output. No pumping, other scattering or input leakage is included during the gate. Loading, phase matching, isolating resonances and making the couplings equal over a wide band are demanding extra premises.

The target pass effect on the input pair is $P=\sum_s |B_s\rangle\langle B_s|$. A common unknown launch time rotates each total by a scalar and does not change these probabilities. A gate length and a loading signal are still needed.

## Closing the output and waiting for one good time

Set $x=gt$. A closed evolution transfers the aligned component in sector $s$ with probability $\sin^2(\sqrt{n_s}x)$. Multiplicities one and four already impose a ceiling of $3/4$ on their common minimum since the two probabilities are $p$ and $4p(1-p)$. The full answer, allowing arbitrarily long exposures, is

$$
\sup_{x\ge0}\ \min_{1\le n\le d}\sin^2(\sqrt n\,x)
=\sin^2\!\left(\frac{\pi}{1+\lfloor\sqrt d\rfloor}\right).
$$

**Proof.** Put $m=\lfloor\sqrt d\rfloor$. The $m+1$ points $0,x,\ldots,mx$ modulo $\pi$ have a gap at most $\pi/(m+1)$. Their difference provides a multiplicity $j^2$ with $1\le j\le m$ giving the upper bound. For the reverse, group the integers $n$ by writing $n=h j^2$ with $h$ squarefree. The finitely many distinct $\sqrt h$, including 1, are linearly independent over the rationals. By [the two classical approximation results in the protocol](pairdrain-protocol.md#follow-up-on-the-closed-control) the continuous flow with these frequencies comes arbitrarily close to $\sqrt h\,x=\pi/(m+1)$ modulo $\pi$ for all $h$ at once. The corresponding multiples by $1\le j\le m$ have the required minimum in the limit. This is the elementary consecutive-speed bound in each group.

For $d=2,3$ the supremum is one, unattainable at finite time because $\sqrt2$ is irrational and two perfect transfers require a ratio of odd integers. For $d=m^2$, $x=\pi/(m+1)$ attains the displayed value directly since every $\sqrt n$ lies between 1 and $m$. No upper limit on the time for an arbitrary near-optimal approximation is claimed. The failure concerns this single fixed coupling and one closed exposure. Pulse shaping or tuning separately by sum changes the problem.

## Leave the output open

Let every output lose population at common rate $\gamma$ to an initially empty monitored channel. Orthogonal output frequencies are counted incoherently. The Markov jump model has $J_s=\sqrt\gamma\,|R_s\rangle\langle C_s|$ with terminal records $R_s$ and no re-excitation. The effect of recording a pass by time $t$ is obtained by integrating the flux $\gamma|c_s(t)|^2$. Before a record the amplitudes from one bright input satisfy

$$
\dot b=-ig\sqrt n\,c,\qquad \dot c=-ig\sqrt n\,b-\gamma c/2,\qquad (b,c)(0)=(1,0).
$$

Indeed $\mathrm d(|b|^2+|c|^2)/\mathrm dt=-\gamma|c|^2$. A finite-time miss includes both unconverted population and a converted photon still inside the cavity. For $\gamma=4g$ the single-split mode is critically damped. Let $w=\sqrt{n-1}$, $f=\sin(wx)/w$ with $f=x$ when $w=0$. The solution is $b=e^{-x}(\cos(wx)+f)$ and $c=-i\sqrt n e^{-x} f$. Hence

$$
r_n(x)=|b|^2+|c|^2=e^{-2x}(1+2f\cos(wx)+2f^2)
\le e^{-2x}(1+2x+2x^2)=r_1(x).
$$

The last step uses $|f|\le x$. The pass effect $E=\sum_s(1-r_{n_s})|B_s\rangle\langle B_s|$ therefore satisfies

$$
0\le P-E\le r_1(x)P,\qquad \|P-E\|=r_1(x).
$$

This holds for every density operator, including entanglement with spectators. At $x=8$, $r_1=0.000016318$ rounded up. There is no perfect finite transfer to the record. Ideal finite-time misses only increase the apparent rejection in [89Z](cappedpairs.md). If all missing tags are counted as failures, inefficiency is conservative for this one-sided inference but can make it useless. Stray tags have the dangerous opposite sign.

There is no claim that arbitrarily fast draining helps. For two splits and $x=8$, changing $\gamma/g$ from 4 to 80 drops bright acceptance from 0.99999970 to 0.54943. At zero drain there is no emitted record. The closed comparison above instead reads the population still in the cavity.

## Why a late record can be misleading

In one sum with two distinct splits add diagonal shifts $-\delta,+\delta$ to the input frequencies, still measuring with the original output. At $\delta=0$ the opposite-sign input stays dark forever. For every $\delta\ne0$ and $g,\gamma>0$ it eventually emits with probability one. In finite dimension the no-record generator is dissipative. An eigenvalue on the imaginary axis requires zero output by the norm-loss identity. Its eigenvector would have to be an eigenvector of the diagonal shifts orthogonal to the coupling. Neither of the two distinct basis vectors qualifies. Thus all modes decay. This is the familiar [loss of a dark state under symmetry breaking](pairdrain-protocol.md).

At $\delta/g=0.02$, the opposite-sign input passes with probability 0.00539 by $x=8$, 0.55029 by $x=1000$, and 0.99966 by $x=10000$. The order of the zero-error and late-time limits matters. Even at $x=8$ the largest absolute error over superpositions is 0.02259, larger than either sign error alone. A relative link sign reversal interchanges the two responses entirely.

## What is paid for

In the rotating-wave model annihilating one photon from each input creates a single output at $\omega_i+\omega'_j$. For exact resonance the bare energy commutes with the exchange generator. With the conventional energy assignments the incident total is $\hbar(\omega_i+\omega'_j)$ and the corresponding outgoing photon carries that energy. Collecting the escaping photon requires a further detector. A Markov jump flag alone specifies neither the heat in that detector nor the work of operating and resetting it. Exact energy accounting in a finite-linewidth reservoir would require its spectrum.

A classical system of coupled linear amplitudes for the pair alternatives obeys the same damped equations and predicts the same integrated fractions. Ordinary classical fields in a nonlinear crystal need their own conversion equations. One discrete record here comes from a single occupied pair sector, an absorbing output, and the quantum measurement postulate. The geometry identifies the interfering amplitudes. It does not derive that postulate, the absorbed amount, or the constant $\hbar$.

## Readout, rejection rule and replay

Prepare $(|0,1\rangle\pm|1,0\rangle)/\sqrt2$ in separate trials and observe the summed mode through $gt=8$. For a pass probability $p$ and calibrated collection efficiency $\eta=0.70$, a true tag takes priority. An independent accidental on a miss occurs with probability $b=0.001$. The probability of a recorded pass is $\eta p+(1-\eta p)b$. The complement is a miss. A second genuine photon cannot be emitted in this restricted model. Gate logic stores one bit, so monitor double events with an auxiliary counter during calibration.

The predicted tag rates are 0.70030 and 0.00100. With 4,000 independent triggers per sign, reject the calibrated model if either absolute frequency discrepancy exceeds $0.005+\sqrt{\log(2/0.005)/8000}=0.03237$ rounded up. Hoeffding and a union bound give total false rejection at most 1% under the bias assumption. The simulated fractions were 0.695 and 0.00025. Include every miss. Independently calibrate the ring-down, time origin of loading, coupling phase, frequency shifts, efficiency and dark gates. Bound number contamination, gate overlap and recovery errors within the 0.005 allowance. If the allowance cannot be justified, the rule does not apply. The uncertainty here is far larger than the roughly $10^{-4}$ needed by the 25-arm design. A visible interference signal alone cannot support that inference.

Run **python3 -B LocalExchange/pairdrain.py** in the [pinned environment](README.md#replay), seed 90001. Full pair-to-output matrices agreed with the reduced effect through the held-out multiplicity 37. Explicit Lindblad density evolution with a terminal state agreed with the norm-loss calculation to $10^{-9}$. For a complex superposition across all 16 ordered pairs at four lines, refining the integrated flux from 32 to 1,024 steps reduced the largest per-sum error from $1.71\times10^{-4}$ to $1.65\times10^{-10}$ or less. Scanning closed times is a numerical lower bound only. No grid point supplies an additional laboratory trial.
