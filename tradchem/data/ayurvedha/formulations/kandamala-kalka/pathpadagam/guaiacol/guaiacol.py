#!/usr/bin/env python3
"""Guaiacol contribution draft; assay-type grouping, not cross-assay affinity ranking."""
import sqlite3
import sys
from pathlib import Path

CHEMICAL = {'medicine': '',
 'system': '',
 'plant': '',
 'plant_type': '',
 'part_used': '',
 'family': '',
 'common_name': '',
 'chemical_name': 'Guaiacol',
 'smiles': 'COC1=CC=CC=C1O',
 'pubchem_cid': '460',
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
        uniprot_id='P00918',
        protein_name='Carbonic anhydrase 2',
        protein_acronym='CA2',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=['erythrocyte'],
        best_structure='PDB:3KS3',
        other_structures=['PDB:2ILI', 'PDB:1CA2'],
        go_terms=['GO:0004089 carbonate dehydratase activity'],
        protein_diseases=['osteopetrosis with renal tubular acidosis and cerebral calcification'],
        method='assay',
        score=2.94,
        source_ref='PMID:19231207; BindingDB BDBM50240369 (accessed 2026-11-28); Ki in micromolar; human erythrocyte esterase assay; additional reported Ki 2.98 and 5.63 micromolar',
    ),
    slot(  # rank 2
        uniprot_id='P22748',
        protein_name='Carbonic anhydrase 4',
        protein_acronym='CA4',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=['capillary endothelial cell'],
        best_structure='PDB:5JNC',
        other_structures=['PDB:5IPZ', 'PDB:1ZNC'],
        go_terms=['GO:0004089 carbonate dehydratase activity'],
        protein_diseases=[],
        method='assay',
        score=3.56,
        source_ref='BindingDB BDBM50240369 (accessed 2026-11-28); J Enzyme Inhib Med Chem 27:880-885 (2012); Ki in micromolar; human CA4 esterase assay',
    ),
    slot(  # rank 3
        uniprot_id='P00915',
        protein_name='Carbonic anhydrase 1',
        protein_acronym='CA1',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=['erythrocyte'],
        best_structure='PDB:7ZL5',
        other_structures=['PDB:2CAB'],
        go_terms=['GO:0004089 carbonate dehydratase activity'],
        protein_diseases=[],
        method='assay',
        score=7.5,
        source_ref='doi:10.3109/14756366.2014.956310 (Table 1; esterase assay); Ki in micromolar; alternative Ki 60.2 micromolar (PMID:19231207; BindingDB BDBM50240369 (accessed 2026-11-28))',
    ),
    slot(  # rank 4
        uniprot_id='O43570',
        protein_name='Carbonic anhydrase 12',
        protein_acronym='CA12',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=['renal collecting duct intercalated cell', 'distal convoluted tubule cell'],
        best_structure='PDB:9R31',
        other_structures=['PDB:1JD0', 'PDB:7PP9'],
        go_terms=['GO:0004089 carbonate dehydratase activity'],
        protein_diseases=['isolated hyperchlorhidrosis'],
        method='assay',
        score=9.83,
        source_ref='doi:10.3109/14756366.2014.956310 (Table 1; esterase assay); Ki in micromolar',
    ),
    slot(  # rank 5
        uniprot_id='Q16790',
        protein_name='Carbonic anhydrase 9',
        protein_acronym='CA9',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=['gastric chief cell', 'gastric parietal cell'],
        best_structure='PDB:6G9U',
        other_structures=['PDB:5DVX', 'PDB:9R8Y'],
        go_terms=['GO:0004089 carbonate dehydratase activity'],
        protein_diseases=[],
        method='assay',
        score=9.98,
        source_ref='doi:10.3109/14756366.2014.956310 (Table 1; esterase assay); Ki in micromolar',
    ),
    slot(  # rank 6
        uniprot_id='P23280',
        protein_name='Carbonic anhydrase 6',
        protein_acronym='CA6',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=['salivary serous acinar cell'],
        best_structure='PDB:3FE4',
        other_structures=[],
        go_terms=['GO:0004089 carbonate dehydratase activity'],
        protein_diseases=[],
        method='assay',
        score=217,
        source_ref='BindingDB BDBM50240369 (accessed 2026-11-28); J Enzyme Inhib Med Chem 27:880-885 (2012); Ki in micromolar; human CA6 esterase assay',
    ),
    slot(  # rank 7
        uniprot_id='Q8NGN3',
        protein_name='Olfactory receptor 10G4',
        protein_acronym='OR10G4',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=[],
        best_structure='AlphaFold:AF-Q8NGN3-F1',
        other_structures=[],
        go_terms=['GO:0004984 olfactory receptor activity'],
        protein_diseases=[],
        method='assay',
        score=-7.4,
        source_ref='PMCID:PMC3990440; log10 EC50 (M), reference allele ALTYMGPVRK; APTYMGPERK allele -7.7; cell-based activation assay',
    ),
    slot(  # rank 8
        uniprot_id='Q8NGN6',
        protein_name='Olfactory receptor 10G7',
        protein_acronym='OR10G7',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=[],
        best_structure='AlphaFold:AF-Q8NGN6-F1',
        other_structures=[],
        go_terms=['GO:0004984 olfactory receptor activity'],
        protein_diseases=[],
        method='assay',
        score=-6.0,
        source_ref='doi:10.1038/sdata.2015.2; PMID:25977809; PrimaryOdors guaiacol (accessed 2026-11-28); log10 EC50 (M), cell-based activation assay; 2019 dataset reports -2.4',
    ),
    slot(  # rank 9
        uniprot_id='Q8NGN4',
        protein_name='Olfactory receptor 10G9',
        protein_acronym='OR10G9',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=[],
        best_structure='AlphaFold:AF-Q8NGN4-F1',
        other_structures=[],
        go_terms=['GO:0004984 olfactory receptor activity'],
        protein_diseases=[],
        method='assay',
        score=-2.49,
        source_ref='doi:10.1073/pnas.1804106115; PrimaryOdors guaiacol (accessed 2026-11-28); log10 EC50 (M), cell-based activation assay; allele/assay dependent',
    ),
    slot(  # rank 10
        uniprot_id='P05164',
        protein_name='Myeloperoxidase',
        protein_acronym='MPO',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=['neutrophil', 'monocyte'],
        best_structure='PDB:5FIW',
        other_structures=['PDB:1CXP', 'PDB:3F9P'],
        go_terms=['GO:0004601 peroxidase activity'],
        protein_diseases=['myeloperoxidase deficiency'],
        method='assay',
        score='',
        source_ref='PMID:9820817; PMID:21097707; enzymatic substrate oxidation by human MPO; kcat 1050 +/- 150 per minute reported in latter study; no comparable potency score assigned',
    ),
]


def main():
    for parent in Path(__file__).resolve().parents:
        candidate = parent / "contributions"
        if (candidate / "import_data.py").is_file():
            sys.path.insert(0, str(candidate))
            break
        if (parent / "import_data.py").is_file():
            sys.path.insert(0, str(parent))
            break
    from import_data import import_record, DB_DEFAULT
    with sqlite3.connect(DB_DEFAULT) as conn:
        conn.execute("PRAGMA foreign_keys=ON")
        import_record(conn, dict(CHEMICAL, targets=TARGETS))
    print(f"Saved {CHEMICAL['chemical_name']} with {len(TARGETS)} target protein(s).")


if __name__ == "__main__":
    main()
