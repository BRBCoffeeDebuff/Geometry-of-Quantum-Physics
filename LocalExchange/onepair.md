# 80S · A two-detector test with one fixed preparation

[Index](README.md) · [Prior work and test design](onepair-protocol.md) · [Program](onepair.py) · [Data](onepair-data.csv) · [Optimization](onepair-grid.csv) · [Sampled tests](onepair-trials.csv) · [Noncoplanar cases](onepair-held.csv) · [Design](onepair-risk.csv) · [Replay](README.md#replay)

**With one preparation and two fixed detectors we can test a 60° limit on the hidden motion.** Count how often both answers are positive. At least **3.753%** of launches must count if the arrow can turn at most 60°. Standard projectors give **3.349%**. The separation is about 4,035 events per million launches, compared with [1.60 per million for the more ambitious 90° test](wedge.md).

The reason is simple. Some incoming arrows already face the second detector so directly that even the largest allowed turn cannot reverse their answer. Count just those that also give a positive first result. The detector can do anything it likes with the rest.

![Best possible one-pair angular limit and joint positive rates for three simple settings.](onepair.png)

## One worked experiment

Use perpendicular Bloch axes $n$ first and $e$ second. Prepare the pure direction $s=\sin\epsilon\, e-\cos\epsilon\,n$ with $\epsilon=30^\circ$. This lies 150° from the first axis and 60° from the second. In linear polarization the laboratory angles are half the Bloch angles. Apply the second analyzer without additional evolution, or compensate any known intervening rotation. Retain the first sign and the second sign on every launch, including separate missing and unresolved categories.

The conventional calculation is

$$
 P_{\rm QM}(+,+)=\frac{1+s\cdot n}{2}\frac{1+n\cdot e}{2}
 =\frac{1-\cos\epsilon}{4}=.033493649\ldots
$$

The arrow model takes $x$ with density $(s\cdot x)_+/\pi$ in ordinary area, as in [32F](../Receivers/hemisphere-proof.md), and applies a deterministic sign on each axis. Even give the mechanism advance knowledge of both axes, the old arrow and the input. If the turn is at most $L=\pi/2-\epsilon$, then $e\cdot x>\cos\epsilon$ forces the last positive result. The forced joint event is a half cap, cut by $n\cdot x>0$. This cap lies in $s\cdot x\ge0$ by the spherical triangle inequality.

About $e$ use polar angle $\theta<\epsilon$ and azimuth $-\pi/2<\phi<\pi/2$ toward $n$. The integral of $e\cdot x$ over the half cap is $\pi\sin^2\epsilon/2$. The integral of $n\cdot x$ is $2\int_0^\epsilon\sin^2\theta\,d\theta=\epsilon-\sin\epsilon\cos\epsilon$. Thus

$$
 \boxed{P(+,+)\ge \frac{\sin^3\epsilon}{2}
  -\frac{\cos\epsilon}{\pi}(\epsilon-\sin\epsilon\cos\epsilon)
  =.037528640\ldots .}
$$

This bound is sharp for the single event. Turn every arrow with a positive second projection as far away from $e$ as allowed, leaving negative ones alone. Boundary ties have zero incoming mass. At $\epsilon=45^\circ$ the same construction gives .112540 versus .073223. At $\epsilon=25^\circ$ the lower bound drops **below** the quantum probability. That particular comparison fails at a 65° cap.

## How far can one pair take us?

Let the first outcome select $n$ and let $b$ be either signed direction of the last analyzer. Conditional on this branch the projected target is $(1+q)/2$ with $q=n\cdot b$. Define the forced probability

$$
 P_{\rm forced}(b)=P(x\cdot b>\sin L\mid n).
$$

For $0\le L\le\pi/2$ the attainable last positive probability is the closed interval from $P_{\rm forced}(b)$ to $1-P_{\rm forced}(-b)$, ignoring null boundaries. Turns away from and toward $b$ attain the endpoints. Randomizing between the two realizes the interval. Both first branches can be handled independently. Thus it suffices to ask when the forced probability can exceed the target for *either* choice of pole and last sign.

Use [80Q](freeaxis.md) coordinates. The old latitude $\lambda$ has density $2\cos^2\lambda/\pi$ independent of longitude $\theta$, with $n\cdot x=\cos\lambda\cos\theta\ge0$. Write

$$
 F(t)=P(|\lambda|\le t)=\frac{2t+\sin 2t}{\pi}.
$$

At fixed longitude $b\cdot x=A\cos\lambda+B\sin\lambda$, where $A=b_e\sin\theta+q\cos\theta$ and $B=b_k$. For $q\ge0$ its sinusoidal amplitude is at most one. A superlevel interval for $\sin L$ has half-width at most $\pi/2-L$. The symmetric decreasing latitude density gives greatest mass to the interval centered at zero, by sliding it toward the peak. Hence $P_{\rm forced}\le F(\pi/2-L)$ against a target at least one half. This remains true if the interval is clipped to the latitude domain.

For $q=-r\le0$ we can replace $A$ by $|b_e|$ to increase the projection pointwise. The new amplitude is $\sqrt{1-r^2}$, including the $b_k$ component. Centering the interval again gives

$$
 P_{\rm forced}\le F\!\left(\arccos\frac{\sin L}{\sqrt{1-r^2}}\right)
$$

when $\sin L<\sqrt{1-r^2}$, and zero otherwise. The bound is approached by choosing $b=\sqrt{1-r^2}e-rn$ and taking $s$ toward $-n$ through positive $e$. All allowed longitudes then tend to $\pi/2$. The case $r=0$ covers the first estimate. The vanishing branch probability in this limit is crucial for experimental design.

Put $t_r=F^{-1}((1-r)/2)$. The supremum of testable turn limits across all fixed pairs and inputs is therefore

$$
 L_{\rm pair}=\arcsin\max_{0\le r\le1}\sqrt{1-r^2}\cos t_r
 =68.376913^\circ\ldots .
$$

For a strict violation the cap must be **below** this value. Differentiate the log of the product. The maximizing $r=.155498706\ldots$ solves

$$
 \frac{r}{1-r^2}=\frac{\pi\sin t_r}{8\cos^3 t_r}.
$$

The left side increases and the right side decreases, establishing uniqueness. For any smaller cap, a nearby preparation of positive branch mass gives a strict violation. At or above the limit every fixed pair can be imitated if the device may be designed for that pair. This does not supply a common update for many freely chosen last settings.

## Numerical checks and what could be rejected

Run `python3 -B LocalExchange/onepair.py` in the [replay environment](README.md#replay), seed 80019. Independent longitude quadrature agrees with the half-cap integral within $10^{-10}$. A numerical optimization over preparation, last tilt $q\in[-.75,.75]$ and transverse bearing approaches the analytical extremum from nonzero first-branch probability. The search is a check on that restricted range. The proof handles the remaining tilts. Four noncoplanar direct samples test the slice formula. In 650,000 unconditional draws at each complementary angle, disk sampling with actual rotations, independent redraw and a complex projector simulation agree with their respective predictions within .0025. The withheld 55° limit gave .057149 for the largest allowed adverse turn versus .045030 in the projector simulation.

For the registered 60° contrast count only definite $++$ outcomes in the numerator and all 240,000 independent launches in the denominator. Reject the 60° model at **8,520 or fewer** positives. At most .0005 total absolute probability bias gives a binomial false rejection bound of .0000337 and a miss bound of .0000255. As a separate illustrative 45° design with .004 bias, 8,000 launches and a cutoff of 743 give bounds .00000231 and .000000153. The latter numerical design was selected after the geometry calculation. If using both as confirmatory tests, their summed false rejection bounds are below .000037 under their joint null. Other angles are diagnostics.

These figures are conditional on independently establishing the arrow preparation, metering the turn cap and calibrating the two axes, intervention, timing, losses and readout. One conservative way to allow for second-axis error $\delta$ is to enlarge $L$ by $\delta$ and reintegrate the forced cap. A chord error $\eta$ in the pure input changes its cosine law in total variation by $\eta/2$. First-axis sign errors can be charged by the mass of the affected band. No such calibration has been demonstrated. In particular a known pulse area on a qubit does not bound hypothetical hidden motion without a coupling law.

**Decision.** The one-pair test is a better first comparison if a real cap can be justified. The argument isolates the price of assuming the cap. It supplies no physical reason for that assumption. Next ask whether an ordinary smooth finite-time update can satisfy repeated measurements without any angular limit at all.
