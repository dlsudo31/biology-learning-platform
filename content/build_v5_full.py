import json, copy
from collections import defaultdict, Counter

# chapters(111) 전체 + chapter_focus 는 web 데이터와 content 검증본을 합쳐 구성.
# 여기서는 Gemini v5가 제출한 전체 구조를 재구성한다.

# 1) subjects (13)
subjects = [
 {"id":"subj_foundations","curriculum_code":"A","name_ko":"생명과학 기초","name_en":"Foundations of Biology","description":"생명의 본질, 화학·열역학 기초 및 과학적 방법론","order_index":1},
 {"id":"subj_cell_bio","curriculum_code":"B","name_ko":"세포생물학","name_en":"Cell Biology","description":"세포 구조, 막수송, 소기관, 신호전달, 세포주기·운명 조절","order_index":2},
 {"id":"subj_biochemistry","curriculum_code":"C","name_ko":"생화학","name_en":"Biochemistry","description":"생체고분자 화학, 효소 촉매·속도론, 에너지 대사 및 조절","order_index":3},
 {"id":"subj_mol_bio","curriculum_code":"D","name_ko":"분자생물학","name_en":"Molecular Biology","description":"복제, 복구, 전사, 번역, 발현 조절, 후성유전 및 유전자 편집","order_index":4},
 {"id":"subj_genetics","curriculum_code":"E","name_ko":"유전학 및 유전체학","name_en":"Genetics & Genomics","description":"유전 법칙, 집단유전, 변이 및 유전체·전사체·단일세포 분석","order_index":5},
 {"id":"subj_microbiology","curriculum_code":"F","name_ko":"미생물학","name_en":"Microbiology","description":"세균·고세균·바이러스 생리·유전, 미생물 생태, 숙주 상호작용 및 항균제 내성","order_index":6},
 {"id":"subj_immunology","curriculum_code":"G","name_ko":"면역학","name_en":"Immunology","description":"선천·적응면역 기전, 면역 관용·자가면역, 백신 및 종양면역","order_index":7},
 {"id":"subj_physiology","curriculum_code":"H","name_ko":"생리학","name_en":"Physiology","description":"주요 기관계 작동 원리와 세포·조직·개체 수준 항상성","order_index":8},
 {"id":"subj_dev_bio","curriculum_code":"I","name_ko":"발생생물학","name_en":"Developmental Biology","description":"수정, 배아 발생, 세포 운명 결정, 분화, 기관 형성, 줄기세포 및 재생","order_index":9},
 {"id":"subj_evo_eco","curriculum_code":"J","name_ko":"진화생물학 및 생태학","name_en":"Evolutionary Biology & Ecology","description":"자연선택, 종분화, 계통 및 개체군·군집·생태계 상호작용","order_index":10},
 {"id":"subj_struct_bio","curriculum_code":"K","name_ko":"구조생물학","name_en":"Structural Biology","description":"생체고분자 3D 구조, 접힘, X선·NMR·Cryo-EM 및 구조-기능 관계","order_index":11},
 {"id":"subj_bioinformatics","curriculum_code":"L","name_ko":"생물정보학 및 시스템생물학","name_en":"Bioinformatics & Systems Biology","description":"다중오믹스 계산 분석, 네트워크·시스템 모델링 및 AI 융합","order_index":12},
 {"id":"subj_exp_bio","curriculum_code":"M","name_ko":"실험생물학 및 연구방법론","name_en":"Experimental Biology & Research Methodology","description":"전 분야 공통 실험 기법, 실험 설계, 통계 해석 및 재현성 검증","order_index":13},
]

# 2) chapters(111) — chapter_focus 포함 (v3/v4 part2·3 그대로, v5에서 B-10 title_ko만 변경됨)
chapters = json.load(open("chapters_v5.json"))

# 3) chapter_prerequisites + chapter_relations: v4 → v5 변환 재현
v4 = json.load(open("v4_prereqs.json"))
cp = {p["chapter_id"]: copy.deepcopy(p) for p in v4["chapter_prerequisites"]}
rel = copy.deepcopy(v4["chapter_relations"])

