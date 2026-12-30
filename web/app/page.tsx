import Link from "next/link";
import { subjects, chapters, getChaptersBySubjectId } from "@/data/curriculum";

export default function Dashboard() {
  const sorted = [...subjects].sort((a, b) => a.order_index - b.order_index);

  return (
    <div>
      <h1 className="page-title">생명과학 통합 학습 플랫폼</h1>
      <p className="page-sub">
        기초부터 대학 전공 심화까지 — 전체 {subjects.length}개 분야 · {chapters.length}개 대단원
      </p>

      <div className="notice">
        지금은 <strong>학습 구조(목차)</strong>를 먼저 보여주는 단계예요. 각 단원의
        본문·용어·문제·논문은 이후 단계에서 채워집니다. 분야 카드를 눌러 단원 목록을 확인해 보세요.
      </div>

      <div className="grid">
        {sorted.map((s) => {
          const count = getChaptersBySubjectId(s.id).length;
          return (
            <Link key={s.id} href={`/textbook/${s.curriculum_code}`} className="card">
              <span className="code-badge">{s.curriculum_code}</span>
              <p className="card-title">{s.name_ko}</p>
              <p className="card-title-en">{s.name_en}</p>
              <p className="card-desc">{s.description}</p>
              <p className="card-meta">대단원 {count}개</p>
            </Link>
          );
        })}
      </div>
    </div>
  );
}
