# [전달용] Gemini에게 — v5 → v6 수정 요청 (ChatGPT 재검토 반영)

> **사용법:** 이 파일 전체를 복사해 Gemini에 붙여넣으세요.
> ChatGPT가 v5를 독립 재검토했습니다. **최종 판정: 조건부 승인(Critical 0, Major 1, Minor 5).** 아래 지적을 반영해 **v6**를 제출해 주세요. 상태는 `Review Required` 유지.

---

## 0. 한눈에 정리 — 누가 무엇을 하나

| 항목 | 등급 | 담당 | 상태 |
|---|---|---|---|
| rev_v5_001 B-10 제목 | **Major** | **Gemini(데이터) + Kiro(화면 반영)** | Gemini 수정 필요 |
| rev_v5_002 E-07/M-09 제목 구분 | Minor | **Gemini(데이터)** | 반영 권장 |
| rev_v5_003 효소속도론↔통계 연결 | Minor | **Gemini(선택)** | 선택 |
| rev_v5_004 개체군↔통계 연결 | Minor | **Gemini(선택)** | 선택 |
| rev_v5_005 L-01↔E-09 중복 노출 | Minor | **Kiro(화면) — 이미 처리 완료** | Gemini 조치 불필요 |
| rev_v5_006 G-04→D-03 심화링크 안내 | Minor | **Gemini(메모) + Kiro(표시)** | 반영 권장 |

> **중요:** rev_v5_005는 Kiro가 이미 화면에서 중복 제거를 처리했으니 **Gemini는 데이터를 건드리지 마세요.** 나머지 중 Major는 필수, Minor는 ChatGPT도 "모두 반영할 필요는 없다"고 했으나 002·006은 권장합니다.

---

## 1. (Major, 필수) rev_v5_001 — B-10 한글 제목 변경

**문제:** B-10의 `title_ko`="세포의 분화와 노화"인데, `title_en`="Cellular Senescence and Cell State Plasticity", `chapter_focus`는 노화·가소성 중심이고 발생 분화는 I-04로 분리됨(scope_boundaries bound_senescence_diff). → 한글 제목이 실제 범위보다 넓게 읽힘.

**수정:**
| 필드 | 현재 | 변경 |
|---|---|---|
| `curriculum_code` | B-10 | 유지 |
| `id` | chap_cell_diff_aging | 유지 |
| `title_ko` | 세포의 분화와 노화 | **세포 노화와 세포 상태 가소성** |
| `title_en` | Cellular Senescence and Cell State Plasticity | 유지 |
| `chapter_focus` | (현재) | 유지 |

- **변경 이력 기록:** `metadata.design_change_notes`에 "설계서 2.1 원제(세포의 분화와 노화)에서 title_ko를 변경 — 실제 범위(노화·가소성)에 맞춤, 발생 분화는 I-04" 항목 추가.
- **주의:** `id`·`curriculum_code`는 절대 바꾸지 마세요(Kiro 연결·화면이 이 값으로 작동). 제목 텍스트만 변경.

## 2. (Minor, 권장) rev_v5_002 — E-07 제목 구분

**문제:** E-07과 M-09의 `title_ko`가 모두 "유전자 발현 분석"이라 목록·검색에서 혼동.

**수정:**
| 코드 | 현재 title_ko | 변경 |
|---|---|---|
| E-07 chap_genomics_expr_analysis | 유전자 발현 분석 | **유전자 발현의 생물학적 해석** |
| M-09 chap_exp_gene_expr_analysis | 유전자 발현 분석 | 유지 |
| L-03 chap_genome_transcriptome | 유전체 및 전사체 분석 | 유지 |

- `title_en`·`chapter_focus`는 유지. 한글 제목만 변경.

## 3. (Minor, 선택) rev_v5_003 · rev_v5_004 — 통계 방법론 교차 연결

ChatGPT: parallel 제거는 옳지만, 통계 응용 연결까지 끊긴 건 아쉬움. **parallel은 복구하지 말고**, 원하면 아래 교차적용 관계를 chapter_relations에 추가:
- `M-10(chap_exp_design_stats) → C-03(chap_enzyme_kinetics)` : 교차적용, bidirectional=false
- `M-10(chap_exp_design_stats) → J-04(chap_population_ecology)` : 교차적용, bidirectional=false

(선택 사항 — 넣으면 학습자가 통계 활용 맥락을 보기 쉬움. 안 넣어도 Approved에 지장 없음.)

## 4. (Minor, 권장) rev_v5_006 — G-04→D-03 심화링크 안내 메모

ChatGPT: rel_chap_029(G-04 T/B세포 → D-03 DNA손상복구, 심화연결)는 타당하나, "D-03 전체를 필수로 배우라"는 뜻으로 오해되면 안 됨. **핵심은 V(D)J 재조합과 NHEJ 경로의 연결.**

**수정:** rel_chap_029에 안내용 `note` 필드 추가(새 필드 허용):
```json
{
  "relation_id": "rel_chap_029",
  "from_chapter_id": "chap_t_b_cells",
  "to_chapter_id": "chap_dna_damage_repair",
  "relation_type": "심화연결",
  "bidirectional": false,
  "boundary_ref": null,
  "note": "V(D)J 재조합의 DNA 절단·연결에 NHEJ 경로가 관여하는 부분만 심화 연결입니다. D-03 전체가 G-04의 필수 선수는 아닙니다."
}
```
- Kiro가 이 `note`를 심화 학습 링크 옆에 표시할 예정.

## 5. rev_v5_005 — Gemini 조치 불필요 (Kiro 처리 완료)

L-01(데이터 분석)이 E-09(단일세포)에서 "권장 선수"와 "교차적용" 양쪽에 걸쳐 중복 노출될 수 있다는 지적. → **Kiro가 단원 상세 화면에 중복 제거(이미 선수·병렬로 표시된 단원은 관계 섹션에서 제외)를 적용 완료.** 데이터는 그대로 두세요(두 관계의 교육적 의미는 유지).

---

## 6. 제출 방법

- 위 수정을 반영한 **master_skeleton_v6.json 전체**를 제출해 주세요(metadata.version=6, previous_version=5, status="Review Required").
- 변경분을 명확히 보이게 **delta 요약**(v5→v6: 무엇을 왜 바꿨는지)도 함께 주시면 Kiro·ChatGPT 대조가 빨라집니다.
- 바꾸지 말 것: 모든 `id`·`curriculum_code`, 분야 13·단원 111 구조, 선수 그래프(DAG)·parallel 대칭성. 이번 수정은 **제목 텍스트 + 선택적 관계 추가 + note**에 한정됩니다.

## 7. 반영 후 흐름

Gemini v6 제출 → Kiro 기계 재검증(제목 반영·구조 무결성·DAG 유지) + 화면 반영 → ChatGPT **집중 재검토**(B-10 Major 해소 여부 중심, 전면 재검토 아님) → 통과 시 **status: Approved** → 골격 확정 → Sprint 1 — 2단계(B-06-02 산화적 인산화 파일럿 단원) 착수.
