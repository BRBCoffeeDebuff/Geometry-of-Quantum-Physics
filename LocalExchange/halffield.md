# 84C · A dark exit can hide a tenth of the light

[Index](README.md) · [Prior work and test design](halffield-protocol.md) · [Program](halffield.py) · [Data](halffield-data.csv) · [Mesh](halffield-mesh.csv) · [Controls](halffield-checks.csv) · [Trials](halffield-trials.csv) · [Replay](README.md#replay)

**Use a reference that cancels half the field.** Send four fifths of the light through the test arm and one fifth through a clear path. Recombine equally and look at the difference exit. An attenuator that halves the field amplitude in the test arm leaves that exit dark. A screen of clear and black stripes always sends a tenth of the original power there, however fine the stripes are.

Where does the light go? At the difference exit the stripes have **opposite field signs**. Finer stripes send energy into finer diffraction orders. A meter that samples only the original mode can read zero. Even a large finite list of modes can read zero.

![An alternating sign left at the difference exit keeps its total energy, while limited mode collection can miss it.](halffield.png)

This is the same mathematics used in binary holography. A mask can reproduce a desired field in selected modes and send the discrepancy elsewhere. It is a precise statement about what can be recovered from an optical boundary. No change in spacetime or in the speed of light is required.

## Full collection

Take a normalized scalar field $f\in L^2[0,1]$ at a pupil plane. The coordinate may also describe an ideal temporal envelope. Work in power-normalized modes and take the unused input port empty. With test transmission $b(s)$ in **amplitude**, the field at the difference exit is
$$
 d(s)=\frac{(2b(s)-1)f(s)}{\sqrt{10}} .
$$
This follows by recombining $2bf/\sqrt5$ and $f/\sqrt5$ at a balanced splitter. Thus $b=1/2$ gives zero. If $b$ takes only values 0 and 1, $\|d\|^2=1/10$ for every measurable pattern. The same lower bound holds with arbitrary phase on the open parts by the reverse triangle inequality. No independence, minimum feature size or knowledge of the open fraction is needed. The corresponding ideal single-photon probability is identical in the passive mode model. The [previous experiment](shutterpair.md) compared two modulated arms. This one supplies an independent clear reference path within each launch.

## A finite list can be exactly blind

Fix any finite sets of input modes $f_i$ and accessible output modes $g_j$ referred to the same aperture plane, allowing complex values. The only accessible part of the transmitted amplitude matrix has entries
$$
 K_{ji}=\int\overline{g_j(s)} b(s) f_i(s)\,ds .
$$
By Lyapunov's convexity theorem applied to the real and imaginary parts of the finitely many integrable products $\overline g_j f_i$, one measurable subset bisects all the integrals. Indeed the range of the atomless vector measure is convex and contains both zero and its total. The indicator of this subset as $b$ gives exactly the same $K$ as $b=1/2$. On the interval, [equal division](shutters-protocol.md) also yields finitely many cuts by splitting the positive and negative parts of each real density. This is prior mathematics.

Consequently all these complex mode measurements, including interference with fixed reference fields, can agree. In passive quantum optics the equivalence is stronger. Use orthonormal bases of the two finite spans, one pass, and vacuum in every unexcited input and loss channel. The accessible output annihilators are $K a+L e$ with $LL^\dagger=I-KK^\dagger$ by preservation of commutators. The output displacement characteristic function at $\xi$ is the input characteristic function at $K^\dagger\xi$ times
$$
 \exp[-\xi^\dagger(I-KK^\dagger)\xi/2].
$$
This follows by commuting the system and vacuum factors in the displacement. The same formula extends with an identity on an untouched reference. Equal $K$ therefore gives identical reduced channels for all input states in those modes, even entangled ones. This includes a finite set of reference settings folded into the lists. It excludes observing scattered modes, the mask environment or a return pass through the hidden modes.

A finite number of detector **outputs** is different from a finite-dimensional observed mode space. A single all-mode energy meter is already outside the no-go result. Nor can a fixed mask imitate attenuation on a complete basis.

## How much collection is enough?

Let the detector response be a positive contraction $P$ with detected fraction $\langle d,Pd\rangle$. If $P\ge\eta I$ on all possible residual fields, the fraction is at least $\eta/10$. More precisely, for $P=M_w+C$, multiplication by a bounded nonnegative sensitivity $w$ plus a positive compact operator $C$, the infimum over real binary patterns is
$$
 \inf_b\langle d,Pd\rangle=\frac1{10}\int w(s)|f(s)|^2ds .
$$
Positivity gives the lower bound. For the reverse, choose equally spaced stripes with signs $\sigma_m(s)=2\,1_{\{ms\bmod1<1/2\}}-1$. Then $\sigma_m f$ converges weakly to zero. Pairing with any test vector integrates the signs against an $L^1$ function. Approximate that function by interval steps, on each of which all complete periods cancel. Compactness gives $C(\sigma_m f)\to0$ in norm, proving the formula. In particular even an infinite set of modes with sensitivity tending to zero can have **zero worst-case margin**. For a finite-duration signal and a fixed finite frequency window, the restricted Fourier operator has a square-integrable kernel and is compact. The same difficulty applies there.

This is an ideal envelope or scalar diffraction model. Very small spatial features can require vector diffraction or evanescent fields. Rapid time modulation can exchange energy with a drive and leave the envelope regime. A real receiver needs an independently justified response on the physically allowed residual modes. Ordinary finite numerical aperture or finite bandwidth need not provide it. A calibration at the carrier alone is insufficient.

## Checks and prospective experiment

Run **python3 -B LocalExchange/halffield.py**, seed 8403, in the [replay environment](README.md#replay). Both splitter matrices act on sampled fields before Fourier analysis. Test a uniform field and a normalized $1+.4\cos(2\pi s)$ shape. For integer stripe rate $m>4$ the transmission matrix on Fourier orders −2 through 2 equals half the identity. The difference exit is invisible to orders −4 through 4 once $m>5$ for both inputs. The full power stays .1. Exact comparisons pass $10^{-9}$ on resolved complete periods.

For a flat input and sensitivity $1/(1+k^2)$ on order $k$, the analytic detected power is
$$
 \frac{.8}{\pi^2}\sum_{j>0,\ j\ {\rm odd}}\frac1{j^2(1+j^2m^2)}.
$$
The two signs have Fourier magnitudes $2/(\pi j)$ at each signed odd harmonic of the pattern. Truncating after 19999 costs less than $10^{-13}$ for $m\ge2$ by the integral tail bound. The [mesh table](halffield-mesh.csv) varies sampling separately. At rate 128 the detected fraction is about .00000502. In a broken control, sampling once per cycle turns the entire pattern into a constant on the numerical grid. A phase on the open half increases the full power to $.3-.2\cos\phi$ for half duty and a flat input.

A design with 2,000 independently prepared one-excitation inputs and a verified collection floor of .20 on the allowed modes gives binary click probability at least .020 before bias. Allow .002 aggregate adverse probability error from source faults, differential loss, reference mismatch, timing and registration. Reject that binary model for at most 22 clicks on all launches. At probability .018 the binomial lower tail is .00802 or less. A dark-port rate .001 has power above .9999. The [simulation](halffield-trials.csv) gives 5 and 45 clicks for the nearly dark and worst allowed binary rates. A receiver restricted to low orders falsely excludes a binary pattern if credited with the same floor. A phase drift of .4 radian also prevents rejection in the simulated uniform device. Until the mode coverage is independently established this is a conditional design.

**Assessment.** A reference can convert a difference in transmission law into a fixed amount of light at one exit. Discarding the fine modes can hide that entire difference. A geometric explanation must include which modes reach the meter. No new quantum prediction follows.
