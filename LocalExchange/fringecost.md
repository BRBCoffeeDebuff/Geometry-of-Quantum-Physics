# 86I · What a halfway fringe can say about one excitation

[Index](README.md) · [Prior work and test design](fringecost-protocol.md) · [Program](fringecost.py) · [Data](fringecost-data.csv) · [Number-space checks](fringecost-trials.csv) · [Tail controls](fringecost-mix.csv) · [Replay](README.md#replay)

A pulse moves from source to receiver. At each time the same average fraction has arrived in two experiments. In one, every launch carries one excitation. In the other, half are empty and the rest move a pair together. By the end both average exactly one.

Stop fresh launches halfway, mix source and receiver on a balanced splitter and subtract its two readings. **The single excitation can give full contrast. The pair that moves together gives none.** The picture below also shows the best pair at this halfway test alone. It gives 91.86% and later delivers only 62.5% on average.

![Identical arrival curves separate in a halfway interference measurement](fringecost.png)

An ordinary passive splitter fed by two photons can give full contrast too. Its **two-particle** generator spans twice the frequency range allowed in the first comparison. Measuring only the optical frequency differences of a weak probe will miss this. The strength assumption is the main experimental obstacle.

## What the comparison assumes

Adopt ordinary bosonic modes with a conserved total number $n$ of signal excitations, initially all in source $S$. The receiving mode $D$ and any other signal modes start empty. There may be internal apparatus states, spectators and tags. Purify initial mixtures if needed. Assume that in each occupied number sector the autonomous joint generator has occupied angular frequencies within an interval of width at most $2\Omega$. Its center may depend on the sector. This is a restriction on the whole occupied motion, including any control clock. The mean $\bar n>0$ is finite. All modes are calibrated in a common action unit.

Write $t=\Omega\tau$ and stop at $t=\pi/4$. At a fixed phase read the balanced difference

$$
V=\frac{\langle a_D^\dagger a_S+a_S^\dagger a_D\rangle}{\bar n}.
$$

This is a signed, normalized difference of mean output numbers. A phase scan can measure the largest absolute value, but the test uses a preselected phase. The share of **mean action** emitted in single-occupation trials is $f=\Pr(n=1)/\bar n$. The sharp halfway bound is

$$
|V|\le f+(1-f)\frac{3\sqrt6}{8}.
$$

Consequently a calibrated value 0.98 forces $f\ge0.7544$. Either the signal contains single occupations under the stated model or the model or calibration fails. With the extra assumption of exact complete arrival at $t=\pi/2$, the sharper inequality $|V|\le f$ holds.

## Why two particles suffice for the proof

Condition on a sector $n\ge2$ and trace out all but two particles, in the symmetric first-quantized representation. This is a calculation of a reduced density operator, with no physical particle tagging. The overlap of the entire evolved state with the initial one has magnitude at least $\cos t$: after centering the frequencies, the real part is the mean of $\cos(tx)$ for $|x|\le1$. Thus the pair has probability at least $1/2$ to be in $|SS\rangle$ halfway. The normalized difference in that sector is the pair expectation of $C=(c_1+c_2)/2$, where $c$ exchanges $S,D$ and is zero elsewhere.

On the symmetric basis $|SS\rangle,|SD\rangle_{\rm sym},|DD\rangle$ the matrix $C$ has nearest-neighbor entries $1/\sqrt2$ and zero diagonal. Adding $\lambda |SS\rangle\langle SS|$ for $\lambda=\sqrt6/4$ gives largest eigenvalue $2\lambda$. Check by multiplying its strictly positive eigenvector $(1,\sqrt3/2,1/2)$ and using positivity of the matrix. Sectors with a spectator have norm at most $1/2$. Reversing the sign of $C$ is a mode phase change. Hence

$$
|\langle C\rangle|\le 2\lambda-\lambda/2=3\sqrt6/8 .
$$

The single sector has maximum 1. Average with weights $n\Pr(n)/\bar n$. Off-diagonal coherences between total numbers disappear from these number-preserving observables. No occupation cutoff enters the proof.

For equality, let $n=2$ and rotate $|SS\rangle$ at unit speed into $(\sqrt3|SD\rangle_{\rm sym}+|DD\rangle)/2$. Halfway the eigenvector above is attained after normalization. At the end the destination fraction is $3/8+1/4=5/8$. Single and pair devices can be put into different blocks of a single generator to realize mixtures.

**Exact final arrival.** In every contributing sector the final state then has all particles in $D$. It is orthogonal to the launch. At $t=\pi/2$ the spectral average of $\cos(tx)$ can vanish only on $x=\pm1$. Orthogonality requires equal weights. Up to common carrier phase the halfway state is exactly the initial plus the final state divided by $\sqrt2$. A one-particle exchange cannot connect these endpoint configurations when $n\ge2$. Their halfway difference vanishes. Even one particle can give zero when an unobserved internal state retains a perfectly distinguishable tag.

## Controls and limits

* Directly rotating the complete configurations takes every $n$ through the same fractional mean $\sin^2t$. Passive mode rotation at unit rate gives that same fraction and full halfway contrast at every $n$, but the occupied generator has half width $n$. Its action on the symmetric product is the sum of the single-particle generators and both extremes have nonzero weight. Slowing by $n$ restores the cap and loses the fast arrival. An ordinary classical pair of amplitudes also gives the same fraction and full contrast for every classical action. This last system has no quantum number sectors.
* The program compares DOP853 and matrix exponentials for 1, 2, 3, 8 and 27 excitations. It separately minimizes a Rayleigh bound with variable penalty in the **full** two-mode number space up to 64. The two-particle bound agrees to $10^{-8}$. Tables include tag and passive controls. Rare large pulses of size $m$ with probability $(1-f)/m$, single pulses with probability $f$ and otherwise vacuum keep mean one while making the second moment arbitrarily large.
* The readout requires number-linear calibrated absorption or repeated integrated powers on independent launches, including all misses, with the same reference scale. For an illustrative fixed-phase test let $\bar n=1$, $\mathbb E n^2\le2$ independently certified, and total upward bias at most 0.005. With one million independent launches the one-sided Chebyshev deduction at 1% is at most 0.01415 for the ideal difference since its magnitude is at most $n$. An observed average of 0.94 then rejects $f=0$. Extra readout noise needs its own variance allowance. With no tail control on emitted action this precision calculation fails.

This is a conditional witness inside conventional quantum mechanics. It assumes occupation numbers, linear measurement of them and a bound on hidden collective rates. The comparison gives no derivation of their spacing. The stronger inference with exact arrival also needs an error analysis before experimental use.
