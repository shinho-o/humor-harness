# 연구 노트 요약

조사는 AI(Claude)가 하고 연구자가 방향을 정했다. 원래 노트에는 [본문]·[초록]·[미확인] 표시가 있었고, 여기서는 결론만 짧게 옮긴다. 인용 전에 원문을 다시 확인하기를 권한다.

## 1. 왜 웃나

- 웃음은 "뭔가 어긋났는데 괜찮은" 순간이다. — McGraw & Warren (2010), Benign violations, *Psychological Science*.
- 웃음은 대부분 농담보다 "같이 있음" 때문이다. 커뮤니티 웃음 답글의 상당수가 농담이 아닌 감탄·공감에 붙은 것과 맞는다. — Scott, Lavan, Chen & McGettigan (2014), The social life of laughter, *Trends in Cognitive Sciences*.
- 진짜 웃음, 놀이 신호, 비웃음의 진화적 기원. — Gervais & Wilson (2005), *Quarterly Review of Biology*.
- 유머는 머릿속의 잘못된 추측을 잡아낸 보상이다. 연구자의 "동시에 떠오르고 연결됐다 느껴지는"과 가장 가까운 설명. — Hurley, Dennett & Adams (2011), *Inside Jokes*, MIT Press.
- 이연연상(bisociation)과 원격 연상. — Koestler (1964), *The Act of Creation*; Mednick (1962), *Psychological Review*.
- 빨리 이해될수록 더 웃기다는 쪽이 역U보다 지지된다. — Cunningham & Derks (2005); Topolinski (2014).

## 2. 웃기는 사람은 무엇이 다른가

- 유머 생산 능력은 개방성·어휘력이 예측한다. — Nusbaum, Silvia & Beaty (2017), *Psychology of Aesthetics, Creativity, and the Arts*; Greengross & Miller (2011), *Intelligence*.
- 웃긴 캡션을 잘 쓰는 사람이 프로 캡션을 오히려 덜 웃기게 본다(r = −0.37). 웃는 능력과 웃기는 능력은 다르다. — Moran 외 (2014), *Journal of Research in Personality*.
- 재미 평정 분산에서 평가자와 농담의 상호작용 몫이 크다(약 35%). 한 사람 판정과 군중이 어긋나는 것이 정상이다. — Rosenbusch 외 (2022).

## 3. AI로 유머 만들기

- 오오기리(제목학원의 원조)로 "멀리 뛰는 연상"을 가르쳤다. 무작위 명사를 억지로 끼워 넣고 많이 뽑아 고르는 방식. — Zhong 외 (2024), Let's Think Outside the Box (CLoT), arXiv:2312.02439.
- 연상 20개를 먼저 넓게 뽑으면 진부한 농담이 줄지만(들어 본 농담 27% → 18%), 재미 점수 상승은 약하다(p = 6.89%). — Tikhonov & Shtykovskiy (2024), Humor Mechanics, arXiv:2405.07280.
- 단계 틀을 늘리면 "논리적이지만 건조한" 농담이 나오기 쉽다. — Dubey (2025), HumorPlanSearch, arXiv:2508.11429.
- 4단계 파이프라인이 단순 기준선과 공동 1위였다. — Šuppa 외 (2026), RAGthoven at SemEval-2026 Task 1, arXiv:2607.13189.
- 한국어 농담을 다중 에이전트로 쓰면 단일 프롬프트보다 유창성·문화 적합성은 낫지만, 사람 농담이 창의성에서 여전히 앞선다. 가장 가까운 한국어 선행연구. — Park 외 (2026), K-Humor, Findings of EMNLP 2026.
- LLM 아이디어는 사람 집단보다 덜 다양하고, 단계별 사고가 다양성을 넓힌다. — Meincke, Mollick & Terwiesch (2024), arXiv:2402.01727.
- ChatGPT에 농담을 1,008번 시키면 90% 넘게 같은 25개였다. — Jentzsch & Kersting (2023), arXiv:2306.04563.
- 먼 영역을 짝지어 주는 것은 사람에게는 효과가 있고, LLM에는 가장 먼 짝에서만 효과가 있었다. 독창성과 실현 가능성은 강한 음의 관계(r = −0.74). — Liu 외 (2026), arXiv:2603.19087.
- 뉴요커 캡션 220만 개, 투표 2.5억 개. — Zhang 외 (2024), NeurIPS Datasets and Benchmarks, arXiv:2406.10522.
- 평균은 AI 단독이 높지만 최상위 밈은 사람 것. — Wu, Weber & Müller (2025), IUI, arXiv:2501.11433.
- 코미디언 20명: LLM 개그는 고정관념적이고 밋밋하며 안전 정렬로 수위가 깎인다. — Mirowski 외 (2024), FAccT, arXiv:2405.20956.
- 오오기리에서 LLM은 중하위권, LLM은 참신성, 사람은 공감을 중시. — Sakabe 외 (2026), AAAI-26, arXiv:2511.09133.

## 4. 말투와 AI 티

- 지시 학습을 한 모델일수록 사람 문체와 차이가 크다. — Reinhart 외 (2025), *PNAS* 122, e2422455122.
- 특정 상투 표현이 사람 글보다 1,000배 넘게 자주 나온다. 금지 표현이 나오면 되돌아가 다시 뽑는 방식. — Paech 외 (2025), Antislop, arXiv:2510.15061.
- 사람의 AI 글 판별 직관은 틀리기 쉽다. — Jakesch, Hancock & Naaman (2023), *PNAS* 120(11).
- 모델은 웃긴 것을 밋밋하게 바꾸는 일은 잘하고, 반대는 불안정하다. — Horvitz 외 (2024), ACL.
- 일반인 평가에서는 ChatGPT 농담이 사람과 비슷하거나 높다. 저자들은 글만 평가해 전달(delivery)이 빠졌다고 적었다. — Gorenz & Schwarz (2024), *PLOS ONE* 19(7).
- "AI slop"은 AI 작성 여부와 별개의 구성개념이다. AI 티와 재미는 다른 축이라는 연구자 관찰과 맞는다. — Shaib 외 (2025), arXiv:2509.19163.
- LLM 글 특유의 습관 7범주. — Chakrabarty 외 (2025), CHI.

## 5. 평가 설계

- 4지선다보다 best-worst가 표 효율이 좋다. 한 응답으로 쌍 비교 여러 개를 얻는다. — Kiritchenko & Mohammad (2017), ACL.
- 사람은 출력물을 채점하면서 기준을 만들어 간다(criteria drift). 연구자의 검수 순서를 섞은 이유. — Shankar 외 (2024), UIST.
- 페르소나 LLM 판정자의 개인 선호 일치율은 약 70%. AI가 연구자의 감을 맞힌 비율(46%, κ = −0.06)은 이보다 낮았다. — Dong 외 (2024), Findings of EMNLP.
- LLM 판정과 전문가 판정이 양의 상관을 보이지 않는다. AI 판정을 정답으로 쓰지 않는 이유. — Chakrabarty 외 (2024), CHI.
- 개인 취향 예측에는 그 사람의 과거 선택이 가장 강하고 인구통계는 거의 기여하지 않는다. — Rosenbusch & Visser (2023).
