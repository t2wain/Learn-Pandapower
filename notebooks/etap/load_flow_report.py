
from numpy.ma import isin
import pandas as pd
import numpy as np
import networkx as nx
from typing import Any
from db_read import (
    read_table_from_reports,
    read_all_tables
)

# region Data

def _get_table_columns() -> dict[str, list[str]]:
    return {
            "IBus": ["IDBus", "NomlkV"],
            "BusLoadSummary": ["ID", "LoadAmp", "MW", "Mvar", "PF"],
            "LFR": ["IDFrom", "IDTo", "LFMW", "LFMvar", "LFAmp", "TYPE", "VoltMag", "VoltAng"],
            "Icable": ["ID", "FromBus", "ToBus"],
            "IXFMR2": ["ID", "FromBus", "ToBus"],
            "IXFMR3": ["ID", "Prim", "Second", "Tri", "PrimkV"],
            "LFSourceLoad": ["ID", "IDTermBus", "OperatingAmp", "Type", 
                             'BusNominalKV', "OperatingKW", "OperatingKvar",
                             "PercentVt"]
        }

def _get_data(row: pd.Series, col_names: list[str] | str, props: dict[str, Any] = {}) -> dict[str, Any]:
    res = props
    cols = [col_names] if isinstance(col_names, str) else col_names
    for col_name in cols:
        val = row.get(col_name, "")
        res[col_name] = val
        match col_name:
            case "NomlkV" | "BusNominalKV" | "PrimkV": 
                res["NomlkV"] = val
            case "LFAmp_ft":
                sign = np.sign(row["LFMW_ft"])
                if sign < 0: res["EdgeReverse"] = True
            case "LFAmp":
                sign = np.sign(row["LFMW"])
                if sign < 0: res["EdgeReverse"] = True
            case "LFMW" | "LFMW_ft":
                sign = np.sign(val)
                if sign < 0: res["EdgeReverse"] = True

    return res


class _AppData():
    def __init__(self, 
                 tables: dict[str, pd.DataFrame], 
                 labels: dict[str, list[str]]) -> None:
        self._tables = tables
        self._columns = _get_table_columns()
        self._labels = labels

    # region Table

    def table(self, name: str) -> pd.DataFrame:
        return self._tables[name][self._columns[name]]

    def bustable(self) -> pd.DataFrame:
        df: pd.DataFrame = self.table("IBus")
        df2: pd.DataFrame = self.table("BusLoadSummary")
        df3: pd.DataFrame = self.table("LFR")
        df3 = df3[["IDFrom", "VoltMag", "VoltAng"]][df3["VoltMag"] > 0]
        df3 = df3.drop_duplicates()

        df = df.merge(
            df2, 
            left_on=["IDBus"], 
            right_on=["ID"], 
            how="left"
        ).drop(
            columns=["ID"]
        ).merge(
            df3,
            left_on=["IDBus"],
            right_on=["IDFrom"],
            how="left"
        ).drop(
            columns=["IDFrom"]
        )

        return df

    def cabletable(self) -> pd.DataFrame:
        df: pd.DataFrame = self.table("Icable")
        df2: pd.DataFrame = self.table("LFR")
        df = df.merge(
            df2,
            left_on=["FromBus", "ToBus"],
            right_on=["IDFrom", "IDTo"],
            how="left"
        ).drop(columns=["IDFrom", "IDTo"])
        return df

    def xfmr2table(self) -> pd.DataFrame:
        df: pd.DataFrame = self.table("IXFMR2")
        df2: pd.DataFrame = self.table("LFR")
        df = df.merge(
            df2,
            left_on=["FromBus", "ToBus"],
            right_on=["IDFrom", "IDTo"],
            how="left"
        ).drop(
            columns=["IDFrom", "IDTo"]
        ).merge(
            df2,
            left_on=["ToBus", "FromBus"],
            right_on=["IDFrom", "IDTo"],
            how="left",
            suffixes=["_ft", "_tf"]
        ).drop(
            columns=["IDFrom", "IDTo"]
        )
        return df

    # endregion

    #region Label

    def labels(self, name: str) -> list[str]:
        return self._labels[name]

    def xfmr3label(self, winding: str) -> list[str]:
        labels = self._labels["xfmr3"] + [winding]
        return labels

    # endregion


