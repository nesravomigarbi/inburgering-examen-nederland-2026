#!/usr/bin/env python3
"""Write data/bronnen.csv, README.md, metadata.json and CITATION.cff for the NL dataset. Run: python3 scripts/make_docs.py"""
import csv, json, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
VERSION = '1.0.0'; CHECKED = '6 December 2026'; CHECKED_ISO = '2026-12-06'
SITE = 'https://inburgering-examen.nl/'; SITE_EN = 'https://inburgering-examen.nl/en/'
REPO = 'https://github.com/nesravomigarbi/inburgering-examen-nederland-2026'
TITLE = 'Dutch Civic Integration Exam and Naturalisation: Official Pass Rates 2021–2026, DUO Progress Data and CBS Naturalisation Statistics 1985–2025'
TITLE_NL = 'Inburgeringsexamen en naturalisatie: officiële slagingspercentages 2021–2026, DUO-voortgangscijfers en CBS-cijfers over het Nederlanderschap 1985–2025'
ALSO = os.path.join(ROOT, '_internal', 'also_available_on.md')
KEYWORDS = ['inburgeringsexamen', 'inburgering', 'naturalisatie', 'Nederlanderschap', 'Staatsexamen NT2', 'KNM', 'Netherlands', 'Nederland', 'naturalisation', 'citizenship', 'civic integration', 'CBS', 'DUO', 'IND', 'open data']

SOURCES = [
 ('CBS-37199NED', 'CBS StatLine 37199ned, Nationaliteitswijziging; geslacht, leeftijd, soort regeling, verblijfsduur (1985–2024, gewijzigd 1 oktober 2025)', 'https://opendata.cbs.nl/statline/#/CBS/nl/dataset/37199ned/table', 'CC BY 4.0 (bron: CBS)', CHECKED_ISO),
 ('CBS-85630NED', 'CBS StatLine 85630NED, Nationaliteitswijzigingen; geslacht, nationaliteit en regeling (2022–2025, gewijzigd 3 juli 2026)', 'https://opendata.cbs.nl/statline/#/CBS/nl/dataset/85630NED/table', 'CC BY 4.0 (bron: CBS)', CHECKED_ISO),
 ('IND-JAARCIJFERS-2025', 'IND, Jaarcijfers 2025 (naturalisatie: aanvragen, beslissingen, in behandeling, inwilligingen, tijdigheid, top 3 nationaliteiten)', 'https://ind.nl/nl/documenten/02-2026/ind-jaarcijfers-2025.pdf', 'overheidspublicatie; cijfers geciteerd met bron', CHECKED_ISO),
 ('IND-JAARCIJFERS-2024', 'IND, Jaarcijfers 2024 (jaren 2022–2024)', 'https://ind.nl/nl/documenten/04-2025/ind-jaarcijfers-2024.pdf', 'overheidspublicatie; cijfers geciteerd met bron', CHECKED_ISO),
 ('IND-JAARCIJFERS-2023', 'IND, Jaarcijfers 2023 (jaren 2021–2023)', 'https://ind.nl/nl/documenten/04-2025/ind-jaarcijfers-2023.pdf', 'overheidspublicatie; cijfers geciteerd met bron', CHECKED_ISO),
 ('IND-TERTAAL-2026-AUG', 'IND, Tertaalcijfers januari t/m augustus 2026', 'https://ind.nl/nl/documenten/10-2026/ind-tertaalcijfers-januari-augustus-2026.pdf', 'overheidspublicatie; cijfers geciteerd met bron', CHECKED_ISO),
 ('IND-OVERZICHT', 'IND, Jaarcijfers en tertaalcijfers (overzichtspagina)', 'https://ind.nl/nl/over-ons/cijfers-en-publicaties/jaarcijfers-en-tertaalcijfers', '', CHECKED_ISO),
 ('CVTE-JAARVERSLAG-2025', 'College voor Toetsen en Examens, Jaarverslag 2025, par. 2.5 Staatsexamen Nt2, tabellen 8–10 (gepubliceerd 13 april 2026)', 'https://www.cvte.nl/site/binaries/site-content/collections/documents/2026/04/13/jaarverslag-2025/jaarverslag-college-voor-toetsen-en-examens.pdf', 'overheidspublicatie; cijfers geciteerd met bron', CHECKED_ISO),
 ('TK-37035-XV-3', 'Tweede Kamer, Kamerstuk 37035-XV nr. 3, lijst van vragen en antwoorden over de suppletoire begroting SZW 2026 (vastgesteld 29 september 2026), vragen 57–58 (document 2026D46396)', 'https://www.tweedekamer.nl/downloads/document?id=2026D46396', 'parlementair document; cijfers geciteerd met bron', CHECKED_ISO),
 ('DUO-WI2013', 'DUO, Voortgangscijfers Inburgering Wi2013, Totaal Nederland, peildatum 1 januari 2026, tabellen 1–3', 'https://www.duo.nl/data/Totaal%20Nederland.pdf', 'overheidspublicatie; cijfers geciteerd met bron', CHECKED_ISO),
 ('DUO-WI2021', 'DUO Open Onderwijsdata, WI 2021 Instroom, Uitstroom en Leerroute (DUO_SCI_OPENDATA_WI2021.csv, bijgewerkt 9 november 2026, t/m oktober 2026)', 'https://onderwijsdata.duo.nl/datasets/wi-2021', 'open data van DUO: vrij van auteursrechten, gratis hergebruik (DUO, Cijfers over de Wi2021)', CHECKED_ISO),
 ('DUO-WI2021-INFO', 'DUO Zakelijk, Cijfers over de Wi2021', 'https://www.duo.nl/zakelijk/inburgering-ketenpartners/wet-inburgering-2021/cijfers-over-de-wi2021.jsp', '', CHECKED_ISO),
 ('RWN', 'Rijkswet op het Nederlanderschap (wetten.overheid.nl, BWBR0003738), art. 8', 'https://wetten.overheid.nl/BWBR0003738/', 'wettekst, geen auteursrecht (art. 11 Auteurswet)', CHECKED_ISO),
 ('IND-INBURGERING-NATURALISATIE', 'IND, Inburgering voor naturalisatie', 'https://ind.nl/nl/nederlanderschap/inburgering-voor-naturalisatie', '', CHECKED_ISO),
 ('IND-KOSTEN', 'IND, Leges: kosten van een aanvraag (tarieven 2026)', 'https://ind.nl/nl/kosten', '', CHECKED_ISO),
 ('DUO-KENNISEXAMENS', 'DUO, inburgeren.nl, Kennisexamens (KNM, MAP, ONA, PVT)', 'https://www.inburgeren.nl/examen-doen/inhoud-kennisexamens.jsp', '', CHECKED_ISO),
 ('DUO-BETALEN', 'DUO, inburgeren.nl, Hoeveel kost inburgeren?', 'https://www.inburgeren.nl/inburgeren-betalen/', '', '2026-11-28'),
]

