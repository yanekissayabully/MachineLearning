from db import get_input_data, save_predictions
from model import load_model
import pandas as pd
from datetime import datetime

def run_batch():
    print("start batch prediction")

    df = get_input_data()

    if df.empty:
        print("no data bro")
        return

    model = load_model()

    X = df[["feature1", "feature2", "feature3"]]

    predictions = model.predict(X)

    result = pd.DataFrame({
        "input_id": df["id"],
        "prediction": predictions,
        "prediction_timestamp": datetime.now()
    })

    save_predictions(result)

    print("predskazanie sohraneno")

if __name__ == "__main__":
    run_batch()