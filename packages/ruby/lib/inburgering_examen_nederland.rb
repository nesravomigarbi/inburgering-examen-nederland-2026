# frozen_string_literal: true
require "csv"

# Dutch naturalisation statistics (CBS 1985-2025, IND 2021-2026), inburgeringsexamen and Staatsexamen NT2 pass rates, DUO Wi2013/Wi2021 progress data and naturalisation rules as CSV.
module InburgeringExamenNederland
  VERSION = "1.0.0"
  HOMEPAGE = "https://inburgering-examen.nl/"
  TABLES = ["bronnen", "cbs_nationaliteitswijzigingen_vorige_nationaliteit_2022_2025", "cbs_verkrijging_nederlanderschap_jaar_regeling_1985_2025", "cbs_verkrijging_nederlanderschap_regeling_1985_2024", "cvte_staatsexamen_nt2_afnames_slagingspercentages_2021_2025", "duo_wi2013_examenniveau_cohort_doelgroep", "duo_wi2013_mediaan_inburgeringstijd_maanden", "duo_wi2013_voortgang_cohort_doelgroep", "duo_wi2021_instroom_gemeente_cohort_doelgroep", "duo_wi2021_instroom_uitstroom_leerroute_landelijk", "inburgeringsexamen_slagingspercentages_2026_kamerantwoord", "ind_naturalisatie_aanvragen_beslissingen_2021_2026", "regels_inburgering_naturalisatie"].freeze
  MAIN_TABLE = "cbs_verkrijging_nederlanderschap_jaar_regeling_1985_2025"
  DATA_DIR = File.expand_path("../data", __dir__)

  def self.raw_csv(name)
    name = name.delete_suffix(".csv")
    raise KeyError, "unknown table: #{name}" unless TABLES.include?(name)
    File.read(File.join(DATA_DIR, "#{name}.csv"), encoding: "UTF-8")
  end

  def self.table(name)
    @cache ||= {}
    key = name.delete_suffix(".csv")
    @cache[key] ||= CSV.parse(raw_csv(key), headers: true).map(&:to_h).freeze
    @cache[key].map(&:dup)
  end

  def self.naturalisations(jaar: nil, regeling: nil)
    rows = table(MAIN_TABLE).select do |r|
      (jaar.nil? || r["jaar"] == jaar.to_s) && (regeling.nil? || r["regeling"] == regeling)
    end
    return rows if jaar.nil? || regeling.nil?
    v = rows.first && rows.first["aantal"]
    v.nil? || v.empty? ? nil : v.to_i
  end
end