def _create_ctx(dfs: dict[str, pd.DataFrame], labels: dict[str, list[str]] = {}) -> _AppData:
    return _AppData(dfs, labels)

# endregion

# region Default Label

def get_default_amp_labels() -> dict[str, list[str]]:
    return {
        "bus": ["IDBus", "NomlkV", "LoadAmp"],
        "cable": ["ID", "LFAmp"],
        "xfmr2": ["ID", "LFAmp_ft"],
        "xfmr3": ["LFAmp"],
        "source": ["ID", 'BusNominalKV'],
        "source-lf": ["OperatingAmp"]
    }


def get_default_power_labels() -> dict[str, list[str]]:
    return {
        "bus": ["IDBus", "NomlkV", "MW", "Mvar"],
        "cable": ["ID", "LFMW", "LFMvar"],
        "xfmr2": ["ID", "LFMW_ft", "LFMvar_ft"],
        "xfmr3": ["LFMW", "LFMvar"],
        "source": ["ID", 'BusNominalKV'],
        "source-lf": ["OperatingKW", "OperatingKvar"]
    }


def get_default_voltage_labels() -> dict[str, list[str]]:
    return {
        "bus": ["IDBus", "NomlkV", "VoltMag"],
        "cable": ["ID", "LFAmp"],
        "xfmr2": ["ID", "LFAmp_ft"],
        "xfmr3": ["LFAmp"],
        "source": ["ID", 'BusNominalKV', "PercentVt"],
        "source-lf": ["OperatingAmp"]
    }

# endregion

# region Label

def _get_label(props: dict[str, Any], col_names: list[str] | str) -> str:
    cols = [col_names] if isinstance(col_names, str) else col_names
    keys = set(props.keys())
    vals: list[str] = []
    for col_name in cols:
        if col_name in props:
            val = props.get(col_name, None)
            if val:
                val = round(val, 1) if isinstance(val, float) else val
                match col_name:
                    case "NomlkV" | "BusNominalKV" | "PrimkV": 
                        vals.append(f"{round(props[col_name], 2)}kV")
                    case "OperatingAmp" | "LoadAmp":
                        vals.append(f"{val}A")
                    case "MW" | "Mvar":
                        vals.append(f"{val}{col_name}")
                    case "VoltMag" | "PercentVt":
                        val = round(props[col_name]/100, 2)
                        if not np.isnan(val):
                            vals.append(f"V:{val}pu")
                    case _:
                        vals.append(str(val))
    return "\n".join(vals)


def _get_lfamp_label(props: dict[str, Any] | pd.Series, col_names: list[str] | str) -> str:
    cols = [col_names] if isinstance(col_names, str) else col_names
    vals: list[str] = []
    for col in col_names:
        val = props.get(col, None)
        if val:
            val = round(val, 1) if isinstance(val, float) else val
            match col:
                case "LFAmp_ft":
                    sign = np.sign(props["LFMW_ft"])
                    vals.append(f"{sign * val}A")
                    vals.append(f"({round(props["LFAmp_tf"],1)}A)")
                case "LFAmp":
                    sign = np.sign(props["LFMW"])
                    vals.append(f"{sign * val}A")
                case "OperatingAmp":
                    vals.append(f"{val}A")
                case "OperatingKW":
                    vals.append(f"{val}KW")
                case "OperatingKvar":
                    vals.append(f"{val}Kvar")
                case "LFMW" | "LFMW_ft":
                    sign = np.sign(val)
                    vals.append(f"{val}MW")
                case "LFMvar" | "LFMvar_ft":
                    vals.append(f"{val}Mvar")
                case _:
                    vals.append(str(val))
    return "\n".join(vals)


