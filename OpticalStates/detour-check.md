# 41O · A finite precision check of the speed bound

[Reader introduction](detour.md) · [Proof](detour-proof.md) · [Plan and search](detour-protocol.md)

## A bound that survives small misses

Start with the specific closest determinant of Part 5. Let $\epsilon$ be the angle of the actual final ray from the target and $d_0=\arccos(2/3)$, $\beta=\arcsin(\sqrt2/3)$. Triangle inequalities for the ray angles to the initial and complementary determinants give $d(T)\ge(d_0-\epsilon)_+$ and $b(T)\ge\sin((\beta-\epsilon)_+)$. Thus

$$
 (d_0-\epsilon)_+^2+K_T\sin^2((\beta-\epsilon)_+)\le T^2 .
$$

At $T=U=.9553166\ldots$, $K_T=3.9483064\ldots$ and $\epsilon\ge.1516164\ldots$. Any pairwise run with this start and cost at most $U$ has target probability at most .97718806. This upper bound need not be achievable. By comparison the explicit single-promotion run achieves one. The unconstrained direct rotation from the closest start finishes by $T=.84107$ and can idle.

## What would a device test?

Prepare three fermions in a six-mode simulator. Characterize the equal partial rotations on independent inputs and verify the relative phases of all three. Evolve with the chosen control. Count a success on the **whole register** by applying the independently calibrated inverse of the known exchange rotation from Part 4 and checking for precisely the single-promotion determinant. Assign zero on leakage, missing readout and incorrect occupations. Record every trigger with initial setting, control profile, duration and final pattern. The verifier is after the timed protocol. Avoid certifying an interaction using only its own inverse. Validate the target projection with independent known states and coherent superpositions or a second measurement such as [41M](six-proof.md).

* Calibrate the energy span on the full 20-state sector and the clock independently of the observed success rate. Include the turn-on and turn-off intervals, drives and excursions. If uncertainty allows $T>U$, recompute the cap at the upper cost bound before collecting trials. Bound possible non-pairwise terms independently. A prepared-state trace distance $e_1$, integrated Hamiltonian error in operator norm divided by $\hbar$ of $e_2$ and measurement effect error $e_3$ can change success by at most $e_1+e_2+e_3$ by contractivity and Duhamel's formula. Include missing events and multiparticle contamination in the same budget. Hidden modes change the premises of this note.
* [Predeclared single test](detour-test.csv). Compare the **closest** start with pairwise controls to a promise of certainty at this budget. The gap is .022811944, maximum absolute systematic bias .002281194 per hypothesis, midpoint .988594028. At least 27,340 successes among 27,655 independent triggers rejects the pairwise cap for the specified preparation. Fewer rejects the certainty promise. Hoeffding bounds each one-sided risk by .01 conditional on those calibration guarantees. An intermediate truth remains possible. The single-swap and unrestricted runs are controls. No multiplicity claim is made for the other plots or variants.
* The null covers a specific preparation, generator and cost. Failure prompts a check of the control, input, verification and isolation. Conventional quantum mechanics predicts exactly the same restrictions. A classical network of 20 complex amplitudes with these same Hermitian links obeys the same speed bound and reproduces target intensities, though intensities alone supply no trial law. There are no experimental data.

## Numerical attempts to break it

* [Exploration](detour-search.csv) maximized $3(A^2-B^2)$ over three paired real orbital angles with and without two relative phases, using differential evolution, seed 4117. Both approached one. The graph proof then removed this paired ansatz and the need to optimize numerically.
* [Held-out controls](detour-controls.csv) use seed 4118, 225 complex six-orbital frames and four unequal control intervals per frame drawn from 27 dense Hamiltonians. The code constructs pair annihilations directly, independent of the orbital-minor formula. The largest graph discrepancy was below $5.6\,10^{-16}$ and the largest forbidden matrix element below $1.3\,10^{-16}$ after spectral normalization. The smallest speed slack was .00382. Fourth-order Runge–Kutta with 64 steps per interval agreed with matrix exponentials within $6.0\,10^{-10}$ in state norm.
* [Analytic trajectories](detour-data.csv) agree with matrix exponentials within $4.8\,10^{-16}$. [Time refinement](detour-grid.csv) on the exchange takes the state error from .00657 with one step to below $2.5\,10^{-11}$ at 128 steps. The deliberate shortcut has forbidden matrix element .63246 and still has spectral half-width one. It beats the pairwise bound. The algebra and refined state tolerances were $10^{-9}$ and $10^{-8}$. The clock and [initial rotation grids](detour-starts.csv) are deterministic comparisons. The latter clips any proven lower bound exceeding $\pi/2$ at $\pi/2$.
* A first argument only excluded an exact shortest arc from the nearest determinant. It left open the possibility of a different start doing nearly as well. Measuring the accumulated amplitude on its complementary determinant is what gives a uniform bound. No claim is made that every cost bound in the tables is tight.

Run at the repository root with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/detour.py
python3 -B OpticalStates/detour_plot.py
~~~
