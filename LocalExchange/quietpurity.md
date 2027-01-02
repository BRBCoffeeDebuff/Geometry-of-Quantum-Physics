# 83M · What survives a destructive measurement

[Index](README.md) · [Prior work and test design](quietpurity-protocol.md) · [Program](quietpurity.py) · [Data](quietpurity-data.csv) · [Finite cutoff](quietpurity-finite.csv) · [Random checks](quietpurity-random.csv) · [Matched](quietpurity-matched.csv) · [Parity](quietpurity-parity.csv) · [Trials](quietpurity-trials.csv) · [Replay](README.md#replay)

**A device can destroy the entanglement in a pair of beams and still leave evidence that it was there.** The evidence needs one measurement before the device as well as measurements after it.

In [83L](darkprobe.md), the intended device can simply measure one beam and prepare a new beam from its reading. Its output and the surviving reference are then a mixture of ordinary matched coherent beams. They cancel perfectly. A classical source with a common random amplitude can prepare the very same pair at the final splitter.

Here is what distinguishes their histories. Measure how mixed the signal is before the device and how mixed it is afterwards. Use the **purity** $P=\operatorname{Tr}(\rho^2)$, which is 1 for a pure state and lower for a statistical mixture. If the output is substantially less pure, yet matches the reference almost perfectly, a source using just shared randomness is ruled out under the isolation assumptions below. No model of the local device is needed.

![A sharp limit for separable inputs given a measured loss of purity, and the effect of equal attenuation on an example.](quietpurity.png)

For example, suppose the input purity is $1/3$ and the output purity $1/5$. With the splitter of 83L at the main setting, any separable source must light the monitored port on at least **2.394% of launches**. The ideal entangled source can give zero. With 80% matched transmission and an output test that resolves counts only up to seven, a conservative separation of **1.326%** survives. These are probabilities before statistical and calibration allowances.

## Assumptions and the simple bound

The source supplies $R,A$. A fixed deterministic channel receiving only $A$ produces a selected optical mode $B$. Its ancillas are independent of the source. The reference $R$ bypasses it. Both returning beams can include independently specified local attenuation, with $B$ denoting the actual mode used in both output tests. There must be no other correlated input to the device, including a classical message about the preparation. We require no gain curve, Gaussian model or photon ceiling. All probabilities include failures. Use independent identically prepared copies where two copies are measured.

Take $0<\alpha<1$, $s=1-\alpha$, and ask whether the mode $c=\sqrt{s}R-\sqrt{\alpha}B$ contains any photons. For 83L, $\alpha=x/(1+x)$. Write $\epsilon=\Pr(c\ne0)$ and $\delta=P_A-P_B$. Then **every separable input** obeys
$$
 \boxed{\epsilon\ge \frac{\alpha}{2}\max(0,\delta).} \tag{1}
$$
Here $A$ can even be a larger system if its full purity is accessible. An ignored label, mode or correlated memory at the input can invalidate the measured $P_A$.

### Why the bound holds

A separable source can be approximated in trace norm by finite mixtures of pure products. Use labels $i$ with weights $w_i$, reference state $\rho_i$, and pure signal $|a_i\rangle$. Put $\sigma_i=\Phi(|a_i\rangle\langle a_i|)$. Two facts suffice.

**1. Lower output purity must be paid for within the components.** A channel cannot make pure inputs more distinguishable. By monotonicity of squared fidelity and the [super-fidelity inequality](quietpurity-protocol.md),
$$
 |\langle a_i|a_j\rangle|^2
 \le F(\sigma_i,\sigma_j)
 \le \operatorname{Tr}(\sigma_i\sigma_j)
   +\sqrt{(1-P_{\sigma_i})(1-P_{\sigma_j})}.
$$
Apply the finite-dimensional result first to normalized truncations and use trace-norm continuity for general states. Averaging independently over $i,j$ and using Cauchy–Schwarz gives
$$
 \delta\le\left(\sum_i w_i\sqrt{1-P_{\sigma_i}}\right)^2
 \le\sum_i w_i(1-P_{\sigma_i}).
 \tag{2}
$$
For example, a device producing different *pure* outputs in response to each hidden label cannot reduce the purity of the mixture.

**2. A mixed component cannot cancel quite perfectly.** For fixed reference $\rho$, the vacuum effect on $B$ is
$$
 K_\rho=\int_{\mathbb C}\langle\sqrt\alpha z|\rho|\sqrt\alpha z\rangle\,
 |\sqrt s z\rangle\langle\sqrt s z|\,\frac{d^2z}{\pi}.
$$
To see this, resolve the identity on the unmonitored bright mode into coherent states, keep the monitored vacuum, and undo the splitter. The map $\rho\mapsto\alpha K_\rho$ is now explicit. Heterodyne $\rho$ and prepare a coherent state with amplitude multiplied by $\sqrt{s/\alpha}$. This is a fixed phase-insensitive Gaussian channel, regardless of the actual apparatus $\Phi$. By [Mari, Giovannetti and Holevo, Proposition 1](quietpurity-protocol.md), its output on a coherent state majorizes every output. On vacuum that output is thermal with eigenvalues $\alpha s^j$. Thus the ordered eigenvalues of $K_\rho$ have every leading partial sum at most that of $(1,s,s^2,\ldots)$.

For $p^i_j$ the decreasing eigenvalues of $\sigma_i$, maximizing the trace by aligning eigenvectors and summing by parts gives
$$
 1-\epsilon_i=\operatorname{Tr}K_{\rho_i}\sigma_i
 \le\sum_{j\ge0}s^j p^i_j \le 1-\alpha(1-p^i_0).
$$
Since $1-P_{\sigma_i}\le1-(p^i_0)^2\le2(1-p^i_0)$, averaging and using (2) proves (1). The measured quantities are trace-norm continuous, so the result holds on the closed separable set. This proof uses the earlier quantum source and channel formalism. No special spacetime geometry is assumed.

## Sharp answer at fixed purity difference

For $0\le\delta<1$ put $v=1-\delta$. Equation (2) and convexity of the squared norm give $\|\sum_i w_i p^i\|_2^2\le v$. The exact supremum of the dark probability over separable preparations and local devices at that difference is
$$
 D_{\max}(\delta)=\sup\left\{\sum_{j\ge0}s^j p_j:\ p\ge0,\quad \sum p_j=1,\quad\sum p_j^2\le v\right\}. \tag{3}
$$
The upper bound follows above. For sharpness take $R$ vacuum and any pure signal, and have the device replace it by a number-diagonal state of the optimizing purity. Vacuum in $R$ gives dark probability exactly $\sum_j s^j p_j$. This matches a prescribed **difference** only. Fixing the two purities separately or the reference state could strengthen the bound.

Here is the infinite-count version of the [bounded-purity optimization](quietpurity-protocol.md). For $v>(1-s)/(1+s)$ choose $t\ge0$ so the normalized positive parts $p_j\propto(s^j-t)_+$ have squared norm $v$. Existence follows by continuity from the geometric law at zero to one occupied level at $t=s$. The estimate $\sum s^j p_j\le t+\sqrt v\,\|(s^j-t)_+\|_2$ proves optimality and equality. For $v\le(1-s)/(1+s)$ the supremum is $\sqrt{v/(1-s^2)}$ by Cauchy–Schwarz. At the boundary take the normalized geometric vector. Below it, the parallel vector of norm $\sqrt v$ has mass less than one. Truncate at a large index and put the missing mass in a much wider disjoint tail. The missing square norm is positive and tends to zero. Choose the width so uniform spreading undershoots that square norm and interpolate continuously towards concentrating the surplus at a single site until equality. The discarded and added contributions to the objective tend to zero. There is no attaining distribution there. At $v=1$ use vacuum.

For small positive $\delta$ the optimal support has two levels and $\epsilon_{\min}=\alpha(1-\sqrt{1-2\delta})/2$ until a third level enters. This proves the slope in (1) cannot be increased universally. The simple bound has nearly the same value in the example.

## How to test it with bounded reports

For the comparison at $x=1/2$, the intended input $A$ is thermal with mean 1. The quantum-limited conjugator outputs a thermal mode of mean 2. The mixture with the reference cancels by [83L](darkprobe.md), including after equal 80% transmissions. The tested $B$ then has mean 1.6. Thermal purity at mean $\mu$ is $1/(1+2\mu)$ by summing a geometric series.

Use three randomly allocated groups. Trials within and across groups use fresh independent preparations. Treat all loss after $A$ in the tested output path consistently, including readout efficiency through an equivalent equal-loss model. The identical attenuation on $R$ and $B$ commutes with the final passive splitter. Include any further detector imperfections in the stated error budgets.

1. **Input only.** On a calibrated single mode, let $q$ be the probability of no report through efficiency $e$. The no-report effect is $E=(1-e)^{N_A}$. By Hilbert–Schmidt Cauchy–Schwarz, $P_A\ge q^2/\operatorname{Tr}E^2=e(2-e)q^2$. At $e=1/2$ the example gives $q=2/3$ and the bound is exact. An alternative supplied mean bound $\langle N_A\rangle\le1$ would alone give $P_A\ge.30$ by expanding the squared distance of its diagonal probabilities to $(.4,.3,.2,.1,0,\ldots)$ and using the affine lower bound $.4-.1n$ on this vector.
2. **Output copies.** Mix two independent $B$ modes on a balanced splitter. The parity of the difference mode implements the input swap because it fixes the sum mode and negates the difference. Its expectation is $\operatorname{Tr}(\rho_B^2)$. If $o$ counts reports of 1, 3, 5 or 7 only, $P_B\le1-2o$. Larger outputs can be grouped into overflow, with no assumption that they were even. Two independent identical thermal states are invariant under the splitter. At mean 1.6 this gives $o=0.3731173$. A direct [two-mode number computation](quietpurity-parity.csv) checks each probability independently.
3. **Joint return.** Send $R,B$ to the test splitter and count nonempty exits in $c$. The separable prediction from (1) is at least $(.75q^2+2o-1)/6$ when positive. This uses no assumption that the actual source has the nominal thermal marginals.

For one prospective rejection rule assume independent bounds of .0008 on each absolute rate error. Count missing reports adversely. Require at least 19,650 quiet input results in 30,000 launches, at least 21,900 selected odd outcomes in 60,000 output pairs and at most ten lit exits in 6,000 joint trials. Use **all three conditions**. One-sided exact binomial limits at .003 risk each, with the bias allowance, give $q\ge.64661$, $o\ge.35880$ and $\epsilon\le.004512$. The separable floor then exceeds .00519. The union bound gives total false rejection probability at most .009. The [trial design](quietpurity-trials.csv) predicts power about .989 at adverse shifts. A smaller candidate with only 3,000 joint launches and four lit exits did not separate the intervals. Only the 6,000 case is the proposed primary test. This is a power calculation, not data collection.

The leading risks are mislabeled bright pulses, two-copy mode mismatch, biased pairing, setting leakage, and an input whose unmeasured modes carry the source label. The single-mode assumption needs independent validation. A detector that mistakes overflow for a small odd number could invalidate the result. Independent repeats must be justified before using either the swap identity or the sample-size calculation.

## Controls and limits

* With $z$ a circular Gaussian amplitude of mean square 2, prepare the separable coherent pair $|\sqrt x z\rangle_R|z\rangle_A$ and forward $A$ unchanged. This produces the same outgoing pair as in the intended experiment. Here $P_A=P_B$ before loss, so the purity test correctly permits it. Reducing the input amplitude to $\sqrt x z$ restores the intended input purity but breaks cancellation. Giving the device a secret label $z$ restores both by an unauthorized side channel. The [control table](quietpurity-matched.csv) keeps both cases. The channel assumption has a physical role.
* [864 random tests](quietpurity-random.csv) with dimensions 2, 4 and 7, seed 83013, use explicit splitter dynamics, six-component mixtures and random isometries followed by discard. The splitter is exponentiated at each fixed total **before** restricting the two inputs. The [independent optimization](quietpurity-finite.csv) agrees within $10^{-8}$ whenever the optimizing support fits. At $\delta=.92,s=2/3$ even 100 allowed levels miss the infinite supremum by .00350. At $x=2/3$ and 80% transmission the four selected odd counts are too few to certify the effect despite a positive full-parity bound. The [settings](quietpurity-data.csv) include this loss of sensitivity.
* Entanglement of the **source** under these premises does not establish the source was the unique two-mode squeezed state, certify a Bell test, prove that the device preserved entanglement or yield a new prediction beyond quantum physics. The earlier reference was trusted in 83L to infer the exact map. Removing that premise changes what can be inferred.

**Decision.** A dark port plus purity loss can certify something about the input even when the final pair consists of classical mixtures of waves. The short bound uses a projection and the ordinary overlap of states. The sharper formula uses an established Gaussian extremum. The next question is whether perfect cancellation and an independently fixed thermal reference demand the full original source, or only some quantum correlation.
