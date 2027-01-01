# 76U · The first gap sets the weights

[Index](README.md) · [Prior work and test design](firstgap-protocol.md) · [Program](firstgap.py) · [Data](firstgap-data.csv) · [Linear programs](firstgap-optimum.csv) · [Controls](firstgap-controls.csv) · [Trials](firstgap-trials.csv) · [Replay](README.md#replay)

**To test whether a hidden memory got the right energy, average what comes back at each input level. The first gap tells us how to weight those averages.** The memory must be independently prepared, with no higher energy state more occupied than a lower one. A temperature fit is unnecessary. The allowed interaction can otherwise be unknown if it preserves total energy and is closed and reversible.

For levels 0, 1, 2, 4, multiply the returned averages by $-2.75,.25,.75,1.75$ and add. This bounds the mean squared difference between input and stored energy. With returned averages 1.0945, 1.0995, 1.1045, 1.1145 the bound is .04375. As the smallest spacing is one, this allows at most 4.375% wrong energies before instrument error. The [simulated partial exchange](firstgap-trials.csv) in this example gives mean square .0205.

![Four weights sum to zero. A second test includes two middle states with the same energy, and sharp examples meet the line.](firstgap.png)

The strongest limitation of this picture is also useful. The same estimate works for ordinary reversible permutations of the levels. The experiment learns how faithfully an existing spectrum moves. It leaves the origin of those levels open.

## A sharp rule for a finite spectrum

Let the distinct energies be $e_0<e_1<\cdots<e_{r-1}$, $r\ge2$, with multiplicities $d_i$, $L=\sum_i d_i$. Give signal and memory this same spectrum. Use a uniform choice over the $L$ incident states. Equivalently, average uniformly within each level and weight levels by $d_i/L$. Denote incident, old memory, returned and final memory energies by $x,c,y,z$. The unknown independent memory has energy blocks whose eigenvalues are ordered weakly downward between different energies. They need not be equal within a block. Initial coherence between different energies is allowed. For sharp inputs and energy readouts it disappears from the probabilities by [76R](wheretheenergywent.md).

For a single fixed unitary conserving the additive total energy, set
$$
 u_i=E[y\mid x=e_i],\qquad \mu=L^{-1}\sum_i d_i e_i,\qquad
 a=\min\{\mu,(e_0+e_1)/2\}.
$$
Then
$$
 \boxed{M=E[(x-z)^2]\ \le\
 B=\sum_{i>0}\frac{2d_i(e_i-a)}{L}(u_i-u_0).}
$$
Under a common change of energy origin the score is invariant. Rescaling energies multiplies it by the square of the scale. Each nonzero error costs at least the square of the smallest gap anywhere in the spectrum. This last gap can differ from the first one. The weights assume uniform sampling of states for the target quantity. Independently estimating the conditional averages can use different sample allocations.

## Why sorting works

Within each fixed total energy, label the incoming cells by $x,c$ and outgoing cells by $y,z$. Ordinary exchange would give $z=x$, $y=c$. Choose the energy basis that diagonalizes each old memory block. At fixed total, larger $x$ means smaller $c$, hence no smaller incoming probability per cell. Ideal exchange therefore gives the largest possible probabilities to the largest $z$. The squared entries of any allowed unitary in that shell are doubly stochastic. Sorting or convex combination of permutations gives
$$
 E[f(z)]\le E[f(x)]\qquad\text{for every increasing or flat }f .
$$
This is conventional [passivity](firstgap-protocol.md) applied separately in each conserved sector. A single inverted pair can reverse a tail inequality by interchanging the two exchange assignments. Indeed a matching gap always exists here because the two spectra coincide. Thus the assumed order is necessary for this whole family of inequalities to hold for every gate. A particular gate can work with less.

The function $f(t)=(t-a)^2$ is nondecreasing **on the spectrum**, because $a$ is no farther right than the midpoint of the first gap. Expanding the difference of squares and using conservation gives
$$
 M\le2E[(x-a)(x-z)]
    =2E[(x-a)y]-2(\mu-a)E[c].
$$
At incident ground energy $z\ge e_0$ gives $E[c]\ge u_0$. Since $\mu-a\ge0$ the substitution gives $B$. This proof also covers the binary and three-level cases. The binary identity in [76S](readtheotherport.md) requires even less.

**A failed first formula.** Choosing the first midpoint alone misses the sign of $\mu-a$ when many states share the ground energy. For energies 1, 1, 4, identity evolution and a uniform old memory, $x,z$ are independent and $M=4$. The first attempt predicts at most 3. Taking $a=\mu=2$ gives 4. The original and corrected answers are retained in the [controls](firstgap-controls.csv).

## In what sense is this best?

Consider any universal linear upper bound $\sum_i k_i u_i$ vanishing on constant returns, hence $\sum k_i=0$. Write $l_i=k_i/d_i$. Two families of tests suffice. All assignments start from ideal exchange.

* Put the memory in a single ground state. Interchange the assignments for one excited state $j$ paired with this ground state and the reversed pair. Only the former has nonzero preparation weight. Thus $M=(e_j-e_0)^2/L$ and $u_j-u_0=(e_j-e_0)/d_j$, with all other differences zero. Hence $l_j\ge(e_j-e_0)/L$.
* Put the memory in the uniform state. Interchange assignments for one pair of levels $i<j$ and its reversal, choosing one state in each. Write $\Delta=e_j-e_i$. Changes of the returned means are $-\Delta/(Ld_i)$ and $\Delta/(Ld_j)$, and $M=2\Delta^2/L^2$. Thus $l_j-l_i\ge2\Delta/L$.

The two constraints with $i=1$ in the second and $j=1$ in the first force $l_j\ge(2e_j-e_0-e_1)/L$ for all $j>0$. When $\mu$ is at least the first midpoint our bound attains them all. For lower $\mu$, sum the second constraints from $i=0$ with weights $d_j$. This gives $-k_0\ge2d_0(\mu-e_0)/L$, attained by $a=\mu$. Equality forces every one of those constraints to be tight and fixes the coefficients uniquely.

Consequently in **both** regimes the displayed weights uniquely minimize $\sum |k_i|=-2k_0$ among these linear bounds. This gives the least worst-case amplification of an independently bounded error of the same size in each mean. The first family ensures every excited weight is positive. We do not claim optimality over nonlinear estimators or general probes.

## Independent checks and one decision

The [program](firstgap.py) uses direct amplitudes for 520 complex gates, including unequal spacing, degenerate sectors, pure and uniform preparations, and coherences. It compares the full calculation with energy dephasing, all tail inequalities, sharp swaps and a shifted and scaled spectrum. A separate [linear program](firstgap-optimum.csv) uses shell permutations and the ordered occupation vertices for seven short spectra. It minimizes individual weights and their sum. Enumeration was restricted to short cases after the factorial growth made a larger degenerate example inefficient. The general proof uses two assignments. Tolerances $10^{-9}$ and $10^{-7}$ for the optimizer, seed 76021. Run **python3 LocalExchange/firstgap.py** under [replay](README.md#replay).

The inverted population control has $M=1/3$ and $B=-1/3$. Hidden work can produce $M=8/3$ at $B=0$ by reversing memory levels after an exchange. The earlier [degeneracy obstruction](energyranks.md) violates the order across states. It is insufficient to check only total occupations of unresolved energy blocks.

For the reserved four levels take memory probabilities .4, .3, .2, .1 and $U=\sqrt{1-p}\,\mathrm{Swap}+i\sqrt p\,I$, $p=.005$. Then $u_i=(1-p)1.1+p e_i$. The instrument measures returned energies at 50,000 independent trials per level. Reject $M\ge .30$ for a score below .178492, with .01 total systematic allowance and sampling risk .001. For range four the Hoeffding radius is $4\sqrt{\|k\|^2\log(1000)/(2\cdot50000)}=.111508$. At the reserved target even with adverse bias the conditional miss bound is .000177. Independently qualify the preparation order, population of additional modes, gain, isolation and instrument losses with joint risk .001. Count every trial, assigning missing returns adversely to the upper bound. The loss allowance must hold for the power calculation. The [20,000 simulated campaigns](firstgap-trials.csv) also show how a device with $M=.205$ can fail to earn the certificate. A failure to certify a small error is inconclusive.

**Where geometry enters.** The lowest two energies determine how far we can move the center of a squared distance while keeping the states ordered. The average sets a second limit. Nothing here selects a spacing or forces a discrete spectrum. The next question is whether continuous action can obey the same readout and which observation could distinguish it.
