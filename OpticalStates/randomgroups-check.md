# A randomized optical test against the neighbor split

[Reader](randomgroups.md) · [Prior work and protocol](randomgroups-protocol.md) · [Proof](randomgroups-proof.md)

## Test design

Send one calibrated path excitation of target energy $E=b\omega$, at known angular frequency $\omega$ and phase conversion $b$. Randomize the path pair, input, setting and subset exactly as in the proof. Use a balanced pair mixer for the two real coherent preparations and matching projections. Over physical duration $T$ the additional Hamiltonian for subset $S$ is $-bq\sum_{l\in S}H_l/(TE)$ in the stated convention. Calibrate independently on known local levels. Confirm control is confined to the selected receivers, the stored total is conserved and the uniform mean cap holds. Check preparation, path phases, baseline, unintended timing or label leakage and completeness. Count loss, dark events causing a wrong outcome, multiple or missing results and unresolved returns as failures. A complementary mask uses a fresh start. A [coherent local clock](phasewitness-check.md) is a separate apparatus, here addressing the selected input body alone.

For the specific stationary alternative in [46Z](phasewitness-proof.md) take 49 paths with ideal end labels. Every interior label retains $1-r$ with $r=.2d/(d-2)$ and places $r/2$ on each neighbor. Use a fixed tag recovery that returns a pure optical label and the same blank environment for every tag. This is an allowed idealized decoder, with no assumed energy constraint on recovery. Given the two labels, let $m$ count their adjacent transfers crossing the cut, from zero to four. The two phase deviations have opposite signs after correction. Both shifted settings give $\sin^2(qrm/4)$ failure on either balanced input and zero on basis inputs. Including the baseline gives $\sin^2(qrm/4)/3$. This follows equally from a quantum two-path state or the normalized intensity of a classical coherent pair. A binary readout needs its own probability rule.

| Selected test | Predicted miss | Starts | Reject ideal at failures |
|---|---:|---:|---:|
| 24 versus 25 | .01072635 | 925 | 3 |
| One versus 48 | .00892468 | 1,117 | 3 |
| Coherent clock on intended body | .02549483 | 309 | 2 |

The ideal rate is zero. Each row is a separate experiment. At or above the cutoff reject the ideal, below it reject only the specified alternative. The [exact binomial errors](randomgroups-test.csv) are below $.01/3$ each way in each row with independent trials and .0002 combined absolute probability bias per model. This gives .01 family risk per direction. Calibration is an assumption. No physical data.

With exact cap one and $M\ge .2$, the pooled optical guarantee is only .00005458 for stationary devices and about $1.35\,10^{-8}$ for arbitrary conserved motion. Neither clears twice the bias. The direct clock floor .004401 does. More demanding controls can therefore change the experimental conclusion. These tests cohere with ordinary quantum predictions.

## Reproduction

[Code](randomgroups.py) · [Figure](randomgroups_plot.py) · [Environment](README.md#replay), Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/randomgroups.py
python3 -B OpticalStates/randomgroups_plot.py
~~~

* [Results](randomgroups-data.csv) use exact integer counts of remaining assignments for each ordered pair and each placement of its neighbors. A separate [exhaustive operator simulation](randomgroups-checks.csv) through held-out seven paths gives maximum combined error below $2.3\,10^{-16}$. No sampled masks contribute to the reported means.
* [Moving controls](randomgroups-moving.csv) use seed 4701, two fixed segments with random local eigenbases, three to seven levels, including zero and high energy. Apply the block-diagonal recovery to four input states, ignore the environment and project onto the target. Compare full exponentiation with spectral propagation and the sector bounds at $10^{-9}$. Reversing segment order changes an active probability by up to .2144. The finite segments define the motion exactly. These artificial examples do not determine an experimental noise distribution.
