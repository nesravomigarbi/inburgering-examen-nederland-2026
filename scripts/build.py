#!/usr/bin/env python3
"""Build the NL dataset CSVs from the official raw files in _raw/. Run: python3 scripts/build.py"""
import csv, json, os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
RAW = os.path.join(ROOT, '_raw'); DATA = os.path.join(ROOT, 'data')
os.makedirs(DATA, exist_ok=True)

def W(name, header, rows):
    with open(os.path.join(DATA, name), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)
    print(f'{name}: {len(rows)} rows')

def J(name): return json.load(open(os.path.join(RAW, name), encoding='utf-8'))['value']
def num(v):
    if v is None: return ''
    return int(v) if float(v).is_integer() else v

# 1. CBS 37199ned: acquisition of Dutch nationality by type of procedure, 1985-2024
props = J('cbs_37199ned_DataProperties.json'); byid = {p['ID']: p for p in props}
def path(p):
    out = []; q = p
    while q.get('ParentID') is not None:
        q = byid[q['ParentID']]; out.append(q['Title'])
    return ' > '.join(reversed(out))
topics = [p for p in props if p['Type'] == 'Topic']
gesl = {g['Key']: g['Title'] for g in J('cbs_37199ned_Geslacht.json')}
per = {g['Key']: g['Title'] for g in J('cbs_37199ned_Perioden.json')}
rows = []
for r in J('cbs_37199ned_TypedDataSet.json'):
    for t in topics:
        rows.append([per[r['Perioden']], gesl[r['Geslacht']].strip(), t['Key'], path(t), t['Title'], num(r[t['Key']])])
W('cbs_verkrijging_nederlanderschap_regeling_1985_2024.csv',
  ['jaar', 'geslacht', 'onderwerp_code', 'onderwerp_groep', 'onderwerp', 'aantal'], rows)

# 2. CBS 85630NED: nationality changes by previous nationality, procedure and sex, 2022-2025
reg = {g['Key']: g['Title'] for g in J('cbs_85630NED_Regeling.json')}
cg = {g['ID']: g['Title'] for g in J('cbs_85630NED_CategoryGroups.json')}
nat = {g['Key']: (g['Title'], cg.get(g['CategoryGroupID'], '')) for g in J('cbs_85630NED_VorigeNationaliteit.json')}
gesl2 = {g['Key']: g['Title'] for g in J('cbs_85630NED_Geslacht.json')}
per2 = {g['Key']: g['Title'] for g in J('cbs_85630NED_Perioden.json')}
rows = []
for r in J('cbs_85630NED_TypedDataSet.json'):
    n, grp = nat[r['VorigeNationaliteit']]
    rows.append([per2[r['Perioden']], gesl2[r['Geslacht']].strip(), reg[r['Regeling']], r['VorigeNationaliteit'], n, grp, num(r['Nationaliteitswijzigingen_1'])])
rows.sort(key=lambda x: (x[0], x[1] != 'Totaal mannen en vrouwen', x[1], x[2], x[5], x[4]))
W('cbs_nationaliteitswijzigingen_vorige_nationaliteit_2022_2025.csv',
  ['jaar', 'geslacht', 'regeling', 'nationaliteit_code', 'vorige_nationaliteit', 'cbs_groep', 'aantal'], rows)

# 3. IND naturalisation applications and decisions (jaarcijfers / tertaalcijfers)
IND25 = 'IND-JAARCIJFERS-2025'; IND24 = 'IND-JAARCIJFERS-2024'; IND23 = 'IND-JAARCIJFERS-2023'; T26 = 'IND-TERTAAL-2026-AUG'
ind = [  # periode, aanvragen, beslissingen, in_behandeling_einde, inwilligingen_pct, tijdig_pct, top3, bron
 ('2021', 59680, 55930, 33580, 98, 98, '', IND23),
 ('2022', 45060, 51490, 27120, 97, 98, '', IND24),
 ('2023', 43930, 53590, 17460, 97, 98, 'Syrische; Eritrese; Indiase', IND23),
 ('2024', 54780, 55640, 16590, 98, 99, 'Syrische; Indiase; Turkse', IND24),
 ('2025', 51760, 50730, 17600, 98, 100, 'Syrische; Indiase; Turkse', IND25),
 ('2025 januari-augustus', 34490, 30270, 20780, 98, 100, '', T26),
 ('2026 januari-augustus', 31530, 33590, 15420, 97, 100, 'Syrische; Indiase; Turkse', T26),
]
W('ind_naturalisatie_aanvragen_beslissingen_2021_2026.csv',
  ['periode', 'aanvragen', 'beslissingen', 'in_behandeling_einde_periode', 'inwilligingen_procent', 'tijdigheid_beslissingen_procent', 'top3_nationaliteiten_aanvragen', 'bron_id'],
  [list(r) for r in ind])

