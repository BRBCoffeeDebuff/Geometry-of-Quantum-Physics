# Precision and failure of average isolation

[Reader](almostalone.md) · [Proof](almostalone-proof.md) · [Literature and protocol](almostalone-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B almostalone.py
OPENBLAS_NUM_THREADS=1 python3 -B almostalone_plot.py
~~~

[Frame sums](almostalone-data.csv). Take $F(y)=a|w^*y|^2+b|w^*y|^{2k}$ for a fixed unit $w$ and test at $|w^*x|^2=p$. The full range of triple sums has width $|b|(1-3^{1-k})$ for these powers. To integrate the three ensembles directly, rotate $x$ with a transverse unit vector whose squared coordinate along the projected $w$ is uniform on $[0,1]$. Average the relative phase and the overlap parameter separately. The independent calculation uses $\mu_j=2/[(j+1)(j+2)]$ and
$$\int |x^*y|^2|w^*y|^{2j}\,d\mu=p\mu_{j+1}+(1-p)(\mu_j-\mu_{j+1})/2$$
by transverse symmetry. The code uses the moment identity only for comparison.

Gauss orders 12 and 16 with at least 24 equally spaced angles agreed to $1.3\times10^{-15}$ against $10^{-9}$. The concentrated degree-19 case at $p=.96$ misses by about .246 with one angle at radial order 16. With 48 angles and radial order eight it still misses by about $4.8\times10^{-8}$. These are integration errors. The last function has $a=.8,b=.15$, leaving some probability unassigned even at the aligned frame.

[Calibrations repaired](almostalone-tilt.csv). The eigenbasis of the two pure input projectors' difference reaches the square-root discrepancy on 3, 4 and 7 paths. At $u=.00005$, the summed drift is .0001 and the discrepancy is about .00707. Exact agreement at two isolated settings does not rule it out.

[Small mean counterexample](almostalone-rare.csv). Set $p_i=|g_{i1}|^2$ and $\rho=\max(0,1-|p_1-.5|/h)$, $0<h<.5$. Use $q=(1-\rho)p+\rho\,e_1$ in probability coordinates. This continuous law has perfect calibration on every permutation and no losses. At $p_1=.5$ it differs by .5 in total variation. The Haar mass of its altered region is $(.5+h)^{m-1}-(.5-h)^{m-1}$. For independent random complement rotations, both the original and final setting are marginally Haar. Thus the sum of the mean port drifts is at most twice that mass times $m$, tending to zero. At the central setting all residual light can be in port two. Holding its row fixed and rotating the first and third rows can also make $p_1=0$, revealing .5 drift at port two. This is a counterexample to controlling the worst case by the mean.

[Precision calculation](almostalone-precision.csv). The conservative .05 total variation guarantee permits a summed error about .00011226. At .0001 the result is .04705042, meeting the stated goal. These are required uniform input bounds, not estimates from simulated data. The only proposed rejection in this pair of studies remains [the late splitter test](isolatedport-check.md).
