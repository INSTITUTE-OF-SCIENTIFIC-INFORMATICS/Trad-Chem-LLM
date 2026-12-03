def slot(**kw):
    return kw

CHEMICAL = {'name': 'Azadirachtin/ Nimbicidine', 'smiles': 'CC=C(C)C(=O)OC1CC(C2(COC3C2C14COC(C4C(C3O)(C)C56C7CC(C5(O6)C)C8(C=COC8O7)O)(C(=O)OC)O)C(=O)OC)OC(=O)C', 'pubchem_cid': 5281303, 'molecular_formula': 'C35H44O16', 'molecular_weight': '720.7', 'chembl_id': 'CHEMBL509309', 'inchikey': 'FTNJWQUOZFUQQJ-NDAWSKJSSA-N'}

SLOTS = [
    slot(rank=1, uniprot_id='P22303', protein_acronym='ACHE', protein_name='Acetylcholinesterase', method='ChEMBL bioactivity (max pChEMBL)', score=4.53, evidence_type='experimental', best_structure='4M0E', structure_db='PDB', species='Homo sapiens', taxonomy_id=9606, go_terms='GO:0005604 (C:basement membrane) | GO:0005576 (C:extracellular region) | GO:0005794 (C:Golgi apparatus) | GO:0016020 (C:membrane) | GO:0031594 (C:neuromuscular junction)', diseases='', source='ChEMBL CHEMBL509309 activity data, accessed 2026-12-03'),
    slot(rank=2, uniprot_id='P06276', protein_acronym='BCHE', protein_name='Cholinesterase', method='ChEMBL bioactivity (max pChEMBL)', score=4.17, evidence_type='experimental', best_structure='6ZWI', structure_db='PDB', species='Homo sapiens', taxonomy_id=9606, go_terms='GO:0072562 (C:blood microparticle) | GO:0005788 (C:endoplasmic reticulum lumen) | GO:0005576 (C:extracellular region) | GO:0005886 (C:plasma membrane) | GO:0003990 (F:acetylcholinesterase activity)', diseases='Butyrylcholinesterase deficiency', source='ChEMBL CHEMBL509309 activity data, accessed 2026-12-03'),
]
