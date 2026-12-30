# Kiro 기술 검증 보고서 — Sprint 1 Step 1 Master Skeleton v3

작성: Kiro(개발 총괄) | 대상: Gemini v3 (4개 파트 통합) | 상태: Review Required 유지
검증 방식: 4개 JSON 블록을 통합해 Python 파서로 기계 검증(파싱·중복·참조 무결성·그래프 순환).

> **주의:** 이 보고서는 **기술 검증 결과만** 담습니다. 교육과정 내용의 타당성 판정은 포함하지 않습니다(ChatGPT·사용자 권한). DB 최종 적재, 스키마 임의 변경, 원본 수정은 하지 않았습니다.

---

## 1. JSON 파싱 결과

- 4개 블록(1/4 정책·분야·경계, 2/4 chapters A~F, 3/4 chapters G~M, 4/4 chapter_prerequisites)을 하나의 구조로 **통합 가능**.
- 통합 후 실제 파서로 파싱 **성공**, 구문 오류·후행 쉼표 **0건**.
- v2에서 지적한 `track_methods_all` 문법 오류 → v3에서 **수정 확인**(`"track_id"` 정상).
- 블록 통합 시 필드 충돌·누락 **없음**. (subjects/chapters/정책/관계가 서로 다른 최상위 키라 충돌 없음)

## 2. ID 및 참조 무결성 검사 결과

| 검사 | 결과 |
|---|---|
| subjects 개수 | 13개 (정상) |
| chapters 개수 | 111개 (정상) |
| chapter_focus 커버리지 | 111/111 (전수 존재) |
| ID 중복(subject/chapter) | 없음 |
| curriculum_code 중복 | 없음 |
| chapter_prerequisites 커버리지 | 111개 전 chapter 1:1 대응 (누락·초과 0) |
| requires/parallel_with 참조 ID | 전부 실존 chapter 참조 (무효 참조 0) |
| strength 값 | 전부 `required`/`recommended` (이상값 0) |
| 자기참조(self-prerequisite) | 없음 |
| scope_boundaries ↔ chapter_relations의 boundary_ref | 3개 전부 유효(bound_mito_oxphos, bound_senescence_diff, bound_transcriptome_3way) |

→ 참조 무결성 **통과**.

## 3. 선수과목 순환 검사 결과

- **`required` 간선만으로 구성한 그래프: 순환 0건 — 완전한 DAG.** Gemini의 `dag_verified:true` 주장은 required 기준으로 **사실로 확인됨.** 학습 필수 경로에 모순 없음.
- **`required`+`recommended` 전체 그래프: 순환 1건 발견.**
  - `chap_mito_energy` ↔ `chap_glycolysis_tca` 가 **서로를 `recommended` 선수로 상호 지정**.
  - 필수 경로는 아니지만, "먼저 볼 것 추천" 로직이 두 단원 사이를 왕복할 수 있음.

## 4. requires ↔ parallel_with 상충 검사 결과 (요청 항목 6)

**상충 31건 발견.** 같은 단원 쌍이 `requires`(선후 관계)와 `parallel_with`(병렬 관계)에 **동시에** 들어가 있음. 두 관계는 의미가 모순됨("먼저 배워라" vs "같이 배워라").

대표 예시:
- `chap_mito_energy` → `chap_glycolysis_tca`: recommended 선수인데 동시에 parallel_with.
- `chap_biochem_oxphos` → `chap_mito_energy`: recommended 선수인데 동시에 parallel_with.
- `chap_pcr` → `chap_dna_replication`: **required** 선수인데 동시에 parallel_with (이건 특히 모순이 큼: 필수 선행 + 병렬 동시).
- 그 외 `chap_elisa`↔`chap_antigens_antibodies`, `chap_exp_design_stats`↔`chap_scientific_method` 등 총 31쌍.

> **원인 해석:** Gemini가 "강하게 연관된 단원"을 선수(requires)와 병렬(parallel_with) 양쪽에 모두 적어 둔 것으로 보임. 의도(두 단원이 밀접)는 이해되나, 데이터로는 한 쌍이 한 가지 관계만 가져야 UI·추천 로직이 일관됨.

## 5. DB 스키마 적합성

| v3 구조 | 02 설계도 반영 상태 | 적재 가능성 |
|---|---|---|
| subjects / chapters | 기존 테이블 | 그대로 가능 |
| subject_prerequisites (strength) | 추가 완료 | 가능 |
| chapter_prerequisites (strength, parallel_with) | ChapterPrerequisite 테이블로 추가 완료 | 가능 |
| external_foundation_bridges | ExternalFoundationBridge 테이블로 추가 완료 | 가능 |
| parallel_learning_tracks | 미정의 | **스키마 추가 필요**(아래 6-C) |
| scope_boundaries / chapter_relations | 미정의 | **스키마 추가 필요**(아래 6-C) |
| prerequisite_resolution_policy | 데이터가 아닌 "로직 규칙" | 테이블 아님, 앱 로직으로 구현(아래 6-D) |

