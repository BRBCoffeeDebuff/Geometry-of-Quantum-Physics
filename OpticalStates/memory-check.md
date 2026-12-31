# 38F · Test for use of the earlier field

[Reader](memory.md) · [Assumptions and proof](memory-proof.md) · [Predeclared comparison](memory-protocol.md) · [Replay](README.md#replay)

## Physical signals and prediction

Let one gate duration be the unit of time. At fixed clock and phase reference drive one real traveling channel with a coherent mean signed field $+1$ on $(-2,-1)$, $-1$ on $(-1,0)$ and zero elsewhere, before normalization. Its time integral is a tent. The unscaled action in the [33K units](../ActionScale/overlap-proof.md) is $A=4\log 2/\pi$ by the triangular weight identity, independently integrated in [the solver](memory.py) including the entire tail. Multiply the drive by $2/\sqrt A$ so the total mean occupation is four. For $t>0$ the half-integrated coordinate is
$$
q(t)=\frac4{\sqrt{\pi A}}\left[\sqrt{t+2}-2\sqrt{t+1}+\sqrt t\right].
$$
The drive is over. The coordinate remains negative. Moving the pulse earlier by a gap $g$ shifts the expression to $q(t+g)$. Numerical evaluation uses the rationalized difference to avoid cancellation.

The history receiver uses the two [38D sine templates](filters-check.md) on $(0,1)$ with unit exponential sensitivity and optimum calibration, hence vacuum blank $\alpha=.8459798$. At zero gap the projections are $-.381351$ and $+.136075$. Their squared sum is .163945. The predicted blank rate is .718058. A freshly initialized receiver confined to the physical gate has the same blank rate in the two groups, whatever its vacuum calibration. An ordinary classical processor that stored the drive can compute the history prediction and use an extra random draw. Standard coherent theory permits the history effect on the entire past. A pre-existing field tail or an earlier interaction with the device would invalidate the fresh-window comparison.

| Delay between end of drive and gate | History receiver, blank difference in percentage points | Fresh receiver |
|---|---:|---:|
| 0 | 12.79 | 0 |
| 0.25 | 6.59 | 0 |
| 1 | 1.85 | 0 |
| 2 | 0.62 | 0 |

[Control table](memory-pulse.csv). Only zero gap is primary. These are predictions with no acquired counts.

## Instrument and failure conditions

Randomize separate vacuum and earlier-pulse launches. The measurement bit is blank versus all other recorded events during the gate. Retain timestamps from before the pulse as diagnostics, separately from the gated bit. Blind the receiver to the source settings. Verify independent recovery between launches and a common, uncorrelated input reference. A history receiver is allowed to interact with the early pulse on the same launch. A fresh receiver must have its field coupling physically disabled until zero or demonstrate equivalent isolation. Merely clearing the display is insufficient.

Use [1,426 trials per group](memory-test.csv). Compare vacuum blank fraction minus earlier-pulse blank fraction to .06396072268822. Above rejects the fresh-window prediction. Below rejects the specified history device. At equality or if the extremes from unresolved bits straddle the threshold report inconclusive. The allowed adverse shift is .003 in the difference. The one-sided Hoeffding bound per direction is $\exp[-1426(.06396072268822-.003)^2]<.005$. This compares two fixed alternatives conditional on calibration. If the device behaves differently from both, this rule cannot identify its mechanism.

Independent calibration must bound onset and edge timing, reference leakage, pulse imbalance, out-of-band response, source tails, background drift and recovery. A residual net field integral gives a low-frequency problem for the action norm. Use balanced pulses. Check actual finite rise times and certify the action-norm error including all tails. For example, two errors each below .0005 in the input labels cost at most .001 total in a quantum probability contrast by trace distance. That leaves .002 for all other effects. If the sharp zero-gap control cannot meet these tolerances the test is unresolved. The delayed settings would require their own designs. A nonzero contrast is evidence of earlier information or uncontrolled field leakage under these conditions. It would not single out the half integral among memory mechanisms.

## Numerical controls on the signed estimate

[Memory table](memory-data.csv). For the arch and its odd companion the field loads restricted to $0<t<1$ are
$$
h_1=\sqrt{30t/\pi}(2-8t/3),\qquad
h_2=\sqrt{840t/\pi}(-1+4t-16t^2/5).
$$
[Moment refinement](memory-series.csv) uses $t=\sin^2 a$ and Gauss–Legendre quadrature for the positive expansion. Increase quadrature order and number of terms, including a test with fixed order 32. The reference uses 256 nodes and 512 terms. At $L=1024$, $Le_L$ for the arch is .208410 against limit .208333 and $L^3e_L$ for the odd template is .00273813 against .00273438. The largest eigenvalue accounts for the cross term in the joint squared error.

[Independent physical weights](memory-grid.csv). Form the sine coefficients of the physical loads in the interval angle coordinate. Sum their outer products with weights $2/(\pi n)$ to find the recovered Gram matrix and subtract it from the identity. This uses no moments from the reference solver. **Simple point samples failed** at the square-root cusp of the field loads. At $L=32$ even 262,144 divisions gave a negative odd squared error, about $-3.62\times10^{-7}$. The corrected calculation integrates each load over the angular cell by its polynomial half-power primitive before sampling the sine there. On the same grid the maximum absolute entry error for lengths 1, 2, 4, 8, 32 and 128 is below $3.3\times10^{-8}$. Both versions are retained. This verifies the $10^{-7}$ absolute target. The corrected subtraction still has poor **relative** accuracy for the smallest entries. Use the positive series for those, not apparent zeros from subtracting near-equals.

Run [memory.py](memory.py) and [memory_plot.py](memory_plot.py) in a disposable copy, or use the [verifier](verify.py). Deterministic, no seed. Five CSVs and [one figure](memory.png). The grids estimate integral errors. They are unrelated to the prospective trial count.
