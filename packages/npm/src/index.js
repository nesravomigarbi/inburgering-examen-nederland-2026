import { readFileSync } from "node:fs";

export const HOMEPAGE = "https://inburgering-examen.nl/";
export const TABLES = ["bronnen", "cbs_nationaliteitswijzigingen_vorige_nationaliteit_2022_2025", "cbs_verkrijging_nederlanderschap_jaar_regeling_1985_2025", "cbs_verkrijging_nederlanderschap_regeling_1985_2024", "cvte_staatsexamen_nt2_afnames_slagingspercentages_2021_2025", "duo_wi2013_examenniveau_cohort_doelgroep", "duo_wi2013_mediaan_inburgeringstijd_maanden", "duo_wi2013_voortgang_cohort_doelgroep", "duo_wi2021_instroom_gemeente_cohort_doelgroep", "duo_wi2021_instroom_uitstroom_leerroute_landelijk", "inburgeringsexamen_slagingspercentages_2026_kamerantwoord", "ind_naturalisatie_aanvragen_beslissingen_2021_2026", "regels_inburgering_naturalisatie"];
const MAIN = "cbs_verkrijging_nederlanderschap_jaar_regeling_1985_2025";
const cache = new Map();

function parseCsv(text) {
  const rows = []; let row = []; let field = ""; let q = false;
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (q) {
      if (c === '"') { if (text[i + 1] === '"') { field += '"'; i++; } else q = false; }
      else field += c;
    } else if (c === '"') q = true;
    else if (c === ",") { row.push(field); field = ""; }
    else if (c === "\n") { row.push(field); rows.push(row); row = []; field = ""; }
    else if (c !== "\r") field += c;
  }
  if (field !== "" || row.length) { row.push(field); rows.push(row); }
  const [head, ...body] = rows;
  return body.map(r => Object.fromEntries(head.map((h, k) => [h, r[k] ?? ""])));
}

export function rawCsv(name) {
  if (name.endsWith(".csv")) name = name.slice(0, -4);
  if (!TABLES.includes(name)) throw new Error(`unknown table: ${name} (see TABLES)`);
  return readFileSync(new URL(`../data/${name}.csv`, import.meta.url), "utf8");
}

export function table(name) {
  if (name.endsWith(".csv")) name = name.slice(0, -4);
  if (!cache.has(name)) cache.set(name, parseCsv(rawCsv(name)));
  return cache.get(name).map(r => ({ ...r }));
}

export function naturalisations({ jaar, regeling } = {}) {
  const rows = table(MAIN).filter(r => (jaar === undefined || r.jaar === String(jaar)) && (regeling === undefined || r.regeling === regeling));
  if (jaar !== undefined && regeling !== undefined) return rows.length && rows[0].aantal ? Number(rows[0].aantal) : null;
  return rows;
}
