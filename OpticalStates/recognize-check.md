# 39U · Verifying a small improvement and testing a field meter

[Reader](recognize.md) · [Decision](recognize-proof.md) · [Limits](recognize-rare.md) · [Protocol](recognize-protocol.md)

## 1. Finite enclosures of an infinite measurement problem

Use the first $m=42$ oscillator levels of [the pointer basis](recognize-proof.md#3-the-state-that-a-position-reading-discards). The trial calculation varies $s$ by bisection using eigenvectors of the finite block of $K=\sigma-s\rho$. The [array](recognize-basis.csv) stores one column of the approximate eigenvector matrix $U$ per row, in units of $10^{-14}$. The multiplier $s$ is in units of $10^{-12}$. The take column selects a proposed positive subspace. The [checker](recognize_cert.py) needs no eigenvalue solver and makes no assumption about the accuracy of the eigensystem.

* Use the [$\pi$ enclosure](afford-proof.md), rational powers and square roots rounded by integer squares at scale $10^{35}$ to enclose $q,w,b$ and all finite matrix entries. Truncate the lower endpoints at scale $10^{16}$, checking the upper endpoints are within two units. Thus trace norm errors from these entry approximations are at most $e_0=2m\,10^{-16}$ for the first matrix and $e_1=6m\,10^{-16}$ for the second by the sum of absolute entry errors.
* Let $\delta$ be the largest absolute row sum of $U^TU-I$. This also bounds the spectral norm of $UU^T-I$. Let $U_+$ contain the selected columns. The effect $F_0=U_+U_+^T/(1+\delta)$, zero on higher levels, is a positive contraction. Bound its vacuum probability above by $d_0$ and photon probability below by $p_0$, using $e_0,e_1$. Multiply the effect by $\min(1,d/d_0)$. This thinning is part of the feasible readout. The resulting power is at least $p_0\min(1,d/d_0)$.
* For any finite-block effect $F$, replacing $K$ by $UU^TKUU^T$ in its objective changes it by at most $\delta(2+\delta)(1+s)$. Replacing the two finite matrices by their rounded versions inside this expression adds at most $(1+\delta)^2(e_1+se_0)$. Now $0\le U^TFU\le(1+\delta)I$. Bound the objective by $1+\delta$ times the sum of the positive diagonal entries and absolute off-diagonal entries of the transformed rounded matrix $U^T K_{\rm rounded} U$. This is an upper bound even if the proposed take flags are wrong.
* The discarded high block contributes at most its photon trace $q^m(1+2mb/w)$. Only the two second-neighbor bands cross the cut. Add $2(\sigma_{m-2,m}+\sigma_{m-1,m+1})$ since every effect entry has modulus at most one. The full upper bound adds these terms, the finite estimates and $sd$. The tail allowance here is below $7\,10^{-14}$.
* For the position comparison bracket $h_d$ by consecutive multiples of $10^{-10}$. On $[0,h_d]$ with the upper endpoint rounded up, integrate the degree-99 and degree-100 Taylor bounds for $e^{-x^2/2}$ in $x^2/2$. Their signs follow from the remainder formula. Use the same bounds at the bracket endpoints and monotonicity of $h\varphi(h)$ above one. The position upper bound is below the feasible general power at **all three caps**.

The [bounds](recognize-bounds.csv) are compared with fractions before rounding for display. The widest probability bracket is less than $7\,10^{-12}$. The [resolution sweep](recognize-grid.csv) shows why a 16-level calculation would miss the specified tolerance. The finite lower construction uses an ideal measurement of the pointer. Its laboratory cost remains open.

## 2. Independent checks

Compute the pointer wave functions directly in physical position, using the product of the two Gaussian envelopes as integration weight. Evaluate the Hermite polynomials by recurrence on that grid and integrate the resulting overlaps over the latent quadrature under both input densities. The [two-dimensional Gauss–Hermite check](recognize-check.csv) uses 12 to 192 nodes on each axis. The largest error in the first fourteen levels is below $4\,10^{-15}$ at 192 nodes. At 12 it exceeds 0.007. Independent adaptive integration of the conditional probability of either extreme position against the photon quadrature density agrees with the position formula within $10^{-13}$ for all three false-alarm caps. The discarded Gaussian tail beyond 15 standard deviations contributes less than $10^{-46}$.

Run in a disposable copy with the [pinned environment](README.md#replay), Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8.

~~~sh
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg
python3 -B OpticalStates/recognize.py
python3 -B OpticalStates/recognize_plot.py
~~~

The [solver](recognize.py) and [plot](recognize_plot.py) use no random samples. Seven tables and one figure reproduced byte for byte. The rational checker also runs independently from the stored trial.

## 3. A prospective instrument test

The simpler laboratory test challenges the omission of pointer noise. It avoids requiring synthesis of the 42-level readout. Prepare the same phase-referenced line and pointer as [39T](matched-check.md), now using randomized vacuum and single-photon inputs in the specified mode. Measure position after the gate. On separate calibration records determine the vacuum mean and total standard deviation. Apply the fixed two-sided threshold 3.8905918864 in those units to fresh trials. The false-alarm probability in the ideal model is 0.0001. The predicted photon probability is 0.00115146. If pointer noise were omitted, with its own vacuum normalization, it would be 0.00134021.

For one preassigned comparison use two million independent photon launches and two million fresh vacuum launches. At most 2,491 photon hits rejects the ideal sharp quadrature prediction against the finite pointer. More rejects the finite pointer against the sharp case. With absolute systematic uncertainty no greater than $10^{-5}$ on either hit probability, the two binomial errors are below 0.00047. [Calculation](recognize-test.csv). Also check the vacuum count against a two-sided 99% exact binomial interval for compatibility with 0.0001 allowing $10^{-5}$ bias. Treat failure as a failed calibration for this comparison. The union bound gives an overall error below 0.011 for either specified model. A value inconsistent with both simple predictions calls for a model audit.

Include mode mismatch, bandwidth, out-of-gate response, loss, timing, pulse contamination, charging and recovery, dark events and monitor errors in the uncertainty budget. The threshold must be frozen using independent records whose precision supports that budget. Any ambiguous trials must be included with worst-case assignments. With 20% unaccounted loss even the ideal single-photon premise fails. [Loss control](recognize-data.csv). The stated calibration precision is a condition on the proposal, with no evidence yet that a bench can reach it. This is one pointer and a yes/no electronic decision. There are no two-counter coincidences in this readout.

The same classical probability law for the latent quadrature followed by noisy translation reproduces every position statistic. For a deterministic classical displacement the two tails instead come from a shifted Gaussian. A classical model that assumes the photon quadrature law would have to justify it from independent inputs. These predictions use ordinary quantum mechanics. None demonstrates a new transfer rule.
