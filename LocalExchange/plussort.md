# 92L · Ask which way the bright output went

[Index](README.md) · [Prior work and test design](plussort-protocol.md) · [Program](plussort.py) · [Data](plussort-data.csv) · [Boundary](plussort-edges.csv) · [Design](plussort-design.csv) · [Controls](plussort-controls.csv) · [Power](plussort-power.csv) · [Replay](README.md#replay)

**Let the pulse interfere with itself. Block the minus port.** After that, pick a fresh random destination for everything that came out of the plus port. An unknown receiver guesses left or right. On other randomly chosen launches send the entire original pulse, both ports included, to one attenuated monitor. This gives us a way to test the input without supplying a fresh photon or assuming any specific detector in the guessing apparatus.

At 97.294% correct guesses and 9.960% monitor clicks, the nominal simulated probabilities give these bounds on the chance of **one photon in the plus port and none anywhere else**. Turn the transmitted wave by a secret common phase before routing.

| Uniform choice | Least compatible target probability, approximately |
|---|---:|
| No random phase | .31939 |
| Two opposite phases | .55599 |
| Four quarter turns | .81969 |
| Continuous circle | .89021 |

Why does a common turn matter? Vacuum is identical for both destinations. If it is coherent with a nonempty pulse, the receiver can learn something about the route even when the probability of a nonempty pulse is small. Four turns force the first surviving such interference to involve at least four transmitted photons. Those tend to set off the monitor. This is a different task from [guessing a reversal on the original beam](wholeturn.md).

![Minimum click cost can decrease and then increase as the accepted single weight rises.](plussort.png)

## The exact cost of a route

Start with an arbitrary optical state and any receiver memory. A lossless sorter separates the specified accepted subspace from its orthogonal complement. For example, match all internal labels across the two paths and pass the plus combination for each. Let $F$ be the incoming weight with one accepted photon and no other photons. If $F_-$ is the corresponding minus weight, the unnormalized real path contrast in the single sector is $F-F_-\ge 2F-1$. These are properties of the optical marginal. A lower bound of .81969 up to rounding implies a real contrast of about .63938 or greater, with the single-sector probability included.

On decision trials discard the rejected output, choose an independent private rotation on the accepted field and route it isometrically into one of two orthogonal collections of modes. The two routes agree on vacuum and act trivially on the memory. The unused input is vacuum. No settings leak. On monitor trials let the hit effect dominate the diagonal operator with values $c_n=1-(1-\eta)^n$ on total incoming number $n$, with $0<\eta<1$. Write $C$ for an upper limit on hits, $D=\max(0,2P-1)$ for the contrast required by a lower limit $P$ on route accuracy, and $b=c_2$.

**Geometry.** In any normalized branch with probability $m$ of nonempty transmission, purify the input and give the purification to the reader for an upper bound. The two routed vectors have inner product exactly $1-m$, because only the vacuum parts overlap. The [usual binary optical calculation](plussort-protocol.md) gives
$$
 D\le\sqrt{1-(1-m)^2}, \qquad m\ge g(D)=1-\sqrt{1-D^2}.
$$
The vectors could include arbitrarily complicated memory and rejected light. With no rotation the least possible click cost at target weight $F$ is
$$
 C_{\min}(F,D)=\eta F+b\,[g(D)-F]_+ .
$$
Every nonempty transmission outside the target costs at least $b$, including one transmitted photon accompanied by a rejected photon. A superposition of vacuum, one and two accepted photons with occupied weight $\max(F,g(D))$ attains it with optimal measurement and minimum monitor efficiency. The reader may dilute an overly accurate answer.

**With $K\ge2$ equally spaced rotations**, averaging leaves orthogonal blocks of transmitted number modulo $K$. In the block containing vacuum every nonempty contribution costs at least $c_K$ per unit weight. The whole target $F$ is outside that block. Give it perfect accuracy, charge $\eta F$, and give all other weight outside the vacuum block perfect accuracy at cost at least $b$ per unit. This is valid even if higher numbers in the same block interfere with singles. For the remaining normalized problem take the lower convex boundary $L$ of
$$
 (d,c_Kg(d)),\quad 0\le d\le1,\qquad\text{and the point }(1,b).
$$
Then
$$
 \boxed{C_{\min}(F,D)=\eta F+(1-F)L\left(\frac{(D-F)_+}{1-F}\right)}
$$
with value $\eta$ at $F=1$. A superposition of vacuum and $K$ accepted photons realizes the curve. The separate pure two-photon and one-photon branches attain the other costs. For $K=2$ the two-photon point is already on the curve. These constructions use no production outside the accepted modes. For continuous uniform rotation $L(d)=bd$, since every nonempty block is distinguishable from vacuum.

For evaluation, follow the curve until $j=(1-t^2)/(1+t^2)$ with $t=1-b/c_K$, then follow the straight line to $(1,b)$. The derivative verifies tangency. The factor of two difference from [92F](wholeturn.md) comes from orthogonal destinations in place of opposite signs.

**Check the minimum before taking a root.** At fixed $D$ this convex function of $F$ can rise again. For finite $K\ge2$ construct the same tangent using $\eta$ instead of $b$, giving contact $z\le j$. The minimum occurs at $F_*=[(D-z)/(1-z)]_+$ by mixing that point with the single. For no rotation $F_*=g(D)$ and for continuous averaging $F_*=D$. A null $F\le f$ has minimum cost at $\min(f,F_*)$. Verify compatibility at the minimum before finding the first allowed $F$ on the descending part. The initial implementation checked the cost at $D$ for compatibility. We replaced that overly restrictive shortcut before retaining the results. It also matters for reporting the cost of a composite null on the unrotated control.

## Instrument and independent checks

In the [registered design](plussort-protocol.md), input weights .005, .994, .001 at zero, one and two use a common wave with plus probability .97 per photon. Thus $F=.96418$. A conventional on/off reader of efficiency .98 with dark probability $q=10^{-5}$ per port guesses fairly on ties. For input generating function $G(r)=.005+.994r+.001r^2$ the simulation gives
$$
 D=(1-q)[1-G(1-.97\times.98)],\qquad C=1-(1-q)G(.9).
$$
No receiver efficiency enters the theorem. A brighter laser with ordinary Poisson counts obeys it. A hypothetical reader of noiseless classical amplitudes can identify arbitrarily weak nonzero fields. That reader lacks the assumed quantum measurement law.

If a calibrated dark-free counter is already available on the accepted output, its hit probability $A$ is at most $m$. The simpler bound $F\ge(b A-C)/(b-\eta)$ follows directly. This detector must be silent on the entire empty-input subspace including any memory. A separately trusted counter can be preferable to the secret rotation and routing hardware.

Run **python3 -B LocalExchange/plussort.py**, seed 92012, in the [pinned environment](README.md#replay). [300 mixed states](plussort-data.csv) directly trace out the rejected modes, rotate and route, keeping a memory qubit and including occupations through 151. [450 boundary cases](plussort-edges.csv) compare explicit optical states and scalar minimization to the envelope within $10^{-8}$. [The design table](plussort-design.csv) uses 0 for the continuous circle. [Controls](plussort-controls.csv) show false positives with a misaligned filter, an invisible additional photon or a wire revealing the route.

For the four-angle primary test use two million independent launches per arm, lower .9975 one-sided binomial accuracy minus .001 and upper .9975 one-sided hit rate plus .001. Score missing guesses as wrong and missing monitor records as hits. Reject $F\le.75$ only if $C$ lies below the minimum cost under that null. Risk .005 assumes independently qualified switch isolation, phase, mode coverage, gate timing, recovery and stationarity. A small nominal angle error alone gives no uniform accuracy guarantee at unbounded photon number. In [10,000 simulated repetitions per loss setting](plussort-power.csv) the mean intact lower limit was .79294. With .2% missing, 99.98% cleared .75, falling to .13% at .3% missing.

**Decision.** Routing after interference tests the pulse itself even with correlated memory. It needs a physical sorter and calibrated monitor. Photon number, its phase law and the conversion into recorded counts remain inputs. The cost of control may outweigh the advantage.
