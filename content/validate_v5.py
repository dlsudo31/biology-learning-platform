import json, copy
from collections import defaultdict, Counter

# v4 데이터 로드 (이미 검증된 v4_prereqs.json 재사용)
v4 = json.load(open("v4_prereqs.json"))
cp = {p["chapter_id"]: copy.deepcopy(p) for p in v4["chapter_prerequisites"]}
relations = copy.deepcopy(v4["chapter_relations"])

valid = set(cp.keys())
assert len(valid) == 111

# === Gemini v5 변경을 독립 재현 ===
# A-1 양방향 대칭화 10건 (역방향 parallel 추가)
bidir = [
    ("chap_electrophoresis","chap_pcr"),
    ("chap_chromosomes_mapping","chap_dna_rna_structure"),
    ("chap_gametes_fertilization","chap_mendelian_genetics"),
    ("chap_single_cell_genomics","chap_flow_cytometry"),
    ("chap_chemical_elements","chap_life_organization"),
    ("chap_proteomics","chap_western_blot"),
    ("chap_archaea","chap_phylogenetics"),
    ("chap_ai_biology","chap_single_cell_genomics"),
    ("chap_bacterial_physiology","chap_microscopy"),
    ("chap_reproducibility","chap_exp_gene_expr_analysis"),
]
for src,dst in bidir:
    assert dst in cp[src]["parallel_with"], f"선행조건 불일치 {src}->{dst}"
    if src not in cp[dst]["parallel_with"]:
        cp[dst]["parallel_with"].append(src)

# A-2 방향성 전환 5건 (parallel 제거)
directional = [
    ("chap_single_cell_genomics","chap_bio_data_analysis"),
    ("chap_digestive_system","chap_microbial_ecology"),
    ("chap_embryogenesis","chap_microscopy"),
    ("chap_regenerative_bio","chap_single_cell_genomics"),
    ("chap_antibiotics_resistance","chap_natural_selection"),
]
for src,dst in directional:
    assert dst in cp[src]["parallel_with"], f"선행조건 불일치 {src}->{dst}"
    cp[src]["parallel_with"].remove(dst)
# #2 recommended 추가
cp["chap_single_cell_genomics"]["requires"].append({"id":"chap_bio_data_analysis","strength":"recommended"})

# A-3 제거 3건
removed = [
    ("chap_cell_culture","chap_organelles"),
    ("chap_enzyme_kinetics","chap_exp_design_stats"),
    ("chap_population_ecology","chap_exp_design_stats"),
]
for src,dst in removed:
    assert dst in cp[src]["parallel_with"], f"선행조건 불일치 {src}->{dst}"
    cp[src]["parallel_with"].remove(dst)

# C-1 E-01 <- B-08 required -> recommended
for r in cp["chap_mendelian_genetics"]["requires"]:
    if r["id"]=="chap_cell_cycle": r["strength"]="recommended"

# C-2 G-04 <- D-03 제거
cp["chap_t_b_cells"]["requires"]=[r for r in cp["chap_t_b_cells"]["requires"] if r["id"]!="chap_dna_damage_repair"]

# 신규 relations 024~029
new_rel = [
    ("rel_chap_024","chap_bio_data_analysis","chap_single_cell_genomics","교차적용",False,None),
    ("rel_chap_025","chap_digestive_system","chap_microbial_ecology","교차적용",False,None),
    ("rel_chap_026","chap_microscopy","chap_embryogenesis","교차적용",False,None),
    ("rel_chap_027","chap_single_cell_genomics","chap_regenerative_bio","교차적용",False,None),
    ("rel_chap_028","chap_natural_selection","chap_antibiotics_resistance","교차적용",False,None),
    ("rel_chap_029","chap_t_b_cells","chap_dna_damage_repair","심화연결",False,None),
]
for rid,f,t,rt,bi,br in new_rel:
    relations.append({"relation_id":rid,"from_chapter_id":f,"to_chapter_id":t,"relation_type":rt,"bidirectional":bi,"boundary_ref":br})

# === 독립 검증 ===
errs=[]
# parallel 대칭성
par=set()
for cid,p in cp.items():
    for v in p["parallel_with"]: par.add((cid,v))
asym=[(u,v) for (u,v) in par if (v,u) not in par]

# requires↔parallel 상충
conflict=[]
for cid,p in cp.items():
    reqs={r["id"] for r in p["requires"]}
    for v in p["parallel_with"]:
        if v in reqs: conflict.append((cid,v))

# DAG (required-only, required+recommended)
def cycle(edges):
    color={n:0 for n in valid}; path=[]; found=[]
    def dfs(u):
        color[u]=1; path.append(u)
        for v in edges[u]:
            if color.get(v,0)==1: found.append(path[path.index(v):]+[v]); 
            elif color.get(v,0)==0: dfs(v)
        path.pop(); color[u]=2
    for n in sorted(valid):
        if color[n]==0: dfs(n)
    return found
req_only=defaultdict(list); req_all=defaultdict(list)
for cid,p in cp.items():
    for r in p["requires"]:
        req_all[cid].append(r["id"])
        if r["strength"]=="required": req_only[cid].append(r["id"])

# relations 검증
rel_ids=[r["relation_id"] for r in relations]
dup_rel=[k for k,v in Counter(rel_ids).items() if v>1]
pair_type=set(); dup_pt=[]
for r in relations:
    k=(frozenset([r["from_chapter_id"],r["to_chapter_id"]]), r["relation_type"])
    if k in pair_type: dup_pt.append(k)
    pair_type.add(k)

req_counts=Counter(r["strength"] for p in cp.values() for r in p["requires"])
rel_counts=Counter(r["relation_type"] for r in relations)

print("=== Kiro 독립 재현 검증 (v4→v5) ===")
print(f"parallel 방향 간선: {len(par)} / 비대칭: {len(asym)}  {'OK 대칭' if not asym else asym}")
print(f"requires↔parallel 상충: {len(conflict)}  {conflict if conflict else 'OK'}")
print(f"required-only 순환: {'없음' if not cycle(req_only) else cycle(req_only)}")
print(f"required+recommended 순환: {'없음' if not cycle(req_all) else cycle(req_all)}")
print(f"chapter_relations 수: {len(relations)} / id중복: {dup_rel or '없음'} / 동일쌍+유형 중복: {dup_pt or '없음'}")
print(f"relation_type 분포: {dict(rel_counts)}")
print(f"requires 분포: {dict(req_counts)} (합 {sum(req_counts.values())})")
print("\nGemini 주장과 대조:")
print(f"  비대칭 0 → {'일치' if not asym else '불일치'}")
print(f"  relations 29 → {'일치' if len(relations)==29 else '불일치('+str(len(relations))+')'}")
print(f"  교차적용 8 → {'일치' if rel_counts['교차적용']==8 else '불일치'}")
print(f"  심화연결 8 → {'일치' if rel_counts['심화연결']==8 else '불일치'}")
print(f"  required 177/recommended 73 → {'일치' if req_counts['required']==177 and req_counts['recommended']==73 else '불일치'}")
