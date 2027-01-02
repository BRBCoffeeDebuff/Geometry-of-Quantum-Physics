# 88H · The first replacement photon

[Index](README.md) · [Prior work and test design](zzstores-protocol.md) · [Program](zzstores.py) · [Data](zzstores-data.csv) · [Stage law](zzstores-trials.csv) · [Sample](zzstores-sample.csv) · [Replay](README.md#replay)

**A photon can disappear after we have already learned something from it.** Suppose a memory can keep an intermediate answer and send the same photon on for a longer comparison. If the photon is lost later, use the saved answer. An early loss still hurts. Having one more photon changes how often *both* records are short.

Consider 70/30, duration 4, a budget of 512 visits and .5% independent loss at each. One staged photon gives **11.24%** error. Erasing its earlier answers upon loss raises this to 35.48%. Starting with two photons and choosing the more advanced record gives **6.21%**. Those are calculated probabilities for the stated schedules. The second photon allows more visits. It does not double the information in every case.

![At fixed loss, capped supplies reach different error floors. With loss inverse in the budget, the two-photon scaled error flattens.](zzstores.png)

## The two resources

Keep [88G's complete erasure channel](zzrescue.md), the binary uniform prior and a fixed calibrated pulse. Each occupied call takes a living photon. A lost photon is gone. Assume ordinary intermediate feedback and a protected memory. In particular a known exchange can move the entire path state into a blank memory while restoring the surviving photon to a fixed reference mode. Reading the memory leaves the photon available for another stage. A swap of equal-dimensional states suffices in abstract quantum mechanics. This is a significant extra physical operation. It uses fresh memory, control and possibly work. No cloning is involved.

Put hard caps $n$ on occupied visits and $h$ on total photons, including replacements. Let $0<\epsilon\le1/2$ be the independent loss per use, and $m=\min(n,1/\epsilon)$. For the optimal average error with these resources,

$$
 R_{n,1}=\Theta_{p,T}\left(n^{-1}+\epsilon\log(1+m)\right),\qquad
 R_{n,h}=\Theta_{p,T}\left(\max\{n^{-1},\sqrt{\epsilon/n},\epsilon/\sqrt h\}\right)
 \quad (h\ge2).
$$

At zero loss the ideal inverse-pass result applies. The two formulas give different behavior at loss $1/n$. One photon costs a logarithm and two already recover inverse-pass error. At fixed loss and unlimited visits a fixed supply cannot make the error vanish.

## Why one photon pays a logarithm

Sample the lifetime in advance, independently of the setting. Let $G$ be the first erased use, geometric with success parameter $\epsilon$ on $1,2,\ldots$. Even telling the receiver this lifetime and providing ideal uses up to $\min(n,G)$ cannot cost more error than the actual experiment. It can simulate the erasure and earlier stopping. By [88F's ideal lower bound](zzpasses.md), conditional error averaged over launches is at least $c/\min(n,G)$, adjusting $c>0$ for finitely many small budgets by monotonicity. This implies a $c/n$ floor. Up to $\lfloor m\rfloor$ the probability of $G=j$ is at least $e^{-2}\epsilon$. Summing $\epsilon/j$ proves the second term.

Conversely use the [88G lengths](zzrescue.md) $b_j=2^{j+1}-3$ in **increasing** order, saving the result after every completed stage. Stop after the largest cumulative length $B_a=\sum_{j\le a}b_j\le n$ with $\epsilon b_a\le1$. On erasure use the last completed stage, or guess fairly if none. Conditioned on $G$, the last completed stage length, counting a guess as length 1, is comparable to $\min(n,1/\epsilon,G)$ by bounded ratios of successive lengths. Each stage has integrated error at most a constant over its length by 88G. Integrate over the geometric law to obtain the matching upper bound.

## Why two or more suffice for the other rate

**Limit from the supply.** At each setting the expected erasures equal $\epsilon$ times expected occupied visits, by summing conditional expectations before each call. Thus $\mathbb E_x M\le\min(n,h/\epsilon)$ for every $x$, where $M$ is the number of calls. The [orthogonal derivative proof](zzrescue.md) can be padded with idle operations after stopping. With a classical active flag, the squared norm charge at step $j$ is bounded by $(1-\epsilon)D^2/(4\epsilon)$ times the probability of an occupied visit there. Coherently retaining the classical history gives orthogonal record sectors. The zero cross term still holds. Here $D$ bounds the generator width near the tie. Consequently the same local distance and paired-error argument applies with $\min(n,h/\epsilon)$ in place of $n$ under the square root. This gives both loss terms. The ideal lower bound supplies the first term. This counts explicit living-carrier calls. A coherent superposition of an uncharged bypass and an occupied input with a different loss channel needs separate analysis.

**Construction.** For $n\ge2$ choose
$$
 K=\min\{\lfloor h/2\rfloor,\lfloor n/2\rfloor,\max(1,\lfloor n\epsilon\rfloor)\}.
$$
Make $K$ independent pairs. Give each photon the increasing schedule above with cap $\lfloor n/(2K)\rfloor$. For each pair choose the result of the longest completed stage on either photon, breaking equal lengths by a fixed choice, with a fair guess if neither completed anything. The pairs vote by majority. The largest stage $b$ is within fixed factors of $\min(n,1/\epsilon)$ and the occupied visits never exceed the cap.

The first photon alone completes the full schedule with probability bounded below since $\epsilon B_a$ is bounded and $\epsilon\le1/2$. All other decisions have nonnegative margins. Hence by [88G](zzrescue.md) the pair has correct-answer margin at least $c\min(bd,1)$ where $d=|x-p|$. Write $L$ for the selected length or 1 on a guess. For $1\le t<b$, the chance $L\le t$ is at most $C(t/b)^2$. Indeed each photon would have to die by the end of the first stage longer than $t$, reached in at most a constant times $t$ calls. Each loss probability is at most a constant times $\epsilon t$, and the lifetimes are independent.

Summing this tail on dyadic length intervals gives $\mathbb E(b/L)^{3/2}\le C'$. Conditional stage error is bounded by $\min(1,C/(Ld)^2)$, also valid for a guess. The selected length depends only on the erasures. Therefore pair error is bounded by a constant times $(bd)^{-3/2}$. For the majority integrate the Hoeffding bound on $d\le1/b$, obtaining $O(1/(b\sqrt K))$. Farther out integrate the smaller of $\exp(-c'K)$ and $C''(bd)^{-3/2}$ as in 88G, giving $O(\exp(-c'K/3)/b)$. Substituting $b,K$ proves the claimed rates. The case $n=1$ is covered by a fixed guess for the upper bound.

## What could be measured

Run **python3 -B LocalExchange/zzstores.py**. The probability that neither photon finishes a given stage equals $(1-(1-\epsilon)^{B_j})^2$. Consecutive differences give the selected-stage distribution. A separate simulation samples geometric lifetimes and recorded answers on 50,000 independent blocks per tested supply at cap 512, seed 8808. For two photons it gave error $.06364\pm.00110$ and $275.98\pm.54$ occupied visits, against .06214 and 276.22 from integration. The expected number lost is 1.3811, equal to .005 times the mean visits. Quadrature refinement changed the tabulated errors by under $4\times10^{-15}$. All records including the no-result case enter the calculation.

The schedule uses available photons conservatively. At cap 512 the supply-16 rule actually uses four photons and gives 7.82% error, worse than the two-photon schedule. This is a failure of that finite allocation, consistent with the rates. An optimal receiver can always ignore additional resources. At cap 8,192 and loss $1/8192$ one and two give .754% and .260% respectively. The single-terminal controls use just the final stage, with a fair guess on failure. Their numbers do not optimize all possible destructive receivers.

For a laboratory comparison fix the one-photon primary schedule, randomize whether earlier memory records can be used after loss, and include every missed event. The predicted difference is .24241 against the specified fair-guess control. For 1,000 independent blocks per arm reject equality in that direction above .05474 plus certified differential bias at one-sided .05. Monitor actual source photons, transfer of the path state, independent erasures, false flags, dark counts, resets and the apparatus that restores the carrier. An accidental replacement after memory readout changes the supply. The theoretical exchange into a blank memory cannot be certified by a correct final label alone.

**Limit.** Counting uses and incident photons has clarified where the information survives. Neither resource explains why a pulse contains one quantum. The next step is to remove the assumed nondestructive memory and ask what a single passive photon with only destructive outputs can do.
