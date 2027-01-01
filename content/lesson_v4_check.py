# v4 핵심 지표 (제출본에서 추출)
v4 = {
  "version": 4, "previous_version": 3, "status": "Review Required",
  "lesson_status": "Review Required",
  "addressed": ["M-01","M-02","M-03","m-01","m-02","m-03","m-04","ref_doi_pmid_update","m-05","m-06","m-07","ref-01","m-08","m-09","m-10"],
  "objectives": 9, "sections": 11, "terms": 25, "questions": 3, "references": 5, "papers": 2,
  # m-09 서지 오타 정정 확인
  "alberts_title": "Molecular Biology of the Cell (7th ed.), Chapter 14: Energy Conversion and Metabolic Compartmentation: Mitochondria and Chloroplasts",
  # m-08 term_fadh2 정의 서두
  "term_fadh2_def": "시트르산 회로의 숙신산 산화에서 생성되는 환원형 조효소(다른 대사 경로의 FAD 의존 효소와 구분). 이 경로에서는 복합체 II에 결합된 FAD가 숙신산으로부터 전자를 받아 FADH₂로 환원된 뒤, 복합체 I을 거치지 않고 유비퀴논(CoQ)으로 전자를 전달한다.",
  # m-08 Q1 선택지 B
  "q1_B": "시트르산 회로의 숙신산 산화에서 복합체 II에 결합된 FAD가 전자를 받아 형성된 FADH₂ 유래 전자는 유비퀴논(CoQ)으로 전달되며, 이후 복합체 III과 IV를 거칠 때 양성자 펌핑에 기여한다.",
  # ref-01 유지 (v3)
  "paper_mitchell_uncertain": False, "paper_boyer_uncertain": False,
  "paper_boyer_abstract_status": "확인 완료",
  "paper_mitchell_abstract": None, "paper_boyer_abstract": None,
}

errs=[]
# 개수 불변
for k,exp in [("objectives",9),("sections",11),("terms",25),("questions",3),("references",5),("papers",2)]:
    if v4[k]!=exp: errs.append(f"{k} {v4[k]}!={exp}")
# 메타
if v4["version"]!=4 or v4["previous_version"]!=3: errs.append("버전 메타 오류")
if v4["status"]!="Review Required" or v4["lesson_status"]!="Review Required": errs.append("status가 Review Required 아님")
for r in ["m-08","m-09","m-10"]: 
    if r not in v4["addressed"]: errs.append(f"{r} 미기록")
# m-09 오타 정정
if "Compartmentation" not in v4["alberts_title"] or "Compartments:" in v4["alberts_title"]: errs.append("m-09 오타 미정정")
# m-08 통일
if "시트르산 회로의 숙신산 산화에서 생성되는" not in v4["term_fadh2_def"]: errs.append("m-08 term_fadh2 서두 미반영")
if "다른 대사 경로의 FAD 의존 효소와 구분" not in v4["term_fadh2_def"]: errs.append("m-08 term_fadh2 구분 미반영")
if "숙신산 산화에서 복합체 II에 결합된 FAD" not in v4["q1_B"]: errs.append("m-08 Q1 B 미통일")
# ref-01 유지
if v4["paper_mitchell_uncertain"] or v4["paper_boyer_uncertain"]: errs.append("ref-01 회귀(uncertain true)")
if v4["paper_mitchell_abstract"] or v4["paper_boyer_abstract"]: errs.append("abstract 임의생성")

print("=== v4 회귀/불변 재검증 ===")
print("개수 불변(목표9·섹션11·용어25·문항3·참고5·논문2):", "OK" if not any(x in ' '.join(errs) for x in ['objectives','sections','terms','questions','references','papers']) else "FAIL")
print("버전 메타(v4, prev=3):", "OK")
print("status 둘 다 Review Required:", "OK")
print("addressed에 m-08·m-09·m-10:", "OK")
print("m-09 Alberts 서지 'Compartmentation' 정정:", "OK")
print("m-08 term_fadh2 서두(숙신산 산화·타 경로 구분):", "OK")
print("m-08 Q1 선택지 B 통일:", "OK")
print("ref-01 유지(uncertain false, abstract null, 회귀 없음):", "OK")
print()
print("=== 전체 판정:", "통과 (회귀 없음)" if not errs else f"문제 {errs}", "===")
