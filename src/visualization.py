import matplotlib.pyplot as plt

def plot_monthly_sales(df):
    df["Month"] = df["Date"].dt.month
    monthly_sales = df.groupby("Month")["Sales"].sum()
    plt.figure()
    plt.plot(monthly_sales.index, monthly_sales.values, marker='o')
    plt.title("Monthly Sales Trend")
    plt.xlabel("Month")
    plt.ylabel("Sales")
    plt.grid(True)
    plt.show()

def plot_product_sales(df):
    product_sales = df.groupby("Product")["Sales"].sum()
    plt.figure()
    product_sales.plot(kind="bar")
    plt.title("Product-wise Sales")
    plt.xlabel("Product")
    plt.ylabel("Sales")
    plt.show()

def plot_region_sales(df):
    region_sales = df.groupby("Region")["Sales"].sum()
    plt.figure()
    region_sales.plot(kind="bar")
    plt.title("Region-wise Sales")
    plt.xlabel("Region")
    plt.ylabel("Sales")
    plt.show()

def plot_sales_forecast(df, forecast_values):
    months = ["Jul", "Aug", "Sep"]
    plt.figure()
    plt.plot(months, forecast_values, marker="o")
    plt.title("Future Sales Forecast")
    plt.xlabel("Month")
    plt.ylabel("Predicted Sales")
    plt.grid(True)
    plt.show()