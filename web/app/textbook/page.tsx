import Link from "next/link";
import { subjects, getChaptersBySubjectId } from "@/data/curriculum";

export default function TextbookIndex() {
  const sorted = [...subjects].sort((a, b) => a.order_index - b.order_index);

  return (
    <div>
      <p className="breadcrumb">
        <Link href="/">대시보드</Link> / 교과서
      </p>
      <h1 className="page-title">교과서 — 전체 분야</h1>
      <p className="page-sub">공부할 분야를 선택하세요.</p>

      <div className="grid">
        {sorted.map((s) => (
          <Link key={s.id} href={`/textbook/${s.curriculum_code}`} className="card">
            <span className="code-badge">{s.curriculum_code}</span>
            <p className="card-title">{s.name_ko}</p>
            <p className="card-title-en">{s.name_en}</p>
            <p className="card-meta">대단원 {getChaptersBySubjectId(s.id).length}개</p>
          </Link>
        ))}
      </div>
    </div>
  );
}
