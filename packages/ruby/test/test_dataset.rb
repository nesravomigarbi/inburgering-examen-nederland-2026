require_relative "../lib/inburgering_examen_nederland"
m = InburgeringExamenNederland
raise "total" unless m.naturalisations(jaar: 2025, regeling: "Totaal") == 55987
raise "wien" unless m.naturalisations(regeling: "Optie").size == 41
m::TABLES.each { |t| raise t if m.table(t).empty? }
puts "ok"
