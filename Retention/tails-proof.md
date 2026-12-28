# 31C · Finite observation with a measured amount of light beyond the window

[Explanation](tails.md) · [Prior work and design](tails-protocol.md) · [Code](tails.py)

## Result

Take the [31B interferometer](gate-proof.md) with delay d positive, a single input of arbitrary finite energy and constant phase. Use d as the time unit throughout, writing w for $W/d$. Express x and the outputs in amplitudes per square root of this time unit. No strict support, prior pulse shape or independence between parts of the pulse is assumed. Write $E(f,I)=\int_I |f(t)|^2\,dt$ and fix an integer $L\ge1$.

$$
\begin{aligned}
C &= E(x,[0,w)),\\
B &= E(x,[-L,0))+E(x,[w,w+L)),\\
Y &= \tfrac14 E(x-e^{i\phi}x(\cdot-1),[1-L,w+L)).
\end{aligned}
$$

The two strips contributing to B are called guards. The output gate covers exactly the comparisons between adjacent input times inside the extended interval. Light outside it cannot enter this score, assuming ideal delays. A response kernel with long tails changes this statement.

Set $N=\lceil w\rceil$. For $\gamma\ge0$ start at $t_0=0$ and apply

$$
t_{j+1}=\frac{\gamma+t_j}{1+4(\gamma+t_j)},\qquad 0\le j<L .
$$

Let $k_N(\gamma)$ be the smallest eigenvalue of the real symmetric matrix with quadratic form on N coordinates

$$
\frac14\sum_{j=1}^{N-1}|v_{j+1}-v_j|^2+t_L(|v_1|^2+|v_N|^2).
$$

Use both end terms even for N = 1. Then

$$
Y+\gamma B\ \ge\ k_N(\gamma) C,\qquad
\inf_{C>0,\ B\le\rho C}\frac YC
=\sup_{\gamma\ge0}\{k_N(\gamma)-\gamma\rho\}.
$$

The sharp infimum is **zero exactly when** $\rho\ge 2L/N$. In terms of energy within the enlarged window, the required outside proportion is $2L/(N+2L)$. With no guard energy at all, the floor is $\sin^2(\pi/(2N+2))$. The formula applies to ratios of ensemble means as well as single classical waves.

## Proof

Write $t=r+j$ with $0\le r<1$ and remove the phase as in 31B. For each r with n central samples, $1\le n\le N$, there are exactly L samples on each side within the enlarged interval. Four times Y integrates the sum of squared adjacent differences down these chains. C integrates the squared norm of the central n coordinates, and B the squared norm of the two exterior segments. Residues without central samples make only nonnegative contributions to the left.

Fix the central vector. For one exterior segment attached at u, the most distant j samples, already minimized, cost $t_j |z|^2$ when attached to z. Adding the next sample z requires minimizing

$$
|z-u|^2/4+(\gamma+t_j)|z|^2 .
$$

Completion of the square gives $z=u/[1+4(\gamma+t_j)]$ and the recursion above. This proves the reduced eigenvalue formula separately for each length n. Repeating one central coordinate in a minimizing vector for n keeps its numerator unchanged and cannot decrease its denominator. Thus $k_n\ge k_{n+1}$. Integration proves the inequality. A positive-measure set of residues has length N. On that set take the least eigenvector and its minimizing guards times an arbitrary normalized common shape, with the phase restored. Set all other residues to zero. This realizes equality.

If Y vanishes, every relevant chain is constant after phase correction. Its guard-to-center ratio is $2L/n$ for nonzero central energy. This proves necessity and sufficiency of $2L/N$, including equality. For $\gamma=0$ use that constant chain. For positive finite $\gamma$ the least eigenvector normalized on the center can be chosen strictly positive and continuous in $\gamma$. Indeed taking absolute values cannot increase any edge cost. A zero in a nonnegative eigenvector forces adjacent zeros by the eigenvalue equation, and the first coordinate fixes the rest by recurrence. Thus the ground eigenvalue is simple, with continuity by compactness and uniqueness of the positive choice. The one-coordinate case is direct.