# 4. CvTE Staatsexamen NT2: sittings and pass rates per skill, 2021-2025
afn = {2021: (12484, 14826), 2022: (13997, 15410), 2023: (17221, 17555), 2024: (39380, 20806), 2025: (73374, 22268)}
p1 = {2021: (56, 66, 65, 58, 61), 2022: (57, 65, 66, 53, 60), 2023: (54, 62, 66, 55, 59), 2024: (57, 52, 70, 53, 58), 2025: (53, 43, 62, 44, 51)}
p2 = {2021: (73, 67, 69, 59, 67), 2022: (72, 60, 64, 59, 64), 2023: (57, 62, 65, 56, 60), 2024: (57, 56, 66, 54, 58), 2025: (59, 60, 68, 53, 60)}
rows = []
for y in range(2021, 2026):
    for prog, niv, tab, a in (('Programma I', 'B1', p1, afn[y][0]), ('Programma II', 'B2', p2, afn[y][1])):
        s = tab[y]
        rows.append([y, prog, niv, a, s[0], s[1], s[2], s[3], s[4], 'CVTE-JAARVERSLAG-2025'])
W('cvte_staatsexamen_nt2_afnames_slagingspercentages_2021_2025.csv',
  ['jaar', 'programma', 'vergelijkbaar_niveau', 'afnames', 'spreken_procent', 'luisteren_procent', 'schrijven_procent', 'lezen_procent', 'gemiddeld_procent', 'bron_id'], rows)

# 5. Government answer (Kamerstuk 37035-XV nr. 3, 29 Sept 2026): pass rates 2026 so far and planned exams 2026
rows = []
for skill, vals in (('Spreekvaardigheid', ('74,5', '54', '55')), ('Leesvaardigheid', ('85,4', '42', '56')),
                    ('Luistervaardigheid', ('83,3', '43', '59')), ('Schrijfvaardigheid', ('83,5', '59', '71'))):
    for niv, v in zip(('A2', 'B1', 'B2'), vals):
        rows.append(['2026 tot nu toe (stand antwoord 29-09-2026)', niv, skill, 'slagingspercentage', v.replace(',', '.'), 'procent', 'TK-37035-XV-3'])
for k, v in (('A2-examens', 154427), ('Kennis van de Nederlandse maatschappij (KNM)-examens', 78525), ('Staatsexamens Nt2 (B1 / B2)', 147131), ('Totaal', 380083)):
    rows.append(['2026 (raming offerte DUO)', '', k, 'verwacht_aantal_examens', v, 'examens', 'TK-37035-XV-3'])
W('inburgeringsexamen_slagingspercentages_2026_kamerantwoord.csv',
  ['periode', 'niveau', 'examenonderdeel', 'indicator', 'waarde', 'eenheid', 'bron_id'], rows)

# 6-8. DUO Voortgangscijfers Wi2013 (peildatum 1 jan 2026), tables 1-3
txt = open(os.path.join(RAW, 'duo_wi2013.txt'), encoding='utf-8').read()
COH = ['2013', '2014', '2015', '2016', '2017', '2018', '2019', '2020', '2021', '>=2022']
TOK = r'(?:\d{1,3}(?:\.\d{3})*|\*|x|-)'
def parse_block(start, end):
    blk = txt[txt.index(start):txt.index(end, txt.index(start))]
    out = []; prev = ''
    for line in blk.splitlines():
        m = re.match(rf'^\s*(.*?)\s+((?:{TOK}\s+){{9}}{TOK})\s*$', line)
        if m and not re.search(r'20\d\d\s+20\d\d', line):
            label = m.group(1).strip(); vals = m.group(2).split()
            if not label or re.match(r'^\d\)', label): label = (prev + ' ' + label).strip()
            out.append((label, vals)); prev = ''
        elif line.strip():
            prev = line.strip() if not prev or line.strip().startswith(('A2', 'B1', 'B2', 'Vrijstelling', 'Asiel', 'Gezins', 'Overig')) else prev + ' ' + line.strip()
    return out
def clean(v):
    return '' if v in ('*', 'x', '-') else int(v.replace('.', ''))
def flag(v):
    return {'*': 'te klein (privacy)', 'x': 'minder dan de helft voldaan', '-': 'geen gegevens'}.get(v, '')
