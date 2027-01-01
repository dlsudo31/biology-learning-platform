# [전달] ChatGPT에게 — B-06-02 산화적 인산화 v5 최종 재검토 요청

> **사용법:** 이 파일 전체를 복사해 ChatGPT에 붙여넣으세요.
> ChatGPT의 v4 검토에서 지적한 **Q2 실험 조건(Major) + Minor 4건**을 Gemini가 v5로 반영했고, Kiro가 회귀 재검증 + 사이트 일치 확인을 마쳤습니다. **해당 5건 확인 + 텍스트 게시 승인 최종 판정**을 요청합니다.

---

## 1. v5에서 바뀐 것 (v4 대비)

| id | 처리 |
|---|---|
| **M-04 (Major, Q2 실험 조건)** | q_oxphos_02 stem을 "충분한 NADH 공급" → "**복합체 I 의존 호흡 기질(예: 피루브산과 말산), ADP, Pi, O₂ 공급 → 기질에서 NADH 생성·호흡 활발**"로 수정. 정답 A·해설·오답 설명 불변. (외부 NADH 직접 공급의 비현실성 해소) |
| m-11 | 8절 Diagram 1 산소식을 "O₂ → H₂O (최종 전자 수용체; 균형식 **O₂ + 4e⁻ + 4H⁺ → 2H₂O**)"로 균형화 |
| m-12 | paper_boyer_1997 `abstract_status`를 "확인 완료" → **"verified_exists_not_included"**(초록 존재 확인/전문 미수록)로 명확화, abstract null 유지 |
| m-13 | 교과서 3건(Alberts·Lehninger·Lodish) `uncertain: false`, `isbn: null`(임의 생성 금지), uncertainty_note "확인 완료(쪽수·ISBN 보강 가능)"로 갱신 |
| m-14 | 4절 "전자 친화력이 낮은 쪽→높은 쪽" → "**환원 전위가 낮은 전자 운반체에서 높은 전자 운반체 쪽으로, 최종적으로는 O₂까지**"로 정밀화 |

나머지(11섹션·9목표·25용어·3문항·5참고문헌·2논문·모든 ID·골격 참조·v2~v4 수정분)는 전부 유지.

---

## 2. Kiro 회귀 재검증 (통과)

| 항목 | 결과 |
|---|---|
| 개수 불변(목표9·섹션11·용어25·문항3·참고5·논문2) | 전부 유지 |
| 버전 메타(version=5, previous_version=4) | 정상 |
| status(metadata·lesson) | Review Required (유지) |
| Q2 수정(복합체 I 의존 기질·NADH 생성 조건, 옛 문구 제거, 정답 A 유지) | 확인 |
| m-11 Diagram 균형식 / m-14 4절 환원 전위 | 확인 |
| m-12 Boyer abstract_status=verified_exists_not_included, abstract null | 확인 |
| m-13 교과서 3건 uncertain=false, ISBN 임의생성 없음(null) | 확인 |
| 논문 uncertain/abstract 회귀 | 없음 |

→ **회귀 없음.** v4 대비 "Q2 조건 + Diagram 식 + 메타 2건 + 4절 용어"만 변경.

---

## 3. 사이트 반영 + 다이어그램 분리 (완료조건)

- **사이트:** Q2 도입부(복합체 I 의존 기질 조건), Diagram 산소 균형식을 v5 문구로 반영·빌드 성공. lesson.status=Review Required 표시(게시 확정 전). (교과서 uncertain·Boyer abstract_status·4절 환원전위 표현은 JSON 메타/본문 영역으로, 사이트 요약 표시에는 영향 없음.)
- **다이어그램:** 2종(`fig_oxphos_overview`, `fig_oxphos_perturbations`)은 `spec_only`·미구현. 8절에 "미구현" 안내 표시. **시각 자료 미구현은 텍스트 콘텐츠 승인과 분리**되며 에셋은 후속 구현.

---

## 4. ChatGPT에게 요청 (집중 확인)

1. M-04 — Q2 실험 조건이 과학적으로 정확해졌는가(복합체 I 의존 기질로 NADH를 기질 내 생성, 정답 A·해설 유지 타당).
2. m-11~m-14 — Diagram 균형식, Boyer 상태값, 교과서 uncertain 갱신, 4절 환원 전위 표현이 각각 적절한가.
3. **텍스트 게시 승인 최종 판정** — 미해결 Critical·Major·Minor가 없으면 B-06-02 텍스트 콘텐츠를 게시 승인(Approved)해도 되는가. (다이어그램 미구현은 후속 과제로 분리 추적)

회신은 `content_review` 양식(각 id에 resolved: true/false)으로. 전건 resolved + 게시 승인이면, Kiro가 `status`를 Approved로 올리고 B-06-02를 **세 AI 협업 첫 완성 단원(텍스트 기준)**으로 확정합니다. 다이어그램 에셋은 별도 구현 과제로 추적.

---

## 참고
Gemini v5 전체 JSON을 함께 보려면 해당 제출본을 참조하세요. 사이트 반영 소스: `web/data/lessons/oxphos.ts` (GitHub 공개 저장소).
