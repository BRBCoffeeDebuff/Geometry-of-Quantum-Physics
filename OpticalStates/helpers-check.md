# 41P · What can be left unmeasured?

[Picture](helpers.md) · [Proof](helpers-proof.md) · [Frozen comparison](helpers-protocol.md)

Measure the target on the six selected orbitals as in [41O](detour-check.md), for instance by inverting the calibrated exchange and checking the entire single-promotion pattern in those orbitals. Auxiliary outputs are unrestricted. Keep every launch, including failure to register or the wrong local count. The effect used in the last proof is just a mathematical comparison and does not require tomography of the hidden orbitals.

## A demanding test

Charge integrated half-width on **all** coupled modes at the actual particle number, including auxiliary drives. Calibrate the spectrum with independent controls and spectroscopy or a validated upper bound on the generator. Cap the cost, including clock uncertainty, at $T=\arccos(2/3)$. Calibrate and bound initial non-free contamination, non-pairwise matrix elements and leakage independently of target verification. Use the trace distance, integrated operator norm and detector effect error allowances in [41O](detour-check.md), including any dropped triggers. No quantitative conclusion follows if the energy available to hidden modes is unbounded.

* The free-start pairwise ceiling is .99636127, with no claim of attainment. The specific exchange trajectory gives .98700410 there. The unrestricted rotation from a closest start gives one. Conventional quantum mechanics has the same bound. A network with the same matrix of classical complex amplitudes gives the same normalized intensities. Stochastic detection would need its own response law.
* The single comparison uses gap .0036387314, bias at most .0003638731 per promise and midpoint .9981806343. [Conservative design](helpers-test.csv) uses the bounded-variable Hoeffding inequality and 1,086,916 launches. [Bernoulli refinement](helpers-precision.csv) keeps the same midpoint and risks with **11,895 independent trials**. At 11,874 successes or more reject the specified pairwise model. Below that reject the certainty promise. Pick one design in advance. Neither decision proves the alternative. Calibration confidence is separate.
* To reproduce the refinement set $p_0$ to the ceiling plus bias, $p_1$ to one minus bias and $m$ to the midpoint. The binomial Chernoff exponent is $D(m\|p)=m\log(m/p)+(1-m)\log[(1-m)/(1-p)]$. Use the ceiling of $\log(100)/\min_i D(m\|p_i)$. Exact binomial tails at the boundary parameters are .001211 or less and below $1.5\,10^{-9}$ respectively. The table also evaluates the different fixed-start test of 41O, which needs only 1,870 launches by this rule. These are alternatives, with no simultaneous inference planned.
* Giving the initial apparatus the target already prepared violates the free-start condition and succeeds immediately. Conditioning a free preparation on one promotion gives [another apparent success](six.md) on just four ninths of launches. Neither is an allowed shortcut.

## Checks

[Code](helpers.py) changes the many-body basis by evaluating exterior minors on the nonzero target rows. Independently, it builds the number operator on the initially empty orbitals by signed hops in the laboratory basis and projects onto counts at least three by polynomial interpolation. Comparing the compressed matrices on the **entire** auxiliary space tests every possible final auxiliary superposition. The largest eigenvalue of the compressed difference tests the joint bound. Diagonalizing the initial one-body marginal gives a third calculation of the projected weight and parity.

* [185 frames](helpers-data.csv), seed 4119, include complex random frames, nearly isolated registers and sharp single swaps. The largest sector had 924 states and 20 independent target columns. [51 mixing probabilities](helpers-curve.csv) vary coupling to four extra modes. Maximum discrepancy below $1.1\,10^{-14}$ against $10^{-9}$. A first check of product normalization used a NumPy reduction on a generator and stopped with a type error. The corrected scalar product is included in the replay.
* [Widths](helpers-width.csv) diagonalize the exchange separately for every local number. [Time curves](helpers-time.csv) show the proven ceiling and particular controls. [Sampling](helpers-sampling.csv) uses seed 4120. Drawing at the bound tests the decision calculation only. It supplies no physical saturating control. The matrix comparisons involve no time discretization.

Run from the repository root with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/helpers.py
python3 -B OpticalStates/helpers_plot.py
~~~
