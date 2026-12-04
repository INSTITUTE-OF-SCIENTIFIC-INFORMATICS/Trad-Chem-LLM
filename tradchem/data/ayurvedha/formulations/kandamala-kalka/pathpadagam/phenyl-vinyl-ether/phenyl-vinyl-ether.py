#!/usr/bin/env python3
"""Phenyl vinyl ether: nine Super-PRED target predictions, not verified binding.
See the research notes supplied with this draft before importing.
"""

CHEMICAL = {'medicine': '',
 'system': '',
 'plant': '',
 'plant_type': '',
 'part_used': '',
 'family': '',
 'common_name': '',
 'chemical_name': 'phenyl vinyl ether',
 'smiles': 'C=COC1=CC=CC=C1',
 'pubchem_cid': '69840',
 'diseases': []}

def slot(uniprot_id="", protein_name="", protein_acronym="", species="", taxon_id="",
         cell_types=(), best_structure="", other_structures=(), go_terms=(),
         protein_diseases=(), method="", score="", source_ref=""):
    return dict(uniprot_id=uniprot_id, protein_name=protein_name, protein_acronym=protein_acronym,
                species=species, taxon_id=taxon_id, cell_types=list(cell_types),
                best_structure=best_structure, other_structures=list(other_structures),
                go_terms=list(go_terms), protein_diseases=list(protein_diseases),
                method=method, score=score, source_ref=source_ref)

