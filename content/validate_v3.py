import json, collections

valid = set("""chap_life_organization chap_cell_theory_principles chap_chemical_elements
chap_water_biomolecules chap_bio_thermodynamics chap_scientific_method chap_prokaryote_eukaryote
chap_membrane_transport chap_organelles chap_cytoskeleton chap_intracellular_trafficking
chap_mito_energy chap_cell_signaling chap_cell_cycle chap_cell_death_survival chap_cell_diff_aging
chap_protein_structure_func chap_enzyme_catalysis chap_enzyme_kinetics chap_carbs_lipids
chap_nucleic_acid_chem chap_bioenergetics chap_glycolysis_tca chap_biochem_oxphos
chap_lipid_amino_metabolism chap_metabolic_regulation chap_dna_rna_structure chap_dna_replication
chap_dna_damage_repair chap_transcription_rna_proc chap_translation_protein_syn
chap_gene_expression_reg chap_epigenetics chap_gene_editing chap_mol_reg_networks
chap_mendelian_genetics chap_chromosomes_mapping chap_population_genetics chap_mutation_variation
chap_molecular_genetics chap_genome_structure chap_genomics_expr_analysis chap_ngs
chap_single_cell_genomics chap_bacterial_physiology chap_archaea chap_viruses
chap_microbial_metabolism chap_microbial_genetics chap_microbial_ecology chap_host_microbe
chap_antibiotics_resistance chap_innate_immunity chap_adaptive_immunity chap_antigens_antibodies
chap_t_b_cells chap_immune_differentiation chap_cytokines_signaling chap_tolerance_autoimmunity
chap_vaccine_immunology chap_tumor_immunology chap_nervous_system chap_endocrine_system
chap_circulatory_system chap_respiratory_system chap_digestive_system chap_renal_homeostasis
chap_muscle_movement chap_tissue_phys_regulation chap_gametes_fertilization chap_embryogenesis
chap_cell_fate chap_dev_cell_diff chap_organogenesis chap_dev_signaling chap_stem_cells
chap_regenerative_bio chap_natural_selection chap_speciation chap_phylogenetics
chap_population_ecology chap_species_interactions chap_ecosystem_structure chap_biodiversity
chap_env_adaptation chap_protein_3d_structure chap_protein_folding chap_protein_complexes
chap_xray_crystallography chap_nmr_spectroscopy chap_cryo_em chap_structure_function_rel
chap_bio_data_analysis chap_sequence_analysis chap_genome_transcriptome chap_proteomics
chap_metabolomics chap_network_biology chap_systems_analysis chap_ai_biology chap_microscopy
chap_cell_culture chap_pcr chap_electrophoresis chap_western_blot chap_elisa chap_flow_cytometry
chap_immunofluorescence chap_exp_gene_expr_analysis chap_exp_design_stats chap_reproducibility""".split())

data = json.load(open("v3_prereqs.json"))
cp = data["chapter_prerequisites"]
print(f"[OK] JSON 파싱 성공. 항목 수 = {len(cp)} (기대 111)")

errors, warnings = [], []

# coverage: every chapter has exactly one entry
listed = [c["chapter_id"] for c in cp]
dup = [k for k,v in collections.Counter(listed).items() if v>1]
if dup: errors.append(f"중복 chapter_id 항목: {dup}")
missing_entry = valid - set(listed)
extra_entry = set(listed) - valid
if missing_entry: errors.append(f"항목 누락 chapter: {sorted(missing_entry)}")
if extra_entry: errors.append(f"알 수 없는 chapter 항목: {sorted(extra_entry)}")

# reference validity
for c in cp:
    for r in c.get("requires", []):
        if r["id"] not in valid: errors.append(f"{c['chapter_id']}: 알 수 없는 선수 {r['id']}")
        if r.get("strength") not in ("required","recommended"): errors.append(f"{c['chapter_id']}->{r['id']}: strength 이상 {r.get('strength')}")
    for p in c.get("parallel_with", []):
        if p not in valid: errors.append(f"{c['chapter_id']}: 알 수 없는 parallel {p}")

# self reference
for c in cp:
    for r in c.get("requires", []):
        if r["id"] == c["chapter_id"]: errors.append(f"{c['chapter_id']}: 자기 자신을 선수로 지정")

# ---- Cycle detection on REQUIRED edges only (Gemini's DAG claim) ----
graph_req = {c["chapter_id"]: [r["id"] for r in c.get("requires",[]) if r["strength"]=="required"] for c in cp}
# also build full graph (required+recommended) to check that too
graph_all = {c["chapter_id"]: [r["id"] for r in c.get("requires",[])] for c in cp}

def find_cycle(graph):
    WHITE, GRAY, BLACK = 0,1,2
    color = {n: WHITE for n in graph}
    stack = []
    cyc = []
    def dfs(n):
        color[n]=GRAY; stack.append(n)
        for m in graph.get(n,[]):
            if color.get(m,0)==GRAY:
                i = stack.index(m)
                cyc.append(stack[i:]+[m]); return True
            if color.get(m,0)==WHITE and dfs(m): return True
        color[n]=BLACK; stack.pop(); return False
    for n in list(graph):
        if color[n]==WHITE:
            if dfs(n): break
    return cyc

cyc_req = find_cycle(graph_req)
cyc_all = find_cycle(graph_all)

print("\n=== 검증 결과 ===")
print("항목 수 111 & 전 chapter 1:1 커버:", "OK" if not (dup or missing_entry or extra_entry) else "FAIL")
print("required 간선 DAG(순환 없음):", "OK (순환 0)" if not cyc_req else f"FAIL 순환 발견: {cyc_req}")
print("required+recommended 간선 순환:", "순환 없음" if not cyc_all else f"순환 발견: {cyc_all}")

print("\n=== ERRORS ===")
print("없음" if not errors else "\n".join(errors[:40]))
