# 39O · Replace the real coordinates with a finite message

29 December 2026 UTC · [Source feb9b32](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/feb9b324af2ce2e9bdeaee00f05d3914c50012e8) · [Continuous memory](encode.md)

## Small claim and prior results

Keep the zero-area unit ball and penalized loss of 39N at price $1/8$. Permit a discontinuous choice of a finite message and a fixed library of returns. What is the minimum worst-case fixed message length at absolute excess cost $10^{-4}$? Distinguish an ideal information limit from the cost of building an encoder.

* [Allard and Bölcskei, Applied and Computational Harmonic Analysis](https://doi.org/10.1016/j.acha.2025.101762), [proof surrounding Eq. (3), p. 4](https://arxiv.org/pdf/2406.05556#page=4), reduce compact self-adjoint operator images to Hilbert ellipsoids. Apply the same argument by singular decomposition as in [39N](encode-proof.md). [Related manuscript](https://arxiv.org/pdf/2405.11066#page=4), Theorem 5, gives entropy bounds under axis decay hypotheses. These are established reductions. The finite, specified tolerance here needs a packing and an actual cover including infinitely many omitted axes.
* [Efficient Covering of Thin Convex Domains Using Congruent Discs, Mathematics 9 (2021)](https://doi.org/10.3390/math9233056), Theorem 5 and following rectangle example, studies geometric covering. Here an unobserved third and higher coordinate budget changes the permitted planar error. Screened operator entropy, finite coverings, vector quantization and control, cited and later work via accessible indexes. Query n10185 yielded no usable entries, n10189 repeated it. No general priority claim.

## Freeze

* Compare 16, 32 and 64 possible messages. Try to bracket the bit count by separated inputs and an explicit low-dimensional covering, with proof controlling the unrecovered coordinates. Use the earlier rational templates or sharper independent bounds. Compare an equally spaced two-row rectangle, a variable-spacing alternative, and deliberately missing one input direction.
* Keep deterministic worst-case accuracy on the entire original unit ball. No randomized or variable-length codes, feedback, uncounted timing side channel or per-input access to the past after the cut. Count fixed templates separately. Check a held-out noise or tighter precision setting, verify inequalities beyond sampling and store the construction. A failed budget is useful. Only claim an exact bit count if the lower and upper bounds meet in bits.

## Search ledger

~~~text
n10181  metric entropy covering number ellipsoid Hilbert compact linear operator singular values quantization worst case rate distortion finite codebooks universal bound 2026
n10182  optimal covering ellipse with equal circles rectangle oblong ellipses minimum number disks packings finite epsilon-net geometry small dimension entropy
n10183  finite rate control compression quadratic functional approximation Hilbert ellipsoid bit complexity covering numbers Kolmogorov epsilon entropy inverse problem
n10184  arbitrary k bit quantization deterministic worst case approximation ellipsoid continuous encoder optical pulse rank control quadratic error
n10185  site:arxiv.org "Entropy of Compact Operators" "Ellipsoids" Allard Bölcskei covering number volume lower bound theorem 2025 2026
n10186  site:arxiv.org "ellipsoid" "covering" "entropy" principal axes finite coverings compact operator volume bounds Rogers Dumer theorem Pinsker
n10187  ellipses covering by circles stretched thin ellipse disk covering epsilon Euclidean unit disk equal radii efficient finite covering geometric inequalities algorithm two rows
n10188  finite point covering ellipse optimal radius low dimensional ellipses with equal circles worst case quadrature quantization geometric covering target number equal discs ellipse thin strip
n10189  site:arxiv.org covering numbers ellipsoid finite dimension well known bounds Dumer Pinsker Allard Bolcskei balls tight metric entropy 2026
n10190  cover ellipse by congruent disks packing thin convex domains packing lower bound entropy numbers ellipsoids continuous storage linear time invariant controller coding
n10191  site:arxiv.org adaptive bit allocation deterministic Kolmogorov epsilon entropy ellipsoid axes coverings two dimension product codes worst case uniform quantization weighted ellipsoid finite rate
~~~