TARGETS = [
    slot(  # rank 1
        uniprot_id='P27338',
        protein_name='Amine oxidase [flavin-containing] B',
        protein_acronym='MAOB',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=['hepatocytes', 'mast cells', 'ependymal cells', 'enterocytes'],
        best_structure='PDB:2V5Z',
        other_structures=['PDB:1S3B'],
        go_terms=['GO:0097621 monoamine oxidase activity'],
        protein_diseases=[],
        method='Super-PRED',
        score=92.66,
        source_ref='PlantaeDB (Super-PRED prediction, probability %, accessed 2026-12-02): https://plantaedb.com/compounds/phenyl-vinyl-ether | UniProtKB: https://www.uniprot.org/uniprotkb/P27338/entry | RCSB PDB: https://www.rcsb.org/structure/2V5Z | GO: https://www.ebi.ac.uk/QuickGO/term/GO:0097621 | Human Protein Atlas (selected cell types, RNA and/or protein expression): https://www.proteinatlas.org/ENSG00000069535-MAOB',
    ),
    slot(  # rank 2
        uniprot_id='P08912',
        protein_name='Muscarinic acetylcholine receptor M5',
        protein_acronym='CHRM5',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=['oligodendrocytes', 'cardiomyocytes', 'retinal ganglion cells'],
        best_structure='PDB:6OL9',
        other_structures=['PDB:9EK0'],
        go_terms=['GO:0016907 G protein-coupled acetylcholine receptor activity'],
        protein_diseases=[],
        method='Super-PRED',
        score=91.65,
        source_ref='PlantaeDB (Super-PRED prediction, probability %, accessed 2026-12-02): https://plantaedb.com/compounds/phenyl-vinyl-ether | UniProtKB: https://www.uniprot.org/uniprotkb/P08912/entry | RCSB PDB: https://www.rcsb.org/structure/6OL9 | GO: https://www.ebi.ac.uk/QuickGO/term/GO:0016907 | Human Protein Atlas (selected cell types, RNA and/or protein expression): https://www.proteinatlas.org/ENSG00000184984-CHRM5',
    ),
    slot(  # rank 3
        uniprot_id='O15164',
        protein_name='Transcription intermediary factor 1-alpha',
        protein_acronym='TRIM24',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=['granulosa cells', 'thymocytes'],
        best_structure='PDB:5H1T',
        other_structures=['PDB:3O33', 'PDB:5H1U'],
        go_terms=['GO:0140118 histone H3K23ac reader activity'],
        protein_diseases=[],
        method='Super-PRED',
        score=91.63,
        source_ref='PlantaeDB (Super-PRED prediction, probability %, accessed 2026-12-02): https://plantaedb.com/compounds/phenyl-vinyl-ether | UniProtKB: https://www.uniprot.org/uniprotkb/O15164/entry | RCSB PDB: https://www.rcsb.org/structure/5H1T | GO: https://www.ebi.ac.uk/QuickGO/term/GO:0140118 | Human Protein Atlas (selected cell types, RNA and/or protein expression): https://www.proteinatlas.org/ENSG00000122779-TRIM24',
    ),
    slot(  # rank 4
        uniprot_id='P27695',
        protein_name='DNA repair nuclease/redox regulator APEX1',
        protein_acronym='APEX1',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=[],
        best_structure='PDB:7TC2',
        other_structures=['PDB:7MCR'],
        go_terms=['GO:0003906 DNA-(apurinic or apyrimidinic site) endonuclease activity'],
        protein_diseases=[],
        method='Super-PRED',
        score=89.24,
        source_ref='PlantaeDB (Super-PRED prediction, probability %, accessed 2026-12-02): https://plantaedb.com/compounds/phenyl-vinyl-ether | UniProtKB: https://www.uniprot.org/uniprotkb/P27695/entry | RCSB PDB: https://www.rcsb.org/structure/7TC2 | GO: https://www.ebi.ac.uk/QuickGO/term/GO:0003906',
    ),
    slot(  # rank 5
        uniprot_id='P23219',
        protein_name='Prostaglandin G/H synthase 1',
        protein_acronym='PTGS1',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=['platelets', 'tuft cells'],
        best_structure='PDB:6Y3C',
        other_structures=[],
        go_terms=['GO:0004666 prostaglandin-endoperoxide synthase activity'],
        protein_diseases=['platelet-type bleeding disorder 12'],
        method='Super-PRED',
        score=86.8,
        source_ref='PlantaeDB (Super-PRED prediction, probability %, accessed 2026-12-02): https://plantaedb.com/compounds/phenyl-vinyl-ether | UniProtKB: https://www.uniprot.org/uniprotkb/P23219/entry | RCSB PDB: https://www.rcsb.org/structure/6Y3C | GO: https://www.ebi.ac.uk/QuickGO/term/GO:0004666 | Human Protein Atlas (selected cell types, RNA and/or protein expression): https://www.proteinatlas.org/ENSG00000095303-PTGS1 | Protein-disease evidence: doi:10.1002/ajh.26076; ClinGen MONDO:0011588 (limited gene-disease validity)',
    ),
    slot(  # rank 6
        uniprot_id='Q13887',
        protein_name='Krueppel-like factor 5',
        protein_acronym='KLF5',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=['keratinocytes'],
        best_structure='PDB:2EBT',
        other_structures=[],
        go_terms=['GO:0003700 DNA-binding transcription factor activity'],
        protein_diseases=[],
        method='Super-PRED',
        score=83.7,
        source_ref='PlantaeDB (Super-PRED prediction, probability %, accessed 2026-12-02): https://plantaedb.com/compounds/phenyl-vinyl-ether | UniProtKB: https://www.uniprot.org/uniprotkb/Q13887/entry | RCSB PDB: https://www.rcsb.org/structure/2EBT | GO: https://www.ebi.ac.uk/QuickGO/term/GO:0003700 | Human Protein Atlas (selected cell types, RNA and/or protein expression): https://www.proteinatlas.org/ENSG00000102554-KLF5',
    ),
    slot(  # rank 7
        uniprot_id='P11229',
        protein_name='Muscarinic acetylcholine receptor M1',
        protein_acronym='CHRM1',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=['prostatic glandular cells'],
        best_structure='PDB:5CXV',
        other_structures=['PDB:9JEA'],
        go_terms=['GO:0016907 G protein-coupled acetylcholine receptor activity'],
        protein_diseases=[],
        method='Super-PRED',
        score=81.08,
        source_ref='PlantaeDB (Super-PRED prediction, probability %, accessed 2026-12-02): https://plantaedb.com/compounds/phenyl-vinyl-ether | UniProtKB: https://www.uniprot.org/uniprotkb/P11229/entry | RCSB PDB: https://www.rcsb.org/structure/5CXV | GO: https://www.ebi.ac.uk/QuickGO/term/GO:0016907 | Human Protein Atlas (selected cell types, RNA and/or protein expression): https://www.proteinatlas.org/ENSG00000168539-CHRM1',
    ),
    slot(  # rank 8
        uniprot_id='P08173',
        protein_name='Muscarinic acetylcholine receptor M4',
        protein_acronym='CHRM4',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=['goblet cells', 'cone photoreceptor cells', 'pancreatic islet cells'],
        best_structure='PDB:5DSG',
        other_structures=['PDB:7TRS', 'PDB:8FX5'],
        go_terms=['GO:0016907 G protein-coupled acetylcholine receptor activity'],
        protein_diseases=[],
        method='Super-PRED',
        score=80.4,
        source_ref='PlantaeDB (Super-PRED prediction, probability %, accessed 2026-12-02): https://plantaedb.com/compounds/phenyl-vinyl-ether | UniProtKB: https://www.uniprot.org/uniprotkb/P08173/entry | RCSB PDB: https://www.rcsb.org/structure/5DSG | GO: https://www.ebi.ac.uk/QuickGO/term/GO:0016907 | Human Protein Atlas (selected cell types, RNA and/or protein expression): https://www.proteinatlas.org/ENSG00000180720-CHRM4',
    ),
    slot(  # rank 9
        uniprot_id='P09211',
        protein_name='Glutathione S-transferase P',
        protein_acronym='GSTP1',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=[],
        best_structure='PDB:3GSS',
        other_structures=['PDB:3DGQ', 'PDB:5GSS'],
        go_terms=['GO:0004364 glutathione transferase activity'],
        protein_diseases=[],
        method='Super-PRED',
        score=80.01,
        source_ref='PlantaeDB (Super-PRED prediction, probability %, accessed 2026-12-02): https://plantaedb.com/compounds/phenyl-vinyl-ether | UniProtKB: https://www.uniprot.org/uniprotkb/P09211/entry | RCSB PDB: https://www.rcsb.org/structure/3GSS | GO: https://www.ebi.ac.uk/QuickGO/term/GO:0004364',
    ),
]


def main():
    import sqlite3
    import sys
    from pathlib import Path
    # Locate the repository only when executing the importer.
    repo = next((d for d in Path(__file__).resolve().parents
                 if (d / "contributions" / "import_data.py").is_file()), None)
    if repo is None:
        raise RuntimeError("Place this folder in the Trad-Chem-LLM repository first.")
    sys.path.insert(0, str(repo / "contributions"))
    from import_data import import_record, DB_DEFAULT
    # The plant association is unverified; prevent accidental insertion.
    if not CHEMICAL["plant"] or not CHEMICAL["medicine"]:
        raise RuntimeError("Research draft: verify botanical provenance before importing.")
    with sqlite3.connect(DB_DEFAULT) as conn:
        conn.execute("PRAGMA foreign_keys=ON")
        import_record(conn, dict(CHEMICAL, targets=TARGETS))


if __name__ == "__main__":
    main()
