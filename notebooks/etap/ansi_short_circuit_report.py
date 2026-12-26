
from numba import double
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
            "Icable": ["ID", "FromBus", "ToBus"],
            "IXFMR2": ["ID", "FromBus", "ToBus"],
            "IXFMR3": ["ID", "Prim", "Second", "Tri", "PrimkV"],
            "SCDuty": ["FaultedBus", 'FromBus', 'ToBus', 'kASymm1', 'kASymm2'],
            "SCDSumMom": ['FaultedBus', "PDID", 'kASymm', 'kAASymm', 'kACrestAsym'],
            "SCDSumInt": ['FaultedBus', "PDID", 'KASymm','AdjSym'],
            "IUtility": ['ID', 'ConnectedBus', 'KV'],
            "ISynGen": ['ID', 'ConnectedBus', 'KV'],
            "ISynMotor": ['ID', 'ConnectedBus', 'kV'],
            "IIndMachine": ['ID', 'ConnectedBus', 'KV'],
            "ILump": ['ID', 'ConnectedBus', 'KV'],
            "IUPS": ['ID', 'ConnectedACBusin', 'InputkV']
        }

def _get_data(row: pd.Series, col_names: list[str] | str, props: dict[str, Any] = {}) -> dict[str, Any]:
    res = props
    cols = [col_names] if isinstance(col_names, str) else col_names
    for col_name in cols:
        val = row.get(col_name, "")
        res[col_name] = val
        if isinstance(val, float) and np.isnan(val): del res[col_name]
        match col_name:
            case "BusNominalKV" | "PrimkV" | "KV": 
                res["NomlkV"] = val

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
        df2: pd.DataFrame = self.table("SCDSumMom")

        df3: pd.DataFrame = self.table("SCDuty")
        df3 = df3[df3["ToBus"] == "Total"]
  
        df = df.merge(
            df2, 
            left_on=["IDBus", "IDBus"], 
            right_on=["FaultedBus", "PDID"], 
            how="left"
        ).drop(
            columns=["FaultedBus", "PDID"]
        ).merge(
            df3, 
            left_on=["IDBus"], 
            right_on=["FaultedBus"], 
            how="left"
        ).drop(
            columns=["FaultedBus", "FromBus", "ToBus"]
        )

        return df

    def cabletable(self) -> pd.DataFrame:
        df: pd.DataFrame = self.table("Icable")
        return df

    def xfmr2table(self) -> pd.DataFrame:
        df: pd.DataFrame = self.table("IXFMR2")
        return df

    def ups_table(self) -> pd.DataFrame:
        df: pd.DataFrame = self.table("IUPS").copy(True)
        df["ConnectedBus"] = df["ConnectedACBusin"]
        df["KV"] = df["InputkV"]
        df.drop(columns=["ConnectedACBusin", "InputkV"], inplace=True)
        return df

    def syncmotor_table(self) -> pd.DataFrame:
        df: pd.DataFrame = self.table("ISynMotor").copy(True)
        df.rename(columns={"kV": "KV"}, inplace=True)
        return df
    
    def load_table(self) -> pd.DataFrame:
        return pd.concat([
            self.syncmotor_table(), 
            self.table("IIndMachine"),
            self.table("ILump"),
            self.ups_table()
        ],
        ignore_index=True
    )

    # endregion

    #region Label

    def labels(self, name: str) -> list[str]:
        if name in self._labels:
            return self._labels[name]
        else: return []

    def xfmr3label(self, winding: str) -> list[str]:
        labels = self._labels["xfmr3"] + [winding]
        return labels

    # endregion


def _create_ctx(dfs: dict[str, pd.DataFrame], labels: dict[str, list[str]] = {}) -> _AppData:
    return _AppData(dfs, labels)

# endregion

# region Default Label

def get_default_momduty_labels() -> dict[str, list[str]]:
    return {
        "bus": ["IDBus", "NomlkV", "kASymm", "kAASymm", "kACrestAsym"],
        "cable": ["ID"],
        "xfmr2": ["ID"],
        "xfmr3": [],
        "source": ["ID", "NomlkV"],
        "source-br": []
    }


def get_default_scduty_labels() -> dict[str, list[str]]:
    return {
        "bus": ["IDBus", "NomlkV"],
        "cable": ["ID"],
        "xfmr2": ["ID"],
        "xfmr3": [],
        "source": ["ID"],
        "source-br": []
    }