def _get_xmfr3_label(props: dict[str, Any] | pd.Series, col_names: list[str] | str) -> tuple[str, bool]:
    cols = [col_names] if isinstance(col_names, str) else col_names
    vals: list[str] = [f"{props["ID"]}{col}" for col in col_names if col in ["Prim", "Second", "Tri"]]
    isrev = None
    for col in col_names:
        val = props.get(col, None)
        if val:
            val = round(val, 1) if isinstance(val, float) else val
            sign = 1 if "Prim" in col_names else -1 
            match col:
                case "LFAmp":
                    sign *= np.sign(props["LFMW"])
                    amp = round(sign * props["LFAmp"], 1)
                    vals.append(f"{amp}A")
                    isrev = True if np.sign(amp) < 0 else None
                case "LFMW":
                    mw = sign * val
                    vals.append(f"{mw}MW")
                    isrev = True if np.sign(mw) < 0 else None
                case "LFMvar":
                    vals.append(f"{sign * val}Mvar")
                case _:
                    vals.append(str(val))
    return ("\n".join(vals) , isrev)

# endregion

def read_report_descriptions(rpt_files: list[str]) -> pd.DataFrame:
    df_cases = read_table_from_reports(rpt_files, "ILFStudyCase")
    return df_cases[['ID', 'LoadCat', 'LoadCatNo', 'LoadType', 'Method', 'MaxIt',
       'Prec', 'Freq', 'Unit', 'FileN', 'Output',
       'Config', 'Revision']]


def read_network(rpt_path: str, 
                 lableset: str = "load", 
                 add_load: bool = False) -> nx.DiGraph:
    dfs: dict = read_all_tables(rpt_path)
    labels = {}
    match lableset:
        case "load": labels = get_default_power_labels()
        case "volt": labels = get_default_voltage_labels()
        case "amp": labels = get_default_amp_labels()
    # build the network
    nw = build_network(dfs, labels, add_load)
    return nw


def build_network(
        dfs: dict[str, pd.DataFrame], 
        labels: dict[str, list[str]] = {}, 
        add_load: bool = False
    ) -> nx.DiGraph:
    
    lbl = labels or get_default_power_labels()

    nw = nx.DiGraph()
    ctx = _AppData(dfs, lbl)

    nodes = _add_bus(ctx)
    nw.add_nodes_from(nodes)

    edges = _add_cable(ctx)
    nw.add_edges_from(edges)

    edges = _add_xfmr2(ctx)
    nw.add_edges_from(edges)

    d = _add_xfmr3(ctx)
    nw.add_nodes_from(d["nodes"])
    nw.add_edges_from(d["edges"])

    d = _add_source(ctx)
    nw.add_nodes_from(d["nodes"])
    nw.add_edges_from(d["edges"])

    if add_load:
        d = _add_source(ctx, add_load)
        nw.add_nodes_from(d["nodes"])
        nw.add_edges_from(d["edges"])

    return nw

# region Build Network

def _add_bus(ctx: _AppData) -> list[tuple[str, dict]]:
    df: pd.DataFrame = ctx.bustable()
    nodes = [(row["IDBus"], _get_data(row, df.columns.tolist(), {'ItemType': 'B'})) 
                for _, row in df.iterrows()]
    for n, d in nodes:
        d["label"] = _get_label(d, ctx.labels("bus"))
    return nodes


def _add_cable(ctx: _AppData) -> list[tuple[str, str, dict]]:
    df: pd.DataFrame = ctx.cabletable()
    edges = [(row["FromBus"], row["ToBus"], 
              _get_data(row, df.columns.tolist(), {'ItemType': 'C'})) 
                for _, row in df.iterrows()]
    for _, _, d in edges:
        d["label"] = _get_lfamp_label(d, ctx.labels("cable"))
    return edges


def _add_xfmr2(ctx: _AppData) -> list[tuple[str, str, dict]]:
    df: pd.DataFrame = ctx.xfmr2table()
    edges = [(row["FromBus"], row["ToBus"], 
              _get_data(row, df.columns.tolist(), {'ItemType': 'T2'})) 
                for _, row in df.iterrows()]
    for _, _, d in edges:
        d["label"] = _get_lfamp_label(d, ctx.labels("xfmr2"))
    return edges


