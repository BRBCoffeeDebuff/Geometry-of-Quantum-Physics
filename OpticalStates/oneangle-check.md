# 41Q · One wave with an exact 36-degree cost

[Picture](oneangle.md) · [Theory](oneangle-proof.md) · [Predeclared comparison](oneangle-protocol.md)

## Proposed instrument

Use the three lower and three upper Laguerre orbitals with width $\tau$ and time shift $t_0$, and the $x=3/4,\phi=0$ target. Prepare the single promotion in the strongest singular direction, then apply the weighted exchange. The drive has angular half-width $\Omega$ and duration $\pi/(6\Omega)$ or the equivalent integrated budget. Undo the full ideal target preparation with an independently calibrated analyzer and count the corresponding occupation pattern. Count every trigger. Extra fermion orbitals can finish in any state. This proposal assumes controlled access to these temporal orbitals. A local voltage pulse is not known to implement the analyzer.

* With no interactions during preparation, even the best freely selected determinant or mixture has $F\le.65450850$. With the exchange, the attainable optimum is $F=.98907380$ at the stated budget. Ordinary fermionic quantum mechanics predicts both. A classical mode network programmed with the same amplitude matrix and input predicts the same projected intensity. The restriction to free fermion inputs and the conversion to trial probabilities are additional assumptions.
* [One discrimination test](oneangle-test.csv). Independent calibration must bound absolute probability bias by .01 under either promise. For example allow .003 for preparation error in trace distance, .003 for integrated operator error in action units divided by $\hbar$ and .004 for the analyzer effect including missed records. Independently test orbital overlaps including phase, leakage, relative link strengths, duration and detector response. A .01 bound requires validation across the relevant input space. A target check alone cannot provide it.
* At least 78 successes in 94 independent launches rejects free preparation. Fewer rejects the promised optimal exchange success, allowing for the same bias. With midpoint .82179115, each one-sided Hoeffding bound is .00956 or less conditional on calibration. This distinguishes two preparations under the same verification, with a different allowed interaction. A poor exchange result can reflect bad controls. The experiment alone cannot prove optimality or rule out standard quantum mechanics.

## Where the calculations failed

1. The naive weighted extension of the [equal-amplitude proof](detour-proof.md) uses the wrong cofactors. [320 complex matrices](oneangle-minors.csv) retain both versions. The wrong identity mismatched by up to 9.66 in unnormalized units. The corrected one agreed to $2.8\,10^{-15}$. The proof uses a bound between the two expressions.
2. At two equal amplitudes and a zero third, floating-point normalization sent the largest weight just below one half. The nearly cancelling circumradius denominator gave a false free overlap of zero. [Boundary replay](oneangle-boundary.csv) keeps this bug and the stable form. For squared weights $a\ge b\ge c$ use $a$ when $a\ge b+c$ or $c=0$, else $a/[1-(a-b-c)^2/(4bc)]$. On normalized amplitudes proportional to $(1,1,t)$ the exact value is $1/[(2+t^2)(1-t^2/4)]$ near zero.
3. [Quadrature](oneangle-grid.csv) of the traveling kernel uses two independent positive frequencies and orbital projections, with no input of its predicted coefficient matrix to the integration. A wide cutoff with only 12 nodes per direction can be worse than a shorter interval with adequate resolution. At $x=.75$ the recovered angle was .281 instead of .628 radians. At cutoff $40/\tau$ and 96 nodes per direction the largest matrix discrepancy across five tests was below $1.8\,10^{-13}$ against $10^{-7}$. The width, shift and relative phase are varied.

## Independent checks

[Script](oneangle.py), seeds 4121 and 4122. [129 exact evolutions](oneangle-data.csv) use fermionic hops on the 20-dimensional sector, and an independent spin construction on the full 64 states for spectral widths. Error or positive excess below $1.2\,10^{-15}$ against $10^{-9}$. Reversing one link for equal amplitudes reduces success to $1/9$. Exchanging links can be invisible at symmetry. [65 held-out frames](oneangle-aux.csv) check the maximal eigenvalue over every final auxiliary superposition, with up to six extra modes. [Pulse curve](oneangle-wave.csv) compares the analytic singular amplitude to direct singular decomposition. Grid points are deterministic checks, separate from the design for random launches.

Run at the repository root with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/oneangle.py
python3 -B OpticalStates/oneangle_plot.py
~~~
