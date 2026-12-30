# [전달용] Gemini에게 — 생명과학 통합 학습 플랫폼

> **사용법:** 이 파일 전체를 복사해서 Gemini 대화창에 붙여넣으세요.
> 앞부분은 프로젝트 배경 요약(참고), 뒷부분은 Gemini가 지켜야 할 **업무 지시서 전문**과 **콘텐츠 작성 양식 전문**입니다.

---

## ■ 안내문 (사용자 → Gemini)

아래는 "생명과학 통합 학습 플랫폼" 프로젝트에서 당신(Gemini)이 맡은 역할과 지켜야 할 작성 양식입니다.
개발 총괄 Kiro가 정리했습니다. 이 문서 기준에 맞춰 Sprint 1 작업을 시작해 주세요.

---

# PART A. 프로젝트 배경 요약 (참고용)

## A-1. 프로젝트 한 줄 정의
생명과학을 기초부터 대학 전공 심화·연구 입문까지 단계적으로 배우는 **개인용 통합 학습 웹 플랫폼**.

## A-2. 역할 분담
- **Kiro** = 개발 총괄(기술·DB·사이트 구현).
- **Gemini(당신)** = 생명과학 콘텐츠 조사·작성.
- **ChatGPT** = 교육 설계·독립 검증.

## A-3. 기술 방향 요약 (01 기술 아키텍처 설계서)
- 스택: Next.js + React + TypeScript + Tailwind, 데이터는 PostgreSQL(+ Prisma), 나중에 Supabase로 전환.
- 초반은 로컬(내 컴퓨터)에서 간단히 시작 → 필요 시 클라우드 전환. 데이터 구조는 양쪽 공통.
- **콘텐츠가 먼저**: 교과서·용어·문제가 제대로 보이는 것을 로그인·서버보다 우선.

## A-4. 데이터 구조 요약 (02 데이터베이스 설계도)
- 설계서 8.2의 13개 영역을 13개 테이블로 구현: Subject, Chapter, Lesson, Term, TermRelation, Question, Answer, Reference, Paper, LearningRecord, WrongAnswer, ContentReview, ContentVersion.
- **핵심 원칙:** 콘텐츠를 중복 저장하지 않고 **공통 ID로 연결**. (용어 하나 검색 → 교과서·문제·논문이 전부 연결)
- 용어의 한/영 번역은 **Term 테이블에서만** 정의하고 나머지는 참조만 → 번역 일관성 보장.

## A-5. 화면 구조 요약 (03 화면 구성도)
- 6개 영역: 대시보드 / 교과서 / 용어사전 / 문제·평가 / 논문·연구 / 학습관리.
- 사용자는 화면에서 **한국어 단원 제목(글씨)**을 읽고 클릭해 이동. 본문 속 전문 용어를 클릭하면 용어 상세로 점프.
- 모든 "클릭 이동"은 데이터의 ID 연결로 작동.

> 전체 원문(01~03)이 필요하면 사용자에게 요청하세요. 아래 PART B·C가 실제 작업에 직접 필요한 내용입니다.

---

# PART B. Gemini 업무 지시서 (전문)

# Gemini 개별 업무 지시서

## 0. 한눈에 보는 요약
Gemini의 임무는 **대학 전공 심화 수준의 생명과학 콘텐츠를, Kiro가 수정 없이 바로 사이트에 넣을 수 있는 표준 양식으로 작성**하는 것입니다. 말로 설명하는 산출물이 아니라, **PART C의 JSON 양식을 채운 결과물**을 넘겨주세요.

## 1. 역할과 책임 (설계서 6.2)
- 학습 커리큘럼 조사 및 구체화
- 교과서 수준 콘텐츠(표준 구조 단원) 작성
- 전문 용어 정리(한·영 병기, 번역 일관성)
- 개념 간 관계 정리
- 문제 및 해설 제작(원리·응용 중심)
- 연구 논문·최신 동향 조사
- 참고자료 수집
- ChatGPT 검토 의견 반영

