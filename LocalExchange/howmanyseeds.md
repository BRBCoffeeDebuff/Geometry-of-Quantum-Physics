# 87A · How many choices fit in one initial state?

[Index](README.md) · [Prior work and test design](howmanyseeds-protocol.md) · [Program](howmanyseeds.py) · [Data](howmanyseeds-data.csv) · [Inferred cells](howmanyseeds-cells.csv) · [Tests](howmanyseeds-trials.csv) · [Feedback](howmanyseeds-feedback.csv) · [Cycles](howmanyseeds-blocks.csv) · [Replay](README.md#replay)

**How much randomness can be hidden in the first pulse?** Imagine a wheel with three colors. At one setting only red goes left. At the other, red and amber go left. We can ask either question on each of two launches. Although we never see the color, four experiments can account for all nine color pairs **if changing the question leaves the wheel's future alone**. The last condition matters. An eight-position wheel whose motion depends on the question gives exactly the same four experiments.

![Left and right panels show positive lower bounds for all nine inferred cells with fresh draws and with eight states under feedback.](howmanyseeds.png)

## What is counted

Use the ideal binary winner rule of the handoff, with the first label A when a rank $U_t$ falls at or below the chosen squared gain $p_t$. Ties here go to A. At launch $t$ the rank exists before the choice. Prescribe any sequence of settings independently of the initial state. The complete classical seed $S$ includes every variable that could supply randomness. There is no later innovation. An external clock can specify the step. We grant the label rule and leave the deposits aside.

Independent single excitations through ideal independent splitters with projective port readings give independent Bernoulli labels of parameters $p_t$. Independent classical uniform ranks do too. A prescribed wave plus this threshold device obeys ordinary classical control logic. No raw intensity measurement implies such a label. This is a resource comparison for the proposed device.

## A sharp result when evolution ignores the settings

Allow $m-1$ cuts dividing the unit interval into $m$ bins of positive widths $c_i$. Put zero in the first bin. Assume each rank is a fixed function of the seed alone, independent of **all** past and current settings. For $n$ launches the product law for every setting program holds exactly if and only if the entire bin word has distribution $c^{\otimes n}$.

Indeed, the probability of all A readings at selected cuts gives the joint cumulative probability there. Get an upper endpoint by ignoring a label and define the lower boundary to have empty event. Taking consecutive differences in each coordinate recovers each word probability. Conversely summing those probabilities over each binary rectangle gives the desired law. For equal thirds the middle-middle probability uses four interior readings, giving $4/9-2/9-2/9+1/9=1/9$.

* A discrete seed needs at least $m^n$ states and Shannon entropy at least $nH_2(c)$ bits, since the bin word is its deterministic function. Here $H_2$ denotes entropy in base two. A register of $n$ independent bins rotated reversibly attains both bounds. A cyclic de Bruijn word with uniform start is another realization for equal widths.
* On the rotating register, bin $n+1$ always equals the first. Its extended word distribution is at total variation distance $1-\sum_i c_i^2$ from fresh, by taking the matching mass of each word. The de Bruijn extension has distance $1-1/m$ by its support. A fair binary cut on the register gives **100%** first-last agreement against **50%** for fresh.
* For equal widths, distance at most $\epsilon$ in **word law** requires at least $(1-\epsilon)m^n$ states by testing the support. A bound $\epsilon$ on each **binary program** instead gives at most $2^n\epsilon$ absolute error on any one cell by differencing. Inference can get expensive quickly.

## How feedback saves one state

Take $m=3,n=2$. Measure masses in ninths. The first low, middle and high bins L, M, H each have mass 3. The low cut isolates L. Both second cuts must give the target, hence the L atoms divide into three groups of mass 1. The high cut isolates H in the same way. Each end needs at least three atoms. At the low cut M and H together must split into groups of mass 2. No M atom can exceed 2, so M needs two atoms. This proves **eight** even with an arbitrary deterministic update using the first command before the second arrives.

Use three singles at either end and weights 1, 2 in M. For either command send one isolated single to each next bin. Place the double in M, then send the four remaining singles two apiece to L and H. This fills the same 3, 2, 3 positions by a permutation. The [search](howmanyseeds-feedback.csv) found permutations independently by checking the six joint masses per command. The seed entropy is $\log_2 9-2/9$ bits, minimal because each end atom is capped at 1 and each middle atom at 2. Concentrating mass to the cap minimizes entropy. An inverse recovers the old state given the setting. The weights on individual positions need not be preserved on cycling.

There is no single second bin shared across both first commands. Applying the fixed-evolution reconstruction to this apparatus gives nine positive numbers anyway. The effect concerns causal control, with no inference about a minimum size of nature's state space.

## Finite dimension and finite precision are different assumptions

For every real cut the same cumulative argument requires the vector of ranks to be uniform in the full $n$-cube. A seed on a second-countable smooth manifold of dimension $d<n$ with locally Lipschitz rank functions cannot do this. Cover by countably many bounded Lipschitz chart pieces. Each piece takes $O(\delta^{-d})$ boxes of side $\delta$ into sets of diameter $O(\delta)$. The image has zero $n$-volume for any seed measure. This is an exact obstruction. Digit interleaving can split one ideal uniform real into independent reals if regularity is dropped.

For a **fixed finite menu** even one uniform real $u$ contains infinitely many independent base-$m$ digits. The map $u\mapsto mu\bmod 1$ reads them in order with equal-bin cuts. On a unit square the update $(u,v)\mapsto(mu-b,(v+b)/m)$ for $b=\lfloor mu\rfloor$ is invertible and area preserving away from boundaries. Supply infinite precision and accept the cuts in that map. The [smooth two-mode obstruction](polememory.md) allows gain control and arbitrary later cuts. Its hypotheses differ.

## Reset and a falsifiable measurement

The reversible register consumes no obligatory erasure per turn. It eventually repeats. Producing fresh starts is a separate preparation. Even ideal independent binary records at known settings carry only $\sum_t h_2(p_t)$ bits with binary entropy $h_2$. For complete erasure of those records with initially independent thermal bath at temperature $\Theta$ and no side information, the [Reeb–Wolf bound](howmanyseeds-protocol.md) gives bath heat at least $k_B\Theta\ln 2$ times their entropy in bits. Correlations, retained registers and external controls must enter the accounting. The entropy of all the unasked questions cannot be charged as observed heat.

Prepare independent starts, randomly assign setting pairs, record both labels and count all missed or ambiguous outcomes against the bias budget. For the primary fixed-evolution device use 40,000 starts per pair. Take eight cumulative fields, each of the four AA rates plus four marginal rates using the low companion cut. The simultaneous 99% radius per field is $.001+\sqrt{\ln(16/.01)/(2\cdot40000)}=0.010604$ rounded up. Bound gain error, readout error and losses independently to .001 per field or recompute. Subtract the sum of radii for contributing uncertain fields from each cell. Reject at most eight fixed-evolution states only if every lower bound is positive. Under the ideal product law $1/9$ exceeds eight radii, sufficient for at least 99% power even allowing the bias. Independent preparations of a known fixed update are essential. Feedback is a deliberate control. The other examples are checks, with no additional discovery claims.

Seed 8701 gave smallest lower bounds .0636 for fresh draws, .0629 for the exact nine-position wheel, −.0106 for a damaged wheel and .0644 for the feedback control. The continuous digit example passed. Exact block enumeration through five launches includes the unequal widths .13, .24, .63 with longer-word distance .5286. This last comparison is at bin level. Run the linked program with the replay environment, using exact integer masses or $10^{-9}$ tolerance. The next question is how much the feedback saving grows as more settings become available.
