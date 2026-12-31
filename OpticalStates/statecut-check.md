# Four-setting calculation and a registered score

[Reader](statecut.md) · [Proof](statecut-proof.md) · [Frozen design](statecut-design.md)

Run under the [replay environment](README.md#replay) from OpticalStates.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B statecut.py
OPENBLAS_NUM_THREADS=1 python3 -B statecut_plot.py
~~~

[32 events](statecut-events.csv) · [Scores](statecut-data.csv) · [Power](statecut-power.csv) · [Axis errors](statecut-angles.csv)

Independent assembly from tensor products of projectors gives spectrum $0,0,0,0,13,60,60,134$ within $10^{-9}$. Direct planar rates give both predicted scores. The axis control includes seed 5013. Four tables and a figure reproduced byte for byte.

## A conditional proposal

Use the [registered randomized score](statecut-design.md) with a fixed known phase, three local qubits and private choice after preparation. Given a scheduled launch the probability of a mark, with ideal measurements and complete records, is $(47+H)/223$. Assigning every incomplete record a mark can only increase this over a completion. Do not discard any launch. Check for cross-talk, drift, duplicates, mode leakage, setting-dependent timing and remote-setting dependence in complete local records including misses.

Assume the calibration guarantees a downward error of at most 0.0005 per trial. Then, even with source memory provided each conditional preparation precedes the fresh draw, the mark probability under the quantum null is at least $47/223-0.0005$. The [conditional binomial argument](triadtrial-proof.md) gives the preregistered lower-tail test. At 250,000 launches reject at **52,208 marks or fewer**, tail probability 0.039753. Allow 0.01 additional risk of an invalid calibration. There is one confirmatory comparison. For the right-angle alternative ideal marks occur at 0.206744 and calculated power is 0.9950. Independent missing records above about 0.1324% erode power below 90%. The optimum is a separate illustration.

For trusted binary projective axes, angular error at most $h$ at each site changes any bounded mark probability by at most $3\sin(h/2)$ by telescoping the three local measurements. An error of 0.0003 rad per site consumes about 0.00045. One sufficient but expensive independent check under stable projective devices uses known positive eigenstates of each of the six axes. Require zero wrong outcomes or misses in at least $\lceil\log(0.01/6)/\log(1-\sin^2(0.00015))\rceil$ trials per axis, about 285 million each. Reserve the rest for randomization errors. This example assumes independent references and no additional measurement imperfections. More general devices require trusted process calibration and a joint error budget. A common 0.01-radian rotation of the nominal $X$ axes relative to $Z$ already violates the chosen floor for some quantum states. Miscalibration can mimic a violation.

No experimental data are available. A rejection would challenge the specific trusted measurement and state model. Without a physical implementation of the geometric alternative, the comparison is mainly a mathematical diagnostic.