def get_default_voltage_labels() -> dict[str, list[str]]:
    return {
        "bus": ["IDBus", "NomlkV"],
        "cable": ["ID"],
        "xfmr2": ["ID"],
        "xfmr3": [],
        "source": ["ID"],
        "source-br": []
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
                    case "kASymm":
                        vals.append(f"Sym: {val}kA")
                    case "kAASymm":
                        vals.append(f"Asym: {val}kA")
                    case "kACrestAsym":
                        vals.append(f"Crest: {val}kA")
                    case "MW" | "Mvar":
                        vals.append(f"{val}{col_name}")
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


def _get_xmfr3_label(props: dict[str, Any] | pd.Series, col_names: list[str] | str) -> str:
    cols = [col_names] if isinstance(col_names, str) else col_names
    vals: list[str] = [f"{props["ID"]}{col}" for col in col_names if col in ["Prim", "Second", "Tri"]]
    for col in cols:
        val = props.get(col, None)
        if val:
            val = round(val, 1) if isinstance(val, float) else val
            sign = 1 if "Prim" in col_names else -1 
            match col:
                case "Prim" | "Second" | "Tri":
                    pass
                case _:
                    vals.append(str(val))
    return "\n".join(vals)

# endregion

def read_report_descriptions(rpt_files: list[str]) -> pd.DataFrame:
    df_cases = read_table_from_reports(rpt_files, "ISCStudyCase")
    return df_cases[['FileN', 'Output', 'Method', 'StudyType', 'IECMethod', 'Config', 'Revision', 'ID',
       'ContributionLevel', 'Standard', 'source_db',]]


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
    
    lbl = labels or get_default_momduty_labels()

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
        d = _add_load(ctx)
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
    nodes = [(row["ID"]+"~", _get_data(row, df.columns.tolist(), {'ItemType': 'T3'})) 
                for _, row in df.iterrows()]
    for n, d in nodes:
        d["label"] = f"{n}\n{d["NomlkV"]}kV"

    # get edge labels
    # df = ctx.table("SCDuty")
    for n, d in nodes:
        # buses = [d["Prim"], d["Second"], d["Tri"]]
        # df = df[df["IDFrom"].isin(buses) 
        #         & df["IDTo"].isin(buses) 
        #         & (df["TYPE"] == "0")].set_index("IDFrom")
        # df["ID"] = n

        # row = df.loc[d["Prim"]]
        label = _get_xmfr3_label(d, ctx.xfmr3label("Prim"))
        d["PrimEdgeLabel"] = label

        # row = df.loc[d["Second"]]
        label = _get_xmfr3_label(d, ctx.xfmr3label("Second"))
        d["SecondEdgeLabel"] = label

        # row = df.loc[d["Tri"]]
        label = _get_xmfr3_label(d, ctx.xfmr3label("Tri"))
        d["TriEdgeLabel"] = label


    # Primary edge
    edges1 =[(d["Prim"], n,
            {"ID": n + "Prim", 
            "label": d.get("PrimEdgeLabel", ""),
            'ItemType': 'T3P'}) 
            for n, d in nodes]


    # Secondary edge
    edges2 =[(n, d["Second"],
            {"ID": n + "Second", 
            "label": d.get("SecondEdgeLabel", ""),
            'ItemType': 'T3S'}) 
        for n, d in nodes]


    # Tertiary edge
    edges3 =[(n, d["Tri"],
            {"ID": n + "Tri", 
            "label": d.get("TriEdgeLabel", ""),
            'ItemType': 'T3T'}) 
        for n, d in nodes]

    return {
        "nodes": nodes,
        "edges": edges1 + edges2 + edges3
    }


def _add_source(ctx: _AppData) -> dict:
    # node
    df: pd.DataFrame = pd.concat([ctx.table("IUtility"), ctx.table("ISynGen")],ignore_index=True)

    nodes = [(row["ID"],  _get_data(row, df.columns.tolist(), {'ItemType': "SRC"})) 
                for _, row in df.iterrows()]
    for n, d in nodes:
        d["label"] = _get_label(d, ctx.labels("source"))

    # edge
    edges = [(row["ID"], row["ConnectedBus"],  _get_data(row,  df.columns.tolist(), {'ItemType': "SRC"})) 
                for _, row in df.iterrows()]
    
    for _, _, d in edges:
        d["label"] = _get_lfamp_label(d, ctx.labels("source-br"))

    return {
        "nodes": nodes,
        "edges": edges
    }


def _add_load(ctx: _AppData) -> dict:
    # node
    df: pd.DataFrame = ctx.load_table()

    nodes = [(row["ID"],  _get_data(row, df.columns.tolist(), {'ItemType': "LD"})) 
                for _, row in df.iterrows()]
    for n, d in nodes:
        d["label"] = _get_label(d, ctx.labels("source"))

    # edge
    edges = [(row["ConnectedBus"], row["ID"],  _get_data(row,  df.columns.tolist(), {'ItemType': "LD"})) 
                for _, row in df.iterrows()]
    
    for _, _, d in edges:
        d["label"] = _get_lfamp_label(d, ctx.labels("source-br"))

    return {
        "nodes": nodes,
        "edges": edges
    }

# endregion
