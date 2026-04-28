import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib

def train_and_save_model():
    df = pd.DataFrame({
        "feature1": [1, 2, 3, 4],
        "feature2": [2, 3, 4, 5],
        "feature3": [3, 4, 5, 6],
        "target": [10, 20, 30, 40]
    })

    X = df[["feature1", "feature2", "feature3"]]
    y = df["target"]

    model = LinearRegression()
    model.fit(X, y)

    joblib.dump(model, "models/model.pkl")


def load_model():
    return joblib.load("models/model.pkl")


if __name__ == "__main__":
    train_and_save_model()