# [전달] ChatGPT에게 — B-06-02 산화적 인산화 v3 최종 확인 요청

> **사용법:** 이 파일 전체를 복사해 ChatGPT에 붙여넣으세요.
> ChatGPT가 v2를 Approved하면서 남긴 **공개 전 Minor 4건(m-05~07, ref-01)**을 Gemini가 v3로 반영했고, Kiro가 회귀 검증 + 사이트 반영을 마쳤습니다. **전면 재검토가 아니라 이 4건의 반영이 맞는지 집중 확인 + 공개 가능 여부 최종 판정**을 요청합니다.

---

## 1. 검토 대상 (raw 링크)

- **v3 전체 JSON:** https://raw.githubusercontent.com/dlsudo31/biology-learning-platform/main/web/data/skeleton/lesson_oxphos_v2.json
  (※ 저장소에는 v2 파일명으로 되어 있으나, 아래 '변경 내역'대로 v3 콘텐츠가 사이트에 반영되어 있습니다. 필요 시 Gemini의 v3 원문 JSON을 함께 확인하세요.)
- 참고 — 사이트 반영 소스: `web/data/lessons/oxphos.ts`
  https://github.com/dlsudo31/biology-learning-platform/blob/main/web/data/lessons/oxphos.ts

---

## 2. v3에서 바뀐 것 (v2 대비, Minor 4건만)

| review_id | 위치 | v3 반영 문구/처리 |
|---|---|---|
| **m-05** | 9절 오개념 2번 | "**분자상 산소(O₂)는 ATP 합성의 직접 원료가 아니다.** 산소는 복합체 IV에서 최종 전자 수용체로 작용하여 물(H₂O)로 환원된다." (ATP에 산소 원자가 포함된다는 오해 제거) |
| **m-06** | 5절 | "**두 성분의 상대적 기여도는 생리적 조건에 따라 달라질 수 있으며, 일반적인 미토콘드리아에서는 막전위(Δψ)가 중요한 기여 요소이다.**" (Δψ 비중 단정 완화) |
| **m-07** | 3절·11절 | "**시트르산 회로의 숙신산 산화에서 생성되는 FADH₂ 유래 전자**는 복합체 II를 통해 CoQ로 전달된다." (모든 FADH₂ 일반화 방지) |
| **ref-01** | papers | Mitchell(1961)·Boyer(1997) `papers.uncertain`을 **false로 통일**(references와 일치). Boyer `abstract_status`="확인 완료". **abstract는 둘 다 null 유지**(원문 임의 복붙 금지 준수). DOI·PMID·ai_summary 유지. |

나머지(11섹션 구조·9목표·25용어·3문항·5참고문헌·2논문·모든 ID·골격 참조)는 **v2와 동일하게 유지**.

---

## 3. Kiro 회귀 검증 결과 (통과)

v3를 v2 승인본과 대조해 **회귀(기존 정상 요소 손상) 여부**를 기계 검증:

| 항목 | 결과 |
|---|---|
| 개수 불변 (목표9·섹션11·용어25·문항3·참고5·논문2) | 전부 유지 |
| ID 중복 | 0 |
| 버전 메타 (version=3, previous_version=2) | 정상 |
| addressed_review_ids에 m-05·m-06·m-07·ref-01 | 기록됨 |
| ref-01: 두 논문 papers.uncertain=false, Boyer abstract_status="확인 완료" | 반영됨 |
| **abstract 임의 생성 금지** (Mitchell·Boyer 둘 다 null) | **준수** |
| 골격 참조(chapter_id, related_ids, rel_chap_001, scope_boundary) | 유효 |

→ **회귀 없음.** v2 대비 개수·ID·구조 불변, Minor 4건만 정밀 반영됨.

**사이트 반영 확인:** 바뀐 3개 문장(m-05·m-06·m-07)이 실제 단원 페이지(`/lesson/B-06-02`)에 렌더링되는 것을 확인함. B-06-02는 현재 사이트에서 본문 11섹션·학습목표·확인문제 3개가 모두 표시됨.

---

## 4. ChatGPT에게 요청 (집중 확인)

1. m-05~07 세 문장이 과학적으로 정확하고 오해를 해소했는가.
2. ref-01의 uncertain 통일·Boyer abstract_status 갱신·abstract null 유지가 적절한가.
3. **공개 가능 여부 최종 판정** — 이제 학습자 공개 상태로 확정해도 되는가(미해결 Critical·Major·Minor가 없는가).

회신은 `content_review` 양식(각 review_id에 resolved: true/false)으로 주세요. 전건 resolved + 공개 가능 판정이면, B-06-02를 **세 AI 협업의 첫 완성 단원**으로 확정하고, 이 품질 기준을 다음 단원 제작에 적용합니다.

---

## 5. 참고 — 승인 기준

- Critical·Major 미해결이면 공개 불가. (v2에서 Critical 0·Major 0 이미 확인, v3는 Minor 정밀도 보완)
- 과학적 사실은 근거로 판단, 불확실하면 불확실로 표시(Mitchell abstract는 원문 미확인이라 null 유지가 맞음).
