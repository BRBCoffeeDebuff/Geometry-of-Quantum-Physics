# 83Z · Four randomized energy totals test action across colors

[Index](README.md) · [Prior work and test design](randomexits-protocol.md) · [Program](randomexits.py) · [Data](randomexits-data.csv) · [Trial scores](randomexits-trials.csv) · [Routing](randomexits-routing.csv) · [Resolution](randomexits-refine.csv) · [Band errors](randomexits-band.csv) · [Replay](README.md#replay)

**Sort the incoming light into cells by frequency and path. Send each entire cell to one of four energy meters at random.** The switches use different odds for different colors. Record only the four totals on each launch. These totals can tell whether all occupied cells carried the same energy divided by frequency. A trigger with four zero readings remains in the data. There is no need to classify any display as exactly empty.

One limit is visible on the right. When two photons land in the same cell, the switch moves them together. A smooth wave divided in two can put one unit into each cell. At one resolution it can therefore look more convincing than two actual photons. Refining the cells distinguishes these examples.

![Random assignment probabilities by frequency and opposite trends for the scores of two photons and a smooth wave of equal energy.](randomexits.png)

**Conservation alone does not derive a rule for detector silence.** A deterministic splitter conserves energy even when both outputs are positive on every nonzero launch. The conditional quiet probability can be zero at every interior transmission. [35Q](../OutcomeGeometry/quiet-proof.md) gives the extra composition assumptions needed there. Here we replace that inference with a controlled routing operation and an analog score.

## Apparatus and assumptions

Use a finite number of distinguishable cells with calibrated frequency labels $x_i=\omega_i/\omega_*\ge1$ and nonnegative cell energies $e_i$ in units of $E_*$. The cells can have correlated energies, a fluctuating source, unrelated colors, or no input. For now the frequencies are exact. We test whether every occupied cell has $e_i/x_i=a$, in physical action units $E_*/\omega_*$. The test variable $a$ need not be known in advance.

For each launch use fresh, mutually independent random switch choices independent of the incoming energies. Each switch sends **all** its cell to a chosen bank of a calorimeter, maintaining orthogonal modes so the energies add. Require that every routing reads the sums from a common distribution of cell energies. This routing is a permutation of paths with unused inputs empty. It cannot be replaced by letting each cell continuously illuminate all four banks. Such a split loses the random projection.

Use these probabilities with $r=1/x_i$.

| Meter coefficient $s$ | $-1$ | $0$ | $+1$ | $+2$ |
|---|---|---|---|---|
| Probability | $r/2-r^2/6$ | $1-r+r^2/2$ | $(r-r^2)/2$ | $r^2/6$ |

All are nonnegative and sum to one. The coefficients enter only arithmetic. Even the meter labeled 0 must measure its total.

## Three moments from four totals

Let $H$ be the sum of the four readings and $Z$ the signed sum with the table coefficients. For the choice $S_i$ of cell $i$ the table gives
$$
 \mathbb E S_i=0,\quad\mathbb E S_i^2=1/x_i,\quad
 \mathbb E S_i^3=1/x_i^2 .
$$
Conditional on the input, $Z=\sum S_i e_i$. Independence and zero means kill the cross terms of both powers, including the terms with two equal indices and a third different one. With $W=\max(1,H)^{-3}$, it follows that
$$
 \boxed{\quad
 D(a)=\mathbb E\,W(Z^3-2aZ^2+a^2 H)
 =\mathbb E\,W\sum_i e_i(e_i/x_i-a)^2 .
 \quad} \tag{1}
$$

Thus $D(a)\ge0$ with equality precisely when all positive cells have that action almost surely. A single observed score can be negative. The normalization $W$ is unchanged by the random routes, is strictly positive for every finite input and keeps all quantities bounded without moment assumptions. In particular $D(a)/\delta^2$ bounds the **expected weighted energy** in cells whose action differs from $a$ by at least $\delta$. It does not bound the number of weak cells.

Set $A=\mathbb E WH,\ B=\mathbb E WZ^2,\ C=\mathbb E WZ^3$. If $A>0$, the best common action is $B/A$ and the minimum is $C-B^2/A$. This is an energy-weighted variance times $A$, with the launch weight included. If $A=0$ the experiment contains no signal and the scale is unidentified. Finite estimates of the minimum can be negative. Use independent validation or simultaneous intervals when fitting the scale.

Why four? For this particular single signed-sum construction with the stated three moments, the moment columns $(1,0,r,r^2)$ span dimension three as $r$ varies. With three or fewer fixed coefficients the allowed probability vectors with sum one and mean zero form at most a line unless every coefficient is zero. Their image cannot contain the parabola in the last two coordinates for three distinct colors. The table is sufficient and minimal **for this construction**. This is no lower bound on all possible instruments.

## Which amounts are resolved?

For a band represented by $x_i$ with true relative frequency error at most $\epsilon$, an isolated exact-action contribution has $|e_i/x_i-a|\le a\epsilon$. With no collisions its contribution to $D(a)$ summed over all cells is bounded by $a^2\epsilon^2 A$. The [band check](randomexits-band.csv) reaches this bound. More than one contribution in a cell changes the question.

For two equal photons of unit energy at $x=1$, a balanced lossless fan-out into $m$ paths gives probability $1/m$ of the same cell. This follows by expanding the square of a normalized sum of creation operators. The amplitudes for a double occupancy and an unordered distinct pair are $1/m$ and $\sqrt2/m$ respectively. Only a collision costs anything, giving conditional score $2/8=1/4$ and $D(1)=1/(4m)$. More generally $n$ independent equal-frequency arrivals collide with probability at most $\binom n2/m$ by a union bound. This needs a source and splitting model.

A deterministic classical wave with total energy two spreads $2/m$ to each cell and gives $D(1)=(2/m-1)^2/4$. At $m=2$ this is zero, at large $m$ it tends to $1/4$. The [resolution table](randomexits-refine.csv) compares both models. A classical source of independent grains reproduces the photon result. In standard quantum optics the switched readout is a sum of commuting input mode energies for every switch pattern, so it has the required common law even for a superposition of occupations. If modes are coherently recombined into the same output mode instead, that premise needs to be checked again.

## One prospective comparison

Choose either $x=1$ or 2 with equal probability. In one preparation energy $x$ occupies one cell. In the alternative two spatial cells each receive $x/2$. Both give the same total energy histogram. At $a=1$ the means of (1) are zero and $.25(1+1/4)/2=.15625$. If the two switches share one random assignment, the split model is exactly indistinguishable from the unsplit one. This also happens if the two cells are merged. Independently verify the switch probabilities and their joint randomness, the path and frequency separation, energy gains and offsets, linearity under coincident arrivals, missed and saturated readings, optical loss and feedback to the source.

Take 300,000 independent triggers. For $a=1$, $Z/\max(1,H)\in[-1,2]$, so a score is in $[-3,9]$. Reject a zero population gap if the absolute sample mean exceeds
$$
 .005+12\sqrt{\log(200)/(2\cdot300000)}=.04066\ \text{approximately}.
$$
This two-sided test has size at most 1% allowing absolute systematic bias .005. With the same allowance the miss probability against the specified split is at most $\exp[-2(300000)(.15625-.005-.04066)^2/144]$, below $10^{-21}$. Negative deviations can diagnose broken assumptions. The rule tests **unit action in occupied cells of this apparatus**. A null does not establish an elementary quantum. The fitted scale is reported separately. The other cases are exploratory.

Run **python3 -B LocalExchange/randomexits.py** in the [replay environment](README.md#replay), seed 8326. The code enumerates assignments, independently draws switches and sums meter energies before scoring. It also expands a two-boson optical output and compares independent draws. Exact checks pass $10^{-10}$, with samples within six standard errors. The primary simulated means were −.00218 and .15780. A held-out example with a common action .7 fitted .6982. It nevertheless **failed to reject** unit action at the conservative threshold. A misassigned frequency in another trial produced an ideal gap of only .00781. These failures illustrate limited sensitivity even with a large sample.

**Assessment.** Three moments test a common action at many colors with no assumption of a quiet-probability law or an infinite hierarchy of interchangeable cells. The frequency dependence of the switch odds is engineered to test the action hypothesis. It does not explain why nature would realize the equality. No finite resolution alone turns a statement about the cells into a statement about elementary objects.
