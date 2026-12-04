#!/usr/bin/env python3
"""2-Monopalmitin: provisional Trad-Chem-LLM contribution.
Chemical occurrence: doi:10.6026/97320630019190, Table 3, mixed plant extract.
Do not infer single-plant occurrence. Botanical association fields intentionally blank.
Rank by evidence tier, not a single affinity metric. Structural entries are candidate
representatives, not validated 2-monopalmitin complexes. Review before importing.
"""

CHEMICAL = {'medicine': '',
 'system': 'Ayurveda',
 'plant': '',
 'plant_type': '',
 'part_used': '',
 'family': '',
 'common_name': '',
 'chemical_name': '2-Monopalmitin',
 'smiles': 'CCCCCCCCCCCCCCCC(=O)OC(CO)CO',
 'pubchem_cid': '123409',
 'diseases': []}

def slot(uniprot_id="", protein_name="", protein_acronym="", species="", taxon_id="",
         cell_types=(), best_structure="", other_structures=(), go_terms=(),
         protein_diseases=(), method="", score="", source_ref=""):
    return dict(uniprot_id=uniprot_id, protein_name=protein_name,
                protein_acronym=protein_acronym, species=species, taxon_id=taxon_id,
                cell_types=list(cell_types), best_structure=best_structure,
                other_structures=list(other_structures), go_terms=list(go_terms),
                protein_diseases=list(protein_diseases), method=method,
                score=score, source_ref=source_ref)

