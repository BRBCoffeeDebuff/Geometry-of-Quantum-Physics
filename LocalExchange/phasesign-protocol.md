# 92D · Can one threshold count and a sign guess exclude a mixture of laser pulses?

2 January 2027 UTC · [Source ff2091c2](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ff2091c2808c6b231b7cded26af1739ec4101451) · [Plan](../RESEARCH_PLAN.md)

## What click rate buys a given phase accuracy?

At the last input randomly measure one inclusive click or apply a trusted fair choice of phase zero versus $\pi$ to **every mode of that input**. Try to guess the choice with arbitrary receiver and retained reference. Can two rates exclude every nonnegative mixture of coherent states in the shifted input? Test even when the reference purifies that marginal. Compare a delocalized photon, a laser of matched monitor brightness, and a dephased preparation. No blank-response adjustment from [92C](latemonitor.md) will justify a faulty phase switch. Verify separately that the only influence of the bit is the intended phase.

* [Nair et al., PRA 86, 022306, Theorems 1 and 5, Eqs. (44)–(48)](https://arxiv.org/pdf/1206.0673#page=8) treat the phase decision, mean energy and classical signal-idler mixtures. [All-Gaussian discrimination, Eq. (1)](https://arxiv.org/pdf/2510.20096#page=1) compares probes to coherent binary modulation. [Bohmann and Agudelo, Eqs. (5)–(6)](https://arxiv.org/pdf/1909.10534#page=3) give the phase-space inequality between Wigner and Husimi functions. At the origin Eq. (6) is exactly the single-mode classical parity bound in terms of the squared vacuum probability. [Experimental follow-up, Eqs. (1)–(2) and Fig. 1](https://arxiv.org/pdf/2010.00259#page=2) reconstructed distributions with homodyne readout. Treat these inequalities as prior work.
* The intended combination uses a lower efficiency bound for a single threshold monitor on the shifted arm, a random later choice, arbitrary reference and a sign score instead of reconstructing either distribution. [39F](../OpticalStates/poisson.md) used calibrated responses to photon numbers and a three-photon flag. [60O](idler.md) shows why conditioning on a reference requires care. Searches include later uses of the phase and classicality criteria, experimental papers, preprints and indexed abstracts. I found no verified exact match. This establishes neither priority nor feasibility.

## Prospective design

Use an independent choice after the preparation, routing either to a monitor with independently verified efficiency at least .80 on every shifted mode, or to a balanced mixer with the reference after a fresh private sign choice. Let $C$ be the monitor click probability and $P$ the fraction of correct guesses. Randomize ambiguous answers fairly, including no click and doubles. Never condition on a successful gate. Exclude every coherent mixture if a one-sided lower $P$ exceeds the derived ceiling at an upper $C$. Use two million trials per arm, one-sided exact .0025 binomial limits for each, .001 adverse shift on each probability and no optional cuts. Charge logging failures, known dead gates and out-of-window events adversely. Calibration includes timing, sign leakage, other inputs, saturation, background and losses. The unit of analysis is a complete independent launch.

Primary simulation at shifted fraction .43. An input in one incident wave contains zero, one or two quanta with probabilities .005, .994 and .001. Use visibility .998 and detector efficiency .98 at each reading port, dark probability $10^{-5}$ per gate and monitor efficiency .8. Model the two-quantum case by two independent port assignments after the same one-particle transformation. Use one response window per launch, with recovery before the next, tally all gates and report losses separately. Test deliberately missed modes, a second efficiency, bright outliers, the low-occupation setting .01 from 92C and visibility loss. Verify coherent-state state-vector discrimination independently of the analytic bound. Seed 92004, tolerance $10^{-8}$. These are sensitivity checks. No expectation of a departure from conventional optics.

## Search log

~~~text
site:arxiv.org quantum phase discrimination advantage coherent state classical bound vacuum probability binary phase shift keying single photon Nair phase nonclassicality witness
site:arxiv.org nonclassicality witness via phase discrimination BPSK discrimination coherent state energy constrained optimal quantum probe coherent illumination binary phase shift
site:arxiv.org semi device independent nonclassical light certification energy threshold coherent states phase discrimination coherent classical signals thermal variable intensity click probability single photon interference vacuum test
site:arxiv.org certify nonclassical photon statistics phase encoding optical state discrimination parity photon number optical threshold coherence fringe visibility nonclassicality witness coherent advantage
site:arxiv.org energy-constrained discrimination binary classical states mixture coherent discrimination phase flips detector vacuum nonclassicality witness quantum signal discrimination phase modulation Nair Theorem 5 phase discrimination BPSK
site:arxiv.org nonclassicality witness phase shift discrimination task coherent states probability minimum error phase estimation coherent mixtures energy vacuum threshold QPSK binary quantum reading Nair 2025
site:arxiv.org measurement device independent nonclassicality coherence witness probe light single-photon vacuum and one nonclassicality entanglement phase guessing game coherent states prepare and measure linear optics energy constraint
site:arxiv.org threshold no-click probability binary symmetric phase discrimination one photon delocalized quantum reading single photon coherent states π-shift alphabet discrimination equal on off detection efficiency
"coherent states" nonclassicality "phase discrimination" probe states classical states mixture binary phase energy constraint coherent states quantum reading minimum error Nair Jensen
site:arxiv.org phase discrimination "no-click" optimal phase coherent binary classical states vacuum overlap Jensen Helstrom measurement efficiency no-click probability
site:arxiv.org parity no-click probability bound vacuum positive Glauber Sudarshan P function Klyshko parity Wigner coherent nonclassicality inequality photon statistics vacuum Jensen no click
site:arxiv.org nonclassicality Wigner Q function vacuum probability squared Bohmann Agudelo phase space distributions parity inequalities
site:arxiv.org Wigner function Husimi function nonclassicality inequality Bohmann multimode Wigner Husimi Jensen bound ordered s quasiprobabilities 2025 applications
"Phase-Space Inequalities Beyond Negativities" DOI "Experimental certification of nonclassicality via phase-space inequalities" photon number
~~~
