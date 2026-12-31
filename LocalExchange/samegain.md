# 66T · When both lamps drift together

[Index](README.md) · [Prior work and test design](samegain-protocol.md) · [Program](samegain.py) · [Data](samegain-data.csv) · [Moments](samegain-moments.csv) · [Scan](samegain-scan.csv) · [Trials](samegain-trials.csv) · [Replay](README.md#replay)

Perhaps the two lamps sometimes have a good day together and sometimes a bad one. Could that restore the exact proportions? **No, if the lamps have the same response law on each trial and make separate decisions given that law.** This includes much more than a varying efficiency. It allows an arbitrary shared change of the response to any number of photons.

The agreement required here is over a region of power pairs, varying both brightness and split. Two lamps with different responses on the same trial fall outside the proof, even when their long-run calibrations are identical.

![Signed difference across the splitter and bounds on common sensitivity from progressively more coefficients](samegain.png)

## Why shared drift is insufficient

Let $\lambda$ choose a binary effect independently of the intended local coherent means $x,y$. Its blank function is

$$
 B_\lambda(z)=e^{-z}\sum b_{\lambda n} z^n/n!=\sum c_{\lambda n} z^n,\qquad 0\le b_{\lambda n}\le1.
$$

These coefficients satisfy $|c_{\lambda n}|\le2^{n-1}/n!$ for $n>0$, since the positive and negative binomial sums have equal weight. Thus we can average and multiply these absolutely convergent series on every compact set. Write $M(x)=\mathbb E B_\lambda(x)$ and $K(x,y)=\mathbb E[B_\lambda(x)B_\lambda(y)]$.

Conditional independence makes $K$ the probability of two blanks. Sole A and sole B have probabilities $M(y)-K$ and $M(x)-K$. Matching their ratio to $x:y$ forces

$$
 (x-y)K(x,y)=xM(x)-yM(y).
$$

As analytic identities this extends from any open patch to all arguments, by fixing one variable at a time on an open rectangle. Divide off $x-y$ and expand powers. The coefficient at $x^iy^j$ yields

$$
 \mathbb E[c_{\lambda i}c_{\lambda j}]=\mathbb E c_{\lambda,i+j}.
$$

This is the positive divided-difference structure of [Löwner theory](samegain-protocol.md). Only the diagonal is needed here. Suppress $\lambda$. For every $n\ge1$,

$$
 |\mathbb E c_n|^{2^r}\le \mathbb E c_{2^rn}\le\frac{2^{2^rn-1}}{(2^rn)!},
$$

by repeated squaring and Jensen. Taking the $2^r$-th root makes the right hand side tend to zero. Hence every positive-order coefficient has zero mean and $\mathbb E c_n^2=\mathbb E c_{2n}=0$. Simultaneously all of them vanish almost surely. At order zero $\mathbb E c_0^2=\mathbb E c_0$ forces each common response to be identically blank or identically lit. Neither ever gives a sole mark. This also excludes a detector with zero response to one photon but a nonzero response starting at two.

Through orders 2, 4, 8 and 16 the necessary upper bounds on $|\mathbb E c_1|$ are 1, .75984, .48721 and .28163 (rounded up). For quiet vacuum this quantity is the mean one-photon efficiency. Testing coefficient identities would require separate number-state calibration or controlled derivative estimates. A finite grid of coherent inputs alone does not establish those identities.

## Four outcomes with a common efficiency

Draw efficiency .4 or 1 with equal probability before each launch, using the same value for both arms, then register independent Poisson counts conditional on that draw. At coherent means .3 and 1.2 the probabilities for neither, A alone, B alone and both are .38597, .07402, .42790 and .11211. The prescribed score of .8 for A alone, −.2 for B alone and zero otherwise has mean −.02637. Using .7 throughout gives −.02671. A common response that lights on exactly one photon on half the launches and exactly two on the rest reverses the sign. The shared all-lit or all-blank control has zero score with **no** sole marks. At balance symmetry gives zero in every case. Direct number sums through 31 agree within $10^{-10}$.

In a programmable comparison, switch matched attenuators together using an independently logged random bit. Calibrate the relative powers, attenuation and false lights before the run and retain all faults and multiple marks. The simulated two million launches give −.0265623. With adverse bias at most .001, the .004 absolute cutoff gives false rejection of zero contrast at most $2e^{-36}$ and miss risk for the primary mixture at most $\exp[-4\,000\,000(.02636-.005)^2]$. This setting tests that example. The proof gives no universal margin here.

The key assumption is the square $c_{\lambda n}^2$. If the two receivers have different response functions even after conditioning on the shared variable, the product need not be a square. Test that change directly.