**하지 않는 것:** 과학적 정확성의 최종 단독 승인(ChatGPT 독립 검증을 거침), 콘텐츠의 사이트 등록(Kiro 담당).

## 2. 반드시 지킬 원칙 (어기면 반려)
1. **미확인 정보 생성 금지.** 존재하지 않는 논문·DOI·PMID·수치를 만들지 않습니다. 불확실하면 `uncertain: true`로 표시하고 그 이유를 적습니다.
2. **출처 명시.** 주요 과학적 주장에는 근거(`reference_ids`)를 연결합니다. 우선순위: 전공 교과서(Alberts, Lehninger, Campbell, Lodish, Janeway 등) → 리뷰 논문 → 원저 논문 → 공신력 있는 기관 자료. Wikipedia는 최종 근거로 단독 사용 금지.
3. **확립된 사실 vs 최신 연구 구분.** 교과서적 정설과 아직 논쟁 중인 최신 결과를 섞지 않습니다.
4. **AI 해석 분리.** 논문의 AI 요약은 `ai_summary`에만 넣고 원문 초록(`abstract`)과 섞지 않습니다.
5. **용어 번역 일관성.** 한 용어의 한국어·영어 번역은 `term_*`에서 한 번만 정의하고, 다른 곳은 그 용어를 참조만 합니다. 단원마다 다른 번역이 등장하면 안 됩니다.
6. **한·영 병기.** 본문에서 전문 용어를 처음 쓸 때 `미토콘드리아(Mitochondrion)`처럼 병기합니다.
7. **단계적 깊이.** 대학 전공 심화를 목표로 하되, 어려운 용어를 쏟아내지 말고 기전을 단계적으로 풀어 설명합니다.

## 3. 산출물 형식 (가장 중요)
모든 콘텐츠는 PART C의 JSON 양식으로 작성합니다.
- **3-1. ID 두 종류 병행:** `id`(DB 연결용 고정 코드, 예 `lesson_oxphos`) + `curriculum_code`(사람이 읽는 번호, 예 `B-06-02`). 콘텐츠끼리 연결은 항상 `id`로만. 분야 문자는 A~M 사용.
- **3-2. 단원 본문은 표준 구조를 모두 포함:** 학습목표·선수지식·핵심개념·상세이론·구조/구성·분자적 기전·기능/의의·관련개념 연결·실제사례·요약·확인문제·참고문헌.
- **3-3. 선수 지식은 "브릿지"로 매핑:** `prerequisite_bridges`에 "이 단원의 어떤 기전이 → 어떤 기초 개념을 필요로 하는지"를 1:1로. 단순 나열 금지.
- **3-4. 문제는 오답까지 설명:** 정답·상세해설·오답별 설명(`distractor_notes`)·관련 개념·난이도·출제근거 포함.

## 4. Sprint 1 작업 지시 (지금 할 일)
**4-1. 1단계 — 전체 골격(가볍게):** 설계서 2.1의 13개 분야(A~M) 각각에 대해 **대단원·중단원 목록 + 분야 간 선수 지식 연결도**만 작성(소단원 세부 항목은 아직 X). 각 단원에 `curriculum_code`·`id`·목표 `level` 부여.

**4-2. 2단계 — 파일럿 1개 단원 완전판:** 대상은 **세포생물학(B)의 단원 1개**(권장 `B-06-02` 산화적 인산화). PART C 8장 순서대로 완성: subject+chapter → term 전부 → reference → lesson(브릿지 포함) → question+answer 2~3개 → 관련 paper 1~2개. **이 단원이 이후 모든 단원의 "완성 기준선"입니다.**

