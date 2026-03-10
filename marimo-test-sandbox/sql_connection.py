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
#     "pydantic>=2",
#     "pymysql==1.1.2",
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


    _password = os.environ.get("MYSQL_PASSWORD", "Ibese_Obajana_Transport")
    DATABASE_URL = f"mysql+pymysql://transport:{_password}@172.31.2.141:3306/DIL_CS_Cement_Transport"
    # conn = sqlalchemy.create_engine(DATABASE_URL)
    # get_engine = lambda: sqlalchemy.create_engine(DATABASE_URL)
    db = {"engine": sqlalchemy.create_engine(DATABASE_URL)}


@app.function
def read_sql_to_dataframe(sql_query, engine):

    try:
        df = pd.read_sql(sql_query, engine)
        print("Data successfully read into DataFrame.")
        return df
    except Exception as e:
        print(f"Error reading data from database: {e}")
        return None


@app.cell
def _():
    table = "git_daily_data"
    q = f"SELECT * FROM {table};"
    # q2 = f"SELECT * FROM git_processed_locations;"
    return (q,)


@app.cell
def _(q):
    read_sql_to_dataframe(q, db['engine'])
    return


@app.cell
def _():
    # read_sql_to_dataframe(q2, db['engine'])
    return


if __name__ == "__main__":
    app.run()
