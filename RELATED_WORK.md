# 관련 연구: 이 구조는 어디에 서 있나

[English](RELATED_WORK.en.md)

이 구조(1 뻔한 반응 → 2 서로 못 보는 렌즈 동시 발상 → 3 다리 → 4 거르기 → 5 말투 층 → 6 고르기)가 기존 연구와 어디서 겹치고 어디서 다른지를 단계별로 정리한다. 목록은 프로젝트 중에 원문(arXiv, ACL Anthology, 출판사 페이지)과 대조해 확인한 것만 실었다. 숫자는 원문에 있는 값이고, 판정자가 사람인지 LLM인지를 함께 적었다.

## 한눈에

| 이 구조의 단계 | 가까운 선행연구 | 같은 점 | 다른 점 |
|---|---|---|---|
| 1 뻔한 반응 | Jentzsch & Kersting 2023; Tikhonov & Shtykovskiy 2024 | LLM 유머가 같은 데로 몰리는 문제를 먼저 다룬다 | 뻔한 답을 먼저 **명시적으로 적게 하고** 이후 단계에서 피할 목록으로 쓴다 |
| 2 렌즈 동시 발상 | Meincke 외 2024; Zhong 외 2024 (CLoT); Dubey 2025 | 후보를 넓게 만든 뒤 고른다 | 렌즈마다 **서로 결과를 못 보는 분리 세션**으로 돌린다. 한 대화 안의 연쇄 사고가 아니다 |
| 3 다리 | Suls 1972; Liu 외 2026 | 웃음은 어긋난 두 틀이 한 점에서 풀릴 때 난다 | 이론을 설명으로 주지 않고, 서로 다른 렌즈의 발상 둘을 **한 점에서 만나게 하는 작업 단계**로 만든다 |
| 4 거르기 | Paech 외 2025 (Antislop) | 반복되는 AI 상투 표현을 막는다 | 뻔한 반응과의 글자 겹침, 한국어 끝맺음 정규식. 모델 내부를 건드리지 않는다 |
| 5 말투 층 | Reinhart 외 2025; Chakrabarty 외 2025 | LLM 문체는 사람과 체계적으로 다르다 | 생각(메모)과 말(문장)을 **단계로 떼어**, 말은 마지막에 처음 쓰게 한다(J3) |
| 6 고르기 | Zhang 외 2024; Tikhonov & Shtykovskiy 2024 | 많이 만들고 고르면 낫다 | 고르기는 AI가 하지만 정답은 사람 블라인드 투표뿐이다 |
| 구조 전체 | Park 외 2026 (K-Humor); Šuppa 외 2026; Tikhonov & Shtykovskiy 2024 | 유머 생성을 여러 단계·역할로 나눈다 | 단계 설계를 **한 사람의 웃음 감각**에서 가져왔고, 조건 P·K·J·J2·J3로 한 층씩 더해 가며 무엇이 효과인지 나눈다 |

## 단계별

### 1 뻔한 반응: 몰림을 먼저 드러내기
- **Jentzsch & Kersting (2023)**, ChatGPT is fun, but it is not funny! Humor is still challenging Large Language Models. WASSA 2023, pp. 325–340. https://aclanthology.org/2023.wassa-1.29
  농담을 1,008번 시키자 90% 넘게가 같은 25개의 변형이었다. 기본값으로 두면 같은 데로 몰린다는 근거다.
- **Tikhonov & Shtykovskiy (2024)**, Humor Mechanics: Advancing Humor Generation with Multistep Reasoning. ICCC 2024. https://arxiv.org/abs/2405.07280
  연상을 먼저 넓게 뽑는 여러 단계 생성. 사람 평가에서 "들어 본 농담" 비율이 27%에서 18%로 줄었지만, 재미 점수 차이(2.56 대 2.72)는 저자도 약한 근거(p = 6.89%)라고 적었다. 다단계가 **진부함을 줄인다**는 근거, 재미를 올린다는 근거는 약하다는 점이 이 프로젝트와 같은 방향이다.

### 2 렌즈 동시 발상: 넓게, 서로 모르게
- **Meincke, Mollick, Terwiesch (2024)**, Prompting Diverse Ideas: Increasing AI Idea Variance. https://arxiv.org/abs/2402.01727
  GPT-4 아이디어 묶음은 사람 집단보다 덜 다양했고, 단계별 사고 프롬프트가 가장 다양했다(상품 아이디어 과제).
- **Zhong 외 (2024)**, Let's Think Outside the Box: Exploring Leap-of-Thought in Large Language Models with Creative Humor Generation (CLoT). CVPR 2024, pp. 13246–13257. https://arxiv.org/abs/2312.02439
  오오기리 자료로 무작위 명사 조건을 끼운 후보 여러 개를 만들고 고르게 학습시켰다. 이 구조의 렌즈는 학습 없이 프롬프트만으로 "다른 출발점"을 강제한다.
