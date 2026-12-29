# 37J · One bounded measurement and an independent spectral computation

[First picture](forms.md) · [Proof](forms-proof.md) · [Protocol](forms-protocol.md) · [Numerical methods](forms.py) · [Plot](forms_plot.py)

## What to compare

Use one matched mode, independent launches, random optical phase and known mean occupation $\mu=1$. Calibrate this quantity before any effective loss. Choose the energy unit $E_*$ independently by calibrated wave energy above blank at unit occupation. Let $Y$ be each reported energy divided by $E_*$. Record $1/(1+Y)$, including one for an actual blank. Use separate scheduled gates. Bracket missing, negative or unusable reports by scores zero and one. Require the same conclusion under both assignments. A trusted upper clipping threshold can yield tighter intervals for saturated readings.

For arbitrary $s>0$ the [bounded score](forms-proof.md#a-bounded-difference) $s/(s+Y)$ has expectations

$$
S_0=\sum_{n\ge0}p_\mu(n)\frac{s}{n+s},\qquad
S_{\rm ext}=S_0+\frac{s}{d_s}\sum_{n\ge1}\frac{p_\mu(n)}{(n+s)^2}.
$$

At $s=1$, $S_0=(1-e^{-\mu})/\mu$ by integration of the generating function. The predictions in [the table](forms-data.csv) are

| $\mu$ | Usual sharp | Alternative sharp | Even rounding | Fixed classical energy |
|---:|---:|---:|---:|---:|
| .25 | .884797 | .910552 | .917281 | .800000 |
| 1 | .632121 | .690595 | .694470 | .500000 |
| 2 | .432332 | .489304 | .480630 | .333333 |

The classical column is a noiseless device reading the fixed energy of the incident wave. A classical description that adds conditional Poisson noise matches the usual coherent preparation results. Even rounding preserves the mean and has finite variance at these settings, but its effects on the oscillator are unsharp. The alternative sharp observable is itself a quantum operator. It has no proposed implementation as a physical energy generator. This comparison challenges an inference about the energy law.

## Predeclared decision

Only the two sharp candidates at $\mu=s=1$ form the primary pair. The [midpoint](forms-test.csv) is .6613579752846, with the higher side favoring the alternative. At absolute combined bias .005 and risk .01 in either specified direction, weighted scores in $[0,1]$ give a sufficient size of

$$
\left\lceil\frac{\log 100}{2[(S_{\rm ext}-S_0)/2-.005]^2}\right\rceil=3{,}920
$$

independent launches. Ties and intervals straddling the boundary are inconclusive. The result only tests these specified alternatives. No other comparison adds a rejection opportunity. The secondary $s=2$ at $\mu=1$ gives .735759 and .780016. Calibration trials cost extra.

Require independent bounds on flux, background, mode mismatch, spectral resolution, energy response, gate recovery, missing records and phase randomization. A deviation of $\epsilon$ in trace distance of the input changes the mean score by at most $\epsilon$. For a Poisson brightness error $\Delta$ the coupling by additional counts bounds the deviation by $1-e^{-|\Delta|}$. For relative scale error $|r|<1$ in $Y$ the score changes by at most $|r|/[4(1-|r|)]$ using $sY/(s+Y)^2\le1/4$. Add absolute reading errors in units of $s$ and any independent adverse flag budget. Withdraw the design guarantee if .005 cannot be supported. Fitting the energy scale to the bounded statistic would invalidate the comparison.

## Spectral calculation without using the resolvent answer

Work on the positive subspace spanned by $e_1,\ldots,e_K,w$, leaving the decoupled blank exact. The [finite computation](forms.py) uses the Gram matrix $G$ with leading identity, final column $1/n$ and bottom right $\pi^2/6$. The form matrix is $Q=\operatorname{diag}(1,\ldots,K,1)$. Retaining the entire extra vector matters. Truncating $w$ inside the same coordinates would produce a singular Gram matrix. These subspaces grow to a core of (2) by truncating its ordinary component only.

1. Solve $Qv_i=\lambda_i Gv_i$ with $G$-orthonormal columns $V$. The spectral weights on $e_n$ are $|(GV)_{ni}|^2$. Compare the bounded averages with the diagonal of $sG(Q+sG)^{-1}G$ by a separate linear solve and with elimination of the last coefficient. The largest differences at all retained sizes are below $10^{-9}$. The [spectrum](forms-spectrum.csv) lists the weights on $e_1$.
2. Write $t_K=\sum_{n>K}1/n^2$. Elimination gives $d_{s,K}=1+s\sum_{n\le K}1/[n(n+s)]+s t_K$, exceeding $d_s$ by $s^2\sum_{n>K}1/[n^2(n+s)]\le s^2/(2K^2)$. Thus the deterministic difference for the mixture is bounded by the omitted Poisson probability plus $s/(1+s)^2$ times that denominator error. [Refinement](forms-grid.csv) gives absolute error $2.22\times10^{-7}$ at $K=256$ for the primary comparison. Tiny tail probabilities can underflow to zero in the saved table. Independently the direct Poisson sum varies its exclusive cutoff from 3 through 48.
3. The first moment on $e_1$ is one. The second is $(Q G^{-1} Q)_{11}=1+1/t_K$. Hence the variance grows as $K$ while the bounded score converges to $5/8$. This divergence accompanies the domain failure in the [infinite calculation](forms-proof.md#counterexample-on-the-very-same-hilbert-space). The finite spectra are numerical approximations. The counterexample relies on the exact proof.

Run forms.py and forms_plot.py as in [Replay](README.md#replay). Deterministic SciPy solves in double precision, no random sampling or laboratory data. Final digits of eigenvectors and spectra can depend on the linear algebra library and thread count.
