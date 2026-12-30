import Link from "next/link";
import { notFound } from "next/navigation";
import {
  chapters,
  getSubjectByCode,
  getChapterById,
  getPrereq,
  getRelationsFor,
  LEVEL_LABELS,
  STRENGTH_LABELS,
  RELATION_UI,
  type Chapter,
} from "@/data/curriculum";

export function generateStaticParams() {
  return chapters.map((c) => ({ code: c.curriculum_code }));
}

function chapterByCode(code: string): Chapter | undefined {
  return chapters.find((c) => c.curriculum_code === code);
}

function ChapterLink({ id }: { id: string }) {
  const c = getChapterById(id);
  if (!c) return <span>{id}</span>;
  return (
    <Link href={`/chapter/${c.curriculum_code}`} className="chip">
      <span className="chip-code">{c.curriculum_code}</span> {c.title_ko}
      <span className={`chip-level level-${c.level}`}>Lv.{c.level}</span>
    </Link>
  );
}

export default async function ChapterDetail({
  params,
}: {
  params: Promise<{ code: string }>;
}) {
  const { code } = await params;
  const chapter = chapterByCode(code);
  if (!chapter) notFound();

  const subject = getSubjectByCode(chapter.curriculum_code.split("-")[0]);
  const prereq = getPrereq(chapter.id);
  const required = (prereq?.requires ?? []).filter((r) => r.strength === "required");
  const recommended = (prereq?.requires ?? []).filter((r) => r.strength === "recommended");
  const parallel = prereq?.parallel_with ?? [];
  const relations = getRelationsFor(chapter.id);

  // 중복 노출 방지(ChatGPT rev_v5_005): 이미 선수/병렬로 표시된 단원은 관계 섹션에서 제외
  const alreadyShown = new Set<string>([
    ...required.map((r) => r.id),
    ...recommended.map((r) => r.id),
    ...parallel,
  ]);

  // 관계를 유형별로 묶기 (중복 제거), note도 함께 수집
  const byType = new Map<string, { id: string; note?: string }[]>();
  for (const { relation, otherId } of relations) {
    if (alreadyShown.has(otherId)) continue; // 선수/병렬과 중복이면 관계 섹션에서 생략
    const arr = byType.get(relation.relation_type) ?? [];
    if (!arr.some((x) => x.id === otherId)) arr.push({ id: otherId, note: relation.note });
    byType.set(relation.relation_type, arr);
  }

  return (
    <div>
      <p className="breadcrumb">
        <Link href="/">대시보드</Link> / <Link href="/textbook">교과서</Link> /{" "}
        {subject && (
          <Link href={`/textbook/${subject.curriculum_code}`}>{subject.name_ko}</Link>
        )}{" "}
        / {chapter.title_ko}
      </p>

      <div className="chapter-head">
        <span className="code-badge">{chapter.curriculum_code}</span>
        <span className={`level-tag level-${chapter.level}`}>
          Lv.{chapter.level} {LEVEL_LABELS[chapter.level]}
        </span>
      </div>
      <h1 className="page-title">{chapter.title_ko}</h1>
      <p className="page-sub">{chapter.title_en}</p>

      {code === "B-06" && (
        <section className="rel-section" style={{ borderColor: "var(--accent)" }}>
          <h2 className="rel-h2">📖 학습 콘텐츠</h2>
          <p className="rel-desc" style={{ marginBottom: 10 }}>
            이 단원에는 완성된 교과서 본문이 있어요. 눌러서 학습을 시작하세요.
          </p>
          <Link href="/lesson/B-06-02" className="lesson-link-card">
            <span className="chip-code">B-06-02</span> 산화적 인산화
            <span className="lesson-link-arrow">→ 본문 보기</span>
          </Link>
        </section>
      )}

      <div className="notice">
        이 아래는 이 단원과 다른 단원의 <strong>학습 연결 관계</strong>입니다 (선수·병렬·관계).
        단원을 눌러 이동할 수 있어요.
      </div>

      {/* 선수 지식 */}
      <section className="rel-section">
        <h2 className="rel-h2">먼저 알아야 할 단원 (선수 지식)</h2>
        {required.length === 0 && recommended.length === 0 ? (
          <p className="rel-empty">지정된 선수 단원이 없어요. 바로 시작할 수 있습니다.</p>
        ) : (
          <>
            {required.length > 0 && (
              <div className="rel-group">
                <span className="rel-tag req">{STRENGTH_LABELS.required}</span>
                <div className="chip-row">
                  {required.map((r) => <ChapterLink key={r.id} id={r.id} />)}
                </div>
              </div>
            )}
            {recommended.length > 0 && (
              <div className="rel-group">
                <span className="rel-tag rec">{STRENGTH_LABELS.recommended}</span>
                <div className="chip-row">
                  {recommended.map((r) => <ChapterLink key={r.id} id={r.id} />)}
                </div>
              </div>
            )}
          </>
        )}
      </section>

      {/* 병렬 학습 */}
      <section className="rel-section">
        <h2 className="rel-h2">함께 배우면 좋은 단원 (병렬 학습)</h2>
        {parallel.length === 0 ? (
          <p className="rel-empty">병렬 추천 단원이 없어요.</p>
        ) : (
          <div className="chip-row">
            {parallel.map((id) => <ChapterLink key={id} id={id} />)}
          </div>
        )}
      </section>

      {/* 단원 간 관계 (유형별) */}
      <section className="rel-section">
        <h2 className="rel-h2">연결된 단원 관계</h2>
        {byType.size === 0 ? (
          <p className="rel-empty">연결된 관계가 없어요.</p>
        ) : (
          [...byType.entries()].map(([type, items]) => {
            const ui = RELATION_UI[type as keyof typeof RELATION_UI];
            return (
              <div className="rel-group" key={type}>
                <span className="rel-tag" style={{ background: ui.color }}>
                  {ui.label}
                </span>
                <span className="rel-desc">{ui.desc}</span>
                <div className="chip-row">
                  {items.map((it) => <ChapterLink key={it.id} id={it.id} />)}
                </div>
                {items.filter((it) => it.note).map((it) => (
                  <p className="rel-note" key={`note-${it.id}`}>ℹ️ {it.note}</p>
                ))}
              </div>
            );
          })
        )}
      </section>
    </div>
  );
}
