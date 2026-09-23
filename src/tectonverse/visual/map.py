from pathlib import Path

import pygmt


def plot_map(
    grid,
    cmap,
    output_path,
    title=None,
    colorbar_label=None,
    region=None,
):
    """
    Plot a 2D geoscience grid using PyGMT.

    Parameters
    ----------
    grid
        2D xarray.DataArray to plot.

    cmap
        Path to a GMT CPT file.

    output_path
        Output image path.

    title
        Optional map title.

    colorbar_label
        Optional colorbar label.

    region
        [west, east, south, north].
        If None, infer from the grid coordinates.
    """

    output_path = Path(output_path)

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    # If region is not provided,
    # infer it from longitude and latitude coordinates.
    if region is None:
        region = [
            float(grid.longitude.min()),
            float(grid.longitude.max()),
            float(grid.latitude.min()),
            float(grid.latitude.max()),
        ]

    fig = pygmt.Figure()

    frame = [
        "xaf",
        "yaf",
    ]

    if title:
        frame.append(
            f"+t{title}"
        )

    with pygmt.config(
        FONT_TITLE="18p,Helvetica-Bold,black",
        FONT_LABEL="11p,Helvetica,black",
        FONT_ANNOT_PRIMARY="10p,Helvetica,black",
        MAP_TITLE_OFFSET="8p",
        MAP_FRAME_PEN="0.8p,black",
        MAP_TICK_PEN_PRIMARY="0.6p,black",
    ):

        fig.basemap(
            region=region,
            projection="M15c",
            frame=frame,
        )

        fig.grdimage(
            grid=grid,
            cmap=str(cmap),
            nan_transparent=True,
        )

        fig.coast(
            shorelines="0.6p,black",
            borders="1/0.4p,gray40",
        )

        if colorbar_label:
            fig.colorbar(
                cmap=str(cmap),
                frame=f'x+l{colorbar_label}',
                position="JBC+w10c/0.45c+o0c/-1.2c+h",
            )
        else:
            fig.colorbar(
                cmap=str(cmap),
                position="JBC+w10c/0.45c+o0c/-1.2c+h",
            )

    fig.savefig(
        str(output_path),
        dpi=300,
    )

    return fig
