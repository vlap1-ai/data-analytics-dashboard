import io
import pandas as pd
import numpy as np
from flask import current_app


def load_csv(path, nrows=None):
    return pd.read_csv(path, nrows=nrows)


def preview_dataframe(df, max_rows=100):
    return df.head(max_rows).to_dict(orient="records")


def summary_statistics(df):
    desc = df.describe(include="all").T
    desc = desc.fillna("")
    return desc.reset_index().rename(columns={"index": "column"}).to_dict(orient="records")


def missing_analysis(df):
    total = len(df)
    miss = df.isnull().sum()
    pct = (miss / total * 100).round(2)
    res = pd.DataFrame({"missing": miss, "percent": pct})
    res.index.name = "column"
    return res.reset_index().to_dict(orient="records")


def correlation_matrix(df):
    numeric = df.select_dtypes(include=[np.number])
    if numeric.shape[1] == 0:
        return {"columns": [], "matrix": []}
    corr = numeric.corr().round(3)
    return {"columns": list(corr.columns), "matrix": corr.values.tolist()}


def compute_kpis(df):
    kpis = {}
    numeric = df.select_dtypes(include=[np.number])
    kpis["rows"] = int(df.shape[0])
    kpis["columns"] = int(df.shape[1])
    if not numeric.empty:
        kpis["numeric_columns"] = int(numeric.shape[1])
        kpis["missing_values"] = int(df.isnull().sum().sum())
    else:
        kpis["numeric_columns"] = 0
        kpis["missing_values"] = int(df.isnull().sum().sum())
    return kpis


def dataframe_to_csv_bytes(df):
    buf = io.StringIO()
    df.to_csv(buf, index=False)
    buf.seek(0)
    return buf.getvalue().encode("utf-8")
