# 42P · Independent checks on the pair model

[Picture](chords.md) · [Proof](chords-proof.md) · [Earlier work](chords-protocol.md) · [Code](chords.py) · [Plot](chords_plot.py)

## One tent, three calculations

Take $h(t)=(1-|t-2|)_+$. For an ordered pair $x<y$ let $r=|h(x)-h(y)|$. Excluding zero, the measure $dx\,dy/(x-y)^2$ projects onto $0<r<1$ with density
$$
 \rho(r)=\frac{2(1-r)}{r^2}
 +\left(\frac1r-\frac1{2-r}\right)
 +2\left(\frac1r+\frac1{2-r}\right)
 =\frac4{r^2(2-r)} .
$$
The first term counts the two equal-slope regions with length $1-r$ available. For opposite slopes, integrate $2/(2-2s-r)^2$ over lesser height $0<s<1-r$. For a point outside the tent, integrating both exterior rays gives the reciprocal distances from the other point to each edge, twice for the two slopes. Hence $\int r^2\rho(r)\,dr/\pi=4\log 2/\pi=A(h)$.

The [table](chords-data.csv) compares direct integration in the three regions, one-dimensional integration against $\rho$ and a 72-digit cosine series. The latter uses $\int_0^1 r^j/(2-r)\,dr$ recursively from $\log 2$ by doubling and subtracting $1/j$ for $j\ge1$. The primary parameter $a=1$ and held-out $a=1.7$ include heights up to 3.7. All absolute differences in log characteristic functions are below $10^{-6}$ at 64 nodes. Translation and dilation of the whole tent do not change the law by the exact symmetry. Additional centers, widths and signs enter the reflection check.

## Sampling and truncation

For $a=1$ retain contributions with $r\ge\epsilon$. This is a finite Poisson intensity. Generate its points by superposing independent processes with densities $2/r^2$, $1/r$ and $1/(2-r)$, each divided by $\pi$. Use inverse distribution functions for their sizes and independent signs. The variance lost at small $r$ is $4\log(2/(2-\epsilon))/\pi$. This truncation is on contribution size. A cutoff on pair separation would be a different model.

[Sampling](chords-sampling.csv) uses 100,000 fresh trials at each of .03, .01, .003, seed 4211. At the largest cutoff the cosine bias .00790 exceeds the intended .005 systematic budget. At the smallest it is .00077. All sample means lie within 1.45 estimated standard errors of their own cutoff predictions. The simulation does not substitute the Gaussian-limit answer for the omitted jumps.

## Reflection and an implementation error

The five signed tent tests in [the matrix check](chords-reflection.csv) vary height, center and width. Use the centered normalized exponentials of [the proof](chords-proof.md). For the stated reflection the smallest eigenvalue is about .0000220 versus −.0447 for the scalar reflection. Direct and factored log kernels agree to within $10^{-14}$ after refinement. Tiny negative eigenvalues of individual sine or cosine matrices at $10^{-17}$ are rounding on duplicate or opposite rows.

An initial run produced an asymmetric matrix and a spurious negative diagonal for a positive profile. The routine was reusing a shifted time grid as the base for the next test. The corrected code holds the base fixed and asserts symmetry of all three matrices and the expected signs of the two controls. The proof uses the full Laplace kernel independently.

## One proposed reading

In an engineered source compare the two classical blank laws at $a=1$ and the Gaussian limit. Use a calibrated weighted amplitude $Z$ in units of the common root mean square on the triangular gate. Evaluate $\cos(2Z)$ on **every** trigger. [The prediction](chords-test.csv) is .177304 against .135335. Choose the pair source above .1563197114 and the Gaussian below or at it. With independent launches and absolute bias at most .005 in the mean, 36,049 triggers suffice by the bounded-variable calculation of [42M](reflection-check.md). This gives at most .01 conditional directional error. Check filter shape, scale and additive noise independently as there. Include simulation truncation in the bias budget if generating a test source numerically. Count calibration uncertainty separately. Only the single specified comparison is used for rejection.

A null result rejects the specified alternative at the stated sensitivity if the generated law and error model hold. For the real-time local chiral current the linear quantum reading is Gaussian. Equation (1) in the proof instead prescribes an auxiliary stochastic law, with no reason yet to couple it directly to that meter. The two interpretations have no demonstrated disagreement on the same physical instrument.

## Replay

Use the [study versions](README.md#replay). In a disposable repository root run

~~~bash
export OPENBLAS_NUM_THREADS=1
python3 -B OpticalStates/chords.py
python3 -B OpticalStates/chords_plot.py
~~~

Four tables and a figure reproduced byte for byte.