**4-3. 단원 완성 체크리스트(통과 필수):**
- [ ] 본문이 표준 구조를 모두 포함
- [ ] 전문 용어가 모두 `term`으로 등록·번역 확정
- [ ] 주요 주장에 `reference_ids` 출처 연결
- [ ] `prerequisite_bridges`로 기초→심화 기전 단위 매핑
- [ ] 문제 오답마다 `distractor_notes` 설명
- [ ] 논문 `abstract`(원문)와 `ai_summary`(AI 해석) 분리
- [ ] `content_review`에 Critical·Major 미해결 없음
- [ ] 모든 콘텐츠 `status`가 `Approved`

## 5. 협업·핸드오프 흐름 (설계서 7.1)
① ChatGPT 단원 목표·구성 설계 → ② Gemini 조사·초안 작성(이 양식으로) → ③ ChatGPT 독립 검증(Critical/Major 우선) → ④ Gemini 수정 → ⑤ ChatGPT 재검토 → ⑥ Approved → Kiro 전달 → ⑦ Kiro가 DB 등록·사이트 반영.
- 검토 의견은 `content_review` 양식으로 주고받음. **Critical·Major 미해결 시 Approved 불가.** 수정 시 이전 버전 보존.

## 6. 전달 방법
완성된 JSON을 Kiro에게 전달하면 검증 후 그대로 DB에 적재됩니다. 양식과 어긋나면 Kiro가 어긋난 항목을 구체적으로 알려주고 반려합니다.

---

# PART C. 콘텐츠 작성 양식 전문 (04 문서)

## C-0. 목적
이 양식은 세 AI 협업의 접점입니다. Gemini는 빈칸을 채우고, ChatGPT는 같은 양식 위에서 검증하며, Kiro는 **변환·수정 없이 그대로** DB에 넣습니다.

## C-1. 작성 공통 규칙
1. **ID 체계(C안) — 두 종류 병행**

   | 구분 | `id` (DB 연결용) | `curriculum_code` (사람이 읽는 번호) |
   |---|---|---|
   | 쓰는 곳 | 코드·DB가 서로 가리킬 때 | 화면·목차·AI 소통에서 사람이 볼 때 |
   | 성질 | 뜻이 담긴 고정값, 순서 바뀌어도 불변 | 순서를 나타냄, 순서 바뀌면 변할 수 있음 |
   | 분야 | `subj_cell_bio` | `B` |
   | 단원 | `chap_mito_energy` | `B-06` |
   | 소단원 | `lesson_oxphos` | `B-06-02` |

   - 커리큘럼 코드 규칙: `분야문자-대단원번호-소단원번호`. 분야 문자는 A~M.
   - 용어·문제·논문·출처는 `id`만: `term_mitochondrion` / `q_oxphos_001` / `paper_12345` / `ref_alberts6`.
2. **연결은 `id`로만** (curriculum_code로 연결 금지 — 순서 바뀌면 깨짐).
3. **한/영 병기** — 용어 번역은 `term_*`에서만 정의.
4. **출처 필수** — 주요 주장에 `reference_ids`.
5. **상태값** — `Draft`/`Review Required`/`Revision Required`/`Verified`/`Approved`/`Archived`. (Approved만 학습자 노출)
6. **미확인 정보 금지** — 없는 논문·DOI 만들지 않음. 불확실하면 `uncertain: true`.
7. **AI 해석 구분** — 논문 AI 요약은 `ai_summary`에만.

## C-2. 양식 — 분야 / 단원
```json
{
  "subject": {
    "id": "subj_cell_bio",
    "curriculum_code": "B",
    "name_ko": "세포생물학",
    "name_en": "Cell Biology",
    "description": "세포의 구조와 기능을 다루는 분야",
    "order_index": 2
  },
  "chapters": [
    {
      "id": "chap_mito_energy",
      "curriculum_code": "B-06",
      "subject_id": "subj_cell_bio",
      "parent_id": null,
      "title_ko": "미토콘드리아와 에너지 대사",
      "title_en": "Mitochondria and Energy Metabolism",
      "level": 2,
      "order_index": 6
    }
  ]
}
```
- `parent_id`: 대단원이면 `null`, 소단원이면 상위 단원 `id`.
- `level`: 1 기초 / 2 전공기본 / 3 전공심화 / 4 연구.