rows = []; grp = ''
for label, vals in parse_block('Tabel 1: Hoeveel personen', 'Tabel 2:'):
    lab = re.sub(r'\s*\[\d\]', '', label)
    if lab in ('Asielstatushouder', 'Gezinsmigrant', 'Overig'): grp = lab; cat = 'Totaal instroom'
    else: cat = lab
    for c, v in zip(COH, vals): rows.append([c, grp, cat, clean(v), flag(v)])
W('duo_wi2013_voortgang_cohort_doelgroep.csv', ['cohort', 'doelgroep', 'resultaat', 'aantal', 'opmerking'], rows)
rows = []
blk2 = txt[txt.index('Tabel 2: Op welk niveau'):txt.index('Tabel 3:')]
parts = re.split(r'\n\s*(Asielstatushouder|Gezinsmigrant|Overig)\s*\n', blk2)
for i in range(1, len(parts), 2):
    grp = parts[i]; sub = parts[i + 1]; lines = [l for l in sub.splitlines() if l.strip()]
    lab = ''
    for l in lines:
        m = re.match(rf'^\s*(.*?)\s*((?:{TOK}\s+){{9}}{TOK})\s*$', l)
        if m and not re.search(r'20\d\d\s+20\d\d', l) and 'Peildatum' not in l:
            full = (lab + ' ' + m.group(1)).strip()
            full = re.sub(r'\s*\[\d\]', '', full).strip()
            for c, v in zip(COH, m.group(2).split()): rows.append([c, grp, full, clean(v), flag(v)])
            lab = ''
        elif not l.strip().startswith(('Peildatum', 'Examenniveau', '2013', '*', '[', 'de taalniveau', 'Dienst')):
            lab = (lab + ' ' + l.strip()).strip()
W('duo_wi2013_examenniveau_cohort_doelgroep.csv', ['cohort', 'doelgroep', 'examenniveau', 'aantal', 'opmerking'], rows)
rows = []
for label, vals in parse_block('Tabel 3: Hoe lang', 'Tabel 4a+b'):
    for c, v in zip(COH, vals): rows.append([c, label, clean(v), flag(v)])
W('duo_wi2013_mediaan_inburgeringstijd_maanden.csv', ['cohort', 'doelgroep', 'mediaan_maanden', 'opmerking'], rows)

# 9-10. DUO open data WI 2021 (Instroom, Uitstroom en Leerroute), national levels 1-5 and municipality level 6
nat_rows, gem_rows = [], []
with open(os.path.join(RAW, 'duo_sci_opendata_wi2021.csv'), encoding='utf-8-sig') as f:
    for r in csv.DictReader(f):
        n = int(r['NUMMER']); a = int(r['AANTAL'])
        aantal = '' if a == -1 else a; note = '1-4 (privacy, DUO -1)' if a == -1 else ''
        if n <= 5:
            nat_rows.append([n, r['TOTAAL_VAN'], r['COHORT'], r['DOELGROEP'], r['STATUS'], r['REDEN_UITSTROOM'], r['LEERROUTE'], aantal, note])
        elif n == 6:
            gem_rows.append([r['COHORT'], r['DOELGROEP'], r['GEMEENTE_CODE'], r['GEMEENTE_NAAM'], aantal, note])
W('duo_wi2021_instroom_uitstroom_leerroute_landelijk.csv',
  ['niveau', 'totaal_van', 'cohort', 'doelgroep', 'status', 'reden_uitstroom', 'leerroute', 'aantal', 'opmerking'], nat_rows)
W('duo_wi2021_instroom_gemeente_cohort_doelgroep.csv',
  ['cohort', 'doelgroep', 'gemeente_code', 'gemeente_naam', 'aantal', 'opmerking'], gem_rows)
print('done')