- **Dubey (2025)**, HumorPlanSearch: Structured Planning and HuCoT for Contextual AI Humor. https://arxiv.org/abs/2508.11429
  전략을 먼저 계획해 탐색하고 단계 틀로 쓰며, 임베딩 유사도로 비슷한 농담을 지운다. 점수는 AI 판정이고, 사람 예비 조사에서 일반 단계 틀이 "건조하다"는 평을 받았다. 단계를 늘리면 반듯하고 건조해진다는 관찰은 이 프로젝트의 말투 문제(J의 명사형 40%)와 같다.

렌즈의 착안점(동시에 퍼지는 연상, 떠올리기와 거르기):
- **Collins & Loftus (1975)**, A spreading-activation theory of semantic processing. *Psychological Review* 82(6), 407–428. https://doi.org/10.1037/0033-295X.82.6.407
  개념 하나가 떠오르면 활성화가 연결된 개념들로 동시에 퍼지고 거리에 따라 약해진다.
- **Mednick (1962)**, The associative basis of the creative process. *Psychological Review* 69(3), 220–232. https://doi.org/10.1037/h0048850
  창의적 생각은 연상 요소를 새롭고 쓸모 있게 묶는 것이고, 요소가 멀수록 더 창의적이다.
- **Ellamil 외 (2012)**, Evaluative and generative modes of thought during the creative process. *NeuroImage* 59(2), 1783–1794. https://doi.org/10.1016/j.neuroimage.2011.08.008
- **Beaty, Benedek, Silvia, Schacter (2016)**, Creative cognition and brain network dynamics. *Trends in Cognitive Sciences* 20(2), 87–95. https://doi.org/10.1016/j.tics.2015.10.004
  기본 모드 네트워크는 후보 아이디어를 떠올리고 실행 제어 네트워크는 평가한다. 둘은 순서대로가 아니라 함께 일한다.
- **Amir & Biederman (2016)**, The neural correlates of humor creativity. *Frontiers in Human Neuroscience* 10, 597. https://doi.org/10.3389/fnhum.2016.00597
  뉴요커 만화에 캡션을 쓴 코미디언은 경력이 많을수록 저절로 떠오른 연상에 더 기댔다. 다만 표본이 작고, 평가자는 집단 간 웃김 차이를 구분하지 못했다.
- **Coulson & Kutas (2001)**, Getting it: human event-related brain response to jokes in good and poor comprehenders. *Neuroscience Letters* 316(2), 71–74. https://doi.org/10.1016/S0304-3940(01)02387-4
  농담을 이해할 때 틀을 바꾸는 반응이 보이지만, 깔끔한 두 단계 모형과는 들어맞지 않는다. 단계 구조를 뇌의 순서라고 말하지 않는 이유다.

### 3 다리: 두 틀이 한 점에서 만나기
- **Suls (1972)**, A Two-Stage Model for the Appreciation of Jokes and Cartoons: An Information-Processing Analysis. In Goldstein & McGhee (Eds.), *The Psychology of Humor*, Academic Press, pp. 81–100. DOI 10.1016/b978-0-12-288950-9.50010-9
  어긋남을 알아채고(1단계) 그 어긋남을 말이 되게 하는 규칙을 찾을 때(2단계) 웃음이 난다. 다리 단계는 이 "해소가 일어나는 한 점"을 찾는 작업이다.
- **Liu 외 (2026)**, Assessing the Effect of Cross-Domain Mapping on Creativity in Humans and Large Language Models. https://arxiv.org/abs/2603.19087
  무관한 분야를 짝지어 주는 방법은 사람에게는 효과가 있었지만 LLM 전체로는 효과가 없었고, 평가가 가장 높은 LLM만 충분히 먼 짝에서 효과를 봤다. 또 독창성과 실현 가능성은 강한 음의 관계(r = −0.74)였다. 멀리 연결할수록 새롭지만 덜 말이 된다. 그래서 다리는 "먼 것끼리"가 아니라 **서로 다른 렌즈에서 나온 발상끼리**를 잇는다.

### 4 거르기, 5 말투 층: 생각과 말을 떼기
- **Reinhart 외 (2025)**, Do LLMs write like humans? Variation in grammatical and rhetorical styles. PNAS 122(8), e2422455122. https://doi.org/10.1073/pnas.2422455122
  LLM 문체는 사람과 체계적으로 다르고, 지시 학습을 한 모델에서 차이가 더 컸다. 명사 중심 문체도 그중 하나다. 이 프로젝트에서 다리 단계 문장의 명사형 끝맺음이 19%에서 42%로 뛴 것과 같은 방향이다.
- **Paech 외 (2025)**, Antislop: A Comprehensive Framework for Identifying and Eliminating Repetitive Patterns in Language Models. ICLR 2026. https://arxiv.org/abs/2510.15061
  특정 상투 표현이 사람 글보다 LLM 글에서 1,000배 넘게 자주 나온다. 4단계 정규식 필터는 이것의 아주 작은 API판이다.
