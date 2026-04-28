from sqlalchemy import create_engine, text

engine = create_engine("sqlite:///ml.db")

with engine.connect() as conn:
    conn.execute(text("""
    INSERT INTO input_data (feature1, feature2, feature3)
    VALUES 
    (1,2,3),
    (4,5,6),
    (7,8,9);
    """))

    conn.commit()  

print("dannie vstavleni")