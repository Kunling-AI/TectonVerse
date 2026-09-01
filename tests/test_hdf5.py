import tectonverse as tecton


def test_read_hdf5():

    data = tecton.read(
        "sample_data/sample.h5"
    )

    assert data.format == "HDF5"

    assert data.data_type == "hierarchical"

    assert "coordinates/longitude" in data.variables
    assert "coordinates/latitude" in data.variables
    assert "model/velocity" in data.variables

    assert "datasets" in data.metadata

    assert (
        data.metadata["datasets"]["model/velocity"]["shape"]
        == (20, 30)
    )
