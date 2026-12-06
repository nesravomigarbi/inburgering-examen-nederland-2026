//! Dutch naturalisation statistics (CBS 1985-2025, IND 2021-2026), inburgeringsexamen and Staatsexamen NT2 pass rates, DUO Wi2013/Wi2021 progress data and naturalisation rules as CSV.
//!
//! Homepage: <https://inburgering-examen.nl/>
use std::collections::HashMap;

pub const HOMEPAGE: &str = "https://inburgering-examen.nl/";
pub const VERSION: &str = "1.0.0";

const DATA: &[(&str, &str)] = &[
    ("bronnen", include_str!("../data/bronnen.csv")),
    ("cbs_nationaliteitswijzigingen_vorige_nationaliteit_2022_2025", include_str!("../data/cbs_nationaliteitswijzigingen_vorige_nationaliteit_2022_2025.csv")),
    ("cbs_verkrijging_nederlanderschap_jaar_regeling_1985_2025", include_str!("../data/cbs_verkrijging_nederlanderschap_jaar_regeling_1985_2025.csv")),
    ("cbs_verkrijging_nederlanderschap_regeling_1985_2024", include_str!("../data/cbs_verkrijging_nederlanderschap_regeling_1985_2024.csv")),
    ("cvte_staatsexamen_nt2_afnames_slagingspercentages_2021_2025", include_str!("../data/cvte_staatsexamen_nt2_afnames_slagingspercentages_2021_2025.csv")),
    ("duo_wi2013_examenniveau_cohort_doelgroep", include_str!("../data/duo_wi2013_examenniveau_cohort_doelgroep.csv")),
    ("duo_wi2013_mediaan_inburgeringstijd_maanden", include_str!("../data/duo_wi2013_mediaan_inburgeringstijd_maanden.csv")),
    ("duo_wi2013_voortgang_cohort_doelgroep", include_str!("../data/duo_wi2013_voortgang_cohort_doelgroep.csv")),
    ("duo_wi2021_instroom_gemeente_cohort_doelgroep", include_str!("../data/duo_wi2021_instroom_gemeente_cohort_doelgroep.csv")),
    ("duo_wi2021_instroom_uitstroom_leerroute_landelijk", include_str!("../data/duo_wi2021_instroom_uitstroom_leerroute_landelijk.csv")),
    ("inburgeringsexamen_slagingspercentages_2026_kamerantwoord", include_str!("../data/inburgeringsexamen_slagingspercentages_2026_kamerantwoord.csv")),
    ("ind_naturalisatie_aanvragen_beslissingen_2021_2026", include_str!("../data/ind_naturalisatie_aanvragen_beslissingen_2021_2026.csv")),
    ("regels_inburgering_naturalisatie", include_str!("../data/regels_inburgering_naturalisatie.csv")),
];

/// Names of all bundled tables.
pub const TABLES: &[&str] = &["bronnen", "cbs_nationaliteitswijzigingen_vorige_nationaliteit_2022_2025", "cbs_verkrijging_nederlanderschap_jaar_regeling_1985_2025", "cbs_verkrijging_nederlanderschap_regeling_1985_2024", "cvte_staatsexamen_nt2_afnames_slagingspercentages_2021_2025", "duo_wi2013_examenniveau_cohort_doelgroep", "duo_wi2013_mediaan_inburgeringstijd_maanden", "duo_wi2013_voortgang_cohort_doelgroep", "duo_wi2021_instroom_gemeente_cohort_doelgroep", "duo_wi2021_instroom_uitstroom_leerroute_landelijk", "inburgeringsexamen_slagingspercentages_2026_kamerantwoord", "ind_naturalisatie_aanvragen_beslissingen_2021_2026", "regels_inburgering_naturalisatie"];

/// One bundled CSV file as text.
pub fn raw_csv(name: &str) -> Option<&'static str> {
    let name = name.strip_suffix(".csv").unwrap_or(name);
    DATA.iter().find(|(n, _)| *n == name).map(|(_, c)| *c)
}

fn parse(text: &str) -> Vec<Vec<String>> {
    let mut rows = Vec::new();
    let mut row = Vec::new();
    let mut field = String::new();
    let mut q = false;
    let mut it = text.chars().peekable();
    while let Some(c) = it.next() {
        if q {
            if c == '"' {
                if it.peek() == Some(&'"') { field.push('"'); it.next(); } else { q = false; }
            } else { field.push(c); }
        } else if c == '"' { q = true; }
        else if c == ',' { row.push(std::mem::take(&mut field)); }
        else if c == '\n' { row.push(std::mem::take(&mut field)); rows.push(std::mem::take(&mut row)); }
        else if c != '\r' { field.push(c); }
    }
    if !field.is_empty() || !row.is_empty() { row.push(field); rows.push(row); }
    rows
}

/// One bundled CSV file as rows of column name -> value.
pub fn table(name: &str) -> Option<Vec<HashMap<String, String>>> {
    let rows = parse(raw_csv(name)?);
    let (head, body) = rows.split_first()?;
    Some(body.iter().map(|r| head.iter().cloned().zip(r.iter().cloned()).collect()).collect())
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn counts() {
        for t in TABLES { assert!(!table(t).unwrap().is_empty()); }
        let rows = table("cbs_verkrijging_nederlanderschap_jaar_regeling_1985_2025").unwrap();
        assert!(rows.iter().any(|r| r["jaar"] == "2025" && r["regeling"] == "Totaal" && r["aantal"] == "55987"));
    }
}