- **prerequisite_resolution_policy 구현 가능성(요청 7):** 구현 가능. 우선순위(소단원 브릿지 > chapter_prerequisites > subject_prerequisites)는 앱에서 "가장 구체적 수준의 관계가 이긴다"는 조회 순서로 구현. `required`=차단 없는 보충 알림, `recommended`=배경 링크, `parallel_with`=병렬 추천의 UI 분기도 단순 매핑으로 가능.
- **chapter_relations/scope_boundaries 구조(요청 8):** 관계형으로 자연스럽게 표현됨. chapter_relations는 (from, to, relation_type, bidirectional, boundary_ref) 간선 테이블, scope_boundaries는 경계 1건 + related_chapter_ids 다대다로 저장 권장. DB 물리 테이블 신설은 Kiro 기술 영역으로 진행 가능하나, 이번 단계에서는 **제안만** 하고 생성하지 않음(작업 제한 준수).

## 6. 발견한 문제 목록

### Critical
- 없음. (required 그래프가 DAG이고 참조 무결성 통과 → 적재 차단 수준의 결함 없음)

### Major
- **M-1. requires ↔ parallel_with 상충 31건.** 한 쌍이 선후·병렬 두 관계를 동시에 가짐. 특히 `chap_pcr`↔`chap_dna_replication`은 **required + parallel** 동시 지정이라 모순이 큼. → UI/추천 로직이 모순된 지시를 받게 됨. **수정 필요.**

### Minor
- **m-1. recommended 상호 순환 1건.** `chap_mito_energy` ↔ `chap_glycolysis_tca` 상호 recommended. required가 아니라 치명적이지 않으나, 추천 로직 왕복 유발. (M-1을 고치면 함께 해소됨)
- **m-2. track_methods_all rationale 불일치(요청 특별확인).** subject_ids는 13개 분야(A~M) 전부 포함인데 rationale 문구는 "A~L 전 12개 분야"라고 적힘. 데이터(13개)와 설명(12개) 불일치. 데이터 기준으로는 M 자신 포함이 맞으므로 **rationale 문구만** 수정 권장.
- **m-3. B-10 제목 정합성(요청 특별확인).** title_ko="세포의 분화와 노화", title_en="Cellular Senescence and Cell State Plasticity", chapter_focus=노화·가소성 중심(분화는 I-04로 위임). 한글 제목에는 "분화"가 남아 있어 영문·focus와 강조점이 어긋남. Gemini는 "설계서 2.1 원문 제목 일관성 때문에 유지"라고 근거를 밝힘 → **기술 결함 아님**, 교육/명칭 정책 판단 사항으로 ChatGPT·사용자 결정 필요.

### 기술 검증 불가(= 교육과정 영역, 구분해 보고 — 요청 작업제한)
- 111개 단원의 학습 순서·레벨·선수관계가 **교육적으로** 타당한지, 설계서 2.1 대비 주제 누락이 있는지는 기계 검증 범위 밖. ChatGPT 교육 검토 필요.

### 미정의(요청 특별확인)
- **lesson.prerequisite_bridges 데이터 구조:** v3(골격 단계)에는 lesson이 아직 없어 `prerequisite_bridges` 실데이터가 없음. 구조 자체는 04 양식 문서에 정의되어 있음(mechanism/mechanism_id/needs[requirement]/bridge_level). 2단계(산화적 인산화 lesson) 작성 시 이 구조로 채워질 예정. 현재 "정의는 있고 데이터는 없음" 상태 → 정상.

## 7. 수정 제안 (원본 미수정, 제안만)

| ID | 등급 | 제안 |
|---|---|---|
| M-1 | Major | 31개 상충 쌍에서 **한 관계만 남기기**. 선후가 실제로 필요하면 `requires`만, 동시 학습이 목적이면 `parallel_with`만. 한 쌍이 양쪽에 동시에 들어가지 않도록. `chap_pcr`↔`chap_dna_replication`(required+parallel)을 최우선 정리. |
| m-1 | Minor | `chap_mito_energy`↔`chap_glycolysis_tca` 상호 recommended 중 **한 방향 제거** 또는 둘 다 제거 후 `parallel_with`로만 표현(M-1 정리 시 함께 해결). |
| m-2 | Minor | `track_methods_all`의 rationale 문구를 "A~M 전 13개 분야"로 수정(데이터와 일치). |
| m-3 | — | B-10 제목은 교육/명칭 정책 사안 → ChatGPT·사용자 결정. 기술적으로는 어느 쪽이든 적재 가능. |

## 8. 구현 진행 가능 여부

- **required 선수 구조·참조 무결성·개수는 전부 통과**하여, 데이터 적재 자체를 막는 Critical 결함은 **없음.**
- 단, **Major(M-1) 상충 31건은 UI/추천 로직의 일관성에 직접 영향**하므로, 정식 적재 전 Gemini 수정 권장.
- **권고:** 골격의 DAG가 확정됐으므로, Kiro는 이 데이터와 무관하게 **사이트 뼈대(화면·목차 렌더링)를 병행 착수 가능.** M-1/m-1/m-2는 데이터 라인 수정이라 수정본 도착 시 그대로 교체하면 됨.
- 최종 승인(골격 확정)은 **ChatGPT 교육 검토 + 사용자 결정** 후.
