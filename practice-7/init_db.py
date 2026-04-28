from sqlalchemy import create_engine, text

engine = create_engine("sqlite:///ml.db")

with engine.connect() as conn:
    conn.execute(text("""
    CREATE TABLE IF NOT EXISTS input_data (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        feature1 FLOAT,
        feature2 FLOAT,
        feature3 FLOAT
    );
    """))

    conn.execute(text("""
    CREATE TABLE IF NOT EXISTS predictions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        input_id INT,
        prediction FLOAT,
        prediction_timestamp DATETIME
    );
    """))

    conn.commit() 

print("tablici sozdani")