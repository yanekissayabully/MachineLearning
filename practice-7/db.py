from sqlalchemy import create_engine
import pandas as pd

engine = create_engine("sqlite:///ml.db")


def get_input_data():
    query = "SELECT * FROM input_data"
    return pd.read_sql(query, engine)


def save_predictions(df):
    df.to_sql("predictions", engine, if_exists="append", index=False)