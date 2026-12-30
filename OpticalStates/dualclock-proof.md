# A nine-tone, two-gate width certificate

[Reader](dualclock.md) · [Checks](dualclock-check.md) · [Literature and protocol](dualclock-protocol.md)

Use precisely the single-source [53P hypotheses and notation](gateclock-proof.md). The target is the [integer table](gateclock-target.csv) normalized once over both paths. Every output part after fixing unobserved final energies has support in a consecutive window of width at most $d$. Mixtures preserve this statement. Conversely a decomposition with that property can be realized for this input, using the explicit energy-preserving construction there.

### Four levels cannot work

Set $w=(2,6,33,10,1,10,33,6,2)$. The real symmetric matrix $M$ has diagonal $w$, first off-diagonals 2, second off-diagonals 4 and all other entries zero. Every contiguous four-by-four block is positive definite. The [integer leading minors](dualclock-minors.csv) have smallest full determinant 4. Subwindows inherit positivity. For each allowed redirected part $z$ therefore $z^\dagger Mz\ge0$. Summing gives
$$\sum_j w_j p_j +4C_1+8C_2\ge0.$$
Only sums of coherences enter, including for complex waves. Fixed passive filtering that restricts all readings to the same nine tones leaves the argument valid even if some incidents are lost, provided the resulting unnormalized intensities are used on both settings.

Use one time gate $g=(1-(\cos\theta+2\cos 2\theta)/3)/2$, a convex average of the original gates and hence between zero and one. The inequality reads
$$
\Delta=\frac{S_1+2S_2}{3}-\sum_j \frac{w_j+12}{24}p_j\le0 .
$$
It involves a shaped time reading and a **separate spectral measurement**. No path normalization is needed. Direct integer substitution gives the pure target
$$\Delta=\frac{8609205049}{5990687456100}=.00143709801455\ldots>0.$$
Hence even a driver spread over four consecutive energies cannot reproduce these observations. The test excludes mixtures of such windows at arbitrary energy offsets. It does not count the number of nonzero energies in a nonconsecutive support.

### Five levels suffice

Write $a,b,c$ for the positive magnitudes of the normalized redirected amplitudes at indices $2,3,4$. The spectrum is symmetric. Keep all redirected tones outside the central five as incoherent singletons. Use all straight tones as singletons. For the central five use the four real arrays
$$(-i a,-j b,c,-j b,-i a),\qquad i,j\in\{-1,1\}$$
where $i,j$ are ordinary signs. Multiply each by the square root of $(1+i u)(1+j t)/4$. The sum of outer products has the required diagonal for any $u,t\in[-1,1]$. Its first two cosine moments are
$$C_1=-2bt(c-au),\qquad C_2=b^2-2acu.$$
Use the desired values to set $u=(b^2-C_2)/(2ac)$ and then $t=-C_1/[2b(c-au)]$. These numbers are rational since all products are normalized integer products. They are approximately .869443 and .950756. The [exact parameter table](dualclock-parameters.csv) and [construction](dualclock.py) verify both are in $(0,1)$ and every required equality. No phase alignment across parts is used. The 53P energy-block construction realizes the ensemble from a clock with width five.

Thus the minimum width for the two specified gates and spectrum is exactly **five**. It is also five for the shaped gate plus the specified spectrum. The construction predicts $C_3=2ab\,ut$ while the pure wave has a negative third cosine. The two measurements cannot identify the full wave. We have not bounded every five-level fit to a third reading.
