# Kiro 기술 검증 보고서 — Sprint 1 Master Skeleton v4

작성: Kiro(개발 총괄) | 상태: Review Required 유지
검증 방식: v4 JSON을 Python 파서로 전수 기계 검증 + 현재 사이트 코드(/projects/sandbox/web) 실제 점검.

> **원칙 준수:** 구현 여부를 추정하지 않고 실제 코드·파일을 확인해 보고합니다. 교육 데이터는 변경하지 않았습니다.

---

## 0. 먼저 — 현재 구현 수준 (매우 중요)

ChatGPT의 질문 A~F는 대부분 "DB·UI에서 chapter_relations가 지원되는가"를 묻습니다. 정직한 현황:

- **현재 사이트에는 DB가 없습니다.** 데이터는 로컬 TypeScript 파일(`web/data/curriculum.ts`)에 `subjects`(13)와 `chapters`(111)만 담겨 있습니다. (아키텍처 설계서대로 "초반 로컬, 콘텐츠 먼저" 단계)
- **`chapter_relations`·`chapter_prerequisites`·`parallel_with`·`boundary_ref`를 쓰는 테이블도, 화면도 아직 없습니다.** (`grep` 결과 0건)
- Prisma/스키마 파일 없음.

따라서 A~F의 다수 항목은 "통과/실패"가 아니라 **"미구현(설계는 가능, 아직 안 만듦)"**이 정확한 상태입니다. 이는 결함이 아니라 현재 Phase(골격 렌더링)에서 의도된 범위입니다.

---

## 1. v4 JSON 기계 재검증 결과 (파서 실행)

| 항목 | 결과 |
|---|---|
| JSON 파싱 | 성공 |
| chapter_prerequisites 수 | 111 (전 단원 커버) |
| requires ↔ parallel_with 상충 | **0건** (v3의 31건 → 전부 해소 확인) |
| 통합 그래프(required+recommended) 순환 | **없음 — 완전 DAG** (m-1 순환 해소 확인) |
| chapter_relations 수 | 23 |
| relation_id 중복 | 없음 |
| relation의 chapter 참조 | 전부 유효 |
| boundary_ref 참조 | null 또는 유효 boundary (오류 0) |
| 동일 단원쌍 중복 relation | 없음 |
| relation_type 분포 | 심화연결 7 / 상호보완 7 / 직접응용 5 / 교차적용 3 / 경계구분 1 = 23 |
| parallel_with 비대칭 | 18건 (ChatGPT 검출치와 일치 — 교육 데이터 영역, Gemini 담당) |

→ **Gemini의 v4 수정은 M-1·m-1·m-2·m-3 모두 반영되었고, 기계 검증상 상충·순환이 사라졌습니다.** 데이터 품질은 v3보다 확실히 개선.

---

## 2. ChatGPT 요청 A~F 응답 (요청 표 형식)

> 필드명 참고: ChatGPT 요청서는 `source_chapter_id`/`target_chapter_id`로 표기했으나, Gemini v4 실제 JSON은 `from_chapter_id`/`to_chapter_id`입니다. 동일 개념이며, 구현 시 이 이름으로 매핑합니다.

| 검증 항목 | 상태 | 근거 및 코드 위치 | 필요한 수정 |
|---|---|---|---|
| DB 테이블 및 필드 | **미구현** | DB 자체가 없음(`web/data/curriculum.ts`의 TS 배열만 존재, prisma 없음) | 아래 3장 스키마 신설 |
| relation_type enum | **미구현** | enum/validation 코드 없음 | 5종(`심화연결·상호보완·직접응용·교차적용·경계구분`) enum 신설 |
| boundary_ref null | **데이터는 정상** / 코드 미구현 | JSON에서 null 허용·참조 유효(파서 확인). 저장/표시 코드는 없음 | nullable 컬럼 + null 안전 렌더링 |
| bidirectional UI | **미구현** | 관계를 쓰는 화면 없음 | 조회 시 양방향 처리 로직(아래 5장 권고) |
| parallel_with 비대칭 | **코드 미구현** / 데이터 18건 비대칭 | 현재 parallel_with를 쓰는 화면 없음 | 교육 데이터는 Gemini, 코드는 "양방향 조회"로 비대칭 흡수(아래 6장) |
| 회귀 테스트 | **부분 실행** | 사이트 빌드·렌더링은 통과(아래 7장). 관계 기능은 미구현이라 해당 테스트 없음 | 관계 기능 구현 시 테스트 추가 |