# 11. Rules (official sources only)
RWN = 'https://wetten.overheid.nl/BWBR0003738/'
IND_INB = 'https://ind.nl/nl/nederlanderschap/inburgering-voor-naturalisatie'
IND_KOST = 'https://ind.nl/nl/kosten'
KNM = 'https://www.inburgeren.nl/examen-doen/inhoud-kennisexamens.jsp'
BET = 'https://www.inburgeren.nl/inburgeren-betalen/'
CVTE = 'https://www.cvte.nl/site/binaries/site-content/collections/documents/2026/04/13/jaarverslag-2025/jaarverslag-college-voor-toetsen-en-examens.pdf'
TK = 'https://www.tweedekamer.nl/downloads/document?id=2026D46396'
WI13 = 'https://www.duo.nl/data/Totaal%20Nederland.pdf'
rules = [
 ('N01', 'Naturalisatie', 'Minimale termijn toelating en hoofdverblijf direct voor het verzoek', '5', 'jaar', 'Rijkswet op het Nederlanderschap, art. 8 lid 1 onder c', RWN, 'in het Europese deel van Nederland of de Caribische delen van het Koninkrijk; uitzonderingen in art. 8 lid 2-4'),
 ('N02', 'Naturalisatie', 'Minimumleeftijd verzoeker', '18', 'jaar (meerderjarig)', 'Rijkswet op het Nederlanderschap, art. 8 lid 1 onder a', RWN, ''),
 ('N03', 'Naturalisatie', 'Inburgeringseis: kennis van taal, staatsinrichting en maatschappij, bij AMvB te bepalen', 'ja', '', 'Rijkswet op het Nederlanderschap, art. 8 lid 1 onder d', RWN, 'uitgewerkt in het Besluit naturalisatietoets'),
 ('N04', 'Naturalisatie', 'Taalniveau van het inburgeringsexamen voor naturalisatie (naturalisatietoets)', 'A2', 'ERK-niveau', 'IND, Inburgering voor naturalisatie', IND_INB, 'na slagen: digitaal inburgeringsdiploma; geen inburgeringsexamen bij optie'),
 ('N05', 'Naturalisatie', 'Onderdelen inburgeringsexamen: lezen, luisteren, schrijven, spreken, KNM, ONA (Wi2013) of MAP (Wi2021), participatieverklaringstraject', '7', 'onderdelen', 'IND, Inburgering voor naturalisatie', IND_INB, 'telling van de opsomming op de IND-pagina'),
 ('K01', 'Kosten IND 2026', 'Naturalisatieverzoek 1 persoon', '1139', 'euro', 'IND, Leges: kosten van een aanvraag', IND_KOST, ''),
 ('K02', 'Kosten IND 2026', 'Naturalisatieverzoek samen met partner', '1454', 'euro', 'IND, Leges', IND_KOST, ''),
 ('K03', 'Kosten IND 2026', 'Mee-naturaliseren kind jonger dan 18', '168', 'euro', 'IND, Leges', IND_KOST, ''),
 ('K04', 'Kosten IND 2026', 'Verzoek door staatloze, vergunninghouder asiel of EU-langdurig ingezetene met aantekening internationale bescherming', '847', 'euro', 'IND, Leges', IND_KOST, ''),
 ('K05', 'Kosten IND 2026', 'Optieverzoek 1 persoon', '241', 'euro', 'IND, Leges', IND_KOST, ''),
 ('K06', 'Kosten IND 2026', 'Optieverzoek samen met partner', '412', 'euro', 'IND, Leges', IND_KOST, ''),
 ('E01', 'Examen DUO', 'Examen Kennis van de Nederlandse Maatschappij (KNM): duur', '45', 'minuten', 'DUO, inburgeren.nl, Kennisexamens', KNM, 'op de computer, vragen per thema'),
 ('E02', 'Examen DUO', 'Examen ONA (Wi2013): kosten', '40', 'euro', 'DUO, inburgeren.nl, Kennisexamens', KNM, 'portfolio met 8 resultaatkaarten plus eindgesprek (ca. 30 minuten) of 64 uur ONA-cursus'),
 ('E03', 'Examen DUO', 'Examenkosten per taalexamen en KNM', '50', 'euro per examen', 'DUO, inburgeren.nl, Hoeveel kost inburgeren?', BET, 'gecontroleerd 28-11-2026; pagina gaf HTTP 500 op 06-12-2026'),
 ('E04', 'Examen DUO', 'Totale examenkosten Wet inburgering 2013 (4 taalexamens + KNM + ONA)', '290', 'euro', 'DUO, inburgeren.nl, Hoeveel kost inburgeren?', BET, 'gecontroleerd 28-11-2026'),
 ('E05', 'Examen DUO', 'Totale examenkosten Wet inburgering 2021 (zonder ONA; MAP gratis)', '250', 'euro', 'DUO, inburgeren.nl, Hoeveel kost inburgeren?', BET, 'gecontroleerd 28-11-2026'),
 ('E06', 'Examen DUO', 'Participatieverklaring tekenen: termijn Wi2021', '3', 'jaar', 'DUO, inburgeren.nl, Kennisexamens', KNM, 'Wi2013: 1 jaar na inschrijving bij de gemeente; boete bij verwijtbaar te laat 340 euro'),
 ('E07', 'Examen DUO', 'Inburgeringstermijn Wi2013', '3', 'jaar', 'DUO, Voortgangscijfers Wi2013', WI13, 'na verwijtbare overschrijding: boete en nieuwe termijn van 2 jaar'),
 ('S01', 'Staatsexamen NT2', 'Onderdelen per programma: Lezen, Luisteren, Schrijven, Spreken', '4', 'onderdelen', 'CvTE, Jaarverslag 2025, par. 2.5', CVTE, 'programma I vergelijkbaar met B1, programma II met B2; diploma na slagen voor alle 4'),
 ('S02', 'Inburgeringsexamen', 'Examenonderdelen volgens het kabinet: spreek-, luister-, schrijf-, leesvaardigheid en KNM', '5', 'onderdelen', 'Kamerstuk 37035-XV nr. 3, antwoord 57', TK, 'taalonderdelen op A2, B1 of B2'),
]
W('regels_inburgering_naturalisatie.csv', ['fact_id', 'onderwerp', 'beschrijving', 'waarde', 'eenheid', 'rechtsgrond_of_instantie', 'bron_url', 'opmerking'], [list(r) for r in rules])

