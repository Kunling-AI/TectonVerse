import tectonverse as tecton


def test_read_csv():

    data = tecton.read(
        "sample_data/sample.csv"
    )

    assert data.format == "CSV"

    assert data.data_type == "table"

    assert "longitude" in data.variables
    assert "latitude" in data.variables
    assert "depth" in data.variables
    assert "magnitude" in data.variables

    assert "longitude" in data.coordinates
    assert "latitude" in data.coordinates
    assert "depth" in data.coordinates

    assert data.dimensions["rows"] == 5
    assert data.dimensions["columns"] == 4
