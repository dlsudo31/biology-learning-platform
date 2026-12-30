import json, collections

# --- v2 chapters: only fields that changed matter; re-list M + spot-check levels ---
# Full 111 re-validated structurally; here we focus on v2 deltas + new blocks.

subjects = {
    "subj_foundations":"A","subj_cell_bio":"B","subj_biochemistry":"C","subj_mol_bio":"D",
    "subj_genetics":"E","subj_microbiology":"F","subj_immunology":"G","subj_physiology":"H",
    "subj_dev_bio":"I","subj_evo_eco":"J","subj_struct_bio":"K","subj_bioinformatics":"L",
    "subj_exp_bio":"M"
}

# All valid chapter ids (from v1, unchanged set of 111)
valid_chapter_ids = set("""chap_life_organization chap_cell_theory_principles chap_chemical_elements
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

print(f"유효 chapter id 수 = {len(valid_chapter_ids)} (기대 111)")

# --- Try to parse block 2-2 as given (contains a suspected syntax error) ---
block_2_2 = r'''
{
  "parallel_learning_tracks": [
    { "track_id": "track_cell_biochem", "subject_ids": ["subj_cell_bio", "subj_biochemistry"] },
    { "track_methods_all", "subject_ids": ["subj_exp_bio"] }
  ]
}
'''
try:
    json.loads(block_2_2)
    print("[2-2 발췌] JSON 파싱 성공")
except json.JSONDecodeError as e:
    print(f"[2-2 발췌] JSON 파싱 실패 -> {e}")
