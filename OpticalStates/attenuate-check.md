# 36O · Matched curves before and after one splitter

[Guide](attenuate.md) · [Proof](attenuate-proof.md) · [Plan](attenuate-protocol.md) · [Replay](README.md#replay)

Use the two internal modes in [36N](area-proof.md). The reference displaces one. Both suffer the same calibrated power transmission $t$ into the retained port and both trigger the counter. For one pass $t=T$. For $n$ independent pure losses $t=T^n$. Detection is ideal at the final plane. The model is ordinary quantum optics with a mode that the displacement does not cover.

## Two preparations with proportional quiet curves

Set $h=.30$, $A=1-h$. Start with one excitation of which a fraction $h$ in squared overlap is orthogonal to the reference. Displace it by a classical circular Gaussian of variance one on the addressed mode to obtain $Y$. For $R$, prepare a coherent wave at random amplitude $x$ with probability density $|x|^2 e^{-|x|^2}$ in measure $d^2 x/\pi$. In particular both preparations have mean incident occupation two. Average over those displacements, or integrate the responses for loss to vacuum and survival separately. With $v=|z|^2$ at the output,
$$
R_t(z)=e^{-v/(1+t)}
\left[\frac1{(1+t)^2}+\frac{t v}{(1+t)^3}\right],\qquad
Y_t(z)=A R_t(z)+\frac{h(1-t)}{1+t}e^{-v/(1+t)}.
$$
The second term comes from losing the otherwise visible-to-the-detector hidden component. Its disappearance allows new quiet trials. At $t=1$ the two curves are proportional. At $t=0$ both reduce to the blank.

### Primary finite-width test

The [preregistered comparison](attenuate-test.csv) uses $Y$ against the mixture $M_s=A R+h W_s$. Here $W_s$ is a random wave of circular Gaussian amplitude variance $s=31$. Its quiet fraction at zero after transmission is $1/(1+st)$. At the input the exact supremum gap is $h/(1+s)=.009375$. A closed one-mode attenuator with the derived kernel could give at most .01875 output gap at $t=.5$. The two-mode model gives probabilities .41111111 versus .32929293, a gap of .08181818. The average occupation of the mixture is 10.7. There is no energy-matching premise.

For 1,521 independent launches of a blinded choice, classify above .37020202 as $Y$, below as $M_s$. With adverse absolute bias .002 per predicted rate, the Hoeffding directional risk is at most $\exp[-2n(.08181818/2-.002)^2]<.01$. This classifies two specified preparations. It cannot certify a supremum over an unrestricted plane of inputs. Counting a difference alone is not a test of continuity without a quantitative input comparison. The stated risk applies only to this primary setting.

Use programmable displacements, a calibrated mode rotation and a splitter with vacuum in its unused arm. Verify $T$, spectral efficiencies, vacuum leakage, number impurity, noise distributions including tails and the reference power independently. Randomly interleave calibration and test shots. Use every scheduled gate with recovery spacing, background monitoring and a bound on ambiguous records. Extra attenuation after the device changes the effective $t$ for both components, and unequal coupling can invalidate the common-transmission formula. The bias ceiling is a requirement of this proposal, not demonstrated performance.

### Exact exchange diagnostic

For comparison swap a displacement $u=2$ between the two components as in [step 2](attenuate-proof.md#2-proportional-normalized-curves-must-have-the-same-scale). Both original scans agree identically. At final setting zero, the output difference after transmission $t$ is
$$
\frac{h(1-t)}{(1+t)(1+A)}[1-e^{-t|u|^2/(1+t)}].
$$
At $t=.5$ this is .0433178. The two actual probabilities are .32223006 and .27891225. Other internal mode models need not give those numbers. Agreement with them would diagnose a hidden input sector within this model. It would not contradict the conventional two-mode prediction.

## What finite precision licenses

Let two scans at distance $\delta$ in supremum norm give outputs at distance at most $C\delta+\epsilon$ for one pass over the needed family. For the exchange with initial mismatch at most $\delta_0$, the $n$-pass error is bounded by $B_n=C^n\delta_0+\epsilon\sum_{j=0}^{n-1} C^j$. Suppose each of $Y,R$ has reset error at most $b_n$ at settings 0 and $v_0$. Using input exchange displacement $u=v_0 T^{-n/2}$ and bounding both endpoint errors in the proof gives
$$
\frac{|1-A|}{1+A}(1-e^{-|v_0|^2})\le B_n+2b_n.
$$
For a bounded input displacement one can chain steps instead, multiplying the $B_n$ term by the number of steps. This is conditional on independent response and reset bounds. Without a modulus, exact substitution on equal scans promises no finite error bar. Using the standard quantum constant $1/T$ as a premise to test that very prediction would be circular.

The [iteration table](attenuate-reset.csv) illustrates two limits. Every fixed finite width $s$ ultimately gives a blank and closes the gap. At **fixed** pass count, sending $s$ to infinity first hides the filler wave from the scan. Then sending the pass count to infinity leaves gap $h$. In the exchange test a fixed displacement also becomes invisible at high loss. Tracking a fixed final displacement of two would cost input power $4/T^n$. A single run at a very high pass count is not the exact argument.

## Numerical record

Run [attenuate.py](attenuate.py) and [attenuate_plot.py](attenuate_plot.py) as in [Replay](README.md#replay). All integrations are deterministic.

* [Data](attenuate-data.csv), [swaps](attenuate-swap.csv), [quadrature](attenuate-mesh.csv). Independently average the three quantum alternatives of vacuum, aligned survival and hidden survival on two real Hermite grids per complex amplitude. For $R$ weight the random wave by its sampled squared amplitude. Refine 2 to 64 nodes per axis. Both curves and the swapped difference agree with the Gaussian integrals within $10^{-8}$ absolute at convergence, including $t=.27,.8$, $h=.12$ and nonreal offsets. The $h=0$ controls agree before and after loss.
* [Filter](attenuate-filter.csv). For a number input $n$ with one occupied pulse shape and retained fraction $t$, silence at the reflected arm has probability $t^n$. Integrating the joint scan of the retained amplitude yields only $t^n(1-h)^n$ if the other mode is hidden. The table separately sums the splitter alternatives for true guard silence. This conditional test shows exactly which filtered preparations fail the calibration.
* No grid points were counted as physical trials. No experiment was performed.
