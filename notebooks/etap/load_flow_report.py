import pandas as pd
import numpy as np
import networkx as nx
from typing import Any

from urllib3 import Retry
from db_read import (
    read_table_from_reports
)


def _get_data(row: pd.Series, col_names: list[str] | str, props: dict[str, Any] = {}) -> dict[str, Any]:
    res = props
    cols = [col_names] if isinstance(col_names, str) else col_names
    for col_name in cols:
        val = row.get(col_name, "")
        res[col_name] = val
        match col_name:
            case "NomlkV" | "BusNominalKV" | "PrimkV": 
                res["NomlkV"] = f"{round(val, 2)}kV"
            case "OperatingAmp" | "LFAmp" | "LFMW" | "LFAmp_ft" \
                | "LFMW_ft" | "LFAmp_tf" | "LFMW_tf" | "LoadAmp":
                res[col_name] = round(row.get(col_name, 0),1)
            # case "Prim" | "Second" | "Tri": 
            #     res["ID"] = row["ID"]+col_name
            case "IDTermBus": 
                res["ID"] = ""
    return res


def read_report_descriptions(rpt_files: list[str]) -> pd.DataFrame:
    df_cases = read_table_from_reports(rpt_files, "ILFStudyCase")
    return df_cases[['ID', 'LoadCat', 'LoadCatNo', 'LoadType', 'Method', 'MaxIt',
       'Prec', 'Freq', 'Unit', 'FileN', 'Output',
       'Config', 'Revision']]


def build_network(dfs: dict[str, pd.DataFrame]) -> nx.DiGraph:
    nw = nx.DiGraph()
    _add_bus(dfs, nw)
    _add_cable(dfs, nw)
    _add_xfmr2(dfs, nw)
    _add_xfmr3(dfs, nw)
    _add_source(dfs, nw)
    return nw


def _add_bus(dfs: dict[str, pd.DataFrame], nw: nx.DiGraph):
    df: pd.DataFrame = dfs["IBus"][["IDBus", "NomlkV"]]
    df2: pd.DataFrame = dfs["BusLoadSummary"][["ID", "LoadAmp"]]
    df = df.merge(
        df2,
        left_on=["IDBus"],
        right_on=["ID"]
    )
    nodes = [(row["IDBus"], _get_data(row, ["NomlkV", "LoadAmp"], {'Type': 'B'})) 
                for _, row in df.iterrows()]
    for n, d in nodes:
        d["label"] = f"{n}\n{d["NomlkV"]}\n{d["LoadAmp"]}A"
    nw.add_nodes_from(nodes)


def _add_cable(dfs: dict[str, pd.DataFrame], nw: nx.DiGraph):
    df: pd.DataFrame = dfs["Icable"][["ID", "FromBus", "ToBus"]]
    df2: pd.DataFrame = dfs["LFR"][["IDFrom", "IDTo", "LFMW", "LFAmp"]]
    df = df.merge(
        df2,
        left_on=["FromBus", "ToBus"],
        right_on=["IDFrom", "IDTo"],
        how="left"
    ).drop(columns=["IDFrom", "IDTo"])
    edges = [(row["FromBus"], row["ToBus"], _get_data(row, ["ID", "LFMW", "LFAmp"], {'Type': 'C'})) 
                for _, row in df.iterrows()]
    for _, _, d in edges:
        amp = np.sign(d["LFMW"]) * d["LFAmp"]
        d["label"] = f"{d["ID"]}\n{amp}A"
    nw.add_edges_from(edges)


def _add_xfmr2(dfs: dict[str, pd.DataFrame], nw: nx.DiGraph):
    df: pd.DataFrame = dfs["IXFMR2"][["ID", "FromBus", "ToBus"]]
    df2: pd.DataFrame = dfs["LFR"][["IDFrom", "IDTo", "LFMW", "LFAmp"]]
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
    edges = [(row["FromBus"], row["ToBus"], _get_data(row, ["ID", "LFMW_ft", "LFAmp_ft", "LFAmp_tf"], {'Type': 'T2'})) 
                for _, row in df.iterrows()]
    for _, _, d in edges:
        amp = f"{np.sign(d["LFMW_ft"]) * d["LFAmp_ft"]}A\n({d["LFAmp_tf"]}A)"
        d["label"] = f"{d["ID"]}\n{amp}"
    nw.add_edges_from(edges)


def _add_xfmr3(dfs: dict[str, pd.DataFrame], nw: nx.DiGraph):
    # node
    nodes = [(row["ID"], _get_data(row, ["PrimkV", "Prim", "Second", "Tri"], {'Type': 'T3'})) 
                for _, row in dfs["IXFMR3"].iterrows()]
    for n, d in nodes:
        d["label"] = f"{n}\n{d["NomlkV"]}"
    nw.add_nodes_from(nodes)

    df = dfs["LFR"][["IDFrom", "IDTo", "TYPE", "LFMW", "LFAmp"]]
    for n, d in nodes:
        buses = [d["Prim"], d["Second"], d["Tri"]]
        df = df[df["IDFrom"].isin(buses) 
                & df["IDTo"].isin(buses) 
                & (df["TYPE"] == "0")].set_index("IDFrom")
        row = df.loc[d["Prim"]]
        d["LFAmpPrim"] = round(np.sign(row["LFMW"]) * row["LFAmp"],1)
        row = df.loc[d["Second"]]
        d["LFAmpSecond"] = -1 * round(np.sign(row["LFMW"]) * row["LFAmp"],1)
        row = df.loc[d["Tri"]]
        d["LFAmpTri"] = -1 * round(np.sign(row["LFMW"]) * row["LFAmp"],1)

    # Primary edge
    edges =[(d["Prim"], n,
             {"ID": n + "Prim", 
              "label": f"{n}Prim\n{d["LFAmpPrim"]}A",
              "Prim": d["Prim"], 
              'Type': 'T3P'}) 
            for n, d in nodes]
    nw.add_edges_from(edges)

    # Secondary edge
    edges =[(n, d["Second"],
            {"ID": n + "Second", 
            "label": f"{n}Second\n{d["LFAmpSecond"]}A",
            "Second": d["Second"], 
            'Type': 'T3S'}) 
        for n, d in nodes]
    nw.add_edges_from(edges)

    # Tertiary edge
    edges =[(n, d["Tri"],
            {"ID": n + "Tri", 
             "label": f"{n}Tri\n{d["LFAmpTri"]}A",
             "Tri": d["Tri"], 
             'Type': 'T3T'}) 
        for n, d in nodes]
    nw.add_edges_from(edges)


def _add_source(dfs: dict[str, pd.DataFrame], nw: nx.DiGraph):
    # node
    nodes = [(row["ID"],  _get_data(row, "BusNominalKV", {'Type': "SRC"})) 
                for _, row in dfs["LFSourceLoad"].iterrows() 
                if row["Type"] in [20, 21, 22]]
    for n, d in nodes:
        d["label"] = f"{n}\n{d["NomlkV"]}"
    nw.add_nodes_from(nodes)

    # edge
    edges = [(row["ID"], row["IDTermBus"],  _get_data(row, ["IDTermBus", "OperatingAmp"], {'Type': 'SRC'})) 
                for _, row in dfs["LFSourceLoad"].iterrows() 
                if row["Type"] in [20, 21, 22]]
    for _, _, d in edges:
        d["label"] = f"{d["OperatingAmp"]}A"
    nw.add_edges_from(edges)


