# Related work: where this structure stands

[한국어](RELATED_WORK.md)

This maps each stage of the structure (1 obvious reactions → 2 isolated parallel lenses → 3 bridge → 4 filter → 5 tone layer → 6 pick) to prior work: what it shares and where it differs. Only references checked against the original source (arXiv, ACL Anthology, publisher pages) during the project are listed. Numbers are as reported, with the judge (human or LLM) stated.

## At a glance

| Stage | Closest prior work | Shared | Different |
|---|---|---|---|
| 1 Obvious reactions | Jentzsch & Kersting 2023; Tikhonov & Shtykovskiy 2024 | LLM humor collapses onto the same answers | The obvious answers are **written down explicitly first** and used as an avoid-list downstream |
| 2 Parallel lenses | Meincke et al. 2024; Zhong et al. 2024 (CLoT); Dubey 2025 | Generate broadly, then select | Each lens runs in a **separate session that cannot see the others**, not as a chain of thought inside one conversation |
| 3 Bridge | Suls 1972; Liu et al. 2026 | Humor arises where two mismatched frames resolve at one point | Turned from an explanation into a **working stage**: join ideas from two different lenses at one point |
| 4 Filter | Paech et al. 2025 (Antislop) | Block repeated AI-typical phrasing | Character-bigram overlap with the obvious reactions plus an ending regex; no access to model internals |
| 5 Tone layer | Reinhart et al. 2025; Chakrabarty et al. 2025 | LLM style differs systematically from human style | Idea (memo) and wording (sentence) are **separated into stages**; wording is written for the first time at the end (J3) |
| 6 Pick | Zhang et al. 2024; Tikhonov & Shtykovskiy 2024 | Generate many, then pick | The model picks, but the only ground truth is blind human votes |
| Whole structure | Park et al. 2026 (K-Humor); Šuppa et al. 2026 | Humor generation split into stages or roles | Stages come from **one person's sense of humor**, and conditions P, K, J, J2, J3 add one layer at a time to isolate effects |

## By stage

### 1 Obvious reactions
- **Jentzsch & Kersting (2023)**, ChatGPT is fun, but it is not funny! Humor is still challenging Large Language Models. WASSA 2023, pp. 325–340. https://aclanthology.org/2023.wassa-1.29 — over 90% of 1,008 generated jokes were variants of the same 25.
- **Tikhonov & Shtykovskiy (2024)**, Humor Mechanics: Advancing Humor Generation with Multistep Reasoning. ICCC 2024. https://arxiv.org/abs/2405.07280 — multistep generation cut "heard it before" jokes from 27% to 18% (human raters); the funniness gain (2.56 vs 2.72) was weak by the authors' own account (p = 6.89%).

### 2 Parallel lenses
- **Meincke, Mollick, Terwiesch (2024)**, Prompting Diverse Ideas: Increasing AI Idea Variance. https://arxiv.org/abs/2402.01727 — GPT-4 idea pools were less diverse than human pools; chain-of-thought prompting was the most diverse (product ideas).
- **Zhong et al. (2024)**, Let's Think Outside the Box: Exploring Leap-of-Thought in Large Language Models with Creative Humor Generation (CLoT). CVPR 2024, pp. 13246–13257. https://arxiv.org/abs/2312.02439 — trains on Oogiri data with random-noun conditions, then ranks candidates. The lenses here force different starting points with prompts only, no training.
- **Dubey (2025)**, HumorPlanSearch: Structured Planning and HuCoT for Contextual AI Humor. https://arxiv.org/abs/2508.11429 — plans strategies, removes near-duplicates by embedding similarity; scores are LLM-judged, and a small human pilot found the generic step template "dry", matching the tone problem seen here.

Where the lenses came from (spreading association, generate then evaluate):
- **Collins & Loftus (1975)**, A spreading-activation theory of semantic processing. *Psychological Review* 82(6), 407–428. https://doi.org/10.1037/0033-295X.82.6.407 — activation spreads in parallel to related concepts and fades with distance.
- **Mednick (1962)**, The associative basis of the creative process. *Psychological Review* 69(3), 220–232. https://doi.org/10.1037/h0048850 — creativity as new, useful combinations of remote associations.
- **Ellamil et al. (2012)**, Evaluative and generative modes of thought during the creative process. *NeuroImage* 59(2), 1783–1794. https://doi.org/10.1016/j.neuroimage.2011.08.008
- **Beaty, Benedek, Silvia, Schacter (2016)**, Creative cognition and brain network dynamics. *Trends in Cognitive Sciences* 20(2), 87–95. https://doi.org/10.1016/j.tics.2015.10.004 — the default network generates candidates, the control network evaluates; they cooperate rather than take strict turns.
- **Amir & Biederman (2016)**, The neural correlates of humor creativity. *Frontiers in Human Neuroscience* 10, 597. https://doi.org/10.3389/fnhum.2016.00597 — more experienced comedians relied more on spontaneous associations; small sample, and raters did not distinguish the groups on funniness.
- **Coulson & Kutas (2001)**, Getting it: human event-related brain response to jokes in good and poor comprehenders. *Neuroscience Letters* 316(2), 71–74. https://doi.org/10.1016/S0304-3940(01)02387-4 — frame-shifting in joke comprehension does not map onto a clean two-stage model; why the stages are not claimed to mirror the brain.

