# 76P · The price of removing a hidden sign

[Index](README.md) · [Prior work and test design](flagbudget-protocol.md) · [Program](flagbudget.py) · [Data](flagbudget-data.csv) · [Signs](flagbudget-controls.csv) · [States](flagbudget-scan.csv) · [Trials](flagbudget-trials.csv) · [Replay](README.md#replay)

The supply attached to a detector might store a hidden sign. That sign can make a memory with no outer coherence pass a phase test. How much extra room for energy exchange does it take to prevent this?

For a three-level supply, an auxiliary spanning one energy step can **halve the largest false signal**. Spanning both steps can eliminate it. This is a one-use result. It assumes the auxiliary starts independently and the meter cannot later read it.

![The smallest possible maximum false signal falls in steps. For a three-level supply two extreme preparations give overlapping middle outputs.](flagbudget.png)

Consider the right panel. Start the auxiliary equally often empty or holding one unit. An empty supply can finish empty or in the middle. A full one can finish in the middle or full. For either extreme the middle reading occurs half of the time and tells the reader nothing about which extreme was sent. The other half can reveal everything. The remarkable point is that **no better intervention is possible** under that energy range, even with a coherent auxiliary.

## What is optimized

Use [the four phase comparison](swapsupply.md) on a three-level memory $A$. For a stable binary reader write $p_k$ for its probability of saying yes after applying $\mathrm{diag}(1,e^{-i\theta},e^{-2i\theta})$ at $\theta=k\pi/2$ to $A$. Include all attempts. Define the signed signal
$$
 S=(p_0-p_1+p_2-p_3)/4.
$$
An independent supply gives $|S|\le b/2$ with $b=2|(\rho_A)_{02}|$. Now allow arbitrary correlations between $A$ and the old supply $B$ with energies $i\Delta$, $0\le i\le D$, $D\ge1$ integer. The supply need not have the same level spacing as the memory. The phases are imposed only on the memory after the intervention.

Choose an intervention on $B$ with a fresh system $C$ in any independent state, energy in $[0,W]$, and a unitary conserving $H_B+H_C$. Same endpoint Hamiltonians, all additional resources included in $C$, no uncharged work. Return $B$, isolate $C$ and forbid any other correlated input to the reader. Degenerate levels and arbitrary blank space at fixed energy are permitted. The experimenter minimizes the worst $|S|$ over states of $AB$ with $b=0$ and binary effects on the returned pair. The effect may know the design but cannot depend on the phase setting.

Let $k=\lfloor W/\Delta\rfloor$. The exact value is
$$
 \boxed{
 S_{\rm false}=
 \begin{cases}
 1/(2m),& k<D,\qquad m=\left\lfloor D/(D-k)\right\rfloor,\\
 0,& k\ge D .
 \end{cases}}
$$
Only the available spectral range is bounded. This is neither a minimum heat cost nor a guarantee for a specified battery spectrum.

## Why no device can do better

Consider just inputs 0 and $D$ of $B$. Write $J$ for the initial auxiliary energy in units of $\Delta$ rounded down, and $Y$ for the final supply label. At starting label 0, conservation requires $Y\le J$. At starting label $D$, it requires $Y\ge J+g$ where $g=D-k>0$. The fractional part of the auxiliary's energy in these units is unchanged by an integer supply transition.

These inequalities hold in the distributional sense for a coherent auxiliary too. The final supply-energy projections commute with total energy. Measuring initial total energy for this calculation does not change their output probabilities. For a fixed initial supply label that resolves the initial auxiliary energy. Both inputs see the same initial law of $J$.

For any integer threshold $x$,
$$
 \Pr(Y\le x\mid0)-\Pr(Y\le x\mid D)
 \ \ge\Pr(x-g<J\le x).
$$
Partition $0,\ldots,k$ into $m=\lfloor k/g\rfloor+1$ groups of at most $g$ successive integers. One has probability at least $1/m$. A threshold ending its full width, even if it extends past $k$, separates the two output laws by at least $1/m$.

How does this become a false signal? Put the memory in $(|0\rangle+|2\rangle)/\sqrt2$ or $(|0\rangle-|2\rangle)/\sqrt2$ with equal probability, paired with the two extreme supply levels. The reduced outer coherence is zero. A reader uses the threshold to guess the sign, then tests the corresponding memory superposition. At even quarter turns it sees the original sign and at odd ones the opposite. A difference $d_0$ of the two threshold probabilities gives even success $(1+d_0)/2$ and odd success $(1-d_0)/2$. Thus $S=d_0/2\ge1/(2m)$.

## A conserving construction

If $k\ge D$, exchange the supply with a fresh copy in its ground state. If $m=1$, doing nothing attains the trivial upper bound $1/2$. For $m\ge2$, $g\le k$. Prepare $C$ equally over the energies $jg\Delta$, $0\le j<m$. This fits since $(m-1)g\le k$. For each incoming label $i$ set

$$
 h(i)=\begin{cases}0&i\le k,\\g&i>k,\end{cases}
 \qquad Y=jg+h(i),\qquad E_C^{\rm final}/\Delta=i-h(i).
$$
The labels are in range, and $Y+E_C^{\rm final}/\Delta=i+jg$. Store an orthogonal copy of $(i,j)$ in a fresh degenerate part of $C$. This defines an isometry on occupied input vectors. Exchange each with its distinct tagged output and leave other vectors alone to obtain a full conserving unitary. The tags suppress interference between input labels at the returned port.

The two possible rows for the returned supply are uniform on
$$
 \{0,g,\ldots,(m-1)g\}\quad\text{or}\quad\{g,2g,\ldots,mg\}.
$$
They share exactly $m-1$ equal entries. As a channel this is a convex combination of a fixed replacement of weight $1-1/m$ and a residual channel of weight $1/m$ recording only the group of $i$. The decomposition applies to arbitrary correlated quantum inputs since the label coherences have gone into $C$. The replacement part can contribute at most $b/2$, and the remaining part at most $1/2$. Hence with $\alpha=1/m$ (zero at full replacement)
$$
 \boxed{2|S|\le\alpha+(1-\alpha)b.}
$$
At $b=0$ the lower construction attains this bound. The same calculation permits a positive lower limit on $b$ after subtracting the known residual when $\alpha<1$. Merely having capacity $W$ does not enforce this upper bound. One must implement and calibrate this particular intervention or a certified equivalent.

## What fails

A classical stochastic balance with the same conditional energy transitions has the identical threshold obstruction. Only the final reading of a coherent memory needs amplitudes, or a classical coherent-wave analogue. A reservoir missing the required levels can perform worse. If the old sign was also in the fresh auxiliary, or the reader can reach the stored $(i,j)$, the isolation premise fails. If a fresh register is discarded after every use, information and possibly energy accumulate elsewhere. A finite reusable machine is a separate problem.

## Reproduction and measurement

Run **python3 flagbudget.py** here, seed 76016. An [independent linear program](flagbudget-data.csv) chooses the initial energy probabilities and all allowed output probabilities conditional on input and initial energy. It minimizes half the maximum total variation difference between output rows. All input pairs are included through $D=6$, then just the necessary endpoint comparison through $D=13$. All 104 integer cases agree within $10^{-9}$. For $D\le4$ explicit unitary permutations check commutation, all matrix units of the channel and the disappearance of input coherences. [Correlated signs](flagbudget-controls.csv) attain the lower bound. [Random correlated inputs](flagbudget-scan.csv) satisfy the upper limit. The finite programs do not prove the fractional or coherent converse. That is the role of the total-sector argument.

**Smallest central example.** Take $D=2$, $k=1$, use the stated construction and independently calibrate the returned channel, auxiliary initial state, energy spacings, phase control and isolation. All missed outcomes, command errors, leakage and other systematic bias together must contribute at most .01 to the signed score, except with probability .001. Randomize 800 independent attempts at each of four phases. Reject zero outer coherence with this apparatus if
$$
 \hat S> .25+.01+\sqrt{\log(1000)/(8\cdot800)}\simeq .29285.
$$
Hoeffding gives one-sided risk .001 before calibration failure. At the ideal local value $32/81$, even subtracting .01 for adverse bias gives conditional miss probability below $10^{-20}$. This is a test with actual phase-sensitive readings. A count of clicks lacking a calibrated phase response does not specify its power.

[Twenty thousand simulated campaigns](flagbudget-trials.csv) per setting gave no false rejections of the optimal sign imitation, and detected all ideal memories even with the adverse biases. An ineffective intervention and a leaked sign both mimicked a full .5 signal without bias. The leakage simulation lets the reader recover the old sign directly. Neither failure can be diagnosed from the four rates alone.

**Assessment.** This replaces an independent copy of the full source in [76O](swapsupply.md) by a smaller independent auxiliary and explicit storage of information. It does not explain what initializes that auxiliary or why it should be disconnected after use. The energy step is input data. The geometric gain is limited here. Ordering and conservation of energy do most of the work. The next test is reuse with a bound on the space available for the old labels.
