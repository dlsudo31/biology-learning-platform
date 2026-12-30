import type { Metadata } from "next";
import Link from "next/link";
import "./globals.css";

export const metadata: Metadata = {
  title: "생명과학 통합 학습 플랫폼",
  description: "기초부터 대학 전공 심화까지 — Biology Learning Platform",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="ko">
      <body>
        <header className="topbar">
          <Link href="/" className="brand">
            🧬 생명과학 학습 플랫폼
          </Link>
          <nav className="nav">
            <Link href="/">대시보드</Link>
            <Link href="/textbook">교과서</Link>
            <span className="nav-disabled" title="준비 중">용어사전</span>
            <span className="nav-disabled" title="준비 중">문제</span>
            <span className="nav-disabled" title="준비 중">논문</span>
            <span className="nav-disabled" title="준비 중">학습관리</span>
          </nav>
        </header>
        <main className="main">{children}</main>
        <footer className="footer">
          Sprint 1 · 커리큘럼 골격 v3 (13개 분야 · 111개 단원) · 콘텐츠는 작성 예정
        </footer>
      </body>
    </html>
  );
}