for s,d in [("chap_electrophoresis","chap_pcr"),("chap_chromosomes_mapping","chap_dna_rna_structure"),("chap_gametes_fertilization","chap_mendelian_genetics"),("chap_single_cell_genomics","chap_flow_cytometry"),("chap_chemical_elements","chap_life_organization"),("chap_proteomics","chap_western_blot"),("chap_archaea","chap_phylogenetics"),("chap_ai_biology","chap_single_cell_genomics"),("chap_bacterial_physiology","chap_microscopy"),("chap_reproducibility","chap_exp_gene_expr_analysis")]:
    if s not in cp[d]["parallel_with"]: cp[d]["parallel_with"].append(s)
for s,d in [("chap_single_cell_genomics","chap_bio_data_analysis"),("chap_digestive_system","chap_microbial_ecology"),("chap_embryogenesis","chap_microscopy"),("chap_regenerative_bio","chap_single_cell_genomics"),("chap_antibiotics_resistance","chap_natural_selection")]:
    cp[s]["parallel_with"].remove(d)
cp["chap_single_cell_genomics"]["requires"].append({"id":"chap_bio_data_analysis","strength":"recommended"})
for s,d in [("chap_cell_culture","chap_organelles"),("chap_enzyme_kinetics","chap_exp_design_stats"),("chap_population_ecology","chap_exp_design_stats")]:
    cp[s]["parallel_with"].remove(d)
for r in cp["chap_mendelian_genetics"]["requires"]:
    if r["id"]=="chap_cell_cycle": r["strength"]="recommended"
cp["chap_t_b_cells"]["requires"]=[r for r in cp["chap_t_b_cells"]["requires"] if r["id"]!="chap_dna_damage_repair"]
for rid,f,t,rt,bi,br in [("rel_chap_024","chap_bio_data_analysis","chap_single_cell_genomics","교차적용",False,None),("rel_chap_025","chap_digestive_system","chap_microbial_ecology","교차적용",False,None),("rel_chap_026","chap_microscopy","chap_embryogenesis","교차적용",False,None),("rel_chap_027","chap_single_cell_genomics","chap_regenerative_bio","교차적용",False,None),("rel_chap_028","chap_natural_selection","chap_antibiotics_resistance","교차적용",False,None),("rel_chap_029","chap_t_b_cells","chap_dna_damage_repair","심화연결",False,None)]:
    rel.append({"relation_id":rid,"from_chapter_id":f,"to_chapter_id":t,"relation_type":rt,"bidirectional":bi,"boundary_ref":br})

# chapter_prerequisites 를 chapters 순서대로
cp_list = [cp[c["id"]] for c in chapters]