- **Chakrabarty, Laban, Wu (2025)**, Can AI writing be salvaged? Mitigating Idiosyncrasies and Improving Human-AI Alignment in the Writing Process through Edits. CHI '25. https://arxiv.org/abs/2409.14509
  작가들의 편집으로 LLM 글 특유의 습관을 7범주로 나눴다.

이 구조가 더하는 점: 문체 문제를 생성 뒤에 고치는 대신, **발상 단계에서는 문장을 쓰지 않게 하고(메모만) 말은 마지막 단계에서 처음 쓰게** 했다. 이렇게 한 J3는 필터 전에도 명사형이 480개 중 1개(0.2%)였다. 다만 J3는 지시문, 예시, 필터도 함께 바뀐 조건이라 이 차이를 분리 하나의 효과라고 단정하지 않는다.

### 6 고르기와 평가
- **Zhang 외 (2024)**, Humor in AI: Massive Scale Crowd-Sourced Preferences and Benchmarks for Cartoon Captioning. NeurIPS 2024 Datasets & Benchmarks. https://arxiv.org/abs/2406.10522
  뉴요커 캡션 220만 개, 사람 평가 2.5억 건. GPT-4 판정 기준으로는 Claude 캡션이 상위 10개 사람 캡션에 54.4% 이겼지만, 사람 평가에서는 전문가 1.6%, 군중 약 35%만 Claude 쪽을 골랐다. LLM 판정을 정답으로 쓰지 않는 이 프로젝트 원칙의 근거다.
- **Sakabe 외 (2026)**, Assessing the Capabilities of LLMs in Humor: A Multi-dimensional Analysis of Oogiri Generation and Evaluation. AAAI-26, 40권 39호 pp. 32867–32874. https://arxiv.org/abs/2511.09133
  LLM 응답은 사람 중하위권이었고, LLM 판정은 참신성을, 사람은 공감을 중시했다.
- **Hessel 외 (2023)**, Do Androids Laugh at Electric Sheep? Humor "Understanding" Benchmarks from The New Yorker Caption Contest. ACL 2023 (Best Paper), pp. 688–714. https://aclanthology.org/2023.acl-long.41

### 구조 전체: 단계별·다중 에이전트 유머 생성
- **Park 외 (2026)**, K-Humor: Dynamic Multi-Agent LLM Framework for Generation of Culturally Grounded Korean Jokes. Findings of EMNLP 2026, pp. 41292–41315. https://aclanthology.org/2026.findings-emnlp.1936/
  가장 가까운 한국어 선행연구. 문화 인식·청중 시뮬레이션·편집·펀치라인 역할의 에이전트로 나눴고 단일 프롬프트보다 나았지만, 사람 농담이 창의성에서 여전히 앞섰다. K-Humor가 **역할**로 나눈다면 이 구조는 **사람이 웃음을 떠올리는 순서**로 나눈다.
- **Šuppa 외 (2026)**, RAGthoven at SemEval-2026 Task 1: A Multi-Stage Pipeline Walks Into a Benchmark and Barely Clears the Bar. https://arxiv.org/abs/2607.13189
  계획 → N개 중 고르기 → 반성 → 판정의 4단계 파이프라인이 Gemini 2.5 Flash 기준선과 공동 1위였다. 단계를 늘리는 것만으로는 부족하다는 근거다.
- **Mirowski 외 (2024)**, A Robot Walks into a Bar: Can Language Models Serve as Creativity Support Tools for Comedy? An Evaluation of LLMs' Humour Alignment with Comedians. FAccT '24. https://arxiv.org/abs/2405.20956
  코미디언 20명이 본 LLM 유머는 밋밋하고 편향적이었다. 이 구조가 "규칙 대신 실제 예시"를 쓰는 이유와 닿아 있다.

## 이 구조의 기여 (주장하는 것과 하지 않는 것)

주장하는 것
- 단계 순서를 이론이 아니라 한 사람의 웃음 감각(`sense/01_humor_sense.md`)에서 가져와 재현 가능한 지시문으로 만들었다.
- 렌즈를 서로 못 보는 분리 세션으로 돌리고, 다리에서 서로 다른 렌즈의 발상을 잇게 했다.
- 생각과 말을 단계로 떼면(J3) 여러 단계 생성이 만드는 어색한 말투가 사라지는 것을 단계별 추적으로 보였다(Claude Opus 한 모델).
- 조건을 한 층씩 더하는 설계(P → K → J → J2 → J3)와 sha256 사전 잠금과 변경 기록으로, 무엇이 효과인지 나눌 수 있게 했다.

주장하지 않는 것
- 이 구조가 더 웃긴 제목을 만든다는 것. 군중 투표가 2세션이라 판정하지 못했다.
- 말투 효과가 다른 모델에서도 같다는 것. 아직 Claude 한 모델 결과다.

## 인용

이 구조를 쓰거나 비교했다면 [`CITATION.cff`](CITATION.cff)의 정보로 인용해 주세요. GitHub 레포 오른쪽의 "Cite this repository"에서 BibTeX를 바로 복사할 수 있습니다.
