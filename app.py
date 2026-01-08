import pandas as pd
from src.data_cleaning import clean_data
from src.eda import kpis
from src.forecasting import forecast, moving_average_forecast
from src.visualization import (
    plot_monthly_sales,
    plot_product_sales,
    plot_region_sales,
    plot_sales_forecast
)

df = pd.read_csv("data/sales_data.csv")
df["Date"] = pd.to_datetime(df["Date"])
df["Sales"] = df["Quantity"] * df["Price"]

df = clean_data(df)

future_sales = forecast(df)

print("KPIs:", kpis(df))
print("ML Forecast (Next 3 Months):", future_sales)
print("Moving Average Forecast:", moving_average_forecast(df))

plot_monthly_sales(df)
plot_product_sales(df)
plot_region_sales(df)
plot_sales_forecast(df, future_sales)