# 4) 정책/분야선수/트랙/브릿지/경계 (v5)
policy = {
 "precedence_order":["1. lesson.prerequisite_bridges (최우선)","2. chapter_prerequisites (실질 선수 판정)","3. subject_prerequisites (거시 안내 전용)"],
 "conflict_rule":"분야 수준과 단원 수준 충돌 시 항상 단원 수준(chapter_prerequisites) 우선. 동일 단원 쌍은 requires(선후)와 parallel_with(병렬)에 동시 등록하지 않으며, 선수 직후 심화·응용 연결은 chapter_relations(심화연결·직접응용)로 표현한다.",
 "cycle_policy":"required 간선뿐 아니라 required+recommended 통합 그래프도 순환이 없는 DAG를 유지하며, 상호 보완 관계는 parallel_with로 표현한다.",
 "parallel_symmetry_policy":"parallel_with는 두 단원이 상호 독립적·병행 학습 가능하고 양방향 추천이 교육적으로 타당할 때만 등록하며, 반드시 양방향 대칭을 유지한다. 일방향 심화·교차응용·배경 지식은 chapter_relations 또는 requires(recommended)로 분리 표현한다.",
 "ui_behavior":{
   "required":"선수 보충 알림(강제 차단 안 함)","recommended":"배경 단원 링크","parallel_with":"병렬 학습 추천",
   "chapter_relations":{
     "심화연결":{"ui_label":"심화 학습","description":"현재 단원의 핵심 개념을 더 깊은 분자·정량·계산 수준으로 확장하는 후속 단원","directionality":"단방향 (from → to 후속 심화 안내)","placement_hint":"단원 완료 영역의 '다음 심화 학습' 카드"},
     "상호보완":{"ui_label":"함께 보면 좋은 단원","description":"동일 생명현상을 서로 다른 수준·기관계·관점에서 보완 설명하는 연계 단원","directionality":"양방향 (양쪽 단원에서 대등하게 노출)","placement_hint":"단원 내 '함께 보면 좋은 단원' 사이드 패널"},
     "직접응용":{"ui_label":"관련 실험·기술","description":"해당 생물학 이론·분자 원리가 직접 구현되거나 검증되는 핵심 실험 기법·분석 기술","directionality":"단방향 (이론 → 실험·기술 응용 안내)","placement_hint":"개념 본문 및 단원 하단 '관련 실험·기술' 배지 링크"},
     "교차적용":{"ui_label":"다른 분야에서의 응용","description":"이 단원의 개념·원리·기법이 인접 생명과학 분야의 문제 해결에 활용되는 교차 연계","directionality":"속성 기반 (bidirectional=false는 원리→응용 단방향, true는 다학제 상호 연계)","placement_hint":"단원 하단 '타 분야 확장·응용' 섹션"},
     "경계구분":{"ui_label":"학습 범위와 차이점","description":"제목·주제가 유사해 혼동하기 쉬운 단원 간 학습 범위와 초점 차이를 안내 (후속 권장 아님)","directionality":"양방향 (scope_boundaries.division_of_scope와 연동 노출)","placement_hint":"단원 도입부 상단 '이 단원의 학습 범위 및 유사 단원 구분' 안내 박스"}
   }
 }
}

