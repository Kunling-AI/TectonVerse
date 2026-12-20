import tectonverse as tecton


def test_read_netcdf():

    data = tecton.read(
        "sample_data/sample.nc"
    )

    # 检查格式识别是否正确
    assert data.format == "NetCDF"

    # 检查数据类型
    assert data.data_type == "grid"

    # 检查我们生成的数据里有没有这两个变量
    assert "temperature" in data.variables
    assert "velocity" in data.variables

    # 检查坐标
    assert "longitude" in data.coordinates
    assert "latitude" in data.coordinates
    assert "depth" in data.coordinates

    # 检查维度
    assert data.dimensions["longitude"] == 121
    assert data.dimensions["latitude"] == 121
    assert data.dimensions["depth"] == 5

    # 检查单位
    assert data.units["temperature"] == "K"
    assert data.units["velocity"] == "km/s"
