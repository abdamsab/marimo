# /// script
# dependencies = [
#     "altair==6.0.0",
#     "duckdb==1.4.4",
#     "marimo",
#     "mcp>=1",
#     "nbformat==5.10.4",
#     "openai==2.16.0",
#     "pandas==3.0.0",
#     "polars[pyarrow]==1.37.1",
#     "psycopg2-binary==2.9.11",
#     "pydantic>=2",
#     "pytest==9.0.2",
#     "python-lsp-ruff==2.3.0",
#     "python-lsp-server==1.14.0",
#     "ruff==0.14.14",
#     "sqlalchemy==2.0.46",
#     "sqlglot==28.6.0",
#     "vegafusion==2.0.3",
#     "vl-convert-python==1.9.0.post1",
#     "websockets==16.0",
# ]
# requires-python = ">=3.13"
# ///

import marimo

__generated_with = "0.19.6"
app = marimo.App(width="medium")

with app.setup:
    import marimo as mo
    import os
    import sqlalchemy
    import pandas as pd
    from sqlalchemy import text


@app.cell
def _():
    _password = os.environ.get("POSTGRES_PASSWORD", "damisa")
    DATABASE_URL = f"postgresql://damisa:{_password}@172.29.72.105:5432/dvdrental"
    engine = sqlalchemy.create_engine(DATABASE_URL)
    return (engine,)


@app.cell
def _(customer, engine):
    _df = mo.sql(
        f"""
        SELECT * FROM customer;
        """,
        engine=engine
    )
    return


if __name__ == "__main__":
    app.run()
