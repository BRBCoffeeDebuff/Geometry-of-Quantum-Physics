# 31N · Can a ray leave in the direction a dipole would miss?

[Research record](README.md) · [Proof and detector assumptions](cone-proof.md) · [Existing results and frozen test](cone-protocol.md)

Vibrate a charge horizontally. An observer directly along the vibration sees no sideways motion. This is why a simple electric dipole sends no radiation in that direction. An actual electron scattering high-energy light has a small but nonzero intensity there. Its motion and its interaction with the light matter.

The [two angles of a collision](recoil.md) tell us its energy balance. They do not predict how frequently any direction occurs. We tried to close that gap by projecting the electric field onto the plane transverse to each outgoing ray. It gives a useful low-energy picture. At higher energy, even allowing for recoil, that picture leaves the dark direction empty.

![Three models have the same total intensity in the first setting. The fitted rule gives much less light in the perpendicular channel than the electron and mixed waves.](cone.png)

## How to tell two identical brightness patterns apart

Send the beam forward. Randomly switch its electric field between horizontal and vertical. Collect rays in a small cone pointing horizontally to the right. The input beam and each outgoing ray define a plane. Measure whether the outgoing field is polarized in that plane or perpendicular to it.

Give a wave model freedom to change the brightness along both axes while preserving them separately. We can tune it to match the electron's brightness pattern at **every angle**. The two models then predict the same share of the complete records for the horizontal input, 4.37% in our example.

Keep the horizontal input label and also require the perpendicular output. As a share of **all** complete records, the fitted rule now gives **0.49%** and the electron calculation **2.22%**. The first rule has little incoming perpendicular field available. The electron can put intensity into that output even when none arrived along that axis. The calculation includes a 3° viewing cone, a small input impurity and simulated analyzer errors. All misses enter the exposure check.

## What this rules out

Under the [specified calibration limits](cone-proof.md#3-a-cone-with-an-unknown-response), the distinction survives arbitrary variation of the detector sensitivity across the cone shared between settings. A poorly calibrated analyzer can erase it. The table and figure are predictions and simulations. No new measurement was made.

**The most useful failure** came from letting ordinary waves mix the two polarizations. Four incoherent contributions then reproduce both readings exactly, once given the extra intensity from the electron formula. This fits a known result and has no independent reason for the required weights. It also needs a separate rule for counts. The familiar electron calculation gives more predictions from a single specified interaction.

**Decision.** Keep the dipole picture for explaining the low-energy limit. Drop it as a complete geometric law for scattering. Keep the distinction between observers who record only direction and those who record polarization as well. The next question is how much the surface could learn even with every polarization setting available.