FILES = [
 ('cbs_verkrijging_nederlanderschap_jaar_regeling_1985_2025.csv', 'CBS: acquisitions of Dutch nationality per year 1985–2025 by procedure (total, independent naturalisation, co-naturalisation, optie, other); 1985–2024 from 37199ned, 2025 from 85630NED; "Overig" derived'),
 ('cbs_verkrijging_nederlanderschap_regeling_1985_2024.csv', 'CBS 37199ned: every acquisition of Dutch nationality 1985–2024 by procedure (erkenning, van rechtswege, adoptie, optie, verlening: zelfstandige naturalisatie and medenaturalisatie), with age, civil status and length of residence breakdowns, by sex'),
 ('cbs_nationaliteitswijzigingen_vorige_nationaliteit_2022_2025.csv', 'CBS 85630NED: acquisitions 2022–2025 by previous nationality (220 categories), procedure and sex'),
 ('ind_naturalisatie_aanvragen_beslissingen_2021_2026.csv', 'IND: naturalisation applications, decisions, cases pending, grant rate and timeliness 2021–2025 and January–August 2025/2026, with top 3 nationalities'),
 ('cvte_staatsexamen_nt2_afnames_slagingspercentages_2021_2025.csv', 'CvTE: Staatsexamen NT2 sittings and pass rates per skill, programme I (B1) and II (B2), 2021–2025'),
 ('inburgeringsexamen_slagingspercentages_2026_kamerantwoord.csv', 'Government answer to the Tweede Kamer (29 Sept 2026): 2026 pass rates per skill at A2, B1 and B2, and the number of exams DUO planned for 2026'),
 ('duo_wi2013_voortgang_cohort_doelgroep.csv', 'DUO Wi2013 progress (1 Jan 2026): people obliged to integrate per cohort 2013–2022 and target group, and how many met the obligation, were exempted, dropped out or are still obliged'),
 ('duo_wi2013_examenniveau_cohort_doelgroep.csv', 'DUO Wi2013: level at which the obligation was met (A2, B1, B2, other diploma) per cohort and target group'),
 ('duo_wi2013_mediaan_inburgeringstijd_maanden.csv', 'DUO Wi2013: median months from notice to meeting the obligation, per cohort and target group'),
 ('duo_wi2021_instroom_uitstroom_leerroute_landelijk.csv', 'DUO open data Wi2021 (through October 2026): national inflow and outflow by cohort, target group, status, reason and learning route (aggregation levels 1–5)'),
 ('duo_wi2021_instroom_gemeente_cohort_doelgroep.csv', 'DUO open data Wi2021: people obliged to integrate per municipality, cohort and target group (level 6)'),
 ('regels_inburgering_naturalisatie.csv', 'Rules: naturalisation requirements (Rijkswet op het Nederlanderschap art. 8), the A2 naturalisation exam, IND fees 2026, DUO exam facts and fees, Staatsexamen NT2 structure, each with its source'),
 ('bronnen.csv', 'All sources with URL, terms of use and access date'),
]