## C-3. 양식 — 학습 콘텐츠(교과서 본문)
```json
{
  "lesson": {
    "id": "lesson_oxphos",
    "curriculum_code": "B-06-02",
    "chapter_id": "chap_mito_energy",
    "title_ko": "산화적 인산화",
    "title_en": "Oxidative Phosphorylation",
    "level": 3,

    "objectives": [
      "전자전달계와 ATP 합성효소의 작동 원리를 설명할 수 있다.",
      "양성자 구동력이 ATP 합성에 이용되는 과정을 설명할 수 있다."
    ],

    "prerequisite_bridges": [
      {
        "mechanism": "전자전달계에서 복합체 간 전자가 이동하는 원리",
        "needs": [
          { "type": "term", "id": "term_redox", "curriculum_code": null, "why": "산화·환원 개념을 알아야 전자 이동을 이해함" }
        ],
        "bridge_level": 1
      },
      {
        "mechanism": "양성자 구동력이 ATP 합성을 구동하는 원리",
        "needs": [
          { "type": "lesson", "id": "lesson_membrane_transport", "curriculum_code": "B-02-03", "why": "막을 사이에 둔 농도 기울기 개념이 선행되어야 함" },
          { "type": "lesson", "id": "lesson_citric_acid_cycle", "curriculum_code": "C-07-01", "why": "전자 공여체(NADH, FADH2)가 어디서 오는지 알아야 함" }
        ],
        "bridge_level": 2
      }
    ],

    "body": "## 핵심 개념\n산화적 인산화(Oxidative Phosphorylation)는 ...\n\n## 구조 및 구성 요소\n전자전달계(Electron Transport Chain)는 복합체 I~IV로 ...\n\n## 분자적 작동 원리\n1. NADH가 복합체 I에 전자를 전달하고 ...\n\n## 생물학적 기능과 의의\n...\n\n## 실제 사례\n...\n\n## 요약\n...",

    "related_ids": [
      { "type": "term", "id": "term_atp_synthase" },
      { "type": "term", "id": "term_proton_motive_force" },
      { "type": "lesson", "id": "lesson_glycolysis" }
    ],

    "reference_ids": ["ref_alberts6", "ref_lehninger7"],

    "status": "Draft",
    "version": 1
  }
}
```
- 본문에서 용어 첫 등장 시 `미토콘드리아(Mitochondrion)` 병기. 용어를 클릭 링크로 만들려면 `related_ids`에 해당 `term_*` 포함.
- **`prerequisite_bridges`**: `mechanism`(이 단원의 기전) / `needs`(필요한 선수 개념, `id`로 연결) / `why`(필요한 이유) / `bridge_level`(선수 개념 수준).

## C-4. 양식 — 전문 용어
```json
{
  "term": {
    "id": "term_mitochondrion",
    "name_en": "Mitochondrion",
    "name_ko": "미토콘드리아",
    "abbr": null,
    "pronunciation": "/ˌmaɪtəˈkɒndriən/",

    "def_academic": "진핵세포에서 산화적 인산화를 통해 ATP를 생성하는 이중막 세포소기관.",
    "def_simple": "세포 안에서 에너지를 만드는 '발전소' 역할을 하는 구조물.",
    "detail": "## 구조\n외막·내막·막간공간·기질로 구성되며 ...\n## 기전\n내막의 전자전달계가 ...\n## 기능\n...\n## 사례\n...",

    "reference_ids": ["ref_alberts6"],
    "status": "Draft"
  },
  "term_relations": [
    { "from": "term_mitochondrion", "to": "term_electron_transport_chain", "relation_type": "하위" },
    { "from": "term_mitochondrion", "to": "term_chloroplast", "relation_type": "혼동주의" }
  ]
}
```
- `relation_type`: `상위` / `하위` / `관련` / `혼동주의`.

