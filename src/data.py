"""Load the three GEO RNA-seq studies into a common format.

Written by Claude (AI assistant) at the author's request (step 1).

Every study is returned as two tables:

- ``counts``: raw read counts, genes in rows, GEO sample IDs (GSM...) in columns.
- ``samples``: one row per sample with the columns in ``SAMPLE_COLUMNS``.

Gene IDs are kept as the studies provide them (gene symbols for GSE121212 and
GSE154200, Entrez IDs for GSE306437). Harmonising them is part of step 2.
"""

import gzip
import re
import urllib.request
from pathlib import Path

import pandas as pd

GEO = "https://ftp.ncbi.nlm.nih.gov/geo/series"

FILES = {
    "GSE121212": "GSE121212_readcount.txt.gz",
    "GSE154200": "GSE154200_countMat.txt.gz",
    "GSE306437": "GSE306437_raw_counts.csv.gz",
}

SAMPLE_COLUMNS = ["study", "sample", "disease", "skin", "patient", "visit", "batch", "count_column"]


def _study_url(study: str) -> str:
    return f"{GEO}/{study[:-3]}nnn/{study}"


def download(raw_dir: Path) -> None:
    """Download count matrices and series matrix files (about 27 MB) if missing."""
    raw_dir.mkdir(parents=True, exist_ok=True)
    for study, count_file in FILES.items():
        for sub, name in (("suppl", count_file), ("matrix", f"{study}_series_matrix.txt.gz")):
            target = raw_dir / name
            if not target.exists():
                urllib.request.urlretrieve(f"{_study_url(study)}/{sub}/{name}", target)


def read_series_matrix(path: Path) -> pd.DataFrame:
    """Read the sample description lines (``!Sample_...``) of a GEO series matrix file.

    Returns one row per sample, indexed by GSM ID. ``title``, ``source_name_ch1``
    and ``description`` become columns of the same name. Each characteristics
    entry of the form ``key: value`` becomes its own column named after the key.
    """
    fields = {}
    with gzip.open(path, "rt", errors="replace") as handle:
        for line in handle:
            if line.startswith("!series_matrix_table_begin"):
                break
            if not line.startswith("!Sample_"):
                continue
            name, *values = [v.strip('"') for v in line.rstrip("\r\n").split("\t")]
            name = name.removeprefix("!Sample_")
            if name == "characteristics_ch1":
                key = values[0].split(":", 1)[0].strip()
                fields[key] = [v.split(":", 1)[1].strip() if ":" in v else v for v in values]
            elif name in ("geo_accession", "title", "source_name_ch1", "description"):
                fields[name] = values
    return pd.DataFrame(fields).set_index("geo_accession")


def read_counts(path: Path) -> pd.DataFrame:
    """Read a count matrix. The first column holds gene IDs; tab or comma separated."""
    sep = "," if path.name.endswith(".csv.gz") else "\t"
    counts = pd.read_csv(path, sep=sep, index_col=0)
    counts.index = counts.index.astype(str)
    return counts


def _samples_gse121212(meta: pd.DataFrame) -> pd.DataFrame:
    disease = meta["patient's condition"].map({"PSO": "psoriasis", "AD": "atopic_dermatitis", "CTRL": "healthy"})
    skin = meta["skin type"].map(
        {"lesional": "lesional", "non-lesional": "non-lesional", "chronic_lesion": "chronic_lesional", "healthy": "healthy"}
    )
    return pd.DataFrame({
        "disease": disease,
        "skin": skin,
        # titles look like AD_004_lesional or CTRL_012_healthy
        "patient": meta["title"].str.extract(r"^([A-Z]+_\d+)")[0],
        "visit": pd.NA,
        "batch": pd.NA,
        "count_column": meta["title"],
    })


def _samples_gse154200(meta: pd.DataFrame) -> pd.DataFrame:
    disease = meta["diagnosis"].map(
        {"psoriasis": "psoriasis", "Atopic eczema": "atopic_dermatitis", "Nummular Eczema": "nummular_eczema"}
    )
    # lesional status is only in source_name_ch1, not in the characteristics
    skin = meta["source_name_ch1"].map({"lesional skin": "lesional", "non-lesional skin": "non-lesional"})
    return pd.DataFrame({
        "disease": disease,
        "skin": skin,
        "patient": meta["patient id"],
        "visit": pd.NA,
        "batch": meta["batch id"],
        "count_column": meta["title"],
    })


def _samples_gse306437(meta: pd.DataFrame) -> pd.DataFrame:
    disease = meta["disease"].map({"Psoriasis": "psoriasis", "Atopic dermatitis": "atopic_dermatitis"})
    skin = meta["lesional (ls)_or_nonlesional_(nl)"].map({"LS": "lesional", "NL": "non-lesional"})
    visit = meta["week 1_(v1)_or_week_12_(v12)"].map({"V1": "week1", "V12": "week12"})
    # count matrix columns are library names, given in the description field
    library = meta["description"].str.extract(r"Library name:\s*(\S+)")[0]
    return pd.DataFrame({
        "disease": disease,
        "skin": skin,
        # titles look like 101V1L1: patient 101, visit 1, lesional, replicate 1
        "patient": meta["title"].str.extract(r"^(\d+)V")[0],
        "visit": visit,
        "batch": meta["batch"],
        "count_column": library,
    })


_SAMPLE_BUILDERS = {
    "GSE121212": _samples_gse121212,
    "GSE154200": _samples_gse154200,
    "GSE306437": _samples_gse306437,
}


def load_study(study: str, raw_dir: Path) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Return ``(counts, samples)`` for one study.

    Only samples described in GEO are kept. Count columns are renamed to GSM IDs.
    Raises an error if a described sample has no count column or a label is unknown.
    """
    meta = read_series_matrix(raw_dir / f"{study}_series_matrix.txt.gz")
    samples = _SAMPLE_BUILDERS[study](meta)
    samples.insert(0, "study", study)
    samples.insert(1, "sample", samples.index)
    samples = samples[SAMPLE_COLUMNS].reset_index(drop=True)

    unknown = samples[["disease", "skin"]].isna().any(axis=1)
    if unknown.any():
        raise ValueError(f"{study}: {unknown.sum()} samples with unknown disease or skin label")

    counts = read_counts(raw_dir / FILES[study])
    missing = set(samples["count_column"]) - set(counts.columns)
    if missing:
        raise ValueError(f"{study}: {len(missing)} described samples missing from count matrix, e.g. {sorted(missing)[:3]}")
    counts = counts[samples["count_column"]]
    counts.columns = samples["sample"]
    return counts, samples


def load_all(raw_dir: Path) -> tuple[dict[str, pd.DataFrame], pd.DataFrame]:
    """Load all three studies. Returns a dict of count matrices and one combined sample table."""
    counts, tables = {}, []
    for study in FILES:
        counts[study], samples = load_study(study, raw_dir)
        tables.append(samples)
    return counts, pd.concat(tables, ignore_index=True)


def gene_id_type(counts: pd.DataFrame) -> str:
    """Rough check of the gene ID type: 'entrez' if all IDs are numbers, else 'symbol'."""
    return "entrez" if all(re.fullmatch(r"\d+", g) for g in counts.index[:1000]) else "symbol"
