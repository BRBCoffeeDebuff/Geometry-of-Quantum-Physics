# 74U · Can a shutter rule out every timer that only reacts to its own intensity until the first report?

1 January 2027 UTC · [Source f152cddd](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f152cddda412f058d6b3c1ce579f9ed55078b923) · [Plan](../RESEARCH_PLAN.md)

## Credit and scope

Hold the input of an illuminated station fixed, with intensity one half in normalized units. Form a random pair from $n$ stations. Either transmit both, or block one arm downstream and dump the intercepted signal. Read **every station**. Can the change in the probability of any report by itself disprove the response model, even granting arbitrary shared randomness, background reports and instantaneous suppression after the first commitment?

* [Fontana, Luciano & Semeraro, Corollary 3.3](https://arxiv.org/pdf/1906.06164#page=12), [Mathematical Finance](https://doi.org/10.1111/mafi.12285), and [Fontana & Semeraro, Eqs. (3.2)–(3.3)](https://arxiv.org/pdf/2101.07693#page=13), [J. Stat. Plann. Inference](https://doi.org/10.1016/j.jspi.2022.11.005), already give the exact sharp lower pair correlation of exchangeable bits at fixed mean. Uniform random relabeling is enough. The half-input triangle also has a [standard anticorrelation bound](stopdelay-protocol.md). No originality claimed for the probabilistic inequality. The application requires translating silence with one shutter into a constraint on silence with two paths open, even if a station can respond to an empty input.
* [Trimodal race inequalities, §2](https://pmc.ncbi.nlm.nih.gov/articles/PMC5504196/) and [Testing trisensory interactions, L2](https://doi.org/10.1016/j.jmp.2021.102513) compare observed latencies with context-independent potential responses. Our manipulation is optical loss, with many possible pairs and a single deadline. [Detector-independent verification of quantum light](https://pmc.ncbi.nlm.nih.gov/articles/PMC5894853/) uses multiplexed correlations. [Jennewein, Barbieri & White, Eqs. (2)–(3)](https://arxiv.org/pdf/1012.1868#page=3), [J. Modern Optics](https://doi.org/10.1080/09500340.2010.546894), supply ordinary bucket detection with inefficiency. See [74R](stopdelay-protocol.md) for earlier single-photon anticorrelation work.
* Began by screening how a complete seed log restricts [74T](endpoints.md). The shutter comparison removes that requirement. Looked for equivalents under choice, race inequalities, event unions, finite exchangeability, nonclassicality and optical shutters. Followed the source of the correlation formula and later uses. Selected articles or abstracts only. No priority inference.

## Design

1. Retain only the assumption of one pre-existing local history per station for either dark or half illumination, independent of partner, blocked-arm location and choice of trial type, conditional on the common seed. No information can pass between these stations until a mark is permanent. Check unequal response functions, simultaneous triggers, arbitrary correlations, misses, activity when dark, instantaneous veto, a common pair tag and ordinary coherent light. Keep a common gate and forbid global normalization after the shutter.
2. Seek a sharp bound using one and two illuminated arms. Check small cases by enumerating all off/on tables and by linear programming, then independent simulations for 3, 4 and 8 stations. Compare ideal, contaminated and low efficiency one-excitation sources with a coherent input of mean one. At least 100,000 draws per case, absolute rate tolerance .007. Seed 74021. No estimates of setting independence from output counts alone.
3. Sole prospective comparison with three stations, two-open minus one-open any-report frequency, randomized independent inputs, 8,192 launches per condition, .005 absolute bias budget per frequency, one-sided Hoeffding .001 and 20,000 synthetic experiments. Keep all gates. Use 2% vacuum, 97% one and 1% two in one equal-mode source with efficiency .95, dark probability .0005 per station and a separate .60 efficiency control. Predict zero, exactly one and multiple reports and the local marginal of the untouched arm. Other station counts and detector models are diagnostics.

## Search log

~~~text
quantum sharp measurement shared classical randomness conditional instrument rank one extremal observable decomposition deterministic postprocessing projective measurements
distributed timers conditional independence shared seed competing risks independent censoring winner invariance subset race distribution Luce hazard rate
independent race models invariant joint choice probability and response time selective influence context invariance Luce temporal choice axioms
quantum measurement conditional independence detection time shared randomness coincidence anticorrelation single photon local models detectors contextuality
independent local threshold detection classical light Poisson anticorrelation independent detectors first click wave function threshold normalized
shared randomness instrument extremality projective POVM conditional seed randomness generation single trusted measurement projective extremal no information
site:arxiv.org rank one POVM joint measurability smearing Pellonpaa subsequent extremal observable sharp quantum
race models inequalities independent race architecture simultaneous active stopping response time survivor interaction signatures redundant signals
independent race survivor multiplicative equality identifiable competing risks response time choice probability pairs subsets Luce distributions context independent
device independent conditional on shared randomness quantum PVM detection loophole single photons delayed veto minimum interval joint measurement
single photon coincidence interferometer local detection classical independent clocks dead time Bernoulli half input beamsplitter Grangier bounds
independent random utilities pair choices timing invariant joint distribution winner response time distribution race model tests attention
independent competing risks minimum distribution bound probability near ties censoring lower probability guard interval couple shared variables
Miller race model inequality trimodal bimodal unimodal response times sum ratios probability union three signals sharp bounds Colonius Diederich Boole
multisensory race model inequality trimodal reaction time all pairs unimodal context invariance upper bound conjunction probability triangle clique
random set hitting probability functional Choquet finite coverage functions probability union sets inequalities hypergeometric average Bernoulli
exchangeable binary trials exchangeable finite hypergeometric extremal union probability subsets k sharp bounds Bernoulli maximum hit
Boole 3 events sum pairwise union probabilities minus marginals cut polytope clique inequality anticorrelation pentagon
Klyachko single photon noncontextuality blocked arms local detector anticorrelation triple triangle time response counterfactual
quantum single photon three path blocking which way measurement Sorkin inequality no third order interference detectors shutters time local threshold
classical single photon wave model detection with threshold losses changing number of arms efficiency antibunching multiplex click counting Sperling
photon coincidence anticorrelation local model radiation 3 beams detector blocking one arm classical efficiency Bell independent time exclusive
finite exchangeability de Finetti sampling without replacement binary finite de Finetti Diaconis Freedman proposition hypergeometric
random utility attention discrete choice no purchase option probability union regularity inequalities alternative sets menu submodular conditional
correlation gap monotone submodular functions coverage functions rank one matroid probability at least one balanced distribution n
single photon nonlocality three detectors 2/3 efficiency anticorrelation one particle path blocked no click model postselection
rank 1 alternatives quantum optics Glauber no-click probability matrix multiplexing click counting loss balanced splitting variable efficiency 2026
finite exchangeable Bernoulli minimum correlation lower bound floor np integer support extremal probability proposition rho distribution
site:arxiv.org exchangeable Bernoulli distributions minimal pairwise correlation proposition extremal sums Fontana Semeraro convex order
"Trimodal Race Model Inequalities" bimodal sum upper bound single double Boole inequalities subsequent developments DOI
"multisensory" "race model" "Boole" inequalities context invariance response time triangle trimodal upper bound 2025
site:arxiv.org single photon multiplex detection click probability attenuated loss no click on off sperling detector photon counting
site:arxiv.org contextuality loophole single photon three detectors loss local threshold presence absence blocking one path local information
site:arxiv.org finite exchangeable Bernoulli vectors sharp lower bound pairwise correlation sum minimal convex order 2026 extremal
"Exchangeable Bernoulli distributions" high dimensional simulation Fontana JSPI doi 2023 lower bound correlation
site:arxiv.org "exchangeable Bernoulli" convex order minimal sum extremal Fontana 2025 follow up citations
"Detection of nonclassical light" bucket detector 1012.1868 DOI
"Luce" independent race models choice response time doi
"Model risk in credit risk" Proposition Bernoulli correlations Fontana Luciano Semeraro theorem 2019 equation
"Model risk in credit risk" Fontana equicorrelation exchangeable 2026 sharp bounds tail follow up citations
dark counts classical light detector nonclassicality inequalities unbalanced click statistics subbinomial independent noise spatial multiplexing
"racing" context independent trisensory inequality Boole sharp probabilities union complete triangle pairs anticorrelation noncontextual 2026
~~~
