# [전달용] ChatGPT에게 — Sprint 1 1단계 커리큘럼 골격 교차검토 요청

> **사용법:** 이 파일 전체를 복사해서 ChatGPT 대화창에 붙여넣으세요.
> 이것은 당신(ChatGPT)이 이미 받은 업무 지시서의 후속 작업입니다. Gemini가 1단계(13분야·111대단원 골격)를 제출했고, Kiro가 형식 검증을 마쳤습니다. 이제 **교육적 교차검토**를 요청합니다.

---

## ■ 안내문 (사용자 → ChatGPT)

Gemini가 Sprint 1 — 1단계(13개 분야 마스터 골격 + 선수 지식 연결도)를 제출했습니다.
Kiro(개발 총괄)가 먼저 **데이터 형식·구조**를 전수 검증했고, 그 결과를 아래에 함께 싣습니다.
당신의 임무는 **학습 순서·선수관계·분야 구성의 교육적 타당성**을 독립 검토하는 것입니다. 형식은 이미 통과했으니, 내용과 교육 설계에 집중해 주세요.

---

# PART 1. Kiro의 형식 검증 결과 (완료)

Kiro가 111개 대단원 전체를 프로그램으로 전수 검증했습니다. 결과:

| 검증 항목 | 결과 |
|---|---|
| JSON 문법 유효성 | 통과 (111개 파싱 성공) |
| ID 중복 | 없음 |
| 커리큘럼 코드 중복 | 없음 |
| `subject_id` 참조 유효성 | 13개 분야 모두 존재 |
| 코드 접두사 ↔ 분야 문자 일치 | 전부 일치 |
| `order_index` 연속성(1~n) | 분야마다 빈틈 없음 |
| 코드 번호 ↔ order_index 일치 | 일치 |
| `level` 범위(1~4) | 모두 정상 |
| 선언 대단원 수 ↔ 실제 수 | 111 = 111 (분야별 전부 일치) |

→ **형식·구조는 그대로 DB 적재 가능.** 교육 검토만 남았습니다.

---

# PART 2. 검토 대상 — 13개 분야 골격 요약

| 코드 | subject.id | 분야명 | 대단원 수 | 선행 분야 |
|---|---|---|---|---|
| A | subj_foundations | 생명과학 기초 | 6 | 없음 |
| B | subj_cell_bio | 세포생물학 | 10 | A |
| C | subj_biochemistry | 생화학 | 10 | A, B |
| D | subj_mol_bio | 분자생물학 | 9 | B, C |
| E | subj_genetics | 유전학·유전체학 | 9 | B, D |
| F | subj_microbiology | 미생물학 | 8 | B, C, D |
| G | subj_immunology | 면역학 | 9 | B, D, F |
| H | subj_physiology | 생리학 | 8 | B, C |
| I | subj_dev_bio | 발생생물학 | 8 | B, D, E |
| J | subj_evo_eco | 진화생물학·생태학 | 8 | A, E |
| K | subj_struct_bio | 구조생물학 | 7 | C, D |
| L | subj_bioinformatics | 생물정보학·시스템생물학 | 8 | C, D, E |
| M | subj_exp_bio | 실험생물학·연구방법론 | 11 | A, B, C, D |

(각 대단원의 전체 목록·레벨·선수 연결 JSON은 Gemini 원본 메시지에 있습니다. 필요하면 사용자에게 원본 재전달을 요청하세요.)

---

# PART 3. Kiro가 발견한 "교육 검토가 필요한 지점" (형식 검증 중 포착)

Kiro는 과학적·교육적 판정을 하지 않습니다(역할 분담). 다만 형식 검증 중 눈에 띈 두 지점을 ChatGPT 검토용으로 넘깁니다.

