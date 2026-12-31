# 64J · Can four meters check the source as they measure it?

[Index](README.md) · [Prior work and test design](pairroute-protocol.md) · [Program](pairroute.py) · [Data](pairroute-data.csv) · [Reflection check](pairroute-check.csv) · [Replay](README.md#replay)

Make two rows of meters. On each launch a fair switch sends the entire pulse to one row. A randomly oriented polarization analyzer splits the pulse across that row. Add the left readings and subtract the right ones. Then add the top readings and subtract the bottom ones.

The row difference feels **all** the incoming energy. The left-right difference feels a **projection** of the polarization. Brighter flashes increase fluctuations in both differences. That lets us drop [64I's input calibration](sixaxes.md) even for a source that remembers what happened.

![Four meters form a square. Take a difference across the columns and a second difference across the rows. Leaking the axis spoils the test.](pairroute.png)

This is a conditional test of how **actual energy** reached the meters. Applying the arithmetic to four amplified click labels would leave the central premise unchecked.

## A comparison without a source distribution

Use the same energy unit and six physical analyzer settings as [64I](sixaxes.md). All input modes undergo the stated transformation. For each launch let $T$ be the finite nonnegative incident energy and $s$ the three Stokes components. Draw the direction $a$ and the row sign $b$ independently, uniformly and freshly after the input is fixed. The incident differences are
$$
 X=a\cdot s,\qquad Y=bT.
$$
Both have zero conditional mean and the conditional squared steps obey
$$
 \mathbb E[X^2\mid\text{input, past}]=|s|^2/3\le
 T^2/3=\mathbb E[Y^2\mid\text{input, past}]/3.
$$
For cumulative true differences $U,V$, the quantity $U^2-V^2/3$ therefore has nonpositive expected drift, whenever integrable. The linear terms vanish by fresh randomization. A common mode with arbitrarily varying intensity and pure polarization reaches equality. This argument uses no assumption about the input polarization or its relation to earlier choices and readings.

For a single photon, the same two whole-pulse routes apply. A measurement pays a full unit to just one column in the selected row. Averaging the signed axis makes the column sign fair, even at fixed input polarization. The row sign is independent. The ideal raw mean of $(U^2-V^2/3)/n$ is now $2/3$ in units of squared single-photon energy. This is ordinary quantum optics. A classical indivisible object choosing a column stochastically can have these same two unconditional walks.

## Accounting with storage and any pulse energy

Use $n=1024$ gates. Each physical meter can keep up to one energy unit between gates. Charge all other inflows, outflows and absolute read errors across the four meters at most $.001n$ in total in each block. Account for quiet intervals as well. Charge any unmonitored flow between meters at both ends. No reset is assumed. Summing conservation over **any interval in the block** gives
$$
 |P-U|\le d,\quad |R-V|\le d,\quad d=4+.001n=5.024,
$$
where $P,R$ are the measured column and row differences over that interval and $U,V$ the true incoming ones. This includes individual gates. A monitored drain can be added back to its meter, with calibration error charged to the allowance. The mathematical requirement is these interval bounds on valid blocks.

On any invalid read, measured absolute row step above 2 or measured absolute row prefix above 128, set the block score to $-7$. Otherwise use the whole block and set
$$
 W=\min\!\left\{6,\frac{(|P|-d)_+^2-(|R|+d)^2/3}{n}\right\}.
$$
**Claim.** Given the past at the beginning of any block, $\mathbb E W\le0$ for this continuous supply, even without a finite mean of $T$.

**Proof.** For the proof alone freeze both incoming sums before a gate whenever its committed energy exceeds $2+d$ or the preceding true row prefix already exceeds $128+d$ in absolute value. Stay frozen for the rest of that block. These decisions precede the fresh signs. The stopped sums are bounded, so conditional drift applies and the final stopped difference of squares divided by $n$ has nonpositive conditional mean. Its value is always at least
$$
 -\frac{(128+d+2+d)^2}{3n}>-6.385.
$$
On every valid block within the measured cutoffs the comparison never froze, by the interval bounds and $|Y|=T$. Its final value dominates $W$. On all other blocks $-7$ lies below even the worst stopped value. This proves the assertion. The observer never has to identify a hidden burst or estimate the stopping time. In particular the proof also covers genuine instrument overflows that are reliably flagged. Saturation disguised as an ordinary small reading can break the premise.

## Precision and challenge

For a primary test use 30,000 consecutive blocks, about 31 million launches. Reject the specified supply for mean $W>.145$. Under the null each conditional mean is nonpositive and the score lies in $[-7,6]$. The fixed-sample conditional Hoeffding bound is $\exp[-2(30000)(.145)^2/13^2]<.000574$. It is conditional on the calibration assumptions. No postselection, no repeated tests over alternative block lengths.

With one unit photon per gate and ideal measurement, propagation of two fair walks gives [mean .335124](pairroute-check.csv) and probability .00010861 of an exceptional block. The same bound about the ideal mean gives missed rejection probability below .0000027. This is a prospective sensitivity calculation. Extra invalid blocks reduce the score by at most 13 times their fraction. Unbounded errors hidden inside accepted readings are a more serious concern.

Prepare a fixed input polarization at a known carrier and use the same switches, energy scale, full gates and receiver records for both hypotheses. Calibrate mode coverage, leakage of the choices, switching work, the four reservoirs, energy response including saturation flags, timing of returns and recovery, background, efficiency and lost heat independently. Bound deviations in the delivered differences by the allowance or recompute the factor for the actual optical transformations. This is a stringent requirement on the instrument. A freely powered readout, unaccounted loss, or an analyzer stage retaining pulses for future settings need not obey it.

## Checks and failed shortcuts

Run **python3 -B pairroute.py**. The program computes the ideal row walk with absorption at $\pm129$ by probability propagation. Reflection in the two walls gives the independent image sum $\sum_k[p(r+516k)-p(r+258+516k)]$ inside, with $p$ the unrestricted walk. This sum solves the same recursion with zero boundary values. The two score means agree to $10^{-9}$.

In independent [test blocks](pairroute-data.csv), seed 64010, the ideal sample scored $.324\pm.0074$ (one simulated standard error). A source with vacuum, one and two identical excitations in proportions .02, .95, .03, and .99 independent capture scored .324. Each captured excitation in that model samples the same polarization probability within a gate. Both excitations travel to the same row. A steady wave, an adaptive wave and local meters that hold fractions until they can pay integers all scored below zero. The three-unit burst control crossed the step limit in every simulated block.

Two particularly useful failures are worth keeping.

* **Leaked axis.** A wave aligned with the current axis but ignorant of its sign scored .339. Its unconditional two signs can exactly reproduce the ideal comparison. The field must precede the new choice.
* **Deleted blocks.** Let the source inspect the first 1,023 gates. If the absolute column difference is at most 32 or the absolute row difference at least 20, send a final 1,000-unit burst. Otherwise continue normally. Keeping only blocks that pass the cutoffs gives a spurious **1.151**. With all blocks it scores **−6.704**.

The geometric gain here is modest and specific. Random projections replace a model of the pulse fluctuations. The price is a second switch and four separately bounded meters. Neither a fixed amount per event nor a mechanism for the quantum choice follows.
