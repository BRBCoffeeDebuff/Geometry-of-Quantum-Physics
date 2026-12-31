# 37X · Verifying the offset, total and local reset

[Reader account](gated.md) · [Mathematics](gated-proof.md) · [Protocol](gated-protocol.md) · [Versions](README.md#replay)

~~~sh
python3 -B OpticalStates/gated.py
python3 -B OpticalStates/gated_plot.py
~~~

## Primary example

Use the trace $f_L$ of §2 at inner radius 2 with $M=\sqrt{L/\pi}$, clock and action units one. Set $\chi(t)=(1-t^2)_+^3$ and $g=t\chi$. Since $f_L'=0$ in the gate, integration by parts gives
$$
Z_\chi=\tfrac14 M\int_{-1}^1\chi^2\,dt=\tfrac14 M\,\mathrm B(1/2,7) .
$$
At $L=\pi$ the trace extends to radius 46.2814 and has action .73977324. The running meter yields .17049617 in the gate. Subtracting the preceding mean on $[-2,-1]$ gives zero. Both complete traces return to zero, and the full area is zero. [Moving the reference](gated-origin.csv) into the outer ramp interpolates between the two gated results. At $2\pi$ the gated value grows by $\sqrt2$. For $L=160$ the radius is of order $10^{69}$ in clock units. This is a mathematical stress test, far outside a suggested instrument range.

## Two independent calculations

[Action table](gated-data.csv). Use the double integral of 33G to check the radial trial **bound**, which need not be tight. On each time half-axis put $x=\log(|t|/2)$. The normalized height is constant 1 until $x=0$, decreases linearly to 0 at $L$, then stays zero. The integral of the squared difference with its shift by $h>0$ is
$$
V_L(h)=\begin{cases} h^2/L-h^3/(3L^2),& h<L,\\ h-L/3,&h\ge L.\end{cases}
$$
Separate same and opposite signs of the two times. The resulting action is
$$
\frac{L}{2\pi^2}\int_0^\infty
[\mathrm{csch}^2(h/2)+\mathrm{sech}^2(h/2)]V_L(h)\,dh
=1-\frac8{\pi^2 L}\sum_{j\ {\rm odd}>0}\frac{1-e^{-jL}}{j^3}.
$$
Expand the kernel as $8\sum_{j\ {\rm odd}>0}j e^{-jh}$, use nonnegativity, then integrate twice by parts. The code compares direct quadrature with the series using $7\zeta(3)/8$ for the constant sum. Truncating its exponential part after 499 is negligible for $L\ge.5$. All differences below $10^{-9}$.

[Direct integration](gated-grid.csv) builds the plateau by integrating the ramp field in log radius. It then samples the area integrand with 16 to 1,024 Simpson panels, comparing with the beta integral and a separately calculated local mean. Changing time scale together by .5 and reversing orientation flips the sign. Width 4 preserves it. At the largest $L$ the residual whole area falls from .00456 to below $3\times10^{-10}$. These are deterministic discrepancies. [Unit square](gated-rectangle.csv) uses straight segments with idle times 0, 4 and 64 and both traversal directions. Centered sums give zero either way. Cross terms restore the correct sign. Smooth monotone reparametrizations of each leg leave these integrals unchanged.

## Instrument and decision

A calibrated two-channel signal processor integrates the signed fields to get positions, multiplies by the other channel's present field, subtracts in the prescribed order and weights by the known time gate. Test a receiver with a persistent zero position versus one referenced to the preceding mean. Ordinary classical processing gives the two numbers above. In coherent optics a closed displacement loop would use the full area with an independent coupling and action calibration. No optical law here identifies a gated number with a count probability.

The direct analog difference of .17049617 action units is sufficient. In the [optional indicator design](gated-test.csv) the calibrated probabilities are .58524809 and .50000000. Use .54262404 as midpoint, larger favoring persistent memory, smaller favoring the local reference. Leave equality undecided. At most .005 total probability error per prediction gives a one-sided Hoeffding risk no larger than .01 with 1,627 independent launches under either fixed law. Test absolute fit before attribution. The encoding is restricted to $|Z_\chi|\le1$ in these units. Never clip and reuse it for arbitrary amplitudes.

Independently measure the low-frequency response, zero drift on the idle channel, reference timing, ramp endpoints, amplitude, relative phase and gate profile. Slow drift integrated over the long ramp is the main systematic. Recalculate both predictions from calibrated waveforms and propagate worst-case missing records, bandwidth losses and gain error. Withhold the nominal decision if the budget fails. Other cases are diagnostics. The experiment discriminates two ways of maintaining an origin. It cannot establish a departure from quantum mechanics.