---

## 3. 검증 A — chapter_relations DB 스키마 (현재 없음 → 제안)

현재 테이블 없음. 신설 시 권고 스키마(설계서 02 문서에 테이블로 추가 예정):

```
Table: chapter_relations
- relation_id        TEXT PRIMARY KEY            (unique 보장)
- from_chapter_id    TEXT NOT NULL  FK -> chapters.id
- to_chapter_id      TEXT NOT NULL  FK -> chapters.id
- relation_type      TEXT NOT NULL  CHECK in (심화연결,상호보완,직접응용,교차적용,경계구분)
- bidirectional      BOOLEAN NOT NULL DEFAULT false
- boundary_ref       TEXT NULL      FK -> scope_boundaries.boundary_id
- UNIQUE (from_chapter_id, to_chapter_id, relation_type)   // 동일쌍·동일유형 중복 방지
```

ChatGPT 질문별 답:
1. 테이블 정의됨? → **아니오(미구현).** 위가 제안.
2. 6개 필드 저장 가능? → 스키마 신설 시 전부 가능.
3. from/to가 chapters FK? → 제안에 포함(외래키).
4. relation_id unique? → PRIMARY KEY로 보장.
5. 동일 단원쌍 중복 방지? → `UNIQUE(from,to,relation_type)` 제약. (파서로 현재 데이터에 중복쌍 0건 확인)
6. bidirectional Boolean 검증? → BOOLEAN 타입 + 앱 레벨 타입(`boolean`)으로 검증.
7. migration 필요? → **예.** 지금은 DB가 없으니, DB 도입 시점(Phase 4 또는 그 전에 관계 기능이 필요할 때)에 최초 migration으로 생성.

---

## 4. 검증 B — `직접응용` relation_type

1. DB enum에 포함? → DB 없음. 신설 enum에 **포함 예정**(5종 중 하나).
2. 백엔드 validation 허용? → 아직 없음. enum 정의 시 포함.
3. 프런트 표시 가능? → 관계 표시 UI 자체가 없음. 구현 시 5종 라벨·색 매핑 추가.
4. 파싱/저장에서 거부·누락? → 파서로 확인 결과 **거부·누락 없음**(5건 정상 인식).
5. UI에서 다른 유형과 구별? → 미구현. 구현 시 유형별 배지 색으로 구분 권고.

필요 수정 위치(구현 시): DB CHECK 제약, 앱 타입 `type RelationType = "심화연결"|"상호보완"|"직접응용"|"교차적용"|"경계구분"`, UI 라벨 매핑.

---

## 5. 검증 C — boundary_ref null & bidirectional

**boundary_ref null:**
1. nullable 정의? → 제안 스키마에서 **NULL 허용**.
2. null 저장/조회 정상? → DB 미구현이나, JSON상 null 13/23건 외(10건 null, 13건 값) 파서 정상 처리.
3. 프런트에서 `"null"` 문자열 오표시? → 렌더링 코드 없음. 구현 시 `boundary_ref ?? null` 처리로 문자열화 방지 권고.
4. relation_type별 필수 조건? → 데이터 관찰: `경계구분`·`심화연결`(경계 관련)·`교차적용`·`상호보완` 중 경계 3쌍은 boundary_ref 보유, `직접응용`은 전부 null. **권고 규칙:** `경계구분`은 boundary_ref 필수, 그 외는 선택. (강제 검증은 구현 시 추가)
5. null 비허용 기존 코드? → 없음(코드 자체 없음).

**검증 D — bidirectional UI:**
- 현재 관계 표시 화면 없음 → 실제 UI 동작 **테스트 불가(미구현)**.
- 설계 권고: **역방향 레코드를 중복 저장하지 말 것.** `bidirectional=true`면 저장은 1건(from→to)만 하고, **조회 시 양방향으로 처리**(from이든 to든 매칭). `bidirectional=false`면 from→to 단방향만 노출. 이러면 데이터 중복 없이 상황 1/2를 모두 만족.

