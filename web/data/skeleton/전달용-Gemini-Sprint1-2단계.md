# [전달] Gemini에게 — Sprint 1 2단계: B-06-02 산화적 인산화 파일럿 단원 작성

> **사용법:** 이 파일 전체를 복사해 Gemini에 붙여넣으세요.
> 커리큘럼 골격 v6가 **Approved로 확정**됐습니다. 이제 실제 콘텐츠를 채우는 2단계입니다. **세포생물학 1개 소단원 `B-06-02` 산화적 인산화를 완전판으로 작성**해 주세요. 이 단원은 이후 모든 단원의 **완성 기준선**입니다.

---

## 0. 선행 상황 (확정 사항)

- 골격 v6 **Approved** (13분야·111단원, 선수·관계 DAG, 교육 검증 완료).
- 소속 대단원: **B-06 미토콘드리아와 에너지 대사** (`chap_mito_energy`, Level 2).
- 작성 대상 소단원: **B-06-02 산화적 인산화** (`lesson_oxphos`).
- ChatGPT가 이미 이 단원의 **설계 기준안**(학습목표 9개, 선수 브릿지, 12단계 구성, 피해야 할 단순화 5개, 핵심 검증 지점)을 작성해 두었습니다. 그 기준안을 반드시 따릅니다(아래 2장에 요약).

---

## 1. ⚠️ 가장 중요한 범위 경계 (B-06 vs C-08)

골격의 `bound_mito_oxphos`가 두 단원의 범위를 분리합니다. **반드시 지키세요:**

