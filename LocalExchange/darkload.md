# 91V · A blank input and the cost of starting early

[Index](README.md) · [Prior work and test design](darkload-protocol.md) · [Program](darkload.py) · [Data](darkload-data.csv) · [Rational bound](darkload-rational.csv) · [Optical ports](darkload-ports.csv) · [Power](darkload-power.csv) · [Replay](README.md#replay)

**Run the receiver with no pulse.** The [three-history reader](amountonly.md) still pays about .13046 halfway through. It needs a supply and can start paying before it has evidence that anything came in. How well could a receiver do if a blank input always left the load at zero?

For the [same four slots](firstamount.md), give the final squared error three times the weight of the early one. The following table shows the cost of two independently chosen restrictions. Lower is better.

| What must remain possible | Early payment allowed on vacuum | Early payment forbidden on vacuum |
|---|---:|---:|
| Perfect label at the end | .27027027 | .31250000 |
| Only the two amounts matter | .26488860 to .26489246 | **.30361376** |

Requiring silence on a blank input matters more here than preserving the final label. The best early positive response in the last column pays about .9919. If there is no response it pays zero and saves the remaining wave for one later comparison. The last two possible readouts are about .000541 and .999459. The small low amount is an estimate, not a derived unit of energy.

![A changing fraction of a second mode is useful at small penalties, and the price of preserving a label changes with the pulse](darkload.png)

## One optical split gives the exact optimization

Use [91U's matrices](amountonly.md). The binary prior is fair, only one excitation is present, the full waveforms are orthogonal, and the two registered amounts are ordered in $[0,1]$. The controller may have its own separately accounted supply. It has to leave the early load untouched on vacuum. For the two normalized arrived components let $P$ be their common arrival probability and $c$ their absolute overlap. Write
$$
 G=P\begin{pmatrix}1&c\\c&1\end{pmatrix},\qquad D=I-G.
$$
Select a matrix $0\preceq E\preceq G$, with diagonal $x,y$, off-diagonal $t$, and $q=x+y$. Real matrices suffice. Then the exact minimum of $J=R+\lambda F$ is
$$
 \boxed{\displaystyle\min_{0\preceq E\preceq G} f(E),\qquad
 2 f(E)=1-x+(1+\lambda)\frac{|t|^2}{q}
                +\lambda\frac{|t|^2}{2-q}.}
$$
Take zero for a zero-mass term. The function is convex by the quadratic-over-linear inequality.

**Lower bound.** Group every history with a positive early payment. Vacuum contributes nothing to this group. Its matrix $E$ comes entirely from the received wave. The other histories have Gram matrix $I-E$. For a binary pair with unnormalized probabilities $x,y$ and inner product $t$, the smallest total squared estimation loss before the factor of half is $|t|^2/(x+y)$. This is [the known binary posterior result](firstamount.md) with prior proportional to the two masses. Giving the reader the entire coherent group for either estimate can only improve the result. Thus for positive early amounts both readings pay at least the first group's cost. For initially zero amounts the high loss at the early reading is $1-x$ and the final estimator pays at least the second group's cost. The proof also follows by summing the binary Cauchy–Schwarz bound over the histories of each group.

**Attainment.** Split the arrived pair into two output spaces with Grams $E,G-E$ using an isometry, possible because they sum to $G$. In the first space measure in the eigenbasis of the difference of the two unnormalized projectors. Pay the posterior probability of high on that output and keep it unchanged. The other space and the still arriving wave jointly give $I-E$. On silence wait and measure that second pair in its own optimal basis. This attains the formula, even if some measured outcomes intentionally pay zero. No measurement of the vacuum is required. These optical transformations can be passive ideal mode sorters. Giving a load an arbitrarily chosen real amount after a click still requires a calibrated controller.

**If a perfect final label must also survive**, any positive early group has no vacuum contribution and its final H and L branches must be orthogonal. Thus $t=0$. Positivity of $G-E$ gives $x\le P(1-c^2)$. The optimum is $(1-P+Pc^2)/2$ for every penalty, attained by the [one-sided test](firstamount.md). This is exactly the price of an exact end payment in that note. With a silent blank there is no advantage in leaving a fractional amount if the label must survive.

## Certifying the numerical minimum and allowing small dark responses

For the main example $P=c=.5,\lambda=3$, set $u=.09036$ and $x=(3/8)/(1-u+u^2)$. The rank-one trial matrix $E_0=x(1,u)^T(1,u)$ is feasible. Its cost is below .3036137566. Write $K=\nabla f(E_0)$ in the trace inner product. For real $t$ define
$$
 g=t[(1+\lambda)/q+\lambda/(2-q)],\qquad
 h=t^2[-(1+\lambda)/q^2+\lambda/(2-q)^2],\qquad
 K=\tfrac12\begin{pmatrix}h-1&g\\g&h\end{pmatrix}.
$$
The tangent plane is a global lower bound. The minimum linear contribution $\operatorname{tr}(KE)$ for $0\preceq E\preceq G$ is the sum of negative eigenvalues of $\sqrt G K\sqrt G$, by diagonalizing on the support of $G$. [Rational evaluation](darkload-rational.csv) with upward rounding of the square root in the two-root formula gives
$$
 L=f(E_0)-\operatorname{tr}(KE_0)+\min_E\operatorname{tr}(KE)>.3036137565,
 \qquad \operatorname{tr}(KD)>-.373 .
$$

For a real instrument measure the probability $\delta$ that a blank gives more than $\tau$ by the early deadline. Group $A>\tau$ together. Its full matrix is $C=E+\delta D$ for some $0\preceq E\preceq G$. Dropping an amount at most $\tau$ to zero increases the unconditional early squared loss by at most $\tau$ for equal priors. The group argument still gives $J\ge f(C)-\tau$ by allowing full access for each grouped estimate, even when the later waves contributed to the group. Apply the same tangent plane to get
$$
 J\ \ge\ .3036137565-.373\delta-\tau .
$$
This needs a blank with the same initial receiver and controls. An electronic indication that a blank is coming would invalidate the substitution.

## Checks and comparison

The proposed [test](darkload-protocol.md) interleaves 250000 independent signal trials and 100000 blank trials. Use $\tau=.001$. Add $.002+4\sqrt{\log(400)/500000}$ to the mean signal score and .0001 to the .9975 one-sided exact binomial upper limit on blank excesses, capped at one. Reject if the resulting upper score is below the adjusted floor less .001 independent uncertainty. Count invalid signal readings at four and corrupted blank records as excesses. Budget all optical labeling, initial state, timing, saturation and meter errors before the test. Keep dark hits, silence, doubles and recovery flags. Combined risk is at most .005.

A powered [91T](lastlabel.md) reader always pays on blank input, which is directly visible. The adjusted inequality correctly becomes uninformative. A deliberately broken reader given a wire to suppress those payments only on blank trials failed the consistency check in 24999 of 25000 simulated experiments at .3% corrupted records and none at .5%. See [forecasts](darkload-power.csv). Linear classical optics predicts the same separated intensity fractions. Resolving the entire complex waveform with no noise would supply a different observation model.

Run **python3 -B LocalExchange/darkload.py**, seed 91022, in the [pinned environment](README.md#replay). [Direct optical propagation](darkload-ports.csv) checks the construction to $10^{-8}$. [90 cases](darkload-data.csv) compare calculated scores with independent global lower planes. A first rotation search at $P=.75,c=.25,\lambda=.001$ stalled with a gap of .00000363. A descent step along the minimizing linear direction followed by refitting reduced all gaps below $10^{-7}$. A single complete mode tap does not always optimize the score. At $.5,.5,.03$ the best second-mode transmission was about .3115. At zero penalty taking all arrived modes suffices. Waiting until the end costs .5.

**Decision.** A blank calibration exposes an important resource. It restricts when a load can be credited. It leaves the origin of the amount open.