### 3 Bridge
- **Suls (1972)**, A Two-Stage Model for the Appreciation of Jokes and Cartoons: An Information-Processing Analysis. In Goldstein & McGhee (Eds.), *The Psychology of Humor*, Academic Press, pp. 81–100. DOI 10.1016/b978-0-12-288950-9.50010-9 — notice the incongruity, then find the rule that resolves it. The bridge stage searches for that point of resolution.
- **Liu et al. (2026)**, Assessing the Effect of Cross-Domain Mapping on Creativity in Humans and Large Language Models. https://arxiv.org/abs/2603.19087 — forced cross-domain pairs helped humans; LLMs showed no overall benefit, and only the top-rated LLMs benefited, with sufficiently remote pairs; originality and feasibility were strongly negatively related (r = −0.74). So the bridge joins ideas from **different lenses**, not merely distant ones.

### 4 Filter and 5 Tone layer
- **Reinhart et al. (2025)**, Do LLMs write like humans? Variation in grammatical and rhetorical styles. PNAS 122(8), e2422455122. https://doi.org/10.1073/pnas.2422455122 — LLM style differs systematically from human writing, more so after instruction tuning, including noun-heavy style. Same direction as the jump in nominal endings at the bridge stage here (19% → 42%).
- **Paech et al. (2025)**, Antislop: A Comprehensive Framework for Identifying and Eliminating Repetitive Patterns in Language Models. ICLR 2026. https://arxiv.org/abs/2510.15061 — some stock phrases appear over 1,000× more often in LLM text; stage 4 is a tiny API-side version.
- **Chakrabarty, Laban, Wu (2025)**, Can AI writing be salvaged? Mitigating Idiosyncrasies and Improving Human-AI Alignment in the Writing Process through Edits. CHI '25. https://arxiv.org/abs/2409.14509 — seven categories of LLM writing idiosyncrasies from writers' edits.

What this structure adds: instead of fixing style after generation, the ideation stages write **memos, not sentences**, and wording happens only at the last stage. J3 had 1 nominal ending in 480 candidates (0.2%) before filtering. J3 also changed prompts, examples and filters, so this is not claimed as the effect of separation alone.

### 6 Pick and evaluation
- **Zhang et al. (2024)**, Humor in AI: Massive Scale Crowd-Sourced Preferences and Benchmarks for Cartoon Captioning. NeurIPS 2024 Datasets & Benchmarks. https://arxiv.org/abs/2406.10522 — by a GPT-4 judge, Claude captions beat the top-10 human captions 54.4% of the time; human experts preferred them 1.6%, the crowd about 35%. Why LLM judgments are never ground truth here.
- **Sakabe et al. (2026)**, Assessing the Capabilities of LLMs in Humor: A Multi-dimensional Analysis of Oogiri Generation and Evaluation. AAAI-26, vol. 40(39), pp. 32867–32874. https://arxiv.org/abs/2511.09133 — LLM answers ranked low-to-middle among humans; LLM judges valued novelty, humans valued empathy.
- **Hessel et al. (2023)**, Do Androids Laugh at Electric Sheep? Humor "Understanding" Benchmarks from The New Yorker Caption Contest. ACL 2023 (Best Paper), pp. 688–714. https://aclanthology.org/2023.acl-long.41

### Whole structure
- **Park et al. (2026)**, K-Humor: Dynamic Multi-Agent LLM Framework for Generation of Culturally Grounded Korean Jokes. Findings of EMNLP 2026, pp. 41292–41315. https://aclanthology.org/2026.findings-emnlp.1936/ — the closest Korean work; role-based agents beat a single prompt, but human jokes still led on creativity. K-Humor splits by **role**; this structure splits by **the order in which a person comes up with a joke**.
- **Šuppa et al. (2026)**, RAGthoven at SemEval-2026 Task 1: A Multi-Stage Pipeline Walks Into a Benchmark and Barely Clears the Bar. https://arxiv.org/abs/2607.13189 — a four-stage pipeline tied with the Gemini 2.5 Flash baseline; more stages alone are not enough.
- **Mirowski et al. (2024)**, A Robot Walks into a Bar: Can Language Models Serve as Creativity Support Tools for Comedy? An Evaluation of LLMs' Humour Alignment with Comedians. FAccT '24. https://arxiv.org/abs/2405.20956 — comedians found LLM humor bland and biased.

## Contribution: claimed and not claimed

Claimed
- Stage order taken from one person's sense of humor (`sense/01_humor_sense.md`) and turned into reproducible prompts.
- Lenses run as mutually isolated sessions; the bridge joins ideas across lenses.
- Separating idea from wording (J3) removed the awkward tone that staged generation produced, shown by stage-level tracing (one model, Claude Opus).
- Layer-by-layer conditions (P → K → J → J2 → J3) with a sha256-locked plan with change log to isolate effects.

Not claimed
- That the structure produces funnier captions: the crowd vote closed at 2 sessions with no verdict.
- That the tone effect holds for other models: so far one model.

## Citing

If you use or compare against this structure, please cite it via [`CITATION.cff`](CITATION.cff) ("Cite this repository" on the GitHub page gives BibTeX).
