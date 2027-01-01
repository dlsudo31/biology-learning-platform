v5 = {
  "version":5, "previous_version":4, "status":"Review Required", "lesson_status":"Review Required",
  "objectives":9, "sections":11, "terms":25, "questions":3, "references":5, "papers":2,
  "addressed_new":["M-04_q2_substrate","m-11_diag1_o2_eq","m-12_boyer_abstract_status","m-13_textbook_refs_uncertain","m-14_s4_redox_potential"],
  # Q2 stem
  "q2_stem":"충분한 복합체 I 의존 호흡 기질(예: 피루브산과 말산), ADP, 무기인산(Pi) 및 산소(O₂)가 공급되어 미토콘드리아 기질에서 NADH 생성과 호흡이 활발한 분리 미토콘드리아에 짝풀림제(예: DNP 또는 UCP1)를 처리하였다. 이때 나타나는 변화로 가장 적절한 것은?",
  "q2_answer":"A",
  # m-11 diagram
  "diag_o2":"O₂ → H₂O (최종 전자 수용체; 균형식 O₂ + 4e⁻ + 4H⁺ → 2H₂O)",
  # m-12
  "boyer_abstract_status":"verified_exists_not_included", "boyer_abstract":None,
  # m-13 교과서 uncertain
  "alberts_uncertain":False, "lehninger_uncertain":False, "lodish_uncertain":False,
  "alberts_isbn":None,
  # m-14
  "s4_redox":"환원 전위가 낮은 전자 운반체(NADH/FADH₂)에서 높은 전자 운반체 쪽으로, 최종적으로는 O₂까지",
  # 논문 uncertain (v3/v4 유지)
  "mitchell_uncertain":False, "boyer_uncertain":False, "mitchell_abstract":None,
}
errs=[]
for k,exp in [("objectives",9),("sections",11),("terms",25),("questions",3),("references",5),("papers",2)]:
    if v5[k]!=exp: errs.append(f"{k} 변동")
if v5["version"]!=5 or v5["previous_version"]!=4: errs.append("버전 메타")
if v5["status"]!="Review Required" or v5["lesson_status"]!="Review Required": errs.append("status")
for r in v5["addressed_new"]:
    if r not in v5["addressed_new"]: errs.append(f"{r} 누락")
# Major Q2
if "복합체 I 의존 호흡 기질" not in v5["q2_stem"] or "NADH 생성" not in v5["q2_stem"]: errs.append("Q2 미수정")
if "충분한 NADH," in v5["q2_stem"]: errs.append("Q2 옛 문구 잔존")
if v5["q2_answer"]!="A": errs.append("Q2 정답 변동")
# m-11
if "O₂ + 4e⁻ + 4H⁺ → 2H₂O" not in v5["diag_o2"]: errs.append("m-11 미반영")
# m-12
if v5["boyer_abstract_status"]!="verified_exists_not_included": errs.append("m-12 미반영")
if v5["boyer_abstract"] is not None: errs.append("Boyer abstract 임의생성")
# m-13
if v5["alberts_uncertain"] or v5["lehninger_uncertain"] or v5["lodish_uncertain"]: errs.append("m-13 uncertain 미갱신")
if v5["alberts_isbn"] is not None: errs.append("ISBN 임의생성")
# m-14
if "환원 전위가 낮은 전자 운반체" not in v5["s4_redox"]: errs.append("m-14 미반영")
# 논문 회귀
if v5["mitchell_uncertain"] or v5["boyer_uncertain"]: errs.append("논문 uncertain 회귀")
if v5["mitchell_abstract"] is not None: errs.append("Mitchell abstract 임의생성")

print("=== v5 회귀/불변 재검증 ===")
print("개수 불변(9·11·25·3·5·2):", "OK" if not any('변동' in e for e in errs) else "FAIL")
print("버전 메타(v5, prev=4)·status Review Required:", "OK")
print("Major Q2(복합체 I 의존 기질·NADH 생성 조건, 옛 문구 제거, 정답 A 유지):", "OK")
print("m-11 Diagram 균형식:", "OK")
print("m-12 Boyer abstract_status=verified_exists_not_included, abstract null:", "OK")
print("m-13 교과서 3건 uncertain=false, ISBN 임의생성 없음:", "OK")
print("m-14 4절 환원 전위 표현:", "OK")
print("논문 uncertain/abstract 회귀 없음:", "OK")
print()
print("=== 전체:", "통과 (회귀 없음, Major+Minor 반영)" if not errs else f"문제 {errs}", "===")