subject_prerequisites = [
 {"subject_id":"subj_foundations","requires":[]},
 {"subject_id":"subj_cell_bio","requires":[{"id":"subj_foundations","strength":"required","reason":"A-01~06 전체가 B 전 단원의 토대"}]},
 {"subject_id":"subj_biochemistry","requires":[{"id":"subj_foundations","strength":"recommended","reason":"A-03~05를 단원별 required"},{"id":"subj_cell_bio","strength":"recommended","reason":"B-01~03,B-06 병렬"}]},
 {"subject_id":"subj_mol_bio","requires":[{"id":"subj_cell_bio","strength":"recommended","reason":"B-01,B-03,B-08만 단원별 연결"},{"id":"subj_biochemistry","strength":"recommended","reason":"C-01,C-02,C-05를 단원별 required"}]},
 {"subject_id":"subj_genetics","requires":[{"id":"subj_cell_bio","strength":"recommended","reason":"B-08을 E-01 recommended, E-02 required"},{"id":"subj_mol_bio","strength":"recommended","reason":"E-04~09에서만 D 단원별 required"}]},
 {"subject_id":"subj_microbiology","requires":[{"id":"subj_cell_bio","strength":"recommended","reason":"B-01,B-02를 단원별 required"},{"id":"subj_biochemistry","strength":"recommended","reason":"F-04에서 C-06 required"},{"id":"subj_mol_bio","strength":"recommended","reason":"F-03/05에서 D-01/02 required"}]},
 {"subject_id":"subj_immunology","requires":[{"id":"subj_cell_bio","strength":"recommended","reason":"B-02,05,07,08,09 단원별 연결"},{"id":"subj_biochemistry","strength":"recommended","reason":"G-03에서 C-01 required"},{"id":"subj_mol_bio","strength":"recommended","reason":"D-04,D-06 단원별 recommended"}]},
 {"subject_id":"subj_physiology","requires":[{"id":"subj_foundations","strength":"recommended","reason":"A-01,A-04 단원별 required"},{"id":"subj_cell_bio","strength":"recommended","reason":"B-02,04,07 단원별 required"},{"id":"subj_biochemistry","strength":"recommended","reason":"C-01,04,10 단원별 recommended"}]},
 {"subject_id":"subj_dev_bio","requires":[{"id":"subj_cell_bio","strength":"recommended","reason":"B-07,B-08 단원별 required"},{"id":"subj_mol_bio","strength":"recommended","reason":"I-03/04에서 D-06 required"},{"id":"subj_genetics","strength":"recommended","reason":"E-05 단원별 recommended"}]},
 {"subject_id":"subj_evo_eco","requires":[{"id":"subj_foundations","strength":"recommended","reason":"A-01,A-05로 기초 진입 가능"},{"id":"subj_genetics","strength":"recommended","reason":"E-01,03,04를 J-01~03,08 단원별 recommended/병렬 연계"}]},
 {"subject_id":"subj_struct_bio","requires":[{"id":"subj_biochemistry","strength":"recommended","reason":"C-01,C-02를 K-01/07 required"},{"id":"subj_mol_bio","strength":"recommended","reason":"D-01,D-05를 K-03 recommended"}]},
 {"subject_id":"subj_bioinformatics","requires":[{"id":"subj_foundations","strength":"recommended","reason":"A-06을 L-01 required"},{"id":"subj_mol_bio","strength":"recommended","reason":"D-01,D-04를 L-02/03 required"},{"id":"subj_genetics","strength":"recommended","reason":"E-06~08을 L-02/03 병렬 연계"},{"id":"subj_biochemistry","strength":"recommended","reason":"C-01,C-07을 L-04/05 required"}]},
 {"subject_id":"subj_exp_bio","requires":[{"id":"subj_foundations","strength":"recommended","reason":"A-06,A-04를 기초 실험 단원 required; A~L 전 분야 병렬"}]},
]

parallel_tracks = [
 {"track_id":"track_cell_biochem","subject_ids":["subj_cell_bio","subj_biochemistry"],"rationale":"세포 구획(B)과 대사·생체분자(C) 상호 설명"},
 {"track_id":"track_mol_genetics","subject_ids":["subj_mol_bio","subj_genetics"],"rationale":"분자 기전(D)과 유전·유전체(E) 상호 보완"},
 {"track_id":"track_micro_immuno","subject_ids":["subj_microbiology","subj_immunology"],"rationale":"병원체(F)와 숙주 면역(G) 교차 학습"},
 {"track_id":"track_genetics_evo","subject_ids":["subj_genetics","subj_evo_eco"],"rationale":"진화·생태(J)와 집단유전학(E-03) 통합"},
 {"track_id":"track_methods_all","subject_ids":[s["id"] for s in subjects],"rationale":"실험생물학·연구방법론(M)을 A~L 12개 분야 각각의 학습 시점에 맞춰 상시 병렬 배치하는 통합 트랙(subject_ids에는 주체인 M을 포함해 총 13개 분야를 모두 명시)"},
]

ext_bridges = [
 {"id":"ext_bridge_chem_phys","target_subject_ids":["subj_foundations","subj_biochemistry","subj_physiology","subj_struct_bio"],"topics":["화학결합","산염기·pH","산화환원","ΔG·확산·막전위","기체분압·유체","파동·회절"],"level":1},
 {"id":"ext_bridge_math_stats_code","target_subject_ids":["subj_bioinformatics","subj_exp_bio","subj_genetics","subj_evo_eco"],"topics":["확률분포","가설검정·p-value·FDR","미분·로그·성장모델","행렬·PCA","Python/R 입문"],"level":1},
]

