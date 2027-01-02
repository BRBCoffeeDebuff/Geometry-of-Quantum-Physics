# 60V · One yes/no counter in each laboratory

[Index](README.md) · [Prior work and test design](two-counters-protocol.md) · [Program](two-counters.py) · [Data](two-counters-data.csv) · [Checks](two-counters-tests.csv) · [Replay](README.md#replay)

Use one ordinary yes/no counter in each laboratory. On different pulses change which output reaches it. With the three directions from [60U](octahedron.md), compare coincidences at corresponding outputs with coincidences at crossed outputs. Enough excess certifies a Bell component with exactly one input photon in each laboratory. No assumption of pair production, photon-number measurement or coincidence postselection is needed.

In the weak [60P source](paired.md), corresponding outputs click together on **4.612%** of pumps and crossed outputs on **0.342%**. With efficiencies 80% and 75% the calculation assuming the specified quantum counter model but no particular source certifies a Bell projection of at least **11.39%** of pump weight. The source model itself gives 12.70%. In a brighter example the certificate drops to zero even though the model gives 28.78%. A zero certificate is inconclusive.

![True Bell weight and two lower bounds as the input gets brighter](two-counters.png)

## The observable

For each of the axes $x,y,z$, use corresponding outputs in the **conjugate** basis at B. This swaps the two physical $y$ labels on B. Let $p^i_{uv}$ be the probability of two clicks on a pump with selected outputs $u,v\in\{+,-\}$. Other outputs are unused. Define

$$
A=\tfrac13\sum_i(p^i_{++}+p^i_{--}),\qquad B=\tfrac13\sum_i(p^i_{+-}+p^i_{-+}).
$$

These are sums of probabilities from different settings. The probability with a random corresponding choice is $A/2$, and with a random crossed choice it is $B/2$. In every group save both singles, coincidences and neither. For the equal squeezed benchmark with single silences $L,R$ from 60P, each setting has the four cells $(p_{00},L-p_{00},R-p_{00},1-L-R+p_{00})$. Corresponding choices have $p_{00}=g/d$ and crossed ones $p_{00}=LR$. In particular there is no dependence of the local marginal on the other direction.

Assume the same input ensemble on every setting, exactly two admitted optical modes per lab, calibrated complementary analyzers, independent scalar attenuation $a,b>0$ independent of the selected output, and independent setting-invariant dark events. Write $e=\min(a,b)$ and $c=5-2e$. Let $g$ be the joint dark survival probability. At the input plane before that attenuation,

$$
\boxed{A-cB\ \le\ g ab(2F_{11}^{\rm in}-p_{11}^{\rm in})\ \le\ ab F_{11}^{\rm in}.}
$$

Here $F_{11}^{\rm in}$ is the unconditional projection onto the matched Bell vector and $p_{11}^{\rm in}$ the one-each probability. A positive result also implies entanglement within that sector, since a separable two-qubit state has Bell overlap at most half. The coefficient is best possible **for this linear score**, uniformly over allowed backgrounds including none. It varies from three at perfect efficiency to a limiting five for very low efficiency. Without a lower efficiency calibration one can still take five and omit the gain from division by $ab$.

## Proof and the tempting wrong inference

For calculation only, imagine identical counters on both outputs in each lab. Each two-counter experiment is the marginal of this four-counter model. Let $C_i$ be the number of active outputs in a lab and $D_i$ their signed difference, with B conjugated. Write $P$ for activity in both labs. Then

$$
S=3(A-B)=\sum_i\langle D_i^A D_i^B\rangle,\qquad
U=A+B=\tfrac13\sum_i\langle C_i^A C_i^B\rangle\ge P .
$$

As [Moroder et al., note 56](https://arxiv.org/pdf/0909.4212#page=12) emphasize, $U$ generally overcounts $P$. Here the overcount is useful. Initially drop dark events. For surviving nonzero photon number $n$, $C_i=2I-|D_i|$. For two photons $\sum_i |D_i|=2I$ since $D_i=J_i$ at spin one. For $n\ge3$ the octahedron bound gives at most $1.5I$. Thus with at least two survivors in one lab and any in the other, the three-axis average of the product of click numbers is at least $4/3$. With exactly one each it is one.

Consider an emitted sector with at least two photons in A and at least one in B. Conditional on at least one survivor in A, the chance of two or more is at least $a/(2-a)$. Indeed the ratio of binomial probability at $j\ge2$ to that at one is $\binom nj(a/(1-a))^{j-1}/n$, increasing with $n$, with the perfect-efficiency case by continuity. The same proof works for B. Thus with $r=e/(2-e)$, **every nonvacuum input sector except one-each** obeys

$$
U\ge (1+r/3)P,\qquad S\le2P .
$$

The second inequality uses the symmetric extension argument in [60U](octahedron.md), essential when loss leaves just one on each side. Consequently

$$
A-cB=(1+c)S/6-(c-1)U/2\le0
$$

for $c=(5+r)/(1+r)=5-2e$. Vacuum on either side contributes zero. On the emitted one-each sector $A+B=ab p_{11}^{\rm in}$ and $3(A-B)=ab(4F_{11}^{\rm in}-p_{11}^{\rm in})$ with sector weights included. For $c\ge3$ this gives the boxed bound by $F_{11}^{\rm in}\le p_{11}^{\rm in}$. Summing works because the measurements conserve local total labels. Adding equal dark probabilities within each laboratory reduces a positive $S$ and increases $U$. If $S$ is negative the change in the linear score needs care. Each added coincidence term from a dark event in one or both arms contributes equally to $A$ and $B$, while both original contributions scale by $g$. This proves the signed first inequality with the factor $g$.

### Dark-event convention

Precisely, for dark probabilities $x,y$, take $g=(1-x)(1-y)$. The signed statement is $A-cB\le g ab(2F_{11}^{\rm in}-p_{11}^{\rm in})$. The reported nonnegative bound $[A-cB]_+\le ab F_{11}^{\rm in}$ and implication of entanglement hold unchanged. The formulas for $A,B$ already include background. No estimated dark contribution is subtracted.

**Sharpness and failed variant.** Put two photons on the less efficient side and one on the other. Use an eigenstate of the reversed spin score with eigenvalue two, obtained from minimum total spin by the local half turn in 60U. Even after one of the two photons is lost the expected score conditional on both labs staying active is two by exchange symmetry. Both sector inequalities are then equalities. With zero dark events a smaller penalty gives a false positive. For efficiencies 80% and 75%, using the ideal penalty three reports 0.10 before division, despite exactly zero emitted one-each component. Conversely a pure one-each Bell input attains the reported upper scale at zero background. Conditioning on coincidences or quietly fitting efficiencies to these data would spoil the test.

## Checks and an experiment

[Tests](two-counters-tests.csv) diagonalize the full optical score against the stronger signed target through seven photons on both sides. They include the incorrect coefficient, very low and unequal efficiencies, dark events and a dead detector. Separate binomial click sums over two independent geometric modes at cutoffs 3, 8, 16 and 32 reproduce the all-order predictions within $10^{-9}$ plus the stated tail $4z^{L+1}$. At $\mu=0.37$, $a=0.54,b=0.93$, the held-out raw bound is $-0.01985$. No selective removal of this case. The conventional source prediction is $F_{11}=2\mu/(1+\mu)^3$ from counting the one-pair sector. Classical mixtures of coherent product waves with these counters are separable and cannot give a positive certificate.

For a proposed experiment randomly interleave 100,000 corresponding and 100,000 crossed trials, with independent uniform axes and one of the two label choices within each. Record every scheduled pump in fixed gates separated beyond recovery. Use independent probes to establish efficiencies in $[0.79,0.81]$ and $[0.74,0.76]$, verify conjugate settings and matched mode response by port swaps, and bound bias from missed gates, angle errors, dark drift, timing and other residuals by 0.003 on the score. Reject the null of no entangled one-each sector when twice the corresponding coincidence frequency minus $2(3.52)$ times the crossed frequency exceeds 0.040. The predicted score is about 0.0682. The conditional false-positive bound is

$$
\exp\left[-2(100000)(0.040-0.003)^2/(4+4(3.52)^2)\right]<0.0061 .
$$

For a one-sided 99% lower confidence bound subtract $0.003+\sqrt{(4+4(3.52)^2)\log(100)/(200000)}$ and divide the positive part by $0.81\cdot0.76$. At the predicted frequencies this would give 0.04887, well below the 0.1139 population calculation with exact settings. The [program](two-counters.py) checks both numbers. Calibration has its own failure budget. A null result rules out only sufficiently large predicted scores with verified power. This is a proposed optical test within quantum theory.
