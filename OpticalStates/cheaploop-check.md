# Speed, spectral resolution and the failure of simple repetition

[Reader](cheaploop.md) · [Proof](cheaploop-proof.md) · [Literature and protocol](cheaploop-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B cheaploop.py
OPENBLAS_NUM_THREADS=1 python3 -B cheaploop_plot.py
~~~

[Finite candidates](cheaploop-data.csv). Truncate the positive harmonics of $K$ at the indicated integer cutoff, with $\lambda=8/\mathrm{cutoff}$. Use the symmetric cosine series, normalize by the truncated value at zero and tune the angle scale for the requested mean transfer. This is a design step. The output is propagated as the actual two-component wave. Doubling the quadrature from 8 to 16 times the cutoff changed the mean or the sheet price by at most $1.2\times10^{-16}$. The spectral derivative square agreed with the angle calculation within $2.8\times10^{-14}$ relative error. The cutoff counts **angle harmonics**, not a strict bandwidth of the exponential wave. The .90 target at cutoff 64 failed the chosen bracket up to the endpoint test at scale $\pi/2$ (endpoint transfer .85170). [Failure and precision table](cheaploop-limits.csv). This is not a proof that no other angle at that cutoff works.

[Direct check](cheaploop-check.csv). Integrate the two coupled real wave equations with the prescribed angular velocity via DOP853, without using the transfer target. Integrate the pairwise chord kernel with its removable diagonal equal to speed squared. The largest wave or energy discrepancy against the Fourier calculation is below $7\times10^{-15}$ against $10^{-9}$. The [time display](cheaploop-time.csv) resolves the short region next to the endpoint on a logarithmic axis.

[Scalar Green calculation](cheaploop-scalar.csv). Evaluate the infinite scalar comparison separately with digamma and trigamma functions. The truncated asymptotic expression can be **above** an attained price at moderate speed. For $p=.5,B\simeq5$ it gives .03711, while the actual example costs .02934. At $\mu=160$ the scalar comparison and the asymptotic value agree within .11% in that case. The very large dimensionless speeds there are mathematical limits. Only the proof controls the continuum asymptote. The three-target finite lower values use 121 trial multipliers in (1), with floating-point quadrature and root finding, not interval certification.

[Broken control](cheaploop-fast.csv). Use angle $\sin(k\theta)$ for integer $k$. It keeps transfer $(1-J_0(2))/2=.388055$ to the shown precision and multiplies the cost by $k$, as follows by Fourier index rescaling. Getting faster alone is insufficient.

### Physical precision example

A 1 ms gate with $B=5$ means root mean square column speed about $31{,}416$ per second. A cutoff of 65,536 on the angle requires harmonics up to 65.536 MHz in this example. No assumption guarantees the laboratory can implement it. Independently measure the time-resolved column with a phase reference, verify the endpoint, flat incident flux, response, sidebands and lost light, and bound the unsampled slope contribution. In the ideal closed-loop model a measured transfer $.500\pm.005$ and speed at most $5.05$ require a sheet price at least approximately .02584. A reported price .024 with total uncertainty .001 would contradict those joint inputs. An unverified endpoint or uncontrolled high frequencies invalidate the comparison. No sample count or empirical claim is attached to these assumed precision bounds.
