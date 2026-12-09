from collections import defaultdict
from re import A

import pandas as pd
import numpy as np
import networkx as nx
from typing import Any

from pandas import DataFrame
from pyparsing import col
from urllib3 import Retry
from db_read import (
    read_table_from_reports
)

# region Data

def _get_table_columns() -> dict[str, list[str]]:
    return {
            "IBus": ["IDBus", "NomlkV"],
            "BusLoadSummary": ["ID", "LoadAmp", "MW", "Mvar", "PF"],
            "LFR": ["IDFrom", "IDTo", "LFMW", "LFAmp", "TYPE"],
            "Icable": ["ID", "FromBus", "ToBus"],
            "IXFMR2": ["ID", "FromBus", "ToBus"],
            "IXFMR3": ["ID", "Prim", "Second", "Tri", "PrimkV"],
            "LFSourceLoad": ["ID", "IDTermBus", "OperatingAmp", "Type", 'BusNominalKV', "OperatingKW"]
        }

def _get_data(row: pd.Series, col_names: list[str] | str, props: dict[str, Any] = {}) -> dict[str, Any]:
    res = props
    cols = [col_names] if isinstance(col_names, str) else col_names
    for col_name in cols:
        val = row.get(col_name, "")
        res[col_name] = val
        match col_name:
            case "NomlkV" | "BusNominalKV" | "PrimkV": 
                res["NomlkV"] = round(val, 2)
            case "OperatingAmp" | "LFAmp" | "LFMW" | "LFAmp_ft" \
                | "LFMW_ft" | "LFAmp_tf" | "LFMW_tf" | "LoadAmp":
                res[col_name] = round(row.get(col_name, 0),1)
    return res