def rows(name):
    with open(os.path.join(ROOT, 'data', name), encoding='utf-8') as f: return sum(1 for _ in f) - 1

with open(os.path.join(ROOT, 'data', 'bronnen.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['bron_id', 'titel', 'url', 'licentie_of_gebruik', 'geraadpleegd_op']); w.writerows(SOURCES)

def also_block():
    return open(ALSO, encoding='utf-8').read().strip() + '\n' if os.path.exists(ALSO) else ''

ft = '\n'.join(f'| `data/{f}` | {rows(f)} | {d} |' for f, d in FILES)
also = also_block()
README = f'''# {TITLE}

**[Inburgering Examen (inburgering-examen.nl)]({SITE})** publishes this open dataset. The site explains the Dutch civic integration exam (inburgeringsexamen) at A2 and B1, the KNM exam, the Staatsexamen NT2 and the route to Dutch citizenship, and has free practice exams ([English version]({SITE_EN})). The dataset collects the official numbers and rules behind those pages in one place: how many people became Dutch every year since 1985 and their former nationality, the IND naturalisation figures up to August 2026, the official pass rates of the language exams, and DUO's progress data on everyone obliged to integrate.

Interactive practice tool built on this dataset: [Inburgering Examen]({SITE})

**Version {VERSION} · Data checked on {CHECKED} · License: CC BY 4.0**
**Author:** Nesra Vomigarbi, Inburgering Examen ([inburgering-examen.nl]({SITE}))
**DOI:** [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25002277.svg)](https://doi.org/10.5281/zenodo.25002277) [10.5281/zenodo.25002277](https://doi.org/10.5281/zenodo.25002277) (all versions: [10.5281/zenodo.25002276](https://doi.org/10.5281/zenodo.25002276)) · Zenodo record: https://zenodo.org/records/25002277
*Dutch title: {TITLE_NL}*

Inburgering Examen is an independent exam-preparation site. It is not a government service and does not speak for DUO, the IND, CBS, the CvTE or any Dutch authority.

## Summary

To naturalise, an adult must in general have lived in the Kingdom of the Netherlands with a residence permit for at least five years and be integrated (Rijkswet op het Nederlanderschap, art. 8). In practice the IND asks for the civic integration exam at level A2, also called the naturalisatietoets, unless an exemption applies; the optie procedure needs no exam. The exam has language parts (reading, listening, writing, speaking), KNM (knowledge of Dutch society, 45 minutes on a computer), ONA or MAP, and the participation statement.

This dataset contains:

1. **CBS naturalisation statistics**: every acquisition of Dutch nationality from 1985 to 2024 by procedure, and 2022–2025 by former nationality and sex;
2. **IND naturalisation figures**: applications, decisions, pending cases, grant rate and timeliness 2021–2025 and January–August 2026;
3. **Exam pass rates**: the Staatsexamen NT2 (B1/B2) per skill 2021–2025 from the CvTE annual report, and the 2026 pass rates at A2, B1 and B2 that the government gave the Tweede Kamer on 29 September 2026;
4. **DUO progress data**: Wi2013 cohorts 2013–2022 (result, exam level, median duration) and the Wi2021 open data through October 2026 (status, reason, learning route, municipality);
5. **The rules**: naturalisation requirements, IND fees 2026 and DUO exam facts, each with its source.

Only official sources are used. Values are copied unchanged; reshaping and derived values are labelled. The site's guides: [Naturalisatie]({SITE}naturalisatie/) · [KNM-examen]({SITE}knm-examen/) · [Oefenexamen A2]({SITE}oefenexamen/a2/) · [Staatsexamen NT2]({SITE}staatsexamen-nt2/) · [Wet inburgering 2021]({SITE}wet-inburgering-2021/) · [Kosten naturalisatie]({SITE}naturalisatie/kosten/).

## Key figures (calculated from the files)

| | Value |
|---|---|
| Acquisitions of Dutch nationality 2025 (CBS) | 55,987 (2024: 58,999): 34,745 independent naturalisation, 14,136 co-naturalisation, 6,694 optie |
| Highest year since 1985 | 1996: 82,687 |
| Largest former nationalities 2025 (all procedures) | Syrian 9,672, Turkish 6,355, Indian 5,472, Eritrean 2,884 |
| IND naturalisation 2025 | 51,760 applications, 50,730 decisions, 98 % granted, 100 % on time, 17,600 pending at year end |
| IND naturalisation January–August 2026 | 31,530 applications, 33,590 decisions, 97 % granted, 15,420 pending |
| Pass rates 2026 so far, A2 (government answer) | speaking 74.5 %, reading 85.4 %, listening 83.3 %, writing 83.5 % |
| Pass rates 2026 so far, B1 | speaking 54 %, reading 42 %, listening 43 %, writing 59 % |
| Staatsexamen NT2 programme I (B1) | average 51 % in 2025 (61 % in 2021); listening 43 %; 73,374 sittings in 2025 vs 17,221 in 2023 |
| Exams planned by DUO for 2026 | 154,427 A2 exams, 78,525 KNM exams, 147,131 Staatsexamens NT2 (380,083 in total) |
| Wi2021 (DUO open data, through Oct 2026) | 158,389 people ever obliged; 118,679 still obliged, of whom 64,526 in the B1 route |
| Wi2013 cohorts 2013–2022 (1 Jan 2026) | 197,560 obliged; 131,668 met the obligation, 43,652 exempted (ontheven) |

## Files

| File | Rows | Content |
|---|---|---|
{ft}

All files are UTF-8 CSV with a header row, in long format (one value per row where possible). A chart-ready table (`_charts/netherlands_acquisitions_2010_2025_by_procedure.csv`) is included for visualisations.

## Column dictionary

- `jaar` year; `periode` year or part of a year as the source names it; `cohort` year in which DUO notified the obligation (Wi2013: `>=2022` = later cohorts under transition rules).
- CBS: `geslacht` Totaal mannen en vrouwen / Mannen / Vrouwen; `onderwerp_groep` and `onderwerp` the CBS topic path and title; `regeling` the CBS procedure; `vorige_nationaliteit` and `nationaliteit_code` as in StatLine; `cbs_groep` the CBS category group (Totaal, Europese Unie, Afrika, Azië …). Sum only rows of one continent group to avoid double counting. Empty `aantal` = not available in the source.
- IND: `inwilligingen_procent` share of decisions granted; `tijdigheid_beslissingen_procent` share decided within the legal term; each row's `bron_id` is the latest report that prints the year (the 2024 report slightly revised 2022: 45,060 applications instead of 45,090).
- CvTE: pass rate per sitting (afname), not per person; `gemiddeld_procent` the average CvTE prints.
- Kamerantwoord: `waarde` in percent for pass rates (2026 so far, no counts or extraction date given) or number of exams planned for 2026.
- DUO: `aantal` number of persons; empty with `opmerking` = suppressed for privacy (Wi2021: 1–4 persons, published as -1) or `x` (median not shown because fewer than half met the obligation).
- Rules table: `fact_id`, `onderwerp`, `beschrijving`, `waarde`, `eenheid`, `rechtsgrond_of_instantie`, `bron_url`, `opmerking`.

## Method

1. Downloaded CBS tables 37199ned and 85630NED through the CBS OData API on {CHECKED} and converted them to long format with `scripts/build.py`. Checks: the 2022–2024 totals of both tables are identical for every procedure.
2. Transcribed the naturalisation block of the IND annual and four-month reports. Every figure appears as printed.
3. Transcribed CvTE tables 8–10 and the table in answer 57 of Kamerstuk 37035-XV nr. 3 (2026D46396) as printed.
4. Parsed tables 1–3 of the DUO Wi2013 progress report (1 January 2026) from the PDF; group rows were checked against the sum of their categories.
5. Took the DUO Wi2021 open data file of 9 November 2026 and kept aggregation levels 1–6 (level 7, the full municipal cross-table, is in the DUO file).
6. Took rules and fees from the IND, DUO and wetten.overheid.nl pages listed in `data/bronnen.csv`.

## Known limitations

- DUO does not publish open data on pass rates per exam part for the inburgeringsexamen; the A2/B1/B2 rates here are the 2026 year-to-date figures from one government answer, without counts.
- CvTE pass rates count sittings, not people; resits count again.
- The CBS 1985–2024 table ends in 2024; 2025 is only in 85630NED (from 2022).
- DUO suppresses small cells, so sums of detailed rows can be lower than totals.
- The inburgeren.nl fee page returned an error on {CHECKED}; fees E03–E05 were last checked on 28 November 2026.
- Row labels are in Dutch, exactly as in the sources.

## Sources

''' + '\n'.join(f'- {t}: {u}' for _, t, u, _, _ in SOURCES) + f'''

Full list with terms of use: `data/bronnen.csv`.

## License and citation

The compilation, reshaping and derived values are released under **CC BY 4.0** (see `LICENSE`).

- CBS figures: Centraal Bureau voor de Statistiek, StatLine, CC BY 4.0. Bron: CBS.
- DUO open data is free of copyright and free to reuse (DUO).
- Laws are not protected by copyright (art. 11 Auteurswet). IND, CvTE and parliamentary figures are facts quoted with their source; the documents themselves are not reproduced.

> Vomigarbi, N. (2026). *{TITLE}* (Version {VERSION}) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25002277

Interactive practice tool built on this dataset: [Inburgering Examen]({SITE})

Interactieve oefentool op basis van deze data: [Inburgering Examen]({SITE})
{('\n' + also) if also else ''}'''
open(os.path.join(ROOT, 'README.md'), 'w', encoding='utf-8').write(README)

DESC = (f'Open dataset by Inburgering Examen ({SITE}): Dutch naturalisation statistics from CBS (1985–2025, by procedure and former nationality), '
        'IND naturalisation figures 2021–Aug 2026, official pass rates of the inburgeringsexamen (A2/B1/B2, 2026) and the Staatsexamen NT2 (2021–2025), '
        'DUO progress data for Wi2013 and Wi2021, and the naturalisation and exam rules. Official sources only, CC BY 4.0.')
meta = {
 'title': TITLE, 'title_nl': TITLE_NL, 'short_description': DESC, 'keywords': KEYWORDS,
 'author': 'Nesra Vomigarbi', 'publisher_brand': 'Inburgering Examen', 'website': SITE, 'website_en': SITE_EN,
 'related_pages': [SITE + 'naturalisatie/', SITE + 'knm-examen/', SITE + 'oefenexamen/a2/', SITE + 'staatsexamen-nt2/', SITE + 'wet-inburgering-2021/'],
 'license': 'CC-BY-4.0', 'language': ['nl', 'en'], 'version': VERSION, 'date_checked': CHECKED_ISO,
 'temporal_coverage': '1985-01-01/2026-10-31', 'spatial_coverage': 'Netherlands (NL), with municipalities for Wi2021', 'upload_type': 'dataset',
 'files': [f for f, _ in FILES], 'repository': REPO,
 'suggested_citation': f'Vomigarbi, N. (2026). {TITLE} (Version {VERSION}) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25002277',
}
json.dump(meta, open(os.path.join(ROOT, 'metadata.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
open(os.path.join(ROOT, 'CITATION.cff'), 'w', encoding='utf-8').write(f'''cff-version: 1.2.0
message: "If you use this dataset, please cite it as below."
title: "{TITLE}"
authors:
  - family-names: Vomigarbi
    given-names: Nesra
    affiliation: "Inburgering Examen (inburgering-examen.nl)"
type: dataset
version: {VERSION}
date-released: "{CHECKED_ISO}"
doi: 10.5281/zenodo.25002277
identifiers:
  - type: doi
    value: 10.5281/zenodo.25002277
    description: "Zenodo"
  - type: doi
    value: 10.17632/4fzbmpw2c8.1
    description: "Mendeley Data"
license: CC-BY-4.0
url: "{SITE}"
repository-code: "{REPO}"
keywords:
''' + ''.join(f'  - {k}\n' for k in KEYWORDS))
print('ok')
