import inburgering_examen_nederland as io_nl


def test_counts():
    assert io_nl.naturalisations(2025, "Totaal") == 55987
    assert io_nl.naturalisations(1985, "Optie") == 17877
    assert len(io_nl.naturalisations(regeling="Optie")) == 41
    for name in io_nl.TABLES:
        assert io_nl.table(name)
