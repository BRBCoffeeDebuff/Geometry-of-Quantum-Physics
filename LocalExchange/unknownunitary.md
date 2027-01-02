# 77E · How much can a dark output certify?

[Index](README.md) · [Prior work and test design](unknownunitary-protocol.md) · [Program](unknownunitary.py) · [Data](unknownunitary-data.csv) · [Checks](unknownunitary-checks.csv) · [Pulses](unknownunitary-sampling.csv) · [Trials](unknownunitary-trials.csv) · [Batches](unknownunitary-batches.csv) · [Replay](README.md#replay)

**Can a nearly dark output tell us how a device acts on many photons?** Send two known pulses through [two matched circuits](changeorder.md). One mixes the pulses before the devices, the other after. Compare their outputs by interference. An ordinary passive network of mirrors, phase plates and beam splitters leaves the difference outputs dark. We need no advance knowledge of which network it is.

Here is a conditional converse for a lossless quantum device. Suppose it acts by the same unitary on every use and preserves photon number, but can do something different for every possible number of photons. Very little difference light then forces it close to **one** ordinary passive transformation across photon numbers, with a specified weighting. This includes the phases linking different numbers of photons.

![Thermal infidelity of four examples lies below two upper bounds. The right graph converts the number of flagged launches to a fidelity lower bound.](unknownunitary.png)

In the proposed experiment, at most six flagged launches in 20,000 suffice for **92.38% thermal entanglement fidelity** under the calibrations below. This means that even when the input is correlated with a reference in a particular joint state, the true and fitted outputs have squared overlap at least .9238. This is neither a success fraction for individual photons nor a guarantee for every input. No physical device has been tested here.

## What changes on going from waves to quantum optics

Use $d$ modes per pulse and a number preserving unitary $W$ on their full bosonic Fock space. Four independent uses, no environment or memory. Prepare both circuits with amplitudes $x,y$ and the same coherent references. Before duplicating the known preparation the two labels are independent circular complex Gaussians with mean occupation $\nu>0$ per mode. Split brighter coherent pulses to make the matched pairs. The $50:50$ mixer acts on the path index as in [77D](changeorder.md). A second set of balanced combiners compares corresponding outputs. Let $\mu$ be the **mean number** in all difference outputs divided by $4d\nu$, the mean input number over both circuits. Include the vacuum and the entire count tail.

Let $a_i$ be the annihilation operators, $b_i=W^\dagger a_i W$ and $m_i(x)=\langle x|b_i|x\rangle$ for normalized coherent states. Averaging the inputs gives
$$
 \rho=(1+\nu)^{-d}\left(\frac{\nu}{1+\nu}\right)^{\hat N}.
$$
Write $\Gamma(V)$ for the passive optical unitary acting by $V$ on a single particle and its symmetric powers on higher sectors. The claim is that **there exists** a $d$-mode unitary matrix $V$ with
$$
 \boxed{1-|\operatorname{Tr}(\rho\,\Gamma(V)^\dagger W)|^2
       \le 8d\nu(1+\nu)\,\mu.}
$$
The trace is the overlap after applying the two devices to the system half of a purification of $\rho$, by expanding in any eigenbasis of $\rho$. The test does not identify $V$. For a bright or many-mode input, the bound can be vacuous. Compare [known-target gate witnesses and operator gaps](unknownunitary-protocol.md). We give the reduction to standard ingredients to make the assumptions visible.

### 1. Extract the part linear in the field

Number conservation makes $m$ phase covariant. It also gives $\|m(x)\|^2\le\|x\|^2$ by nonnegative variances. With real Gaussian coordinates standardized to variance one, write $w_k$ for the squared norm of the degree-$k$ Hermite part of $m$ divided by $d\nu$. Only odd degrees occur. Crucially, $\sum w_k$ can now be **less** than one.

Given $x,y$, the outputs from the two circuits are independent quantum systems. Their interference cross term therefore uses their mean fields. Their individual energies are the full input energies, including fluctuations. The [Gaussian correlation calculation](changeorder.md) gives
$$
 2\mu=1-\sum_{k\ {\rm odd}} 2^{(1-k)/2}w_k
 \ \ge\ (1-w_1)/2 .
$$
To check the factors, each comparison sends half the two incident intensities minus the real mean overlap to its difference port. Each of the two paths contributes the same average cross term $d\nu\sum_k 2^{(1-k)/2}w_k$. Substituting the intensities of mean fields for total intensities would lose a positive term.

In the operator inner product $\langle X,Y\rangle_\rho=\operatorname{Tr}\rho X^\dagger Y$, both $(a_j)$ and $(b_i)$ are orthogonal families of squared norm $\nu$ since $W$ leaves $\rho$ invariant. Their normalized overlaps equal the linear regression matrix,
$$
 M_{ij}=\langle a_j,b_i\rangle_\rho/\nu
       =\mathbb E[\bar x_j m_i(x)]/\nu.
$$
The second equality follows from the Gaussian coherent mixture and $\langle x|a_j^\dagger=\bar x_j\langle x|$. Its singular values $s_j\le1$ satisfy $\sum s_j^2=d w_1$. Choose the unitary polar factor $V$, extending across a kernel. Then
$$
 \sum_i\|b_i-(Va)_i\|_\rho^2
 =2\nu\sum_j(1-s_j)\le2d\nu(1-w_1)\le8d\nu\mu .
$$

### 2. Why matching annihilation operators matches the whole device

Set $T=\Gamma(V)^\dagger W$. The left side above is $C=\sum_i\|[a_i,T]\|_\rho^2$ by rotating the mode index through $V^\dagger$ and using unitarity. Define $f(x)=\langle x|T|x\rangle$. Split the error as
$$
 1-|\operatorname{Tr}\rho T|^2
 =\mathbb E(1-|f|^2)+\operatorname{Var}f .
$$
At fixed $x$, the operator $\sum_i(a_i-x_i)^\dagger(a_i-x_i)$ is the displaced number operator. It has ground state $|x\rangle$ and gap one. Its expectation in $T|x\rangle$ is at least $1-|f(x)|^2$ and equals $\sum_i\|[a_i,T]|x\rangle\|^2$. Thus the first term costs at most $C$.

For the second, $\partial_{\bar x_i} f=\langle x|[a_i,T]|x\rangle$ by differentiating the normalized coherent vectors. Number preservation implies $f(e^{it}x)=f(x)$. In the complex Gaussian basis the nonconstant components thus have equal positive holomorphic and antiholomorphic degrees. Differentiating the antiholomorphic index $q_i$ lowers it by one and multiplies its normalized coefficient by $\sqrt{q_i/\nu}$. Consequently
$$
 \operatorname{Var}f\le \nu\,\mathbb E\sum_i|\partial_{\bar x_i} f|^2\le \nu C .
$$
For an explicit check of the polynomial rule, expand $\exp(sx+t\bar x-\nu st)$ in formal variables in one coordinate. Gaussian integration against its conjugate at primed variables gives $\exp[\nu(s\bar s'+t\bar t')]$, proving orthogonality and the normalization. Differentiation multiplies the generating function by $t$. Products span all polynomials, dense in Gaussian square norm. The derivative identity for coefficients extends by Gaussian integration by parts since $f$ is bounded with square-integrable derivatives. Coherent vectors are in the number domain, preserved by $T$, and the needed thermal moments are finite. Combining the two inequalities proves the bound. At $\mu=0$ the full-rank thermal state forces $T$ to be scalar on every sector.

## What would defeat a broader conclusion?

A phase of minus one on **only** the ten-photon sector has thermal infidelity .00033115 to identity at $d=2,\nu=.5$. Yet a balanced superposition of vacuum and a ten-photon state goes to an orthogonal state, testable with a phase reference. Moving the sign to higher sectors makes the average error arbitrarily small. No passive unitary can agree exactly on both the one-photon sector and this extra sign with the same vacuum convention. A fixed-number observation alone cannot see a scalar phase within its sector.

If both circuits share an unmonitored ancilla or the copies interact, the cross term need not factor. With loss a device could simply remove all the light. Test conservation and isolation independently. Even different linear devices in the two orders can produce a false difference signal. The result is about a specified quantum unitary class. It assumes the bosonic states, their inner products and number operator from the start. It supplies no derivation of photons from continuous geometry.

## A threshold instrument instead of a power meter

Specialize to $d=2,\nu=.5$. Let $D$ be the true total difference photons, $J$ all output photons. Conditional on the preparation, $J$ is Poisson with mean $2(\|x\|^2+\|y\|^2)$ by coherent statistics and conservation. That mean has gamma shape four and scale one. Hence $\Pr(J=j)=\binom{j+3}{3}2^{-j-4}$. The independent input labels are shared between the circuits, so treating all four label vectors as freshly drawn would give the wrong tail.

Flag any difference click in a common gate, including coincidences, and flag any missing trial. Require independent calibration covering all occupied modes, loss, path overlap, synchronization, recovery time and pulse preparation. Conditional on any true difference photon, detection probability must be at least .8, with absolute event probability uncertainty .0001 and joint calibration risk .001. At a dark output require background probability at most .00001 per launch in addition to the .0001 allowance, including missed records. Let $p$ denote the observed flag probability. For a cap of 20 photons,
$$
 4\mu=\mathbb E D\le20\Pr(D>0)+\mathbb E(J-20)_+
 \le 20(p+.0001)/.8+.000316144.
$$
Here $D\le J$ on every outcome. No count is discarded. The bound includes multiphoton contamination from the specified source. Additional source errors need control of the tail as well as the click rate. The nominal tail bound presumes that source law or an independent upper bound of the same size.

In 20,000 iid launches, six flags give the one-sided .999 binomial upper limit .00090281. Using the [unrounded values](unknownunitary-trials.csv) gives $\mu\le.00634660$ and fidelity at least .92384. Use **at most six** as the single qualifying decision, selected from the theoretical binomial curve before any experimental data. The [protocol](unknownunitary-protocol.md) set a .90 target. Other counts tabulate the same monotone confidence procedure. Passing excludes fidelity below .90 to every passive transformation at risk at most .001 sampling plus .001 calibration. At matched passive optics and flag probability .00011, power is .99254. Failure is inconclusive. This certifies existence within a class. Identifying the intended gate requires further comparisons.

## Independent checks

Run **python3 LocalExchange/unknownunitary.py**, [environment](README.md#replay), seed 77005. [Number blocks](unknownunitary-checks.csv) go from cutoff 6 to 48, summing the commutators and traces without renormalizing the retained sectors. [Coherent pulses](unknownunitary-sampling.csv) increase from 4,096 to 262,144. Their fitted linear matrices agree with the independent number calculation within .0011 in each entry at the final setting. [Cases](unknownunitary-data.csv) include opposite input and output basis rotations surrounding a nonlinear phase $.17j(j+k-1)$ for occupations $j,k$. For [the Kerr example](changeorder-quantum.md), the first regression element is $[1+\nu(1-e^{-i\kappa})]^{-2}$ from the geometric occupation series. The simulated mean difference fraction .06187 agrees with the coherent prediction at **half** the previous brightness. Tiny signed errors near zero are floating point residuals. [Synthetic batches](unknownunitary-batches.csv) illustrate the exact binomial tails. No experimental counts.

The useful simplification is a common way to analyze one observable in classical and quantum descriptions. For a specified target, direct coherent comparisons can be easier. The new question is whether a similar argument can expose the assumed number law rather than using it to certify an already quantized device.