| 단원 | 담당 범위 | 수준 |
|---|---|---|
| **B-06 (이 단원, 세포생물학)** | 미토콘드리아 이중막·크리스타·기질 **구획화**, 세포호흡의 공간적 배치, 산화적 인산화의 **전체 흐름 개괄**(전자전달→양성자 기울기→ATP), 미토콘드리아 역동성 | **Level 2 (개괄)** |
| C-08 (생화학, 별도 단원) | 산화환원 전위(ΔE'°), 복합체 I~IV 전자전달 **화학**, Q 회로, 양성자 구동력 정량, ATP 합성효소 회전 촉매 기전 | Level 3 (심화) |

- **B-06-02는 "개괄" 수준입니다.** 전자전달계의 전체 논리(전자 전달 → 양성자 기울기 형성 → ATP 합성의 인과관계)를 이해시키되, 복합체별 보결분자단 화학·Q회로·ΔE'° 정량 같은 **상세 분자 기전은 C-08로 `related_ids` 연결**하고 여기서 깊게 파지 마세요.
- rel_chap_001(B-06 → C-08, 심화연결)이 이미 있으니, 본문에서 "더 깊은 분자 기전은 C-08에서 다룬다"고 안내하세요.

---

## 2. ChatGPT 설계 기준안 (반드시 반영)

### 핵심 학습 목표 (개괄 수준으로 조정)
전자전달계(ETC)·화학삼투·ATP 합성의 **인과관계**를 설명 / 미토콘드리아 내막 구조가 산화적 인산화에 적합한 이유 / NADH·FADH₂ 전자 전달 경로 차이(개괄) / 복합체 I~IV와 이동성 운반체의 역할 구분 / 전자 전달 에너지가 양성자 구동력으로 전환되는 과정 / ATP 합성효소의 역할(개괄) / 산소가 최종 전자 수용체인 이유와 산소 부족의 영향 / 저해 시 전체 과정 영향 예측 / 해당과정·시트르산 회로와의 대사적 연결.

### 반드시 다뤄야 할 과학적 내용 (핵심 검증 지점)
- 복합체 I·III·IV: 전자 전달과 결합된 양성자 수송에 관여
- **복합체 II: 전자를 CoQ에 전달하지만 양성자를 펌핑하지 않음**(시트르산 회로의 숙신산 탈수소효소)
- CoQ·cytochrome c: 복합체 사이 이동성 전자 운반체
- 산소: 복합체 IV에서 최종 전자 수용체, 물 생성에 관여
- 양성자 구동력 = 농도 차(ΔpH) + 전기적 전위(Δψ) 둘 다 포함
- ATP 합성효소: 양성자 기울기 에너지로 ADP+Pi로부터 ATP 합성

### 피해야 할 과도한 단순화 (오류 판정 대상)
1. "전자전달계가 ATP를 직접 만든다" (X) — ETC는 양성자 기울기 형성, ATP는 합성효소가 만듦
2. "산소가 ATP를 만든다" (X) — 산소는 최종 전자 수용체
3. "모든 복합체가 양성자를 펌핑한다" (X) — 복합체 II는 펌핑 안 함
4. 양성자 기울기를 단순 농도차로만 설명 (X) — 막전위도 포함
5. ATP 생성량을 고정 숫자로 단정 (X) — 조건에 따라 변동

> ChatGPT가 "복합체 II가 양성자 펌핑한다고 하거나, ATP 합성이 ETC에서 직접 일어난다고 쓰면 **과학적 오류(Critical)**로 판정"한다고 명시했습니다.

---

## 3. 작성 양식 (04 문서 — JSON으로 제출)

`B-06-02` 단원 완전판을 아래 순서로 작성합니다(04 문서 8장 완성 체크리스트 준수).

### 3-1. 작성 순서
1. **lesson** (`lesson_oxphos`) — 본문
2. **term** — 본문에 쓰는 전문 용어 전부 (한/영 병기, 번역은 여기서만 정의)
3. **reference** — 쓸 출처 (교과서·논문)
4. **question + answer** 2~3개 — 오답 해설 포함
5. **paper** 1~2개 — 관련 논문 (확인된 것만, abstract와 ai_summary 분리)

### 3-2. lesson 필수 필드 (예시 구조)
```json
{
  "lesson": {
    "id": "lesson_oxphos",
    "curriculum_code": "B-06-02",
    "chapter_id": "chap_mito_energy",
    "title_ko": "산화적 인산화",
    "title_en": "Oxidative Phosphorylation",
    "level": 2,
    "objectives": [ "...9개 목표..." ],
    "prerequisite_bridges": [
      {
        "mechanism": "전자전달계에서 전자가 이동하며 에너지를 방출하는 원리",
        "mechanism_id": null,
        "needs": [
          { "type": "term", "id": "term_redox", "requirement": "required", "why": "산화·환원(전자 주고받음) 개념 필요" }
        ],
        "bridge_level": 1
      },
      {
        "mechanism": "양성자 구동력이 ATP 합성을 구동하는 원리",
        "needs": [
          { "type": "lesson", "id": "chap_membrane_transport", "requirement": "required", "why": "막 사이 전기화학적 기울기 개념 선행" },
          { "type": "lesson", "id": "chap_glycolysis_tca", "requirement": "recommended", "why": "NADH·FADH2가 어디서 오는지" }
        ],
        "bridge_level": 2
      }
    ],
    "body": "## 핵심 개념 ... ## 구조 및 구성 요소 ... ## 분자적 작동 원리(개괄) ... ## 생물학적 기능과 의의 ... ## 실제 사례 ... ## 요약 (설계서 3.2 표준 11구조 전부 포함)",
    "related_ids": [
      { "type": "lesson", "id": "chap_biochem_oxphos" },
      { "type": "term", "id": "term_atp_synthase" },
      { "type": "term", "id": "term_proton_motive_force" }
    ],
    "reference_ids": ["ref_alberts6", "ref_lehninger7"],
    "status": "Draft",
    "version": 1
  }
}
```

### 3-3. 완성 체크리스트 (Approved 조건)
- [ ] body가 표준 11구조 모두 포함 (목표·선수·핵심·이론·구조·기전개괄·기능·연결·사례·요약·확인문제)
- [ ] 전문 용어 전부 term 등록, 한/영 번역 확정, 본문 첫 등장 시 `미토콘드리아(Mitochondrion)` 병기
- [ ] 주요 주장에 reference_ids 출처 연결 (미확인 논문·DOI 생성 금지, 불확실하면 uncertain:true)
- [ ] prerequisite_bridges로 기전별 선수개념 매핑
- [ ] 문제 오답마다 distractor_notes 설명
- [ ] 논문 abstract(원문)와 ai_summary(AI 해석) 분리
- [ ] B-06/C-08 경계 준수 (상세 기전은 C-08로 링크)
- [ ] 핵심 검증 지점 6개 정확, 피해야 할 단순화 5개 회피

---

## 4. 제출 후 흐름

Gemini 초안 → ChatGPT 독립 과학·교육 검증(content_review, Critical/Major 우선) → Gemini 수정 → ChatGPT 재검토 → Approved → **Kiro가 사이트 B-06-02 단원 화면에 실제 본문으로 반영**(목차 → 클릭 → 본문·용어·문제가 보이게).

---

## 5. 참고 자료 (골격·양식 원본)

- 확정 골격 v6: https://raw.githubusercontent.com/dlsudo31/biology-learning-platform/main/web/data/skeleton/master_skeleton_v6.json
- 콘텐츠 작성 양식 전문(04): GitHub `web/data/skeleton/` 또는 기존 전달본 참조
- ChatGPT의 산화적 인산화 설계 기준안: ChatGPT가 이전에 작성한 원문(학습목표 9개·구성 12단계·근거 교과서 목록)을 함께 참조하세요.
