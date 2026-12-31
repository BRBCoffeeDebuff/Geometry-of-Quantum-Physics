# Separating lost phase from lost power

[Reader guide](twodimmers.md) · [Proof](twodimmers-proof.md) · [Screen](twodimmers-protocol.md) · [Code](twodimmers.py) · [Figure](twodimmers_plot.py)

In the [replay environment](README.md#replay) run

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/twodimmers.py
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/twodimmers_plot.py
~~~

## Independent representations and failures

* [Direct operators](twodimmers-data.csv). For complex projectors $L$ of varying rank construct the transmitted wave with $H=L+\sqrt s(I-L)$. The reverse uses swapped transmissions. Separately construct the density map $\bar H\otimes H$, diagonalize its square and extract the three weights and the limiting projection. Compare with propagation of each wave and its return after $0,2,4,6,8$ traversals. Seed 4525, 672 cases including endpoints and transmissions .2, 1/3, .9 and .999. Discrepancies below $10^{-9}$ including degenerate spaces. These are regression checks of the proof against standard amplitudes.
* [Four real coordinates](twodimmers-controls.csv). Use populations and the real and imaginary parts of the off-diagonal times $\sqrt2$. On the last two coordinates each filter has matrix $v\sqrt s$ times rotation by $\theta$, with opposite phase for the opposite placement. A symmetric sign turn changes the single-pass return at equal input from .62201 to .04466. Two passes agree. For $\theta=(\pi/4)\log s/\log(1/3)$, phases add under successive attenuation and opposite placements cancel exactly. Reciprocity fails, detected by the antisymmetric part. A hidden path tag of overlap $v=.8$ has no added phase. This filter remains symmetric but opposite placement cannot restore the lost visibility. Both alterations keep the transmitted mass fixed. The signed polynomial diagnostic need not be a spectral weight when symmetry fails.
* [Sensitivity](twodimmers-stability.csv). With gap trimming $h=(s-s^2)/4$ the sufficient precision per moment for 1% stray squared length is about $9.43\times10^{-7}$ at $s=1/3$. At .999 it is below $4\times10^{-17}$. The denominator is evaluated by a factored product. A small computed residual at that setting has little diagnostic value. No experimental precision is claimed.
* [Path calculation](twodimmers-rail.csv). On input $(\sqrt p,\sqrt{1-p})$ compare two identical filters on path two with one on each, followed by inverse preparation. Record the return port, the other port and all losses. The expected return probabilities are
$$
 d_S=p^2+s^2(1-p)^2+2sp(1-p)\cos(2\theta),\qquad d_O=s .
$$
The same-placement transmitted mass is $p+s^2(1-p)$. At $p=.5$ and $s=1/3$, ideal same-placement returns are $4/9$ at zero phase, $13/36$ at the held-out $\pi/6$ per device, and $5/18$ at $\pi/4$. Opposite placement gives $1/3$ throughout. A paired half-turn can go undetected. Coherent classical fields give the same energy fractions, with a different noise model.

## Single prospective contrast

Prepare a heralded one-photon input on clocked trials. Alternate placements in random order with 3,000 independent launches of each. Calibrate $p\in[.49,.51]$, matched $s\in[.332,.334]$ and a common return efficiency in $[.8,1]$ separately. Control the additional net same-placement phase to .03 radians about zero under the reference hypothesis or about $\pi/2$ under the phase-shift alternative. This tolerance refers to drift or setting error. Include mismatch between devices, opposite-branch phase mismatch, dark reports, source impurity, dead time and any other departures in a required additional absolute bias of .005 per mean. Separate gates beyond recovery, keep misses and flag multiple reports. Calibration has to cover the actual temporal and spectral modes.

Let $D_{\rm obs}$ be the difference of the two raw return fractions, same minus opposite. Before loss and bias the reference is at least
$$
 (.49+.51\cdot.332)^2-.334-\tfrac12(.334)(1-\cos .03)
$$
and the alternative at most $.51^2+(.334\cdot.51)^2+.5\cdot.334\cdot.03-.332$. With adverse efficiency and biases the means are bounded below by .07050 and above by $-.02029$, respectively. Reject the reference only for $D_{\rm obs}<.03$. [Hoeffding bounds](twodimmers-test.csv) $\exp(-n g^2)$ for a gap $g$ and $n$ shots per configuration give size below .00730 and miss below .00051. At 2,800 per configuration the size guarantee misses .01. The phase scan and other settings are calculations only. No separate claim from them on the same trials. This design could challenge a specific optical control. It cannot certify universal reversibility, detect every phase shift, or discriminate geometry from standard physics.
