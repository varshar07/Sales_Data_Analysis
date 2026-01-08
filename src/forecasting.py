import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

def forecast(df):
    df = df.copy()
    df["Month"] = df["Date"].dt.month

    X = df[["Month"]]
    y = df["Sales"]

    model = LinearRegression()
    model.fit(X, y)

    future_months = pd.DataFrame({"Month": [7, 8, 9]})
    predictions = model.predict(future_months)

    predictions = np.maximum(predictions, 0)
    return predictions.round(2)

def moving_average_forecast(df, window=3):
    return round(df["Sales"].rolling(window).mean().iloc[-1], 2)