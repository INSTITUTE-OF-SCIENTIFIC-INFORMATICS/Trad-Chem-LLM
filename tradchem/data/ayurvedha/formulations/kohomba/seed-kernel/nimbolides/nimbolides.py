def slot(**kw):
    return kw

CHEMICAL = {'name': 'nimbolides', 'smiles': 'CC1=C2C(CC1C3=COC=C3)OC4C2(C(C5(C6C4OC(=O)C6(C=CC5=O)C)C)CC(=O)OC)C', 'pubchem_cid': 12313376, 'molecular_formula': 'C27H30O7', 'molecular_weight': '466.5', 'chembl_id': 'CHEMBL426690', 'inchikey': 'JZIQWNPPBKFOPT-LSYMHUITSA-N'}

SLOTS = [
    slot(rank=1, uniprot_id='Q9Y508', protein_acronym='RNF114', protein_name='E3 ubiquitin-protein ligase RNF114', method='ChEMBL bioactivity (max pChEMBL)', score=6.14, evidence_type='experimental', best_structure='AF-Q9Y508-F1', structure_db='AlphaFold', species='Homo sapiens', taxonomy_id=9606, go_terms='GO:0005737 (C:cytoplasm) | GO:0005829 (C:cytosol) | GO:0005634 (C:nucleus) | GO:0061630 (F:ubiquitin protein ligase activity) | GO:0000209 (P:protein polyubiquitination)', diseases='', source='ChEMBL CHEMBL426690 activity data, accessed 2026-12-03'),
]