TARGETS = [
    slot(  # rank 1
        uniprot_id='Q9BV23',
        protein_name='Monoacylglycerol lipase ABHD6',
        protein_acronym='ABHD6',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=['proximal tubular cell'],
        best_structure='PDB:7OTS',
        other_structures=[],
        go_terms=['GO:0047372 monoacylglycerol lipase activity'],
        protein_diseases=[],
        method='assay',
        score='',
        source_ref='pmid:22969151 (C16:0 2-palmitoylglycerol substrate hydrolysis; no comparable affinity value extracted) | UniProt https://www.uniprot.org/uniprotkb/Q9BV23/entry | RCSB https://www.rcsb.org/structure/7OTS | Human Protein Atlas https://www.proteinatlas.org/search/ABHD6 (accessed 2026-12-03)',
    ),
    slot(  # rank 2
        uniprot_id='Q99685',
        protein_name='Monoglyceride lipase',
        protein_acronym='MGLL',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=['type I alveolar cell', 'cardiomyocyte'],
        best_structure='PDB:6AX1',
        other_structures=[],
        go_terms=['GO:0047372 monoacylglycerol lipase activity'],
        protein_diseases=[],
        method='assay',
        score='',
        source_ref='pmid:22969151 (C16:0 2-palmitoylglycerol substrate hydrolysis; no comparable affinity value extracted) | UniProt https://www.uniprot.org/uniprotkb/Q99685/entry | RCSB https://www.rcsb.org/structure/6AX1 | Human Protein Atlas https://www.proteinatlas.org/search/MGLL (accessed 2026-12-03)',
    ),
    slot(  # rank 3
        uniprot_id='P28482',
        protein_name='Mitogen-activated protein kinase 1',
        protein_acronym='MAPK1',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=['mast cell'],
        best_structure='PDB:5BVE',
        other_structures=['PDB:4QP3'],
        go_terms=['GO:0004707 MAP kinase activity'],
        protein_diseases=[],
        method='assay',
        score=12589.3,
        source_ref='IMPPAT https://cb.imsc.res.in/imppat/humantargets/IMPPAT3_PHYID015282 (accessed 2026-12-03) via NPASS; PlantaeDB https://plantaedb.com/compounds/2-palmitoylglycerol (accessed 2026-12-03) via CMAUP, potency in nM; original endpoint unverified | UniProt https://www.uniprot.org/uniprotkb/P28482/entry | RCSB https://www.rcsb.org/structure/5BVE | Human Protein Atlas https://www.proteinatlas.org/search/MAPK1 (accessed 2026-12-03)',
    ),
    slot(  # rank 4
        uniprot_id='P10636',
        protein_name='Microtubule-associated protein tau',
        protein_acronym='MAPT',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=['neuron'],
        best_structure='PDB:2MZ7',
        other_structures=[],
        go_terms=['GO:0008017 microtubule binding'],
        protein_diseases=['frontotemporal dementia 1'],
        method='assay',
        score=25118.9,
        source_ref='IMPPAT https://cb.imsc.res.in/imppat/humantargets/IMPPAT3_PHYID015282 (accessed 2026-12-03) via NPASS; PlantaeDB https://plantaedb.com/compounds/2-palmitoylglycerol (accessed 2026-12-03) via CMAUP, minimum reported potency in nM; original endpoint unverified; structure is a fragment, chemical-binding site unknown | UniProt https://www.uniprot.org/uniprotkb/P10636/entry | RCSB https://www.rcsb.org/structure/2MZ7 | Human Protein Atlas https://www.proteinatlas.org/search/MAPT (accessed 2026-12-03)',
    ),
    slot(  # rank 5
        uniprot_id='O15296',
        protein_name='Polyunsaturated fatty acid lipoxygenase ALOX15B',
        protein_acronym='ALOX15B',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=['macrophage', 'monocyte', 'microglial cell'],
        best_structure='PDB:4NRE',
        other_structures=[],
        go_terms=['GO:0050473 arachidonate 15-lipoxygenase activity'],
        protein_diseases=[],
        method='assay',
        score='',
        source_ref='IMPPAT https://cb.imsc.res.in/imppat/humantargets/IMPPAT3_PHYID015282 (accessed 2026-12-03) via NPASS; primary endpoint not verified | UniProt https://www.uniprot.org/uniprotkb/O15296/entry | RCSB https://www.rcsb.org/structure/4NRE | Human Protein Atlas https://www.proteinatlas.org/search/ALOX15B (accessed 2026-12-03)',
    ),
    slot(  # rank 6
        uniprot_id='P08183',
        protein_name='ATP-dependent translocase ABCB1',
        protein_acronym='ABCB1',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=['enterocyte', 'endothelial cell'],
        best_structure='PDB:9CTC',
        other_structures=['PDB:6C0V'],
        go_terms=['GO:0042626 ATPase-coupled transmembrane transporter activity'],
        protein_diseases=['inflammatory bowel disease 13'],
        method='assay',
        score='',
        source_ref='IMPPAT https://cb.imsc.res.in/imppat/humantargets/IMPPAT3_PHYID015282 (accessed 2026-12-03) via ChEMBL; primary endpoint not verified; disease susceptibility annotation | UniProt https://www.uniprot.org/uniprotkb/P08183/entry | RCSB https://www.rcsb.org/structure/9CTC | Human Protein Atlas https://www.proteinatlas.org/search/ABCB1 (accessed 2026-12-03)',
    ),
    slot(  # rank 7
        uniprot_id='Q9Y345',
        protein_name='Sodium- and chloride-dependent glycine transporter 2',
        protein_acronym='SLC6A5',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=['glycinergic neuron'],
        best_structure='PDB:9HUG',
        other_structures=['PDB:9WBR'],
        go_terms=['GO:0015375 glycine:sodium symporter activity'],
        protein_diseases=['hyperekplexia 3'],
        method='Super-PRED',
        score=96.72,
        source_ref='PlantaeDB https://plantaedb.com/compounds/2-palmitoylglycerol (accessed 2026-12-03); published prediction probability in percent; not a new run | UniProt https://www.uniprot.org/uniprotkb/Q9Y345/entry | RCSB https://www.rcsb.org/structure/9HUG | Human Protein Atlas https://www.proteinatlas.org/search/SLC6A5 (accessed 2026-12-03)',
    ),
    slot(  # rank 8
        uniprot_id='P35354',
        protein_name='Prostaglandin G/H synthase 2',
        protein_acronym='PTGS2',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=['macrophage', 'monocyte'],
        best_structure='PDB:5IKR',
        other_structures=['PDB:5F1A'],
        go_terms=['GO:0004666 prostaglandin-endoperoxide synthase activity'],
        protein_diseases=[],
        method='Super-PRED',
        score=95.72,
        source_ref='PlantaeDB https://plantaedb.com/compounds/2-palmitoylglycerol (accessed 2026-12-03); published prediction probability in percent; not a new run | UniProt https://www.uniprot.org/uniprotkb/P35354/entry | RCSB https://www.rcsb.org/structure/5IKR | Human Protein Atlas https://www.proteinatlas.org/search/PTGS2 (accessed 2026-12-03)',
    ),
    slot(  # rank 9
        uniprot_id='P19838',
        protein_name='Nuclear factor NF-kappa-B p105 subunit',
        protein_acronym='NFKB1',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=['T cell', 'monocyte', 'neutrophil'],
        best_structure='PDB:1SVC',
        other_structures=[],
        go_terms=['GO:0000978 RNA polymerase II cis-regulatory region sequence-specific DNA binding'],
        protein_diseases=['common variable immunodeficiency 12'],
        method='Super-PRED',
        score=95.08,
        source_ref='PlantaeDB https://plantaedb.com/compounds/2-palmitoylglycerol (accessed 2026-12-03); published prediction probability in percent; not a new run; structure is p50 domain | UniProt https://www.uniprot.org/uniprotkb/P19838/entry | RCSB https://www.rcsb.org/structure/1SVC | Human Protein Atlas https://www.proteinatlas.org/search/NFKB1 (accessed 2026-12-03)',
    ),
    slot(  # rank 10
        uniprot_id='Q99500',
        protein_name='Sphingosine 1-phosphate receptor 3',
        protein_acronym='S1PR3',
        species='Homo sapiens',
        taxon_id=9606,
        cell_types=['smooth muscle cell'],
        best_structure='PDB:7C4S',
        other_structures=['PDB:9WP9'],
        go_terms=['GO:0038036 sphingosine-1-phosphate receptor activity'],
        protein_diseases=[],
        method='Super-PRED',
        score=94.94,
        source_ref='PlantaeDB https://plantaedb.com/compounds/2-palmitoylglycerol (accessed 2026-12-03); published prediction probability in percent; not a new run | UniProt https://www.uniprot.org/uniprotkb/Q99500/entry | RCSB https://www.rcsb.org/structure/7C4S | Human Protein Atlas https://www.proteinatlas.org/search/S1PR3 (accessed 2026-12-03)',
    ),
]


def main():
    import sqlite3
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[7] / "contributions"))
    from import_data import import_record, DB_DEFAULT
    conn = sqlite3.connect(DB_DEFAULT)
    conn.execute("PRAGMA foreign_keys=ON")
    try:
        conn.execute("SAVEPOINT chem")
        import_record(conn, dict(CHEMICAL, targets=TARGETS))
        conn.execute("RELEASE chem")
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


if __name__ == "__main__":
    main()
