# 32Y · A response envelope for the purity witness

[Reading the test](ramp.md) · [Protocol](ramp-protocol.md) · [Sharp-floor proof](ratepurity-proof.md)

## One quantum collected, all losses retained in the calculation

Keep the same charge-one source with no initial vacancies. Let each incident oscillator mix linearly with an independent vacuum mode at that frequency. Split its creation operator into collected and lost parts with amplitudes $t_j,l_j$ of squared moduli $\eta_j,1-\eta_j$. Allow arbitrary phases on these amplitudes. The herald projects onto precisely one collected quantum without learning its frequency.

For a configuration of $k_m$ lost quanta at each frequency and a single collected one at $j$, expand the powers of the transformed creation operators in the [input state](orbital-proof.md). The coefficient is

$$
\psi_{j+r}\frac{t_j}{\sqrt j}\prod_{m\ge1}
\frac{l_m^{k_m}}{\sqrt{m^{k_m}k_m!}},\qquad r=\sum_{m\ge1}m k_m .
$$

This includes $k_j>0$ in the collected harmonic. The factor $\sqrt{k_j+1}$ from choosing one visible quantum cancels the corresponding factor from $(k_j+1)!$. Thus the lost vector depends only on the remaining grade $r$, even when resolved and lost frequencies overlap. Its norm squared is the zero-collected probability $A_r(\eta)$. Distinct grades are orthogonal. The compressed matrix is $M_{jr}=\psi_{j+r} t_j\sqrt{A_r(\eta)/j}$. No assumption of a classical mixture of losses is needed.

The [marked recurrence](filter-proof.md) gives $A_n$ and $B_n$ at each grade. On diagonal $j+r=n$ the squared norm is $B_n=\sum_{j=1}^n \eta_j A_{n-j}/j$, and the largest squared entry is $c_n=\max_{1\le j\le n}\eta_j A_{n-j}/j$. Apply the [32X orthogonality argument](ratepurity-proof.md) to these values, skipping zero-norm diagonals. This proves the extension to any **known** profile. Frozen per-frequency phases multiply rows or rotate the lost basis, so they do not change this purity.

## Make the uncertainty uniform

Write $d_j$ for the reference transmission, $A_n^0,B_n^0,c_n^0$ for its values. Suppose

$$
D\ge\sum_{j\ge1}\frac{|\eta_j-d_j|}{j}.
$$

At grade $n$ couple the two classical **count laws** by using the same random permutation and the same uniform mark on each cycle for both settings. The expected number of cycles of length $j\le n$ is $1/j$ by counting marked cycles. The probability of even one different mark is at most $D$ by the union bound in expectation. Consequently both $|A_n-A_n^0|$ and $|B_n-B_n^0|$ are at most $D$ for all $n$. This coupling is only used for diagonal count probabilities. It cannot stand in for the joint amplitudes in the previous section.

Here $d_j=0$ through 60, $(j-60)/8$ for $61\le j\le67$, then 1. Entrywise,

$$
\frac{\eta_j A_{n-j}}j\le
\frac{d_j A^0_{n-j}}j+\frac{|\eta_j-d_j|}j+\frac{d_jD}j
\le c_n^0+\frac{62}{61}D .
$$

Hence in the [32X proof](ratepurity-proof.md) use $\bar B_n=\min(1,B_n^0+D)$ and $\bar b=\max_n\bar B_n$. Bound the allocation $z_n=h_n/B_n$ by

$$
\bar z_n=\min\left(1,\frac{c_n^0+62D/61}{B_n^0-D}\right)
$$

when $B_n^0>D$ and by 1 otherwise. The true allocations still sum to at most 1. For a chosen $t>0$ use Cauchy weights $t+\bar b-B_n$, then replace each $B_n/(t+\bar b-B_n)$ by its increasing upper surrogate with $\bar B_n$. Filling these relaxed caps in decreasing order of $\bar B_n$ gives a valid uniform bound. The standard mixture argument works even if individual preparations have distinct profiles within the same budget. The two copies must still be independent with the same average output.

## No unstated high-frequency truncation

The nominal generating function gives $\sum_r A_r^0=\exp(\sum_{j=1}^{67}(1-d_j)/j)\le e^{H_{67}}\le67e$ using $H_n\le1+\log n$. From the single recurrence,

$$
n B_n^0=\sum_{j=1}^n d_j A_{n-j}^0+\sum_{j=1}^n(1-d_j)B_{n-j}^0
\le67e+67<268.
$$

Thus after 384 every nominal score is below $268/385$. At each tested error allowance the last grade used has a strictly higher nominal score. All grades below 61 have zero nominal score. This proves the ordering used by [the exact arithmetic code](ramp.py) covers the unrestricted ladder. The [summary](ramp-certificate.csv) is rounded. At $D=.001$, 78 grades suffice. The rational calculation at $t=1/64$ yields $H\le.76866$, $U\le.64436$ for $p\ge.820$ and the unrounded inequalities give $\eta_{\rm out}^2p^2(1-U)/2\ge.09685$ with $\eta_{\rm out}=.9$. Scanning multiple proof parameters gives simultaneous mathematical bounds, with only one primary test. A plot draft included a rate past the nominal maximum. The [curve](ramp-data.csv) now ends each profile at its feasible range.

## Where the hypothesis can fail

A constant fractional loss at arbitrarily high harmonics makes this particular error budget divergent. Passing a finite set of probes cannot establish the full weighted sum. One route is a physical or prepared grade cutoff $N$, for which $j>N$ never occurs. Another is to establish independent power-law bounds beyond the tested band and sum their contribution. For example $|\eta_j-d_j|\le C/j$ for $j>N$ gives a tail at most $C/N$. Neither assumption is part of the mathematical count law. Thermal inputs to the unused ports, frequency mixing, an unknown nonlinear clamp and a number herald that learns frequency change the amplitude calculation.

[Small-system check](ramp-check.csv) expands every partition through grade 11 and every binomial split, compares the full reduced matrix to the compressed formula, and includes overlapping transmitted and lost frequencies. [Profile challenges](ramp-state.csv) use fixed energies, coherent superpositions, translation, dephasing, and a response shifted at harmonics 40 and 100 by +.02 and −.05. The weighted cost is exactly .001. The larger numerical packets use a finite span. The proof does not require them to optimize the score.
