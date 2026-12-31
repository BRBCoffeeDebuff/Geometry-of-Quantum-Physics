# 61E · When a local table violates an optical inequality

[Index](README.md) · [Prior work and test design](open-protocol.md) · [Program](open.py) · [Data](open-data.csv) · [All cells](open-cells.csv) · [Local weights](open-weights.csv) · [Checks](open-tests.csv) · [Replay](README.md#replay)

Each observer chooses between two polarizers and an open path. A single counter reports either a click or silence. In the proposed experiment the predicted coincidence rates violate a familiar optical inequality. Yet a shared lottery over **15 pairs of local instruction cards** reproduces every probability in the same experiment, even the chances of getting no clicks. Neither observer needs the other observer's setting. The distinction is which cards the proposed optics permit.

For example, the card 110 says that the counter will fire through either polarizer and stay silent when both polarizations are admitted. In one exact fit Alice gets this card while Bob gets 100 on about 0.9634% of pumps. That response is forbidden for a classical wave entering a monotone receiver if the open setting always passes at least as much power. Ordinary locality alone allows it.

![Optical score versus transmission and after erasing the relation between the two pair sources](open.png)

## What the inequality tests

The [literature record](open-protocol.md) traces this **no-enhancement** comparison to Clauser and Horne and its multiphoton form to Arvind and Mukunda. For settings $1,2,O$ (open) let $J_{ij}$ be the two-click probability per pump with choices $i,j$. The upper inequality is

$$
S=J_{11}+J_{12}+J_{21}-J_{22}-J_{1O}-J_{O1}\le0 .
$$

Use [61D](ordering.md) with each local polarizer effect bounded above by its open effect. Conditional on the hidden draw both filtered bits are then at most the open bit. If either open bit is zero every term vanishes. Otherwise the deterministic score is $a_1(b_1+b_2-1)+a_2(b_1-b_2)-b_1$. Substituting 00, 01, 10 and 11 for Bob gives $-a_1,-a_2,a_2-1,a_1-1$. Each is nonpositive. Mixing preserves the bound.

## Same optics, conventional quantum calculation

Take [two matched squeezed pairs](paired.md) with mean $\mu=0.08$ per matched mode, one temporal mode in each laboratory, local efficiencies 0.80 and 0.75 and independent dark probability $d=0.0001$. Alice uses Stokes axes $x,z$. Bob uses $(3/5,0,\pm4/5)$ in the corresponding conjugate frame. Each polarizer transmits its selected component with intensity factor $w=0.98$. The open bucket accepts both modes at unit transmission, counting at most once. Apply the same efficiencies in either position. The independent gates are long enough for the wave packet, with recovery before the next pulse.

Write $E$ and $F$ for the local two-by-two optical matrices including efficiency. They equal efficiency times $wP$ or $I$ times efficiency, with $P$ the selected projector. Define $M=(I-E)(I-F)^T$. For a real analyzer frame and the chosen source phase the conjugation is immaterial. The usual no-click calculation gives

$$
A=\frac{1-d}{\det(I+\mu E)},\quad
B=\frac{1-d}{\det(I+\mu F)},\quad
D=\frac{(1-d)^2}{\det[(1+\mu)I-\mu M]} .
$$

Here $A,B$ are local silence probabilities and $D$ is joint silence. The [proof in 60P](paired.md) sums traces on each symmetric occupation sector. The same argument works when both polarizations are accepted because each photon in either mode has the stated loss probability. The four cells in order 00, 01, 10, 11 are $D,A-D,B-D,1-A-B+D$. All three local marginal predictions at either end are independent of the remote choice. The analyzer overlaps squared are $4/5,4/5,9/10,1/10$ in row-major order.

| A choice | B first | B second | B open |
|---|---:|---:|---:|
| First | 0.03589503 | 0.03589503 | 0.04605275 |
| Second | 0.04013991 | 0.00723740 | 0.04605275 |
| Open | 0.04588637 | 0.04588637 | 0.09041577 |

These are the coincidence probabilities. They give **$S=0.01275346$**, well above zero. Notice that opening either path increases the observed coincidence rate at any fixed distant polarizer. The premise the table fails to support is the stronger one about individual hidden responses. Empirical monotonicity of the averages alone is insufficient.

## Exact evidence for locality on the measured list

The [weights](open-weights.csv) and [cells](open-cells.csv) are rational numbers. Select the rows at mean 0.08. Draw the pair of three-bit strings with the listed weight, independently of the actual choices. Each side reports the bit at its own setting. In formulas, the probability of a specified cell $(a,b)$ is

$$
\sum_{u,v}\lambda_{uv}\,\mathbf{1}_{u_i=a}\mathbf{1}_{v_j=b}.
$$

The program verifies all 36 equalities by exact arithmetic, with $\lambda_{uv}\ge0$ and $\sum\lambda_{uv}=1$. A linear program only finds a candidate support. Elimination on the support and direct comparison against the analytic rates supply the certificate. The positive score itself rules out every ordered mixture. No reliance on a numerical infeasibility flag is needed.

The held-out means 0.02 and 0.37 give scores 0.003875 and 0.021950 respectively, each with its own 15-card local certificate. These witnesses apply only to the stipulated finite tables. Extending the measurement list, fitting a single source across brightnesses, adding independent restrictions on the noise in the instruction model or measuring more than one bit would be different questions. The cards here encode the whole observed record including dark events. No claim is made that a physical mechanism follows this prescription.

## Independent calculations and failure conditions

The [second computation](open.py) expands the two-mode transformation on each number state by multiplying ordinary polynomials with the corresponding Fock normalization. It contracts the matrices at A and B on the matched source. To erase the relative phase between pair paths, replace the contraction by one on diagonal entries alone. For $z=\mu/(1+\mu)$ the omitted tail after total $n$ is $z^{n+1}[1+(n+1)(1-z)]$. The direct and closed calculations agree within this tail plus $10^{-12}$ at cutoffs 3, 9 and 28, within $10^{-10}$ at the last. Phase erasure gives $S=-0.01209$ at 0.08. Strong attenuation also removes the conflict. [All 101 transmission values](open-data.csv) for each brightness are retained.

Use [the registered test](open-protocol.md) for a single fresh comparison. Draw the two choices uniformly and independently on every pump. Score a coincidence by its coefficient above, any other completed trial zero and a missing record minus one. This gives signed mean $S/9$ with complete records. If the upward bias under the null is at most $10^{-5}$ conditional on the past, use the terminal product

$$
\prod_{j=1}^{20\,000\,000}\frac{1+0.008X_j}{1+0.008(10^{-5})}\ge200
$$

to reject the ordered model. Each nonnegative factor has conditional expectation at most one, giving error at most 0.005 plus calibration failure. The nominal source gives positive and negative score probabilities 0.012437 and 0.011020. A binomial sum over nonzero trials and then positive trials, trimming tails of $10^{-13}$ each, gives nominal power above 99.99% for each mean. The [checks](open-tests.csv) include 40,000 independent simulated experiments per mean, seed 613017, with agreement within six nominal standard errors plus 0.0003. The design is deliberately conservative. Only 0.08 is designated for the primary test. The other scans are calculations.

**Main systematic risk.** The receiver must see the same timing, spatial modes and polarization-insensitive response with and without the filters. For example, matrix calibration with independent operator-norm errors bounded by 0.005 on each throughput effect leaves at least $1-0.98-2(0.005)=0.01$ in the open-minus-filtered comparison. This assumes a complete input space, common time coordinates and no hidden side channels. Verify with polarization and temporal probes, blocked runs, power interchanges, blind gating and recovery tests. Monitor every gate, misses, unconditional singles and timing by remote setting. A change in the latter requires investigation before attributing a result to this model. No calibration is claimed here.

**Assessment.** The positive optical score is established physics under the stated preparation. The exact local fit explains why its interpretation must retain the optical assumption. Fifteen arbitrary weights and the response cards are less economical than a single brightness with calibrated apparatus. They do not improve quantum predictions or explain the unit of action.
