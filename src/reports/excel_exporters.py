from operator import index

import pandapower as pp
import pandas as pd

def export_input(filename: str, net: pp.pandapowerNet) -> None:

    tables = _get_tables(net)

    with pd.ExcelWriter(
        filename,
        engine="openpyxl"
    ) as writer:

        for sheet_name, df in tables.items():

            if len(df) > 0:
                df.to_excel(
                    writer,
                    sheet_name=sheet_name,
                    index=False
                )


def _get_tables(net: pp.pandapowerNet) -> object:

    bus_name_map = net.bus["name"].to_dict()

    # map bus name for line
    line_export = _map_bus_name(net.line, bus_name_map, ["from_bus", "to_bus"])

    # map bus name for transformer
    trafo_export = _map_bus_name(net.trafo, bus_name_map, ["hv_bus", "lv_bus"])

    # map bus name for load
    load_export = _map_bus_name(net.load, bus_name_map, ["bus"])

    # map bus name for gen
    gen_export = _map_bus_name(net.gen, bus_name_map, ["bus"])

    # map bus name for sgen
    sgen_export = _map_bus_name(net.sgen, bus_name_map, ["bus"])

    # map bus name for ext_grid
    ext_grid_export =  _map_bus_name(net.ext_grid, bus_name_map, ["bus"])

    # map switch
    switch_export = _map_switch(net)

    return {
        "Bus": net.bus,
        "Line": line_export,
        "Transformer": trafo_export,
        "Load": load_export,
        "Generator": gen_export,
        "StaticGenerator": sgen_export,
        "ExtGrid": ext_grid_export,
        "Switch": switch_export
    }


def _map_bus_name(df: pd.DataFrame, bus_name_map: dict, col_names: list[str]) -> pd.DataFrame :
    df_copy = df.copy()
    for col_name in col_names:
        df_copy[col_name] = (
            df_copy[col_name]
            .map(bus_name_map)
        )
    return df_copy;


def _map_switch(net: pp.pandapowerNet) -> pd.DataFrame:

    switch_export = []
    
    for idx, row in net.switch.iterrows():

        bus_name = net.bus.loc[
            row["bus"],
            "name"
        ]

        if row["et"] == "l":

            element_type = "line"

            element_name = net.line.loc[
                row["element"],
                "name"
            ]

        elif row["et"] == "t":

            element_type = "trafo"

            element_name = net.trafo.loc[
                row["element"],
                "name"
            ]

        elif row["et"] == "b":

            element_type = "bus"

            element_name = net.bus.loc[
                row["element"],
                "name"
            ]

        else:

            element_type = row["et"]

            element_name = row["element"]

        switch_export.append({
            "switch_name": row["name"],
            "bus": bus_name,
            "et": element_type,
            "element": element_name,
            "closed": row["closed"],
            "type": row["type"]
        })

    switch_export_df = pd.DataFrame(
        switch_export
    )

    return switch_export