---

## 6. 검증 E — parallel_with 비대칭 18건

1. 현재 UI가 parallel_with를 어느 방향 조회? → **조회 안 함(미구현).**
2. A에 B 있으면 B에서도 A 표시? → 미구현.
3. 양방향 두 번 저장 구조? → 권고: **아니오.** 한 번만 저장하고 조회 시 양방향 처리.
4. 단방향 저장 시 한쪽만 노출? → 현재 코드 기준 해당 없음. 구현 시 "양방향 조회"면 비대칭 18건이어도 양쪽 노출됨.
5. Gemini가 양방향 추가 시 중복? → **양방향 조회로 구현하면 Gemini가 역방향을 추가할 필요가 없음.** 만약 Gemini가 양쪽에 다 넣고 코드도 양방향 조회면 중복 노출 위험 → 구현 시 dedupe(중복 제거)로 방지 권고.

> **핵심 권고:** parallel_with의 비대칭 18건은 **코드를 "양방향 조회"로 만들면 교육 데이터를 바꾸지 않고도 자동 해소**됩니다. Gemini가 굳이 역방향 18건을 추가하지 않아도 됩니다. (이 점을 ChatGPT·Gemini에 공유 권장)

---

## 7. 검증 F — 회귀 테스트

현재 실제로 존재하는 기능에 대해서만 테스트 수행(없는 기능은 "미실행" 표기).

| 테스트 | 상태 | 비고 |
|---|---|---|
| JSON import/parsing (v4) | 통과 | 파서로 4블록 통합 파싱 성공 |
| 111개 단원 데이터 로딩 | 통과 | 사이트가 13분야·111단원 렌더링(빌드 성공, 페이지 HTTP 200) |
| chapter_relations 23건 저장/조회 | **미실행** | 저장소(DB)·기능 미구현 |
| 5종 relation_type 처리 | **미실행** | 미구현 |
| boundary_ref null 처리 | 데이터 검증만 통과 | 저장/표시 미구현 |
| bidirectional true/false | **미실행** | 미구현 |
| 존재하지 않는 chapter 참조 차단 | 데이터 검증 통과 | 파서로 참조 무결성 확인(위반 0). 런타임 차단 코드는 DB 도입 시 |
| 중복 relation_id 차단 | 데이터 검증 통과 | 중복 0 확인. 제약은 DB 도입 시 |
| 기존 requires/parallel_with 기능 | **미구현** | 데이터만 있고 화면 기능 없음 |
| 선수 그래프 검증 로직 | 통과(스크립트) | `validate_v4.py`로 DAG·상충 검증 |
| 사이트 빌드·렌더링 회귀 | 통과 | 대시보드·교과서·단원목록 정상 |

---

## 8. 남은 기술적 위험 요소

1. **관계 기능은 전부 미구현** — chapter_relations/prerequisites/parallel_with를 화면에 쓰려면 별도 구현 필요. 현재 골격은 목차 렌더링까지만.
2. **필드명 불일치** — ChatGPT 요청서 `source/target` vs Gemini JSON `from/to`. 구현 시 `from/to`로 통일.
3. **parallel_with 비대칭** — 데이터로 풀지 말고 "양방향 조회" 코드로 흡수하는 것이 효율적(6장).
4. **DB 전환 시점** — 지금 전부 로컬. 관계·학습기록이 실제 필요해지면 Supabase+Prisma로 migration.

---

## 9. 결론

- **v4 데이터: 기계 검증 전면 통과**(상충 0, 통합 DAG, 관계 23건 무결). v3 결함 모두 해소.
- **chapter_relations의 DB/UI 지원: 현재 미구현**이며, 이는 현 Phase의 의도된 범위. 위 3~6장이 구현 설계.
- **상태는 Review Required 유지.** ChatGPT의 v5 독립 교육 재검토 전까지 최종 승인 아님.
- **병렬 작업 가능:** Gemini의 비대칭 18건 처리를 기다리지 않고도, Kiro는 "양방향 조회" 전제로 관계 UI를 설계·구현할 수 있음.
