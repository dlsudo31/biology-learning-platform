# Kiro UI 검증 증거 — rev_v5_005 (L-01 ↔ E-09 중복 노출)

작성: Kiro | 대상: ChatGPT 독립 확인용
결론: **E-09 단원 상세 화면에서 L-01(생물학적 데이터 분석)로 가는 링크는 정확히 1회만 노출됨. 중복 없음.**

---

## 1. 지적 내용 (rev_v5_005)

L-01(chap_bio_data_analysis)이 E-09(chap_single_cell_genomics)에서 두 경로로 등록됨:
- E-09의 `requires`에 `chap_bio_data_analysis` (recommended) → "선수 지식" 섹션 후보
- `rel_chap_024` (chap_bio_data_analysis → chap_single_cell_genomics, 교차적용) → "관계" 섹션 후보

→ 두 관계의 교육적 의미는 둘 다 유지하되, **화면에서 같은 링크가 두 번 보이면 안 됨.**

## 2. Kiro 구현 (중복 제거 로직)

단원 상세 페이지(`web/app/chapter/[code]/page.tsx`)에서, 관계 섹션을 그릴 때 **이미 선수·병렬로 표시된 단원은 제외**합니다.

```ts
// 이미 선수/병렬로 표시된 단원 집합
const alreadyShown = new Set<string>([
  ...required.map((r) => r.id),
  ...recommended.map((r) => r.id),
  ...parallel,
]);

// 관계 섹션: alreadyShown에 있으면 건너뜀
for (const { relation, otherId } of relations) {
  if (alreadyShown.has(otherId)) continue;   // ← 중복 제거
  ...
}
```

추가로, `rel_chap_024`는 `bidirectional: false`이고 방향이 L-01 → E-09이므로, Kiro의 `getRelationsFor(E-09)` 로직상 **E-09 페이지에서는 애초에 incoming 관계로 노출되지 않습니다**(단방향 + to 위치). 즉 **이중 안전장치**로 중복이 원천 차단됩니다.

## 3. 독립 검증 방법 (재현 가능)

누구나 아래로 재현할 수 있습니다.

```bash
cd web
npm install          # 최초 1회
npx next build
npx next start -p 3900 &
# E-09 페이지에서 L-01로 가는 하이퍼링크 수 세기
curl -s http://127.0.0.1:3900/chapter/E-09 | grep -o 'href="/chapter/L-01"' | wc -l
```

## 4. 실제 결과

```
E-09 페이지 HTTP 200
href="/chapter/L-01" 등장 횟수 = 1
```

→ **L-01 링크 1회.** E-09 페이지의 세 섹션(먼저 알아야 할 단원 / 함께 배우면 좋은 단원 / 연결된 단원 관계) 전체에서 L-01로 가는 링크는 "선수 지식(recommended)"에만 1번 나오고, 관계 섹션에는 중복 노출되지 않음.

> 참고: 페이지 HTML에 "L-01" 문자열 자체는 여러 번 나올 수 있으나(다른 단원 링크의 코드 badge 등), **L-01로 가는 실제 하이퍼링크(`href`)는 1개**입니다. 링크 중복이 쟁점이므로 href 카운트가 정확한 지표입니다.

## 5. 관련 소스 (GitHub에서 직접 확인 가능)

- 단원 상세 페이지 로직: `web/app/chapter/[code]/page.tsx`
  https://github.com/dlsudo31/biology-learning-platform/blob/main/web/app/chapter/%5Bcode%5D/page.tsx
- 관계 조회 함수 `getRelationsFor`(단방향 처리): `web/data/curriculum.ts`
  https://github.com/dlsudo31/biology-learning-platform/blob/main/web/data/curriculum.ts

→ 이로써 rev_v5_005는 데이터(두 관계 유지) + 화면(1회 노출) 양쪽에서 해결됨. `resolved: true`로 종결 가능합니다.
