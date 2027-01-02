# 85C · One unannounced flip in a warm array

[Index](README.md) · [Prior work and test design](oneflip-protocol.md) · [Program](oneflip.py) · [Data](oneflip-data.csv) · [Checks](oneflip-checks.csv) · [Trials](oneflip-trials.csv) · [Replay](README.md#replay)

Imagine a thousand warm magnets. One turns over. You can inspect them all afterward but you never saw them before. A thermal fluctuation can look just like the mark you wanted. **Even when distant magnets tend to point together, the evidence for a flip can cancel between distant sites.** This cancellation is exact for the experiment below.

At one false alarm per hundred blanks, the best possible hit rate for 1,024 magnets in our stronger ring is **1.4302%**. Give the reader the address in both arms and it reaches **24.53%**. Give it a copy of the array before the pulse and the flip is certain.

![Best contrast with or without an address and best sensitivity compared with a general thermal bound](oneflip.png)

## What counts as a record

An array of $n$ finite classical sites starts freshly drawn from $P(x)=\exp[-H(x)]/Z$. Here $H$ is energy divided by $k_{\rm B}\Theta$ and every configuration has positive probability. Edges connect sites sharing any term in $H$, including many-site terms. Maximum degree is $D$. A blank leaves the state alone. A pulse chooses site $i$ with calibrated weight $w_i$, independently of the state, and applies a fixed permutation $F_i$ to that site. It leaves no other trace. The same subsequent instrument acts in both cases. It may use power, a bath independent of the preparation, a global comparison or the entire subsequent history. Its alarm probability given the resulting configuration is some $0\le f(y)\le1$. This includes quantum processing of the classical record. Earlier monitoring, a memory correlated with the preparation, a work meter and persistent changes of the Hamiltonian all change the experiment.

Let $a$ be sensitivity and $d$ the false alarm probability. Set $W=\max_{x,i}|H(F_ix)-H(x)|$, a bound on absolute work in thermal units, and $n_{\rm eff}=1/\sum_i w_i^2$. Then

$$
 |a-d|\le\sqrt{d(1-d)V},\qquad
 V=\frac{4(D+1)}{n_{\rm eff}}\sinh^2(W/2),\qquad a\le e^W d.
$$

The largest event difference is at most $\sqrt V/2$. For fixed $1\ge a>d>0$ this requires

$$
 W\ge 2\,{\rm asinh}\!\left(\frac{(a-d)\sqrt{n_{\rm eff}}}
 {2\sqrt{(D+1)d(1-d)}}\right).
$$

At bounded degree this grows logarithmically with the effective number of sites. It constrains a maximum energy difference. It cannot supply a universal average energy or action per shot.

## Short proof

Write $L_i(y)=P(F_i^{-1}y)/P(y)$, $b_i=L_i-1$. The likelihood ratio of the mixture to a blank is $L=\sum w_i L_i$. Sum the numerator over site $i$ holding all other sites fixed. Permutation leaves the sum unchanged, so $E_P[b_i\mid y_{-i}]=0$. Only energy terms touching $j$ enter $b_j$. If $i,j$ are distinct nonneighbors, $b_j$ is fixed under this conditioning and $E_P b_i b_j=0$. No decay of correlations or infinite-volume limit enters.

The mean-one ratio lies between $u=e^{-W}$ and $v=e^W$. Taking the expectation of $(L_i-u)(v-L_i)\ge0$ bounds its variance by $(1-u)(v-1)$. Apply Cauchy–Schwarz on the remaining closed neighborhoods and $2w_iw_j\le w_i^2+w_j^2$ to get $E_P(L-1)^2\le V$. Finally $a-d=E_P[(f-d)(L-1)]$ and $\mathrm{Var}_P f\le d(1-d)$. Maximizing the event difference selects $L>1$ and gives total variation $E_P|L-1|/2$. At fixed $d$ use the largest ratios first, randomizing at the last tie. This follows by exchanging equal blank mass between two levels in reverse order.

A preparation within total variation $\delta$ changes each event probability by at most $\delta$. Add $2\delta$ to the contrast bound and maximize over compatible equilibrium dark rates. Initializing all spins alike can make a single flip perfectly visible. For uncoupled fair spins $W=0$, even the address gives no contrast. An independent polarized product obeys the same proof with $D=0$.

## Two computations and a broken control

Use $H=-J\sum_{\langle i,j\rangle}s_i s_j$, $s_i=\pm1$. A flip costs at most $4J$ on the ring or $8J$ on the square lattice. Enumerate spin configurations, push their probabilities directly to all neighbors in configuration space, and compare to the likelihood calculation. As a second ring method mark every disagreeing bond. The wall count $k$ is even. If the walls form $r$ circular runs the multiplicity of bond strings is

$$
 \frac{n}{r}{k-1\choose r-1}{n-k-1\choose r-1}.
$$

Choose positive lengths of runs and gaps, a starting bond and divide by the number of marked starts. All and no walls have multiplicity one each when allowed. The common factor of two for the first spin cancels. Weight by $e^{-2Jk}$. The numbers of sites touching two, one and zero walls are $k-r,2r,n-k-r$. Their ratios are $e^{4J},1,e^{-4J}$ respectively. Average over positions for a hidden address, or retain those three classes for a known address.

[Checks](oneflip-checks.csv) compare the two methods through 16 spins to $10^{-9}$ and include direct pushes on periodic $3\times3$ and $4\times4$ squares at the infinite-lattice critical coupling. Small squares check the identities only. For [draws](oneflip-trials.csv) generate independent thermal bonds and reject odd parity before launching, then toggle two bonds at a uniformly sampled site. No launched trial was dropped. In 43,106 paired samples at $J=.8,n=1024$, the maximum-contrast event gave .48237 on blanks and .54329 after the pulse, with marginal standard errors .00241 and .00240. This uses a different threshold from the 1% comparison. All sampled marginals passed the registered six-error check. Direct comparison to a saved pre-state succeeded every time. That control violates the no-memory assumption.

## A falsifiable instrument comparison

Give an isolated decoder the final spins and one fixed alarm line. Randomize blank or pulse, conceal address and switch transients, reset independently and retain every response including silence. Estimate $J$ independently from bond counts, validate the preparation, bound flip work and check address weights before testing. A direct thermal model or a quantum model diagonal in these spins gives the same likelihoods. At $J=.8,n=1024,d=.01$ the general sensitivity cap is .03559. Use one preselected reader with 100,000 independent launches per arm. Hoeffding and a union bound give simultaneous upper dark and lower hit limits by adding and subtracting .00617 (rounding up), with error below .001. Reject only if the lower hit limit exceeds the worst bound over allowed dark rates and calibration ranges, including preparation error. Charge statistical calibration uncertainty separately. Other sizes are numerical controls. Leakage of the address is a leading false rejection. This tests the isolated transient input model. A counter with a powered, metastable ready state falls outside the premise.

Replay with Python 3.12 per the index, running **oneflip.py**, seed 8503. The common squared-amplitude rule never entered.