class _AppData():
    def __init__(self, 
                 tables: dict[str, pd.DataFrame], 
                 nework: nx.DiGraph,
                 labels: dict[str, list[str]]) -> None:
        self._tables = tables
        self._columns = _get_table_columns()
        self._labels = labels
        self.network = nework

    # region Table

    def table(self, name: str) -> pd.DataFrame:
        return self._tables[name][self._columns[name]]

    def bustable(self) -> pd.DataFrame:
        df: pd.DataFrame = self.table("IBus")
        df2: pd.DataFrame = self.table("BusLoadSummary")
        df = df.merge(
            df2,
            left_on=["IDBus"],
            right_on=["ID"]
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


def _create_ctx(dfs: dict[str, pd.DataFrame], network:nx.DiGraph, labels: dict[str, list[str]] = {}) -> _AppData:
    return _AppData(dfs, network, labels)

# endregion

# region Label

def _get_default_labels() -> dict[str, list[str]]:
    return {
        "bus": ["IDBus", "NomlkV", "LoadAmp"],
        "cable": ["ID", "LFAmp"],
        "xfmr2": ["ID", "LFMW_ft", "LFAmp_ft", "LFAmp_tf"],
        "xfmr3": ["LFAmp"],
        "source": ["ID", 'BusNominalKV'],
        "source-lf": ["OperatingAmp", "OperatingKW"]
    }


def _get_label(props: dict[str, Any], col_names: list[str] | str) -> str:
    cols = [col_names] if isinstance(col_names, str) else col_names
    keys = set(props.keys())
    vals: list[str] = []
    for col_name in cols:
        if col_name in props:
            val = props.get(col_name, None)
            if val:
                match col_name:
                    case "NomlkV" | "BusNominalKV" | "PrimkV": 
                        vals.append(f"{round(val, 2)}kV")
                    case "OperatingAmp" | "LFAmp" | "LFMW" | "LFAmp_ft" \
                        | "LFMW_ft" | "LFAmp_tf" | "LFMW_tf" | "LoadAmp":
                        vals.append(f"{round(val,1)}A")
                    case "MW":
                        vals.append(f"{round(val,1)}MW")
                    case _:
                        vals.append(str(val))
    return "\n".join(vals)


def _get_lfamp_label(props: dict[str, Any] | pd.Series, col_names: list[str] | str) -> str:
    cols = [col_names] if isinstance(col_names, str) else col_names
    vals: list[str] = []
    for col in col_names:
        val = props.get(col, None)
        if val:
            match col:
                case "ID":
                    vals.append(props["ID"])
                case "LFAmp_ft":
                    vals.append(f"{np.sign(props["LFMW_ft"]) * props["LFAmp_ft"]}A")
                    vals.append(f"({props["LFAmp_tf"]}A)")
                case "LFAmp":
                    vals.append(f"{np.sign(props["LFMW"]) * props["LFAmp"]}A")
                case "OperatingAmp":
                    vals.append(f"{round(val, 1)}A")
                case "OperatingKW":
                    vals.append(f"{round(val, 1)}KW")
    return "\n".join(vals)


def _get_xmfr3_label(props: dict[str, Any] | pd.Series, col_names: list[str] | str) -> str:
    cols = [col_names] if isinstance(col_names, str) else col_names
    vals: list[str] = []
    vals += [f"{props["ID"]}{col}" for col in col_names if col in ["Prim", "Second", "Tri"]]
    sign = 1 if "Prim" in col_names else -1 
    if "LFAmp" in cols:
        amp = round(sign * np.sign(props["LFMW"]) * props["LFAmp"], 1)
        vals.append(f"{amp}A")
    return "\n".join(vals)

# endregion

def read_report_descriptions(rpt_files: list[str]) -> pd.DataFrame:
    df_cases = read_table_from_reports(rpt_files, "ILFStudyCase")
    return df_cases[['ID', 'LoadCat', 'LoadCatNo', 'LoadType', 'Method', 'MaxIt',
       'Prec', 'Freq', 'Unit', 'FileN', 'Output',
       'Config', 'Revision']]


def build_network(dfs: dict[str, pd.DataFrame], labels: dict[str, list[str]] = {}) -> nx.DiGraph:
    lbl = labels or _get_default_labels()

    nw = nx.DiGraph()
    ctx = _AppData(dfs, nw, lbl)

    _add_bus(ctx)
    _add_cable(ctx)
    _add_xfmr2(ctx)
    _add_xfmr3(ctx)
    _add_source(ctx)
    return nw

# region Build Network

def _add_bus(ctx: _AppData):
    df: pd.DataFrame = ctx.bustable()
    nodes = [(row["IDBus"], _get_data(row, df.columns.tolist(), {'ItemType': 'B'})) 
                for _, row in df.iterrows()]
    for n, d in nodes:
        d["label"] = _get_label(d, ctx.labels("bus"))
    ctx.network.add_nodes_from(nodes)


def _add_cable(ctx: _AppData):
    df: pd.DataFrame = ctx.cabletable()
    edges = [(row["FromBus"], row["ToBus"], 
              _get_data(row, df.columns.tolist(), {'ItemType': 'C'})) 
                for _, row in df.iterrows()]
    for _, _, d in edges:
        d["label"] = _get_lfamp_label(d, ctx.labels("cable"))
    ctx.network.add_edges_from(edges)


def _add_xfmr2(ctx: _AppData):
    df: pd.DataFrame = ctx.xfmr2table()
    edges = [(row["FromBus"], row["ToBus"], 
              _get_data(row, df.columns.tolist(), {'ItemType': 'T2'})) 
                for _, row in df.iterrows()]
    for _, _, d in edges:
        d["label"] = _get_lfamp_label(d, ctx.labels("xfmr2"))
    ctx.network.add_edges_from(edges)


def _add_xfmr3(ctx: _AppData):
    # node
    df: pd.DataFrame = ctx.table("IXFMR3")
    nodes = [(row["ID"], _get_data(row, df.columns.tolist(), {'ItemType': 'T3'})) 
                for _, row in df.iterrows()]
    for n, d in nodes:
        d["label"] = f"{n}\n{d["NomlkV"]}kV"

    nw = ctx.network
    nw.add_nodes_from(nodes)

    df = ctx.table("LFR")
    for n, d in nodes:
        buses = [d["Prim"], d["Second"], d["Tri"]]
        df = df[df["IDFrom"].isin(buses) 
                & df["IDTo"].isin(buses) 
                & (df["TYPE"] == "0")].set_index("IDFrom")
        df["ID"] = n

        row = df.loc[d["Prim"]]
        d["LFAmpPrim"] = _get_xmfr3_label(row, ctx.xfmr3label("Prim"))

        row = df.loc[d["Second"]]
        d["LFAmpSecond"] = _get_xmfr3_label(row, ctx.xfmr3label("Second"))

        row = df.loc[d["Tri"]]
        d["LFAmpTri"] = _get_xmfr3_label(row, ctx.xfmr3label("Tri"))

    # Primary edge
    edges =[(d["Prim"], n,
             {"ID": n + "Prim", 
              "label": d["LFAmpPrim"],
              'ItemType': 'T3P'}) 
            for n, d in nodes]
    nw.add_edges_from(edges)

    # Secondary edge
    edges =[(n, d["Second"],
            {"ID": n + "Second", 
            "label": d["LFAmpSecond"],
            'ItemType': 'T3S'}) 
        for n, d in nodes]
    nw.add_edges_from(edges)

    # Tertiary edge
    edges =[(n, d["Tri"],
            {"ID": n + "Tri", 
             "label": d["LFAmpTri"],
             'ItemType': 'T3T'}) 
        for n, d in nodes]
    nw.add_edges_from(edges)


def _add_source(ctx: _AppData):
    # node
    df: pd.DataFrame = ctx.table("LFSourceLoad")
    nodes = [(row["ID"],  _get_data(row, df.columns.tolist(), {'ItemType': "SRC"})) 
                for _, row in df.iterrows() 
                if row["Type"] in [20, 21, 22]]
    for n, d in nodes:
        d["label"] = _get_label(d, ctx.labels("source"))

    nw = ctx.network
    nw.add_nodes_from(nodes)

    # edge
    edges = [(row["ID"], row["IDTermBus"],  _get_data(row,  df.columns.tolist(), {'ItemType': 'SRC'})) 
                for _, row in df.iterrows() 
                if row["Type"] in [20, 21, 22]]
    for _, _, d in edges:
        d["label"] = _get_lfamp_label(d, ctx.labels("source-lf"))
    nw.add_edges_from(edges)

# endregion
