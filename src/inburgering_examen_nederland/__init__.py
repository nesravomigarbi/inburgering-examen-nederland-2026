"""Dutch naturalisation statistics (CBS 1985-2025, IND 2021-2026), inburgeringsexamen and Staatsexamen NT2 pass rates, DUO Wi2013/Wi2021 progress data and naturalisation rules as CSV."""

from __future__ import annotations

import csv
import io
from functools import lru_cache
from importlib.resources import files
from pathlib import Path
from typing import Dict, List, Optional, Union

__version__ = "1.0.0"
__author__ = "Nesra Vomigarbi"
HOMEPAGE = "https://inburgering-examen.nl/"
TABLES = ["bronnen", "cbs_nationaliteitswijzigingen_vorige_nationaliteit_2022_2025", "cbs_verkrijging_nederlanderschap_jaar_regeling_1985_2025", "cbs_verkrijging_nederlanderschap_regeling_1985_2024", "cvte_staatsexamen_nt2_afnames_slagingspercentages_2021_2025", "duo_wi2013_examenniveau_cohort_doelgroep", "duo_wi2013_mediaan_inburgeringstijd_maanden", "duo_wi2013_voortgang_cohort_doelgroep", "duo_wi2021_instroom_gemeente_cohort_doelgroep", "duo_wi2021_instroom_uitstroom_leerroute_landelijk", "inburgeringsexamen_slagingspercentages_2026_kamerantwoord", "ind_naturalisatie_aanvragen_beslissingen_2021_2026", "regels_inburgering_naturalisatie"]
MAIN_TABLE = "cbs_verkrijging_nederlanderschap_jaar_regeling_1985_2025"

Row = Dict[str, str]


def _read_text(name: str) -> str:
    resource = files("inburgering_examen_nederland").joinpath("data", name + ".csv")
    if resource.is_file():
        return resource.read_text(encoding="utf-8")
    return (Path(__file__).resolve().parents[2] / "data" / (name + ".csv")).read_text(encoding="utf-8")


def raw_csv(name: str) -> str:
    """Return one bundled CSV file as text."""
    if name.endswith(".csv"):
        name = name[:-4]
    if name not in TABLES:
        raise KeyError(f"unknown table: {name} (see TABLES)")
    return _read_text(name)


@lru_cache(maxsize=None)
def _table(name: str) -> tuple:
    return tuple(csv.DictReader(io.StringIO(raw_csv(name))))


def table(name: str) -> List[Row]:
    """Return one bundled CSV file as a list of dicts (all values are strings)."""
    return [dict(r) for r in _table(name[:-4] if name.endswith(".csv") else name)]


def naturalisations(jaar: Optional[int] = None, regeling: Optional[str] = None) -> Union[List[Row], Optional[int]]:
    """Acquisitions of Dutch nationality per year and procedure (CBS, 1985-2025).
    With jaar and regeling: one number (or None). Otherwise: the matching rows."""
    rows = [r for r in table(MAIN_TABLE)
            if (jaar is None or r["jaar"] == str(jaar)) and (regeling is None or r["regeling"] == regeling)]
    if jaar is not None and regeling is not None:
        return int(rows[0]["aantal"]) if rows and rows[0]["aantal"] else None
    return rows


__all__ = ["HOMEPAGE", "TABLES", "raw_csv", "table", "naturalisations"]
