# One conditional exclusion and its uncertainty budget

[Reader](areatest.md) · [Checks](areatest-check.md) · [Literature and protocol](areatest-protocol.md)

## Benchmark

Fix the boundary at the two input paths, before sorting. Draw independent uniform labels and disclose the axis after immutable records. Take reference and instrument ancillas independent of the label. Assume no side channel, memory of a hidden source label or retained quantum data for later measurement. The null assigns the ideal balanced source a best late score no higher than [50S](pulsebits-proof.md) for the same signal number $n$. This tests distance sufficiency **conditional on accepting that benchmark**.

For all launches assume a common nominal $n\in[.099,.101]$ independent of the current symbol. The single-mode optimum is nondecreasing because attenuation can produce any smaller signal. For each symbol allow input trace distance at most $\epsilon=.002$ from its nominal two-mode coherent state on all accessible signal degrees of freedom. Any success probability then changes by at most $\epsilon$ by the effect characterization of trace distance. Ancillary correlations require a joint bound. Counting lost records as failures cannot increase success. Thus the conditional null ceiling is
$$p_0=P_{\rm single}(.101)+\epsilon=0.7274192418\ldots.$$

## Physical forecast

At each path, write $x=\sqrt{\eta n}$ including signal loss due to displacement optics. The coherent displacement magnitude in **detected** units is $d$. Add independent dark mean $\nu$ and let $\xi$ be effective fringe visibility including phase projection. The active path has mean counts $x^2+d^2\pm2\xi xd+\nu$, the spare $d^2+\nu$. The no-click law is $e^{-\mu}$ including all multiphoton contributions. For the ideal source, conditional on the controls and symbol, path counts are independent. Multiplying the corresponding on/off probabilities gives all four patterns. In either arm, averaging the two signs gives [Wittmann's displacement law](areatest-protocol.md)
$$S=\tfrac12+e^{-x^2-d^2-\nu}\sinh(2\xi xd).$$

For either arm the same control settings must apply to both signs. In the frozen box the log of $S-1/2$ has $x$ derivative $-2x+2\xi d\coth(2\xi xd)>0$ since $x<\xi d$. It increases with visibility, decreases with dark mean and is concave in $d$ by two differentiations. Thus minimize at $n=.099,\eta=.94,\xi=.99,\nu=.001$ and the worse displacement endpoint. With at most .001 probability of a missing record and allowing the same source error,
$$p_1=\min_{d=.70,.72}S-\epsilon-.001=0.7398589581\ldots.$$
A gain change correlated with the sign invalidates this bound. The model allows distinct calibrations for the arms.

## Finite decision

For $N=40000$ let $K$ count correct signs. Under the null, $K$ is stochastically dominated by a binomial with parameters $(N,p_0)$ if each conditional chance given the past is at most $p_0$. Couple each binary draw to a fresh uniform random number tested against that conditional probability. The same reasoning gives a lower comparison at $p_1$. The smallest upper critical count at level .04 is 29254, with null tail .039062 and power at least .999946 under the forecast. Add at most .01 for failure of the independent calibration guarantees by a union bound. This defines one primary test. The alternatives and loss scans make no further discovery claims. A low count alone does not establish a distance-only explanation.
