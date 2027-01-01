# 76O · Exchange two supplies before scanning the phase

[Index](README.md) · [Prior work and test design](swapsupply-protocol.md) · [Program](swapsupply.py) · [Data](swapsupply-data.csv) · [Grid](swapsupply-mesh.csv) · [Checks](swapsupply-check.csv) · [Trials](swapsupply-trials.csv) · [Replay](README.md#replay)

Two different devices can give the same result for **every** phase we put on a memory and **every** phase we put on its energy supply. In one device the memory itself carries coherence between the lowest and highest levels. In the other a hidden sign is kept in the supply. The meter uses the sign to undo a reversal before answering.

Try exchanging the supplies between two independent preparations. Now the meter receives the wrong sign half the time. The part of the signal that cycles twice as the phase turns disappears. It survives in the genuine local example.

![With the supply phase held fixed three devices give identical curves. After exchange only the genuinely coherent memory retains the second harmonic](swapsupply.png)

**One experiment uses four angles.** Turn the phase on the memory by zero, a quarter, a half and three quarters of a turn in random order. Count the fraction of middle readings at each setting after exchange. Add the first and third fractions, subtract the others and divide by four. A large answer bounds how much outer coherence the memory carried before the test. It works with an unknown stable meter if the supplied partner is independent and the instrument cannot access the old partner or other correlated systems.

## What a complete phase scan tells us

Give memory $A$ and supply $B$ three levels each, numbered 0 through 2. A phase $\theta$ multiplies amplitude $i$ by $e^{-i i\theta}$, where the first $i$ in the exponent denotes the imaginary unit and the second the integer index. Use a second angle $\phi$ on $B$. Equivalently $U(\theta)=\mathrm{diag}(1,e^{-i\theta},e^{-2i\theta})$. Use any common state $\rho$ and fixed effect $0\le F\le I$ on the pair for the binary response. For $D=U(\theta)\otimes U(\phi)$,
$$
 p(\theta,\phi)=\operatorname{Tr}(FD\rho D^\dagger)
 =\sum_{m,n=-2}^2 C_{mn}e^{-i(m\theta+n\phi)},\quad
 C_{mn}=\sum_{a-a'=m,\ b-b'=n}\rho_{ab,a'b'} F_{a'b',ab}.
$$
Five evenly spaced settings on each axis suffice exactly at this cutoff. The coefficients mix preparation and detection. The formula is ordinary [phase cycling](swapsupply-protocol.md).

Set $w=(2,-1,2)/3$, $W=|w\rangle\langle w|$ and
$$
 f(\theta)=|\langle w|U(\theta)|w\rangle|^2
 =(1+8\cos\theta)^2/81 .
$$
The [76N](endcoherence.md) ideal memory $W$ with local effect $W\otimes I$ gives $f(\theta)$. The joint fixed-energy example, with $V|a\rangle=|a,2-a\rangle$ and both preparation and effect $VWV^\dagger$, gives $f(\theta-\phi)$. Thus in this example varying the supply does expose the interaction. The second harmonic moves from indices $(2,0)$ to $(2,-2)$.

**An exact failure.** Choose a uniform bit $k$ and prepare $Z^k W Z^k$ at $A$, recording $k$ in an energy eigenstate of $B$, with $Z=\mathrm{diag}(1,1,-1)$. The joint effect is
$$
 F=\sum_{k=0}^1 Z^k W Z^k\otimes |k\rangle\langle k|.
$$
Every branch gives $f(\theta)$ for all $\phi$, since the phase and sign commute. The reduced memory has zero outer entry. The populations of both systems can be identical to those in the local model by using the same uniform supply in that model. This gives a complete failure of the attempted identification. Even repeated measurements of the entire surface at arbitrary precision would not help. The prior conservative inference to coherence in the **whole** system is different. The two signed blocks retain separate contributions across the gap.

## Exchange and read one pair

Prepare independent pairs $AB$ and $A'B'$. Exchange $B$ and $B'$ and read only the first new pair. Its state is exactly $\rho_A\otimes\tau_{B'}$ by taking partial traces. Discarding the unused pair from the analysis is unconditional, with one recorded trial per two preparations. The exchange commutes with the sum of two identical supply Hamiltonians. Correlations survive across the two pairs. The protocol never produces two independent product pairs from one unknown input.

