# 77L · One sign change tests entanglement

[Index](README.md) · [Prior work and test design](oddprofile-protocol.md) · [Program](oddprofile.py) · [Data](oddprofile-data.csv) · [Checks](oddprofile-checks.csv) · [Cutoffs](oddprofile-grid.csv) · [Mixtures](oddprofile-samples.csv) · [Trials](oddprofile-trials.csv) · [Replay](README.md#replay)

**One counter can test whether two optical paths are entangled, even if there may be many photons.** Keep the same six settings as in [77K](fringeandblank.md). Four ask whether both paths could register at once. The other two ask how much the flash rate changes when we reverse one wave at a mixer. We never need to count how many photons are in a flash.

The previous curve for ordinary waves survives a larger challenge. Each arm can have its own quantum source. The two sources can agree on a random preparation before every pulse. If they share no entanglement across the paths, **they cannot beat that curve**. This conclusion assumes quantum mechanics and a calibrated optical analyzer. A classical meter with an arbitrary response is outside those assumptions.

![The separable boundary sits above the formula for inputs with at most one photon per arm. A phase reversal misses a superposition of all-left and all-right pairs.](oddprofile.png)

### A dangerous shortcut

Prepare the same coherent wave in both arms. Choose the intensity so each alone has a 40% chance to flash. With no dark events the probability that neither contains a photon is .36. Both paths could register in .16 of the gates. At a balanced mixer one exit can be made dark. Reversing a sign brightens it to a .64 click probability.

If we silently assume at most one photon per arm, the apparent upper bound would be .48. That would falsely certify entanglement. Both the .48 and .64 calculations are [reproduced here](oddprofile-data.csv). The correct bound depends on what the instrument resolves.

## Claim and apparatus

Let $A,B$ be the two input paths. Each may contain several internal modes. Absorb all fixed path losses into the incoming states. This is possible for a common detection efficiency because identical loss commutes with a passive mixer. Independent path losses before the mixer can be unequal. Require that all six settings then use the same two input spaces, a matched balanced transformation component by component, and ideal vacuum versus nonvacuum detection. No leaking setting labels, nonlinear gains, or losses changing with the choice. Take dark events separately below.

Let $P_A$ be the local projector onto nonvacuum in path $A$, similarly $P_B$. Define
$$
C=r_{10}+r_{01}-r_{00}-r_{11}=\langle P_A\otimes P_B\rangle,
\qquad D=r_+-r_-.
$$
Here the $r$ are the unconditional click probabilities [defined in 77K](fringeandblank.md#six-settings-two-numbers). The expression for $C$ follows from inclusion-exclusion in the orthogonal collection setting. In each mixer setting only one output reaches the counter. Equivalently $D$ is the probability that the difference output is empty minus the probability that the sum output is empty, since their roles exchange on a sign reversal.

A separable state is a mixture of products $\rho\otimes\sigma$, including trace-norm limits of such mixtures. For any separable input
$$
\boxed{|D|\le 2\sqrt C-C.}
$$
There is no bound on the occupation or on its mean. The closed allowed region in $(C,D)$ is precisely the closure of the [coherent mixture region](fringeandblank.md). Thus **no test based on just these two means** can separate the two classes at finite precision. Crossing the boundary excludes both, for the stated apparatus.

## Geometry of the proof

For each local state make a picture of its overlap with every coherent wave $z$,
$$
Q_\rho(z)=\langle z|\rho|z\rangle,\qquad
O_\rho(z)=\frac{Q_\rho(z)-Q_\rho(-z)}{2}.
$$
Only the part of that picture that changes under a half-turn can contribute to this experiment. We compare the two pictures by an ordinary real inner product.

For $m$ modes use $d\mu=d^{2m}z/\pi^m$. The coherent resolution of identity follows by integrating the number-state expansion against the Gaussian. On the sum output insert this resolution while projecting the difference output on vacuum. Backwards through the mixer, $|w,0\rangle$ goes to $|w/\sqrt2,w/\sqrt2\rangle$. Thus for independent inputs the empty-difference probability is
$$
2^m\int Q_\rho(z)Q_\sigma(z)\,d\mu .
$$
The opposite output uses $Q_\sigma(-z)$. Subtraction and inversion symmetry yield
$$
D(\rho,\sigma)=2^{m+1}\int O_\rho(z)O_\sigma(z)\,d\mu.
$$
This is the bilinear version of the [earlier two-copy identity](../OpticalStates/ruler-proof.md#optional-cancellation-of-an-unknown-center). Both functions are square integrable since $0\le Q\le1$ and $\int Q\,d\mu=1$. Cauchy–Schwarz gives
$$
|D(\rho,\sigma)|^2\le D(\rho,\rho)D(\sigma,\sigma).
$$

The two self-comparisons are mathematical devices. The lab never has to copy an unknown state. Put $u=\operatorname{Tr}(\rho P_A)$ and $v=\operatorname{Tr}(\sigma P_B)$. In two independent copies of $\rho$, both are empty with probability $(1-u)^2$. Vacuum contributes equally to the two empty-output events. Their difference is at most the probability of at least one excitation, even for states coherent with vacuum. Hence
$$
0\le D(\rho,\rho)\le 1-(1-u)^2=u(2-u).
$$
The analogous estimate for $\sigma$ and $C=uv$ give
$$
|D|\le\sqrt{uv(2-u)(2-v)}
\le\sqrt{uv}\,(2-\sqrt{uv}),
$$
since $u+v\ge 2\sqrt{uv}$. The triangle inequality and concavity extend the result to mixtures. Bounded measurement operators give continuity in trace norm. For countably many mode pairs, truncate to finitely many paired modes, replacing the rest by vacuum locally. These channels preserve separability and converge in trace norm on normal Fock states by density of finite-mode finite-particle vectors and trace-norm contraction. No infinite-dimensional Lebesgue measure is required.

A common dark event simply mixes the probabilities with an always-click record at $(C,D)=(0,0)$. Setting-independent variation, even correlated with past history, is harmless under the conditional assumptions. A path-dependent gain that changes at the mixer can fail this test with ordinary light, as [the previous control](fringeandblank-data.csv) shows.

### Where the truncated proof breaks

In the single-mode subspace $|0\rangle,|1\rangle$ of **each** input, $D=2\operatorname{Re}\langle10|\tau|01\rangle$ for joint input $\tau$. In a separable state the partial transpose is positive, so $|D|\le2\sqrt{p_{00}C}$. Also $\sqrt{p_{00}}+\sqrt C\le1$ for a single product by Cauchy–Schwarz, but this last inequality need **not** persist under mixing. The plotted restricted bound follows instead by bounding each product by $2\sqrt C-2C$ and then using concavity. It is achieved by identical local superpositions $\sqrt{1-u}|0\rangle+\sqrt u|1\rangle$. Without the cutoff $D$ includes higher-sector coherences and the raw $C$ includes all simultaneous occupations. The [projected concurrence results](oddprofile-protocol.md) cannot be applied by simply relabeling the raw observations.

### What the sign flip misses

For the state $(|k,0\rangle+e^{i\theta}|0,k\rangle)/\sqrt2$ with $k\ge1$ and no loss, $C=0$ and
$$
D=2^{-k}(1-(-1)^k)\cos\theta .
$$
The amplitude for all $k$ quanta to emerge at a chosen exit has magnitude factor $2^{-k/2}$ from either alternative. Reversing that arm multiplies its amplitude by $(-1)^k$. Thus every even $k$ evades this test, although the state is entangled. A phase of $\pi/2$ also defeats the chosen real comparison. At $k=3,\theta=0$ the point violates the curved boundary but misses the one fixed tangent used for the statistical decision. Choosing a different tangent after examining the data would require a new analysis.

## Checks and decision

Run **python3 LocalExchange/oddprofile.py** in the [replay environment](README.md#replay), seed 77012. The [three calculations](oddprofile-checks.csv) use extreme-output binomial amplitudes, exponentiation of the full mixer generator in each total-number sector, and a Gauss–Hermite integral. At local cutoff 10, order 10 has error .00426 and order 24 agrees within $10^{-12}$. The [coherent input cutoff](oddprofile-grid.csv) varies independently up to 48 per arm. The [random cases](oddprofile-samples.csv) include identical and sign-flipped products as well as correlated mixtures. No computed grid establishes the bound.

Use exactly the [previous fixed decision](fringeandblank.md#a-fixed-test-with-no-fitted-fringe), 10,179 successes in 18,000 scheduled gates, .004 conditional bias allowance and less than .002 combined false-rejection risk. This strengthens the interpretation of **one** decision. With one balanced shared excitation, input transmissions $\eta_A,\eta_B$, coherence magnitude relative to perfect matching $V$, phase $\phi$ and dark probability $d$, the predicted $D=(1-d)\sqrt{\eta_A\eta_B}\,V\cos\phi$ and $C=0$. [Power checks](oddprofile-trials.csv) give about 99.1% rejection for .9 and .4 transmissions at perfect matching and .01 dark probability in an iid simulation design with no other errors. Changing .4 to .1 makes the test almost powerless. Missed signals stay in the sample.

The geometric reduction replaces a family of photon-number corrections by one inner product and the chance of a blank. This is an entanglement witness for a **trusted joint analyzer**. It does not establish Bell nonlocality or derive the Born rule, the detector law or a fundamental quantum of action. No observations have been made.
