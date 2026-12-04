#!/usr/bin/env python3
"""Neophytadiene contribution draft. Scores are Super-PRED probabilities, not affinities."""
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
 'chemical_name': 'Neophytadiene',
 'smiles': 'CC(C)CCCC(C)CCCC(C)CCCC(=C)C=C',
 'pubchem_cid': '10446',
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
        uniprot_id='P07339',
        protein_name='Cathepsin D',
        protein_acronym='CTSD',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=['macrophage'],
        best_structure='PDB:6QBG',
        other_structures=['PDB:1LYB'],
        go_terms=['GO:0004190 aspartic-type endopeptidase activity'],
        protein_diseases=['neuronal ceroid lipofuscinosis 10'],
        method='Super-PRED',
        score=88.2,
        source_ref='PlantaeDB https://plantaedb.com/compounds/neophytadiene (accessed 2026-11-28); Super-PRED prediction probability (%)=88.20; model accuracy (%)=98.95; doi:10.1093/nar/gkac297',
    ),
    slot(  # rank 2
        uniprot_id='P19838',
        protein_name='Nuclear factor NF-kappa-B p105 subunit',
        protein_acronym='NFKB1',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=['neutrophil', 'mast cell'],
        best_structure='PDB:1SVC',
        other_structures=[],
        go_terms=['GO:0006954 inflammatory response'],
        protein_diseases=['common variable immunodeficiency 12'],
        method='Super-PRED',
        score=86.58,
        source_ref='PlantaeDB https://plantaedb.com/compounds/neophytadiene (accessed 2026-11-28); Super-PRED prediction probability (%)=86.58; model accuracy (%)=96.09; doi:10.1093/nar/gkac297',
    ),
    slot(  # rank 3
        uniprot_id='P15144',
        protein_name='Aminopeptidase N',
        protein_acronym='ANPEP',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=['enterocyte'],
        best_structure='PDB:4FYR',
        other_structures=['PDB:4FYS', 'PDB:9X9K'],
        go_terms=['GO:0004177 aminopeptidase activity'],
        protein_diseases=[],
        method='Super-PRED',
        score=84.51,
        source_ref='PlantaeDB https://plantaedb.com/compounds/neophytadiene (accessed 2026-11-28); Super-PRED prediction probability (%)=84.51; model accuracy (%)=93.31; doi:10.1093/nar/gkac297',
    ),
    slot(  # rank 4
        uniprot_id='Q9Y345',
        protein_name='Sodium- and chloride-dependent glycine transporter 2',
        protein_acronym='SLC6A5',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=['glycinergic neuron'],
        best_structure='PDB:9HUE',
        other_structures=[],
        go_terms=['GO:0015375 glycine:sodium symporter activity'],
        protein_diseases=['hyperekplexia 3'],
        method='Super-PRED',
        score=84.47,
        source_ref='PlantaeDB https://plantaedb.com/compounds/neophytadiene (accessed 2026-11-28); Super-PRED prediction probability (%)=84.47; model accuracy (%)=99.17; doi:10.1093/nar/gkac297',
    ),
    slot(  # rank 5
        uniprot_id='P07451',
        protein_name='Carbonic anhydrase 3',
        protein_acronym='CA3',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=['skeletal myocyte'],
        best_structure='PDB:1Z93',
        other_structures=['PDB:1Z97'],
        go_terms=['GO:0004089 carbonate dehydratase activity'],
        protein_diseases=[],
        method='Super-PRED',
        score=84.01,
        source_ref='PlantaeDB https://plantaedb.com/compounds/neophytadiene (accessed 2026-11-28); Super-PRED prediction probability (%)=84.01; model accuracy (%)=87.45; doi:10.1093/nar/gkac297',
    ),
    slot(  # rank 6
        uniprot_id='P15428',
        protein_name='15-hydroxyprostaglandin dehydrogenase [NAD(+)]',
        protein_acronym='HPGD',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=['mast cell'],
        best_structure='PDB:9PFL',
        other_structures=[],
        go_terms=['GO:0016404 15-hydroxyprostaglandin dehydrogenase (NAD+) activity'],
        protein_diseases=['primary hypertrophic osteoarthropathy autosomal recessive 1'],
        method='Super-PRED',
        score=83.75,
        source_ref='PlantaeDB https://plantaedb.com/compounds/neophytadiene (accessed 2026-11-28); Super-PRED prediction probability (%)=83.75; model accuracy (%)=83.57; doi:10.1093/nar/gkac297',
    ),
    slot(  # rank 7
        uniprot_id='P00533',
        protein_name='Epidermal growth factor receptor',
        protein_acronym='EGFR',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=['keratinocyte'],
        best_structure='PDB:1M17',
        other_structures=['PDB:4HJO'],
        go_terms=['GO:0004714 transmembrane receptor protein tyrosine kinase activity'],
        protein_diseases=['lung adenocarcinoma'],
        method='Super-PRED',
        score=83.46,
        source_ref='PlantaeDB https://plantaedb.com/compounds/neophytadiene (accessed 2026-11-28); Super-PRED prediction probability (%)=83.46; model accuracy (%)=97.34; doi:10.1093/nar/gkac297',
    ),
    slot(  # rank 8
        uniprot_id='Q99500',
        protein_name='Sphingosine 1-phosphate receptor 3',
        protein_acronym='S1PR3',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=['smooth muscle cell'],
        best_structure='PDB:7C4S',
        other_structures=['PDB:9WP9', 'PDB:9L74'],
        go_terms=['GO:0038036 sphingosine-1-phosphate receptor activity'],
        protein_diseases=[],
        method='Super-PRED',
        score=83.22,
        source_ref='PlantaeDB https://plantaedb.com/compounds/neophytadiene (accessed 2026-11-28); Super-PRED prediction probability (%)=83.22; model accuracy (%)=97.29; doi:10.1093/nar/gkac297',
    ),
    slot(  # rank 9
        uniprot_id='O00329',
        protein_name='Phosphatidylinositol 4,5-bisphosphate 3-kinase catalytic subunit delta isoform',
        protein_acronym='PIK3CD',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=['neutrophil'],
        best_structure='PDB:9L3R',
        other_structures=[],
        go_terms=['GO:0016303 1-phosphatidylinositol-3-kinase activity'],
        protein_diseases=['activated PI3K-delta syndrome 1'],
        method='Super-PRED',
        score=82.76,
        source_ref='PlantaeDB https://plantaedb.com/compounds/neophytadiene (accessed 2026-11-28); Super-PRED prediction probability (%)=82.76; model accuracy (%)=96.47; doi:10.1093/nar/gkac297',
    ),
    slot(  # rank 10
        uniprot_id='P27695',
        protein_name='DNA repair nuclease/redox regulator APEX1',
        protein_acronym='APEX1',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=[],
        best_structure='PDB:4LND',
        other_structures=[],
        go_terms=['GO:0003906 DNA-(apurinic or apyrimidinic site) endonuclease activity'],
        protein_diseases=[],
        method='Super-PRED',
        score=82.1,
        source_ref='PlantaeDB https://plantaedb.com/compounds/neophytadiene (accessed 2026-11-28); Super-PRED prediction probability (%)=82.10; model accuracy (%)=91.11; doi:10.1093/nar/gkac297',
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