In the equality construction the continuous guard ratio runs from $2L/N$ at zero to zero in the infinite-penalty limit, since the first guard amplitude relative to the adjacent central one is at most $1/(1+4\gamma)$ and later ones are no larger. For any intermediate $\rho$, choose $\gamma$ giving exactly this ratio. Subtract $\gamma B$ for equality and use $B\le\rho C$ for the general lower bound. At $\rho=0$ take the Dirichlet limit $t_L\to1/4$ and use zero guards. At larger ratios than the zero threshold take $\gamma=0$. This proves sharpness without assuming a duality theorem. The [supporting-line method](tails-protocol.md) is established graph uncertainty mathematics. The residue selection and the exterior cost specify this optical application.

The inequality is linear in the three energies. Averaging preserves it even when the pulse changes shape and energy together. A single saturating waveform suffices for sharpness of the mean version. For one photon in an arbitrary mixture of temporal modes the same linear forms give probabilities in the appropriate settings by passive propagation. This argument uses quantum measurement theory. It says nothing about whether a single photon literally divides its energy across those times.

## The three-slot test

For $N=3,L=1,\gamma=1/2$, the penalty is $1/6$. The symmetric vector $(a,b,a)$ gives the two lowest-sector equations $(5/12-k)a=b/4$ and $(1/2-k)b=a/2$. The positive ground state gives

$$
k=(11-\sqrt{73})/24=.102333177\ldots .
$$

For mean central energy at least .60 the score must average at least .0613999. With central fraction .20, zero guards, and amplitudes proportional to $(1,\sqrt 2,1)$, the prediction is .0292893. Unused launch energy can pass down a different documented route. The direct and delayed amplitudes are still recombined coherently. The classical field calculation uses exactly the same expressions.

Use a fresh, hidden, independent choice between recording Y with probability 2/3 or measuring B directly with probability 1/3. Multiply the reading by 1.5. The score is in [0,1.5] for a unit launch, with mean $E[Y]+.5 E[B]$. This is a comparison of randomized instruments on the same incident ensemble. Record every launch, setting, monitor trace and miss. Do not apply a per-pulse ratio to photon counts. Verify that the switch cannot change the wave, the empty port is genuinely empty, and the two meters, gate alignment, delay law, polarization, dark readings, clipping, resets and loss stay inside .003 adverse bias **in the score mean**. Inject known pulses near each edge, reverse the exit phase and check isolated arm powers. Unknowns count against the comparison. If these conditions cannot be validated, the bound has no specified laboratory coverage.

For 65,536 independent launches reject the stated lower hypothesis about C if the mean score is below .045. [One-sided Hoeffding tails](tails-test.csv) give size below .000029 and power above .99991 at the forecast. Alongside the [31B comparison](gate-test.csv) the union size is below .000279 before calibration risks. The pulse sweeps and controls are diagnostics only. Analog power is sufficient. The ideal one-photon rows use a binary energy indication in one setting on each trial. A counter experiment would need additional control of loss, number contamination, dark events and recovery. In either case direct observation of C would simplify the task if possible. Recording both exits gives their pointwise sum by 31B.

## Numerical checks and failures

[Replay](README.md#replay) uses tails.py and tails_plot.py. [288 combinations](tails-data.csv) cover the prespecified widths, guards and ratios. A direct constrained optimizer over all real central and exterior samples independently minimizes first differences at unit central norm. Taking moduli suffices since it can only decrease the cost. The initial SLSQP stopping tolerance $10^{-12}$ caused a line-search failure at n = 2, L = 1, $\rho=.073$, with constraint excess $1.06\times10^{-11}$. The retained run uses $10^{-10}$ for termination, without relaxing the predeclared feasibility or comparison requirements. Maximum objective discrepancy is below $4.8\times10^{-11}$. Direct propagation of the extremizers at 8 and 48 cells per delay agrees within $2.3\times10^{-15}$. [Full matrices](tails-dual.csv) test positive semidefiniteness and random complex fields including distant inputs for 252 choices, seed 3103002.

[Controls](tails-controls.csv) retain the unsuccessful first attempt at violating the bound by starting one delay late. Extending the last amplitude hid an edge but incurred too much guard cost. Reversing the three-slot sine shape and setting both guards to zero succeeds. Leaving out either end reading or populating the spare likewise makes the supposed inequality false. These control entries normalize to the central pulse where indicated by C. Amplitudes can all be rescaled together to unit total energy. [Direct simulations](tails-sample.csv) use seed 3103001 at 65,536 and 262,144 trials. Twelve score means satisfy the simultaneous 99% Hoeffding bands. No experimental data have been used.
