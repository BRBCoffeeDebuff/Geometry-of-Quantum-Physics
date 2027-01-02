# 87Y · What can a single photon tell us?

[Index](README.md) · [Prior work and test design](onecopy-protocol.md) · [Program](onecopy.py) · [Data](onecopy-data.csv) · [Trials](onecopy-trials.csv) · [Copies](onecopy-copies.csv) · [Receivers](onecopy-modes.csv) · [Replay](README.md#replay)

**One perfect photon gives only a 58.36% chance of identifying the launch, even with the best receiver for these two known alternatives.** A coherent wave experiment can read out a whole list of angles. A single photon arriving at the same mixer produces one random result. The same wave geometry describes both comparisons.

| Receiver | Ideal one-photon accuracy | With example source and detectors |
|---|---:|---:|
| Original ports | 50.00% | 50.00% |
| Quarter-turn mixer | 54.82% | 53.22% |
| Basis optimized for the ideal photon | 58.36% | 55.56% |

![One decision from a photon and the improvement from identical copies](onecopy.png)

It takes **59 ideal copies of the same unknown choice** to reach 95% accuracy with optimal discrimination. Redrawing the hidden preparation on every trial would answer another question.

## Same propagation, specified readout

Implement the [87T pair](sameall.md) as two passive four-mode transformations in a laboratory. An independent random bit selects one with equal probability. Put one photon in the central input and vacuum in the others. At the forward turn send only the four matched optical modes to the receiver. Their single-photon states have unit amplitude columns $v,w$ related by a swap of ports 1 and 2, after fixed phase compensation. This is a programmed single-photon comparator. It does not assume the continuous rotor deposits themselves cause clicks. No access to the setting, row coordinates, timing tags, scattered light or reset. Use matched temporal and polarization modes.

Original port counting cannot distinguish the exact pair. Independent phase erasure makes the two density matrices identical. A quarter-turn mixer gives two exchanged probabilities .216281 and .119957 and two unchanged ones. The best decision on the latter two is a fair guess. This yields $(1+.096324)/2$.

## Standard optimum and why it is attainable

The overlap is real by the swap, $v^\dagger w=1-|v_1-v_2|^2$, about .98590728. The normalized sum and difference directions $e_+,e_-$ are orthogonal. On their span the difference of projectors $vv^\dagger-ww^\dagger$ has zero diagonal and off-diagonal $\sqrt{1-|v^\dagger w|^2}$. The best binary decision projects onto the positive eigenvector, since for any effect $0\le E\le I$ the trace against the difference cannot exceed its positive eigenvalue. The basis is $(e_+\pm e_-)/\sqrt2$ completed on the orthogonal complement. It is implementable by a four-mode unitary followed by counters.

For $k$ identical copies, tensor products raise the overlap to its $k$th power. The [known Helstrom formula](onecopy-protocol.md) becomes

$$
 P_{\rm correct}=\tfrac12(1+\sqrt{1-|v^\dagger w|^{2k}}).
$$

The overlap and table use the numerical root, not an exact algebraic value. Direct diagonalization agrees to $10^{-12}$. Independent midpoint exponentials at 2,048 then 8,192 steps differ from adaptive amplitudes by less than $5.6\times10^{-8}$ and $3.5\times10^{-9}$. The preceding [rational bracket](sameall-trials.csv) suffices for the displayed percentages. Moving $x$ by $3\times10^{-8}$ changes the diagonal generator before multiplication by $T$ by at most $10^{-7}$ by the slope bound $1/p_i$, hence either unit vector by at most $4\times10^{-7}$. Propagating this to the overlap leaves the 58 versus 59 copy decision unchanged.

## Count every gate

For an explicit sensitivity calculation take vacuum, one and two photons with probabilities (.08,.91,.01) per clock trigger. Each occupied pulse is a number state in the chosen single optical mode superposition, so count probabilities in the output modes are multinomial conditional on number. Uniform total detection efficiency .72, independent dark probability .0001 per counter, 10 ns coincidence gate, 1 µs between gates. Assume timing acceptance is included in efficiency, one binary report per channel per gate, complete recovery by the next gate, no afterpulses and no external tags. These are illustrative assumptions, not laboratory data.

If $q_i$ are the receiver output fractions and $S$ a subset of counters, all clicks lie within $S$ with probability

$$
 B(S)=(1-d)^{4-|S|}\sum_{n=0}^2 p_n
 \left(1-\eta\sum_{i\notin S}q_i\right)^n.
$$

Subtract probabilities of proper subsets from $B(S)$ to get each exact pattern. Guess the more likely launch for that pattern, randomizing ties. In the ideal case there is exactly one click. For the imperfect example with the ideal optimized basis the unconditional probabilities of none, exactly one, exactly two and at least three clicks are .335450, .661832, .002718 and .000000524. The [record](onecopy-data.csv) uses bit $i$ for channel $i$, including bit zero. Tiny ideal nonphysical counts around $10^{-16}$ are subtraction roundoff. The lossy receiver is evaluated in the fixed ideal basis with a pattern decoder. No general optimality under loss is asserted.

## Verification and decision

Run **python3 -B LocalExchange/onecopy.py**, seed 8725. Each of six receiver/source settings has 100,000 independent simulated gates. Photon draws, routing, loss and dark events are generated independently of the subset calculation. The greatest pattern discrepancy was below .00236. Accuracy deviations were below .00185. With locked parameters reject a setting for an accuracy discrepancy exceeding $\sqrt{\log(12/.05)/(2n)}=.005235$ at this size, simultaneous Hoeffding coverage for six comparisons. Pattern checks are separate code checks. For a laboratory test reserve confidence for independent calibration and expand the acceptance intervals accordingly.

Calibrate number populations and any higher tail with a separate heralded split test, dark rates with blocked input, efficiency and recovery against calibrated pulses, and mode overlap, phase stability, delays and switching leakage by independent interference and timing tests. The [previous experiments and source checks](onecopy-protocol.md) motivate retaining coincidences. No adjustment or removal of ambiguous gates is allowed. A violation challenges the input, isolation, counters or assumed measurement model. It supplies no evidence for a fractional action causing two clicks. The geometric model has yet to derive a count rule independent of ordinary quantum mechanics.
