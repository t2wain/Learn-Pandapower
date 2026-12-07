from math import nan
import pandas as pd
import pandapower as pp

def read_network(file_name: str) -> pp.pandapowerNet:

    net: pp.pandapowerNet = pp.create_empty_network()

    xl: pd.ExcelFile = pd.ExcelFile(file_name)

    bus_df: pd.DataFrame = pd.read_excel(xl, "Bus")
    bus_lookup: dict = _read_bus(net, bus_df)

    line_df = pd.read_excel(xl, "Line")
    line_lookup = _read_line(net, line_df, bus_lookup)

    trafo_df = pd.read_excel(xl, "Transformer")
    trafo_lookup = _read_transformer(net, trafo_df, bus_lookup)

    load_df = pd.read_excel(xl, "Load")
    _read_load(net, load_df, bus_lookup)

    gen_df = pd.read_excel(xl, "Generator")
    _read_gen(net, gen_df, bus_lookup)

    sgen_df = pd.read_excel(xl, "StaticGenerator")
    _read_sgen(net, sgen_df, bus_lookup)

    ext_df = pd.read_excel(xl, "ExtGrid")
    _read_extgrid(net, ext_df, bus_lookup)

    switch_df = pd.read_excel(xl, "Switch")
    _read_switch((net, switch_df, bus_lookup, line_lookup, trafo_lookup))

    return net


def _read_bus(net: pp.pandapowerNet, bus_df: pd.DataFrame) -> dict:

    bus_lookup = {}

    for _, row in bus_df.iterrows():

        bus_idx = pp.create_bus(
            net,
            name=row["bus_name"],
            vn_kv=row["vn_kv"],
            type=row.get("type", "b"),
            zone=row.get("zone"),
            in_service=row.get("in_service", True)
        )

        bus_lookup[row["bus_name"]] = bus_idx

    return bus_lookup


def _read_line(net: pp.pandapowerNet, line_df: pd.DataFrame, bus_lookup: dict) -> dict:

    line_lookup = {}

    for _, row in line_df.iterrows():

        line_idx = pp.create_line_from_parameters(
            net,

            from_bus=bus_lookup[row["from_bus"]],
            to_bus=bus_lookup[row["to_bus"]],

            length_km=row["length_km"],

            r_ohm_per_km=row["r_ohm_per_km"],
            x_ohm_per_km=row["x_ohm_per_km"],
            c_nf_per_km=row["c_nf_per_km"],

            max_i_ka=row["max_i_ka"],

            parallel=row.get("parallel", 1),

            name=row["line_name"],

            in_service=row.get("in_service", True)
        )

        line_lookup[row["line_name"]] = line_idx

    return line_lookup


def _read_transformer(net: pp.pandapowerNet, trafo_df: pd.DataFrame, bus_lookup: dict) -> dict:

    trafo_lookup = {}

    for _, row in trafo_df.iterrows():

        trafo_idx = pp.create_transformer_from_parameters(
            net,

            hv_bus=bus_lookup[row["hv_bus"]],
            lv_bus=bus_lookup[row["lv_bus"]],

            sn_mva=row["sn_mva"],

            vn_hv_kv=row["vn_hv_kv"],
            vn_lv_kv=row["vn_lv_kv"],

            vk_percent=row["vk_percent"],
            vkr_percent=row["vkr_percent"],

            pfe_kw=row["pfe_kw"],
            i0_percent=row["i0_percent"],

            shift_degree=row["shift_degree"],

            tap_side=row.get("tap_side"),
            tap_pos=row.get("tap_pos", nan),
            tap_min=row.get("tap_min", nan),
            tap_max=row.get("tap_max", nan),
            tap_step_percent=row.get("tap_step_percent", nan),

            name=row["trafo_name"]
        )

        trafo_lookup[row["trafo_name"]] = trafo_idx

    return trafo_lookup


def _read_load(net: pp.pandapowerNet, load_df: pd.DataFrame, bus_lookup: dict) -> None:

    for _, row in load_df.iterrows():

        pp.create_load(
            net,
            bus=bus_lookup[row["bus"]],
            p_mw=row["p_mw"],
            q_mvar=row["q_mvar"],
            scaling=row.get("scaling", 1),
            name=row["load_name"]
        )


def _read_gen(net: pp.pandapowerNet, gen_df: pd.DataFrame, bus_lookup: dict) -> None:

    for _, row in gen_df.iterrows():

        pp.create_gen(
            net,
            bus=bus_lookup[row["bus"]],

            p_mw=row["p_mw"],
            vm_pu=row["vm_pu"],
            sn_mva=row["sn_mva"],

            max_q_mvar=row["max_q_mvar"],
            min_q_mvar=row["min_q_mvar"],
            slack=row["slack"],

            in_service=row["in_service"],
            name=row["gen_name"]
        )


def _read_sgen(net: pp.pandapowerNet, sgen_df: pd.DataFrame, bus_lookup: dict) -> None:

    for _, row in sgen_df.iterrows():

        pp.create_sgen(
            net,
            bus=bus_lookup[row["bus"]],
            p_mw=row["p_mw"],
            q_mvar=row["q_mvar"],
            sn_mva=row["sn_mva"],
            type=row["type"],
            in_service=row["in_service"],
            name=row["sgen_name"]
        )


def _read_extgrid(net: pp.pandapowerNet, ext_df: pd.DataFrame, bus_lookup: dict) -> None:

    for _, row in ext_df.iterrows():

        pp.create_ext_grid(
            net,
            bus=bus_lookup[row["bus"]],
            vm_pu=row["vm_pu"],
            va_degree=row["va_degree"],

            s_sc_max_mva=row["s_sc_max_mva"],
            s_sc_min_mva=row["s_sc_min_mva"],

            rx_max=row["rx_max"],
            rx_min=row["rx_min"],

            name=row["source_name"]
        )


def _read_switch(net: pp.pandapowerNet, switch_df: pd.DataFrame, 
                bus_lookup: dict, line_lookup: dict, trafo_lookup: dict) -> None:

    for _, row in switch_df.iterrows():

        bus_idx = bus_lookup[row["bus"]]
        element_type = row["element_type"].lower()

        if element_type == "line":
            element_idx = line_lookup[row["element_name"]]
            et = "l"

        elif element_type == "trafo":
            element_idx = trafo_lookup[row["element_name"]]
            et = "t"

        elif element_type == "bus":
            element_idx = bus_lookup[row["element_name"]]
            et = "b"

        else:
            raise ValueError(
                f"Unsupported switch element type: "
                f"{element_type}"
            )

        pp.create_switch(
            net,
            bus=bus_idx,
            element=element_idx,
            et=et,
            closed=bool(row["closed"]),
            type=row["switch_type"],
            name=row["switch_name"]
        )