# Comparing two copies in a real instrument

[Guide](emptyrow.md) · [Argument](emptyrow-proof.md) · [Screen](emptyrow-protocol.md) · [Code](emptyrow.py) · [Plot](emptyrow_plot.py)

Use the [optical environment](README.md#replay) at repository root.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/emptyrow.py
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/emptyrow_plot.py
~~~

## Checks of the algebra

* [False table](emptyrow-root.csv). Brent solution of the scalar equality with absolute root tolerance $10^{-14}$, independent eigenvalues and a radial quadrature averaging orthogonal phases exactly. The area and squared norm equal one within $10^{-10}$. The [phase scan](emptyrow-data.csv) compares direct matrix evaluation with the analytic formula, including strengths .2, 1.7 and 4.2. The continuous positivity proof does not rely on this grid.
* [Network](emptyrow-network.csv). Propagate creation operators into all possible unoccupied slots. Once two excitations enter the same output slot they cannot finish in the selected pattern, so those terms can be discarded. Include input factorial normalizations. Compare orders 2, 3, 4, 5, 7, 8 and 10, and phase errors $0,.17,\pi/n$ in the second column. At error $\theta$ the subtraction in the determinant contains $\cos(n\theta)$. At $\pi/n$ its sign reverses. Use 40 random Hermitian tables for each setting, seed 4602. All discrepancies below $10^{-9}$. These tables need not describe states.
* [Full balanced splitter](emptyrow-controls.csv). Independently expand both creation polynomials including collisions, then apply the binomial response for either exactly one detected excitation or at least one on each arm. For the false table perfect counters give $-2/9$ and $-1/12$ respectively. At .45 efficiency only the first calculation remains negative. A negative number is a contradiction of the premises. It has no counting uncertainty. Removing the off-diagonal eliminates that contradiction but also loses the calibrated self return.
* [Finite orders](emptyrow-tail.csv). Evaluate the Poisson survival function directly to avoid cancellation. At unit strength the order 8 factor is .0048065. An unknown event-law error of $10^{-4}$ at that order alone already allows a vacuum coupling as large as .1443 even with zero measured blank. The analytic tail is only one part of the error budget.

## One feasible contrast with physical states

Use **two independent preparations** of the same phase-referenced superposition $(|0\rangle+|2\rangle)/\sqrt2$ versus the equal incoherent mixture of those occupations. This is a control of the two-copy mechanism. It does not claim that the false table can be manufactured or that an optical source automatically supplies such a superposition. Each arm needs its own source with an independent preparation flag and no shared random choice of occupation. Keep every paired gate and both preparation records. Use clocked preparation with no exclusion of failures. If reliability is insufficient for the stated bias bound, the proposed power calculation does not apply.

Use a balanced splitter and two number-resolving counters at common efficiency $\eta\in[.9,1]$. Record the complete pair including loss and count a success only for exactly one detection at each port within a prespecified gate. Separate launches beyond recovery and forbid a second choice of coincidence window. Compare the relative phase of the **two-excitation amplitudes** to zero within .06 radians by independent reference runs. Verify alignment and mode overlap separately. The stable shared phase must not select correlated occupation labels.

For superpositions with phase difference $\theta$, the success probability is
$$
 \frac{\eta^2}{4}\big[(1-\eta)^2+1-\cos\theta\big] .
$$
The mixture drops the cosine. The $|2,2\rangle$ component has probability $1/4$ and sends two to each port with probability $1/4$ within that component. Detecting exactly one on each then contributes $\eta^2(1-\eta)^2/4$. The remaining term is the two-excitation interference. A deliberately opposite relative phase gives .5 at ideal detection. Correlated identical number labels would also suppress the two-excitation signal and invalidate the independent mixture comparison.

Allow .01 absolute extra bias per rate, including dark counts, recovery, unequal efficiencies, false heralds, parasitic occupations, mismatch and splitter error. Require independent bounds on their sum. The mixture rate is then at least .1925 and the aligned superposition rate at most .01295. Reject the independent mixture for an observed success fraction below .102 in **300 independent pairs**. [Hoeffding risk and miss](emptyrow-test.csv) are below .00735 and .00859. At 280 they both exceed .01. No other variant is a decision on those data. This design tests a physical contrast already predicted by quantum optics. There is no experiment here on the hypothesized unphysical object.