# 12. Chart CSV: acquisitions of Dutch nationality 2010-2025 by procedure (CBS)
c = list(csv.DictReader(open(os.path.join(DATA, 'cbs_verkrijging_nederlanderschap_regeling_1985_2024.csv'), encoding='utf-8')))
def g(y, code): 
    for x in c:
        if x['jaar'] == str(y) and x['geslacht'].startswith('Totaal') and x['onderwerp_code'] == code: return int(x['aantal'] or 0)
n = list(csv.DictReader(open(os.path.join(DATA, 'cbs_nationaliteitswijzigingen_vorige_nationaliteit_2022_2025.csv'), encoding='utf-8')))
def h(y, reg):
    for x in n:
        if x['jaar'] == str(y) and x['geslacht'].startswith('Totaal') and x['nationaliteit_code'] == 'T001059' and x['regeling'] == reg: return int(x['aantal'])
os.makedirs(os.path.join(ROOT, '_charts'), exist_ok=True)
with open(os.path.join(ROOT, '_charts', 'netherlands_acquisitions_2010_2025_by_procedure.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['jaar', 'zelfstandige_naturalisatie', 'medenaturalisatie', 'optie', 'overig', 'totaal', 'cbs_tabel'])
    for y in range(2010, 2026):
        if y <= 2024:
            tot = g(y, 'TotaalVerkrijgingNederlanderschap_1'); z = g(y, 'TotaalZelfstandigeNaturalisatie_48'); m = g(y, 'TotaalMedenaturalisatie_72'); o = g(y, 'TotaalNederlanderschapDoorOptie_11'); t = '37199ned'
        else:
            tot = h(y, 'Totaal verkrijging Nederlanderschap'); z = h(y, 'Nederlanderschap verlening: zelfst. nat.'); m = h(y, 'Nederlanderschap verlening: medenat.'); o = h(y, 'Nederlanderschap door optie'); t = '85630NED'
        w.writerow([y, z, m, o, tot - z - m - o, tot, t])
print('chart ok')

# 13. Compact main series: acquisitions per year and procedure, 1985-2025 (CBS; overig derived)
with open(os.path.join(DATA, 'cbs_verkrijging_nederlanderschap_jaar_regeling_1985_2025.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['jaar', 'regeling', 'aantal', 'cbs_tabel', 'opmerking']); k = 0
    for y in range(1985, 2026):
        if y <= 2024:
            tot = g(y, 'TotaalVerkrijgingNederlanderschap_1'); z = g(y, 'TotaalZelfstandigeNaturalisatie_48'); m = g(y, 'TotaalMedenaturalisatie_72'); o = g(y, 'TotaalNederlanderschapDoorOptie_11'); t = '37199ned'
        else:
            tot = h(y, 'Totaal verkrijging Nederlanderschap'); z = h(y, 'Nederlanderschap verlening: zelfst. nat.'); m = h(y, 'Nederlanderschap verlening: medenat.'); o = h(y, 'Nederlanderschap door optie'); t = '85630NED'
        for reg_, v, note in (('Totaal', tot, ''), ('Zelfstandige naturalisatie', z, ''), ('Medenaturalisatie', m, ''), ('Optie', o, ''), ('Overig', tot - z - m - o, 'berekend: totaal min naturalisatie en optie (erkenning, van rechtswege, adoptie e.a.)')):
            w.writerow([y, reg_, v, t, note]); k += 1
print('cbs_verkrijging_nederlanderschap_jaar_regeling_1985_2025.csv:', k, 'rows')
