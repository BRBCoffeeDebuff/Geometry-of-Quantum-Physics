# 75B · Where the excitation goes during a turn

[Index](README.md) · [Prior work and test design](turnbattery-protocol.md) · [Program](turnbattery.py) · [Data](turnbattery-data.csv) · [Refinement](turnbattery-mesh.csv) · [Guard levels](turnbattery-edge.csv) · [Trials](turnbattery-trials.csv) · [Replay](README.md#replay)

Imagine that each arm change must raise or lower a weight by one rung. If a weight starts on an exact rung, the two starting alternatives in our entangled pair can be told apart by the total energy in the laboratory. They cannot cancel one another's motion. If each weight instead has a spread of coherent amplitudes, the alternatives overlap. Some motion cancels.

There are two different ways to ask how well this works. Interrupt the two simultaneous turns halfway and count unequal arms. Or compute how often an unobserved arm actually changed during a complete turn, given a particular law of motion. **Improving the first score can make the second worse.**

| Preparation with eight available initial rungs | Measured unequal halfway | Inferred change in Alice's arm | Final overlap probability with the initial pair |
|---|---:|---:|---:|
| Each on a known rung | 50% | 100% | 50% |
| Independent, flat amplitudes | 11.72% | 23.44% | 78.13% |
| Independent, sine amplitudes | 5.85% | 32.03% | 81.37% |
| Coherent superposition of equal rungs | 6.25% | 12.50% | 87.50% |

![Finite drives affect the joint midpoint test and hidden arm motion differently](turnbattery.png)

The last row spends an extra entangled state. No row derives a smallest excitation. We **put that spacing into the Hamiltonian**. Even the perfect switch of an arm can transfer energy in either direction, with zero mean change in this example.

## Exact comparison

Use [75A](followturn.md) with energy levels $0,\hbar\omega$ in each two-state system. Each battery has levels $n\hbar\omega$ for $0\le n\le L+1$. In the interaction picture the generator of a turn is $Y/2$ in every doublet $(|0,j\rangle,|1,j-1\rangle)$ for $1\le j\le L+1$, zero on the unmatched exterior states. The physical interaction Hamiltonian is this generator times $\hbar\dot\alpha$ or $\hbar\dot\beta$. Each lab's total excitation commutes with the entire drive. The uniformly coupled doublets are an engineered choice, unlike an oscillator matrix element proportional to $\sqrt j$. The pulse schedule still needs a clock and a switching resource. The calculation balances the bare energies only.

Initially take $\Phi=(|00\rangle+|11\rangle)/\sqrt2$ independent of a normalized joint battery state with amplitudes $c_{nm}$ supported on $1,\ldots,L$ in each direction. Extend them by zero. Work in a common phase convention. Preparation of coherence between different energies is a resource. Since $j,k$ are conserved local totals, each sector has **unnormalized** initial vector $(a,0,0,b)/\sqrt2$ for $a=c_{jk}$ and $b=c_{j-1,k-1}$. At matched angles $t$ write $u=\cos(t/2),v=\sin(t/2)$. The vector is

$$
\frac1{\sqrt2}(a u^2+b v^2,\ (a-b)uv,\ (a-b)uv,\ a v^2+b u^2).
$$

Define $C_h=\mathrm{Re}\sum_{jk}\bar c_{jk} c_{j-h,k-h}$. Summing the two middle populations gives

$$
P_{\rm unequal}(t)=\tfrac12(1-C_1)\sin^2t,\qquad
F_\Phi(\pi)=\tfrac12(1+C_2).
$$

For the second identity the two parts of the final pair leave battery states shifted **oppositely** by a rung. Their inner product compares positions two rungs apart. Unequal arms vanish at the end even when the reduced pair has lost coherence. The two schedules still give the very same complete final wave since operations in separate labs commute. The real two-gate meter gives a certain flag for either full turn. An initial arm zero necessarily ends in one and vice versa on each supported doublet when measured by these gates.

## A path identity under a phase restriction

Let $p_{jk}=|c_{jk}|^2$ and $p^-_{jk}=p_{j-1,k-1}$. Treat the joint arm and battery occupations as the configuration. Allow only changes along active Hamiltonian edges and impose the instantaneous joint quantum probabilities. Within each sector the two equal-arm endpoint masses swap. At least their absolute difference must change side. Thus for simultaneous turns

$$
P(\text{Alice has odd parity})\ \ge\ D=\tfrac12\sum_{jk}|p_{jk}-p^-_{jk}|.
$$

**Equality, including for the probability of any change and the expected number of Alice changes, holds for aligned nonnegative amplitudes with the minimal positive currents.** Indeed if $a>b\ge0$, $00$ and $11$ have nonnegative amplitudes and both middle entries are positive during the interior. The antisymmetric real generator $-i(Y_A+Y_B)/2$ sends positive flows from $00$ into each middle state and from each into $11$. At $b>a$ both flows reverse. At equality there is no current. Hence no trajectory crosses an Alice edge twice. Counting the mass moved proves equality. With Bob waiting, the middle of the experiment has only unequal arms while Bob is frozen. Alice has odd parity with certainty. The contrast is $1-D$.

A useful finite bound costs no dynamics. Split the square into diagonals of constant $j-k$. Along each diagonal half the total variation including both zero ends is at least its peak probability and hence at least the diagonal's mass divided by $L$. Summing gives $D\ge1/L$. A flat pure superposition along the main diagonal attains it. Independent flat supplies give $D=1-(1-1/L)^2$ by counting the overlapping cells. A single occupied rung per lab gives $D=1$, eliminating this particular remote contrast. The empty guard level matters. Starting both supplies at zero strands $|00\rangle$, and Alice's measured flag rate drops to one half.

For a direct failure of the alignment condition, alternate the signs of the flat amplitudes along one coordinate. With $L=8$ the measured mismatch becomes .8828125. The two-rung return still gives .78125. The occupation distance stays .234375 but Alice's mean crossing count rises to one. A flow can reverse. We leave the corresponding parity cell blank here.

## Instrument and reproducible checks

Use fresh launches with the two supplies prepared independently in a uniform superposition of eight rungs. Interrupt at $\alpha=\beta=\pi/2$, measure both arms in the energy basis and bring the logs together. Record one for unequal arms, zero otherwise including a miss, and keep the raw flags and times. Calibrate loss, preparation phase, doublet angle and basis confusion independently. A launch with both supplies dephased has the same energy histogram and gives .50 versus .1171875. A classical mixture of definite rungs with the same sector rotations also loses the cross term. Ordinary quantum mechanics gives both results directly. A classical array of complex amplitudes on this product graph reproduces the intensity evolution if an intensity readout is provided.

The registered test rejects the coherent configuration at absolute deviation above $.02+\sqrt{\log(2000)/(2\cdot4096)}=.05046$ approximately. The .02 includes all systematic shifts. The single two-sided sampling budget is .001, conditional on independent launches. In 20,000 simulated runs per case there were no rejections for the coherent, boundary-bias or 2% missed-launch cases and all rejected for dephased supplies even at .48. The test has no independent access to arm histories.

Run the linked script with the replay environment, seed 75002. It exponentiates sparse matrices in the full two-lab space, checks both conserved charges, compares step orders and propagates the pointer sectors. An independent four-component recursion integrates absolute currents with Simpson quadrature. For flat width eight, the error fell from $1.95\times10^{-6}$ or less at 16 intervals to below $1.2\times10^{-13}$ at 1,024. The script includes widths 1 to 64, an irregular width-13 holdout, a stationary control and a missing lower rung. The table's errors are numerical diagnostics, separate from the synthetic sampling exercise.

**Decision.** The shift lift replaces an ideal rotation by a costed exchange of assumed quanta. Timing, preparation and energy spacing remain inputs. The simpler prediction for the actual pair needs two overlaps and no hidden labels. Can a single measurable overlap at least bound hidden motion without assuming aligned phases?
