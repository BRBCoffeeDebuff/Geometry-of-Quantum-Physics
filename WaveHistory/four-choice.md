# 27N · Fixed decision after the analytic design search

28 December 2026 UTC · [Preliminary protocol 8c88be1](four-protocol.md) · [Candidate designs](four-search.csv) · [Numerical knot values](four-knots.csv) · [Deterministic search](four_design.py)

On the theoretical 95% law the original triangle has negative margin. A four-interval search gives only a constant. On the eight-interval mesh the optimum found rises at slope $2/3$ and then falls at slope $-2(\sqrt2-1)/3$ to the last knot at four. Finer grids buy less than 0.006 extra margin. Choose to continue the declining line to zero. This loses less than 0.00008 of the eight-interval margin and discards the tail plateau. The two slopes suggest a direct identity between the two shorter and the two longer projections. Numerical optimization is an aid to design. No inference will depend on a numerical global optimum.

Fix $s=1.5$, $k=\sqrt2-1$, $r=|\hat X|/s$ and $h=(\min(r,\sqrt2-k r))_+$. Use the same score in every illustration. The predicted ideal cap is $1/\sqrt2$. For angular errors $d=0.001$ and readout errors $\epsilon=0.01$, use the conservative ceiling

$$
C=\frac1{\sqrt2}+\frac{\epsilon+d R_*}{s},\qquad
R_*=\frac{(2+\sqrt2)s+\epsilon}{\sin(\pi/4-d)} .
$$

Verify the large-radius case using the separation of a pair of nominally orthogonal axes in any triple. If the proof fails, withdraw this decision. Otherwise use $A(h-C)$ on every launch with the tag defined in [27L](shadow-test.md). Missing scores are zero and all tags stay in the denominator. Reject only if the mean is larger than $0.0015+\sqrt{\log(100)/(2n)}$. One synthetic primary run at 95% survival. Preserve every unsuccessful control, including a phase leak. The other designs and survival settings carry no inferential claims.

Additional screening for the specific four-projection identity and its use with this score returned geometric background and precession tests. No matching calibrated comparison was found. These were searches for an application of elementary identities.

~~~text
m2988  Wigner positivity inequality homodyne four quadrature projections 45 degree single photon octagon classical probability root two absolute projections oscillator quantum
m2989  octagonal norm identity four projections sum two smallest angles half 45 degrees sine cosine silver ratio L1 phase space norm
m2990  harmonic oscillator test nonclassicality four phase-space projections Wigner "angle" absolute value linearly decreasing score number one triangular
m2991  classical bound "four" precession protocol quantum harmonic oscillator absolute values score 45 degrees Wigner negativity Fock states balanced homodyne
m2992  equal spaced 4 directions plane absolute projections signed sum largest half smallest half identity regular octagon norms geometry 45 degrees
m2993  four quadrature marginals phase space positivity Fock "Wigner" four quadratures tomography optical quantum inequality positive classical oscillator homodyne nonclassicality absolute values 2026
~~~
