import Link from "next/link";
import { notFound } from "next/navigation";
import { oxphosLesson, type LessonContent } from "@/data/lessons/oxphos";
import { getSubjectByCode, getChapterById, LEVEL_LABELS, type Level } from "@/data/curriculum";

// 현재 승인된 lesson은 B-06-02 하나. 추후 배열로 확장.
const LESSONS: Record<string, LessonContent> = {
  "B-06-02": oxphosLesson,
};

export function generateStaticParams() {
  return Object.keys(LESSONS).map((code) => ({ code }));
}

// 아주 작은 Markdown 렌더: 제목(##), 표, 인용(>), 굵게(**), 목록(-/숫자), 문단
function renderMd(md: string, keyPrefix: string) {
  const lines = md.split("\n");
  const out: React.ReactNode[] = [];
  let tableRows: string[] = [];

  const flushTable = (i: number) => {
    if (tableRows.length === 0) return;
    const rows = tableRows.filter((r) => !/^\s*\|?[\s:|-]+\|?\s*$/.test(r)); // 구분선 제거
    const cells = rows.map((r) => r.split("|").map((c) => c.trim()).filter((c) => c !== ""));
    out.push(
      <table className="md-table" key={`${keyPrefix}-t${i}`}>
        <tbody>
          {cells.map((row, ri) => (
            <tr key={ri}>
              {row.map((c, ci) =>
                ri === 0 ? <th key={ci} dangerouslySetInnerHTML={{ __html: inline(c) }} /> : <td key={ci} dangerouslySetInnerHTML={{ __html: inline(c) }} />
              )}
            </tr>
          ))}
        </tbody>
      </table>
    );
    tableRows = [];
  };

  const inline = (s: string) =>
    s.replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>").replace(/`(.+?)`/g, "<code>$1</code>");

  lines.forEach((raw, i) => {
    const line = raw.trimEnd();
    if (line.startsWith("|")) { tableRows.push(line); return; }
    flushTable(i);
    if (line.trim() === "") return;
    if (line.startsWith("## ")) out.push(<h3 key={`${keyPrefix}-h${i}`} dangerouslySetInnerHTML={{ __html: inline(line.slice(3)) }} />);
    else if (line.startsWith("> ")) out.push(<blockquote key={`${keyPrefix}-q${i}`} dangerouslySetInnerHTML={{ __html: inline(line.slice(2)) }} />);
    else if (/^\d+\.\s/.test(line.trim())) out.push(<p className="md-li" key={`${keyPrefix}-o${i}`} dangerouslySetInnerHTML={{ __html: inline(line.trim()) }} />);
    else if (line.trim().startsWith("- ")) out.push(<p className="md-li" key={`${keyPrefix}-l${i}`} dangerouslySetInnerHTML={{ __html: "• " + inline(line.trim().slice(2)) }} />);
    else out.push(<p key={`${keyPrefix}-p${i}`} dangerouslySetInnerHTML={{ __html: inline(line) }} />);
  });
  flushTable(lines.length);
  return out;
}

export default async function LessonPage({ params }: { params: Promise<{ code: string }> }) {
  const { code } = await params;
  const lesson = LESSONS[code];
  if (!lesson) notFound();

  const chapter = getChapterById(lesson.chapter_id);
  const subject = getSubjectByCode(lesson.curriculum_code.split("-")[0]);

  return (
    <div>
      <p className="breadcrumb">
        <Link href="/">대시보드</Link> / <Link href="/textbook">교과서</Link> /{" "}
        {subject && <Link href={`/textbook/${subject.curriculum_code}`}>{subject.name_ko}</Link>} /{" "}
        {chapter && <Link href={`/chapter/${chapter.curriculum_code}`}>{chapter.title_ko}</Link>} /{" "}
        {lesson.title_ko}
      </p>

      <div className="chapter-head">
        <span className="code-badge">{lesson.curriculum_code}</span>
        <span className={`level-tag level-${lesson.level}`}>Lv.{lesson.level} {LEVEL_LABELS[lesson.level as Level]}</span>
        <span className="lesson-min">약 {lesson.estimated_minutes}분</span>
      </div>
      <h1 className="page-title">{lesson.title_ko}</h1>
      <p className="page-sub">{lesson.title_en}</p>

      {/* 학습 목표 */}
      <section className="rel-section">
        <h2 className="rel-h2">학습 목표</h2>
        <ol className="obj-list">
          {lesson.objectives.map((o) => <li key={o.id}>{o.text}</li>)}
        </ol>
      </section>

      {/* 본문 섹션 */}
      {lesson.sections.map((s) => (
        <section className="lesson-section" key={s.key}>
          <h2 className="lesson-h2">{s.title_ko}</h2>
          <div className="lesson-body">{renderMd(s.content_md, s.key)}</div>
        </section>
      ))}

      {/* 확인 문제 */}
      <section className="rel-section">
        <h2 className="rel-h2">확인 문제 ({lesson.questions.length}문항)</h2>
        {lesson.questions.map((q, qi) => (
          <details className="quiz" key={q.id}>
            <summary>
              <span className="quiz-num">문제 {qi + 1}</span>
              <span className={`quiz-diff diff-${q.difficulty}`}>{q.difficulty}</span>
              {q.stem}
            </summary>
            <div className="quiz-body">
              <ol className="quiz-choices">
                {q.choices.map((c) => (
                  <li key={c.key} className={c.key === q.answer_key ? "correct" : ""}>
                    <strong>{c.key}.</strong> {c.text}
                    {c.key === q.answer_key && <span className="ans-badge">정답</span>}
                  </li>
                ))}
              </ol>
              <p className="quiz-exp"><strong>해설:</strong> {q.explanation_ko}</p>
              <div className="quiz-distract">
                <strong>오답 설명</strong>
                <ul>
                  {Object.entries(q.distractor_notes).map(([k, v]) => (
                    <li key={k}><strong>{k}:</strong> {v}</li>
                  ))}
                </ul>
              </div>
            </div>
          </details>
        ))}
      </section>

      {/* 심화 연결 + 출처 */}
      <section className="rel-section">
        <h2 className="rel-h2">심화 연결 · 출처</h2>
        <p className="rel-desc">{lesson.deep_dive_note}</p>
        <p className="rel-desc" style={{ marginTop: 8 }}>{lesson.references_note}</p>
        <p className="rel-desc" style={{ marginTop: 8 }}>
          관련 용어 {lesson.term_ids.length}개 · 상태: <strong>{lesson.status}</strong>
        </p>
      </section>
    </div>
  );
}
