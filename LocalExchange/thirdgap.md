# 79M · An interval that two readings exclude

[Index](README.md) · [Prior work and test design](thirdgap-protocol.md) · [Program](thirdgap.py) · [Data](thirdgap-data.csv) · [Linear programs](thirdgap-linear.csv) · [Angular integration](thirdgap-angular.csv) · [Curves](thirdgap-curves.csv) · [Samples](thirdgap-trials.csv) · [Test](thirdgap-test.csv) · [Replay](README.md#replay)

**An 80% polarization reading can refute a whole family of receivers.** Prepare fully polarized pulses whose direction varies. Check their average component along the intended axis. Suppose it is .8, with one meaning perfectly aligned and minus one completely reversed. Turn an analyzer independently and compare two weighted averages of its binary answer.

If the averages are the usual quantum ones, the receiver cannot be making its decision by one fixed nondecreasing response to the intensity split. This conclusion needs no assumption about smoothness, no particular cutoff, and no fit to a noise distribution.

![Excluded range for the linear and cubic angular coefficients. A scheme attaining the smallest cubic discrepancy can miss the probability by much more at particular angles.](thirdgap.png)

The meaning of the 80% matters. If **each** pulse is itself only 80% polarized, a simple rescaling can restore the entire response. If the source tells the receiver which of two rules to use, that also restores it. This is a test of a specific physical explanation.

## Three readings and a forbidden interval

Each launch has a unit Stokes vector $r$ chosen independently of the analyzer. Put $U=r_3$ and $A=EU$. The analyzer axis $n$ is uniform on the two-mode sphere, $z=n_3$, and the incoming plus share is $(1+n\cdot r)/2$. Let the binary label be $Y=\pm1$. Assume a single nondecreasing function $g$ gives the conditional signed mean given the setting and full input, $E[Y\mid n,r]=g(n\cdot r)$, regardless of the input type. The only randomness left in its implementation may be replaced for these statistics by an independent uniform draw. No dependence on an unmeasured preparation cue is required in this representation.

For $P_3(x)=(5x^3-3x)/2$, measure
$$
 A,\qquad L=3E[zY],\qquad D=7E[P_3(z)Y].
$$
The standard target $E[Y\mid n]=z$ gives $L=1,D=0$. For the stated model **these two averages alone exclude**
$$
 \boxed{\sqrt{3/5}< A <5/6.}
$$
This is an open interval. Exclusion of every other alignment is not claimed.

### Proof

Write the plus probability $(1+g(t))/2$ as the cumulative law of a random threshold $T$ on $[-1,1]$, placing any remaining masses at the endpoints to represent always and never. Monotone functions have at most countably many jumps. Conventions there do not affect the integrals, since $t=n\cdot r$ is uniform given a unit $r$. We can thus integrate $\operatorname{sgn}(t-T)$, with $T$ independent. Put $B=1-T^2$ and $b=EB$.

At fixed $r,t$, averaging around the latitude circle gives $E[z]=Ut$ and $E[P_3(z)]=P_3(U)P_3(t)$ in this conditional average. This follows by cubing $Ut+\sqrt{(1-U^2)(1-t^2)}\cos\phi$ and averaging the azimuth. Integrating the linear and cubic terms above the threshold then gives
$$
 L=\tfrac32 A b,\qquad
 D= E P_3(U)\ \tfrac78 E[B(4-5B)] .
$$
Even threshold atoms and nonuniform source azimuths are covered. Independence is what permits the product.

If $A\ge1/2$, the cubic is above its tangent at $A$ **on the entire interval**. Subtracting that tangent leaves $5(U-A)^2(U+2A)/2\ge0$. The meter term is bounded from above by dropping a variance. Consequently whenever $A>\sqrt{3/5}$ and $b=2L/(3A)>4/5$,
$$
 \boxed{\quad -D\ge P_3(A)\,\tfrac78 b(5b-4)>0.\quad}
$$
With $L=1$ this proves the gap. If $b>1$ even the first moment is impossible. At $A=.8,L=1$ the required magnitude is at least $.00972222\ldots$ in coefficient units.

For any feasible $A,b$ in this range, a ring at $U=A$ with either sign of $T=\sqrt{1-b}$ equally likely makes both inequalities equalities. Thus the bound is sharp **for these moments**. That ring at $A=.8$ still misses the actual target by roughly 7.46 percentage points at some settings. At either boundary of the gap the ring can match both moments without implying the full target.

### A uniform probability error

If the plus rate is within $\epsilon$ of $(1+z)/2$ at every setting then $L\ge1-3\epsilon$ and $|D|\le4.55\epsilon$ by $\int_0^1 |P_3(z)|dz=13/40$. Insert the lower limit on $L$ into the bound while it stays in range. At $A=.8$ this requires $\epsilon\ge .00183288$ even if the slope can change. Holding $L=1$ gives $\epsilon\ge .00213675$. These are conservative worst-setting floors. The signed cubic coefficient is not a probability.

## What needs to be controlled

* **Single-pulse purity.** With $r=.8 e_3$ on every pulse use $g(t)=\operatorname{clip}(t/.8,-1,1)$. Then $A=.8$ and the entire target holds. For a stability check let $r=\rho v$ with unit $v$, $0<\rho\le1$, $\delta=E(1-\rho)$. Replacing $r$ by $v$ shifts $A$ by at most $\delta$. At fixed threshold and $\rho$, the set of affected uniform projections has length at most $1-\rho$ because the cutoff is moved from $T$ to $\operatorname{clip}(T/\rho,-1,1)$. Hence the signed mean changes in integrated absolute value by at most $\delta$, and $L,D$ by at most $3\delta,7\delta$. Widen the corresponding error budgets. Zero-length waves require a separate convention or an allowance for the full range.
* **Common response.** The [source flag](justtheshares.md) with 60% hemisphere and 40% aligned launches gives $A=.8$ and the exact target. It correlates the threshold and wave. A hidden clock or reference could carry the same information.
* **Actual instrument.** Record incoming polarization before redistribution, independently randomize analyzer directions, monitor both arms, and keep every launch. Include departures from the binary model in stated systematic limits or report the comparison as inconclusive. A nominal pure quantum photon with this angular law does not also predict an independent undisturbed classical polarization of .8. Ordinary waves at mean axial projection .8 give a mean linear coefficient .8 if the measured outcome is just the signed intensity fraction. The comparison is internal to a proposed classical receiver. It supplies no quantum anomaly.

## A conservative design

If $A\in[.798,.802]$, $L\ge.995$, the bound already gives $D\le-.00719988$ by using the lower source endpoint and $b\ge2(.995)/(3\cdot .802)$. Preselect one test. Use 25 million independent bounded polarimetry readings in $[-1,1]$ and 20 million independent randomized count launches for both moments. Require absolute systematic limits .00015, .00035 and .00075 in $A,L,D$, respectively, including any purity allowance, angle selection errors and meter calibration. Then reject the common monotone model for the joint event
$$
 |\widehat A-.8|\le .00105,\qquad \widehat L\ge .99685,\qquad \widehat D>-.00395.
$$
The random margins are .0008, .0015 and .0023. Use two-sided Hoeffding for $A$ and one-sided Bernstein for the upper errors of $L,D$. A score of degree $j$ has variance at most $2j+1$ by orthogonality and centered magnitude at most $2(2j+1)$. The [union bound](thirdgap-test.csv) is below .00176 even though the two angular statistics share data. At the ideal comparison point with the same bias budgets the same bounds in the other direction give miss probability below .00176. No distribution search was performed on the putative experimental data. These are illustrative sample sizes. They make the cost of detecting the weak cubic effect apparent.

## Reproduction

Run `python3 -B LocalExchange/thirdgap.py` in the [pinned environment](README.md#replay). Two [linear programs](thirdgap-linear.csv) optimize the marginal factors separately over refined grids including negative heights. A [direct azimuthal integral](thirdgap-angular.csv) converges to the designed moments, including at the boundaries. [Independent vector trials](thirdgap-trials.csv) at seed 79013 use 460,000 draws per case. Controls include asymmetric inputs, endpoint atoms, the two failures above and standard binary projection. Neither the analytic integration nodes nor the [plotted heights](thirdgap-curves.csv) are independent launches.

**Decision.** Keep this simpler test. It discards the regularity assumptions of [79K](tiltedge.md) and the need to identify the two detailed distributions in [79L](switchdegrees.md). The effect in the two chosen averages is small. More informative angular comparisons may cost fewer trials.
