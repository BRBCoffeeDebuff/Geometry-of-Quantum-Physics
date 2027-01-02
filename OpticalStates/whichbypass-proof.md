# Two extensions of a marked orbit and a mixed difference

[Reader](whichbypass.md) · [Checks](whichbypass-check.md) · [Literature and protocol](whichbypass-protocol.md)

Use [53F](idlepaths-proof.md) with the same $r,s,h=r+s$ on the enlarged array. Set $c=x^*y$ for normalized arm columns. All global conventions below are fixed relative to the control. A real balanced two-port mixer is the Hadamard matrix with normalization $1/\sqrt2$. If a determinant correction is required, use a spare unused coordinate or a common output phase.

### The proposed two-arm comparison

Enlarge the array and prepare $\Phi((x\oplus y)/\sqrt2)$. Apply the balanced recombiner on the **path coordinates**. By equivariance and 53F, the probability summed over the difference outputs is
$$P_{\rm paths}=\|(x-y)/2\|^2=(1-\Re c)/2.$$
This persists for every finite network made of such mixers, appended empty coordinates and a terminal reading. The mixer product just gives another column. The same holds for classical randomizations and for adapting a fresh launch to earlier records. There is no inference about unmodeled intermediate collapses.

Instead use $(\Phi(x)\oplus\Phi(y))/\sqrt2$ and a separate calibrated control with a squared-norm readout on the two arms. It gives
$$P_{\rm whole}=(1-\Re(c^r\bar c^s))/2.$$
This is the coupling used in the [53F prospective test](idlepaths-check.md). The path reader alone does not define it. At $c=1/\sqrt2$ the formulas differ for every $h>1$.

Identify the two localized spaces with the tensor sectors whose factors are **all** in the first arm or **all** in the second. These spaces are orthogonal. The projection of the enlarged wave onto their sum has components $2^{-h/2}\Phi(x)$ and $2^{-h/2}\Phi(y)$, of total squared norm $2^{1-h}$. The same projection works on just the spans of the calibrated localized waves. Any isometric identification preserving those preparations and the linear split into their sum would require unit projection. Thus it fails for $h>1$. The least squared chord to any unit vector in that sum is $2-2\sqrt{2^{1-h}}$. This argument prices an explicit extension, independent of a readout law.

### Two disjoint interventions

Use four orthogonal coordinates $x_0,x_1,y_0,y_1$, grouped in two arms, and let $w_{ij}=\Phi((x_i+y_j)/\sqrt2)$. Use determinant-one quarter-turn matrices to send the initial coordinate of each arm to its spare. Define the vector
$$\Delta=w_{11}-w_{10}-w_{01}+w_{00}.$$
Adjacent corners have overlap $2^{-h}$ and opposite corners have zero overlap. Expanding the Gram form gives
$$\|\Delta\|^2=4-8\,2^{-h}.$$
The two operations commute on every model here. Each leaves a completely unoccupied arm alone. **Additivity of the changes**, $\Delta=0$, is stronger and holds exactly for $h=1$. It is an extra physical premise about amplitudes.

If an external four-state control can coherently select the four operations and recombine with two balanced mixers, the probability of the doubly dark output is $\|\Delta\|^2/16$. This uses the usual control probability rule. Using just extra path coordinates in the original column gives zero for every degree.

Two sign inversions make a poor substitute. Negating both arms acts by $(-1)^h$, and the two singly negated columns are negatives of each other. Thus $\Delta=0$ at every odd degree. For even degree the original and singly negated columns are orthogonal and $\|\Delta\|^2=8$. A vanishing reading with those switches alone does not establish additivity for general operations.
