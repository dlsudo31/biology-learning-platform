import json, copy
from collections import defaultdict, Counter

v5 = json.load(open("master_skeleton_v5.json"))
v6 = copy.deepcopy(v5)

# v6 변경 독립 재현 (Gemini delta와 동일해야 함)
# 1. E-07 title_ko
e07 = next(c for c in v6["chapters"] if c["curriculum_code"]=="E-07")
assert e07["title_ko"]=="유전자 발현 분석", "v5 E-07 제목 예상과 다름"
e07["title_ko"]="유전자 발현의 생물학적 해석"
# 2. rel_chap_029 note
rel29=next(r for r in v6["chapter_relations"] if r["relation_id"]=="rel_chap_029")
rel29["note"]="V(D)J 재조합의 DNA 절단·연결에 NHEJ 경로가 관여하는 부분만 심화 연결입니다. D-03 전체가 G-04의 필수 선수는 아닙니다."
# 3. rel_030, rel_031
v6["chapter_relations"] += [
 {"relation_id":"rel_chap_030","from_chapter_id":"chap_exp_design_stats","to_chapter_id":"chap_enzyme_kinetics","relation_type":"교차적용","bidirectional":False,"boundary_ref":None},
 {"relation_id":"rel_chap_031","from_chapter_id":"chap_exp_design_stats","to_chapter_id":"chap_population_ecology","relation_type":"교차적용","bidirectional":False,"boundary_ref":None},
]
v6["metadata"]["version"]=6

chap_set={c["id"] for c in v6["chapters"]}
valid_rt=set(v6["prerequisite_resolution_policy"]["ui_behavior"]["chapter_relations"].keys())
bids={b["boundary_id"] for b in v6["scope_boundaries"]}
errs=[]

# 1) B-10 제목 확인
b10=next(c for c in v6["chapters"] if c["curriculum_code"]=="B-10")
print("B-10 title_ko:", b10["title_ko"], "| title_en:", b10["title_en"])
print("B-10 id/code 불변:", b10["id"]=="chap_cell_diff_aging" and b10["curriculum_code"]=="B-10")

# 2) title_ko 중복
dup=[k for k,v in Counter(c["title_ko"] for c in v6["chapters"]).items() if v>1]
print("title_ko 중복:", dup if dup else "없음 (111/111 고유)")

# 3) id/code 불변 (v5 대비)
same_ids = [(c["id"],c["curriculum_code"]) for c in v6["chapters"]]==[(c["id"],c["curriculum_code"]) for c in v5["chapters"]]
print("모든 id·code v5와 동일:", same_ids)

# 4) chapter_relations 검증
rel_ids=[r["relation_id"] for r in v6["chapter_relations"]]
dup_rel=[k for k,v in Counter(rel_ids).items() if v>1]
pair_type=set(); dup_pt=[]
for r in v6["chapter_relations"]:
    for f in ("from_chapter_id","to_chapter_id"):
        if r[f] not in chap_set: errs.append(f"{r['relation_id']} 잘못된 참조 {r[f]}")
    if r["relation_type"] not in valid_rt: errs.append(f"{r['relation_id']} 잘못된 유형")
    if not isinstance(r["bidirectional"],bool): errs.append(f"{r['relation_id']} bidir 비불리언")
    if r["boundary_ref"] is not None and r["boundary_ref"] not in bids: errs.append(f"{r['relation_id']} 잘못된 boundary")
    k=(frozenset([r["from_chapter_id"],r["to_chapter_id"]]),r["relation_type"])
    if k in pair_type: dup_pt.append(k)
    pair_type.add(k)

# 5) parallel 대칭 / 상충 / DAG (v5와 동일해야)
par=set(); undirected_req={}; undirected_par=set()
for p in v6["chapter_prerequisites"]:
    for r in p["requires"]: undirected_req[frozenset([p["chapter_id"],r["id"]])]=r["strength"]
    for pid in p["parallel_with"]:
        par.add((p["chapter_id"],pid)); undirected_par.add(frozenset([p["chapter_id"],pid]))
asym=[(u,v) for (u,v) in par if (v,u) not in par]
conflict=[pr for pr in undirected_par if pr in undirected_req]
def has_cycle(edges):
    color={n:0 for n in chap_set}
    def dfs(u):
        color[u]=1
        for v in edges[u]:
            if color[v]==1: return True
            if color[v]==0 and dfs(v): return True
        color[u]=2; return False
    return any(color[n]==0 and dfs(n) for n in chap_set)
req_only=defaultdict(list); req_all=defaultdict(list)
for p in v6["chapter_prerequisites"]:
    for r in p["requires"]:
        req_all[p["chapter_id"]].append(r["id"])
        if r["strength"]=="required": req_only[p["chapter_id"]].append(r["id"])

print("\n=== v6 독립 재검증 ===")
print("chapter_relations:", len(v6["chapter_relations"]), "| id중복:", dup_rel or "없음", "| 쌍+유형중복:", dup_pt or "없음")
print("relation_type 분포:", dict(Counter(r["relation_type"] for r in v6["chapter_relations"])))
print("rel_029 note 존재:", "note" in rel29)
print("parallel 비대칭:", len(asym), "| requires↔parallel 상충:", len(conflict))
print("required 단독 순환:", has_cycle(req_only), "| 통합 순환:", has_cycle(req_all))
print("requires 분포:", dict(Counter(r["strength"] for p in v6["chapter_prerequisites"] for r in p["requires"])))
print("나머지 블록 v5와 동일:", all(v6[k]==v5[k] for k in ["subjects","subject_prerequisites","parallel_learning_tracks","external_foundation_bridges","scope_boundaries","chapter_prerequisites","chapter_prerequisites_scope"]))
print("ERRORS:", errs if errs else "없음")

print("\nGemini 주장 대조:")
print("  교차적용 8→10:", "일치" if Counter(r['relation_type'] for r in v6['chapter_relations'])['교차적용']==10 else "불일치")
print("  relations 29→31:", "일치" if len(v6['chapter_relations'])==31 else "불일치")
print("  title_ko 고유 111:", "일치" if len(set(c['title_ko'] for c in v6['chapters']))==111 else "불일치")

json.dump(v6, open("master_skeleton_v6.json","w",encoding="utf-8"), ensure_ascii=False, indent=2)
print("\nmaster_skeleton_v6.json 저장 완료")
