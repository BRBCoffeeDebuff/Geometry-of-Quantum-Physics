# 68E · Four in a row, then start again

[Index](README.md) · [Prior work and test design](runpacking-protocol.md) · [Program](runpacking.py) · [Data](runpacking-data.csv) · [Counts](runpacking-count.csv) · [Checks](runpacking-check.csv) · [Trials](runpacking-trials.csv) · [Designs](runpacking-design.csv) · [Replay](README.md#replay)

**Find the first four identical payments, count them once, then start again after the fourth.** Award one point to a complete record and double the points for each such group. A block with any failed gate earns zero. No block is discarded. For example, BAAAABBBBA earns four points. This rule gives a conditional separation at **95%** reliable photon launches.

![Fixed groups compared with scanning for the first available group, and sample costs at 95%](runpacking.png)

The price is an independently guaranteed total reserve of at most .04 of one payment, extremely precise energy readings and almost 2.8 million launches. [68D's larger reserve](tiltedports.md) is no longer allowed. This calculation asks what can be deduced from a different apparatus.

## Why there is no double counting

Use fixed physical connections, fresh independent fair analyzer choices and a prearranged source as in 68D. Require potential fractions for the **entire block** to be independent of the whole setting string, including analyzer responses to previous settings. The squared overlap $c$ for A lies between .95999 and .96001. Every valid gate costs at least .9999995 in one receiver, with input at most 1.0000005. Count missing, multiple, ambiguous and unaudited gates as failures. No extra energy supply, exchange or reuse. All modes see the same optics.

For up to 128 gates [virtual accounting](shortwords.md) grants total balance
$$
 b=.0403 > [.04+256(.000001)]/.9999995.
$$
Use the ideal fractions of a unit and subtract a unit on a payment. Both virtual balances must remain nonnegative on a valid word, and sum to $b$.

**The lamp is determined before the choice on every served gate.** For one hidden program, if A can pay then its current fraction is at least $1-b$. If B can pay then A's fraction is at most $b$. The two possible A fractions differ by at most $\sqrt{1-c}\le\sqrt{.04001}<1-2b$. Therefore even two histories with different past settings cannot give two different lamps on that gate in valid blocks for the same program. Every valid setting word for that program has the same payment word. Some programs have no valid settings at all.

**Each group rules out the complementary four settings.** Over four identical payments a receiver needs at least $4-b$ in optical receipts. Two completely opposite four-bit choices together supply at most $4(1+\sqrt{.96001})<2(4-b)$ by the projector sum. Thus at most eight of the sixteen four-setting patterns can work, regardless of the settings outside the group. For $J$ disjoint groups in the fixed payment word the fraction of valid strings is at most $2^{-J}$. Equivalently, flipping all settings in any subset of these groups gives distinct images across valid strings and choices of subset. A collision would require complementary four-bit patterns in a common paid group. This proves
$$
 \mathbb E W\le1,\qquad W=\mathbf1_{\rm valid}2^J .
$$
Here $J$ denotes a count, unrelated to the phase operation. The score is computed from physical payments. Changing output names on selected gates invalidates the argument.

**Sharp example.** Aim the first pulse at A for basis zero, then aim three along the bisector of the A directions. Put .04 at A. With that first setting correct the required extra energy is $3(1-\sqrt{.96})/2<.04$. With the other setting, the first payment uses the entire reserve and the next one fails. For four more gates use the same instructions for B, which has accumulated exactly the required amount on a successful first group. Repeat in alternating groups. A record of $j$ complete groups succeeds with probability $2^{-j}$ and scores $2^j$. At exact overlap .96 a [source with earlier feedback](bankswap.md) can instead imitate all ideal photon sequences with the same .04, violating precommitment.

## Conventional calculation and exposure

Independent photons in $I/2$ give a fair label under either unitary. Assume an independent probability $p$ per launch of a clean payment with fair label, including preparation, absorption, recovery and the audit. Require no points on imperfect blocks for the power bound. Count binary strings with $j$ groups by recording the current unmatched run length 0, 1, 2 or 3. A change of letter starts at one. A fourth equal letter increments $j$ and resets the length to zero. From zero either letter starts at one. A second calculation splits the letters into maximal constant runs of lengths $r_i$ and adds $\sum_i\lfloor r_i/4\rfloor$. [The counts](runpacking-count.csv) agree for all lengths through 128. All binary words through length 14 also agree by direct parsing.

At $p=.95$, fixed groups of four give mean $p^n(9/8)^{\lfloor n/4\rfloor}<1$. The scanning rule first exceeds one at 22 launches. At 45 its mean is 1.139686 including failures. At .90 it never passes one on the [registered range](runpacking-data.csv). Only about one block in ten is completely clean at length 45, making the results quite sensitive to imperfect modeling.

**Primary rule.** On 61,929 blocks of 45 launches, reject if the final product of $1+(W-1)/512$ reaches 1,000. By conditional expectation and Markov the null risk is at most .001. The [design comparison](runpacking-design.csv) minimizes total launches over the registered numerical grid for the photon lower model. With $a_{nj}$ the exact word counts, the expected reciprocal per block is at most
$$
 (1-p^n)\frac{512}{511}+p^n\sum_j \frac{a_{nj}}{2^n}\frac{512}{511+2^j}.
$$
At .95 this is .99984009241. The miss bound is 1,000 times its 61,929th power, below .04999. The linear logarithm bound narrowly fails to certify that sample size. The program checks the next term $-\log(1-x)\ge x+x^2/2$ by exact rational arithmetic. A .97 design uses 10,224 launches but assumes an independently higher reliability. These are alternative designs.

[Exhaustive checks](runpacking-check.csv) cover every setting word for selected real and complex programs of lengths 4, 8 and 12. Renaming alternate outputs converts a perfectly alternating record into apparent runs and breaks the injection. [Simulations](runpacking-trials.csv), seed 68005 and 120,000 blocks each, give 1.151 ± .017 for the imperfect photon model. Perfect photons and feedback both give about 11.5. The saturating program at length twelve gives .986 ± .008. No such equipment was operated.

**Decision.** This replaces a complicated rule with a count but requires calibration to half a part per million on the payment and supply. At even .00001 error per bound over 45 gates the padded budget exceeds the four-gate separation margin. Physical access to that precision, reserve, timing, dark heat and source reliability is unproved. Next use the length of each run. A run of seven may constrain the settings much more than the first four alone.
