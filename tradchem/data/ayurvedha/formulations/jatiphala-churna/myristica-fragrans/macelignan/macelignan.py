"""Macelignan target dataset.

Generated from the supplied Macelignan.csv SwissTargetPrediction output and
UniProt ID-mapping TSV export. Predictions are not experimental validation.
"""
from pathlib import Path
import json

DATA_FILE = Path(__file__).with_name("macelignan.json")
with DATA_FILE.open(encoding="utf-8") as handle:
    DATA = json.load(handle)

CHEMICAL = DATA["chemical"]
PLANT_METADATA = DATA["plant_metadata"]
TARGETS = DATA["target_prediction"]["targets"]

def validate():
    """Check required fields and basic consistency of the dataset."""
    required = (
        "rank", "uniprot_id", "gene_name", "protein_name", "organism",
        "organism_taxon_id", "method", "score", "source_ref",
        "gene_ontology_terms", "best_structure", "other_structures",
    )
    assert len(TARGETS) == 10, f"Expected 10 targets, found {len(TARGETS)}"
    assert [t["rank"] for t in TARGETS] == list(range(1, 11))
    assert len({t["uniprot_id"] for t in TARGETS}) == 10
    for target in TARGETS:
        missing = [key for key in required if key not in target]
        assert not missing, f'{target.get("uniprot_id")}: missing {missing}'
        assert target["organism_taxon_id"] == "9606"
        assert 0 <= float(target["score"]) <= 1
    return True

if __name__ == "__main__":
    print(f"Chemical: {CHEMICAL['name']} (PubChem CID {CHEMICAL['pubchem_cid']})")
    print(f"Targets: {len(TARGETS)}")
    print(f"Validation: {'passed' if validate() else 'failed'}")
