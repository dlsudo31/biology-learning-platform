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

boundary_ids = {"bound_mito_oxphos","bound_senescence_diff","bound_transcriptome_3way"}
d = json.load(open("v4_prereqs.json"))
cp = d["chapter_prerequisites"]; cr = d["chapter_relations"]
errors=[]

# coverage
listed=[c["chapter_id"] for c in cp]
assert len(listed)==111, len(listed)
# requires vs parallel conflict
conflicts=[]
for c in cp:
    reqs={r["id"] for r in c.get("requires",[])}
    pars=set(c.get("parallel_with",[]))
    for o in reqs & pars: conflicts.append((c["chapter_id"],o))

# cycle (required + recommended)
g={c["chapter_id"]:[r["id"] for r in c.get("requires",[])] for c in cp}
def find_cycle(graph):
    color={n:0 for n in graph}; stack=[]; cyc=[]
    def dfs(n):
        color[n]=1; stack.append(n)
        for m in graph.get(n,[]):
            if color.get(m,0)==1:
                cyc.append(stack[stack.index(m):]+[m]); return True
            if color.get(m,0)==0 and dfs(m): return True
        color[n]=2; stack.pop(); return False
    for n in list(graph):
        if color[n]==0 and dfs(n): break
    return cyc
cyc=find_cycle(g)

# parallel symmetry (bidirectional parallel)
par={c["chapter_id"]:set(c.get("parallel_with",[])) for c in cp}
asym=[]
for a in par:
    for b in par[a]:
        if a not in par.get(b,set()): asym.append((a,b))

# chapter_relations checks
rel_ids=[r["relation_id"] for r in cr]
dup_rel=[k for k,v in collections.Counter(rel_ids).items() if v>1]
bad_ref=[]
rt_counts=collections.Counter()
for r in cr:
    rt_counts[r["relation_type"]]+=1
    for f in ("from_chapter_id","to_chapter_id"):
        if r[f] not in valid: bad_ref.append((r["relation_id"],r[f]))
    if r["boundary_ref"] is not None and r["boundary_ref"] not in boundary_ids:
        bad_ref.append((r["relation_id"],r["boundary_ref"]))
    if not isinstance(r["bidirectional"], bool): errors.append(f"{r['relation_id']} bidirectional 비불리언")
# duplicate chapter pair in relations (unordered)
pairs=collections.Counter(tuple(sorted([r["from_chapter_id"],r["to_chapter_id"]])) for r in cr)
dup_pairs=[k for k,v in pairs.items() if v>1]

print("chapter_prerequisites 수:", len(cp))
print("requires↔parallel 상충:", len(conflicts), conflicts if conflicts else "")
print("통합(required+recommended) 순환:", "없음(DAG)" if not cyc else cyc)
print("parallel_with 비대칭 수:", len(asym))
print("chapter_relations 수:", len(cr))
print("relation_id 중복:", dup_rel if dup_rel else "없음")
print("relation 참조 오류:", bad_ref if bad_ref else "없음")
print("relation_type 분포:", dict(rt_counts))
print("동일 단원쌍 중복 relation:", dup_pairs if dup_pairs else "없음")
print("남은 ERRORS:", errors if errors else "없음")
