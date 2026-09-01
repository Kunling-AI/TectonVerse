import tectonverse as tecton


def test_read_vtk():

    data = tecton.read(
        "sample_data/sample.vtk"
    )

    assert data.format == "VTK"

    assert data.data_type == "mesh"

    assert "temperature" in data.variables

    assert data.dimensions["points"] > 0

    assert data.dimensions["cells"] > 0

    assert "bounds" in data.metadata

    assert "dataset_type" in data.metadata