scope_boundaries = [
 {"boundary_id":"bound_mito_oxphos","review_ref":"rev_skeleton_0004","chapter_ids":["chap_mito_energy","chap_biochem_oxphos"],"related_chapter_ids":["chap_bioenergetics","chap_glycolysis_tca"],"division_of_scope":{"chap_mito_energy":"Level 2: 미토콘드리아 이중막·크리스타·기질 구획화, 세포호흡 배치, 산화적 인산화 개괄 및 역동성","chap_biochem_oxphos":"Level 3: 산화환원 전위(ΔE'°), 복합체 I~IV 전자전달 화학, Q 회로, 양성자 구동력 정량, ATP 합성효소 회전 촉매"}},
 {"boundary_id":"bound_senescence_diff","review_ref":"rev_skeleton_0005","chapter_ids":["chap_cell_diff_aging","chap_dev_cell_diff"],"related_chapter_ids":["chap_cell_cycle","chap_gene_expression_reg","chap_epigenetics","chap_stem_cells"],"division_of_scope":{"chap_cell_diff_aging":"Level 3(중심: 세포 노화와 세포 상태 가소성): p53/p21·p16/Rb 세포주기 정지, 텔로미어, SASP, 성체 상태 가소성(발생 분화는 I-04 연결)","chap_dev_cell_diff":"Level 3(중심: 배아 발생 세포 분화): 배아 운명 결정, 계통 분기, 마스터 전사인자 및 후성유전 분화 고정"}},
 {"boundary_id":"bound_transcriptome_3way","review_ref":"rev_skeleton_0006","chapter_ids":["chap_genomics_expr_analysis","chap_exp_gene_expr_analysis","chap_genome_transcriptome"],"related_chapter_ids":["chap_transcription_rna_proc","chap_ngs","chap_single_cell_genomics"],"division_of_scope":{"chap_genomics_expr_analysis":"E-07: 전사체 생물학적 의미·DEG/eQTL 해석 원리","chap_exp_gene_expr_analysis":"M-09: RNA 추출·RIN·RT-qPCR/RNA-seq 습식 실험 및 대조군 QC","chap_genome_transcriptome":"L-03: 리드 정렬·정규화·배치보정·차등발현·GSEA 계산 분석"}},
]

v5 = {
 "metadata":{"schema_version":"1.0","sprint":"Sprint 1 - Step 1 (Master Skeleton)","version":5,"previous_version":4,"status":"Review Required","author":"Gemini","order_index_policy":"order_index는 기본 화면 탐색 순서이며 엄격한 선수과목 순서가 아님."},
 "subjects":subjects,
 "prerequisite_resolution_policy":policy,
 "subject_prerequisites":subject_prerequisites,
 "parallel_learning_tracks":parallel_tracks,
 "external_foundation_bridges":ext_bridges,
 "scope_boundaries":scope_boundaries,
 "chapter_relations":rel,
 "chapters":chapters,
 "chapter_prerequisites_scope":{"coverage":"all_111_chapters","total_entries":111,"required_dag":True,"combined_required_recommended_dag":True,"requires_parallel_conflicts":0,"parallel_with_symmetric":True,"parallel_with_asymmetric_count":0},
 "chapter_prerequisites":cp_list,
}

json.dump(v5, open("master_skeleton_v5.json","w",encoding="utf-8"), ensure_ascii=False, indent=2)

# 최종 재검증
assert len(subjects)==13 and len(chapters)==111 and len(cp_list)==111
par=set()
for p in cp_list:
    for v in p["parallel_with"]: par.add((p["chapter_id"],v))
asym=[(u,v) for (u,v) in par if (v,u) not in par]
conflict=[(p["chapter_id"],v) for p in cp_list for v in p["parallel_with"] if v in {r["id"] for r in p["requires"]}]
print("v5 파일 생성 완료")
print("subjects/chapters/prereqs:", len(subjects), len(chapters), len(cp_list))
print("parallel 비대칭:", len(asym), "| 상충:", len(conflict), "| relations:", len(rel))
print("relation_type:", dict(Counter(r["relation_type"] for r in rel)))
print("requires:", dict(Counter(r["strength"] for p in cp_list for r in p["requires"])))
