# 73F · What two rates say about a missing signal

[Index](README.md) · [Prior work and test design](blankmode-protocol.md) · [Program](blankmode.py) · [Data](blankmode-data.csv) · [Controls](blankmode-controls.csv) · [Tail](blankmode-tail.csv) · [Power](blankmode-power.csv) · [Trials](blankmode-trials.csv) · [Replay](README.md#replay)

**Count two things on separate launches.** How often does the device say it absorbed the signal? How often is the entire outgoing probe in one specified state, the one we can put back into the device? The first question is about a meter. The second asks what physically leaves the device. They can give very different answers.

Suppose the answers are 93% and 90%. On new launches, send in one member of an entangled pair. If the meter accepts, throw away the outgoing probe, put in a fresh copy of the specified state and run the interaction backwards with the whole receiver. Test whether the returned signal and the untouched partner are back in the original entangled state. **At least 74.7% of all launches must pass both tests** under the assumptions below. A device retaining only a classical answer could reach at most 46.5% for this two-state input.

![Left, exact minimum recovery as the outgoing state concentrates. Right, writing a separate record outside the reversed system reduces the joint return while both calibrations remain fixed.](blankmode.png)

This replaces the count of physically distinct blanks in [73E](blankspace.md) by a projection measurement. The price is substantial. The projection must account for every outgoing degree of freedom the reversal discards. A single dark pixel cannot do this.

## The precise test

Take a d-dimensional code, $d\ge2$, a receiver M initially independent in state $\rho$, and a fixed unitary U on probe and M. Include in the outgoing probe P **everything lost before reversal** apart from the local measurement apparatus initially independent of both systems. The detector acts only on P. Its acceptance effect is $0\le E\le I$. Keep M intact. Discard P and the detector, retaining only the yes or no answer. No feedback into M or extra signals to the decoder. The unitary, the receiver preparation and the measurement procedure must be the same across arms.

For uniform random code inputs measure, on separate ensembles,
$$
 G=\operatorname{Tr}_M U[(I_{\rm code}/d)\otimes\rho]U^\dagger,\qquad
 p=\operatorname{Tr}(EG),\qquad a=\langle\phi|G|\phi\rangle .
$$
Here $|\phi\rangle$ is a known unit vector. The $a$ arm tests for this state **before** the meter acts. These probabilities have no units. No commutation, thermal, gap, oscillator or finite rank assumption is needed. Trace-class states on separable spaces suffice.

Use a held-out reference R and code in $|\Omega\rangle=d^{-1/2}\sum_i|i\rangle_R|i\rangle$. After acceptance, feed a fresh $|\phi\rangle$ and M to $U^\dagger$. Project the returned code and R onto $|\Omega\rangle$. Call the probability per launch of acceptance **and** this return F. A rejected launch contributes zero. Then
$$
 \boxed{F\ \ge\ \langle\phi|G E G|\phi\rangle\ \ge\ a\max(0,a+p-1).}
$$

### Why two rates suffice

Purify M with an untouched ancilla. Just before the meter the entire state is a unit vector $|\Psi\rangle$ with reduction G on P. After discarding the local instrument, the successful state of the remaining systems depends only on E by cyclicity of the partial trace over P. Resolve success into bras $\langle d_\ell|$ with $\sum_\ell |d_\ell\rangle\langle d_\ell|=E$, for instance from rows of $\sqrt E$. The resulting branches of the replacement have Kraus operators $|\phi\rangle\langle d_\ell|$.

Demand return of the **entire** initial pure state, including M and its purifier. This event is contained in the Bell test. In branch $\ell$ the amplitude is
$$
 \langle\Psi|(|\phi\rangle\langle d_\ell|\otimes I)|\Psi\rangle
 =\langle d_\ell|G|\phi\rangle .
$$
Sum the squared moduli for the first inequality. Put $w=G|\phi\rangle$. Projection onto $\phi$ gives $\|w\|^2\ge a^2$. Cauchy–Schwarz applied after $\sqrt G$ gives $|w\rangle\langle w|\le aG$. Consequently
$$
 \langle w|E|w\rangle
 =\|w\|^2-\operatorname{Tr}[(I-E)|w\rangle\langle w|]
 \ge a^2-a(1-p).
$$
All sums of positive probabilities converge by boundedness and finite trace. Truncate at zero. The bound gives p at $a=1$, $a^2$ at $p=1$ and no guarantee at $a+p\le1$.

If the accepted state of R and M has Schmidt number at most k, local decoding leaves $F\le kp/d$ by the maximally entangled overlap bound in [73E](blankspace.md). A classical record alone has $k=1$. This implication uses a trusted closed model. A direct Bell measurement can test the memory independently of the prediction from a and p, provided the decoder really has no additional path from the signal.

### A receiver attaining the lower bound

For a two-state signal take $\phi=|0\rangle$, M initially $|0\rangle$ in dimension four, $i=0,1$ and $\bar i=1-i$. With probe first define
$$
\begin{aligned}
 U|i,0\rangle &=\sqrt a\,|0,i\rangle+\sqrt{1-a}\,|1,i+2\rangle,\\
 U|\bar i,1\rangle &=\sqrt{1-a}\,|0,i\rangle-\sqrt a\,|1,i+2\rangle,\\
 U|\bar i,2\rangle &=|0,i+2\rangle,\qquad
 U|\bar i,3\rangle =|1,i\rangle .
\end{aligned}
$$
These are eight orthonormal columns. Now $G=\mathrm{diag}(a,1-a)$. Use diagonal E. Spend as much acceptance probability as possible on mode 1, so $(1-a)E_{11}=\min(p,1-a)$ and $aE_{00}=\max(0,p+a-1)$. A zero-weight diagonal entry can be arbitrary. With a fresh 0, the inverse returns the original label only in the component with final M equal to 0. All other components flip the code and are orthogonal to the required Bell state. Thus $F=a^2E_{00}$, attaining the bound for every feasible pair of rates even at the endpoints. This establishes sharpness for a qubit and hence for a dimension-independent guarantee.

## What breaks

* **Efficiency substituted for occupation.** Leave the signal unchanged and accept everything. The efficiency $\langle\phi|E|\phi\rangle$ and p are both one. For a uniformly fed qubit $a=1/2$. A fixed replacement gives $F=1/4$. Perfect efficiency alone cannot certify storage.
* **Visible blank only.** Map $|i\rangle$ into visible 0, hidden i and receiver i, completing the isometry to a unitary. The visible projection always passes. Tracing the hidden label destroys coherence. The full projection onto 00 succeeds half the time and $F=1/4$ in the implemented control.
* **A label escapes after the write.** In the attaining example tag the receiver label i by an external state with real overlap z between the tags. This multiplies the off-diagonal terms by z, leaving both calibrations intact and giving $F=.747(1+z)/2$ at the design point. A perfect detached copy halves the return. This deliberately breaks access to the whole receiver. Reversible storage by itself does not produce a permanent separate record.

## Independent checks and experimental limits

[Program](blankmode.py) uses seed 73006. The [441-point grid and two special rows](blankmode-data.csv) test equality. [72 random and two broken controls](blankmode-controls.csv) include mixed receivers and noncommuting effects. Direct propagation on the purification and reduction before reversal agree within $4\times10^{-16}$. Two instruments with the same effect agree within that tolerance after discarding the probe. The [infinite-tail check](blankmode-tail.csv) uses $G_0=.9$, $G_j=.1\,2^{-j}$, $E_0=.92$, $E_j=1-2^{-j}$ for $j\ge1$. Exact summation gives $p=.894666\ldots$ and floor .7152. The full-state overlap .7452 need not equal F. This calculation checks the summation alone.

For one fixed three-arm test use one-sided Clopper–Pearson limits with $.001/3$ per arm. Subtract .002 from each calibration lower limit, add .003 to the joint upper limit and clip to $[0,1]$. Reject the specified model if $F_U<a_L\max(0,a_L+p_L-1)$. Independently establish these bias budgets with known state injections, mode coverage, fresh-state, inverse and Bell analyzer controls before interpreting the test. Include missed trials. Larger unknown errors invalidate these numerical thresholds. The 46.5% comparator uses nominal p. A separate formal classical-memory test would need a lower bound on F and an **upper** bound on p with its own joint error budget.

In the [simulation](blankmode-trials.csv) at 100,000 launches per arm, 89,708 mode passes and 92,848 acceptances give a conservative floor .72719. The intact example gives 74,764 joint returns. With a perfect copy outside the decoder it gives 37,330. The [power calculation](blankmode-power.csv) reserves .0005 lower-tail probability in each calibration under adverse biases, fixes sufficient counts, and uses the exact independent binomial lower tail for reversal. At 5,000 per arm it guarantees at least .999 power against a complete copy at the specified design point. At 100,000 it guarantees only about .478 against $z=.90$. The two sizes and four overlaps are sensitivity studies sharing calibrations. The .001 rule applies to one fixed comparison. For eight confirmatory looks divide the total budget by eight before forming limits.

**Decision.** Conditional sharp bound and simulated controls. Measuring the outgoing state removes the rank premise. It transfers the difficult part to physical coverage of the output and access to the inverse. The conventional quantum derivation above already gives the entire effect. There is no new action unit, collapse mechanism or prediction beyond quantum mechanics. The next question is whether a time window or boundary measurement can certify enough of the full projection.
