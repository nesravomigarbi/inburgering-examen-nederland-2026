Gem::Specification.new do |s|
  s.name        = "inburgering_examen_nederland"
  s.version     = "1.0.0"
  s.summary     = "Dutch naturalisation statistics (CBS 1985-2025, IND 2021-2026), inburgeringsexamen and Staatsexamen NT2 pass rates, DUO Wi2013/Wi2021 progress data and naturalisation rules as CSV."
  s.description = "CBS acquisitions of Dutch nationality 1985-2025, IND naturalisation figures 2021-2026, inburgeringsexamen and Staatsexamen NT2 pass rates, DUO Wi2013/Wi2021 progress data and naturalisation rules, bundled as CSV. From inburgering-examen.nl."
  s.authors     = ["Nesra Vomigarbi"]
  s.homepage    = "https://inburgering-examen.nl/"
  s.license     = "CC-BY-4.0"
  s.files       = Dir["lib/**/*.rb", "data/*.csv", "README.md", "LICENSE", "CITATION.cff"]
  s.required_ruby_version = ">= 2.7"
  s.metadata    = {
    "homepage_uri" => "https://inburgering-examen.nl/",
    "source_code_uri" => "https://github.com/nesravomigarbi/inburgering-examen-nederland-2026",
    "documentation_uri" => "https://github.com/nesravomigarbi/inburgering-examen-nederland-2026#readme",
    "bug_tracker_uri" => "https://github.com/nesravomigarbi/inburgering-examen-nederland-2026/issues"
  }
end
