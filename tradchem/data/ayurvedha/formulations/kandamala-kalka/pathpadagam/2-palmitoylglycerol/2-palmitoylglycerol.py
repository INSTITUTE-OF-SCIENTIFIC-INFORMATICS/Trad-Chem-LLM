#!/usr/bin/env python3
"""2-Palmitoylglycerol contribution draft. Mixed evidence; see research notes."""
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
 'chemical_name': '2-Palmitoylglycerol',
 'smiles': 'CCCCCCCCCCCCCCCC(=O)OC(CO)CO',
 'pubchem_cid': '123409',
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
        uniprot_id='Q8N2K0',
        protein_name='Lysophosphatidylserine lipase ABHD12',
        protein_acronym='ABHD12',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=['syncytiotrophoblast'],
        best_structure='AlphaFold:AF-Q8N2K0-F1',
        other_structures=[],
        go_terms=['GO:0047372 monoacylglycerol lipase activity'],
        protein_diseases=['PHARC syndrome'],
        method='assay',
        score=148,
        source_ref='PMC6217928; Joshi et al. (2018) Table 1; C16:0 2-MAG; apparent Km (µM) 148 ± 31; Vmax 2.3 ± 0.4 nmol/mg protein/min; recombinant human ABHD12 in HEK293T membrane lysate; substrate hydrolysis, not inhibition',
    ),
    slot(  # rank 2
        uniprot_id='Q99685',
        protein_name='Monoglyceride lipase',
        protein_acronym='MGLL',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=['apical squamous epithelial cell'],
        best_structure='PDB:3HJU',
        other_structures=['PDB:6BQ0'],
        go_terms=['GO:0047372 monoacylglycerol lipase activity'],
        protein_diseases=[],
        method='assay',
        score=None,
        source_ref='PMID:22969151; ESTHER https://bioweb.supagro.inrae.fr/ESTHER/substrate/2-palmitoylglycerol and https://bioweb.supagro.inrae.fr/ESTHER/family/Carb_B_Chordata (accessed 2026-11-28); human substrate profiling, not inhibitor potency; exact numeric score not extracted',
    ),
    slot(  # rank 3
        uniprot_id='Q9BV23',
        protein_name='Monoacylglycerol lipase ABHD6',
        protein_acronym='ABHD6',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=[],
        best_structure='PDB:7OTS',
        other_structures=[],
        go_terms=['GO:0047372 monoacylglycerol lipase activity'],
        protein_diseases=[],
        method='assay',
        score=None,
        source_ref='PMID:22969151; ESTHER https://bioweb.supagro.inrae.fr/ESTHER/substrate/2-palmitoylglycerol and https://bioweb.supagro.inrae.fr/ESTHER/family/Carb_B_Chordata (accessed 2026-11-28); human substrate profiling, not inhibitor potency; exact numeric score not extracted',
    ),
    slot(  # rank 4
        uniprot_id='Q8TDV5',
        protein_name='Glucose-dependent insulinotropic receptor',
        protein_acronym='GPR119',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=['pancreatic islet cell', 'enteroendocrine cell'],
        best_structure='PDB:8ZRK',
        other_structures=['PDB:8VHF'],
        go_terms=['GO:0004930 G protein-coupled receptor activity'],
        protein_diseases=[],
        method='literature',
        score=None,
        source_ref='US20120128770A1 Table 2; reported EC50 >30 µM for 2-palmitoylglycerol, not an exact value; doi:10.3390/ijms17040450 (review); doi:10.1016/j.bbrc.2025.152546 (mouse STC-1 cell antagonist evidence, not human binding assay)',
    ),
    slot(  # rank 5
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
        score=96.72,
        source_ref='PlantaeDB https://plantaedb.com/compounds/2-palmitoylglycerol (accessed 2026-11-28); Super-PRED prediction probability (%)=96.72; model accuracy (%)=99.17; doi:10.1093/nar/gkac297; not experimentally confirmed',
    ),
    slot(  # rank 6
        uniprot_id='P35354',
        protein_name='Prostaglandin G/H synthase 2',
        protein_acronym='PTGS2',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=['neutrophil', 'monocyte'],
        best_structure='PDB:5IKR',
        other_structures=['PDB:5KIR'],
        go_terms=['GO:0004666 prostaglandin-endoperoxide synthase activity'],
        protein_diseases=[],
        method='Super-PRED',
        score=95.72,
        source_ref='PlantaeDB https://plantaedb.com/compounds/2-palmitoylglycerol (accessed 2026-11-28); Super-PRED prediction probability (%)=95.72; model accuracy (%)=89.63; doi:10.1093/nar/gkac297; not experimentally confirmed',
    ),
    slot(  # rank 7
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
        score=95.08,
        source_ref='PlantaeDB https://plantaedb.com/compounds/2-palmitoylglycerol (accessed 2026-11-28); Super-PRED prediction probability (%)=95.08; model accuracy (%)=96.09; doi:10.1093/nar/gkac297; not experimentally confirmed',
    ),
    slot(  # rank 8
        uniprot_id='Q99500',
        protein_name='Sphingosine 1-phosphate receptor 3',
        protein_acronym='S1PR3',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=['smooth muscle cell'],
        best_structure='PDB:7C4S',
        other_structures=[],
        go_terms=['GO:0038036 sphingosine-1-phosphate receptor activity'],
        protein_diseases=[],
        method='Super-PRED',
        score=94.94,
        source_ref='PlantaeDB https://plantaedb.com/compounds/2-palmitoylglycerol (accessed 2026-11-28); Super-PRED prediction probability (%)=94.94; model accuracy (%)=97.29; doi:10.1093/nar/gkac297; not experimentally confirmed',
    ),
    slot(  # rank 9
        uniprot_id='P07339',
        protein_name='Cathepsin D',
        protein_acronym='CTSD',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=['macrophage'],
        best_structure='PDB:6QBG',
        other_structures=[],
        go_terms=['GO:0004190 aspartic-type endopeptidase activity'],
        protein_diseases=['neuronal ceroid lipofuscinosis 10'],
        method='Super-PRED',
        score=94.29,
        source_ref='PlantaeDB https://plantaedb.com/compounds/2-palmitoylglycerol (accessed 2026-11-28); Super-PRED prediction probability (%)=94.29; model accuracy (%)=98.95; doi:10.1093/nar/gkac297; not experimentally confirmed',
    ),
    slot(  # rank 10
        uniprot_id='O95136',
        protein_name='Sphingosine 1-phosphate receptor 2',
        protein_acronym='S1PR2',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=['elongating spermatid'],
        best_structure='PDB:7T6B',
        other_structures=['PDB:9W0M'],
        go_terms=['GO:0038036 sphingosine-1-phosphate receptor activity'],
        protein_diseases=['nonsyndromic sensorineural hearing loss'],
        method='Super-PRED',
        score=91.83,
        source_ref='PlantaeDB https://plantaedb.com/compounds/2-palmitoylglycerol (accessed 2026-11-28); Super-PRED prediction probability (%)=91.83; model accuracy (%)=92.86; doi:10.1093/nar/gkac297; not experimentally confirmed',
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
