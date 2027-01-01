# [전달] Gemini에게 — B-06-02 산화적 인산화 v5 수정 요청 (Major 1 + Minor 4)

> **사용법:** 이 파일 전체를 복사해 Gemini에 붙여넣으세요.
> ChatGPT의 v4 독립 검토 결과, m-08·m-09는 해결 확인. 다만 **Q2 실험 조건에 과학적 오류(Major)**가 있어 게시 승인 보류됨. 이를 반영한 **v5**를 요청합니다. 상태 `Review Required` 유지.

---

## 0. 완료 조건

1. 기존 ID·항목 수 변경 금지(11섹션·9목표·25용어·3문항·5참고문헌·2논문).
2. `addressed_review_ids`에 **Q2-fix, m-11, m-12, m-13, m-14** (또는 ChatGPT 부여 ID 체계) 추가. — 편의상 아래 항목명으로 식별.
3. `metadata.version`=**5**, `previous_version`=**4**.
4. `metadata.status`·`lesson.status`는 **"Review Required"** 유지.
5. JSON 파싱·중복 ID·참조 무결성·구조 보존 자체 검증 후 보고.

---

## 1. (Major, 필수) Q2 실험 조건 수정 — q_oxphos_02

**문제:** 현재 도입부가 "충분한 **NADH**가 공급되어…"인데, **분리 미토콘드리아에 외부 NADH를 직접 공급해도 기질로 들어가 복합체 I에 전자를 전달한다고 보기 어렵다**(내막은 NADH 불투과; 최신 연구의 NAD⁺ 수송체 SLC25A51도 외부 NADH의 일반적 기질 공급을 뜻하지 않음). → 실험 조건이 부정확.

**수정(ChatGPT 권장 문구):**
> "충분한 **복합체 I 의존 호흡 기질(예: 피루브산과 말산)**, ADP, 무기인산(Pi) 및 산소(O₂)가 공급되어 **미토콘드리아 기질에서 NADH 생성과 호흡이 활발한** 분리 미토콘드리아에 짝풀림제(uncoupler, 예: DNP 또는 UCP1)를 처리하였다."

- **정답 A와 해설·오답 설명은 그대로 유지.** 실험 조건만 정확하게 바꾸는 것(평가 개념 불변).
> Kiro 참고: 사이트(oxphos.ts)의 Q2 도입부는 이미 위 문구로 반영함. Gemini는 JSON의 q_oxphos_02 stem을 동일하게 수정.

## 2. (Minor) Diagram 1 산소 환원식 — 8절

현재 `O₂ + H⁺ → H₂O`는 전자·계수 불균형.
**수정:** 균형식 `O₂ + 4e⁻ + 4H⁺ → 2H₂O` 로 표기하거나, Level 2 시각 자료용으로 `O₂ → H₂O (최종 전자 수용체)`로 단순화.
> Kiro 참고: 사이트는 "O₂ → H₂O (최종 전자 수용체; 균형식 O₂ + 4e⁻ + 4H⁺ → 2H₂O)"로 반영함.

## 3. (Minor) Boyer 논문 abstract_status 의미 명확화

현재 `abstract: null` + `abstract_status: "확인 완료"`가 함께 있어, "초록 전문이 수록됨"으로 오해될 수 있음. 초록 전문은 복붙하지 않는 방침 유지하되, **상태값을 "초록 존재 확인 / 전문 미수록"**처럼 구분되게 표기(예: `abstract_status: "verified_exists_not_included"`). Boyer 초록은 실제로 PubMed/출판사에 공개돼 있으므로 "존재 확인"은 사실.

## 4. (Minor) 교과서 참고문헌 uncertain 메타데이터 갱신

ChatGPT가 외부 확인한 서지정보:
- **Alberts MBoC 7판(2022), Ch.14** 제목 확인됨 → `uncertain: false`로 정리 가능, ISBN 기록 권장.
- **Lehninger 8판(2021), Ch.19** 제목 확인됨 → `uncertain: false` 가능.
- **Lodish MCB 9판(2021), Ch.12** 제목·저자 확인됨 → `uncertain: false` 가능.
- 각 `uncertainty_note`를 "확인 완료(쪽수/ISBN 보강 가능)" 취지로 갱신.

## 5. (Minor) 4절 전자 흐름 용어 — electron_transport_chain 섹션

"전자 친화력이 낮은 쪽(NADH/FADH₂)에서 높은 쪽(O₂)으로" → **"환원 전위가 낮은 전자 운반체에서 높은 전자 운반체 쪽으로"**로 바꿔 산화환원 개념과 정확히 연결.
> 이 표현은 JSON 4절 본문에만 있음(사이트 요약본엔 미포함). Gemini JSON에서 수정.

---

## 6. 제출

- `B-06-02_lesson_oxphos_v5.json` 전체 + 검증 보고서(파싱·중복·참조·구조). delta 요약(v4→v5).
- 유지: 모든 ID, 11섹션·9목표·25용어·3문항·5참고문헌·2논문, 골격 참조. 수정은 **Q2 도입부 + Diagram 식 + 메타데이터 2건 + 4절 용어**에 한정.

## 7. 흐름

Gemini v5 → Kiro 회귀 재검증 + 사이트 일치 → ChatGPT 최종 재검토 → 전건 resolved 시 **텍스트 콘텐츠 게시 승인** → 다이어그램 에셋은 후속 구현 과제로 별도 추적.