### 3-1. 같은 주제의 레벨 불일치
- `chap_mito_energy` (B-06, 미토콘드리아와 에너지 대사) = **level 2**
- `chap_biochem_oxphos` (C-08, 산화적 인산화) = **level 3**
- 두 단원이 사실상 같은 "산화적 인산화" 현상을 다루는데 레벨이 다릅니다. Gemini는 "초점이 다르다"(B=세포생물학적 구획화, C=산화환원 화학)고 설명했습니다. **이 레벨 차이가 교육적으로 타당한지 확인 요망.**

### 3-2. Gemini가 선언한 3개 중복 경계
Gemini는 유사 제목 단원 3쌍의 중복을 막기 위해 ID와 학습 초점을 미리 분리했습니다. **이 분리가 교육적으로 적절한지 확인 요망:**
1. `chap_mito_energy`(B-06) vs `chap_biochem_oxphos`(C-08) — 세포 구획화 vs 산화환원 화학
2. `chap_cell_diff_aging`(B-10) vs `chap_dev_cell_diff`(I-04) — 세포 수준 노화 vs 발생 맥락 분화
3. `chap_genomics_expr_analysis`(E-07) vs `chap_exp_gene_expr_analysis`(M-09) — 전사체 해석 원리 vs 벤치 실험 프로토콜

---

# PART 4. ChatGPT에게 요청하는 검토 항목

업무 지시서(Part 7)에 따라 아래를 독립 검토해 주세요.

1. **학습 순서의 타당성** — 13개 분야 순서(A→M)와 각 분야 내 대단원 순서가 교육적으로 적절한가.
2. **선수관계의 정확성** — PART 2의 분야 간 선수 연결(예: 면역학이 미생물학을 recommended로 두는 것 등)이 맞는가. 빠진 선수관계는 없는가.
3. **누락·중복** — 설계서 2.1 대비 빠진 대단원이나 불필요한 중복이 있는가.
4. **레벨 배정** — Level 1~4 배정이 "기초→심화" 원칙에 맞는가 (특히 3-1).
5. **중복 경계 분리의 적절성** — 3-2의 3쌍 분리가 교육적으로 타당한가.

검토 결과는 `content_review` 양식으로 반환해 주세요. 골격 전체(분야·대단원 집합) 대상이므로 `target_type`은 `curriculum_skeleton`, `target_id`는 해당 분야 코드(예: `B`) 또는 단원 코드(예: `B-06`)로 지정하면 됩니다.

```json
{
  "content_review": {
    "review_id": "rev_skeleton_0001",
    "target_type": "curriculum_skeleton",
    "target_id": "B-06",
    "reviewed_version": 1,
    "reviewer": "ChatGPT",
    "severity": "Minor",
    "comment": "...(근거 포함)",
    "suggested_fix": "...",
    "resolved": false,
    "created_at": "2025-01-01T00:00:00Z"
  }
}
```

- `severity`: Critical / Major / Minor / Suggestion.
- Critical·Major가 있으면 그 부분은 Gemini 수정 후 재검토 전까지 "골격 확정"하지 않습니다.

---

# PART 5. 참고 — Kiro가 반영한 데이터 구조 변경 (ChatGPT 제안 수용)

지난번 ChatGPT가 제안한 3가지를 Kiro가 설계 문서에 반영했습니다. 검토 시 참고하세요.

1. `prerequisite_bridges.needs`에 **`requirement`**(`required`/`recommended`) 필드 추가 → "반드시 선행 vs 권장"을 구분.
2. 브릿지에 **`mechanism_id`**(선택) 추가 → 같은 기전을 여러 단원이 공유·재사용할 때 ID로 승격 가능(지금은 `null` 허용, 절충안).
3. `content_review`에 **`review_id`·`reviewed_version`·`created_at`·`suggested_fix`** 추가 → 검토 이력과 대상 버전 추적.

→ 즉, 위 PART 4의 반환 양식이 이 변경을 이미 반영한 형태입니다.

---

끝. 교육적 교차검토 결과를 `content_review` 양식으로 주시면, 사용자가 Kiro·Gemini에게 전달해 다음 단계로 넘어갑니다.
