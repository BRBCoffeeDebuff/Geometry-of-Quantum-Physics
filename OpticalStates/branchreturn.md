# 45W · A record with an invisible extra answer

[Plan](../RESEARCH_PLAN.md) · [Screen](branchreturn-protocol.md) · [Proof and counterexamples](branchreturn-proof.md) · [Test](branchreturn-check.md)

Imagine three paths. Ask whether the particle took one of the first two. A display with two lamps gives the same answer whether the apparatus kept the first two paths coherent or secretly recorded which one was taken.

Now try to return the signal to its starting preparation. For path probabilities .4, .4, .2, if only the group was recorded the probability of getting back is $.8^2+.2^2=.68$. If the apparatus identified every path and hid the extra label the probability falls to $.4^2+.4^2+.2^2=.36$. All the displayed group probabilities agree.

![A hypothetical model violates the pure-branch limit despite repeatability. In a separate ordinary optical setup a hidden path mark lowers the chance of return by .32.](branchreturn.png)

## How this helps with geometry

Suppose a pure preparation is represented by a unit arrow. The dot product of two such arrows is the probability of recognizing one when testing for the other. The arrows in this picture already stand for preparations, so we do not square the dot product again. Give the two possible records orthogonal spaces.

If each filtered branch of a pure input stays pure, its arrow has length equal to its probability. The length remaining after removing both arrows is then fixed by Pythagoras. Comparing all three parts of two preparations gives precisely the [angle inequality used by the four-route test](matchcost-proof.md). We can check the needed lengths with return experiments.

The easy mistake is to infer preserved purity because reading the record twice always gives the same answer. The [left-hand example](branchreturn-proof.md) has perfectly repeatable records and reversible rotations. It gives a return probability of .764 in a case where the ideal bound is only .5995. It is a mathematical state model. The ordinary optical control on the right does not violate quantum mechanics.

This argument explains where the angle appears once we have a particular geometry of preparations and filters. It still requires a rule connecting light histories to preparation arrows and does not explain why only one outcome becomes permanent.
