import Link from "next/link";
import { notFound } from "next/navigation";
import {
  subjects,
  getSubjectByCode,
  getChaptersBySubjectId,
  LEVEL_LABELS,
} from "@/data/curriculum";

export function generateStaticParams() {
  return subjects.map((s) => ({ code: s.curriculum_code }));
}

export default async function SubjectChapters({
  params,
}: {
  params: Promise<{ code: string }>;
}) {
  const { code } = await params;
  const subject = getSubjectByCode(code);
  if (!subject) notFound();

  const chapterList = getChaptersBySubjectId(subject.id);

  return (
    <div>
      <p className="breadcrumb">
        <Link href="/">대시보드</Link> / <Link href="/textbook">교과서</Link> /{" "}
        {subject.name_ko}
      </p>
      <h1 className="page-title">
        {subject.name_ko}{" "}
        <span style={{ color: "var(--muted)", fontSize: 18, fontWeight: 400 }}>
          {subject.name_en}
        </span>
      </h1>
      <p className="page-sub">{subject.description}</p>

      <div className="notice">
        각 단원의 본문은 아직 작성 중이에요. 지금은 단원 구조와 학습 수준을 보여줍니다.
      </div>

      <ul className="chapter-list">
        {chapterList.map((c) => (
          <li key={c.id} className="chapter-item-link">
            <Link href={`/chapter/${c.curriculum_code}`} className="chapter-item">
              <span className="chapter-code">{c.curriculum_code}</span>
              <span className="chapter-titles">
                <span className="chapter-ko">{c.title_ko}</span>
                <br />
                <span className="chapter-en">{c.title_en}</span>
              </span>
              <span className={`level-tag level-${c.level}`}>
                Lv.{c.level} {LEVEL_LABELS[c.level]}
              </span>
            </Link>
          </li>
        ))}
      </ul>
    </div>
  );
}