Identical preparation makes the supply's marginal the same as before, a useful control. For the implication itself any independent stable supply state works. One can simply substitute a fresh known supply if preserving the marginal is unnecessary. Isolate the original supply and all other systems correlated with $A$ from the meter. The operator $F$ on the retained pair induces a fixed local effect
$$
 E=\operatorname{Tr}_{B'}[(I\otimes\sqrt\tau)F(I\otimes\sqrt\tau)],\qquad 0\le E\le I.
$$
Use just the memory phase, and denote by $c_2$ the coefficient of $e^{-2i\theta}$ in the response after exchange. Then
$$
 c_2=(\rho_A)_{20}E_{02},\qquad
 D_0=\tfrac14\sum_{k=0}^3(-1)^k p(k\pi/2,0)=2\operatorname{Re}c_2.
$$
A second grid offset by $\pi/4$ gives $D_1=2\operatorname{Im}c_2$. Since $\|E-I/2\|\le1/2$, $|E_{02}|\le1/2$ and
$$
 \boxed{2|(\rho_A)_{20}|\ge 2\sqrt{D_0^2+D_1^2}\ge 2|D_0| .}
$$
A projector on an equal superposition of the outer levels attains the coefficient bound. The ideal reflected memory and meter give $D_0=32/81$ and hence a certified magnitude at least $64/81$ compared with the actual $8/9$. No calibration of the effect matrix is used. Replacing the label with a measured energy requires an independent identification of the three levels. This test does not derive their spacing from phase.

## Controls and an instrument test

Run **python3 swapsupply.py** here with seed 76015. Direct rotations on grids of 5, 9 and 17 agree with summed coefficients within $10^{-10}$. The [full four-register swap](swapsupply.py) preserves the sum of the four energies. The [joint grid](swapsupply-mesh.csv) and [coefficient table](swapsupply-data.csv) distinguish the two examples. [Four hundred further checks](swapsupply-check.csv) use independent random pairs, arbitrary binary projections and both quadratures.

* A meter blind to the two-step difference, or a phase shifted by a quarter of the second harmonic, can give $D_0=0$ despite strong coherence. A negative result has no upper interpretation without detector sensitivity.
* If both pairs share the random sign, exchange always gives the correct sign to the meter. The reduced input coherence is zero, yet $D_0=32/81$. Marginal equality cannot certify independence. If the retained pair is independently known to be within trace distance $\epsilon$ of the product, subtract $\epsilon$ from the absolute signed signal before applying the single-quadrature lower bound. Each effect probability can change by at most $\epsilon$.
* If the meter learns the phase choice, it can directly imitate a second harmonic. Extra levels also allow aliasing. Calibrate the phase operation on superpositions, its dimension and isolation, timing, switch transfer, energy balance, false marks and losses. A long-lived common reference can couple nominally separate trials. A unitary swap commuting with the bare energy does not establish zero control work for the real device.

**Primary comparison.** Use 200 independent attempts per angle in random order, 800 exchanged pairs in total, at the four offsets of $D_0$. Require a joint .01 upper bound on the signed bias, including residual correlation and leakage, except with probability .001. Keep every trial. Reject zero outer coherence with the stated apparatus if $\hat D_0>.01+\sqrt{\log(1000)/(8\cdot200)}=.07571$ approximately. The sampling allowance follows from Hoeffding applied to 800 signed Bernoulli outcomes divided by 800. The total risk is at most .002. Use the unrounded expression for decisions. With true $32/81$ and worst allowed bias the conditional miss probability is bounded by $\exp[-1600(32/81-.01-.07571)^2]$.

In [20,000 simulated campaigns](swapsupply-trials.csv) all ideal signals passed the threshold and no independent flagged examples did. The common-flag and phase-leak controls crossed it every time, including with adverse biases. All other measurements are diagnostic. Use simultaneous error bounds for both quadratures if making a claim with both.

**Assessment.** A calibrated reflection on an isolated memory can use the more specific [one-reading limit](endcoherence.md). Four quarter-turns after independent exchange tolerate an unknown effect. Neither is immune to a hidden partner that stays connected. The next useful question is whether we can avoid the independent-pair premise using a controlled intervention with an explicit energy budget.
