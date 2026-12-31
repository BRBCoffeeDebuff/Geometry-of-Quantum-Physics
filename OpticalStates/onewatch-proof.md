# A trusted monitor in one setting

[Reader guide](onewatch.md) · [Experiment](onewatch-check.md) · [Rational certificate](onewatch_exact.py)

Condition on an arbitrary classical preparation label, including a coherent input of normalized action $x\ge0$ and any receiver instructions. Settings are independent of this label. Use the [45T](pulsebudget-proof.md) assumptions on the three splitter settings. On a fourth randomly selected route the same prepared pulse is directed to a trusted on/off instrument. Require its conditional click chance to satisfy
$$
 M(x)\ge g(x)=1-e^{-.09x}.
$$
Phase-insensitive linear loss of transmission at least .09 followed by ideal threshold counting suffices, as does adding independent dark events. The lower envelope is all that is required for the null. A nominal efficiency at a single calibration point does not establish it.

## First method with 24 phases

The ratio $g(x)/x$ decreases by concavity. Above 13 the monitor probability is increasing. Therefore
$$
 \min(x,13)\le \frac{13}{g(13)}g(x).
$$
Average over all labels and use the finite 24-phase bound of 45T. With $M$ the mean monitor rate we get
$$
 r-C\le .504+.038833265\,\frac{13}{g(13)}M\le .504+.733M.
$$
This argument has no restriction on the tail of $x$. A monitor whose probability stays above the stated envelope suffices even if it cannot determine the mean brightness.

## Direct comparison with 46 phases

With ideal independent choices from 46 equally spaced phases on each arm,
$$
 r-C-.55M\le .501 .
$$
This is a sufficient line. For $x\ge27$ it follows immediately from $r-C\le1$ and $.55g(27)>.5$. For smaller strengths use [the 45S threshold bound](separate-proof.md) at penalty one. Thresholds up to 21 suffice since $2^{21}e^{-27/2}>2$. For each pair take the conditional curve
$$
 T_{ij}(x)=[F_i(x)+F_j(x)]/2-H_i(x)H_j(x)-.55g(x),
$$
where $F_i(x)=\Pr_{\rm Poisson(x)}(N\ge i)$ and $H_i(x)=F_i(x/2)$. The absolute second derivative is at most $2+.55(.09)^2<2.005$ by the [derivative bound of 45T](pulsebudget-proof.md). Bound each curve on each cell $[u,v]$ by the larger endpoint plus $2.005(v-u)^2/8$. Include the [46-phase trace-distance correction](separate-proof.md#finite-independent-turns)
$$
 \sqrt{2 F_{46}(v)}+2\sqrt{2 F_{46}(v/2)}.
$$
A common phase turn is insufficient for this reasoning.

The [checker](onewatch_exact.py) bounds exponentials by alternating Taylor sums through 150 and 151, rounds probabilities outward at $10^{-15}$, and uses rational operations and integer square roots. The [163 intervals](onewatch-cells.csv) cover $[0,27]$ and bound the total by .501. Average this inequality over any distribution, even one with infinite mean. Reserve .001 on the main score for residual phase error to get .502 in the design. The effect of an actual variant must be bounded on the full input range where the phase proof is used. The large-strength bound needs only the monitor and bounded probabilities.

## Two common errors

A single reported efficiency averaged over labels need not constrain a correlated receiver. If high-strength pulses use a mode that misses the monitor, even at $x=5.74$ two thresholds of four can give $r-C\simeq.71928$ and $M=0$. The specified null is false in that apparatus.

A monitor tapped off simultaneously changes the remaining action. With a lossless fraction $t$ tapped, the strength on the main route for coherent input is $(1-t)x$, and the monitor response in those units has effective coefficient $\eta t/(1-t)$ at monitor efficiency $\eta$. The same marginal argument works if calibration covers this coefficient and no label leaks. On a single photon the unconditional main efficiency becomes $.8(1-t)$ and the monitor sees $\eta t$. It is invalid to leave the main efficiency unchanged or to discard monitor clicks. For $t=1/8,\eta=.8$ the main efficiency falls to .7. The separate random route avoids this loss on the main settings.