def _add_xfmr3(ctx: _AppData) -> dict:
    # node
    df: pd.DataFrame = ctx.table("IXFMR3")
    nodes = [(row["ID"], _get_data(row, df.columns.tolist(), {'ItemType': 'T3'})) 
                for _, row in df.iterrows()]
    for n, d in nodes:
        d["label"] = f"{n}\n{d["NomlkV"]}kV"

    df = ctx.table("LFR")
    for n, d in nodes:
        buses = [d["Prim"], d["Second"], d["Tri"]]
        df = df[df["IDFrom"].isin(buses) 
                & df["IDTo"].isin(buses) 
                & (df["TYPE"] == "0")].set_index("IDFrom")
        df["ID"] = n

        row = df.loc[d["Prim"]]
        (label, edgerev) = _get_xmfr3_label(row, ctx.xfmr3label("Prim"))
        d["PrimEdgeLabel"] = label
        d["PrimEdgeReverse"] = edgerev

        row = df.loc[d["Second"]]
        (label, edgerev) = _get_xmfr3_label(row, ctx.xfmr3label("Second"))
        d["SecondEdgeLabel"] = label
        d["SecondEdgeReverse"] = edgerev

        row = df.loc[d["Tri"]]
        (label, edgerev) = _get_xmfr3_label(row, ctx.xfmr3label("Tri"))
        d["TriEdgeLabel"] = label
        d["TriEdgeReverse"] = edgerev

    # Primary edge
    edges1 =[(d["Prim"], n,
            {"ID": n + "Prim", 
            "label": d["PrimEdgeLabel"],
            "EdgeReverse": d["PrimEdgeReverse"],
            'ItemType': 'T3P'}) 
            for n, d in nodes]

    # Secondary edge
    edges2 =[(n, d["Second"],
            {"ID": n + "Second", 
            "label": d["SecondEdgeLabel"],
            "EdgeReverse": d["SecondEdgeReverse"],
            'ItemType': 'T3S'}) 
        for n, d in nodes]

    # Tertiary edge
    edges3 =[(n, d["Tri"],
            {"ID": n + "Tri", 
            "label": d["TriEdgeLabel"],
            "EdgeReverse": d["TriEdgeReverse"],
            'ItemType': 'T3T'}) 
        for n, d in nodes]

    return {
        "nodes": nodes,
        "edges": edges1 + edges2 + edges3
    }


def _add_source(ctx: _AppData, add_load: bool = False) -> dict:
    # node
    df: pd.DataFrame = ctx.table("LFSourceLoad")
    flt: pd.Series = df["Type"].isin([20, 21, 22])
    if add_load: flt = ~flt
    df = df[flt]
    itemtype = "LD" if add_load else "SRC"

    nodes = [(row["ID"],  _get_data(row, df.columns.tolist(), {'ItemType': itemtype})) 
                for _, row in df.iterrows()]
    for n, d in nodes:
        d["label"] = _get_label(d, ctx.labels("source"))

    # edge
    edges = [(row["ID"], row["IDTermBus"],  _get_data(row,  df.columns.tolist(), {'ItemType': itemtype})) 
                for _, row in df.iterrows()]
    
    if add_load:
        edges = [(n2, n1, d) for n1, n2, d in edges]
    
    for _, _, d in edges:
        d["label"] = _get_lfamp_label(d, ctx.labels("source-lf"))

    return {
        "nodes": nodes,
        "edges": edges
    }


# def _add_load(ctx: _AppData) -> dict:
#     # node
#     df: pd.DataFrame = ctx.table("LFSourceLoad")
#     nodes = [(row["ID"],  _get_data(row, df.columns.tolist(), {'ItemType': "LD"})) 
#                 for _, row in df.iterrows() 
#                 if row["Type"] not in [20, 21, 22]]
#     for n, d in nodes:
#         d["label"] = _get_label(d, ctx.labels("source"))

#     # edge
#     edges = [(row["IDTermBus"], row["ID"],  _get_data(row,  df.columns.tolist(), {'ItemType': 'LD'})) 
#                 for _, row in df.iterrows() 
#                 if row["Type"] not in [20, 21, 22]]
#     for _, _, d in edges:
#         d["label"] = _get_lfamp_label(d, ctx.labels("source-lf"))

#     return {
#         "nodes": nodes,
#         "edges": edges
#     }

# endregion
