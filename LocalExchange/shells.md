# 62A · Which starting states can share a finish?

[Index](README.md) · [Prior work and test design](shells-protocol.md) · [Program](shells.py) · [Data](shells-data.csv) · [Designs](shells-tests.csv) · [Split](shells-split.csv) · [Refinement](shells-steps.csv) · [Durations](shells-time.csv) · [Replay](README.md#replay)

A heated register can supply the equal chances needed in [the minimum crossing](two-minima.md). It cannot choose how many states the register has, how long the interaction runs or how much energy goes to the meter. **Even equal chances are insufficient when the starting states have different energies.**

Imagine four wave shapes of one energy. There are two possible starting states of the receiver and two physical places where a successful transfer can end. If the starting states have the same energy, each of the four start–finish pairs can handle a different shape. If their energies differ and every transition must balance energy exactly, each finish can serve just one start. At least two independent combinations of the four shapes go completely unseen. Heating all the way to equal probabilities cannot restore the missing transitions.

![Left, success for the least favored wave as a function of time. Right, maximum guaranteed success with two pairs of starting states](shells.png)

This example takes the energy of an incident mode as given. The mechanism deals with distinguishable shapes at the contact. It makes no assertion about spacetime paths.

## The count and its domain

Use a closed finite system, one local contact and arbitrary internal matrix elements at that contact. The incident space has dimension $N$ and a single bare energy $E$. An independent ready register has distinct energies $\epsilon_j$ of multiplicities $d_j$. Prepare a Gibbs state in the ready sector. The probability **per state** is $q_j=e^{-\beta\epsilon_j}/\sum_l d_l e^{-\beta\epsilon_l}>0$. The inverse temperature $\beta$ is in reciprocal energy units. The proofs allow any strictly positive weights constant inside each level. The meter starts empty at sharp zero. This is a resource in addition to heating the register.

The unitary commutes with total bare energy $H_0$. Acceptance is an orthogonal projection commuting with $H_0$ on the receiving side of the [61V cut](one-link.md). Count **all** accepted joint configurations at total energy $E+\epsilon_j$, including the residual. Let their number be $k_j$. States at other energies are unreachable and are omitted. An accepted meter measurement commutes with both acceptance and $H_0$. The input, register and vacant meter start on the incident side. No interacting environment is excluded.

**Coverage.** Write $D=\sum_j d_j k_j$. There exists a contact with a positive success floor over all normalized input superpositions if and only if $D\ge N$, allowing arbitrary couplings within each energy block. Otherwise there are at least $N-D$ mutually orthogonal dark inputs.

To see this let $C_{jl}$ be the $k_j$ by $N$ accepted amplitude block for ready coordinate $l=1,\ldots,d_j$. All amplitudes to other total energies vanish. Stack $\sqrt{q_j} C_{jl}$ vertically as $Z$. The success effect is $G=Z^\dagger Z$ by the usual probability rule. Its rank is at most $D$. Conversely assign each of $N$ independent input coordinates to a different available row of $Z$, with small nonzero amplitude and zeros elsewhere. For each physical output row the assigned input times ready coordinates are disjoint from other rows. Normalize these combinations and rotate them separately into their assigned outputs. Small enough amplitudes make every rotation feasible. All rotations preserve $H_0$. One constant Hermitian interaction generates them. This proves existence, with no bound on spatial connectivity inside the contact.

## What follows when the count just fits

Suppose $D=N$. Demand $G\succeq pI$ for $p>0$ and minimize [integrated crossing strength](one-link.md#what-crossing-the-boundary-costs) in radians. Omit terms with $k_j=0$. Then
$$
p\le p_*=\min_j q_j/d_j,\qquad
\mathcal A_{\min}(p)=\sum_j k_j\arcsin\sqrt{d_j p/q_j}\quad(0<p\le p_*).
$$

Indeed $Z$ is square, so $ZZ^\dagger\succeq pI$ too. Each diagonal block gives $q_j C_{jl}C_{jl}^\dagger\succeq pI_{k_j}$. Concatenate the $C_{jl}$ horizontally into $C_j$. Then $I_{k_j}\succeq C_j C_j^\dagger\succeq(d_j p/q_j)I_{k_j}$. The first inequality follows by contraction of a unitary block. The full accepted map is the direct sum of these horizontal blocks. Apply the [angle bound](one-link.md) to its singular values.

For attainment choose $Z=\sqrt p V$ with $V$ an arbitrary $N$ by $N$ unitary. Every physical row in block $j$ has norm $\sqrt{d_j p/q_j}$ and the rows are orthogonal. Use the rotations above through exactly the indicated angles. The free bare phases on each block have no effect on $G$. This is a design of the interaction and observation time. No equilibration argument selects that design.

**A simpler explanation for repeatable gains.** When $D=N$, any strictly positive floor suffices for the meter conclusion, even far from minimum angle. For a unit input $v$ the conditional mean equals the expectation of the lifted meter $\bigoplus_j (I_{d_j}\otimes M_j)$ in $Zv/\|Zv\|$, with $M_j$ the accepted meter in shell $j$. Since $Z$ is invertible this vector can be any unit vector. In particular every reachable eigenvalue is a possible conditional mean and a certain gain on success for a suitable input. The range of means is the entire spectral interval. A constant mean therefore fixes one amount. For a particular incident pulse one still needs the actual unitary to compute its distribution.

## What changes the answer

* **One doublet.** At $d_1=k_1=2$, $N=4$, the thermal weights are $1/2$ at every temperature. The strongest guaranteed probability is $1/4$. The minimum cost at $p=1/8$ is $\pi/2$. For two constant rotations of angular speed $\pi/4$ in the chosen time units the probability is $\sin^2(\pi t/4)/4$. Times 1, 2 and 4 give $1/8,1/4,0$. The first value is not a persistent record.
* **Two split states.** With distinct ready energies of multiplicity one, $D=2$ for two matched outputs however the two are allocated. In the [split control](shells-split.csv) a splitting of $10^{-6}$ barely perturbs the old contact's probabilities if the old interaction is kept. Its commutator with $H_0$ is then nonzero. Bare-energy conservation is stronger than conservation of the full Hamiltonian including the interaction.
* **Two doublets.** At $d=(2,2)$, $k=(1,1)$ and separation $\Delta$, the largest uniform floor is $1/[4(1+e^{\beta\Delta})]$. At $\beta\Delta=\log 2$ this is $1/12$, attained with angles $\pi/4,\pi/2$. Even though the register rank is four, the energy restriction leaves $D=4$.
* **Fourfold degeneracy.** Merge the two doublets at the same energy with the same two accepted directions. Now $D=8$. The thermal weights are exactly those of [61S](smallest.md). A fixed gain of $2\Delta$ and equal chances of $\Delta,3\Delta$ give identical means and success $1/8$ even at their constrained optimum. No temperature choice eliminates this example.
* **Amount and preparation.** Within a shell reassign a common accepted meter energy from $\mu$ to $\mu'$ and change the residual from $E+\epsilon_j-\mu$ to $E+\epsilon_j-\mu'$ where both are allowed. The count and rotations do not change. A completely Gibbs-prepared finite apparatus at finite positive temperature has full support. It cannot also be at a sharp zero of a nonconstant meter energy. Restricting to the empty sector needs preparation, conditioning or a different model. No price for that step, for reading the apparatus or for resetting it has been included.

## Checks and a narrow test

The [program](shells.py) evaluates the full exponential of $H_0$ plus the contact in units $\Delta=1,\hbar=1$, computes the input effect from the physical output and compares its spectrum with the formulas. [Exact designs](shells-tests.csv) cover five multiplicity patterns through seven modes. The 225 random full-size contacts and 225 one-extra-input controls use seed 620101. [Independent time integration](shells-steps.csv) with three tolerances reaches operator error below $3\times10^{-12}$. The [duration scan](shells-time.csv) includes the zero-coupling-duration limit. Blank mean widths indicate no meter test. Tolerance $10^{-9}$ for exact designs, $10^{-7}$ for ill-conditioned randomized conditional spectra. Classical linear waves reproduce the transfer intensities. Quantum theory supplies the count law used in the following illustration.

At unit time launch the third coordinate of the displayed sparse split construction, selected in independent alignment runs. It is dark in that device and succeeds with probability $1/8$ in the shared degenerate construction. Count every launch including missing signals. For 2,000 independent launches and absolute bias at most 0.01, use a rate above $1/16$ to exclude the specified dark device and below it to exclude the specified bright one. Leave equality open. The directional sampling risk is at most $e^{-4000(1/16-0.01)^2}<1.7\times10^{-5}$ given the bias bound. Calibrate mode overlap, herald and dark rates, duration and the coupling pattern separately. A single probe cannot establish worst-case coverage for an unknown receiver.

**Decision.** Thermal weights can supply a special mixture after one stipulates its energy multiplicities. In the tight case a count of allowed transitions does more explanatory work than optimizing a distance. Exact conservation is the fragile premise. A quantitative version must price the transitions it excludes.
