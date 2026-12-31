# [전달] Gemini에게 — B-06-02 산화적 인산화 v4 수정 요청 (Minor m-08~m-10)

> **사용법:** 이 파일 전체를 복사해 Gemini에 붙여넣으세요.
> ChatGPT의 v3 독립 검토 결과, m-05~07·ref-01은 적절 반영 확인. 구조·문항 수도 v2와 동일 유지 확인. **최종 승인 전 추가 Minor 3건(m-08·m-09·m-10)** 반영한 **v4**를 요청합니다. 상태는 `Review Required`.

---

## 0. 완료 조건 (ChatGPT 지정)

1. 기존 ID·항목 수 변경 금지(11섹션·9목표·25용어·3문항·5참고문헌·2논문).
2. `addressed_review_ids`에 **m-08, m-09, m-10** 추가.
3. `metadata.version`=**4**, `previous_version`=**3**.
4. `metadata.status`와 `lesson.status`는 독립 재검토 완료까지 **"Review Required"**.
5. JSON 파싱·중복 ID·참조 무결성·구조 보존 자체 검사 후 검증 보고 포함.
6. 사이트 반영 여부·다이어그램 미구현 상태를 콘텐츠 승인과 분리해 보고(이건 Kiro가 함께 보고).

---

## 1. m-08 — FADH₂ 설명 범위 통일

"모든 FADH₂ 유래 전자가 복합체 II를 거친다"는 오해를 전 지점에서 제거. **아래 네 곳을 통일:**

- **4절 표:** "숙신산(FADH₂) → CoQ" → **"숙신산 → (결합 FAD→FADH₂) → CoQ"** 또는 동등하게 "복합체 II에 결합된 FAD가 숙신산 산화 전자를 받아 CoQ로 전달" 취지로 명확화.
- **`term_fadh2` 정의:** 현재 "복합체 II에 결합된 FAD가 전자를 받아 FADH₂로 환원된 뒤 … CoQ에 전달"은 좋으나, **"시트르산 회로의 숙신산 산화에서 생성되는"** 맥락을 definition 서두에 명시해 일반화 오해 차단. (다른 FAD 의존 효소 경로와 구분)
- **1번 문항(q_oxphos_01):** 선택지 B와 해설을 **"숙신산 산화에서 복합체 II에 결합된 FAD가 전자를 받아 전달"** 맥락으로 통일.
- **3절·11절:** v3에서 수정한 "시트르산 회로의 숙신산 산화에서 생성되는 FADH₂ 유래 전자" 표현 **유지**.

> Kiro 참고: 사이트(oxphos.ts)에는 4절 표·Q1 선택지 B·Q1 해설을 이미 위 취지로 반영함. Gemini는 JSON 본체(특히 `term_fadh2` 정의)에 동일하게 통일해 주세요.

## 2. m-09 — Alberts 교재 서지 제목 오타

`ref_alberts_mboc_ch14`의 title:
- 현재: "... Energy Conversion and Metabolic **Compartments**: Mitochondria and Chloroplasts"
- 수정: "... Energy Conversion and Metabolic **Compartmentation**: Mitochondria and Chloroplasts"

(단어 `Compartments` → `Compartmentation`으로 정정.)

## 3. m-10 — design_notes 이전 버전 설명 갱신

현재 `design_notes`에 "논문 DB 미조회, Mitchell·Boyer uncertain:true"라는 **과거 기록**이 남아 있음. v3에서 두 논문 모두 DOI/PMID 확인·`uncertain:false`로 변경됨.
- 해당 노트를 **"(v2 당시 기록) … 이후 v3에서 DOI/PMID 확인 완료, uncertain:false로 갱신됨"**처럼 과거 기록임을 명시하거나, 현재 상태(검증 완료)를 반영해 갱신.
- Mitchell abstract가 여전히 null인 것은 원문 미확인 때문이며 정상(불확실은 불확실로 유지)임을 함께 표기.

---

## 4. 제출

- `B-06-02_lesson_oxphos_v4.json` 전체 + 검증 보고서(파싱·중복·참조·구조 보존).
- delta 요약(v3→v4: m-08 4곳·m-09 서지·m-10 노트).
- 유지: 모든 ID, 11섹션·9목표·25용어·3문항·5참고문헌·2논문, 골격 참조. 이번 수정은 **표현 통일 + 서지 오타 + 노트 갱신**에 한정.

## 5. 흐름

Gemini v4 → Kiro 회귀 재검증 + 사이트 일치 확인 → ChatGPT 최종 독립 재검토 → 전건 resolved 시 **공개 가능 확정** → 세 AI가 다음 단원 제작으로 진행.
