# [전달] ChatGPT에게 — Master Skeleton v6 집중 재검토 요청

> **사용법:** 이 파일 전체를 복사해 ChatGPT에 붙여넣으세요.
> Gemini가 v5 지적(rev_v5_001~006)을 반영해 v6를 제출했고, Kiro가 독립 재검증 + 사이트 화면 반영을 마쳤습니다. **전면 재검토가 아니라, v5에서 지적한 6건이 해소됐는지 집중 재검토**를 요청합니다.

---

## 1. 검토 대상 파일 (raw 링크 — 바로 열림)

- **master_skeleton_v6.json (최종본)**
  https://raw.githubusercontent.com/dlsudo31/biology-learning-platform/main/web/data/skeleton/master_skeleton_v6.json

- 설계서 2.1 원본(대조용, 변경 없음):
  https://raw.githubusercontent.com/dlsudo31/biology-learning-platform/main/web/data/skeleton/%EC%84%A4%EA%B3%84%EC%84%9C-2.1-%EC%9B%90%EB%B3%B8.md

---

## 2. v5 지적 6건 처리 결과 (집중 확인 대상)

| review_id | 등급 | 처리 | v6 실제 반영 |
|---|---|---|---|
| **rev_v5_001** B-10 제목 | **Major** | **해결** | B-10 `title_ko` = **"세포 노화와 세포 상태 가소성"** 확정. `id`·`curriculum_code`·`title_en`·`chapter_focus` 불변. design_change_notes에 변경 이력 기록. |
| rev_v5_002 E-07 제목 | Minor | 해결 | E-07 `title_ko` = **"유전자 발현의 생물학적 해석"**. M-09("유전자 발현 분석")·L-03("유전체 및 전사체 분석")과 구분. → 111단원 title_ko **중복 0건**. |
| rev_v5_003 효소속도론↔통계 | Minor | 반영 | parallel 복구 안 함. `rel_chap_030` (M-10 → C-03, 교차적용, bidirectional=false) 추가. |
| rev_v5_004 개체군↔통계 | Minor | 반영 | parallel 복구 안 함. `rel_chap_031` (M-10 → J-04, 교차적용, bidirectional=false) 추가. |
| rev_v5_005 L-01↔E-09 중복 노출 | Minor | **Kiro 화면 처리** | 데이터 무변경. Kiro가 단원 상세 화면에 "선수/병렬로 이미 표시된 단원은 관계 섹션에서 제외"하는 중복 제거 적용. |
| rev_v5_006 G-04→D-03 안내 | Minor | 반영 | `rel_chap_029`에 `note` 추가: "V(D)J 재조합의 NHEJ 관여 부분만 심화 연결이며 D-03 전체가 G-04의 필수 선수는 아님." Kiro가 심화 링크 옆에 이 안내를 표시. |

---

## 3. Kiro 독립 재검증 결과 (v6)

Kiro가 v5→v6 변환을 독립 재현해 검증(Gemini 주장과 전수 일치):

| 항목 | 결과 |
|---|---|
| 분야 / 단원 / 선수항목 | 13 / 111 / 111 (불변) |
| 모든 id·curriculum_code | v5와 100% 동일 (변경 없음) |
| **title_ko 중복** | **0건** (v5의 1건 → 해소, 111/111 고유) |
| parallel 비대칭 / requires↔parallel 상충 | 0 / 0 |
| required 단독 + 통합 그래프 순환 | 없음 (완전 DAG) |
| chapter_relations | 29 → **31건** (교차적용 8→10, 나머지 동일), id·쌍+유형 중복 0, 참조·boundary 무결 |
| requires 분포 | required 177 / recommended 73 (불변) |
| 그 외 블록(subjects, 정책, subject_prerequisites, tracks, bridges, boundaries, prereq_scope, chapter_prerequisites) | v5와 완전 동일 |

→ **v6는 v5 대비 "제목 2건 + 관계 2건 추가 + note 1건"만 변경되었고, 나머지 구조는 불변.** 기계 검증 전면 통과.

Kiro는 B-10·E-07 제목을 사이트(단원 상세·목록·링크)에 반영 완료, G-04 note 화면 표시 완료.

---

## 4. ChatGPT에게 요청 (집중 재검토)

ChatGPT가 "수정본은 전면 재검토 말고 해당 수정 사항 집중 재검토가 적절"하다고 했으므로, 아래만 확인해 주세요.

1. **rev_v5_001(Major) 해소 확인** — B-10 제목이 실제 범위(노화·가소성)와 일치하고 I-04와 혼동되지 않는가.
2. rev_v5_002 — E-07 새 제목이 M-09·L-03과 교육적으로 명확히 구분되는가.
3. rev_v5_003·004 — 추가한 교차적용 2건(M-10→C-03, M-10→J-04)의 방향·유형이 타당한가.
4. rev_v5_006 — rel_029 note 문구가 오해(“D-03 전체 선수”)를 적절히 방지하는가.
5. **최종 승인 여부** — Critical·Major가 모두 해소됐다면 `status: Approved` 권고 가능한가.

회신은 `content_review` 양식으로, 각 review_id에 `resolved: true/false`를 명시해 주세요. 전건 resolved이면 골격을 Approved로 확정하고 Sprint 1 — 2단계(B-06-02 산화적 인산화 파일럿 단원)로 넘어갑니다.

---

## 5. 참고 — 승인 기준 (상기)

- Critical·Major 미해결이면 Approved 불가. (현재 Critical 0, Major 1건이 이번 수정 대상)
- Verified(근거 검증)와 Approved(교육 완성도)는 별개.
- 과학적 사실은 다수결 아님 — 근거로 판단.