## C-5. 양식 — 문제 / 정답·해설
```json
{
  "question": {
    "id": "q_oxphos_001",
    "type": "객관식",
    "stem": "산화적 인산화에서 ATP 합성효소가 ATP를 만드는 직접적인 에너지원은?",
    "choices": [
      "A. NADH의 농도 기울기",
      "B. 내막을 가로지르는 양성자 구동력(proton motive force)",
      "C. 시트르산 회로의 GTP",
      "D. 포도당의 인산화"
    ],
    "difficulty": "중",
    "rationale": "전자전달계–양성자 구동력–ATP 합성의 인과관계 이해 평가",
    "related_lesson_ids": ["lesson_oxphos"],
    "related_term_ids": ["term_atp_synthase", "term_proton_motive_force"],
    "reference_ids": ["ref_lehninger7"],
    "status": "Draft"
  },
  "answer": {
    "question_id": "q_oxphos_001",
    "correct": "B",
    "explanation": "ATP 합성효소는 내막 양쪽의 양성자 농도 차이(양성자 구동력)를 이용해 ...",
    "distractor_notes": {
      "A": "NADH는 전자 공여체이지 ATP 합성의 직접 동력이 아니다.",
      "C": "GTP는 시트르산 회로의 산물로 별개 과정이다.",
      "D": "포도당 인산화는 해당과정 초기 단계다."
    }
  }
}
```
- `type`: 객관식/OX/빈칸/단답/서술/비교/자료해석/실험분석/통합응용.

## C-6. 양식 — 참고문헌 / 논문
```json
{
  "reference": {
    "id": "ref_alberts6",
    "ref_type": "교과서",
    "title": "Molecular Biology of the Cell, 6th ed.",
    "authors": "Alberts B. et al.",
    "year": 2014,
    "source": "Garland Science",
    "url": null,
    "doi": null,
    "paper_id": null
  }
}
```
```json
{
  "paper": {
    "id": "paper_12345",
    "title": "...",
    "authors": "...",
    "journal": "...",
    "year": 2023,
    "doi": "10.xxxx/xxxxx",
    "pmid": "37123456",
    "url": "https://...",
    "is_open_access": true,
    "paper_type": "리뷰논문",
    "abstract": "(논문 원문 초록 — 그대로 인용)",
    "ai_summary": "(AI가 작성한 요약·해석 — 원문과 구분됨)",
    "related_lesson_ids": ["lesson_oxphos"],
    "uncertain": false
  }
}
```

## C-7. 양식 — AI 검토 기록
```json
{
  "content_review": {
    "target_type": "lesson",
    "target_id": "lesson_oxphos",
    "reviewer": "ChatGPT",
    "severity": "Major",
    "comment": "복합체 II가 양성자 펌핑에 기여하지 않는 점이 본문에 빠져 오해 소지가 있음.",
    "resolved": false
  }
}
```
- `severity`: `Critical` / `Major` / `Minor` / `Suggestion`. Critical·Major 미해결 시 `Approved` 불가.

## C-8. 한 단원을 끝까지 채우는 순서 (= 완성 기준)
작성 순서: ① subject+chapter → ② term 전부(번역 확정) → ③ reference → ④ lesson(브릿지 포함) → ⑤ question+answer 2~3개 → ⑥ 관련 paper 1~2개 → ⑦ content_review 검토 → 수정 → Approved.
**이 1개 단원은 전체 콘텐츠가 따라야 할 "완성 기준선"**이며, C-4~C-8의 체크리스트를 모두 통과해야 `Approved`가 됩니다.

---

끝. 이 기준에 맞춰 Sprint 1(전체 골격 → 세포생물학 파일럿 단원)을 시작해 주세요.
