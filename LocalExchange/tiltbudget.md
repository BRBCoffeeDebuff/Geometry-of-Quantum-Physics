# 67E · How much energy must change sides?

[Index](README.md) · [Prior work and test design](tiltbudget-protocol.md) · [Program](tiltbudget.py) · [Data](tiltbudget-data.csv) · [Examples](tiltbudget-examples.csv) · [Checks](tiltbudget-cost.csv) · [Trials](tiltbudget-trials.csv) · [Histogram](tiltbudget-hist.csv) · [Replay](README.md#replay)

The [overdraw test](paidpairs.md) assumed exactly half a unit arrived at each selected lamp. Let the source tilt that split in whichever direction helps, even with a complete list of future settings and outcomes. **Equal average powers can now hide the entire record.** We can still put a number on how much energy must have changed sides.

At 50% efficiency and a one-unit store per lamp, the simulated minimum was **1.819% of the launched energy**, averaged over 20,000 blocks of 64 launches. Spending energy only when a lamp would run short took 1.865%. Neither number sets a universal energy scale. Both assume one known unit is needed per report.

![Histogram of the least diversion in 64 launches. At high efficiency the three cost estimates separate.](tiltbudget.png)

## A bill that moves twice

Start each store with a half unit, its full capacity. AB/A means the wave reaches A and B and only A writes a mark. Try this history.

| Launch | Pair and mark | One least-cost supply to the pair, in order |
|---:|---|---|
| 1 | AB/A | ½, ½ |
| 2 | AB/B | ½, ½ |
| 3 | AC/A | 1, 0 |
| 4 | AB/B | 0, 1 |
| 5 | AB/A | ½, ½ |

During launches 2 through 4, B needs two units. It starts that stretch with at most a half and is selected twice. It must get **at least an extra half** from A on those two launches. A needs three over all five, precisely what its initial store plus five equal shares would have provided. It must recover the missing half elsewhere. These are separate positive and negative adjustments to A's income. At least one unit moves in total. The table attains this. An external supply could have simply given B the missing half.

A different example defeats waiting for a shortage. Try AB/A, BC/B, AB/A, AB/B. After the first two balanced launches both A and B are empty. Responding only to shortages requires reallocating the whole split on both remaining gates, at a cost of two halves. Sending the entire second pulse to B instead leaves enough for both later marks at a cost of just one half. The first three active turns of A or B cannot explain this saving alone. A future-dependent calculation is useful as a bound. This gives no evidence that the apparatus must use future information.

## A minimum from the observed record

Use [67D's settings, losses and prepared photon](paidpairs.md). On gate $t$ let $(i,j)$ be the selected pair and $b_{kt}$ each zero or one flag. For the alternative take incoming energies
$$
 u_{it}=\tfrac12+d_t,\qquad u_{jt}=\tfrac12-d_t,\qquad |d_t|\le \tfrac12
$$
and zero elsewhere. All energies are in units of a single calibrated mark. Stores start at capacity $K$ and may spill freely. Write $x_{kt}$ for each end fill. Define
$$
 L(b)=\min\sum_{t=1}^n|d_t|,\qquad
 0\le x_{kt}\le K,\qquad x_{kt}\le x_{k,t-1}+u_{kt}-b_{kt}.
$$
The observed choices are implicit in $L$. The incoming energy and a mark can settle simultaneously. No intermediate constraint or finite speed of control is imposed. Any device satisfying the balances incurs at least this cost. Sending the whole unit to each winner and splitting blanks equally is feasible for the target law, so $0\le L/n\le1/2$. The law has at most one mark per gate, always in the pair.

This bound remains **sharp with ensemble means fixed** if a global scheduler may choose splits using the complete record. Sample a record, choose an optimum and randomize over all permutations of lamp names by solving in permuted coordinates and permuting back. Because the law of the choices and marks is symmetric, either member of each selected pair receives mean $1/2$ conditional on that pair at that time. The cost is unchanged. Equal means conditional on all hidden data or on a complete fixed sequence of pairs are stronger demands. This is a joint probability construction. It need not arise from one fixed splitter, causal decisions or a microscopic detector.

### Why the calculation only needs half units

If $2K$ is an integer, create a node for every lamp at each time. Assign one free half at each of the two active nodes and the initial fill at time one. Add arcs of capacity one half in each direction between the active nodes, at cost one per unit of energy. Only the net flow matters and opposite flows can be cancelled. Carry unused energy to the next time at zero cost up to $K$. Send any excess to a common dump, also free. Each mark withdraws one. These are exactly the displayed inequalities with $d_t$ equal to the net flow. The arcs represent reassigning the incident shares.

Scale by two. All supplies, demands and capacities are integers, with disposal bounded by the total supply. A minimum-cost flow can therefore be taken integral by the [network integrality theorem](tiltbudget-protocol.md). One direct proof selects a vertex of the optimal face. Each node incident to a noninteger arc must be incident to at least two by integer balance. The fractional subgraph contains an undirected cycle. Perturbing its flow in both directions while maintaining balance is feasible for sufficiently small perturbations, contradicting extremality. Hence an optimum uses only $d_t=0,\pm1/2$. The proof permits continuous values and finds a discrete optimum because of the imposed costs and units. It does not quantize light.

Given a choice of split, keeping the largest feasible end fill can only help since disposal is free. Recurse backwards over the $(2K+1)^3$ initial fill triples for each suffix, testing the three splits, skipping negative balances, clipping at capacity and adding the immediate cost to the least remaining cost. For noninteger $2K$ the continuous program still applies.

### Lower and upper checks

Giving the extra share to its recipient from outside without taking it from its donor can only help. Thus [67D's minimum external bill](paidpairs.md) is a lower bound. A feasible rule leaves the split equal unless the winner lacks the necessary funds, in which case it diverts the missing amount from the other arm. The latter has no payment that gate. This is an upper bound, not a proof of optimality among causal controllers.

[Enumeration](tiltbudget-examples.csv) finds 48 failures of the immediate rule among the $9^4$ four-gate words for half-unit stores, and 24 failures of equality to the external bill among $9^5$ five-gate words. These word counts are not probabilities. Direct enumeration of all splits agreed for every three-gate word. The [continuous program](tiltbudget-cost.csv) agreed to $10^{-8}$ on the first 18 saved photon histories, also when all energy units were multiplied by 3.5. At zero capacity the minimum is a half per mark. With zero efficiency it vanishes. At the joint held-out $\eta=.6,K=1.5$ the estimated mean was .01173, below the primary cutoff. See the [scan](tiltbudget-data.csv).

| Sample at $\eta=.5,K=1$ | Outside | Least diversion | Immediate | Standard error of minimum |
|---|---:|---:|---:|---:|
| [1,000 saved photon blocks](paidpairs-records.csv) | .017305 | .017320 | .017859 | .000451 |
| [20,000 fresh blocks](tiltbudget-trials.csv) | .018182 | .018190 | .018653 | .000103 |

## What would falsify the small-fluctuation model?

Keep the pair and every flag per launch. Use the minimum per gate as a block score. Treat a malformed block conservatively as score zero and retain it. Calibrate store capacity, deposited energy, available income and the mean absolute deviation of each split independently. Charge false marks, missed energy, loss, drift, reset work, multiphoton inputs and ambiguous gates to the adverse score bound. The [primary comparison](tiltbudget-protocol.md) requires 20,000 independent 64-launch blocks, true mean diversion at most .004, total score bias at most .002 and rejection above .012. Neither a 50/50 average nor an assumed phase law establishes the .004 bound.

With those assumptions the null mean is at most .006. The photon mean is at least .0181213 from [67D's finite expected outside bill](paidpairs-data.csv), so at least .0161213 after adverse bias. Hoeffding gives false rejection at most .00316 and a relatively loose miss bound .0661. The exponential moment bound for a variable $X$ in $[0,1]$, $\mathbb E e^{sX}\le1+(\mathbb EX)(e^s-1)$, gives a sharper check for $X=2L/n$. Optimizing $s$ with either sign gives $\exp[-20000\,D_{\rm Bern}(.024\|p)]$, with $p=.012$ under the null and $p=.0322426$ for misses. These bounds are below $1.3\,10^{-41}$ and $4.5\,10^{-11}$ respectively. They exclude the risk of wrong calibration. No laboratory test was performed.

**Decision.** Mean power alone cannot distinguish this alternative. The fluctuation budget would have to come from another observation. Can interference at a balanced recombiner supply it without seeing the individual shares?
