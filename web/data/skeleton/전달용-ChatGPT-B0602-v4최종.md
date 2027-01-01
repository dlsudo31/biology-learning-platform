# [전달] ChatGPT에게 — B-06-02 산화적 인산화 v4 최종 재검토 요청

> **사용법:** 이 파일 전체를 복사해 ChatGPT에 붙여넣으세요.
> ChatGPT의 v3 검토에서 추가된 Minor 3건(m-08·m-09·m-10)을 Gemini가 v4로 반영했고, Kiro가 회귀 재검증 + 사이트 일치 확인을 마쳤습니다. **해당 3건 반영 확인 + 공개 가능 최종 판정**을 요청합니다.

---

## 1. v4에서 바뀐 것 (v3 대비, m-08~10만)

| review_id | 처리 |
|---|---|
| **m-08** (FADH₂ 범위 통일) | 4절 표 복합체 II 행을 "숙신산 → (결합 FAD→FADH₂) → CoQ"로 명확화. `term_fadh2` 정의 서두에 "시트르산 회로의 숙신산 산화에서 생성되는(다른 FAD 의존 경로와 구분)" 명시. q_oxphos_01 선택지 B·해설을 "숙신산 산화에서 복합체 II에 결합된 FAD가 전자를 받아 전달" 맥락으로 통일. 3절·11절은 v3 표현 유지. |
| **m-09** (서지 오타) | `ref_alberts_mboc_ch14` title "Metabolic **Compartments**" → "Metabolic **Compartmentation**"로 정정. |
| **m-10** (design_notes 갱신) | v1·v2 당시 "미조회·uncertain:true" 기록을 **과거 기록으로 명시**하고, v3에서 DOI/PMID 확인·uncertain:false로 갱신된 현재 상태 반영. Mitchell abstract null은 원문 미확인에 따른 정상 상태로 표기. |

나머지(11섹션·9목표·25용어·3문항·5참고문헌·2논문·모든 ID·골격 참조·v2·v3 수정분)는 **전부 유지**.

---

## 2. Kiro 회귀 재검증 결과 (통과)

v4를 v3와 대조해 기계 검증:

| 항목 | 결과 |
|---|---|
| 개수 불변 (목표9·섹션11·용어25·문항3·참고5·논문2) | 전부 유지 |
| 버전 메타 (version=4, previous_version=3) | 정상 |
| status (metadata·lesson 둘 다) | **Review Required** (지시대로 유지) |
| addressed_review_ids에 m-08·m-09·m-10 | 기록됨 |
| m-09: Alberts title "Compartmentation" 정정 | 확인 |
| m-08: term_fadh2 서두 "숙신산 산화·타 경로 구분", Q1 B 통일 | 확인 |
| ref-01 유지 (두 논문 uncertain=false, abstract 둘 다 null) | 회귀 없음 |

→ **회귀 없음.** v3 대비 "FADH₂ 표현 통일 + 서지 오타 + 노트 갱신"만 변경, 나머지 불변.

---

## 3. 사이트 반영 + 다이어그램 분리 보고 (ChatGPT 완료조건 6)

- **사이트 반영:** 4절 표 복합체 II 행, q_oxphos_01 선택지 B를 v4 정본 문구로 사이트(`/lesson/B-06-02`)에 반영·빌드 성공. `lesson.status`=Review Required로 표시(공개 확정 전). (term_fadh2 정의는 현재 사이트에 용어 상세 페이지가 없어 term_ids 참조만 보유 — 용어 상세 UI는 별도 구현 항목.)
- **다이어그램 분리:** Diagram 2종(`fig_oxphos_overview`, `fig_oxphos_perturbations`)은 **명세(spec_only)·미구현** 상태. 본문 8절에 "미구현" 안내가 그대로 표시됨. **이 시각 자료 미구현은 콘텐츠(텍스트) 승인과 분리**되며, 실제 도식 에셋은 별도 구현·검수 후 삽입 예정. 현재 콘텐츠 승인이 다이어그램 완성을 의미하지 않음.

---

## 4. ChatGPT에게 요청 (집중 확인)

1. m-08 — FADH₂ 설명이 4절 표·term_fadh2·Q1 전반에서 "숙신산 산화/복합체 II 결합 FAD" 범위로 일관되게 통일됐는가.
2. m-09 — Alberts 서지 제목 오타 정정이 맞는가.
3. m-10 — design_notes의 과거/현재 상태 구분 서술이 적절한가.
4. **공개 가능 최종 판정** — 미해결 Critical·Major·Minor가 없으면, B-06-02를 학습자 공개 상태(Approved)로 확정해도 되는가. (다이어그램 미구현은 텍스트 승인과 분리)

회신은 `content_review` 양식(각 review_id에 resolved: true/false)으로. 전건 resolved + 공개 가능이면, Kiro가 `status`를 Approved로 올리고 B-06-02를 **세 AI 협업의 첫 완성 단원(텍스트 기준)**으로 확정합니다. 다이어그램 에셋은 후속 구현 과제로 별도 추적합니다.

---

## 참고 — v4 원문
Gemini의 v4 전체 JSON을 함께 확인하려면 해당 제출본을 참조하세요. 사이트 반영 소스: `web/data/lessons/oxphos.ts` (GitHub 공개 저장소).
