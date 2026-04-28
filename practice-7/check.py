import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("sqlite:///ml.db")

df = pd.read_sql("SELECT * FROM predictions", engine)
print(df)